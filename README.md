# Practical Task 7 — Batch Prediction Pipeline

A lightweight scheduled ML pipeline using SQLite, scikit-learn Random Forest and the Iris dataset.

## Setup

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python setup_pipeline.py
python batch_predict.py
python scheduler.py
```

The scheduler runs immediately and then every 300 seconds. Stop with Ctrl+C. For a quick demonstration use `python scheduler.py --interval 10`.

## Architecture

SQLite input_data → batch_predict.py + trained model.joblib → SQLite predictions.
Each input feature has its own column. The model is trained on a stratified training split; only held-out samples are seeded as inputs. Each batch appends timestamped predictions, linked to source rows by input_id. Repeated executions preserve prediction history.

## Verify

```bash
python -m unittest discover -s tests -v
python inspect_db.py
```

Predictions are integer Iris class labels: 0=setosa, 1=versicolor, 2=virginica. Setup prints held-out accuracy. Generated database and model are ignored by Git and recreated locally. No external database or Docker required.
