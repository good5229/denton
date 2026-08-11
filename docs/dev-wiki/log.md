# Development log

## 2026-08-11 — Pohang F41 independent-validation goal

- Objective: independently validate the Pohang KSIC F41 building-activity proxy with an outcome-blind holdout; fall back once to F37 only if F41 evidence is structurally unavailable.
- Scope: Pohang experiment reports, source registries, ingestion/validation scripts, red-team and reproducibility audits.
- Guardrails: preserve existing nationwide Phase267/268 staged changes, do not connect an unvalidated candidate to the final cube, and do not treat the 2024 F41 discovery screen as external validation.
- Status source: `reports/pohang_goal_status.md`.
- Result: Phase52 BuildingHUB under-pagination invalidated the prior F41 discovery metric; F41 availability failed and the single F37 fallback also failed because official facility-to-gu service fractions and independent sales holdouts were unavailable.
- Phase286 outcome: fail-closed `data_unavailable`, final-cube wiring disabled, final red-team `blocked_by_missing_evidence`, all required verification commands passed.
- Restart contract: `reports/pohang_next_experiment_handoff_updated.md`.
