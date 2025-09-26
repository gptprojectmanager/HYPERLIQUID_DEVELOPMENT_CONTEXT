# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **Hyperliquid Development Context** repository for building enterprise-grade trade data collection systems. It contains multiple Hyperliquid-related repositories, documentation, implementation plans, and prototypes focused on collecting, processing, and analyzing trade tick data from Hyperliquid exchange.

## Repository Structure

### Main Repositories (`repositories/`)
- **hyperliquid-python-sdk**: Official Hyperliquid Python SDK with complete API and WebSocket support
- **hyperliquid-realtime-data**: Production-ready WebSocket implementation for real-time data collection
- **hyperliquid_L2_lakehouse**: Lakehouse architecture reference with Parquet/DuckDB analytics
- **hyperliquid-historical**: Historical data tools and utilities
- **hperf**: Performance monitoring CLI tools

### Key Directories
- **documentation/**: Technical documentation including SDK reference
- **implementation/**: PRD and technical specifications for the trades collector system
- **examples/**: Code examples and prototypes including trades_collector_prototype.py
- **analysis/**: Research documents and competitive analysis

## Common Commands

### Hyperliquid Python SDK Development

**Setup and Dependencies:**
```bash
cd repositories/hyperliquid-python-sdk
poetry install                # Install dependencies
make install-types            # Install mypy types
```

**Testing:**
```bash
make test                     # Run pytest tests
poetry run pytest tests/     # Run tests directly
```

**Linting and Code Quality:**
```bash
make pre-commit              # Run all linters and formatters
make lint                    # Alias for pre-commit
poetry run black .           # Format code
poetry run mypy ./           # Type checking
poetry run flake8           # Linting
```

**Dependency Management:**
```bash
make lockfile-update         # Update poetry.lock
poetry add <package>         # Add new dependency
poetry remove <package>      # Remove dependency
```

### Data Processing (Lakehouse)

**Setup for lakehouse development:**
```bash
cd repositories/hyperliquid_L2_lakehouse
pip install -e .            # Install in development mode
```

**Required dependencies typically include:**
```bash
pip install polars duckdb pyarrow lz4 pandas matplotlib
```

### Realtime Data Collection

**Setup for WebSocket development:**
```bash
cd repositories/hyperliquid-realtime-data
pip install -r requirements.txt
```

## Development Workflow

### 1. Understanding the System
Start with the comprehensive documentation:
```bash
cat implementation/PRD_HYPERLIQUID_TRADES_COLLECTOR.md
cat documentation/HYPERLIQUID_SDK_DOCUMENTATION.md
```

### 2. Testing Prototypes
```bash
cd examples/
python trades_collector_prototype.py
```

### 3. SDK Development
For SDK modifications or extensions:
```bash
cd repositories/hyperliquid-python-sdk
make install
make test
make pre-commit  # Before committing
```

### 4. WebSocket Development
Base your WebSocket implementations on:
- `repositories/hyperliquid-realtime-data/realtime_data_HL.py` (production-ready)
- `repositories/hyperliquid-python-sdk/examples/basic_ws.py` (official SDK example)

### 5. Data Storage Development
Use lakehouse patterns from:
- `repositories/hyperliquid_L2_lakehouse/src/raw_to_parquet_ETL.py`
- Focus on Parquet with ZSTD compression
- Implement partitioning by coin/date/hour

## Architecture Guidelines

### WebSocket Implementation
- Use `hyperliquid-realtime-data` as the base for robust connection handling
- Implement auto-reconnection with exponential backoff
- Multi-asset support with proper error handling

### Storage Architecture
- **Format**: Parquet with ZSTD compression
- **Partitioning**: By coin/date/hour for optimal query performance
- **Analytics**: DuckDB for fast SQL queries on historical data
- **Compression**: LZ4 for raw data, ZSTD for final storage

### Testing Strategy
- Run tests with: `make test` or `poetry run pytest`
- Coverage requirements: >90% for new code
- Integration tests required for WebSocket connections
- Performance benchmarks for storage/query operations

## Key Files and Examples

### SDK Examples
- `repositories/hyperliquid-python-sdk/examples/basic_ws.py` - WebSocket basics
- `repositories/hyperliquid-python-sdk/examples/basic_market_order.py` - Trading examples

### Production Implementations
- `repositories/hyperliquid-realtime-data/realtime_data_HL.py` - Production WebSocket
- `repositories/hyperliquid_L2_lakehouse/src/raw_to_parquet_ETL.py` - ETL pipeline

### Prototypes
- `examples/trades_collector_prototype.py` - Complete system prototype
- `examples/repository_code/` - Code samples from various repos

## Performance Targets

Based on the PRD specifications:
- **Latency**: <100ms end-to-end trade data processing
- **Throughput**: >10K trades/second collection capability
- **Storage**: >90% compression ratio using ZSTD
- **Uptime**: >99.9% availability for production deployments

## Environment Configuration

### MCP Servers
This repository uses several MCP servers for enhanced development:
- `git-mcp`: Git repository management
- `context7`: Documentation and library context
- `gemini-cli`: AI assistance for code analysis
- `serena`: IDE assistant integration

### Environment Variables
Check `.env` file for required Hyperliquid API credentials and configuration settings.

## Testing Individual Components

### SDK Tests
```bash
cd repositories/hyperliquid-python-sdk
poetry run pytest tests/signing_test.py  # Test signing functionality
poetry run pytest tests/info_test.py     # Test info API calls
```

### Realtime Data Tests
```bash
cd repositories/hyperliquid-realtime-data
python realtime_data_HL.py --test        # Test WebSocket connection
```

### Lakehouse Tests
```bash
cd repositories/hyperliquid_L2_lakehouse
python -m pytest src/                    # Test ETL pipelines
```

This repository provides everything needed to build a comprehensive Hyperliquid trades data system, combining proven implementations with modern data architecture for optimal performance and reliability.