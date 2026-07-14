# ② Solution design — AI QA & Data Quality

Design artifacts for how Money Forward Vietnam can industrialize AI testing and data validation — from today’s fragmented checks to a **gated, production-grade quality platform** shared across Cloud / AI Cowork squads.

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    C["Current state<br/>docs/current-state.md"] --> G["Gap analysis"]
    G --> P["Proposed architecture<br/>docs/proposed-architecture.md"]
    P --> O["Operating model<br/>SLOs · gates · playbooks"]

    style C fill:#fff1f0,stroke:#ff4d4f
    style G fill:#fffbe6,stroke:#faad14
    style P fill:#f6ffed,stroke:#52c41a
    style O fill:#e6f4ff,stroke:#1677ff
```

## Documents

| Doc | Content |
|-----|---------|
| [current-state.md](current-state.md) | Assumed as-is quality posture & pain points |
| [proposed-architecture.md](proposed-architecture.md) | Target AI QA + DQ platform architecture |

## Design principles

1. **Shift-left** — acceptance rubrics before prompt/model merge.
2. **Evidence-based** — every AI ship carries eval scorecards, not vibes.
3. **Data contracts** — pipelines expose schema + freshness SLAs that CI can fail.
4. **Automate the boring, judge the hard** — deterministic DQ + LLM-as-judge with human goldens.
5. **Cost is quality** — latency/token budgets are first-class acceptance criteria.
6. **Multi-product scale** — shared framework for 45+ MFV-touched products.

---

## Production target architecture (C4-style container view)

Real production shape: product apps + data plane + AI runtime + **shared quality control plane** on AWS with GitHub CI as the enforcement point.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '12px'}}}%%
flowchart TB
    subgraph Users["Actors"]
        U1["Back-office user"]
        U2["MFV Engineer"]
        U3["QA Lead / AI QA Specialist ★"]
    end

    subgraph Edge["Product edge"]
        WEB["MF Cloud Web / Mobile"]
        API["Cloud Domain APIs"]
        CW["AI Cowork UI"]
    end

    subgraph AIRuntime["AI runtime — production"]
        ORCH["Agent orchestrator"]
        PROMPT["Prompt + tool registry"]
        LLM["Bedrock / LLM gateway"]
        TOOLS["Cloud mutation tools<br/>sandbox → prod"]
        RAG["RAG / feature retrieval"]
    end

    subgraph DataPlane["Data plane — AWS"]
        CDC["CDC / Events"]
        BRZ[("S3 Bronze")]
        SLV[("S3 Silver")]
        GLD[("Warehouse Gold")]
        FEAT[("Feature / Vector store")]
        JOBS["Glue / EMR / dbt"]
    end

    subgraph QualityPlane["Quality control plane ★ productionized"]
        GSET[("Golden set registry")]
        EVAL["Prompt evaluator"]
        HALL["Hallucination / bias"]
        RUB["Response rubrics"]
        DQ["Pipeline validator"]
        SCH["Schema guard"]
        DR["Drift / anomaly"]
        GATE["Quality gate service"]
        MET[("Metrics / SLI store")]
        OBS["CloudWatch · Slack · Pager"]
    end

    subgraph Delivery["Delivery plane"]
        GH["GitHub monorepo / product repos"]
        GHA["GitHub Actions"]
        ART[("Artifacts · scorecards")]
        CD["Deploy pipelines"]
    end

    U1 --> WEB & CW
    WEB --> API
    CW --> ORCH
    API --> ORCH
    ORCH --> PROMPT --> LLM
    ORCH --> TOOLS
    ORCH --> RAG
    RAG --> FEAT
    API --> CDC --> BRZ --> JOBS --> SLV --> GLD --> FEAT

    U2 --> GH --> GHA --> GATE
    U3 --> GSET & GATE & MET
    GSET --> EVAL & HALL & RUB
    GLD --> DQ & SCH & DR
    EVAL & HALL & RUB & DQ & SCH & DR --> GATE
    GATE --> ART --> MET --> OBS
    GHA --> CD
    GATE -.->|block promote| CD
    GATE -.->|block bronze→gold| JOBS

    style QualityPlane fill:#f6ffed,stroke:#52c41a
    style AIRuntime fill:#f9f0ff,stroke:#722ed1
    style DataPlane fill:#e6fffb,stroke:#13c2c2
    style Delivery fill:#e6f4ff,stroke:#1677ff
    style Users fill:#fff7e6,stroke:#fa8c16
    style GATE fill:#52c41a,stroke:#135200,color:#fff
    style U3 fill:#52c41a,stroke:#135200,color:#fff
```

---

## Deployment & environment topology

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    subgraph DEV["dev"]
        D1["Feature branch"]
        D2["Local golden + unit"]
    end

    subgraph CI["ci"]
        C1["PR checks"]
        C2["AI suite + DQ gates"]
        C3["API contract tests"]
    end

    subgraph STG["staging"]
        S1["Shadow eval on prod-like data"]
        S2["Agent dry-run sandbox"]
        S3["Canary scorecards"]
    end

    subgraph PRD["production"]
        P1["Online monitors"]
        P2["Drift / freshness SLOs"]
        P3["Incident taxonomy"]
    end

    DEV --> CI --> STG --> PRD
    PRD -.->|regressions feed goldens| DEV

    style DEV fill:#e6f4ff,stroke:#1677ff
    style CI fill:#fff7e6,stroke:#fa8c16
    style STG fill:#f9f0ff,stroke:#722ed1
    style PRD fill:#f6ffed,stroke:#52c41a
```

---

## Quality gate state machine (release blocker)

```mermaid
%%{init: {'theme': 'base'}}%%
stateDiagram-v2
    [*] --> CandidateChange
    CandidateChange --> SchemaCheck
    SchemaCheck --> SchemaFail: incompatible
    SchemaCheck --> DQCheck: ok
    DQCheck --> DQFail: null/freshness/ref fail
    DQCheck --> AIEval: ok
    AIEval --> AIFail: pass_rate / hallucination
    AIEval --> BudgetCheck: ok
    BudgetCheck --> BudgetFail: latency/token overrun
    BudgetCheck --> Approved: ok
    SchemaFail --> [*]
    DQFail --> [*]
    AIFail --> [*]
    BudgetFail --> [*]
    Approved --> Promote
    Promote --> [*]

    classDef fail fill:#ff4d4f,color:#fff,stroke:#a8071a
    classDef ok fill:#52c41a,color:#fff,stroke:#135200
    classDef mid fill:#1677ff,color:#fff,stroke:#003087
    class SchemaFail,DQFail,AIFail,BudgetFail fail
    class Approved,Promote ok
    class CandidateChange,SchemaCheck,DQCheck,AIEval,BudgetCheck mid
```

---

## Platform component → repo file mapping

How the **solution design** maps onto this repository’s production sample layout.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '12px'}}}%%
flowchart TB
    subgraph Design["Solution design concepts"]
        D1["AI eval platform"]
        D2["Data contract / DQ"]
        D3["CI enforcement"]
        D4["KPI / success metrics"]
        D5["Config as code"]
    end

    subgraph Files["Productionized sample files"]
        F1["src/ai_qa/*.py"]
        F2["src/data_quality/*.py"]
        F3["src/automation/cicd_gates.py<br/>+ api_test_runner.ts"]
        F4["src/metrics/success_metrics.py"]
        F5["configs/*.json|yaml"]
        F6[".github/workflows/quality-gates.yml"]
        F7["docs/02-solution-design/*.md"]
    end

    D1 --> F1
    D2 --> F2
    D3 --> F3 & F6
    D4 --> F4
    D5 --> F5
    Design --> F7

    style Design fill:#003087,stroke:#001d4a,color:#fff
    style Files fill:#f6ffed,stroke:#52c41a
    style D1 fill:#722ed1,stroke:#391085,color:#fff
    style D2 fill:#13c2c2,stroke:#006d75,color:#fff
    style D3 fill:#fa8c16,stroke:#ad6800,color:#fff
    style D4 fill:#52c41a,stroke:#135200,color:#fff
    style D5 fill:#1677ff,stroke:#003087,color:#fff
```

---

## Current → proposed capability uplift

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    subgraph AsIs["Current (assumed)"]
        A1["Manual prompt poking"]
        A2["Ad-hoc SQL notebooks"]
        A3["Ship then react to incidents"]
        A4["Tribal AI standards"]
    end

    subgraph ToBe["Proposed (production)"]
        B1["Golden suites + LLM judge in CI"]
        B2["Data contracts on every pipeline"]
        B3["Scorecard-gated releases"]
        B4["Org playbooks + AI Champions"]
    end

    A1 -->|industrialize| B1
    A2 -->|industrialize| B2
    A3 -->|industrialize| B3
    A4 -->|industrialize| B4

    style AsIs fill:#fff1f0,stroke:#ff4d4f
    style ToBe fill:#f6ffed,stroke:#52c41a
```

---

## Cross-product shared platform (MFV hub scale)

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    PLATFORM["Shared AI QA & DQ Platform<br/>gates · goldens · contracts · metrics"]

    PLATFORM --> S1["Accounting squad"]
    PLATFORM --> S2["Expense / Invoice squad"]
    PLATFORM --> S3["HR / Payroll squad"]
    PLATFORM --> S4["AI Cowork squad"]
    PLATFORM --> S5["Data platform / DE"]

    S1 & S2 & S3 & S4 --> OUT["Consistent quality bar<br/>across 45+ MFV-touched products"]
    S5 --> OUT

    style PLATFORM fill:#003087,stroke:#001d4a,color:#fff
    style S1 fill:#e6f4ff,stroke:#1677ff
    style S2 fill:#e6f4ff,stroke:#1677ff
    style S3 fill:#e6f4ff,stroke:#1677ff
    style S4 fill:#f9f0ff,stroke:#722ed1
    style S5 fill:#e6fffb,stroke:#13c2c2
    style OUT fill:#52c41a,stroke:#135200,color:#fff
```

Deep dive diagrams (sequences, AWS topology, rollout timeline) live in [proposed-architecture.md](proposed-architecture.md) and gap analysis in [current-state.md](current-state.md).
