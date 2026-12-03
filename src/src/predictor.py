
from pathlib import Path
import joblib
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "failure_model.pkl"


class NetworkPredictor:

    def __init__(self):
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Model missing. Train the model first."
            )

        bundle = joblib.load(MODEL_PATH)

        self.model = bundle["model"]
        self.features = bundle["features"]

    def predict(self, metrics):

        if set(metrics) != set(self.features):
            raise ValueError("Invalid network metrics")

        values = [metrics[name] for name in self.features]

        if any(
            not isinstance(v, (int, float))
            or isinstance(v, bool)
            or not pd.notna(v)
            or v < 0
            for v in values
        ):
            raise ValueError("Metrics must be finite and non-negative")

        data = pd.DataFrame(
            [values],
            columns=self.features
        )

        prediction = int(self.model.predict(data)[0])
        probabilities = self.model.predict_proba(data)[0]

        classes = list(self.model.classes_)
        failure_probability = float(
            probabilities[classes.index(1)]
        )

        return {
            "prediction": (
                "Failure Risk" if prediction == 1 else "Normal"
            ),
            "failure_probability": round(
                failure_probability * 100, 2
            ),
            "prediction_window": "Next 5 minutes"
        }
