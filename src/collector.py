
"""
Network Failure Predictor
Network connectivity and latency collector.
"""

import socket
import time
import statistics


def measure_latency(host="1.1.1.1", port=443, attempts=10):
    """Measure TCP connection latency in milliseconds."""

    latencies = []
    failures = 0

    for _ in range(attempts):
        start = time.perf_counter()

        try:
            with socket.create_connection(
                (host, port), timeout=3
            ):
                elapsed = (time.perf_counter() - start) * 1000
                latencies.append(elapsed)

        except OSError:
            failures += 1

    if not latencies:
        return {
            "average_latency": None,
            "min_latency": None,
            "max_latency": None,
            "packet_failure_count": failures
        }

    return {
        "average_latency": round(statistics.mean(latencies), 2),
        "min_latency": round(min(latencies), 2),
        "max_latency": round(max(latencies), 2),
        "packet_failure_count": failures
    }


if __name__ == "__main__":
    result = measure_latency()

    print("NETWORK PERFORMANCE REPORT")
    print("-" * 35)

    for metric, value in result.items():
        print(f"{metric}: {value}")
