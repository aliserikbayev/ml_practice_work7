import sqlite3
from contextlib import closing
from config import DB

if __name__ == "__main__":
    with closing(sqlite3.connect(DB)) as conn:
        for table in ("input_data", "predictions"):
            print(table, conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0])
        for row in conn.execute("SELECT * FROM predictions ORDER BY id DESC LIMIT 10"):
            print(row)
