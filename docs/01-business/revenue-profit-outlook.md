# Revenue & profit outlook — grow or not?

> **Independent synthesis from public IR / press (FY11 period).** Not official MF guidance. Used to justify why AI QA investment is an enabler of growth, not a cost center.

## Snapshot (public)

| Signal | Public indicator | Direction |
|--------|------------------|-----------|
| FY25 revenue | Net sales topped ~¥50.35bn; group hit ~101% revenue target | **Grow** |
| FY25 EBITDA | Strong vs plan (~146% of EBITDA target in MFV HYAH narrative) | **Improve** |
| FY26 net sales guidance | ¥53.4–57.55bn (YoY ~+17.5% ~ +26.6%) | **Grow** |
| FY26 SaaS ARR (revised scope) | ~¥49.7–52.5bn range after Fintech ARR inclusion | **Grow** |
| Medium-term (FY28) | Revenue ~¥90bn · EBITDA ~¥27bn · Business CF ~¥18bn targets framed | **Grow + profitable cash** |
| AI strategy | Resource concentration to Business + AI; ARPA +30–40% aspiration via AI | **AI-linked upside** |

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'xyChart': {'plotColorPalette': '#1677ff, #52c41a'}}}}%%
xychart-beta
    title "Consolidated net sales trajectory (JPY bn, public/illustrative)"
    x-axis [FY24, FY25, FY26G, FY28T]
    y-axis "JPY bn" 0 --> 100
    bar [40, 50.35, 55.5, 90]
    line [40, 50.35, 55.5, 90]
```

```mermaid
%%{init: {'theme': 'base'}}%%
pie showData
    title Illustrative FY26 growth narrative mix (weight on quality risk)
    "SaaS / Cloud ARR expansion" : 40
    "AI features & ARPA uplift" : 25
    "Cross-sell / up-sell" : 20
    "Fintech / other" : 15
```

## Profitability path

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart TB
    subgraph FY25["FY25 — scale proven"]
        R1["Revenue > ¥50bn"]
        E1["EBITDA beat plan"]
    end

    subgraph FY26["FY26 — growth + margin focus"]
        R2["Sales ¥53.4–57.55bn"]
        C1["Business CF emphasis"]
        AI1["AI Cowork launch"]
    end

    subgraph FY28["FY28 — medium-term"]
        R3["~¥90bn revenue target"]
        E3["~¥27bn EBITDA target"]
        CF["~¥18bn Business CF"]
    end

    FY25 --> FY26 --> FY28

    style FY25 fill:#e6f4ff,stroke:#1677ff
    style FY26 fill:#f9f0ff,stroke:#722ed1
    style FY28 fill:#f6ffed,stroke:#52c41a
```

| Lens | Verdict | Why AI QA matters |
|------|---------|-------------------|
| Top line | **Positive growth** | AI features differentiate Cloud; bad outputs create churn / support load that tax growth |
| Margins / CF | **Improving toward profitable scale** | Automated QA cuts escape defects; token/cost budgets protect gross margin of AI SKUs |
| ARPA via AI | **Stated strategic bet** | Evaluation rigor is the only way ARPA claims survive real customer usage |
| Risk | Model/data incidents | One bad payroll/tax automation story outweighs a quarter of marketing |

## “Grow or not?” — scored view

```mermaid
%%{init: {'theme': 'base'}}%%
quadrantChart
    title Growth vs AI-quality dependency
    x-axis Low AI dependency --> High AI dependency
    y-axis Slow growth --> Fast growth
    quadrant-1 AI quality critical
    quadrant-2 Classic SaaS scale
    quadrant-3 Legacy maintenance
    quadrant-4 Speculative AI only
    Cloud core ARR: [0.35, 0.72]
    AI Cowork / Agents: [0.82, 0.78]
    PFM engagement: [0.40, 0.55]
    Digital worker / outsourcing: [0.70, 0.68]
```

**Conclusion:** Group trajectory is **growth with a deliberate AI monetization wave**. The AI QA & Data Quality role is a **force multiplier** on that wave — protecting ARR expansion and margin by preventing AI/data regressions from reaching production.

## Quality ROI sketch (illustrative)

| Investment | Prevented failure class | Economic effect |
|------------|-------------------------|-----------------|
| Prompt regression suite | Hallucinated journal / policy | Avoid support spikes & trust loss |
| Schema / drift gates | Silent feature skew | Avoid silent model degradation |
| CI cost/latency budgets | Token overrun | Protect AI product unit economics |
| Dataset validation | Train/serve skew | Higher precision/recall in prod |
