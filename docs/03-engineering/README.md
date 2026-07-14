# ③ Engineering — code samples & main flows

Runnable samples that demonstrate the **main methods** for AI QA and data-quality automation — structured like a **production mini-monorepo** ready to plug into GitHub Actions / AWS pipelines.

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
# optional local gate run
mkdir -p artifacts && python -m src.automation.cicd_gates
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

See [main-flows.md](main-flows.md) for additional colored call graphs.

---

## Production repository file architecture

Simulates how this project is organized for real delivery (docs · config-as-code · libraries · tests · CI).

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '12px'}}}%%
flowchart TB
    ROOT["moneyforward-vn-ai-qa-data-quality/"]

    ROOT --> README["README.md"]
    ROOT --> DOCS["docs/"]
    ROOT --> CFG["configs/"]
    ROOT --> SRC["src/"]
    ROOT --> TESTS["tests/"]
    ROOT --> GHA[".github/workflows/"]
    ROOT --> PKG["requirements.txt · package.json · pytest.ini"]

    DOCS --> D1["01-business/"]
    DOCS --> D2["02-solution-design/"]
    DOCS --> D3["03-engineering/"]

    CFG --> C1["golden_prompts.json"]
    CFG --> C2["sample_pipeline_run.json"]
    CFG --> C3["quality_gates.yaml"]

    SRC --> AI["ai_qa/<br/>prompt_evaluator<br/>hallucination_detector<br/>response_quality"]
    SRC --> DQ["data_quality/<br/>pipeline_validator<br/>schema_guard<br/>anomaly_detector"]
    SRC --> AUTO["automation/<br/>cicd_gates.py<br/>api_test_runner.ts"]
    SRC --> MET["metrics/<br/>success_metrics.py"]

    TESTS --> T1["test_*.py"]
    TESTS --> T2["api_test_runner.test.ts"]

    GHA --> W1["quality-gates.yml"]

    style ROOT fill:#003087,stroke:#001d4a,color:#fff
    style DOCS fill:#e6f4ff,stroke:#1677ff
    style CFG fill:#fff7e6,stroke:#fa8c16
    style SRC fill:#f6ffed,stroke:#52c41a
    style AI fill:#f9f0ff,stroke:#722ed1
    style DQ fill:#e6fffb,stroke:#13c2c2
    style AUTO fill:#fff1f0,stroke:#ff4d4f
    style MET fill:#d9f7be,stroke:#52c41a
    style TESTS fill:#fffbe6,stroke:#faad14
    style GHA fill:#ffd6e7,stroke:#eb2f96
```

---

## Runtime call architecture (productionized sample)

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '12px'}}}%%
flowchart TB
    ENTRY["CI / CLI entry<br/>python -m src.automation.cicd_gates"]

    ENTRY --> GATE["run_quality_gates()"]

    GATE --> AI["evaluate_prompt_suite()"]
    GATE --> DQ["validate_pipeline_run()"]
    GATE --> LAT["latency_budget gate"]
    GATE --> COST["token_cost_budget gate"]

    AI --> MODEL["model_callable / stub / Bedrock adapter"]
    AI --> HALL["detect_hallucination_signals()"]
    AI --> RUB["score_response()"]

    DQ --> SCH["assert_schema_compatible()"]
    DQ --> DR["detect_data_drift()"]
    DQ --> RULES["null · row_count · volume rules"]

    GATE --> REP[("artifacts/gate-report.json")]
    GATE --> KPI["compute_success_snapshot()"]

    TS["npm test · runApiSuite()"] -.->|parallel job| API["AI HTTP API contracts"]

    style ENTRY fill:#003087,stroke:#001d4a,color:#fff
    style GATE fill:#52c41a,stroke:#135200,color:#fff
    style AI fill:#722ed1,stroke:#391085,color:#fff
    style DQ fill:#13c2c2,stroke:#006d75,color:#fff
    style HALL fill:#eb2f96,stroke:#9e1068,color:#fff
    style RUB fill:#2f54eb,stroke:#1d39c4,color:#fff
    style SCH fill:#1677ff,stroke:#003087,color:#fff
    style DR fill:#faad14,stroke:#ad6800,color:#fff
    style REP fill:#fff7e6,stroke:#fa8c16
    style TS fill:#fa8c16,stroke:#ad6800,color:#fff
```

---

## Data + AI dual pipeline (how code plugs into MF Cloud)

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    subgraph Product["MF Cloud / AI Cowork"]
        PR["Prompt / agent change"]
        PIPE["ELT job change"]
    end

    subgraph ThisRepo["This engineering package"]
        G["golden_prompts.json"]
        P["sample_pipeline_run.json"]
        PY["Python AI QA + DQ libs"]
        TS["TypeScript API runner"]
        CI["quality-gates.yml"]
    end

    subgraph Outcome["Production control"]
        PASS["PASS → merge / promote"]
        FAIL["FAIL → block + scorecard"]
    end

    PR --> G --> PY --> CI
    PIPE --> P --> PY
    PR --> TS --> CI
    CI --> PASS
    CI --> FAIL

    style Product fill:#e6f4ff,stroke:#1677ff
    style ThisRepo fill:#f6ffed,stroke:#52c41a
    style PASS fill:#52c41a,stroke:#135200,color:#fff
    style FAIL fill:#ff4d4f,stroke:#a8071a,color:#fff
```

---

## Layered package design (clean architecture light)

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    subgraph L4["L4 — Delivery adapters"]
        A1["GitHub Actions"]
        A2["CLI __main__"]
        A3["HTTP fetch runner TS"]
    end

    subgraph L3["L3 — Application services"]
        S1["run_quality_gates"]
        S2["evaluate_prompt_suite"]
        S3["validate_pipeline_run"]
        S4["compute_success_snapshot"]
    end

    subgraph L2["L2 — Domain rules"]
        D1["Hallucination heuristics"]
        D2["Rubric scoring"]
        D3["Schema compatibility"]
        D4["PSI drift"]
    end

    subgraph L1["L1 — Config / fixtures"]
        C1["goldens"]
        C2["pipeline snapshots"]
        C3["gate thresholds"]
    end

    L4 --> L3 --> L2
    L3 --> L1

    style L4 fill:#ffd6e7,stroke:#eb2f96
    style L3 fill:#e6f4ff,stroke:#1677ff
    style L2 fill:#f9f0ff,stroke:#722ed1
    style L1 fill:#fff7e6,stroke:#fa8c16
```

---

## Test pyramid for this package

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    U["Unit — rubric · schema · PSI · hallucination<br/>tests/test_*.py"] --> I["Integration — run_quality_gates<br/>+ configs fixtures"]
    I --> C["Contract — TypeScript API suite<br/>tests/api_test_runner.test.ts"]
    C --> G["Gate — CI workflow<br/>.github/workflows/quality-gates.yml"]

    style U fill:#f6ffed,stroke:#52c41a
    style I fill:#e6f4ff,stroke:#1677ff
    style C fill:#fff7e6,stroke:#fa8c16
    style G fill:#f9f0ff,stroke:#722ed1
```

---

## Main file × main function quick map

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    F1["prompt_evaluator.py"] --> M1["evaluate_prompt_suite"]
    F2["hallucination_detector.py"] --> M2["detect_hallucination_signals"]
    F3["response_quality.py"] --> M3["score_response"]
    F4["pipeline_validator.py"] --> M4["validate_pipeline_run"]
    F5["anomaly_detector.py"] --> M5["detect_data_drift"]
    F6["schema_guard.py"] --> M6["assert_schema_compatible"]
    F7["cicd_gates.py"] --> M7["run_quality_gates"]
    F8["api_test_runner.ts"] --> M8["runApiSuite"]
    F9["success_metrics.py"] --> M9["compute_success_snapshot"]

    style F1 fill:#f9f0ff,stroke:#722ed1
    style F2 fill:#f9f0ff,stroke:#722ed1
    style F3 fill:#f9f0ff,stroke:#722ed1
    style F4 fill:#e6fffb,stroke:#13c2c2
    style F5 fill:#e6fffb,stroke:#13c2c2
    style F6 fill:#e6fffb,stroke:#13c2c2
    style F7 fill:#fff1f0,stroke:#ff4d4f
    style F8 fill:#fff7e6,stroke:#fa8c16
    style F9 fill:#f6ffed,stroke:#52c41a
    style M1 fill:#722ed1,stroke:#391085,color:#fff
    style M7 fill:#ff4d4f,stroke:#a8071a,color:#fff
```
