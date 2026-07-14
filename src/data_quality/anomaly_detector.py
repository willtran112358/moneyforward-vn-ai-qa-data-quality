"""
Data quality — distribution drift / anomaly detection.

Main entry: detect_data_drift()
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class DriftReport:
    label: str
    score: float
    is_alert: bool
    method: str
    detail: str


def population_stability_index(expected: list[float], actual: list[float], eps: float = 1e-6) -> float:
    """Classic PSI over aligned probability vectors."""
    import math

    assert len(expected) == len(actual)
    score = 0.0
    for e, a in zip(expected, actual):
        e = max(e, eps)
        a = max(a, eps)
        score += (a - e) * math.log(a / e)
    return abs(score)


def detect_data_drift(
    *,
    baseline: list[float],
    current: list[float],
    label: str = "feature",
    alert_threshold: float = 0.25,
    bins: int = 10,
) -> DriftReport:
    """
    Main method: compare baseline vs current numeric samples via PSI proxy.
    """
    joined = baseline + current
    if not joined:
        return DriftReport(label=label, score=0.0, is_alert=False, method="psi", detail="empty")

    lo, hi = min(joined), max(joined)

    def hist(xs: list[float]) -> list[float]:
        if hi == lo:
            out = [0.0] * bins
            out[0] = 1.0
            return out
        counts = [0] * bins
        for x in xs:
            idx = min(bins - 1, int((x - lo) / (hi - lo) * bins))
            counts[idx] += 1
        n = max(len(xs), 1)
        return [c / n for c in counts]

    score = population_stability_index(hist(baseline), hist(current))
    return DriftReport(
        label=label,
        score=score,
        is_alert=score >= alert_threshold,
        method="psi",
        detail=f"threshold={alert_threshold}",
    )
