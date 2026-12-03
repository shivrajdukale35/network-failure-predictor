
from pathlib import Path
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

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

def train():

    if not DATA_FILE.exists():
        raise FileNotFoundError("Generate dataset first")

    df = pd.read_csv(DATA_FILE)

    X = df[FEATURES]
    y = df["failure_within_5m"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2,
        random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        class_weight="balanced",
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(classification_report(y_test, predictions))

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump({
        "model": model,
        "features": FEATURES
    }, MODEL_FILE)

    print("Model trained and saved successfully!")


if __name__ == "__main__":
    train()
