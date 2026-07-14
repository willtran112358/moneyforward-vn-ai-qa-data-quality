"""
Data quality — validate an ETL/ELT pipeline run (ingest → transform → load).

Main entry: validate_pipeline_run()
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from src.data_quality.anomaly_detector import DriftReport, detect_data_drift
from src.data_quality.schema_guard import SchemaVerdict, assert_schema_compatible


@dataclass
class TableSnapshot:
    name: str
    row_count: int
    null_rates: dict[str, float]
    schema: dict[str, str]
    numeric_distributions: dict[str, list[float]] = field(default_factory=dict)


@dataclass
class PipelineRun:
    run_id: str
    source_tables: list[TableSnapshot]
    gold_tables: list[TableSnapshot]
    expected_schemas: dict[str, dict[str, str]]
    baseline_distributions: dict[str, dict[str, list[float]]] = field(default_factory=dict)
    max_null_rate: float = 0.05
    min_row_count: int = 1


@dataclass
class RuleFailure:
    rule: str
    table: str
    detail: str


@dataclass
class PipelineVerdict:
    run_id: str
    passed: bool
    failures: list[RuleFailure]
    schema: list[SchemaVerdict]
    drift: list[DriftReport]


def validate_pipeline_run(run: PipelineRun) -> PipelineVerdict:
    """
    Main flow for data-pipeline testing:
    schema compatibility → completeness → null rates → drift vs baseline.
    """
    failures: list[RuleFailure] = []
    schema_verdicts: list[SchemaVerdict] = []
    drift_reports: list[DriftReport] = []

    gold_by_name = {t.name: t for t in run.gold_tables}

    for name, expected in run.expected_schemas.items():
        table = gold_by_name.get(name)
        if table is None:
            failures.append(RuleFailure("missing_gold_table", name, "table absent after load"))
            continue
        verdict = assert_schema_compatible(expected=expected, actual=table.schema)
        schema_verdicts.append(verdict)
        if not verdict.compatible:
            failures.append(
                RuleFailure("schema_incompatible", name, "; ".join(verdict.breaking_changes))
            )

        if table.row_count < run.min_row_count:
            failures.append(
                RuleFailure("row_count", name, f"row_count={table.row_count} < {run.min_row_count}")
            )

        for col, rate in table.null_rates.items():
            if rate > run.max_null_rate:
                failures.append(
                    RuleFailure("null_rate", name, f"{col} null_rate={rate:.3f} > {run.max_null_rate}")
                )

        baseline = run.baseline_distributions.get(name, {})
        for col, current in table.numeric_distributions.items():
            if col in baseline:
                drift = detect_data_drift(baseline=baseline[col], current=current, label=f"{name}.{col}")
                drift_reports.append(drift)
                if drift.is_alert:
                    failures.append(
                        RuleFailure("data_drift", name, f"{col} score={drift.score:.3f}")
                    )

    # Source ↔ gold rough integrity: gold should not exceed source volumes wildly
    source_total = sum(t.row_count for t in run.source_tables) or 1
    gold_total = sum(t.row_count for t in run.gold_tables)
    if gold_total > source_total * 5:
        failures.append(
            RuleFailure(
                "volume_anomaly",
                "*",
                f"gold_rows={gold_total} >> source_rows={source_total}",
            )
        )

    return PipelineVerdict(
        run_id=run.run_id,
        passed=len(failures) == 0,
        failures=failures,
        schema=schema_verdicts,
        drift=drift_reports,
    )


def pipeline_run_from_dict(payload: dict[str, Any]) -> PipelineRun:
    def _table(d: dict[str, Any]) -> TableSnapshot:
        return TableSnapshot(
            name=d["name"],
            row_count=d["row_count"],
            null_rates=d.get("null_rates", {}),
            schema=d.get("schema", {}),
            numeric_distributions=d.get("numeric_distributions", {}),
        )

    return PipelineRun(
        run_id=payload["run_id"],
        source_tables=[_table(t) for t in payload.get("source_tables", [])],
        gold_tables=[_table(t) for t in payload.get("gold_tables", [])],
        expected_schemas=payload.get("expected_schemas", {}),
        baseline_distributions=payload.get("baseline_distributions", {}),
        max_null_rate=payload.get("max_null_rate", 0.05),
        min_row_count=payload.get("min_row_count", 1),
    )
