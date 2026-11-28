import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from datetime import datetime
from setup_pipeline import setup
from batch_predict import run_batch

class PipelineTest(unittest.TestCase):
    def test_setup_and_repeated_batches(self):
        with tempfile.TemporaryDirectory() as tmp:
            db, model = Path(tmp)/"test.db", Path(tmp)/"model.joblib"
            setup(db, model)
            setup(db, model)
            self.assertEqual(run_batch(db, model), 30)
            self.assertEqual(run_batch(db, model), 30)
            with closing(sqlite3.connect(db)) as conn:
                self.assertEqual(conn.execute("SELECT COUNT(*) FROM input_data").fetchone()[0], 30)
                rows = conn.execute("SELECT input_id, prediction, prediction_timestamp FROM predictions").fetchall()
                self.assertEqual(len(rows), 60)
                self.assertEqual(len(set(r[0] for r in rows)), 30)
                for _, label, stamp in rows:
                    self.assertIn(label, (0, 1, 2))
                    self.assertIsNotNone(datetime.fromisoformat(stamp).tzinfo)

if __name__ == "__main__":
    unittest.main()
