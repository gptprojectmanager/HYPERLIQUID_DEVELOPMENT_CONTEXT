# 🔧 Technical Specifications - Hyperliquid Trades System

## 🎯 **System Architecture Overview**

### **High-Level Design**
```mermaid
graph TB
    A[Hyperliquid WebSocket] --> B[WebSocket Collector]
    C[Hyperliquid REST API] --> D[Historical Collector]
    E[L2 Order Book Data] --> F[Inference Engine]

    B --> G[Raw Data Storage<br/>JSONL + LZ4]
    D --> G
    F --> G

    G --> H[ETL Pipeline<br/>Polars + ThreadPool]
    H --> I[Processed Storage<br/>Parquet + ZSTD]

    I --> J[Analytics Engine<br/>DuckDB + SQL]
    I --> K[Real-time Queries<br/>Polars DataFrames]

    J --> L[Dashboard/API]
    K --> L
```

---

## 📊 **Data Flow Specifications**

### **1. Real-time Data Collection**

#### **WebSocket Connection**
```python
# Connection Parameters
WS_URL = "wss://api.hyperliquid.xyz/ws"
PING_INTERVAL = 30  # seconds
RECONNECT_DELAY = 5  # seconds
MAX_RECONNECT_ATTEMPTS = 10

# Subscription Format
subscription = {
    "method": "subscribe",
    "subscription": {
        "type": "trades",
        "coin": "BTC"
    }
}
```

#### **Trade Data Schema**
```python
TradeRecord = {
    "timestamp": "2025-01-22T10:30:45.123Z",
    "trade_id": 1234567890,
    "coin": "BTC",
    "side": "B",  # B=Buy, S=Sell
    "price": "45000.50",
    "size": "0.1",
    "notional": "4500.05",
    "hash": "0xabc123...",
    "exchange_timestamp": 1642857045123,
    "collection_timestamp": "2025-01-22T10:30:45.125Z",
    "source": "websocket",
    "is_aggressive": true,
    "price_impact_bps": 0.25
}
```

### **2. Storage Layer Architecture**

#### **Raw Data (Bronze Layer)**
```
lakehouse/raw/trades_data/
├── realtime/
│   ├── BTC/
│   │   ├── 20250122/
│   │   │   ├── 09.jsonl.lz4    # Hour-based files
│   │   │   ├── 10.jsonl.lz4
│   │   │   └── 11.jsonl.lz4
│   │   └── 20250123/
│   └── ETH/
├── api_fills/
│   ├── user_0x123.../
│   │   └── 20250122.jsonl.lz4
└── inferred/
    ├── BTC/
    └── ETH/
```

#### **Processed Data (Silver Layer)**
```
lakehouse/processed/trades_data/
├── unified/
│   ├── BTC/
│   │   ├── 2025-01-22/
│   │   │   ├── 09.parquet      # Partitioned by coin/date/hour
│   │   │   ├── 10.parquet
│   │   │   └── 11.parquet
│   │   └── 2025-01-23/
│   └── ETH/
├── metrics/
│   ├── 1min/                   # Time-series aggregations
│   ├── 5min/
│   └── 1hour/
└── manifests/
    └── processing_status.json
```

### **3. ETL Pipeline Specifications**

#### **Processing Pipeline**
```python
class ETLPipeline:
    def __init__(self):
        self.max_workers = 20
        self.batch_size = 10000
        self.compression = "zstd"
        self.compression_level = 3

    def process_batch(self, raw_files: List[Path]) -> ProcessingResult:
        # 1. Decompress LZ4 files
        # 2. Parse JSONL records
        # 3. Validate and enrich data
        # 4. Deduplicate by hash
        # 5. Convert to Polars DataFrame
        # 6. Write to Parquet with partitioning
        pass
```

#### **Data Validation Rules**
```python
ValidationRules = {
    "timestamp": "ISO 8601 format required",
    "price": "Positive decimal, max 8 decimals",
    "size": "Positive decimal, max 8 decimals",
    "side": "Must be 'B' or 'S'",
    "coin": "Must exist in supported coins list",
    "hash": "66-character hex string starting with 0x",
    "trade_id": "Unique integer per coin",
    "source": "Must be 'websocket', 'api', or 'inferred'"
}
```

---

## 🔌 **API Specifications**

### **WebSocket Event Handling**

#### **Connection Management**
```python
class WebSocketManager:
    async def connect(self):
        """Establish WebSocket connection with retry logic"""

    async def subscribe(self, coins: List[str]):
        """Subscribe to trades for multiple coins"""

    async def handle_message(self, message: str):
        """Process incoming trade data"""

    async def reconnect(self):
        """Handle connection drops with exponential backoff"""

    def get_health_status(self) -> HealthStatus:
        """Return connection health metrics"""
```

#### **Error Handling**
```python
ErrorTypes = {
    "ConnectionLost": "WebSocket connection dropped",
    "InvalidMessage": "Malformed JSON received",
    "RateLimited": "API rate limit exceeded",
    "AuthenticationFailed": "Invalid credentials",
    "UnknownCoin": "Unsupported coin requested",
    "StorageError": "Failed to write data to storage"
}

RetryStrategies = {
    "ConnectionLost": "Exponential backoff, max 10 attempts",
    "RateLimited": "Linear backoff based on headers",
    "StorageError": "Immediate retry, escalate after 3 failures"
}
```

### **REST API Integration**

#### **Historical Data Fetcher**
```python
class HistoricalAPIClient:
    def __init__(self):
        self.base_url = "https://api.hyperliquid.xyz/info"
        self.rate_limit = 100  # ms between calls
        self.max_retries = 3

    async def fetch_user_fills(
        self,
        user: str,
        start_time: int,
        end_time: int
    ) -> List[FillRecord]:
        """Fetch historical fills for specific user"""

    async def batch_fetch_users(
        self,
        users: List[str],
        date_range: DateRange
    ) -> Dict[str, List[FillRecord]]:
        """Batch fetch for multiple users with parallel processing"""
```

---

## 🏗️ **Infrastructure Specifications**

### **Storage Requirements**

#### **Performance Targets**
```yaml
Storage:
  Raw_Data:
    Format: "JSONL + LZ4"
    Compression_Ratio: ">75%"
    Write_Latency: "<10ms"
    Throughput: ">1000 records/sec"

  Processed_Data:
    Format: "Parquet + ZSTD"
    Compression_Ratio: ">90%"
    Query_Latency: "<100ms"
    Throughput: ">10000 records/sec"

Memory:
  ETL_Processing: "8GB minimum, 16GB recommended"
  Query_Cache: "4GB for DuckDB"
  WebSocket_Buffer: "1GB for real-time data"

CPU:
  Parallel_Workers: "20 threads (minimum 8 cores)"
  ETL_Processing: "80% utilization target"
  Query_Engine: "4 cores dedicated for DuckDB"
```

#### **Disk Space Estimation**
```python
DiskSpaceCalculation = {
    "assumptions": {
        "trades_per_hour_btc": 5000,
        "average_record_size_bytes": 200,
        "compression_ratio": 0.1,  # 90% compression
        "coins_tracked": 20
    },
    "daily_storage": {
        "raw_data_gb": 0.5,
        "processed_data_gb": 0.2,
        "total_per_day_gb": 0.7
    },
    "monthly_storage": {
        "total_gb": 21,
        "with_backups_gb": 42
    }
}
```

### **Network Requirements**

#### **Bandwidth Specifications**
```yaml
Network:
  WebSocket:
    Incoming: "1-5 Mbps sustained"
    Latency: "<50ms to Hyperliquid"
    Uptime: ">99.9%"

  API_Calls:
    Rate_Limit: "100ms between calls"
    Burst_Capacity: "10 calls/second"
    Timeout: "30 seconds"

  Monitoring:
    Health_Checks: "Every 30 seconds"
    Metrics_Export: "1 KB/minute"
```

---

## 📈 **Analytics Engine Specifications**

### **DuckDB Configuration**

#### **Database Schema**
```sql
-- Main trades table
CREATE TABLE trades_unified (
    timestamp TIMESTAMP NOT NULL,
    trade_id BIGINT,
    hash VARCHAR(66),
    coin VARCHAR(20) NOT NULL,
    side VARCHAR(1) NOT NULL,
    price DECIMAL(18,8) NOT NULL,
    size DECIMAL(18,8) NOT NULL,
    notional_value DECIMAL(18,8),
    source VARCHAR(20) NOT NULL,
    exchange_timestamp BIGINT,
    collection_timestamp TIMESTAMP,
    is_aggressive BOOLEAN,
    price_impact_bps DECIMAL(8,4),
    spread_at_time DECIMAL(8,4),
    -- Partitioning columns
    date DATE NOT NULL,
    hour INTEGER NOT NULL
) PARTITION BY (coin, date, hour);

-- Indexes for performance
CREATE INDEX idx_trades_timestamp ON trades_unified(timestamp);
CREATE INDEX idx_trades_coin_time ON trades_unified(coin, timestamp);
CREATE INDEX idx_trades_hash ON trades_unified(hash);
```

#### **Query Performance Targets**
```yaml
Query_Performance:
  Point_Queries:
    Latency: "<10ms"
    Example: "SELECT * FROM trades WHERE hash = '0x...'"

  Time_Range_Queries:
    Latency: "<100ms for 1 hour of data"
    Example: "SELECT * FROM trades WHERE coin = 'BTC' AND timestamp BETWEEN ... "

  Aggregation_Queries:
    Latency: "<500ms for 1 day of data"
    Example: "SELECT coin, SUM(notional_value) FROM trades GROUP BY coin"

  Complex_Analytics:
    Latency: "<2 seconds for 1 week of data"
    Example: "Market microstructure analysis with joins"
```

### **Metrics Computation**

#### **Real-time Metrics (1-minute windows)**
```python
RealTimeMetrics = {
    "volume_metrics": [
        "volume_buy", "volume_sell", "volume_total",
        "trade_count_buy", "trade_count_sell", "trade_count_total"
    ],
    "price_metrics": [
        "price_open", "price_high", "price_low", "price_close",
        "vwap", "price_change_percent"
    ],
    "microstructure_metrics": [
        "avg_trade_size", "aggressive_buy_ratio",
        "price_impact_avg_bps", "spread_avg_bps",
        "large_trade_threshold", "large_trade_count"
    ],
    "liquidity_metrics": [
        "bid_ask_spread", "depth_1pct", "depth_5pct",
        "order_flow_imbalance", "effective_spread"
    ]
}
```

#### **Historical Aggregations**
```python
AggregationLevels = {
    "1min": "Real-time sliding window",
    "5min": "Computed every minute",
    "15min": "Computed every 5 minutes",
    "1hour": "Computed every 15 minutes",
    "1day": "Computed every hour",
    "1week": "Computed daily",
    "1month": "Computed weekly"
}
```

---

## 🔍 **Monitoring & Observability**

### **Health Metrics**

#### **System Health Indicators**
```python
HealthMetrics = {
    "websocket": {
        "connection_status": "boolean",
        "last_message_time": "timestamp",
        "messages_per_second": "float",
        "reconnection_count": "integer",
        "error_rate": "percentage"
    },
    "storage": {
        "disk_usage_percent": "percentage",
        "write_latency_ms": "float",
        "write_errors_count": "integer",
        "compression_ratio": "float"
    },
    "processing": {
        "etl_queue_size": "integer",
        "processing_latency_ms": "float",
        "throughput_records_per_sec": "float",
        "error_rate": "percentage"
    },
    "queries": {
        "query_latency_p95_ms": "float",
        "concurrent_queries": "integer",
        "cache_hit_rate": "percentage",
        "slow_queries_count": "integer"
    }
}
```

#### **Alerting Thresholds**
```yaml
Alerts:
  Critical:
    - WebSocket disconnected > 1 minute
    - Storage disk usage > 90%
    - Processing queue > 100k records
    - Query latency p95 > 1 second

  Warning:
    - Message rate < 50% of normal
    - ETL latency > 30 seconds
    - Error rate > 1%
    - Memory usage > 80%

  Info:
    - New coin detected
    - Processing milestone reached
    - Performance benchmark updated
```

### **Logging Specifications**

#### **Log Levels & Format**
```python
LoggingConfig = {
    "level": "INFO",
    "format": "%(timestamp)s [%(level)s] %(component)s: %(message)s",
    "rotation": "daily",
    "retention": "30 days",
    "structured": True  # JSON format
}

LoggingLevels = {
    "DEBUG": "Detailed WebSocket messages, SQL queries",
    "INFO": "Connection events, processing milestones",
    "WARNING": "Retry attempts, performance degradation",
    "ERROR": "Connection failures, processing errors",
    "CRITICAL": "System down, data loss events"
}
```

---

## 🧪 **Testing Specifications**

### **Test Coverage Requirements**

#### **Unit Tests (Target: >90%)**
```python
UnitTestCategories = {
    "data_validation": "Schema validation, type checking",
    "websocket_handling": "Connection, message parsing",
    "storage_operations": "Read/write, compression",
    "etl_processing": "Data transformation, deduplication",
    "query_engine": "SQL generation, result formatting",
    "error_handling": "Exception scenarios, recovery"
}
```

#### **Integration Tests**
```python
IntegrationTestScenarios = {
    "end_to_end": "WebSocket → Storage → Query",
    "error_recovery": "Connection drops, storage failures",
    "performance": "Load testing, stress testing",
    "data_consistency": "Multi-source data validation",
    "api_compatibility": "Hyperliquid API changes",
    "deployment": "Production environment validation"
}
```

### **Performance Benchmarks**

#### **Baseline Measurements**
```yaml
Benchmarks:
  Data_Collection:
    Target: "10,000 trades/second"
    Test: "Simulate high-volume trading periods"

  Storage_Performance:
    Target: "<100ms write latency"
    Test: "Concurrent writes from 20 workers"

  Query_Performance:
    Target: "<1 second for complex queries"
    Test: "1 week historical analysis"

  Memory_Usage:
    Target: "<16GB peak usage"
    Test: "24-hour continuous operation"

  CPU_Utilization:
    Target: "<80% sustained"
    Test: "Peak trading hours simulation"
```

---

## 🔐 **Security Specifications**

### **Credential Management**

#### **API Key Security**
```python
SecurityRequirements = {
    "storage": "Environment variables or secure vault",
    "transmission": "TLS 1.3 minimum",
    "access_control": "Principle of least privilege",
    "rotation": "Monthly API key rotation",
    "monitoring": "API usage tracking and alerts",
    "backup": "Encrypted credential backups"
}
```

#### **Data Protection**
```yaml
Data_Security:
  At_Rest:
    - Disk encryption (AES-256)
    - Secure file permissions (600)
    - Access logging

  In_Transit:
    - TLS encryption for all API calls
    - WebSocket secure connections (WSS)
    - Verified certificate chains

  Processing:
    - Memory encryption where available
    - Secure deletion of temporary files
    - Audit trail for all operations
```

---

## 📋 **Deployment Specifications**

### **Environment Requirements**

#### **Production Environment**
```yaml
Production:
  OS: "Ubuntu 22.04 LTS or RHEL 8+"
  Python: "3.11+"
  Memory: "32GB minimum, 64GB recommended"
  CPU: "16 cores minimum, 32 cores recommended"
  Storage: "2TB NVMe SSD minimum"
  Network: "1 Gbps, <10ms latency to exchanges"

Development:
  OS: "Any modern Linux/macOS"
  Python: "3.11+"
  Memory: "16GB minimum"
  CPU: "8 cores minimum"
  Storage: "500GB SSD minimum"
  Network: "100 Mbps minimum"
```

#### **Container Specifications**
```dockerfile
# Base image
FROM python:3.11-slim

# System dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    liblz4-dev \
    && rm -rf /var/lib/apt/lists/*

# Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Resource limits
ENV PYTHONUNBUFFERED=1
ENV MAX_WORKERS=20
ENV MEMORY_LIMIT=16G
```

---

## 🎯 **Validation & Acceptance Criteria**

### **Functional Requirements**
- [ ] **Real-time data collection** for 20+ coins simultaneously
- [ ] **Historical data integration** via API and inference
- [ ] **Sub-second query performance** for analytics
- [ ] **99.9% uptime** with automatic recovery
- [ ] **Comprehensive monitoring** and alerting

### **Performance Requirements**
- [ ] **<100ms** end-to-end latency
- [ ] **>10K trades/second** throughput
- [ ] **>90% compression** efficiency
- [ ] **<16GB memory** usage sustained
- [ ] **<1 second** complex query responses

### **Quality Requirements**
- [ ] **>90% test coverage** (unit + integration)
- [ ] **Zero data loss** during normal operations
- [ ] **Automatic failover** in <30 seconds
- [ ] **Complete audit trail** for all operations
- [ ] **Security compliance** with best practices

---

*These technical specifications provide the detailed foundation for implementing the Hyperliquid trades collection system. All requirements are based on proven implementations and industry best practices.*