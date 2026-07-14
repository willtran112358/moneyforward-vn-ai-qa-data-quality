# ① Business — Money Forward context for AI QA & Data Quality

This section situates the **AI QA & Data Quality Specialist** role inside Money Forward’s product economics and MFV’s delivery model — from **product requirements** to **quality outcomes** that protect ARR/ARPA.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'primaryColor': '#e6f4ff', 'primaryBorderColor': '#1677ff', 'lineColor': '#595959'}}}%%
mindmap
  root((MF Business<br/>for AI QA))
    Products
      Money Forward Cloud
      AI Cowork
      PFM consumer
      Fintech / payments
    Economics
      Net sales growth
      SaaS ARR
      EBITDA / Business CF
      ARPA uplift via AI
    MFV Org
      Cross-functional hub
      AI SDLC Champions
      QA shift-left
      Data & ML partners
```

## Documents in this part

| Doc | Purpose |
|-----|---------|
| [product-model.md](product-model.md) | How MF products create value and where AI/data quality sits |
| [revenue-profit-outlook.md](revenue-profit-outlook.md) | Public FY25–FY28 trajectory and “grow or not” view |
| [ai-data-team-structure.md](ai-data-team-structure.md) | RACI-style view of AI, Data, QA collaboration at MFV |

---

## Product requirement hierarchy (production style)

How product intent flows into AI QA & Data Quality acceptance — the structure a Specialist operationalizes with Product.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '13px'}}}%%
flowchart TB
    subgraph Vision["L0 — Company vision"]
        V["No.1 AI Company · Autonomous back office"]
    end

    subgraph Portfolio["L1 — Product portfolio"]
        P1["MF Cloud<br/>Accounting / Expense / HR / Payroll"]
        P2["AI Cowork<br/>Jul 2026"]
        P3["AI Agents & Tax Return"]
        P4["PFM + Fintech adjacency"]
    end

    subgraph Epic["L2 — Product epics"]
        E1["Natural-language<br/>back-office tasks"]
        E2["Accurate journal / expense / HR actions"]
        E3["Trusted RAG on Cloud data + policy"]
        E4["Cost & latency within SKU budgets"]
    end

    subgraph PRD["L3 — Feature PRD / acceptance"]
        R1["Prompt & tool contracts"]
        R2["Golden cases & rubrics"]
        R3["Data freshness / schema SLAs"]
        R4["P0 safety: no silent mutations"]
    end

    subgraph QA["L4 — AI QA & DQ controls"]
        Q1["Eval suites in CI"]
        Q2["Pipeline DQ gates"]
        Q3["Hallucination / bias probes"]
        Q4["Success metrics readout"]
    end

    Vision --> Portfolio
    Portfolio --> Epic
    Epic --> PRD
    PRD --> QA

    style Vision fill:#003087,stroke:#001d4a,color:#fff
    style Portfolio fill:#1677ff,stroke:#003087,color:#fff
    style Epic fill:#722ed1,stroke:#391085,color:#fff
    style PRD fill:#13c2c2,stroke:#006d75,color:#fff
    style QA fill:#52c41a,stroke:#135200,color:#fff
```

---

## One-page business narrative

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '13px'}}}%%
flowchart TB
    CUST["SMBs · Mid-market · Enterprise<br/>in Japan (+ MFV engineering)"]
    CLOUD["Money Forward Cloud<br/>Accounting · Expense · HR · Payroll · Invoice · Legal"]
    AI["AI layer<br/>Tax Return · Agents · AI Cowork"]
    DATA["Data pipelines<br/>ETL/ELT · features · warehouses"]
    QA["AI QA & Data Quality<br/>Specialist"]

    CUST --> CLOUD
    CLOUD --> AI
    AI --> DATA
    QA -.->|validate outputs| AI
    QA -.->|validate integrity| DATA
    AI --> VALUE["Higher ARPA · stickiness · autonomous back office"]
    DATA --> VALUE

    style CUST fill:#f0f5ff,stroke:#2f54eb
    style CLOUD fill:#003087,stroke:#001d4a,color:#fff
    style AI fill:#722ed1,stroke:#391085,color:#fff
    style DATA fill:#13c2c2,stroke:#006d75,color:#fff
    style QA fill:#52c41a,stroke:#135200,color:#fff
    style VALUE fill:#faad14,stroke:#ad6800,color:#fff
```

---

## Product × quality requirement matrix (live mapping)

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    subgraph Products["Money Forward products"]
        direction TB
        A["Accounting AI"]
        X["Expense / Invoice AI"]
        H["HR / Payroll AI"]
        C["AI Cowork agent"]
    end

    subgraph Reqs["Product requirements (P0)"]
        direction TB
        R1["Correct action / classification"]
        R2["No hallucinated tax/policy"]
        R3["Tenant-safe data context"]
        R4["Latency & token within budget"]
        R5["Traceable decision + audit"]
    end

    subgraph Controls["QA / DQ requirement owners"]
        direction TB
        Q1["Golden prompt suites"]
        Q2["Hallucination severity gates"]
        Q3["Schema + isolation DQ"]
        Q4["CI cost/latency budgets"]
        Q5["Scorecards + incident taxonomy"]
    end

    A --> R1 & R2 & R4
    X --> R1 & R3 & R4
    H --> R1 & R2 & R5
    C --> R1 & R2 & R3 & R4 & R5

    R1 --> Q1
    R2 --> Q2
    R3 --> Q3
    R4 --> Q4
    R5 --> Q5

    style Products fill:#e6f4ff,stroke:#1677ff
    style Reqs fill:#fff7e6,stroke:#fa8c16
    style Controls fill:#f6ffed,stroke:#52c41a
    style C fill:#722ed1,stroke:#391085,color:#fff
```

---

## Value stream — requirement to business KPI

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    PR["Product<br/>requirement"] --> AC["AI acceptance<br/>criteria"]
    AC --> GATE["CI quality<br/>gate"]
    GATE --> SHIP["Safe ship<br/>to Cloud / Cowork"]
    SHIP --> USE["Customer<br/>task success"]
    USE --> KPI["ARR · ARPA · NPS<br/>· fewer Sev1 AI incidents"]

    style PR fill:#1677ff,stroke:#003087,color:#fff
    style AC fill:#722ed1,stroke:#391085,color:#fff
    style GATE fill:#13c2c2,stroke:#006d75,color:#fff
    style SHIP fill:#52c41a,stroke:#135200,color:#fff
    style USE fill:#fa8c16,stroke:#ad6800,color:#fff
    style KPI fill:#003087,stroke:#001d4a,color:#fff
```

---

## Docs map in this folder (business package)

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    ROOT["docs/01-business/"]
    ROOT --> R["README.md<br/>★ this file"]
    ROOT --> PM["product-model.md<br/>portfolio & AI surfaces"]
    ROOT --> RP["revenue-profit-outlook.md<br/>grow-or-not economics"]
    ROOT --> TS["ai-data-team-structure.md<br/>RACI · cadence · topology"]

    R --> PM
    R --> RP
    R --> TS
    PM --> OUT["Where quality failures<br/>hurt money"]
    RP --> JUST["Why invest in AI QA now"]
    TS --> RUN["Who runs which gate"]

    style ROOT fill:#003087,stroke:#001d4a,color:#fff
    style R fill:#1677ff,stroke:#003087,color:#fff
    style PM fill:#e6f4ff,stroke:#1677ff
    style RP fill:#fff7e6,stroke:#fa8c16
    style TS fill:#f6ffed,stroke:#52c41a
    style OUT fill:#fff1f0,stroke:#ff4d4f
    style JUST fill:#f9f0ff,stroke:#722ed1
    style RUN fill:#e6fffb,stroke:#13c2c2
```

**Bottom line:** AI features amplify ARR/ARPA only if outputs are trustworthy and training/inference data stays clean. This role is the quality control plane for that bet.
