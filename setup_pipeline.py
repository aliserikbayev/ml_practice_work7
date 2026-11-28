import sqlite3
from contextlib import closing
import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from config import DB, MODEL

def setup(db=DB, model_path=MODEL):
    X, y = load_iris(return_X_y=True)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = RandomForestClassifier(n_estimators=50, random_state=42, n_jobs=1)
    model.fit(X_train, y_train)
    joblib.dump(model, model_path)
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute("PRAGMA foreign_keys=ON")
        conn.execute("""CREATE TABLE IF NOT EXISTS input_data (
            id INTEGER PRIMARY KEY,
            sepal_length REAL NOT NULL, sepal_width REAL NOT NULL,
            petal_length REAL NOT NULL, petal_width REAL NOT NULL
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY,
            input_id INTEGER NOT NULL REFERENCES input_data(id),
            prediction INTEGER NOT NULL,
            prediction_timestamp TEXT NOT NULL
        )""")
        conn.executemany(
            "INSERT OR IGNORE INTO input_data VALUES (?, ?, ?, ?, ?)",
            [(i, *map(float, row)) for i, row in enumerate(X_test, 1)]
        )
    print(f"Model trained; held-out accuracy: {model.score(X_test, y_test):.3f}")
    print(f"Database ready: {db}")

if __name__ == "__main__":
    setup()
