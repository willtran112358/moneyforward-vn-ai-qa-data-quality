"""
Success metrics — map gate + runtime signals to role KPIs.

Main entry: compute_success_snapshot()
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class SuccessSnapshot:
    ai_accuracy_rate: float
    latency_p95_ms: float
    token_cost_usd: float
    automation_coverage: float
    pipeline_issues_caught_early: int
    prod_ai_data_incidents: int
    trending_up: list[str]
    trending_down: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def compute_success_snapshot(
    *,
    ai_suite_pass_rate: float,
    latency_p95_ms: float,
    token_cost_usd: float,
    automated_checks: int,
    total_critical_checks: int,
    dq_failures_blocked_in_ci: int,
    prod_incidents_30d: int,
    baseline_pass_rate: float = 0.90,
    baseline_incidents: int = 5,
) -> SuccessSnapshot:
    """Main method: produce a KPI snapshot for weekly readout with QA Lead."""
    coverage = (automated_checks / total_critical_checks) if total_critical_checks else 0.0
    up: list[str] = []
    down: list[str] = []

    if ai_suite_pass_rate >= baseline_pass_rate:
        up.append("ai_accuracy_rate")
    else:
        down.append("ai_accuracy_rate")

    if prod_incidents_30d <= baseline_incidents:
        down.append("prod_ai_data_incidents")  # down is good
    else:
        up.append("prod_ai_data_incidents")  # up is bad — listed for attention

    if coverage >= 0.7:
        up.append("automation_coverage")
    else:
        down.append("automation_coverage")

    return SuccessSnapshot(
        ai_accuracy_rate=ai_suite_pass_rate,
        latency_p95_ms=latency_p95_ms,
        token_cost_usd=token_cost_usd,
        automation_coverage=coverage,
        pipeline_issues_caught_early=dq_failures_blocked_in_ci,
        prod_ai_data_incidents=prod_incidents_30d,
        trending_up=up,
        trending_down=down,
    )
