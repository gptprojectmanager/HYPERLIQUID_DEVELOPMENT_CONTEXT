# 🧪 Examples & Code References

## 📁 **Directory Structure**

```
examples/
├── README.md                           # This file
├── xml_flatten/                        # Flattened XML representations
│   ├── hyperliquid-historical.xml      # XML flatten of historical data tools
│   └── hyperliquid_L2_lakehouse.xml    # XML flatten of lakehouse architecture
├── repository_code/                    # Key source files
│   ├── hyperliquid-historical/         # CLI tool for downloading L2 data
│   ├── hyperliquid_L2_lakehouse/       # Lakehouse data architecture
│   ├── hyperliquid-realtime-data/      # Production WebSocket implementation
│   └── hyperliquid-python-sdk/         # Official SDK examples
└── prototype_implementations/          # Development prototypes
```

---

## 🎯 **Quick Reference**

### **hyperliquid-historical**
- **Purpose**: CLI tool for downloading historical L2 order book data
- **Key File**: `hyperliquid-historical.py`
- **Features**: Date range downloads, compression, AWS S3 integration

### **hyperliquid_L2_lakehouse**
- **Purpose**: High-performance lakehouse architecture for L2 data
- **Key Files**: `src/raw_to_parquet_ETL.py`, `src/duckdb_queries.py`
- **Features**: Parallel processing, Parquet optimization, analytics

### **hyperliquid-realtime-data**
- **Purpose**: Production-ready WebSocket data collection
- **Key File**: `realtime_data_HL.py`
- **Features**: Multi-asset support, robust error handling, real-time data

### **hyperliquid-python-sdk**
- **Purpose**: Official SDK examples and implementations
- **Key Directory**: `examples/`
- **Features**: API usage patterns, WebSocket subscriptions, trading

---

## 🔧 **XML Flatten Files**

The XML flatten files contain the complete codebase structure of each repository in XML format, generated using `bmad-method flatten`. These files are useful for:

- **AI/LLM analysis** of the complete codebase
- **Code comparison** between different implementations
- **Documentation generation** from source code
- **Pattern analysis** across repositories

### **Generated Statistics**
- **hyperliquid-historical.xml**: 337 files, 2.5 MB, 62,733 lines, ~651k tokens
- **hyperliquid_L2_lakehouse.xml**: 337 files, 2.5 MB, 62,733 lines, ~651k tokens

---

## 🚀 **Usage Examples**

### **Running Historical Data Download**
```bash
cd repository_code/hyperliquid-historical/
python hyperliquid-historical.py --start-date 2024-01-01 --end-date 2024-01-02 --coin BTC
```

### **Using Lakehouse ETL**
```bash
cd repository_code/hyperliquid_L2_lakehouse/src/
python raw_to_parquet_ETL.py --input-dir /data/raw --output-dir /data/processed
```

### **Real-time Data Collection**
```bash
cd repository_code/hyperliquid-realtime-data/
python realtime_data_HL.py --coins BTC,ETH --output-dir /data/realtime
```

### **SDK Examples**
```bash
cd repository_code/hyperliquid-python-sdk/examples/
python basic_ws.py
```

---

## 🏗️ **Development Integration**

These examples serve as the foundation for building the comprehensive trades data collection system. Use them to:

1. **Understand existing patterns** and implementations
2. **Copy proven code** for WebSocket connections and data handling
3. **Reference architecture** decisions and design patterns
4. **Test integrations** before full implementation

### **Recommended Learning Path**
1. Start with **hyperliquid-python-sdk examples** to understand the API
2. Study **hyperliquid-realtime-data** for WebSocket implementation patterns
3. Analyze **hyperliquid_L2_lakehouse** for data storage and processing architecture
4. Reference **hyperliquid-historical** for batch processing patterns

---

## 📊 **Code Analysis Tools**

### **Using XML Flatten Files**
```bash
# Extract specific patterns from XML
grep -n "websocket" xml_flatten/hyperliquid-realtime-data.xml

# Count function definitions
grep -c "<function>" xml_flatten/hyperliquid_L2_lakehouse.xml

# Search for specific imports
grep "import asyncio" xml_flatten/*.xml
```

### **Direct Code Analysis**
```bash
# Find all Python files
find repository_code/ -name "*.py" -type f

# Search for specific patterns
grep -r "WebSocket" repository_code/

# Count lines of code
find repository_code/ -name "*.py" -exec wc -l {} + | tail -1
```

---

## 🔍 **Key Implementation Insights**

### **WebSocket Connection Patterns**
- **Connection management**: Auto-reconnection with exponential backoff
- **Message handling**: Async processing with queue management
- **Error recovery**: Graceful degradation and state recovery

### **Data Storage Patterns**
- **File formats**: Parquet with ZSTD compression for optimal performance
- **Partitioning**: By coin/date/hour for efficient querying
- **Processing**: Parallel ETL with Polars for high throughput

### **API Integration Patterns**
- **Authentication**: Private key signing for API access
- **Rate limiting**: Built-in throttling and backoff
- **Error handling**: Comprehensive exception management

---

*These examples provide the complete reference implementation for building an enterprise-grade Hyperliquid trades data collection system.*