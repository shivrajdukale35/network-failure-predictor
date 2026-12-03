
import pytest

from src.risk_scorer import calculate_risk, normalize


def test_zero_network_metrics():
    result = calculate_risk(0, 0, 0, False)

    assert result["risk_score"] == 0
    assert result["risk_level"] == "LOW"


def test_critical_network_condition():
    result = calculate_risk(300, 100, 20, True)

    assert result["risk_score"] == 100
    assert result["risk_level"] == "CRITICAL"


def test_high_latency():
    result = calculate_risk(150, 0, 0, False)

    assert result["components"]["latency"] == 100


def test_high_packet_failure_rate():
    result = calculate_risk(0, 0, 5, False)

    assert result["components"]["connection_failures"] == 100


def test_anomaly_detection_penalty():
    normal = calculate_risk(0, 0, 0, False)
    anomaly = calculate_risk(0, 0, 0, True)

    assert anomaly["risk_score"] > normal["risk_score"]


def test_invalid_failure_rate():
    with pytest.raises(ValueError):
        calculate_risk(20, 5, 110, False)


def test_negative_latency():
    with pytest.raises(ValueError):
        calculate_risk(-10, 5, 0, False)


def test_negative_jitter():
    with pytest.raises(ValueError):
        calculate_risk(20, -5, 0, False)


def test_normalize_threshold():
    assert normalize(150, 150) == 100


def test_normalize_caps_at_100():
    assert normalize(300, 150) == 100


def test_invalid_normalize_threshold():
    with pytest.raises(ZeroDivisionError):
        normalize(10, 0)
