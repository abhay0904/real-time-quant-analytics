import sqlite3
import pandas as pd

conn = sqlite3.connect("ticks.db", check_same_thread=False)

conn.execute("""
CREATE TABLE IF NOT EXISTS ticks (
    timestamp INTEGER,
    symbol TEXT,
    price REAL,
    qty REAL
)
""")


def insert_tick(tick):
    conn.execute(
        "INSERT INTO ticks VALUES (?, ?, ?, ?)",
        (tick['timestamp'], tick['symbol'], tick['price'], tick['qty'])
    )
    conn.commit()


def load_ticks(symbol):
    return pd.read_sql(
        "SELECT * FROM ticks WHERE symbol = ?",
        conn,
        params=(symbol,)
    )
