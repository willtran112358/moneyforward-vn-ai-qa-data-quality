# Proposed architecture — AI QA & Data Quality platform

Target design for Money Forward Vietnam: a shared quality platform that validates **AI outputs** and **data pipelines** with automation wired into **CI/CD**, supporting Cloud AI features and **AI Cowork**-class agents.

## Target end-to-end architecture

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '13px'}}}%%
flowchart TB
    subgraph Sources["Sources"]
        APP["MF Cloud OLTP"]
        EVT["Events / CDC"]
        DOC["Docs / policies / RAG"]
        EXT["External tax/HR refs"]
    end

    subgraph Pipe["Data pipelines AWS"]
        ING["Ingest"]
        TR["Transform ELT"]
        WH[("Warehouse / Lake")]
        FEAT[("Feature / RAG store")]
    end

    subgraph AI["AI runtime"]
        PROMPT["Prompt + tools"]
        LLM["LLM / models"]
        AGENT["Agents / Cowork"]
    end

    subgraph Quality["AI QA & DQ Platform ★"]
        GSET[("Golden sets")]
        EVAL["Prompt evaluator"]
        HALL["Hallucination / bias probes"]
        RUBRIC["Response quality rubrics"]
        DQ["Pipeline validator"]
        DRIFT["Drift / anomaly detector"]
        SCHEMA["Schema guard"]
        GATE["CI/CD quality gates"]
        MET["Success metrics store"]
    end

    subgraph Delivery["Delivery"]
        GH["GitHub PR"]
        CI["CI workflows"]
        CD["Deploy"]
        OBS["Dashboards & alerts"]
    end

    Sources --> Pipe
    Pipe --> FEAT --> AI
    APP --> AGENT
    AGENT --> LLM
    PROMPT --> LLM

    GSET --> EVAL
    EVAL --> GATE
    HALL --> GATE
    RUBRIC --> GATE
    DQ --> GATE
    DRIFT --> GATE
    SCHEMA --> GATE
    GATE --> CI
    GH --> CI --> CD
    MET --> OBS
    GATE --> MET
    Pipe --> DQ
    Pipe --> SCHEMA
    FEAT --> DRIFT
    LLM --> EVAL
    LLM --> HALL
    LLM --> RUBRIC

    style Quality fill:#f6ffed,stroke:#52c41a
    style AI fill:#f9f0ff,stroke:#722ed1
    style Pipe fill:#e6fffb,stroke:#13c2c2
    style Delivery fill:#e6f4ff,stroke:#1677ff
```

## Current → Proposed

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    subgraph AsIs["Current"]
        A1["Manual prompt checks"]
        A2["Ad-hoc SQL"]
        A3["Release then react"]
    end

    subgraph ToBe["Proposed"]
        B1["Golden eval in CI"]
        B2["Data contracts + DQ gates"]
        B3["Ship with scorecards"]
    end

    AsIs -->|industrialize| ToBe

    style AsIs fill:#fff1f0,stroke:#ff4d4f
    style ToBe fill:#f6ffed,stroke:#52c41a
```

## Logical components

| Component | Responsibility | Primary code |
|-----------|----------------|--------------|
| Prompt evaluator | Suite runner, pass/fail thresholds | `src/ai_qa/prompt_evaluator.py` |
| Hallucination detector | Contradiction / unsupported claim signals | `src/ai_qa/hallucination_detector.py` |
| Response quality | Rubric scoring accuracy, tone, safety | `src/ai_qa/response_quality.py` |
| Pipeline validator | Ingest→transform→load assertions | `src/data_quality/pipeline_validator.py` |
| Anomaly / drift | Distribution & volume change detection | `src/data_quality/anomaly_detector.py` |
| Schema guard | Backward-compatible schema enforcement | `src/data_quality/schema_guard.py` |
| CI/CD gates | Aggregate gate decision for merge/release | `src/automation/cicd_gates.py` |
| API runner | TS regression for AI HTTP APIs | `src/automation/api_test_runner.ts` |
| Success metrics | Map to role KPIs | `src/metrics/success_metrics.py` |

## AI evaluation flow (proposed)

```mermaid
%%{init: {'theme': 'base'}}%%
sequenceDiagram
    autonumber
    participant Dev as Engineer
    participant PR as Pull Request
    participant CI as Quality Gates
    participant Eval as Prompt Evaluator
    participant Hall as Hallucination Detector
    participant Rub as Response Quality
    participant Met as Metrics

    Dev->>PR: Change prompt / tool / model config
    PR->>CI: Trigger AI QA workflow
    CI->>Eval: evaluate_prompt_suite(golden)
    Eval->>Hall: detect_hallucination_signals()
    Eval->>Rub: score_response()
    Hall-->>CI: signals + severity
    Rub-->>CI: rubric scores
    Eval-->>CI: suite pass rate
    CI->>Met: record SLIs
    alt All gates green
        CI-->>PR: ✅ Allow merge
    else Gate failed
        CI-->>PR: ❌ Block + failure report
    end
```

## Data pipeline validation flow (proposed)

```mermaid
%%{init: {'theme': 'base'}}%%
sequenceDiagram
    autonumber
    participant Air as Orchestrator
    participant Val as Pipeline Validator
    participant Sch as Schema Guard
    participant Dr as Drift Detector
    participant Gate as Quality Gate
    participant Alert as Slack / Pager

    Air->>Val: validate_pipeline_run(run_id)
    Val->>Sch: assert_schema_compatible()
    Val->>Dr: detect_data_drift()
    Sch-->>Val: ok / breaking change
    Dr-->>Val: drift score
    Val-->>Gate: DQ verdict
    alt Verdict FAIL
        Gate->>Alert: Page data owner
        Gate-->>Air: Stop promote bronze→gold
    else Verdict PASS
        Gate-->>Air: Promote datasets
    end
```

## Quality gates matrix

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    IN["Candidate change"] --> G1{"Schema compatible?"}
    G1 -->|No| FAIL["FAIL — block"]
    G1 -->|Yes| G2{"DQ rules pass?"}
    G2 -->|No| FAIL
    G2 -->|Yes| G3{"AI suite ≥ threshold?"}
    G3 -->|No| FAIL
    G3 -->|Yes| G4{"Hallucination severity OK?"}
    G4 -->|No| FAIL
    G4 -->|Yes| G5{"Latency / token / cost OK?"}
    G5 -->|No| FAIL
    G5 -->|Yes| PASS["PASS — promote"]

    style FAIL fill:#ff4d4f,stroke:#a8071a,color:#fff
    style PASS fill:#52c41a,stroke:#135200,color:#fff
    style IN fill:#e6f4ff,stroke:#1677ff
```

## SLO / SLI starter set

| Domain | SLI | Example SLO |
|--------|-----|-------------|
| AI accuracy | Golden suite pass rate | ≥ 95% on P0 suites |
| Hallucination | Critical signal rate | 0 critical on P0 |
| Latency | p95 AI API | ≤ feature budget (e.g. 2.5s) |
| Cost | Tokens / successful task | ≤ budget ±10% |
| Freshness | Max partition delay | ≤ 1h for core gold tables |
| Completeness | Null rate on key cols | ≤ baseline + 2pp |
| Drift | PSI / KL proxy | < alert threshold |
| Escape defects | AI/data Sev1–2 / month | Trending down QoQ |

## Phased rollout

```mermaid
%%{init: {'theme': 'base'}}%%
timeline
    title Rollout for MFV AI QA platform
    section Phase 0 — 2 weeks
      Foundations : Golden set template · schema guard · CI skeleton
    section Phase 1 — 6 weeks
      Pilot squad : One Cloud AI feature fully gated
      DQ on 2 pipelines : Freshness + null + row-count rules
    section Phase 2 — 12 weeks
      Multi-product : Shared framework adopted by N squads
      Metrics dashboard : Role success metrics live
    section Phase 3 — ongoing
      Agents / Cowork : Tool-call contract + sandbox mutation tests
      Standards : Org playbooks with QA Lead & AI Champions
```

## AWS-centric reference topology

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    subgraph AWS
        S3[("S3 raw/curated")]
        GLUE["Glue / EMR / dbt"]
        RS[("Redshift / Athena")]
        SM["SageMaker / Bedrock"]
        CW["CloudWatch"]
    end

    GH["GitHub Actions"] --> GATE["Quality gate jobs"]
    GATE --> S3
    GATE --> RS
    GATE --> SM
    GLUE --> S3
    GLUE --> RS
    SM --> CW
    GATE --> CW

    style GATE fill:#52c41a,stroke:#135200,color:#fff
    style AWS fill:#fff7e6,stroke:#fa8c16
```
