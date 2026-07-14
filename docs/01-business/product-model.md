# Money Forward product model (for AI QA)

> Sources: corp.moneyforward.com press, FY guidance materials, moneyforward.vn careers/site. Simplified model for QA / data-quality scoping.

## Product landscape

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    subgraph B2B["Business segment — Money Forward Cloud"]
        direction LR
        A["Accounting / Bookkeeping"]
        E["Expense / Invoice / Payable"]
        H["HR / Attendance / Payroll"]
        L["Contract / Legal"]
        O["Outsourcing / Digital worker"]
    end

    subgraph AI_LAYER["AI product layer (growing)"]
        direction LR
        T["AI Tax Return"]
        AG["AI Agents / functions"]
        CW["AI Cowork<br/>(Jul 2026)"]
    end

    subgraph B2C["Home / Consumer"]
        PFM["PFM — Money Forward ME<br/>~17.8M users"]
    end

    subgraph FIN["Fintech"]
        PAY["Payments / lending adjacencies"]
    end

    B2B --> AI_LAYER
    AI_LAYER --> OUT["Autonomous back-office outcomes"]
    B2C --> ENG["Engagement & ecosystem"]
    FIN --> ARR["SaaS / Fintech ARR"]

    style B2B fill:#e6f4ff,stroke:#1677ff
    style AI_LAYER fill:#f9f0ff,stroke:#722ed1
    style B2C fill:#fff7e6,stroke:#fa8c16
    style FIN fill:#f6ffed,stroke:#52c41a
    style OUT fill:#003087,stroke:#001d4a,color:#fff
```

## Value chain — where quality failures hurt money

```mermaid
%%{init: {'theme': 'base'}}%%
sequenceDiagram
    autonumber
    participant User as Back-office user
    participant Cloud as MF Cloud apps
    participant AI as AI feature / Cowork
    participant Pipe as Data pipeline
    participant WH as Warehouse / features
    participant Model as Model / LLM

    User->>Cloud: Create invoice / expense / journal
    Cloud->>Pipe: Events & entity changes
    Pipe->>WH: Transform + load
    WH->>Model: Context / features / RAG docs
    User->>AI: Natural language task
    AI->>Model: Prompt + tools + MCP-like ops
    Model-->>AI: Action plan / answer
    AI-->>Cloud: Create/update records
    AI-->>User: Confirmation

    Note over Pipe,WH: Data Quality Specialist scope
    Note over AI,Model: AI QA Specialist scope
```

## AI surfaces that need systematic QA

| Surface | Example failure | QA focus |
|---------|-----------------|----------|
| Generative answers | Hallucinated tax rule / account code | Prompt suites, golden answers, cite-check |
| Agent actions | Wrong journal / payroll mutation | Tool-call contract tests, dry-run sandbox |
| Classification | Mis-tagged expense category | Precision/recall + confusion matrices |
| RAG / retrieval | Stale policy or wrong tenant docs | Retrieval hit-rate, freshness SLO |
| Summaries | Unstable / biased phrasing | Consistency & bias probes |
| Cost / latency | Token spikes in production | Budget SLOs in CI + runtime monitors |

## Data domains that need pipeline DQ

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    subgraph Sources
        S1["OLTP apps<br/>Accounting DB"]
        S2["Event streams"]
        S3["3rd-party tax/HR refs"]
        S4["Document stores"]
    end

    subgraph Medallion
        B["Bronze raw"]
        Si["Silver cleansed"]
        G["Gold curated"]
        F["Feature / RAG store"]
    end

    subgraph Consumers
        M["Training jobs"]
        I["Online inference"]
        BI["BI / IR metrics"]
    end

    Sources --> B --> Si --> G --> F
    F --> Consumers

    style B fill:#fff1f0,stroke:#ff4d4f
    style Si fill:#fffbe6,stroke:#faad14
    style G fill:#f6ffed,stroke:#52c41a
    style F fill:#f9f0ff,stroke:#722ed1
```

**Integrity checks that belong to this role:** schema drift, null spikes, referential breaks between Cloud entities and warehouse, PII leakage into training sets, tenant isolation, delayed/missing partitions, transformation regressions between source and gold.

## MFV products & engineering reality

Money Forward Vietnam is a **delivery hub** across many Cloud/AI products (public materials reference **45+** products and high release volume). Practical implication for AI QA:

- Shared **test frameworks** and **quality standards** beat one-off scripts per squad.
- Shift-left: acceptance criteria for AI features must be written with Product **before** model/prompt ship.
- Automation must plug into existing **CI/CD** (AWS-friendly) used by multi-national product engineering teams.
