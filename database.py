import sqlite3
from datetime import datetime

DB_NAME = "crypto_history.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            coin TEXT NOT NULL,
            price REAL NOT NULL,
            change_24h REAL,
            timestamp TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def save_prices(data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for coin, info in data.items():
        cursor.execute(
            "INSERT INTO prices (coin, price, change_24h, timestamp) VALUES (?, ?, ?, ?)",
            (coin, info["usd"], info.get("usd_24h_change", 0), now)
        )
    conn.commit()
    conn.close()

def get_coin_history(coin, limit=10):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT timestamp, price FROM prices WHERE coin = ? ORDER BY id DESC LIMIT ?",
        (coin, limit)
    )
    rows = cursor.fetchall()
    conn.close()
    return list(reversed(rows))

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")
