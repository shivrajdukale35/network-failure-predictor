
"""
Network Failure Predictor
Advanced network metrics analysis.
"""


def calculate_jitter(latencies):
    """
    Calculate average absolute difference
    between consecutive latency measurements.
    """

    if len(latencies) < 2:
        return 0.0

    differences = [
        abs(latencies[i] - latencies[i - 1])
        for i in range(1, len(latencies))
    ]

    return round(sum(differences) / len(differences), 2)


def calculate_failure_rate(total, failures):
    """Calculate failed connection percentage."""

    if total <= 0:
        raise ValueError("Total attempts must be positive")

    if failures < 0 or failures > total:
        raise ValueError("Invalid failure count")

    return round((failures / total) * 100, 2)


def calculate_stability(latencies, failures, total):
    """Calculate a simple network stability score."""

    jitter = calculate_jitter(latencies)
    failure_rate = calculate_failure_rate(total, failures)

    score = max(0, 100 - (jitter * 0.5) - failure_rate)

    return round(score, 2)


if __name__ == "__main__":

    sample_latencies = [20, 25, 22, 80, 24, 26]
    failures = 2
    total = 10

    print("NETWORK ANALYSIS")
    print("-------------------------")
    print("Jitter:", calculate_jitter(sample_latencies), "ms")
    print("Failure rate:", calculate_failure_rate(total, failures), "%")
    print("Stability:", calculate_stability(
        sample_latencies, failures, total
    ), "/100")
