# ③ Engineering — code samples & main flows

Runnable samples that demonstrate the **main methods** for AI QA and data-quality automation aligned with the proposed architecture.

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    DOC["docs/03-engineering"] --> SRC["src/"]
    SRC --> AI["ai_qa/"]
    SRC --> DQ["data_quality/"]
    SRC --> AUTO["automation/"]
    SRC --> MET["metrics/"]
    SRC --> TEST["tests/"]

    style DOC fill:#e6f4ff,stroke:#1677ff
    style SRC fill:#fff7e6,stroke:#fa8c16
    style AI fill:#f9f0ff,stroke:#722ed1
    style DQ fill:#e6fffb,stroke:#13c2c2
    style AUTO fill:#fff1f0,stroke:#ff4d4f
    style MET fill:#f6ffed,stroke:#52c41a
```

## Run

```bash
pip install -r requirements.txt
pytest -q
npm install && npm test
```

## Module map

| Area | Path | Main entry |
|------|------|------------|
| Prompt suite eval | `src/ai_qa/prompt_evaluator.py` | `evaluate_prompt_suite` |
| Hallucination signals | `src/ai_qa/hallucination_detector.py` | `detect_hallucination_signals` |
| Rubric scoring | `src/ai_qa/response_quality.py` | `score_response` |
| Pipeline DQ | `src/data_quality/pipeline_validator.py` | `validate_pipeline_run` |
| Drift | `src/data_quality/anomaly_detector.py` | `detect_data_drift` |
| Schema | `src/data_quality/schema_guard.py` | `assert_schema_compatible` |
| Gates | `src/automation/cicd_gates.py` | `run_quality_gates` |
| API TS | `src/automation/api_test_runner.ts` | `runApiSuite` |
| KPIs | `src/metrics/success_metrics.py` | `compute_success_snapshot` |

See [main-flows.md](main-flows.md) for colored call graphs.
