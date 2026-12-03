
import csv
import random
from pathlib import Path

random.seed(42)

OUTPUT = Path(__file__).parent / "network_history.csv"

def generate_record():
    latency = random.uniform(10, 300)
    jitter = random.uniform(1, 100)
    packet_loss = random.uniform(0, 20)
    bandwidth = random.uniform(10, 100)
    cpu = random.uniform(10, 100)
    memory = random.uniform(10, 100)

    # Simulated failure conditions for demonstration.
    risk = (
        latency > 180
        or jitter > 65
        or packet_loss > 8
        or (cpu > 90 and latency > 100)
    )

    failure = int(risk and random.random() < 0.85)

    return {
        "latency": round(latency, 2),
        "jitter": round(jitter, 2),
        "packet_loss": round(packet_loss, 2),
        "bandwidth_usage": round(bandwidth, 2),
        "cpu_usage": round(cpu, 2),
        "memory_usage": round(memory, 2),
        "failure_within_5m": failure
    }


def main():
    records = [generate_record() for _ in range(2000)]

    with OUTPUT.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )
        writer.writeheader()
        writer.writerows(records)

    print(f"Generated {len(records)} network records.")
    print(f"Dataset saved to: {OUTPUT}")


if __name__ == "__main__":
    main()
