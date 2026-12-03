
import numpy as np
import pytest

from src.predictor import NetworkPredictor


class FakeModel:

    classes_ = np.array([0, 1])

    def predict(self, data):
        return np.array([1])

    def predict_proba(self, data):
        return np.array([[0.2, 0.8]])


@pytest.fixture
def predictor():
    instance = NetworkPredictor.__new__(NetworkPredictor)
    instance.model = FakeModel()
    instance.features = [
        "latency",
        "jitter",
        "packet_loss",
        "bandwidth_usage",
        "cpu_usage",
        "memory_usage"
    ]
    return instance


def valid_metrics():
    return {
        "latency": 250,
        "jitter": 70,
        "packet_loss": 12,
        "bandwidth_usage": 85,
        "cpu_usage": 95,
        "memory_usage": 90
    }


def test_failure_prediction(predictor):
    result = predictor.predict(valid_metrics())

    assert result["prediction"] == "Failure Risk"


def test_failure_probability(predictor):
    result = predictor.predict(valid_metrics())

    assert result["failure_probability"] == 80.0


def test_missing_metric(predictor):
    metrics = valid_metrics()
    del metrics["latency"]

    with pytest.raises(ValueError):
        predictor.predict(metrics)


def test_negative_metric(predictor):
    metrics = valid_metrics()
    metrics["latency"] = -10

    with pytest.raises(ValueError):
        predictor.predict(metrics)


def test_extra_metric(predictor):
    metrics = valid_metrics()
    metrics["temperature"] = 40

    with pytest.raises(ValueError):
        predictor.predict(metrics)


def test_nan_metric(predictor):
    metrics = valid_metrics()
    metrics["latency"] = float("nan")

    with pytest.raises(ValueError):
        predictor.predict(metrics)
