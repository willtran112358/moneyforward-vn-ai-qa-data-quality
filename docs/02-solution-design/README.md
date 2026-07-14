# ② Solution design — AI QA & Data Quality

Design artifacts for how Money Forward Vietnam can industrialize AI testing and data validation — from today’s fragmented checks to a gated, measurable quality platform.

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
