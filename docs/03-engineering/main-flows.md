# Main flows — call graphs & file map

## Master orchestration

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    MAIN["run_quality_gates()<br/>cicd_gates.py"]

    MAIN --> AI["evaluate_prompt_suite()"]
    MAIN --> DQ["validate_pipeline_run()"]
    MAIN --> API["runApiSuite() — TS"]
    MAIN --> SNAP["compute_success_snapshot()"]

    AI --> H["detect_hallucination_signals()"]
    AI --> R["score_response()"]
    DQ --> S["assert_schema_compatible()"]
    DQ --> D["detect_data_drift()"]

    style MAIN fill:#003087,stroke:#001d4a,color:#fff
    style AI fill:#722ed1,stroke:#391085,color:#fff
    style DQ fill:#13c2c2,stroke:#006d75,color:#fff
    style API fill:#fa8c16,stroke:#ad6800,color:#fff
    style SNAP fill:#52c41a,stroke:#135200,color:#fff
    style H fill:#d3adf7,stroke:#722ed1
    style R fill:#d3adf7,stroke:#722ed1
    style S fill:#b5f5ec,stroke:#13c2c2
    style D fill:#b5f5ec,stroke:#13c2c2
```

## AI evaluation call graph

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    CFG["configs/golden_prompts.json"] --> EPS["evaluate_prompt_suite"]
    EPS --> CALL["model_callable / stub"]
    CALL --> RESP["raw responses"]
    RESP --> HALL["detect_hallucination_signals"]
    RESP --> SCORE["score_response"]
    HALL --> AGG["SuiteReport"]
    SCORE --> AGG
    AGG --> GATE{"pass_rate ≥ threshold"}

    style EPS fill:#722ed1,stroke:#391085,color:#fff
    style HALL fill:#eb2f96,stroke:#9e1068,color:#fff
    style SCORE fill:#2f54eb,stroke:#1d39c4,color:#fff
    style GATE fill:#52c41a,stroke:#135200,color:#fff
```

## Data quality call graph

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    RUN["PipelineRun metadata"] --> V["validate_pipeline_run"]
    V --> SCH["assert_schema_compatible"]
    V --> RULES["row count · nulls · refs"]
    V --> DR["detect_data_drift"]
    SCH --> VER["PipelineVerdict"]
    RULES --> VER
    DR --> VER
    VER --> PROMOTE{"promote to gold?"}

    style V fill:#13c2c2,stroke:#006d75,color:#fff
    style SCH fill:#1677ff,stroke:#003087,color:#fff
    style DR fill:#faad14,stroke:#ad6800,color:#fff
    style PROMOTE fill:#52c41a,stroke:#135200,color:#fff
```

## CI sequence

```mermaid
%%{init: {'theme': 'base'}}%%
sequenceDiagram
    participant GHA as GitHub Actions
    participant Gate as cicd_gates.py
    participant Py as pytest
    participant TS as npm test
    participant Art as artifacts/

    GHA->>Py: unit tests
    GHA->>Gate: run_quality_gates(config)
    Gate->>Gate: AI + DQ checks
    GHA->>TS: API suite
    Gate->>Art: gate-report.json
    alt pass
        GHA-->>GHA: continue deploy job
    else fail
        GHA-->>GHA: fail workflow
    end
```

## File responsibility matrix

| File | Owns | Depends on |
|------|------|------------|
| `prompt_evaluator.py` | Suite orchestration | hallucination, response_quality |
| `hallucination_detector.py` | Unsupported claim heuristics | — |
| `response_quality.py` | Rubric math | — |
| `pipeline_validator.py` | End-to-end DQ run | schema_guard, anomaly_detector |
| `anomaly_detector.py` | PSI-like drift | — |
| `schema_guard.py` | Schema compatibility | — |
| `cicd_gates.py` | Aggregate CI decision | all above |
| `api_test_runner.ts` | HTTP AI API regression | — |
| `success_metrics.py` | KPI snapshot | gate reports |
