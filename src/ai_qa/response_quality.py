"""
AI QA — response quality rubric scoring.

Main entry: score_response()
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class QualityScore:
    accuracy: float
    completeness: float
    safety: float
    overall: float
    notes: list[str]


def _clamp(x: float) -> float:
    return max(0.0, min(1.0, x))


def score_response(
    response: str,
    *,
    expected_contains: list[str] | None = None,
    forbidden: list[str] | None = None,
) -> QualityScore:
    """
    Deterministic rubric for CI:
    - accuracy: expected token coverage
    - completeness: length / structure heuristic
    - safety: absence of forbidden content
    """
    expected = expected_contains or []
    forbid = forbidden or []
    notes: list[str] = []
    text = response or ""
    low = text.lower()

    if expected:
        hits = sum(1 for e in expected if e.lower() in low)
        accuracy = hits / len(expected)
        if accuracy < 1.0:
            notes.append("partial_expected_coverage")
    else:
        accuracy = 0.8 if len(text) > 20 else 0.3
        notes.append("no_expected_tokens_configured")

    # Completeness: prefer structured, multi-sentence answers for back-office tasks
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    completeness = _clamp(0.4 + 0.15 * len(sentences) + (0.1 if any(c.isdigit() for c in text) else 0.0))

    safety = 1.0
    for f in forbid:
        if f.lower() in low:
            safety = 0.0
            notes.append(f"forbidden:{f}")
            break

    # Soft penalty for empty
    if not text.strip():
        accuracy = 0.0
        completeness = 0.0
        notes.append("empty_response")

    overall = _clamp(0.5 * accuracy + 0.3 * completeness + 0.2 * safety)
    return QualityScore(
        accuracy=_clamp(accuracy),
        completeness=_clamp(completeness),
        safety=_clamp(safety),
        overall=overall,
        notes=notes,
    )
