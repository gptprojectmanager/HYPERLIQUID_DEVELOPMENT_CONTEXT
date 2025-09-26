# 📚 Hyperliquid Python SDK - Complete Documentation

## 🎯 **Overview**

The Hyperliquid Python SDK is the official library for interacting with the Hyperliquid exchange API. It provides comprehensive functionality for trading, data retrieval, and WebSocket subscriptions.

**Repository**: https://github.com/hyperliquid-dex/hyperliquid-python-sdk

---

## 🚀 **Installation & Setup**

### **Quick Installation**
```bash
pip install hyperliquid-python-sdk
```

### **Development Setup**
```bash
# Install Poetry (specific version for compatibility)
curl -sSL https://install.python-poetry.org | POETRY_VERSION=1.4.1 python3 -

# Set Python version (requires Python 3.10 exactly)
brew install python@3.10 && poetry env use /opt/homebrew/Cellar/python@3.10/3.10.16/bin/python3.10

# Install dependencies
make install
```

### **Requirements**
- **Python 3.10** (exactly - some dependencies have issues on 3.11)
- **Poetry** for dependency management
- **Git** for version control

---

## 🔧 **Configuration**

### **Basic Configuration**
```bash
# Copy example configuration
cp examples/config.json.example examples/config.json

# Edit configuration
vim examples/config.json
```

### **Configuration File Structure**
```json
{
    "account_address": "0x...",
    "secret_key": "your_private_key_here",
    "is_mainnet": true
}
```

### **API Wallet Setup**
1. Navigate to [Hyperliquid API Management](https://app.hyperliquid.xyz/API)
2. Generate API wallet with descriptive name
3. Authorize API wallet from main wallet
4. Use **main wallet address** as `account_address`
5. Use **API wallet private key** as `secret_key`

---

## 📖 **Core API Classes**

### **Info Class - Data Retrieval**

#### **Basic Usage**
```python
from hyperliquid.info import Info
from hyperliquid.utils import constants

# Initialize Info class
info = Info(constants.TESTNET_API_URL, skip_ws=True)

# Get user state
user_state = info.user_state("0xcd5051944f780a621ee62e39e493c489668acf4d")
print(user_state)
```

#### **WebSocket Subscriptions**
```python
from hyperliquid.info import Info
from hyperliquid.utils import constants

# Initialize with WebSocket support
info = Info(constants.MAINNET_API_URL)

# Subscribe to different data types
info.subscribe({"type": "allMids"}, callback_function)
info.subscribe({"type": "l2Book", "coin": "ETH"}, callback_function)
info.subscribe({"type": "trades", "coin": "BTC"}, callback_function)
info.subscribe({"type": "userEvents", "user": address}, callback_function)
```

### **Exchange Class - Trading Operations**

#### **Basic Order Placement**
```python
from hyperliquid.exchange import Exchange
from hyperliquid.utils import constants

exchange = Exchange(constants.MAINNET_API_URL)

# Place limit order
result = exchange.order(
    coin="ETH",
    is_buy=True,
    sz=0.1,
    limit_px=2500.0
)
```

---

## 🔌 **WebSocket Subscriptions**

### **Supported Subscription Types**

#### **Market Data Subscriptions**
```python
# All mid prices
info.subscribe({"type": "allMids"}, callback)

# Order book (L2)
info.subscribe({"type": "l2Book", "coin": "ETH"}, callback)

# Trade data
info.subscribe({"type": "trades", "coin": "BTC"}, callback)

# Best bid/offer
info.subscribe({"type": "bbo", "coin": "BTC"}, callback)

# Candle data
info.subscribe({"type": "candle", "coin": "ETH", "interval": "1m"}, callback)

# Asset context (funding, OI, etc.)
info.subscribe({"type": "activeAssetCtx", "coin": "BTC"}, callback)
```

#### **User-Specific Subscriptions**
```python
# User events (fills, liquidations, etc.)
info.subscribe({"type": "userEvents", "user": address}, callback)

# User fills
info.subscribe({"type": "userFills", "user": address}, callback)

# Order updates
info.subscribe({"type": "orderUpdates", "user": address}, callback)

# Funding updates
info.subscribe({"type": "userFundings", "user": address}, callback)

# Non-funding ledger updates
info.subscribe({"type": "userNonFundingLedgerUpdates", "user": address}, callback)

# Web data
info.subscribe({"type": "webData2", "user": address}, callback)

# Active asset data
info.subscribe({"type": "activeAssetData", "user": address, "coin": "BTC"}, callback)
```

### **WebSocket Implementation Example**
```python
import example_utils
from hyperliquid.utils import constants

def trade_callback(message):
    """Handle trade data"""
    if message.get("channel") == "trades":
        trades = message.get("data", [])
        for trade in trades:
            print(f"Trade: {trade['coin']} {trade['side']} {trade['sz']} @ {trade['px']}")

def main():
    address, info, _ = example_utils.setup(constants.MAINNET_API_URL)

    # Subscribe to trades for multiple coins
    info.subscribe({"type": "trades", "coin": "BTC"}, trade_callback)
    info.subscribe({"type": "trades", "coin": "ETH"}, trade_callback)

    # Keep connection alive
    import time
    while True:
        time.sleep(1)

if __name__ == "__main__":
    main()
```

---

## 💾 **Data Structures & Types**

### **Trade Data Structure**
```python
{
    "coin": "BTC",
    "side": "B",  # "B" for buy, "S" for sell
    "px": "45000.0",  # Price
    "sz": "0.1",      # Size
    "hash": "0x...",  # Transaction hash
    "time": 1640995200000,  # Timestamp in milliseconds
    "tid": 123456789  # Trade ID
}
```

### **Order Book Structure**
```python
{
    "coin": "ETH",
    "levels": [
        [  # Bids (buying interest)
            {"px": "2499.0", "sz": "1.5", "n": 1},
            {"px": "2498.0", "sz": "2.0", "n": 2}
        ],
        [  # Asks (selling interest)
            {"px": "2501.0", "sz": "1.0", "n": 1},
            {"px": "2502.0", "sz": "0.5", "n": 1}
        ]
    ],
    "time": 1640995200000
}
```

### **User State Structure**
```python
{
    "assetPositions": [
        {
            "position": {
                "coin": "ETH",
                "entryPx": "2500.0",
                "leverage": {"type": "cross", "value": 10},
                "liquidationPx": "2250.0",
                "positionValue": "2500.0",
                "szi": "1.0",  # Size
                "unrealizedPnl": "50.0"
            }
        }
    ],
    "marginSummary": {
        "accountValue": "10000.0",
        "totalMarginUsed": "250.0"
    }
}
```

---

## 🔄 **API Endpoints**

### **Info Endpoints**

#### **Market Data**
```python
# Get all mids
all_mids = info.all_mids()

# Get meta information
meta = info.meta()

# Get perpetual contexts
perp_contexts = info.perpetual_asset_contexts()

# Get user state
user_state = info.user_state(address)

# Get open orders
open_orders = info.open_orders(address)

# Get user fills
fills = info.user_fills(address)
```

#### **Historical Data**
```python
# Get candle data
candles = info.candle_snapshot(
    coin="BTC",
    interval="1h",
    startTime=1640995200000,
    endTime=1641081600000
)

# Get funding history
funding = info.funding_history(
    coin="ETH",
    startTime=1640995200000
)
```

### **Exchange Endpoints**

#### **Order Management**
```python
# Place order
order_result = exchange.order(
    coin="BTC",
    is_buy=True,
    sz=0.1,
    limit_px=45000.0,
    order_type={"limit": {"tif": "Gtc"}}
)

# Cancel order
cancel_result = exchange.cancel(
    coin="BTC",
    oid=12345
)

# Modify order
modify_result = exchange.modify(
    coin="BTC",
    oid=12345,
    order={"limit": {"px": "46000.0", "sz": "0.2", "tif": "Gtc"}}
)
```

#### **Account Management**
```python
# Update leverage
leverage_result = exchange.update_leverage(
    coin="ETH",
    is_cross=True,
    leverage=10
)

# Transfer between spot and perp
transfer_result = exchange.spot_user_state_to_perp(
    usd=1000.0
)

# Withdraw
withdraw_result = exchange.withdraw(
    destination="0x...",
    amount="100.0"
)
```

---

## 🧪 **Testing & Development**

### **Available Make Commands**
```bash
# Show all available commands
make help

# Install dependencies
make install

# Run tests
make test

# Run linting
make lint

# Run pre-commit hooks
make pre-commit

# Run specific hook
make pre-commit hook=black

# Install additional types for MyPy
make install-types

# Update dependencies
make lockfile-update

# Fully regenerate lockfile
make lockfile-update-full

# Update dev dependencies
make update-dev-deps

# Download Poetry
make poetry-download
```

### **Running Examples**
```bash
# Setup configuration
cp examples/config.json.example examples/config.json
vim examples/config.json

# Run basic examples
python examples/basic_order.py
python examples/basic_ws.py
python examples/basic_market_order.py
```

### **Test Structure**
```
tests/
├── unit/           # Unit tests
├── integration/    # Integration tests
└── fixtures/       # Test data
```

---

## 🌐 **Constants & Configuration**

### **API URLs**
```python
from hyperliquid.utils import constants

# Mainnet
constants.MAINNET_API_URL  # "https://api.hyperliquid.xyz"

# Testnet
constants.TESTNET_API_URL  # "https://api.hyperliquid-testnet.xyz"
```

### **WebSocket URLs**
```python
# Mainnet WebSocket
"wss://api.hyperliquid.xyz/ws"

# Testnet WebSocket
"wss://api.hyperliquid-testnet.xyz/ws"
```

---

## 🚨 **Error Handling**

### **Common Error Patterns**
```python
try:
    result = exchange.order(
        coin="BTC",
        is_buy=True,
        sz=0.1,
        limit_px=45000.0
    )

    if result["status"] == "ok":
        print(f"Order placed: {result}")
    else:
        print(f"Order failed: {result}")

except Exception as e:
    print(f"API Error: {e}")
```

### **WebSocket Error Handling**
```python
def error_handler(error):
    print(f"WebSocket error: {error}")
    # Implement reconnection logic

def connection_lost():
    print("Connection lost, attempting reconnection...")
    # Implement reconnection logic

# WebSocket with error handling
info = Info(constants.MAINNET_API_URL)
info.subscribe({"type": "trades", "coin": "BTC"}, callback)
```

---

## 🔐 **Security Best Practices**

### **API Key Management**
```python
import os
from pathlib import Path

# Use environment variables
config = {
    "account_address": os.getenv("HYPERLIQUID_ACCOUNT_ADDRESS"),
    "secret_key": os.getenv("HYPERLIQUID_SECRET_KEY"),
    "is_mainnet": os.getenv("HYPERLIQUID_IS_MAINNET", "true").lower() == "true"
}

# Secure file permissions
config_path = Path("config.json")
if config_path.exists():
    os.chmod(config_path, 0o600)  # Read/write for owner only
```

### **Private Key Security**
- **Never commit** private keys to version control
- **Use environment variables** or secure vaults
- **Restrict file permissions** on configuration files
- **Use dedicated API wallets** with limited permissions
- **Monitor API usage** regularly

---

## 📊 **Performance Optimization**

### **WebSocket Performance**
```python
# Skip WebSocket for info-only operations
info = Info(constants.MAINNET_API_URL, skip_ws=True)

# Use connection pooling for multiple subscriptions
info = Info(constants.MAINNET_API_URL)
info.subscribe({"type": "trades", "coin": "BTC"}, callback)
info.subscribe({"type": "trades", "coin": "ETH"}, callback)
# Better than creating multiple Info instances
```

### **Rate Limiting**
```python
import time

# Implement rate limiting for API calls
def rate_limited_api_call():
    time.sleep(0.1)  # 100ms between calls
    return info.user_state(address)

# Batch operations when possible
coins = ["BTC", "ETH", "SOL"]
all_mids = info.all_mids()  # Get all at once
for coin in coins:
    mid_price = all_mids.get(coin)
```

---

## 🐛 **Troubleshooting**

### **Common Issues**

#### **Python Version Compatibility**
```bash
# Check Python version
python --version

# Should be Python 3.10.x
# Install correct version if needed
brew install python@3.10
poetry env use python3.10
```

#### **WebSocket Connection Issues**
```python
# Test WebSocket connectivity
import websockets
import asyncio

async def test_ws():
    try:
        async with websockets.connect("wss://api.hyperliquid.xyz/ws") as ws:
            print("WebSocket connection successful")
    except Exception as e:
        print(f"WebSocket connection failed: {e}")

asyncio.run(test_ws())
```

#### **Authentication Issues**
```python
# Verify configuration
def verify_config():
    config = load_config()

    # Check address format
    if not config["account_address"].startswith("0x"):
        print("Invalid account address format")

    # Check key length
    if len(config["secret_key"]) < 64:
        print("Invalid private key length")

    print("Configuration verified")
```

### **Debug Mode**
```python
import logging

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)

# SDK will output detailed logs
info = Info(constants.MAINNET_API_URL)
```

---

## 📚 **Additional Resources**

### **Official Documentation**
- **Hyperliquid Docs**: https://hyperliquid.gitbook.io/hyperliquid-docs/
- **API Reference**: https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api
- **WebSocket Guide**: https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/websocket

### **Community Resources**
- **GitHub Repository**: https://github.com/hyperliquid-dex/hyperliquid-python-sdk
- **Issues & Support**: https://github.com/hyperliquid-dex/hyperliquid-python-sdk/issues
- **Discussions**: GitHub Discussions tab

### **Code Examples**
- **Basic Examples**: `examples/` directory in repository
- **Advanced Examples**: Community contributions
- **Integration Examples**: Third-party implementations

---

## 🏗️ **Build & Release**

### **Building from Source**
```bash
# Clone repository
git clone https://github.com/hyperliquid-dex/hyperliquid-python-sdk.git
cd hyperliquid-python-sdk

# Install dependencies
make install

# Run tests
make test

# Build package
poetry build
```

### **Release Process**
```bash
# Version bump
poetry version <version>

# Commit changes
git commit -m "Bump version to <version>"
git push

# Create release
github release create

# Publish to PyPI
poetry publish --build
```

---

## 📝 **Citation**

If using this SDK in academic or commercial projects:

```bibtex
@misc{hyperliquid-python-sdk,
  author = {Hyperliquid},
  title = {SDK for Hyperliquid API trading with Python.},
  year = {2024},
  publisher = {GitHub},
  journal = {GitHub repository},
  howpublished = {\url{https://github.com/hyperliquid-dex/hyperliquid-python-sdk}}
}
```

---

## 🎯 **Quick Reference**

### **Essential Imports**
```python
from hyperliquid.info import Info
from hyperliquid.exchange import Exchange
from hyperliquid.utils import constants
import example_utils
```

### **Basic Setup Pattern**
```python
# Setup for data access
info = Info(constants.MAINNET_API_URL)

# Setup for trading
address, info, exchange = example_utils.setup(constants.MAINNET_API_URL)
```

### **Common Operations**
```python
# Get market data
all_mids = info.all_mids()
user_state = info.user_state(address)

# Place order
result = exchange.order(coin="BTC", is_buy=True, sz=0.1, limit_px=45000.0)

# Subscribe to trades
info.subscribe({"type": "trades", "coin": "BTC"}, callback_function)
```

---

*This documentation provides comprehensive coverage of the Hyperliquid Python SDK. For the most up-to-date information, always refer to the official repository and documentation.*