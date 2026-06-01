# Binance Futures Testnet Trading Bot

A lightweight Python trading bot for Binance Futures Testnet (USDT-M) built with a clean CLI, structured code, and robust logging.

## What makes this project stand out

- Interactive CLI with prompts and validation messages
- Structured layers: API client, order builder, validators, and logging
- Supports MARKET, LIMIT, and bonus STOP_LIMIT orders
- Logs request/response details to `logs/trading_bot.log`
- Environment variable support for credentials

## Setup

1. Create a Python 3.9+ virtual environment.
2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Set Binance Futures Testnet credentials:

```bash
set BINANCE_API_KEY=your_testnet_api_key
set BINANCE_API_SECRET=your_testnet_api_secret
```

## Run examples

### Market order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

### Limit order

```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 42000
```

### Stop-Limit order (bonus)

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type STOP_LIMIT --quantity 0.001 --price 42000 --stop-price 41900
```

## Assumptions

- The application is designed for the Binance Futures Testnet environment.
- Credentials may be provided via environment variables or CLI options.
- The `STOP_LIMIT` order type is mapped to Binance Futures stop order behavior with `STOP` type.

## Logs

- Main application log: `logs/trading_bot.log`
- Sample order logs are available in `logs/market_order.log` and `logs/limit_order.log`

## Notes

- This implementation uses direct REST API calls via `httpx` instead of a third-party Binance wrapper.
- It includes clear output summaries and error handling for invalid input, API failures, and network issues.
