from pathlib import Path
ROOT = Path(__file__).resolve().parent
DB = ROOT / "pipeline.db"
MODEL = ROOT / "model.joblib"
FEATURES = ("sepal_length", "sepal_width", "petal_length", "petal_width")
