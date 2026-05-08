"""
simulate_data.py
Generate synthetic cloud resource metrics for demo and testing.
"""

import numpy as np
import pandas as pd
from pathlib import Path

RESOURCE_TYPES = ["EC2 Instance", "RDS Instance", "EBS Volume", "Lambda", "EKS Node", "S3 Bucket"]
REGIONS = ["us-east-1", "us-west-2", "eu-west-1", "ap-south-1"]
COST_RANGE = {"EC2 Instance": (50, 600), "RDS Instance": (100, 900),
              "EBS Volume": (5, 80), "Lambda": (5, 40),
              "EKS Node": (200, 1200), "S3 Bucket": (10, 150)}


def generate_cloud_resources(n: int = 100, seed: int = 42) -> pd.DataFrame:
    np.random.seed(seed)
    rows = []
    for i in range(n):
        rtype = np.random.choice(RESOURCE_TYPES)
        region = np.random.choice(REGIONS)
        # Skew toward underutilized for realism
        cpu = np.random.choice(
            [np.random.uniform(0, 10), np.random.uniform(10, 40), np.random.uniform(40, 95)],
            p=[0.25, 0.45, 0.30]
        )
        mem = cpu * np.random.uniform(0.6, 1.4)
        cost_min, cost_max = COST_RANGE[rtype]
        rows.append({
            "resource_id": f"{rtype.split()[0].lower()}-{i:04d}",
            "resource_type": rtype,
            "region": region,
            "avg_cpu_pct": round(min(cpu, 100), 2),
            "avg_memory_pct": round(min(mem, 100), 2),
            "monthly_cost_usd": round(np.random.uniform(cost_min, cost_max), 2),
        })

    df = pd.DataFrame(rows)
    Path("data").mkdir(exist_ok=True)
    df.to_csv("data/simulated_resources.csv", index=False)
    print(f"✅ Generated {n} simulated cloud resources → data/simulated_resources.csv")
    return df


if __name__ == "__main__":
    generate_cloud_resources()
