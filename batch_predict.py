import sqlite3
from contextlib import closing
from datetime import datetime, timezone
import joblib
from config import DB, MODEL, FEATURES

def run_batch(db=DB, model_path=MODEL):
    model = joblib.load(model_path)
    with closing(sqlite3.connect(db, timeout=30)) as conn, conn:
        conn.execute("PRAGMA foreign_keys=ON")
        rows = conn.execute(
            "SELECT id, " + ", ".join(FEATURES) + " FROM input_data ORDER BY id"
        ).fetchall()
        if not rows:
            return 0
        labels = model.predict([row[1:] for row in rows])
        timestamp = datetime.now(timezone.utc).isoformat()
        conn.executemany(
            "INSERT INTO predictions (input_id, prediction, prediction_timestamp) VALUES (?, ?, ?)",
            [(row[0], int(label), timestamp) for row, label in zip(rows, labels)]
        )
    print(f"{timestamp}: stored {len(rows)} predictions", flush=True)
    return len(rows)

if __name__ == "__main__":
    run_batch()
