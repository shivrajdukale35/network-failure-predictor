
from pathlib import Path
import joblib
import pandas as pd
import math

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "failure_model.pkl"


class NetworkPredictor:

    def __init__(self):
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Model missing. Train model first."
            )

        bundle = joblib.load(MODEL_PATH)
        self.model = bundle["model"]
        self.features = bundle["features"]

    def predict(self, metrics):

        if set(metrics) != set(self.features):
            raise ValueError("Invalid metrics")

        values = [metrics[name] for name in self.features]

        if any(
            isinstance(v, bool)
            or not isinstance(v, (int, float))
            or not math.isfinite(v)
            or v < 0
            for v in values
        ):
            raise ValueError("Invalid metric values")

        data = pd.DataFrame(
            [values], columns=self.features
        )

        prediction = int(self.model.predict(data)[0])
        probabilities = self.model.predict_proba(data)[0]

        classes = list(self.model.classes_)

        return {
            "prediction": (
                "Failure Risk" if prediction == 1 else "Normal"
            ),
            "failure_probability": round(
                float(probabilities[classes.index(1)]) * 100, 2
            ),
            "prediction_window": "Next 5 minutes"
        }
