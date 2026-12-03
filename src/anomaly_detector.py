
"""
Network Failure Predictor
Machine learning anomaly detection engine.
"""

from sklearn.ensemble import IsolationForest
import numpy as np


class NetworkAnomalyDetector:

    def __init__(self, contamination=0.1):
        self.model = IsolationForest(
            n_estimators=150,
            contamination=contamination,
            random_state=42
        )
        self.is_trained = False

    def train(self, historical_data):
        """Train using historical network metrics."""

        data = np.asarray(historical_data, dtype=float)

        if data.ndim != 2 or data.shape[1] != 3:
            raise ValueError(
                "Expected rows with latency, jitter, failure rate"
            )

        if len(data) < 10:
            raise ValueError("At least 10 samples are required")

        if not np.isfinite(data).all():
            raise ValueError("Training data must contain finite values")

        if np.any(data < 0):
            raise ValueError("Network metrics cannot be negative")

        self.model.fit(data)
        self.is_trained = True

    def detect(self, current_metrics):
        """Detect abnormal network behavior."""

        if not self.is_trained:
            raise RuntimeError("Train the model before detection")

        data = np.asarray(current_metrics, dtype=float)

        if data.shape != (3,) or not np.isfinite(data).all():
            raise ValueError(
                "Expected three finite values: latency, jitter, failure rate"
            )

        if np.any(data < 0):
            raise ValueError("Network metrics cannot be negative")

        prediction = self.model.predict([data])[0]
        score = self.model.decision_function([data])[0]

        return {
            "status": "Normal" if prediction == 1 else "Anomaly",
            "anomaly_score": round(float(score), 4)
        }


if __name__ == "__main__":

    historical_data = [
        [20, 2, 0],
        [25, 3, 0],
        [22, 2, 1],
        [30, 4, 0],
        [28, 3, 1],
        [24, 2, 0],
        [35, 5, 1],
        [32, 4, 0],
        [26, 3, 0],
        [29, 4, 1],
        [23, 2, 0],
        [31, 3, 1]
    ]

    detector = NetworkAnomalyDetector()
    detector.train(historical_data)

    current = [250, 65, 15]

    print(detector.detect(current))
