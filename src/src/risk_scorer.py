
"""
Network Failure Predictor
Network risk scoring engine.
"""


def normalize(value, threshold):
    """Convert a metric into a score between 0 and 100."""
    if value < 0:
        raise ValueError("Metric cannot be negative")

    return min((value / threshold) * 100, 100)


def calculate_risk(latency, jitter, failure_rate, is_anomaly):
    """Calculate a weighted network risk score."""

    if not 0 <= failure_rate <= 100:
        raise ValueError("Failure rate must be between 0 and 100")

    latency_score = normalize(latency, 150)
    jitter_score = normalize(jitter, 30)
    failure_score = normalize(failure_rate, 5)

    anomaly_score = 100 if is_anomaly else 0

    risk = (
        latency_score * 0.30
        + jitter_score * 0.25
        + failure_score * 0.35
        + anomaly_score * 0.10
    )

    risk = round(risk, 2)

    if risk >= 80:
        status = "CRITICAL"
    elif risk >= 60:
        status = "HIGH"
    elif risk >= 30:
        status = "MEDIUM"
    else:
        status = "LOW"

    return {
        "risk_score": risk,
        "risk_level": status,
        "components": {
            "latency": round(latency_score, 2),
            "jitter": round(jitter_score, 2),
            "connection_failures": round(failure_score, 2),
            "anomaly": anomaly_score
        }
    }


if __name__ == "__main__":

    result = calculate_risk(
        latency=250,
        jitter=65,
        failure_rate=15,
        is_anomaly=True
    )

    print("NETWORK FAILURE RISK REPORT")
    print("=" * 35)
    print("Risk score:", result["risk_score"])
    print("Risk level:", result["risk_level"])
    print("Component scores:")

    for name, score in result["components"].items():
        print(f"{name}: {score}")
