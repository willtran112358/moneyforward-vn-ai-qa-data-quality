# ① Business — Money Forward context for AI QA & Data Quality

This section situates the **AI QA & Data Quality Specialist** role inside Money Forward’s product economics and MFV’s delivery model.

```mermaid
%%{init: {'theme': 'base'}}%%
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

**Bottom line:** AI features amplify ARR/ARPA only if outputs are trustworthy and training/inference data stays clean. This role is the quality control plane for that bet.
