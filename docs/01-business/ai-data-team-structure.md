# AI / Data / QA team structure (MFV lens)

> Blends public MFV priorities (AI SDLC Champions, shift-left QA, cross-functional hub) with a practical RACI for the **AI QA & Data Quality Specialist** role reporting to **QA Lead**.

## Org placement

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    subgraph MFG["Money Forward Group"]
        PD["Product (JP)"]
        ENG["Product Engineering"]
        DS["Data Science / ML"]
        DE["Data Engineering"]
    end

    subgraph MFV["Money Forward Vietnam — Tech Hub"]
        QA["QA Lead"]
        AIQA["AI QA & Data Quality<br/>Specialist ★"]
        QAE["QA Engineers"]
        AIC["AI SDLC Champions"]
        DEV["Feature squads<br/>Java/Rails/Go/TS"]
    end

    QA --> AIQA
    QA --> QAE
    AIQA -.->|partner| DS
    AIQA -.->|partner| DE
    AIQA -.->|partner| PD
    AIQA -.->|standards| AIC
    AIQA -.->|embed checks| DEV

    style AIQA fill:#52c41a,stroke:#135200,color:#fff
    style QA fill:#1677ff,stroke:#003087,color:#fff
    style MFV fill:#e6f4ff,stroke:#1677ff
    style MFG fill:#fafafa,stroke:#8c8c8c
```

## Collaboration graph

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    AIQA["AI QA & DQ ★"]

    AIQA -->|"acceptance & rubrics"| PM["Product Managers"]
    AIQA -->|"eval metrics & golden sets"| ML["AI / ML Engineers"]
    AIQA -->|"pipeline contracts & DQ rules"| DE["Data Engineers"]
    AIQA -->|"shared frameworks"| QA["QA Team"]
    AIQA -->|"CI gates & observability"| DEV["DevOps / Platform"]
    AIQA -->|"shift-left coaching"| AIC["AI SDLC Champions"]

    style AIQA fill:#52c41a,stroke:#135200,color:#fff
    style PM fill:#fff7e6,stroke:#fa8c16
    style ML fill:#f9f0ff,stroke:#722ed1
    style DE fill:#e6fffb,stroke:#13c2c2
    style QA fill:#e6f4ff,stroke:#1677ff
    style DEV fill:#fff1f0,stroke:#ff4d4f
    style AIC fill:#f6ffed,stroke:#52c41a
```

## RACI (core responsibilities from JD)

| Activity | AI QA Specialist | QA Lead | AI/ML Eng | Data Eng | Product |
|----------|------------------|---------|-----------|----------|---------|
| AI test strategy | **A/R** | A | C | C | C |
| Prompt / response eval | **R** | C | C | I | C |
| Hallucination / bias probes | **R** | C | C | I | C |
| Acceptance criteria for AI features | **R** | C | C | I | **A** |
| ETL/ELT validation rules | **R** | C | I | **A** | I |
| Dataset / drift monitors | **R** | C | C | **A** | I |
| Model metric dashboards | **R** | C | **A** | C | C |
| Automation framework | **R** | A | C | C | I |
| CI/CD quality gates | **R** | A | C | C | I |
| Standards & playbooks | **R** | **A** | C | C | C |

*R = Responsible, A = Accountable, C = Consulted, I = Informed*

## Team topology for delivery

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    subgraph Platform["Shared quality platform"]
        F["Eval framework<br/>Python"]
        DQ["DQ rule engine<br/>SQL + Python"]
        TS["API automation<br/>TypeScript"]
        CI["GitHub Actions / CI gates"]
    end

    subgraph Squads["Product squads"]
        S1["Accounting AI"]
        S2["Expense / Invoice AI"]
        S3["HR / Payroll AI"]
        S4["AI Cowork"]
    end

    Platform --> Squads
    Spec["AI QA Specialist"] --> Platform
    Spec --> Embed["Embedded review<br/>in squad AI PRs"]

    style Platform fill:#003087,stroke:#001d4a,color:#fff
    style Spec fill:#52c41a,stroke:#135200,color:#fff
    style Squads fill:#f0f5ff,stroke:#2f54eb
```

## Capacity model (suggested)

| Focus | Approx. time mix | Outcome |
|-------|------------------|---------|
| AI system QA | 35% | Prompt suites, judge rubrics, edge cases |
| Data pipeline / DQ | 30% | Ingest–transform–load checks, anomalies |
| Dataset & model eval | 15% | Drift, precision/recall, partner with DS |
| Automation & CI | 15% | Frameworks, gates, flaky reduction |
| Standards & enablement | 5% | Guidelines, office hours with Champions |

## Communication cadence

```mermaid
%%{init: {'theme': 'base'}}%%
timeline
    title Suggested operating rhythm
    section Daily
      CI gate watch : Failures triaged with owners
    section Weekly
      AI quality review : Golden-set deltas · top failures
      Pipeline DQ standup : Schema · freshness · anomalies
    section Bi-weekly
      Product accept sync : Rubrics for upcoming AI ships
    section Monthly
      Metrics readout : Accuracy · latency · cost · escape defects
      Standards refresh : Playbook updates with QA Lead
```
