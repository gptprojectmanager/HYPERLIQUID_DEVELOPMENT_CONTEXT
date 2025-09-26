#!/usr/bin/env python3
"""
DuckDB Query Interface for Hyperliquid L2 Data

Provides convenient functions to query processed Parquet data using DuckDB.
Only commonly used microstructure analyses are included.
"""

import duckdb
import polars as pl
from pathlib import Path
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)


class L2DataQuerier:
    """
    DuckDB-based querier for processed L2 market data.

    Attributes:
        data_dir (Path): Directory containing processed Parquet files
        conn (duckdb.DuckDBPyConnection): DuckDB connection
    """

    def __init__(self, data_dir: str = "lakehouse/processed"):
        """
        Initialize the querier.

        Args:
            data_dir (str): Path to processed data directory
        """
        self.data_dir = Path(data_dir)
        self.conn = duckdb.connect()

        # Install and load parquet extension
        self.conn.execute("INSTALL parquet")
        self.conn.execute("LOAD parquet")

        logger.info(f"Initialized DuckDB querier for {self.data_dir}")

    def get_data_summary(self) -> pl.DataFrame:
        """Get overview of available data by coin and date."""
        query = f"""
        SELECT 
            coin,
            date,
            COUNT(*) AS total_records,
            MIN(timestamp) AS first_timestamp,
            MAX(timestamp) AS last_timestamp,
            AVG(spread) AS avg_spread,
            AVG(spread_bps) AS avg_spread_bps,
            AVG(mid_price) AS avg_price
        FROM '{self.data_dir}/l2_data/*/*/*.parquet'
        GROUP BY coin, date
        ORDER BY coin, date
        """
        # Execute query and convert to Polars
        df = pl.from_arrow(self.conn.execute(query).fetch_arrow_table())
        
        # Fix timezone display issue - DuckDB is showing timestamps in system timezone
        # Convert back to UTC for proper display
        if 'first_timestamp' in df.columns and 'last_timestamp' in df.columns:
            df = df.with_columns([
                pl.col('first_timestamp').dt.convert_time_zone('UTC').alias('first_timestamp'),
                pl.col('last_timestamp').dt.convert_time_zone('UTC').alias('last_timestamp')
            ])
        
        return df

    def query_coin_date_range(
        self,
        coin: str,
        start_date: str,
        end_date: Optional[str] = None,
        hours: Optional[List[int]] = None
    ) -> pl.DataFrame:
        """
        Query data for specific coin and date range.

        Args:
            coin (str): Coin symbol (e.g., 'BTC', 'ETH')
            start_date (str): Start date in YYYY-MM-DD format
            end_date (str, optional): End date in YYYY-MM-DD format
            hours (List[int], optional): Specific hours to include (0-23)

        Returns:
            pl.DataFrame: Query results
        """
        # Build path pattern
        if end_date:
            path_pattern = f"'{self.data_dir}/l2_data/{coin}/*/*/*.parquet'"
            date_filter = f"date BETWEEN '{start_date}' AND '{end_date}'"
        else:
            path_pattern = f"'{self.data_dir}/l2_data/{coin}/{start_date}/*.parquet'"
            date_filter = f"date = '{start_date}'"

        # Build hour filter
        hour_filter = ""
        if hours:
            hour_list = ",".join(map(str, hours))
            hour_filter = f"AND hour IN ({hour_list})"

        query = f"""
        SELECT *
        FROM {path_pattern}
        WHERE {date_filter} {hour_filter}
        ORDER BY timestamp
        """

        return pl.from_arrow(self.conn.execute(query).fetch_arrow_table())

    def get_hourly_stats(
        self,
        coin: str,
        date: str
    ) -> pl.DataFrame:
        """
        Hourly trading statistics (seasonality of spread and depth).

        Args:
            coin (str): Coin symbol
            date (str): Date in YYYY-MM-DD format

        Returns:
            pl.DataFrame: Hourly statistics
        """
        query = f"""
        SELECT 
            hour,
            COUNT(*) AS snapshots,
            AVG(spread) AS avg_spread,
            STDDEV(spread) AS std_spread,
            AVG(spread_bps) AS avg_spread_bps,
            AVG(mid_price) AS avg_price,
            MIN(mid_price) AS min_price,
            MAX(mid_price) AS max_price,
            AVG(bid_volume_5) AS avg_bid_depth,
            AVG(ask_volume_5) AS avg_ask_depth,
            AVG(
                CASE WHEN bid_volume_5 + ask_volume_5 > 0 
                     THEN (bid_volume_5 - ask_volume_5) / (bid_volume_5 + ask_volume_5)
                     ELSE NULL END
            ) AS avg_volume_imbalance
        FROM '{self.data_dir}/l2_data/{coin}/{date}/*.parquet'
        GROUP BY hour
        ORDER BY hour
        """

        return pl.from_arrow(self.conn.execute(query).fetch_arrow_table())

    def get_spread_analysis(
        self,
        coin: str,
        start_date: str,
        end_date: Optional[str] = None
    ) -> pl.DataFrame:
        """
        Spread distribution/seasonality by date and hour.

        Args:
            coin (str): Coin symbol
            start_date (str): Start date in YYYY-MM-DD format
            end_date (str, optional): End date in YYYY-MM-DD format

        Returns:
            pl.DataFrame: Spread analysis results
        """
        if end_date:
            path_pattern = f"'{self.data_dir}/l2_data/{coin}/*/*/*.parquet'"
            date_filter = f"date BETWEEN '{start_date}' AND '{end_date}'"
        else:
            path_pattern = f"'{self.data_dir}/l2_data/{coin}/{start_date}/*.parquet'"
            date_filter = f"date = '{start_date}'"

        query = f"""
        SELECT 
            date,
            hour,
            AVG(spread_bps) AS avg_spread_bps,
            MIN(spread_bps) AS min_spread_bps,
            MAX(spread_bps) AS max_spread_bps,
            STDDEV(spread_bps) AS std_spread_bps,
            PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY spread_bps) AS median_spread_bps,
            PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY spread_bps) AS p95_spread_bps,
            COUNT(*) AS observations
        FROM {path_pattern}
        WHERE {date_filter}
        GROUP BY date, hour
        ORDER BY date, hour
        """

        return pl.from_arrow(self.conn.execute(query).fetch_arrow_table())

    def get_liquidity_analysis(
        self,
        coin: str,
        date: str
    ) -> pl.DataFrame:
        """
        Order book liquidity patterns (depth, orders, imbalance).

        Args:
            coin (str): Coin symbol
            date (str): Date in YYYY-MM-DD format

        Returns:
            pl.DataFrame: Liquidity analysis
        """
        query = f"""
        SELECT 
            hour,
            AVG(bid_volume_5 + ask_volume_5) AS avg_total_volume_5,
            AVG(bid_volume_5) AS avg_bid_volume_5,
            AVG(ask_volume_5) AS avg_ask_volume_5,
            AVG(bid_orders_5 + ask_orders_5) AS avg_total_orders_5,
            AVG(
                CASE WHEN bid_volume_5 + ask_volume_5 > 0 
                     THEN ABS(bid_volume_5 - ask_volume_5) / (bid_volume_5 + ask_volume_5)
                     ELSE NULL END
            ) AS avg_volume_imbalance_abs,
            AVG(
                CASE WHEN bid_volume_5 + ask_volume_5 > 0 
                     THEN (bid_volume_5 - ask_volume_5) / (bid_volume_5 + ask_volume_5)
                     ELSE NULL END
            ) AS avg_volume_imbalance_signed,
            COUNT(*) AS snapshots
        FROM '{self.data_dir}/l2_data/{coin}/{date}/*.parquet'
        GROUP BY hour
        ORDER BY hour
        """

        return pl.from_arrow(self.conn.execute(query).fetch_arrow_table())

    def get_order_book_quality_metrics(
        self,
        coin: str,
        date: str
    ) -> pl.DataFrame:
        """
        Order book quality proxies: spread, top-of-book share, and concentration.

        Args:
            coin (str): Coin symbol
            date (str): Date in YYYY-MM-DD format

        Returns:
            pl.DataFrame: Order book quality metrics
        """
        query = f"""
        WITH quality_metrics AS (
            SELECT 
                hour,
                timestamp,
                mid_price,
                spread_bps,
                bid_volume_5,
                ask_volume_5,
                bid_orders_5,
                ask_orders_5,
                best_bid_size,
                best_ask_size,
                -- Top-of-book imbalance (share on bid side)
                CASE WHEN best_bid_size + best_ask_size > 0 
                     THEN best_bid_size / (best_bid_size + best_ask_size) 
                     ELSE NULL END AS top_level_bid_ratio,
                -- Size concentration in top level
                CASE WHEN bid_volume_5 > 0 
                     THEN best_bid_size / bid_volume_5 
                     ELSE NULL END AS bid_concentration_top1,
                CASE WHEN ask_volume_5 > 0 
                     THEN best_ask_size / ask_volume_5 
                     ELSE NULL END AS ask_concentration_top1
            FROM '{self.data_dir}/l2_data/{coin}/{date}/*.parquet'
        )
        SELECT 
            hour,
            AVG(spread_bps) AS avg_spread_bps,
            STDDEV(spread_bps) AS std_spread_bps,
            AVG(top_level_bid_ratio) AS avg_top_level_bid_ratio,
            AVG(bid_concentration_top1) AS avg_bid_concentration_top1,
            AVG(ask_concentration_top1) AS avg_ask_concentration_top1,
            AVG(bid_volume_5) AS avg_bid_depth_5,
            AVG(ask_volume_5) AS avg_ask_depth_5,
            AVG(bid_orders_5) AS avg_bid_orders_5,
            AVG(ask_orders_5) AS avg_ask_orders_5,
            COUNT(*) AS snapshots
        FROM quality_metrics
        GROUP BY hour
        ORDER BY hour
        """

        return pl.from_arrow(self.conn.execute(query).fetch_arrow_table())

    def custom_query(self, query: str) -> pl.DataFrame:
        """
        Execute custom SQL query.

        Args:
            query (str): SQL query string

        Returns:
            pl.DataFrame: Query results
        """
        return pl.from_arrow(self.conn.execute(query).fetch_arrow_table())

    def close(self):
        """Close DuckDB connection."""
        if self.conn:
            self.conn.close()
            logger.info("Closed DuckDB connection")


def main():
    """Example usage of the L2DataQuerier with practical L2 analysis."""
    querier = L2DataQuerier()

    try:
        # Data overview
        print("📊 Data Summary:")
        summary = querier.get_data_summary()
        print(summary)

        # Get most recent BTC data for examples
        btc_data = summary.filter(pl.col("coin") == "BTC").sort("date", descending=True)
        if len(btc_data) == 0:
            print("No BTC data available for examples")
            return

        latest_date = str(btc_data["date"][0])
        print(f"\n{'='*50}")
        print(f"📈 Analysis for BTC on {latest_date}")
        print(f"{'='*50}")

        # Hourly stats
        print("\n⏰ Hourly Trading Patterns:")
        hourly = querier.get_hourly_stats("BTC", latest_date)
        print(hourly.head(10))

        # Spread analysis
        print("\n📏 Spread Analysis:")
        spread = querier.get_spread_analysis("BTC", latest_date)
        print(spread.head(10))

        # Liquidity analysis
        print("\n💧 Liquidity & Imbalance:")
        liq = querier.get_liquidity_analysis("BTC", latest_date)
        print(liq.head(10))

        # Order book quality metrics
        print("\n🎯 Order Book Quality Metrics:")
        quality = querier.get_order_book_quality_metrics("BTC", latest_date)
        print(quality.head(10))

        # Example custom query: Find periods of high spread
        print("\n🚨 High Spread Periods (>5 BPS):")
        high_spread_query = f"""
        SELECT 
            timestamp,
            hour,
            spread_bps,
            mid_price,
            bid_volume_5,
            ask_volume_5
        FROM 'lakehouse/processed/l2_data/BTC/{latest_date}/*.parquet'
        WHERE spread_bps > 5
        ORDER BY spread_bps DESC
        LIMIT 10
        """
        high_spreads = querier.custom_query(high_spread_query)
        print(high_spreads)

    finally:
        querier.close()


if __name__ == "__main__":
    main()