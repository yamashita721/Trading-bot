# Binance Futures Testnet Trading Bot

This is a Python command-line application that allows you to place orders on the Binance Futures Testnet (USDT-M). It is built with a clean, structured design, features comprehensive input validation, thorough error handling, and file-based logging.

## Features

- **Order Types**: Place `MARKET`, `LIMIT`, and `STOP_MARKET` orders (Bonus).
- **Validation**: Strict validation of trading pairs, sides, quantities, and prices.
- **Enhanced UX**: Beautiful terminal output powered by `rich` (Bonus).
- **Logging**: All requests, responses, and errors are logged safely into a local `trading_bot.log` file without cluttering the console.
- **No Heavy SDKs**: Uses minimal dependencies (`requests`) and implements standard HMAC SHA-256 signature authentication from scratch to demonstrate API integration competence.

## Setup Instructions

1. **Install Dependencies**
   It's recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Credentials**
   Set your Binance Testnet API credentials as environment variables.
   
   **Windows (PowerShell):**
   ```powershell
   $env:BINANCE_TESTNET_API_KEY="your_api_key_here"
   $env:BINANCE_TESTNET_API_SECRET="your_api_secret_here"
   ```
   
   **Linux/macOS:**
   ```bash
   export BINANCE_TESTNET_API_KEY="your_api_key_here"
   export BINANCE_TESTNET_API_SECRET="your_api_secret_here"
   ```

## Usage

You can use the CLI to place orders. The bot will automatically present an order summary before sending the request.

### 1. Market Order
Places an order at the current market price.
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 2. Limit Order
Places an order at a specific price. Requires the `--price` argument.
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 80000
```

### 3. Stop Market Order (Bonus)
Triggers a market order when the stop price is hit. Requires the `--stop-price` argument.
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --stop-price 85000
```

## Logs
Detailed logs, including raw JSON requests and responses from the Binance API, are saved to `trading_bot.log` in the root directory.
