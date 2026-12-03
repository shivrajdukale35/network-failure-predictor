
def normalize(value, threshold):
    if value < 0:
        raise ValueError("Metric cannot be negative")
    if threshold <= 0:
        raise ValueError("Threshold must be positive")

    return min((value / threshold) * 100, 100)


def calculate_risk(latency, jitter, failure_rate, is_anomaly):
    if not 0 <= failure_rate <= 100:
        raise ValueError("Invalid failure rate")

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
        level = "CRITICAL"
    elif risk >= 60:
        level = "HIGH"
    elif risk >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "risk_score": risk,
        "risk_level": level,
        "components": {
            "latency": latency_score,
            "jitter": jitter_score,
            "connection_failures": failure_score,
            "anomaly": anomaly_score
        }
    }
