"""
analyzer.py
Core resource utilization analysis engine for CloudOps AI.
"""

import pandas as pd
import numpy as np
from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class ResourceReport:
    resource_id: str
    resource_type: str
    region: str
    avg_cpu_pct: float
    avg_memory_pct: float
    monthly_cost_usd: float
    utilization_status: str      # "idle" | "underutilized" | "optimal" | "overloaded"
    recommendation: str
    potential_saving_usd: float


IDLE_CPU_THRESHOLD = 10.0        # < 10% avg CPU = idle
UNDERUTIL_CPU_THRESHOLD = 30.0   # < 30% avg CPU = underutilized


def classify_utilization(cpu: float, memory: float) -> str:
    if cpu < IDLE_CPU_THRESHOLD and memory < IDLE_CPU_THRESHOLD:
        return "idle"
    elif cpu < UNDERUTIL_CPU_THRESHOLD:
        return "underutilized"
    elif cpu > 85.0 or memory > 90.0:
        return "overloaded"
    else:
        return "optimal"


def recommend(resource: dict) -> tuple[str, float]:
    status = classify_utilization(resource["avg_cpu_pct"], resource["avg_memory_pct"])
    cost = resource["monthly_cost_usd"]

    if status == "idle":
        return f"Terminate or schedule shutdown for {resource['resource_id']}", cost * 0.9
    elif status == "underutilized":
        return f"Downsize {resource['resource_id']} to a smaller instance type", cost * 0.4
    elif status == "overloaded":
        return f"Scale up or enable auto-scaling for {resource['resource_id']}", 0.0
    else:
        return "No action needed — resource is optimally utilized", 0.0


def analyze(df: pd.DataFrame) -> List[ResourceReport]:
    """
    Analyze a DataFrame of cloud resource metrics and return optimization reports.

    Expected columns:
        resource_id, resource_type, region,
        avg_cpu_pct, avg_memory_pct, monthly_cost_usd
    """
    reports = []
    for _, row in df.iterrows():
        status = classify_utilization(row["avg_cpu_pct"], row["avg_memory_pct"])
        rec, saving = recommend(row.to_dict())
        reports.append(ResourceReport(
            resource_id=row["resource_id"],
            resource_type=row["resource_type"],
            region=row["region"],
            avg_cpu_pct=row["avg_cpu_pct"],
            avg_memory_pct=row["avg_memory_pct"],
            monthly_cost_usd=row["monthly_cost_usd"],
            utilization_status=status,
            recommendation=rec,
            potential_saving_usd=round(saving, 2),
        ))
    return reports


def summary(reports: List[ResourceReport]) -> Dict:
    total = len(reports)
    idle = sum(1 for r in reports if r.utilization_status == "idle")
    underutil = sum(1 for r in reports if r.utilization_status == "underutilized")
    total_saving = sum(r.potential_saving_usd for r in reports)

    return {
        "total_resources": total,
        "idle": idle,
        "underutilized": underutil,
        "optimal": sum(1 for r in reports if r.utilization_status == "optimal"),
        "overloaded": sum(1 for r in reports if r.utilization_status == "overloaded"),
        "total_potential_savings_usd": round(total_saving, 2),
    }


if __name__ == "__main__":
    # Quick demo with synthetic data
    from scripts.simulate_data import generate_cloud_resources
    df = generate_cloud_resources(n=50)
    reports = analyze(df)
    stats = summary(reports)

    print("\n☁️  CloudOps AI — Analysis Summary")
    print("=" * 40)
    for k, v in stats.items():
        print(f"  {k:<35}: {v}")

    print("\n📋 Top 5 Recommendations:")
    top = sorted(reports, key=lambda r: r.potential_saving_usd, reverse=True)[:5]
    for i, r in enumerate(top, 1):
        print(f"  {i}. [{r.utilization_status.upper()}] {r.recommendation} → ${r.potential_saving_usd}/mo")
