# Current state — quality posture (assumed baseline)

> Constructed as a realistic **as-is** for a fast-moving multi-product SaaS/AI org (MFV hub). Use as gap baseline for the proposed design — not an audit of an internal MF system.

## As-is flow

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    subgraph Dev["Feature delivery"]
        PR["PR with AI feature / prompt"]
        UT["Unit tests<br/>(mostly non-AI)"]
        MAN["Manual exploratory<br/>prompt poking"]
    end

    subgraph Data["Data path"]
        ETL["ETL/ELT jobs"]
        SQL["Ad-hoc SQL checks"]
        AL["Sparse alerts"]
    end

    subgraph Prod["Production"]
        REL["Release"]
        INC["User / support<br/>discovers issues"]
    end

    PR --> UT --> MAN --> REL
    ETL --> SQL --> AL
    REL --> INC
    ETL --> REL

    style MAN fill:#fffbe6,stroke:#faad14
    style SQL fill:#fffbe6,stroke:#faad14
    style INC fill:#fff1f0,stroke:#ff4d4f
    style REL fill:#ffccc7,stroke:#ff4d4f
```

## Pain points mapped to JD responsibilities

```mermaid
%%{init: {'theme': 'base'}}%%
mindmap
  root((Current gaps))
    AI System QA
      No stable golden sets
      Weak hallucination probes
      Unclear acceptance criteria
      Prompt edits without regression
    Data Pipeline Testing
      Schema drift late discovery
      Source vs warehouse mismatches
      Missing partition detection slow
    Dataset and Model Eval
      Drift dashboards incomplete
      Metrics not tied to ship gates
    Automation
      AI checks not in CI
      Few API contract suites for AI
    Process
      Standards tribal knowledge
      Weak product-eval partnership
```

## Risk heat map

```mermaid
%%{init: {'theme': 'base'}}%%
quadrantChart
    title Likelihood vs Impact of quality failures
    x-axis Rare --> Frequent
    y-axis Low impact --> High impact
    quadrant-1 Urgent fixes
    quadrant-2 Watch closely
    quadrant-3 Nice-to-have
    quadrant-4 Low priority
    Agent wrong mutation: [0.45, 0.92]
    Hallucinated tax advice: [0.55, 0.88]
    Schema drift silent: [0.70, 0.75]
    Token cost spike: [0.60, 0.55]
    Flaky prompt wording: [0.75, 0.35]
    Minor UI copy variance: [0.80, 0.20]
```

## Tooling today (typical)

| Layer | Common tools | Gap |
|-------|--------------|-----|
| App QA | Selenium/Playwright, API Postman/Jest | Thin LLM-specific assertions |
| Data | SQL notebooks, some Great Expectations | Not enforced as merge/release gates |
| ML | Offline notebooks for metrics | Offline ≠ ship blocker |
| Observability | Logs/metrics/APM | Missing AI-specific quality SLIs |
| Process | PR review | No AI quality checklist standard |

## What “good enough” looks missing

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    subgraph Missing["Missing control planes"]
        M1["Golden dataset registry"]
        M2["Eval scorecards in CI"]
        M3["Data contract CI"]
        M4["Incident taxonomy<br/>AI vs Data"]
        M5["Cost / latency budgets"]
    end

    Missing --> Effect["Late detection · rework · trust risk"]

    style Missing fill:#fff1f0,stroke:#ff4d4f
    style Effect fill:#ff4d4f,stroke:#a8071a,color:#fff
```

**Summary:** Delivery velocity is high; AI quality and data integrity controls are still **human-speed**. The proposed architecture makes them **pipeline-speed**.
