import requests
import psycopg2
import os
from datetime import datetime, timezone

DB_CONN = os.getenv("DB_CONN")

def fetch_stock_data():
    """Fetch mock data from DummyJSON."""
    try:
        url = "https://dummyjson.com/products/1"
        r = requests.get(url, timeout=10)
        r.raise_for_status()

        data = r.json()

        return {
            "symbol": data["title"][:10],   # fit in varchar(10)
            "price": float(data["price"]),
            "open": float(data["price"]),
            "high": float(data["price"]),
            "low": float(data["price"]),
            "volume": int(data["stock"]),
            "timestamp": datetime.now(timezone.utc)
        }

    except Exception as e:
        print("Fetch failed:", e)
        return None


def store_to_db(record):
    if record is None:
        print("No data to store.")
        return

    try:
        conn = psycopg2.connect(DB_CONN)
        cur = conn.cursor()

        query = """
            INSERT INTO stock_prices (symbol, price, open, high, low, volume, timestamp)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (symbol, timestamp)
            DO UPDATE SET price = EXCLUDED.price,
                          open = EXCLUDED.open,
                          high = EXCLUDED.high,
                          low = EXCLUDED.low,
                          volume = EXCLUDED.volume;
        """

        cur.execute(query, (
            record["symbol"],
            record["price"],
            record["open"],
            record["high"],
            record["low"],
            record["volume"],
            record["timestamp"]
        ))

        conn.commit()
        cur.close()
        conn.close()
        print("DB update successful")

    except Exception as e:
        print("DB update failed:", e)


if __name__ == "__main__":
    data = fetch_stock_data()
    store_to_db(data)
