# 🚀 Crypto Pulse Tracker v1.0

A modular Python CLI application that fetches live cryptocurrency prices, stores historical data in a local SQLite database, visualizes price changes with ASCII charts, and triggers real-time price alerts.

## ✨ Features
- **Live Market Data:** Fetches real-time USD prices and 24h percentage changes for Bitcoin, Ethereum, Solana, and Toncoin via the CoinGecko REST API.
- **SQLite Storage:** Automatically logs every price check with timestamps into `crypto_history.db`.
- **ASCII Price Charts:** Displays historical price trends directly in the terminal.
- **Live Price Alerts:** Monitors a chosen cryptocurrency in real time and alerts when it crosses a target price.

## 🛠️ Project Structure
- `main.py` — Interactive CLI menu, ASCII chart renderer, and alert system.
- `api.py` — CoinGecko API client with network error handling.
- `database.py` — SQLite database initialization and query functions.
- `requirements.txt` — Project dependencies.

## 🚀 How to Run
1. Install dependencies:
   pip install -r requirements.txt
2. Run the application:
py main.py