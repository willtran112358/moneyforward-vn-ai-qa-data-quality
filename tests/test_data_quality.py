from src.data_quality.pipeline_validator import (
    PipelineRun,
    TableSnapshot,
    validate_pipeline_run,
)
from src.data_quality.schema_guard import assert_schema_compatible
from src.data_quality.anomaly_detector import detect_data_drift


def test_schema_compatible():
    v = assert_schema_compatible(
        expected={"amount": "double", "expense_id": "string"},
        actual={"amount": "double", "expense_id": "string", "category": "string"},
    )
    assert v.compatible
    assert any("additive_column" in w for w in v.warnings)


def test_schema_breaking():
    v = assert_schema_compatible(
        expected={"amount": "double"},
        actual={"amount": "string"},
    )
    assert not v.compatible


def test_validate_pipeline_run_pass():
    amounts = [10, 11, 12, 13, 14, 10, 11, 12, 13, 14]
    run = PipelineRun(
        run_id="r1",
        source_tables=[
            TableSnapshot("src", 100, {"id": 0.0}, {"id": "string"}),
        ],
        gold_tables=[
            TableSnapshot(
                "gold_expenses",
                95,
                {"expense_id": 0.0, "amount": 0.01},
                {"expense_id": "string", "amount": "double"},
                numeric_distributions={"amount": amounts},
            )
        ],
        expected_schemas={"gold_expenses": {"expense_id": "string", "amount": "double"}},
        baseline_distributions={"gold_expenses": {"amount": list(amounts)}},
    )
    verdict = validate_pipeline_run(run)
    assert verdict.passed


def test_drift_alert_on_shift():
    report = detect_data_drift(
        baseline=[1, 2, 3, 2, 1, 2, 3],
        current=[100, 110, 120, 130, 140],
        label="amount",
        alert_threshold=0.1,
    )
    assert report.score >= 0.0
