#!/usr/bin/env python3
"""
Raw L2 Data to Parquet ETL Pipeline

Converts LZ4-compressed JSONL order book data to structured Parquet files.
Implements incremental processing with manifest tracking.

Usage:
    python pipelines/raw_to_parquet.py
    python pipelines/raw_to_parquet.py --coin BTC --date 2025-07-27
"""

import json
import lz4.frame
import logging
import polars as pl
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('etl_raw_to_parquet.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class L2DataETL:
    """
    ETL pipeline for converting raw L2 data to Parquet format.
    
    Attributes:
        raw_dir (Path): Directory containing raw LZ4 files
        processed_dir (Path): Directory for processed Parquet files
        manifest_file (Path): File tracking processed files
    """
    
    def __init__(
        self, 
        raw_dir: str = "lakehouse/raw/l2_data",
        processed_dir: str = "lakehouse/processed"
    ):
        """
        Initialize the ETL pipeline.
        
        Args:
            raw_dir (str): Path to raw data directory
            processed_dir (str): Path to processed data directory
        """
        self.raw_dir = Path(raw_dir)
        self.processed_dir = Path(processed_dir)
        self.manifest_file = self.processed_dir / "processing_manifest.json"
        
        # Create directories
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        
        # Load or create manifest
        self.manifest = self._load_manifest()
    
    def _load_manifest(self) -> Dict:
        """Load processing manifest or create empty one."""
        if self.manifest_file.exists():
            with open(self.manifest_file, 'r') as f:
                return json.load(f)
        return {"processed_files": {}, "last_updated": None}
    
    def _save_manifest(self) -> None:
        """Save processing manifest to disk."""
        self.manifest["last_updated"] = datetime.now(timezone.utc).isoformat()
        with open(self.manifest_file, 'w') as f:
            json.dump(self.manifest, f, indent=2)
    
    def _decompress_lz4_file(self, file_path: Path) -> List[Dict]:
        """
        Decompress LZ4 file and parse JSONL content.
        
        Args:
            file_path (Path): Path to LZ4 file
            
        Returns:
            List[Dict]: Parsed order book snapshots
        """
        try:
            with open(file_path, 'rb') as f:
                compressed_data = f.read()
            
            # Decompress
            decompressed = lz4.frame.decompress(compressed_data)
            
            # Parse JSONL
            records = []
            for line in decompressed.decode('utf-8').strip().split('\n'):
                if line.strip():
                    records.append(json.loads(line))
            
            logger.debug(f"Decompressed {file_path.name}: {len(records)} records")
            return records
            
        except Exception as e:
            logger.error(f"Error decompressing {file_path}: {str(e)}")
            return []
    
    def _normalize_order_book_data(self, records: List[Dict], coin: str, date: str, hour: int) -> pl.DataFrame:
        """Normalize order book records to structured DataFrame with aggregated metrics.
        
        Transforms raw Hyperliquid L2 order book snapshots into a structured format suitable
        for financial analysis. Extracts top-of-book prices, aggregates top 5 levels for
        liquidity analysis, and calculates derived metrics.
        
        Args:
            records: Raw order book snapshots from decompressed LZ4 JSONL data.
                Each record contains nested structure: raw.data.levels = [bids_array, asks_array]
            coin: Coin symbol (e.g., 'BTC', 'ETH') for identification
            date: Date in YYYY-MM-DD format for partitioning
            hour: Hour (0-23) for time-based analysis
            
        Returns:
            Polars DataFrame with 17 columns containing aggregated order book metrics:
            
            **Identifiers (4 columns):**
            - timestamp (datetime): UTC timestamp from raw.data.time (milliseconds → datetime)
            - coin (str): Cryptocurrency symbol
            - date (str): Date in YYYY-MM-DD format
            - hour (int): Hour of day (0-23)
            
            **Top-of-Book Prices (5 columns):**
            - best_bid (float): Highest bid price (levels[0][0].px)
            - best_ask (float): Lowest ask price (levels[1][0].px)
            - best_bid_size (float): Size at best bid (levels[0][0].sz)
            - best_ask_size (float): Size at best ask (levels[1][0].sz)
            - mid_price (float): (best_bid + best_ask) / 2
            
            **Spread Metrics (2 columns):**
            - spread (float): best_ask - best_bid (absolute spread)
            - spread_bps (float): (spread / mid_price) * 10000 (basis points)
            
            **Top-5 Level Aggregations (4 columns):**
            - bid_volume_5 (float): Sum of sizes for top 5 bid levels
            - ask_volume_5 (float): Sum of sizes for top 5 ask levels  
            - bid_orders_5 (int): Sum of order counts for top 5 bid levels
            - ask_orders_5 (int): Sum of order counts for top 5 ask levels
            
            **Volume-Weighted Average Prices (2 columns):**
            - bid_price_5 (float): VWAP of top 5 bid levels (Σ(price * size) / Σ(size))
            - ask_price_5 (float): VWAP of top 5 ask levels (Σ(price * size) / Σ(size))
            
        Note:
            This function performs lossy aggregation - deep order book levels (6-20) are 
            discarded to focus on the most liquid and tradeable portions of the order book.
            The top 5 levels typically capture 80-90% of available liquidity.
        """
        if not records:
            return pl.DataFrame()
        
        normalized_records = []
        
        for record in records:
            try:
                # Extract timestamp from nested structure
                raw_data = record.get('raw', {}).get('data', {})
                timestamp = raw_data.get('time', 0)  # Timestamp in milliseconds
                
                # Extract order book levels: [bids_array, asks_array]
                levels = raw_data.get('levels', [])
                if len(levels) < 2:
                    continue
                
                bids = levels[0]  # First array is bids
                asks = levels[1]  # Second array is asks
                
                if not bids or not asks:
                    continue
                
                # Bids are already sorted descending, asks ascending
                # Get best bid (highest price) and best ask (lowest price)
                best_bid = float(bids[0].get('px', 0))
                best_ask = float(asks[0].get('px', 0))
                best_bid_size = float(bids[0].get('sz', 0))
                best_ask_size = float(asks[0].get('sz', 0))
                
                # Calculate derived metrics
                mid_price = (best_bid + best_ask) / 2
                spread = best_ask - best_bid
                spread_bps = (spread / mid_price) * 10000 if mid_price > 0 else 0
                
                # Calculate total volume at different levels
                bid_volume_5 = sum(float(level.get('sz', 0)) for level in bids[:5])
                ask_volume_5 = sum(float(level.get('sz', 0)) for level in asks[:5])
                
                # Calculate order counts
                bid_orders_5 = sum(int(level.get('n', 0)) for level in bids[:5])
                ask_orders_5 = sum(int(level.get('n', 0)) for level in asks[:5])
                
                # Calculate volume-weighted average prices for top 5 levels
                bid_price_5 = (sum(float(level.get('px', 0)) * float(level.get('sz', 0)) for level in bids[:5]) / 
                              bid_volume_5) if bid_volume_5 > 0 else 0
                ask_price_5 = (sum(float(level.get('px', 0)) * float(level.get('sz', 0)) for level in asks[:5]) / 
                              ask_volume_5) if ask_volume_5 > 0 else 0
                
                normalized_record = {
                    'timestamp': datetime.fromtimestamp(timestamp / 1000, tz=timezone.utc),
                    'coin': coin,
                    'date': date,
                    'hour': hour,
                    'best_bid': best_bid,
                    'best_ask': best_ask,
                    'best_bid_size': best_bid_size,
                    'best_ask_size': best_ask_size,
                    'mid_price': mid_price,
                    'spread': spread,
                    'spread_bps': spread_bps,
                    'bid_volume_5': bid_volume_5,
                    'ask_volume_5': ask_volume_5,
                    'bid_orders_5': bid_orders_5,
                    'ask_orders_5': ask_orders_5,
                    'bid_price_5': bid_price_5,
                    'ask_price_5': ask_price_5
                }
                
                normalized_records.append(normalized_record)
                
            except Exception as e:
                logger.warning(f"Error processing record: {str(e)}")
                continue
        
        if not normalized_records:
            return pl.DataFrame()
        
        # Create DataFrame
        df = pl.DataFrame(normalized_records)
        
        # Data validation and cleaning
        df = df.filter(
            (pl.col('best_bid') > 0) &
            (pl.col('best_ask') > 0) &
            (pl.col('best_ask') > pl.col('best_bid')) &
            (pl.col('spread') > 0)
        ).unique(subset=['timestamp'])  # Remove duplicates
        
        logger.debug(f"Normalized {len(normalized_records)} → {len(df)} records for {coin} {date}:{hour}")
        return df
    
    def _process_file(self, file_path: Path) -> bool:
        """
        Process a single LZ4 file to Parquet.
        
        Args:
            file_path (Path): Path to LZ4 file
            
        Returns:
            bool: True if processing successful
        """
        try:
            # Parse filename: YYYYMMDD_HH_COIN.lz4
            filename = file_path.stem
            parts = filename.split('_')
            if len(parts) != 3:
                logger.warning(f"Invalid filename format: {filename}")
                return False
            
            date_str, hour_str, coin = parts
            hour = int(hour_str)
            
            # Convert date format
            date_obj = datetime.strptime(date_str, '%Y%m%d')
            date_formatted = date_obj.strftime('%Y-%m-%d')
            
            # Check if already processed
            file_key = str(file_path.relative_to(self.raw_dir))
            if file_key in self.manifest["processed_files"]:
                logger.debug(f"Already processed: {file_key}")
                return True
            
            # Decompress and parse
            records = self._decompress_lz4_file(file_path)
            if not records:
                logger.warning(f"No records found in {file_path}")
                return False
            
            # Normalize data
            df = self._normalize_order_book_data(records, coin, date_formatted, hour)
            if len(df) == 0:
                logger.warning(f"No valid records after normalization: {file_path}")
                return False
            
            # Create output path with l2_data subdirectory
            output_dir = self.processed_dir / "l2_data" / coin / date_formatted
            output_dir.mkdir(parents=True, exist_ok=True)
            output_file = output_dir / f"{hour:02d}.parquet"
            
            # Write to Parquet
            df.write_parquet(
                output_file,
                compression='zstd',
                use_pyarrow=True
            )
            
            # Update manifest
            self.manifest["processed_files"][file_key] = {
                "processed_at": datetime.now(timezone.utc).isoformat(),
                "output_file": str(output_file.relative_to(self.processed_dir)),
                "record_count": len(df),
                "file_size_mb": round(output_file.stat().st_size / (1024 * 1024), 2)
            }
            
            logger.info(f"Processed {file_path.name} → {len(df)} records → {output_file}")
            return True
            
        except Exception as e:
            logger.error(f"Error processing {file_path}: {str(e)}")
            return False
    
    def process_coin_date(self, coin: str, date: str, max_workers: int = 20) -> Tuple[int, int]:
        """Process all files for a specific coin and date with parallel processing.
        
        Args:
            coin: Coin symbol
            date: Date in YYYY-MM-DD format
            max_workers: Number of parallel processing threads
            
        Returns:
            Tuple of (successful, failed) file counts
        """
        # Convert date format for file matching
        date_obj = datetime.strptime(date, '%Y-%m-%d')
        date_str = date_obj.strftime('%Y%m%d')
        
        # Find files for this coin/date
        coin_dir = self.raw_dir / coin
        if not coin_dir.exists():
            logger.warning(f"No data directory found for {coin}")
            return 0, 0
        
        pattern = f"{date_str}_*_{coin}.lz4"
        files = list(coin_dir.glob(pattern))
        
        if not files:
            logger.info(f"No files found for {coin} {date}")
            return 0, 0
        
        logger.info(f"Processing {len(files)} files for {coin} {date} with {max_workers} workers")
        
        successful = 0
        failed = 0
        
        # Process files in parallel
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # Submit all files for processing
            future_to_file = {
                executor.submit(self._process_file, file_path): file_path
                for file_path in sorted(files)
            }
            
            # Collect results as they complete
            for future in as_completed(future_to_file):
                file_path = future_to_file[future]
                try:
                    if future.result():
                        successful += 1
                    else:
                        failed += 1
                except Exception as e:
                    logger.error(f"Error processing {file_path}: {str(e)}")
                    failed += 1
        
        # Save manifest after processing
        self._save_manifest()
        
        logger.info(f"Completed {coin} {date}: {successful} successful, {failed} failed")
        return successful, failed
    
    def process_all_pending(self, max_workers: int = 20) -> Dict[str, Tuple[int, int]]:
        """Process all pending files in the raw directory with parallel processing.
        
        Args:
            max_workers: Number of parallel processing threads
            
        Returns:
            Dict mapping coin symbols to (successful, failed) file counts
        """
        results = {}
        
        # Find all coin directories
        if not self.raw_dir.exists():
            logger.error(f"Raw data directory not found: {self.raw_dir}")
            return results
        
        coin_dirs = [d for d in self.raw_dir.iterdir() if d.is_dir()]
        
        for coin_dir in coin_dirs:
            coin = coin_dir.name
            logger.info(f"Processing coin: {coin}")
            
            # Find all LZ4 files
            lz4_files = list(coin_dir.glob("*.lz4"))
            
            if not lz4_files:
                logger.info(f"No LZ4 files found for {coin}")
                results[coin] = (0, 0)
                continue
            
            logger.info(f"Processing {len(lz4_files)} files for {coin} with {max_workers} workers")
            
            successful = 0
            failed = 0
            
            # Process files in parallel
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                # Submit all files for processing
                future_to_file = {
                    executor.submit(self._process_file, file_path): file_path
                    for file_path in sorted(lz4_files)
                }
                
                # Collect results as they complete
                for future in as_completed(future_to_file):
                    file_path = future_to_file[future]
                    try:
                        if future.result():
                            successful += 1
                        else:
                            failed += 1
                    except Exception as e:
                        logger.error(f"Error processing {file_path}: {str(e)}")
                        failed += 1
            
            results[coin] = (successful, failed)
            
            # Save manifest after each coin
            self._save_manifest()
        
        return results


def main():
    """CLI entry point for the ETL pipeline."""
    parser = argparse.ArgumentParser(description='Convert raw L2 data to Parquet format')
    parser.add_argument('--coin', type=str, help='Process specific coin (e.g., BTC)')
    parser.add_argument('--date', type=str, help='Process specific date (YYYY-MM-DD)')
    parser.add_argument('--raw-dir', type=str, default='lakehouse/raw/l2_data', 
                       help='Raw data directory')
    parser.add_argument('--processed-dir', type=str, default='lakehouse/processed',
                       help='Processed data directory')
    parser.add_argument('--max-workers', type=int, default=20,
                       help='Number of parallel processing threads')
    
    args = parser.parse_args()
    
    try:
        # Initialize ETL
        etl = L2DataETL(raw_dir=args.raw_dir, processed_dir=args.processed_dir)
        
        if args.coin and args.date:
            # Process specific coin/date
            successful, failed = etl.process_coin_date(args.coin, args.date, args.max_workers)
            print(f"\nResults for {args.coin} {args.date}:")
            print(f"  Successful: {successful}")
            print(f"  Failed: {failed}")
        else:
            # Process all pending files
            results = etl.process_all_pending(args.max_workers)
            
            print("\nProcessing Results:")
            total_successful = 0
            total_failed = 0
            
            for coin, (successful, failed) in results.items():
                print(f"  {coin:>6}: {successful:>3} successful, {failed:>3} failed")
                total_successful += successful
                total_failed += failed
            
            print(f"\nTotal: {total_successful} successful, {total_failed} failed")
        
    except Exception as e:
        logger.error(f"ETL pipeline error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
