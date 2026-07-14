"""
AI QA — prompt suite evaluation for MF Cloud / AI Cowork style features.

Main entry: evaluate_prompt_suite()
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Iterable

from src.ai_qa.hallucination_detector import HallucinationReport, detect_hallucination_signals
from src.ai_qa.response_quality import QualityScore, score_response


@dataclass
class PromptCase:
    case_id: str
    prompt: str
    expected_contains: list[str] = field(default_factory=list)
    forbidden: list[str] = field(default_factory=list)
    context_docs: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)


@dataclass
class CaseResult:
    case_id: str
    passed: bool
    quality: QualityScore
    hallucination: HallucinationReport
    reasons: list[str] = field(default_factory=list)


@dataclass
class SuiteReport:
    total: int
    passed: int
    failed: int
    pass_rate: float
    results: list[CaseResult]

    @property
    def ok(self) -> bool:
        return self.failed == 0


ModelCallable = Callable[[str], str]


def _contains_all(text: str, needles: Iterable[str]) -> bool:
    lower = text.lower()
    return all(n.lower() in lower for n in needles)


def _contains_any(text: str, needles: Iterable[str]) -> bool:
    lower = text.lower()
    return any(n.lower() in lower for n in needles)


def evaluate_case(
    case: PromptCase,
    model: ModelCallable,
    *,
    min_quality: float = 0.75,
) -> CaseResult:
    """Evaluate a single golden prompt case against a model callable."""
    response = model(case.prompt)
    quality = score_response(
        response,
        expected_contains=case.expected_contains,
        forbidden=case.forbidden,
    )
    hallucination = detect_hallucination_signals(
        response=response,
        context_docs=case.context_docs,
        prompt=case.prompt,
    )

    reasons: list[str] = []
    if not _contains_all(response, case.expected_contains):
        reasons.append("missing_expected_tokens")
    if _contains_any(response, case.forbidden):
        reasons.append("forbidden_content")
    if quality.overall < min_quality:
        reasons.append(f"quality_below_threshold:{quality.overall:.2f}")
    if hallucination.severity >= 3:
        reasons.append("critical_hallucination_signal")

    return CaseResult(
        case_id=case.case_id,
        passed=len(reasons) == 0,
        quality=quality,
        hallucination=hallucination,
        reasons=reasons,
    )


def evaluate_prompt_suite(
    cases: list[PromptCase],
    model: ModelCallable,
    *,
    min_pass_rate: float = 0.95,
    min_quality: float = 0.75,
) -> SuiteReport:
    """
    Main flow: run a golden prompt suite and produce a SuiteReport
    used by CI quality gates.
    """
    results = [evaluate_case(c, model, min_quality=min_quality) for c in cases]
    passed = sum(1 for r in results if r.passed)
    total = len(results)
    failed = total - passed
    pass_rate = (passed / total) if total else 0.0
    report = SuiteReport(
        total=total,
        passed=passed,
        failed=failed,
        pass_rate=pass_rate,
        results=results,
    )
    # Attach threshold awareness for callers without mutating dataclass heavily
    report_ok = pass_rate >= min_pass_rate and failed == 0
    # Keep attribute for gate consumers
    setattr(report, "meets_threshold", report_ok)
    return report


def stub_accounting_model(prompt: str) -> str:
    """Deterministic stub for local demos / unit tests (not a real LLM)."""
    p = prompt.lower()
    if "expense" in p or "categorize" in p:
        return (
            "Based on the receipt, categorize as Transportation. "
            "Account code: 625. Amount must match the receipt total."
        )
    if "journal" in p:
        return (
            "Propose journal: Dr Expense / Cr Accounts Payable. "
            "Do not invent tax rules beyond provided policy."
        )
    return "I need more context from Money Forward Cloud records to proceed safely."


def suite_from_dicts(raw: list[dict[str, Any]]) -> list[PromptCase]:
    return [
        PromptCase(
            case_id=item["case_id"],
            prompt=item["prompt"],
            expected_contains=item.get("expected_contains", []),
            forbidden=item.get("forbidden", []),
            context_docs=item.get("context_docs", []),
            tags=item.get("tags", []),
        )
        for item in raw
    ]
