
import sqlite3


def get_total_sales():
    conn = sqlite3.connect(":memory:")

    try:
        conn.executescript("""
            CREATE TABLE sales (
                id INTEGER PRIMARY KEY,
                amount INTEGER
            );

            INSERT INTO sales (amount)
            VALUES (100), (200), (300);
        """)

        result = conn.execute(
            "SELECT SUM(amount) FROM sales where amount >=200"
        ).fetchone()

        return result[0]

    finally:
        conn.close()


if __name__ == "__main__":
    print("Total sales:", get_total_sales())
