#!/usr/bin/env python3
"""
Hyperliquid L2 Data Downloader

A downloader for Hyperliquid historical L2 market data.
Downloads L2 book snapshots from Hyperliquid's S3 archive.

Usage:
    downloader = HyperliquidDownloader()
    config = {
        "BTC": ("2023-09-01", "2023-09-30"),
        "ETH": ("2023-09-01", "2023-09-30"),
        "SOL": ("2023-09-16", "2023-09-16")
    }
    downloader.download_data(config)
"""

import os
import sys
import subprocess
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Tuple, List
from dotenv import load_dotenv
import boto3
from botocore.config import Config
from concurrent.futures import ThreadPoolExecutor, as_completed

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('hyperliquid_download.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class HyperliquidDownloader:
    """
    Downloads L2 book data from Hyperliquid's S3 archive.
    
    Attributes:
        bucket_name (str): S3 bucket name
        output_dir (Path): Local directory for downloaded files
        s3_client: Boto3 S3 client
    """
    
    def __init__(self, output_dir: str):
        """
        Initialize the downloader.
        
        Args:
            output_dir (str): Directory to save downloaded files
        """
        self.bucket_name = "hyperliquid-archive"
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Validate environment variables
        self._validate_aws_credentials()
        
        # Initialize S3 client
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
            aws_session_token=os.getenv('AWS_SESSION_TOKEN'),
            config=Config(retries={'max_attempts': 3, 'mode': 'adaptive'})
        )
        
        # Check dependencies
        self._check_dependencies()
    
    def _validate_aws_credentials(self) -> None:
        """Validate that required AWS credentials are available."""
        required_vars = ['AWS_ACCESS_KEY_ID', 'AWS_SECRET_ACCESS_KEY', 'AWS_SESSION_TOKEN']
        missing_vars = [var for var in required_vars if not os.getenv(var)]
        
        if missing_vars:
            raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
        
        logger.info("AWS credentials loaded successfully")
    
    def _check_dependencies(self) -> None:
        """Check if required system tools are available."""
        try:
            subprocess.run(["aws", "--version"], check=True, capture_output=True)
            logger.info("AWS CLI is available")
        except (subprocess.CalledProcessError, FileNotFoundError):
            raise RuntimeError("AWS CLI not found. Please install it first.")
        
        try:
            subprocess.run(["unlz4", "--version"], check=True, capture_output=True)
            logger.info("LZ4 is available")
        except (subprocess.CalledProcessError, FileNotFoundError):
            raise RuntimeError("LZ4 not found. Please install it (e.g., sudo apt-get install liblz4-tool)")
    
    def _generate_date_range(self, start_date: str, end_date: str) -> List[datetime]:
        """
        Generate list of dates between start_date and end_date.
        
        Args:
            start_date (str): Start date in YYYY-MM-DD format
            end_date (str): End date in YYYY-MM-DD format
            
        Returns:
            List[datetime]: List of datetime objects
        """
        start = datetime.strptime(start_date, "%Y-%m-%d").date()
        end = datetime.strptime(end_date, "%Y-%m-%d").date()
        
        dates = []
        current = start
        while current <= end:
            dates.append(current)
            current += timedelta(days=1)
        
        return dates
    
    def _get_s3_key(self, date_str: str, hour: int, coin: str) -> str:
        """
        Generate S3 key for given date, hour, and coin.
        
        Args:
            date_str (str): Date in YYYYMMDD format
            hour (int): Hour (0-23)
            coin (str): Coin symbol
            
        Returns:
            str: S3 key
        """
        return f"market_data/{date_str}/{hour}/l2Book/{coin}.lz4"
    
    def _file_exists_and_valid(self, file_path: Path) -> bool:
        """
        Check if file exists and is not empty.
        
        Args:
            file_path (Path): Path to file
            
        Returns:
            bool: True if file exists and has content
        """
        return file_path.exists() and file_path.stat().st_size > 0
    
    def _download_single_file(self, s3_key: str, local_path: Path) -> bool:
        """
        Download a single file from S3.
        
        Args:
            s3_key (str): S3 object key
            local_path (Path): Local file path
            
        Returns:
            bool: True if download successful
        """
        try:
            # Create directory if needed
            local_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Download using AWS CLI
            s3_uri = f"s3://{self.bucket_name}/{s3_key}"
            cmd = [
                "aws", "s3", "cp",
                s3_uri,
                str(local_path),
                "--request-payer", "requester"
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode != 0:
                logger.warning(f"Failed to download {s3_key}: {result.stderr.strip()}")
                return False
            
            logger.info(f"Downloaded: {s3_key}")
            return True
            
        except Exception as e:
            logger.error(f"Error downloading {s3_key}: {str(e)}")
            return False
    
    def download_coin_data(self, coin: str, start_date: str, end_date: str, max_workers: int = 20) -> Tuple[int, int]:
        """
        Download L2 data for a specific coin and date range.
        
        Args:
            coin (str): Coin symbol (e.g., 'BTC', 'ETH')
            start_date (str): Start date in YYYY-MM-DD format
            end_date (str): End date in YYYY-MM-DD format
            max_workers (int): Number of concurrent download threads
            
        Returns:
            Tuple[int, int]: (successful_downloads, failed_downloads)
        """
        logger.info(f"Starting download for {coin} from {start_date} to {end_date}")
        
        # Create coin directory
        coin_dir = self.output_dir / coin
        coin_dir.mkdir(exist_ok=True)
        
        # Generate download tasks
        download_tasks = []
        dates = self._generate_date_range(start_date, end_date)
        
        for date in dates:
            date_str = date.strftime("%Y%m%d")
            
            # Check all 24 hours for each day
            for hour in range(24):
                s3_key = self._get_s3_key(date_str, hour, coin)
                local_compressed = coin_dir / f"{date_str}_{hour:02d}_{coin}.lz4"
                
                # Skip if compressed file already exists and is valid
                if self._file_exists_and_valid(local_compressed):
                    continue
                
                download_tasks.append((s3_key, local_compressed))
        
        logger.info(f"Found {len(download_tasks)} files to download for {coin}")
        
        if not download_tasks:
            logger.info(f"No new files to download for {coin}")
            return 0, 0
        
        # Download files using thread pool
        successful = 0
        failed = 0
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_task = {
                executor.submit(self._download_single_file, s3_key, local_path): (s3_key, local_path)
                for s3_key, local_path in download_tasks
            }
            
            for future in as_completed(future_to_task):
                s3_key, local_path = future_to_task[future]
                try:
                    if future.result():
                        successful += 1
                    else:
                        failed += 1
                except Exception as e:
                    logger.error(f"Error processing {s3_key}: {str(e)}")
                    failed += 1
        
        logger.info(f"Completed {coin}: {successful} successful, {failed} failed downloads")
        return successful, failed
    
    def download_data(self, config: Dict[str, Tuple[str, str]]) -> Dict[str, Tuple[int, int]]:
        """
        Download data for multiple coins based on configuration.
        
        Args:
            config (Dict[str, Tuple[str, str]]): Dictionary mapping coin symbols to (start_date, end_date) tuples
            
        Returns:
            Dict[str, Tuple[int, int]]: Results mapping coin to (successful, failed) download counts
        """
        logger.info(f"Starting download for {len(config)} coins")
        results = {}
        
        for coin, (start_date, end_date) in config.items():
            try:
                successful, failed = self.download_coin_data(coin, start_date, end_date)
                results[coin] = (successful, failed)
            except Exception as e:
                logger.error(f"Error downloading {coin}: {str(e)}")
                results[coin] = (0, -1)  # -1 indicates error
        
        # Summary
        total_successful = sum(result[0] for result in results.values())
        total_failed = sum(max(0, result[1]) for result in results.values())  # Ignore -1 errors
        
        logger.info(f"Overall completion: {total_successful} successful, {total_failed} failed downloads")
        
        return results


def main():
    """Example usage of the HyperliquidDownloader."""
    try:
        # Initialize downloader
        downloader = HyperliquidDownloader(output_dir="lakehouse/raw/l2_data")
        
        # Configuration: coin -> (start_date, end_date)
        config = {
            "BTC": ("2024-09-01", "2025-07-30"),
            "ETH": ("2024-09-01", "2025-07-30"),
            "SOL": ("2024-09-01", "2025-07-30"),
        }
        
        # Download data
        results = downloader.download_data(config)
        
        # Print results
        print("\nDownload Results:")
        for coin, (successful, failed) in results.items():
            if failed == -1:
                print(f"{coin:>6}: ERROR")
            else:
                print(f"{coin:>6}: {successful:>3} successful, {failed:>3} failed")
        
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
