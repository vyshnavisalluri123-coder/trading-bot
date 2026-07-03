# Binance Futures Demo Trading Bot

A Python CLI application that places MARKET and LIMIT orders on the Binance Futures Demo/Testnet using the Binance Futures REST API.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command-line interface using argparse
- Input validation
- Logging of API requests and responses
- Error handling
- Modular project structure

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Requirements

- Python 3.10+
- Binance Demo Futures Account
- Binance Demo Futures API Key & Secret

---

## Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
cd trading_bot
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

---

## How to Run

### MARKET BUY Order

```bash
python cli.py --symbol BTCUSDC --side BUY --type MARKET --quantity 0.002
```

### LIMIT SELL Order

```bash
python cli.py --symbol BTCUSDC --side SELL --type LIMIT --quantity 0.002 --price 200000
```

---

## Example Output

### MARKET Order

```
========== ORDER REQUEST ==========

Symbol     : BTCUSDC
Side       : BUY
Type       : MARKET
Quantity   : 0.002

===================================

✅ Order Placed Successfully!

Order ID      : 660873129
Status        : FILLED
Executed Qty  : 0.002
```

### LIMIT Order

```
========== ORDER REQUEST ==========

Symbol     : BTCUSDC
Side       : SELL
Type       : LIMIT
Quantity   : 0.002
Price      : 200000

===================================

✅ Order Placed Successfully!

Order ID      : 660874487
Status        : NEW
Executed Qty  : 0.000
```

---

## Logging

All API requests, responses, and errors are logged to:

```
logs/trading.log
```

---

## Error Handling

The application handles:

- Invalid symbol
- Invalid side
- Invalid order type
- Invalid quantity
- Missing price for LIMIT orders
- Network errors
- Binance API errors

---

## Assumptions

- Uses Binance Demo Futures REST API.
- User has a valid Binance Demo Futures API key.
- Internet connection is available.
- Trading symbol exists on Binance Demo Futures.

---

## Technologies Used

- Python 3
- Requests
- python-dotenv
- argparse
- logging
- HMAC SHA256 authentication

---

## Author

Vyshnavi Salluri