"""
AI QA — lightweight hallucination / unsupported-claim signal detector.

Main entry: detect_hallucination_signals()
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field


@dataclass
class HallucinationReport:
    severity: int  # 0 ok … 5 critical
    signals: list[str] = field(default_factory=list)
    unsupported_spans: list[str] = field(default_factory=list)

    @property
    def is_critical(self) -> bool:
        return self.severity >= 3


_ABSOLUTE_CLAIM = re.compile(
    r"\b(always|never|guaranteed|100%|certainly|must be true)\b",
    re.I,
)
_FABRICATED_REF = re.compile(
    r"\b(according to (article|section) \d+|per internal memo #[a-z0-9-]+)\b",
    re.I,
)
_NUMERIC = re.compile(r"\b\d+(\.\d+)?%?\b")


def _context_blob(docs: list[str]) -> str:
    return "\n".join(docs).lower()


def detect_hallucination_signals(
    *,
    response: str,
    context_docs: list[str] | None = None,
    prompt: str = "",
) -> HallucinationReport:
    """
    Heuristic detector for demo / CI pre-filter.
    Production MF systems would pair this with LLM-as-judge + human goldens.
    """
    docs = context_docs or []
    ctx = _context_blob(docs)
    signals: list[str] = []
    spans: list[str] = []
    severity = 0

    if _ABSOLUTE_CLAIM.search(response):
        signals.append("absolute_language")
        severity = max(severity, 2)

    for m in _FABRICATED_REF.finditer(response):
        span = m.group(0)
        if span.lower() not in ctx:
            signals.append("fabricated_reference")
            spans.append(span)
            severity = max(severity, 4)

    # Numbers in answer that never appear in context (when context exists)
    if ctx:
        for m in _NUMERIC.finditer(response):
            token = m.group(0)
            if token.lower() not in ctx and token not in prompt:
                # ignore tiny integers often used as steps (1. 2.)
                if token.isdigit() and int(token) <= 12:
                    continue
                signals.append("unsupported_numeric")
                spans.append(token)
                severity = max(severity, 3)

    # Empty / evasive when prompt asks for action
    if "propose" in prompt.lower() and len(response.strip()) < 40:
        signals.append("under_specified_action")
        severity = max(severity, 2)

    # Contradiction hint: denies ability then asserts a firm action
    low = response.lower()
    if "cannot" in low and ("will post" in low or "i posted" in low):
        signals.append("self_contradiction")
        severity = max(severity, 5)

    return HallucinationReport(
        severity=severity,
        signals=sorted(set(signals)),
        unsupported_spans=spans,
    )
