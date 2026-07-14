"""
Automation — CI/CD quality gates aggregating AI QA + Data Quality.

Main entry: run_quality_gates()
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable

from src.ai_qa.prompt_evaluator import (
    PromptCase,
    evaluate_prompt_suite,
    stub_accounting_model,
    suite_from_dicts,
)
from src.data_quality.pipeline_validator import PipelineRun, validate_pipeline_run, pipeline_run_from_dict


@dataclass
class GateResult:
    name: str
    passed: bool
    details: dict[str, Any] = field(default_factory=dict)


@dataclass
class QualityGateReport:
    passed: bool
    gates: list[GateResult]

    def to_dict(self) -> dict[str, Any]:
        return {
            "passed": self.passed,
            "gates": [asdict(g) for g in self.gates],
        }


def run_quality_gates(
    *,
    prompt_cases: list[PromptCase] | None = None,
    pipeline_run: PipelineRun | None = None,
    model: Callable[[str], str] | None = None,
    min_pass_rate: float = 0.95,
    latency_p95_ms: float | None = None,
    latency_budget_ms: float = 2500.0,
    token_cost_usd: float | None = None,
    token_budget_usd: float = 0.05,
) -> QualityGateReport:
    """
    Main CI entry: evaluate all configured gates and return a single pass/fail.
    """
    gates: list[GateResult] = []
    model_fn = model or stub_accounting_model

    if prompt_cases is not None:
        suite = evaluate_prompt_suite(
            prompt_cases,
            model_fn,
            min_pass_rate=min_pass_rate,
        )
        gates.append(
            GateResult(
                name="ai_prompt_suite",
                passed=bool(getattr(suite, "meets_threshold", suite.pass_rate >= min_pass_rate)),
                details={
                    "pass_rate": suite.pass_rate,
                    "passed": suite.passed,
                    "failed": suite.failed,
                    "total": suite.total,
                },
            )
        )

    if pipeline_run is not None:
        verdict = validate_pipeline_run(pipeline_run)
        gates.append(
            GateResult(
                name="data_pipeline_dq",
                passed=verdict.passed,
                details={
                    "failures": [asdict(f) for f in verdict.failures],
                    "run_id": verdict.run_id,
                },
            )
        )

    if latency_p95_ms is not None:
        gates.append(
            GateResult(
                name="latency_budget",
                passed=latency_p95_ms <= latency_budget_ms,
                details={"p95_ms": latency_p95_ms, "budget_ms": latency_budget_ms},
            )
        )

    if token_cost_usd is not None:
        gates.append(
            GateResult(
                name="token_cost_budget",
                passed=token_cost_usd <= token_budget_usd,
                details={"cost_usd": token_cost_usd, "budget_usd": token_budget_usd},
            )
        )

    if not gates:
        gates.append(GateResult(name="noop", passed=True, details={"reason": "no_gates_configured"}))

    report = QualityGateReport(passed=all(g.passed for g in gates), gates=gates)
    return report


def run_quality_gates_from_files(
    *,
    golden_path: str | Path,
    pipeline_path: str | Path | None = None,
    output_path: str | Path | None = None,
) -> QualityGateReport:
    golden = json.loads(Path(golden_path).read_text(encoding="utf-8"))
    cases = suite_from_dicts(golden["cases"])
    pipeline = None
    if pipeline_path:
        pipeline = pipeline_run_from_dict(json.loads(Path(pipeline_path).read_text(encoding="utf-8")))

    report = run_quality_gates(prompt_cases=cases, pipeline_run=pipeline)
    if output_path:
        Path(output_path).write_text(json.dumps(report.to_dict(), indent=2), encoding="utf-8")
    return report


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    report = run_quality_gates_from_files(
        golden_path=root / "configs" / "golden_prompts.json",
        pipeline_path=root / "configs" / "sample_pipeline_run.json",
        output_path=root / "artifacts" / "gate-report.json",
    )
    print(json.dumps(report.to_dict(), indent=2))
    raise SystemExit(0 if report.passed else 1)
