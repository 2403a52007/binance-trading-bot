# Binance Futures Testnet Trading Bot

## Features
- MARKET Orders
- LIMIT Orders
- BUY and SELL support
- CLI arguments
- Logging
- Error handling

## Setup

Install dependencies:

pip install -r requirements.txt

## Run MARKET Order

py cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run LIMIT Order

py cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── README.md
├── requirements.txt
└── trading_bot.log