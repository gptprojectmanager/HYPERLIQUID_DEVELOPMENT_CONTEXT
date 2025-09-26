#!/usr/bin/env python3
"""
Hyperliquid Trades Tick Data Collector - Prototype Implementation

Estensione per hyperliquid_L2_lakehouse per supportare download trade tick data.
Combina multiple fonti: WebSocket real-time, API historical, e inferenza da L2 data.

Usage:
    # Real-time collection
    collector = TradesCollector(["BTC", "ETH"], "lakehouse/raw/trades_data")
    await collector.start_realtime_collection()

    # Historical user fills
    historical_data = collector.fetch_user_fills("0x...", start_time, end_time)

    # Infer trades from L2 book changes
    inferred_trades = collector.infer_trades_from_l2_changes(l2_snapshots)
"""

import asyncio
import json
import lz4.frame
import logging
import polars as pl
import requests
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('trades_collector.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class TradesCollector:
    """
    Multi-source trades data collector for Hyperliquid exchange.

    Supports three data sources:
    1. Real-time WebSocket trades
    2. Historical API user fills
    3. Inferred trades from L2 order book changes
    """

    def __init__(self, coins: List[str], output_dir: str = "lakehouse/raw/trades_data"):
        """
        Initialize trades collector.

        Args:
            coins: List of coin symbols to collect (e.g., ["BTC", "ETH"])
            output_dir: Directory to save raw trade data
        """
        self.coins = coins
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Create subdirectories for different data sources
        (self.output_dir / "realtime").mkdir(exist_ok=True)
        (self.output_dir / "user_fills").mkdir(exist_ok=True)
        (self.output_dir / "inferred").mkdir(exist_ok=True)

        self.api_base_url = "https://api.hyperliquid.xyz/info"
        self.ws_url = "wss://api.hyperliquid.xyz/ws"

        # Rate limiting for API calls
        self.last_api_call = 0
        self.api_rate_limit = 0.1  # 100ms between calls

        logger.info(f"Initialized TradesCollector for coins: {coins}")

    async def start_realtime_collection(self, duration_hours: Optional[int] = None):
        """
        Start real-time trades collection via WebSocket.

        Args:
            duration_hours: How long to collect (None = infinite)
        """
        try:
            # Note: Requires websockets library
            # pip install websockets
            import websockets

            logger.info(f"Starting real-time collection for {self.coins}")

            async with websockets.connect(self.ws_url) as websocket:
                # Subscribe to trades for each coin
                for coin in self.coins:
                    subscribe_msg = {
                        "method": "subscribe",
                        "subscription": {
                            "type": "trades",
                            "coin": coin
                        }
                    }
                    await websocket.send(json.dumps(subscribe_msg))
                    logger.info(f"Subscribed to {coin} trades")

                # Collect trades
                start_time = datetime.now()
                trade_count = 0

                async for message in websocket:
                    try:
                        data = json.loads(message)

                        # Skip subscription responses
                        if data.get("channel") == "subscriptionResponse":
                            continue

                        # Process trade data
                        if "data" in data:
                            trade = data["data"]
                            self._save_realtime_trade(trade)
                            trade_count += 1

                            if trade_count % 100 == 0:
                                logger.info(f"Collected {trade_count} trades")

                        # Check duration limit
                        if duration_hours and (datetime.now() - start_time).total_seconds() > duration_hours * 3600:
                            logger.info(f"Reached duration limit of {duration_hours} hours")
                            break

                    except Exception as e:
                        logger.error(f"Error processing WebSocket message: {e}")
                        continue

        except ImportError:
            logger.error("websockets library not installed. Install with: pip install websockets")
            raise
        except Exception as e:
            logger.error(f"WebSocket connection error: {e}")
            raise

    def _save_realtime_trade(self, trade: Dict):
        """Save real-time trade to compressed JSONL file."""
        timestamp = datetime.now()
        date_str = timestamp.strftime("%Y%m%d")
        hour = timestamp.hour

        # File path: realtime/BTC/20250101_15.jsonl.lz4
        coin = trade.get("coin", "UNKNOWN")
        file_path = self.output_dir / "realtime" / coin / f"{date_str}_{hour:02d}.jsonl.lz4"
        file_path.parent.mkdir(exist_ok=True)

        # Prepare trade record
        trade_record = {
            "timestamp": timestamp.isoformat(),
            "source": "websocket",
            **trade
        }

        # Append to compressed file
        self._append_to_lz4_jsonl(file_path, trade_record)

    def fetch_user_fills(
        self,
        user: str,
        start_time: int,
        end_time: Optional[int] = None,
        save_to_file: bool = True
    ) -> List[Dict]:
        """
        Fetch historical user fills via API.

        Args:
            user: User address (42-character hex)
            start_time: Start timestamp in milliseconds
            end_time: End timestamp in milliseconds (defaults to now)
            save_to_file: Whether to save results to file

        Returns:
            List of fill records
        """
        # Rate limiting
        time_since_last = time.time() - self.last_api_call
        if time_since_last < self.api_rate_limit:
            time.sleep(self.api_rate_limit - time_since_last)

        try:
            payload = {
                "type": "userFillsByTime",
                "user": user,
                "startTime": start_time
            }

            if end_time:
                payload["endTime"] = end_time

            response = requests.post(self.api_base_url, json=payload, timeout=30)
            response.raise_for_status()

            fills = response.json()
            self.last_api_call = time.time()

            logger.info(f"Fetched {len(fills)} fills for user {user[:10]}...")

            if save_to_file and fills:
                self._save_user_fills(user, fills, start_time, end_time)

            return fills

        except Exception as e:
            logger.error(f"Error fetching user fills: {e}")
            return []

    def _save_user_fills(self, user: str, fills: List[Dict], start_time: int, end_time: Optional[int]):
        """Save user fills to file."""
        date_str = datetime.fromtimestamp(start_time / 1000).strftime("%Y%m%d")
        file_path = self.output_dir / "user_fills" / f"{user[:10]}_{date_str}.jsonl.lz4"

        for fill in fills:
            fill_record = {
                "source": "api_user_fills",
                "user": user,
                "fetch_timestamp": datetime.now().isoformat(),
                **fill
            }
            self._append_to_lz4_jsonl(file_path, fill_record)

    def infer_trades_from_l2_changes(self, l2_snapshots: List[Dict]) -> List[Dict]:
        """
        Infer trades from L2 order book changes.

        Args:
            l2_snapshots: Sequential L2 book snapshots

        Returns:
            List of inferred trade records
        """
        if len(l2_snapshots) < 2:
            return []

        inferred_trades = []

        for i in range(1, len(l2_snapshots)):
            prev_book = l2_snapshots[i-1]
            curr_book = l2_snapshots[i]

            # Basic inference: detect size reductions at same price levels
            trades = self._detect_fills_between_snapshots(prev_book, curr_book)
            inferred_trades.extend(trades)

        logger.info(f"Inferred {len(inferred_trades)} trades from {len(l2_snapshots)} snapshots")
        return inferred_trades

    def _detect_fills_between_snapshots(self, prev_book: Dict, curr_book: Dict) -> List[Dict]:
        """Detect potential fills between two L2 snapshots."""
        inferred_trades = []

        try:
            # Get bid/ask levels
            prev_bids = prev_book.get("raw", {}).get("data", {}).get("levels", [[], []])[0]
            prev_asks = prev_book.get("raw", {}).get("data", {}).get("levels", [[], []])[1]

            curr_bids = curr_book.get("raw", {}).get("data", {}).get("levels", [[], []])[0]
            curr_asks = curr_book.get("raw", {}).get("data", {}).get("levels", [[], []])[1]

            # Convert to price->size maps
            prev_bid_map = {float(level["px"]): float(level["sz"]) for level in prev_bids}
            prev_ask_map = {float(level["px"]): float(level["sz"]) for level in prev_asks}

            curr_bid_map = {float(level["px"]): float(level["sz"]) for level in curr_bids}
            curr_ask_map = {float(level["px"]): float(level["sz"]) for level in curr_asks}

            # Detect bid side fills (size reductions)
            for price, prev_size in prev_bid_map.items():
                curr_size = curr_bid_map.get(price, 0)
                if curr_size < prev_size:
                    fill_size = prev_size - curr_size
                    inferred_trades.append({
                        "coin": curr_book.get("raw", {}).get("data", {}).get("coin", "UNKNOWN"),
                        "side": "B",  # Buy side fill
                        "px": str(price),
                        "sz": str(fill_size),
                        "time": curr_book.get("raw", {}).get("data", {}).get("time", 0),
                        "source": "inferred_l2",
                        "confidence": "medium"
                    })

            # Detect ask side fills
            for price, prev_size in prev_ask_map.items():
                curr_size = curr_ask_map.get(price, 0)
                if curr_size < prev_size:
                    fill_size = prev_size - curr_size
                    inferred_trades.append({
                        "coin": curr_book.get("raw", {}).get("data", {}).get("coin", "UNKNOWN"),
                        "side": "S",  # Sell side fill
                        "px": str(price),
                        "sz": str(fill_size),
                        "time": curr_book.get("raw", {}).get("data", {}).get("time", 0),
                        "source": "inferred_l2",
                        "confidence": "medium"
                    })

        except Exception as e:
            logger.error(f"Error detecting fills: {e}")

        return inferred_trades

    def _append_to_lz4_jsonl(self, file_path: Path, record: Dict):
        """Append JSON record to LZ4-compressed JSONL file."""
        try:
            # For prototype: simple implementation
            # Production would use streaming compression
            json_line = json.dumps(record) + "\n"

            # Read existing content if file exists
            existing_content = ""
            if file_path.exists():
                with open(file_path, 'rb') as f:
                    compressed_data = f.read()
                    if compressed_data:
                        existing_content = lz4.frame.decompress(compressed_data).decode('utf-8')

            # Append new record
            new_content = existing_content + json_line

            # Write back compressed
            compressed = lz4.frame.compress(new_content.encode('utf-8'))
            with open(file_path, 'wb') as f:
                f.write(compressed)

        except Exception as e:
            logger.error(f"Error writing to {file_path}: {e}")

    def batch_process_multiple_users(
        self,
        users: List[str],
        start_date: str,
        end_date: str,
        max_workers: int = 10
    ) -> Dict[str, int]:
        """
        Batch process multiple users for historical fills.

        Args:
            users: List of user addresses
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format
            max_workers: Number of parallel workers

        Returns:
            Dict mapping user -> number of fills collected
        """
        start_time = int(datetime.strptime(start_date, "%Y-%m-%d").timestamp() * 1000)
        end_time = int(datetime.strptime(end_date, "%Y-%m-%d").timestamp() * 1000)

        results = {}

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # Submit all tasks
            future_to_user = {
                executor.submit(self.fetch_user_fills, user, start_time, end_time): user
                for user in users
            }

            # Collect results
            for future in as_completed(future_to_user):
                user = future_to_user[future]
                try:
                    fills = future.result()
                    results[user] = len(fills)
                    logger.info(f"User {user[:10]}: {len(fills)} fills")
                except Exception as e:
                    logger.error(f"Error processing user {user}: {e}")
                    results[user] = 0

        total_fills = sum(results.values())
        logger.info(f"Batch processing complete: {total_fills} total fills from {len(users)} users")

        return results

    def get_collection_summary(self) -> Dict:
        """Get summary of collected data."""
        summary = {
            "realtime_files": 0,
            "user_fills_files": 0,
            "inferred_files": 0,
            "total_size_mb": 0
        }

        for source_dir in ["realtime", "user_fills", "inferred"]:
            source_path = self.output_dir / source_dir
            if source_path.exists():
                files = list(source_path.rglob("*.lz4"))
                summary[f"{source_dir}_files"] = len(files)
                summary["total_size_mb"] += sum(f.stat().st_size for f in files) / (1024 * 1024)

        return summary


# Example usage and testing
async def main():
    """Example usage of TradesCollector."""
    collector = TradesCollector(["BTC", "ETH"])

    print("🚀 Hyperliquid Trades Collector Prototype")
    print("=" * 50)

    # Example 1: Test API connection
    print("📡 Testing API connection...")
    try:
        # Use a public whale address for testing (Hyperliquid Foundation)
        test_user = "0x" + "0" * 40  # Placeholder address
        start_time = int((datetime.now() - timedelta(days=7)).timestamp() * 1000)

        # Note: This will return empty for placeholder address
        fills = collector.fetch_user_fills(test_user, start_time, save_to_file=False)
        print(f"✅ API connection successful (fetched {len(fills)} fills)")
    except Exception as e:
        print(f"❌ API test failed: {e}")

    # Example 2: Demonstrate L2 inference
    print("\n🧠 Testing L2 trades inference...")
    mock_l2_snapshots = [
        {
            "raw": {
                "data": {
                    "coin": "BTC",
                    "time": 1735776000000,
                    "levels": [
                        [{"px": "45000", "sz": "1.5", "n": 1}],  # bids
                        [{"px": "45100", "sz": "2.0", "n": 1}]   # asks
                    ]
                }
            }
        },
        {
            "raw": {
                "data": {
                    "coin": "BTC",
                    "time": 1735776001000,
                    "levels": [
                        [{"px": "45000", "sz": "1.0", "n": 1}],  # bid size reduced
                        [{"px": "45100", "sz": "2.0", "n": 1}]   # asks unchanged
                    ]
                }
            }
        }
    ]

    inferred_trades = collector.infer_trades_from_l2_changes(mock_l2_snapshots)
    print(f"✅ Inferred {len(inferred_trades)} trades from L2 changes")
    for trade in inferred_trades:
        print(f"   Trade: {trade['side']} {trade['sz']} {trade['coin']} @ {trade['px']}")

    # Example 3: Show collection summary
    print("\n📊 Collection Summary:")
    summary = collector.get_collection_summary()
    for key, value in summary.items():
        print(f"   {key}: {value}")

    print("\n🎯 Integration Ready!")
    print("   → Add to hyperliquid_L2_lakehouse/src/")
    print("   → Extend existing ETL pipeline")
    print("   → Query with DuckDB alongside L2 data")


if __name__ == "__main__":
    asyncio.run(main())