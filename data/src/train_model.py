
"""
Network Failure Predictor
Historical failure prediction using Random Forest.
"""

import sys
from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "network_history.csv"
MODEL_DIR = ROOT / "models"
MODEL_FILE = MODEL_DIR / "failure_model.pkl"

FEATURES = [
    "latency",
    "jitter",
    "packet_loss",
    "bandwidth_usage",
    "cpu_usage",
    "memory_usage"
]

TARGET = "failure_within_5m"


def load_dataset():
    """Load historical data or generate it if missing."""

    if not DATA_FILE.exists():
        sys.path.insert(0, str(ROOT))
        from data.generate_dataset import main
        main()

    df = pd.read_csv(DATA_FILE)

    required = FEATURES + [TARGET]

    if not set(required).issubset(df.columns):
        raise ValueError("Dataset is missing required columns")

    if df[required].isnull().any().any():
        raise ValueError("Dataset contains missing values")

    if not df[TARGET].isin([0, 1]).all():
        raise ValueError("Target must contain only 0 or 1")

    if df[TARGET].nunique() != 2:
        raise ValueError("Dataset must contain both classes")

    return df


def train():
    df = load_dataset()

    X = df[FEATURES]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        min_samples_split=4,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\nNETWORK FAILURE MODEL EVALUATION")
    print("=" * 40)

    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))

    print(
        "Accuracy:",
        round(accuracy_score(y_test, predictions), 4)
    )

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        target_names=["No Failure", "Failure"],
        zero_division=0
    ))

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        {
            "model": model,
            "features": FEATURES
        },
        MODEL_FILE
    )

    print("\nModel saved:", MODEL_FILE)


if __name__ == "__main__":
    train()
