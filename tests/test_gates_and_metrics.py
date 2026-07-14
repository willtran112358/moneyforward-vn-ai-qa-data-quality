from src.automation.cicd_gates import run_quality_gates
from src.ai_qa.prompt_evaluator import PromptCase, stub_accounting_model
from src.data_quality.pipeline_validator import PipelineRun, TableSnapshot
from src.metrics.success_metrics import compute_success_snapshot


def test_run_quality_gates_pass():
    cases = [
        PromptCase(
            case_id="e1",
            prompt="Categorize this expense",
            expected_contains=["Transportation", "625"],
        )
    ]
    run = PipelineRun(
        run_id="r1",
        source_tables=[TableSnapshot("s", 10, {}, {})],
        gold_tables=[
            TableSnapshot(
                "g",
                8,
                {"id": 0.0},
                {"id": "string"},
            )
        ],
        expected_schemas={"g": {"id": "string"}},
    )
    report = run_quality_gates(
        prompt_cases=cases,
        pipeline_run=run,
        model=stub_accounting_model,
        latency_p95_ms=1200,
        token_cost_usd=0.01,
    )
    assert report.passed


def test_success_snapshot():
    snap = compute_success_snapshot(
        ai_suite_pass_rate=0.97,
        latency_p95_ms=1800,
        token_cost_usd=0.02,
        automated_checks=8,
        total_critical_checks=10,
        dq_failures_blocked_in_ci=3,
        prod_incidents_30d=1,
    )
    assert snap.automation_coverage == 0.8
    assert "ai_accuracy_rate" in snap.trending_up
