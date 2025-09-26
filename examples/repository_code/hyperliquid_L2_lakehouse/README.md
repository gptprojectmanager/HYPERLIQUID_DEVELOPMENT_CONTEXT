# Hyperliquid Historical L2 Data Lakehouse

A local data lakehouse solution for Hyperliquid historical L2 market data (from the official AWS S3 archive): download, ETL, and analytics.

See [Hyperliquid Historical Data Documentation](https://hyperliquid.gitbook.io/hyperliquid-docs/historical-data#trade-data)

## Architecture Overview

This project implements a **two-tier data lakehouse** architecture:

```
Data Flow (Bronze → Silver → Analytics)

S3 (Hyperliquid official archive)
  │
  ▼
Downloader (parallel)
  └─ writes → lakehouse/raw/l2_data/{COIN}/{YYYYMMDD}_{HH}_{COIN}.lz4  [LZ4, JSONL]
                └─ Example: lakehouse/raw/l2_data/BTC/20250101_00_BTC.lz4

ETL (parallel, 20 workers, UTC timestamps, manifest tracking)
  └─ reads raw → writes parquet (ZSTD)
  └─ lakehouse/processed/l2_data/{COIN}/{YYYY-MM-DD}/{HH}.parquet
                └─ Example: lakehouse/processed/l2_data/BTC/2025-01-01/00.parquet
                └─ Partitioning: coin (path), date (path/column), hour (path/column)

Analytics
  ├─ DuckDB: SQL over Parquet
  │   └─ Path glob: lakehouse/processed/l2_data/*/*.parquet
  └─ Polars (DataFrames) + Notebooks/Apps
```

Raw LZ4 from the official S3 archive is ingested into `lakehouse/raw`, ETL aggregates top‑of‑book and depth metrics into Parquet in `lakehouse/processed/l2_data` partitioned by `coin/date/hour` (UTC), queried via DuckDB/Polars; processing state is tracked in `lakehouse/processed/processing_manifest.json`.

## Tech Stack

- Processing: Polars (ETL), DuckDB (SQL engine), PyArrow (columnar I/O)
- Storage & formats: LZ4 (raw JSONL), Parquet with ZSTD (processed)
- Data source: AWS S3 (Hyperliquid archive)
- Environment: Python 3.11+, uv
- Parallelism: ThreadPoolExecutor (downloads, ETL)
- Analytics: Jupyter, Plotly, Streamlit

## Quick Start

### Prerequisites
```bash
# System dependencies
brew install lz4 awscli                   # macOS
sudo apt-get install liblz4-tool aws-cli  # Ubuntu/Debian
```

### Installation
```bash
git clone https://github.com/alvinku0/hyperliquid_historical_L2_fetcher.git
cd hyperliquid_historical_L2_fetcher
```

```
curl -Ls https://astral.sh/uv/install.sh | sh
uv sync
```

### Configuration
```bash
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_SESSION_TOKEN=your_session_token  # if using temporary credentials
```

## Usage

### 1️⃣ Download Raw Data (Bronze Layer)
```python
from src.hyperliquid_downloader import HyperliquidDownloader

# Initialize downloader for lakehouse
downloader = HyperliquidDownloader(output_dir="lakehouse/raw/l2_data")

# Configure downloads format: coin -> (start_date, end_date)
config = {
    "BTC": ("2025-01-01", "2025-01-03"),
    "ETH": ("2025-01-01", "2025-01-03"),
}

# Execute parallel download
results = downloader.download_data(config)
```

```bash
uv run src/hyperliquid_downloader.py
```

### 2️⃣ ETL
```python
from src.raw_to_parquet_ETL import L2DataETL

# Initialize ETL pipeline
etl = L2DataETL(
    raw_dir="lakehouse/raw/l2_data",
    processed_dir="lakehouse/processed"
)

# Process all pending data with parallel processing (20 workers)
results = etl.process_all_pending(max_workers=20)

# Or process specific coin/date
success, failed = etl.process_coin_date("BTC", "2025-01-01")
```

```bash
# Process all pending data
uv run src/raw_to_parquet_ETL.py

# Process specific coin and date
uv run src/raw_to_parquet_ETL.py --coin BTC --date 2025-01-01
```

### 3️⃣ Analytics & Querying
```python
from src.duckdb_queries import L2DataQuerier

# Initialize query engine
querier = L2DataQuerier()

# Data overview
summary = querier.get_data_summary()

# Custom SQL queries
custom_data = querier.custom_query("""
    SELECT coin, AVG(spread_bps) as avg_spread
    FROM 'lakehouse/processed/l2_data/*/*.parquet'
    WHERE date >= '2025-01-01'
    GROUP BY coin
""")
```

### 4️⃣ Interactive Analysis

Launch Jupyter for interactive analysis

## 📁 Project Structure

```
hyperliquid_historical_L2_fetcher/
├── src/                             # Core modules
│   ├── hyperliquid_downloader.py    # S3 data fetcher
│   ├── raw_to_parquet_ETL.py        # ETL pipeline
│   └── duckdb_queries.py            # Query interface
├── lakehouse/                       # Data storage
│   ├── raw/l2_data/                 # Bronze: LZ4 files
│   └── processed/l2_data/           # Silver: Parquet files
├── notebooks/                       # Analysis notebooks
│   └── demo_queries.ipynb           # Interactive examples
├── pyproject.toml                   # Dependencies
└── README.md                        # This file
```

