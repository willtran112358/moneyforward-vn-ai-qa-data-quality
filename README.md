# Money Forward Vietnam — AI QA & Data Quality Solution

> **Proposal repository** aligned with the **AI QA & Data Quality Specialist** role (Hanoi, Quality Assurance) at [Money Forward Vietnam](https://moneyforward.vn/) — ensuring quality, reliability, and performance of AI-driven Money Forward Cloud products and the data pipelines that power them.

| Item | Detail |
|------|--------|
| Company | Money Forward, Inc. (TSE: 3994) · Money Forward Vietnam (MFV) |
| Focus role | AI QA & Data Quality Specialist |
| Scope | AI output QA · Pipeline & dataset validation · Test automation · CI/CD quality gates |
| Stack | Python · TypeScript · SQL · AWS · LLM eval · Great Expectations-style rules |

---

## Repository map — 3 big parts

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'primaryColor': '#e6f4ff', 'primaryBorderColor': '#1677ff', 'lineColor': '#595959', 'fontSize': '14px'}}}%%
flowchart TB
    ROOT["💰 MFV AI QA & Data Quality<br/>Solution Repo"]

    ROOT --> B["① BUSINESS"]
    ROOT --> S["② SOLUTION DESIGN"]
    ROOT --> E["③ ENGINEERING"]

    B --> B1["Product model<br/>MF Cloud · AI Cowork · PFM"]
    B --> B2["Revenue & profit<br/>FY25→FY28 outlook"]
    B --> B3["AI / Data / QA<br/>team structure"]

    S --> S1["Current state<br/>gaps & risks"]
    S --> S2["Proposed architecture<br/>AI QA + Data DQ"]
    S --> S3["Operating model<br/>gates · SLOs · playbooks"]

    E --> E1["Main flows<br/>eval · pipeline · CI"]
    E --> E2["Core modules<br/>Python + TypeScript"]
    E --> E3["Tests & configs<br/>quality rules"]

    style ROOT fill:#003087,stroke:#001d4a,color:#fff
    style B fill:#e6f7ff,stroke:#1677ff,color:#003087
    style S fill:#f6ffed,stroke:#52c41a,color:#135200
    style E fill:#fff7e6,stroke:#fa8c16,color:#873800
    style B1 fill:#bae0ff,stroke:#1677ff
    style B2 fill:#bae0ff,stroke:#1677ff
    style B3 fill:#bae0ff,stroke:#1677ff
    style S1 fill:#d9f7be,stroke:#52c41a
    style S2 fill:#d9f7be,stroke:#52c41a
    style S3 fill:#d9f7be,stroke:#52c41a
    style E1 fill:#ffe7ba,stroke:#fa8c16
    style E2 fill:#ffe7ba,stroke:#fa8c16
    style E3 fill:#ffe7ba,stroke:#fa8c16
```

| Part | Path | What you get |
|------|------|--------------|
| **① Business** | [`docs/01-business/`](docs/01-business/) | MF product model, public financial trajectory, MFV AI/Data/QA org view |
| **② Solution design** | [`docs/02-solution-design/`](docs/02-solution-design/) | Current vs proposed AI QA + data-quality architecture |
| **③ Engineering** | [`docs/03-engineering/`](docs/03-engineering/) + [`src/`](src/) | Main flows, core functions, sample automation code |

---

## Why this role matters now

Money Forward is executing an **AI-first** strategy: accelerate AI features/agents toward an autonomous back office, launch **Money Forward AI Cowork** (Jul 2026), and grow Business-segment ARPA via AI value-add. MFV acts as a **cross-functional tech hub** (45+ products) with explicit priorities on **AI SDLC**, **shift-left QA**, and **delivery quality**.

```mermaid
%%{init: {'theme': 'base'}}%%
flowchart LR
    subgraph STRATEGY["Group AI Strategy"]
        A1["No.1 AI Company"]
        A2["Autonomous<br/>Back Office"]
        A3["AI Cowork<br/>Jul 2026"]
    end

    subgraph MFV["Money Forward Vietnam"]
        M1["Cross-functional hub"]
        M2["AI SDLC Champions"]
        M3["Shift-left QA"]
    end

    subgraph ROLE["AI QA & Data Quality Specialist"]
        R1["AI output validation"]
        R2["Pipeline / dataset DQ"]
        R3["Automation in CI/CD"]
    end

    STRATEGY --> MFV --> ROLE
    ROLE --> OUT["Better accuracy · fewer<br/>prod AI/data failures"]

    style STRATEGY fill:#003087,stroke:#001d4a,color:#fff
    style MFV fill:#1677ff,stroke:#003087,color:#fff
    style ROLE fill:#52c41a,stroke:#135200,color:#fff
    style OUT fill:#fffbe6,stroke:#faad14,color:#873800
```

---

## Success metrics (role-aligned)

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'xyChart': {'plotColorPalette': '#1677ff, #52c41a, #fa8c16, #eb2f96'}}}}%%
xychart-beta
    title "Target direction — illustrative SLA improvements (baseline → 2H)"
    x-axis [Accuracy, LatencyP95, AutoCoverage, ProdIncidents]
    y-axis "Index (baseline=100)" 0 --> 160
    bar [100, 100, 100, 100]
    line [118, 85, 145, 55]
```

| Metric | Baseline intent | Target direction |
|--------|-----------------|------------------|
| AI output accuracy / reliability | Establish golden sets & judge rubrics | ↑ accuracy, ↓ hallucinations |
| Latency / token / cost | Instrument per feature | Stay within SLO budgets |
| Early pipeline / dataset detection | Schema + anomaly gates | Catch before training/inference |
| Automation coverage | Manual-heavy AI checks | ↑ CI gates for AI + DQ |
| Production issues from AI/data | Track incident taxonomy | ↓ severity & recurrence |

---

## Quick start (engineering samples)

```bash
# Python package & tests
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q

# TypeScript API regression runner
npm install
npm test
```

**Main entry points**

| Flow | File | Function |
|------|------|----------|
| Prompt / LLM eval | [`src/ai_qa/prompt_evaluator.py`](src/ai_qa/prompt_evaluator.py) | `evaluate_prompt_suite()` |
| Hallucination / consistency | [`src/ai_qa/hallucination_detector.py`](src/ai_qa/hallucination_detector.py) | `detect_hallucination_signals()` |
| Response quality rubric | [`src/ai_qa/response_quality.py`](src/ai_qa/response_quality.py) | `score_response()` |
| ETL/ELT validation | [`src/data_quality/pipeline_validator.py`](src/data_quality/pipeline_validator.py) | `validate_pipeline_run()` |
| Drift / anomaly | [`src/data_quality/anomaly_detector.py`](src/data_quality/anomaly_detector.py) | `detect_data_drift()` |
| Schema guard | [`src/data_quality/schema_guard.py`](src/data_quality/schema_guard.py) | `assert_schema_compatible()` |
| CI quality gate | [`src/automation/cicd_gates.py`](src/automation/cicd_gates.py) | `run_quality_gates()` |
| API regression (TS) | [`src/automation/api_test_runner.ts`](src/automation/api_test_runner.ts) | `runApiSuite()` |

---

## Documentation index

### ① Business
- [Overview](docs/01-business/README.md)
- [Product model](docs/01-business/product-model.md)
- [Revenue & profit outlook](docs/01-business/revenue-profit-outlook.md)
- [AI / Data / QA team structure](docs/01-business/ai-data-team-structure.md)

### ② Solution design
- [Overview](docs/02-solution-design/README.md)
- [Current state](docs/02-solution-design/current-state.md)
- [Proposed architecture](docs/02-solution-design/proposed-architecture.md)

### ③ Engineering
- [Overview & main flows](docs/03-engineering/README.md)
- [Main modules & call graph](docs/03-engineering/main-flows.md)

---

## Disclaimer

Financial figures and org charts are based on **public IR / press / careers materials** plus reasoned estimates for illustration. They are **not** official Money Forward guidance. Product and pipeline designs are a **candidate solution** for interview / portfolio discussion with the AI QA & Data Quality Specialist role.
