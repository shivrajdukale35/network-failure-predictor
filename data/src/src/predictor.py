
"""
Network Failure Predictor
Prediction engine using trained Random Forest model.
"""

from pathlib import Path
import joblib
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "failure_model.pkl"


class NetworkPredictor:

    def __init__(self):
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Trained model not found. Run src/train_model.py first."
            )

        bundle = joblib.load(MODEL_PATH)

        self.model = bundle["model"]
        self.features = bundle["features"]

    def predict(self, metrics):

        if set(metrics) != set(self.features):
            raise ValueError(
                f"Expected exactly these features: {self.features}"
            )

        data = pd.DataFrame(
            [[metrics[name] for name in self.features]],
            columns=self.features
        )

        if not data.apply(
            lambda column: column.map(
                lambda value: pd.notna(value)
                and value >= 0
            )
        ).all().all():
            raise ValueError("Metrics must be finite and non-negative")

        prediction = int(self.model.predict(data)[0])

        probabilities = self.model.predict_proba(data)[0]
        classes = list(self.model.classes_)

        failure_probability = float(
            probabilities[classes.index(1)]
        )

        return {
            "prediction": (
                "Failure Risk"
                if prediction == 1
                else "Normal"
            ),
            "failure_probability": round(
                failure_probability * 100, 2
            ),
            "prediction_window": "Next 5 minutes"
        }


if __name__ == "__main__":

    predictor = NetworkPredictor()

    sample = {
        "latency": 250,
        "jitter": 70,
        "packet_loss": 12,
        "bandwidth_usage": 85,
        "cpu_usage": 95,
        "memory_usage": 90
    }

    print(predictor.predict(sample))
