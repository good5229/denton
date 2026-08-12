# Development log

## 2026-08-11 — Pohang F41 independent-validation goal

- Objective: independently validate the Pohang KSIC F41 building-activity proxy with an outcome-blind holdout; fall back once to F37 only if F41 evidence is structurally unavailable.
- Scope: Pohang experiment reports, source registries, ingestion/validation scripts, red-team and reproducibility audits.
- Guardrails: preserve existing nationwide Phase267/268 staged changes, do not connect an unvalidated candidate to the final cube, and do not treat the 2024 F41 discovery screen as external validation.
- Status source: `reports/pohang_goal_status.md`.
- Result: Phase52 BuildingHUB under-pagination invalidated the prior F41 discovery metric; F41 availability failed and the single F37 fallback also failed because official facility-to-gu service fractions and independent sales holdouts were unavailable.
- Phase286 outcome: fail-closed `data_unavailable`, final-cube wiring disabled, final red-team `blocked_by_missing_evidence`, all required verification commands passed.
- Restart contract: `reports/pohang_next_experiment_handoff_updated.md`.

## 2026-08-11 — Pohang Phase287 evidence recovery

- Objective: repair and prove Phase52 BuildingHUB pagination completeness, recover outcome-blind independent outcome/spatial/vintage evidence, and run exactly one preregistered route or fail closed.
- Branch: `codex/pohang-phase287-evidence-recovery`.
- Issue/backlog: none supplied; this log entry is the minimum repository record required by `AGENTS.md`.
- Documentation index: repository `docs/index.md` is absent; authoritative Phase286 handoff and the Phase287 Goal attachment are used directly.
- Guardrails: preserve the existing nationwide staged 11 files, keep 2024 actual discovery-only, and do not change Phase279 or the final cube without the full adoption gate.
- Status source: `reports/pohang_phase287_goal_status.md`.
- Result: the requested-page-size bug was repaired and run `phase287_buildinghub_20260811T141817` collected the frozen 257 legal-dong universe through 862 collection pages plus 5 support probes. Raw rows, stable totalCount, and observed unique PK all equal 73,008; cross-partition duplicate PK, missing PK, and conflicting PK are zero.
- Bounded end state: `data_quality_fix_only`; BuildingHUB claim remains `LIMITED_PK_SEMANTICS / LIMITED_EFFECTIVE_DATE`; performance is `NOT_ESTIMABLE / blocked_by_missing_outcome` because H1 independent outcome PASS is zero.
- Safety result: no candidate, target opening, numeric metric, route pivot, Phase279 replacement, or final-cube wiring occurred. Final red-team is `blocked_by_missing_evidence`; the current retrieval fix alone is approved with limits.
- Verification: pagination tests, raw semantic BuildingHUB verifier, fail-closed validation verifier, existing performance/submission verifiers, Phase283 accounting 27/27, poster verifier, full pytest, Git diff checks, protected 26 paths, and pre-existing staged 11 preservation passed.
- Restart contract: `reports/pohang_next_experiment_handoff_phase287.md`; the next single idea is a value-blind MDIS/RDC schema/access request, currently `DRAFT_NOT_SENT`.

## 2026-08-11 — Pohang Phase288 no-actual proxy evidence

- Objective: accept permanent unavailability of general-gu × KSIC-division × annual sales actual and evaluate only F41/F37 construct, spatial attribution, cross-proxy coherence, controls, sensitivity, and uncertainty metadata.
- Branch: `codex/pohang-phase288-no-actual-proxy-evidence`.
- Issue/backlog: none supplied; this entry is the minimum record required by the repository `AGENTS.md`.
- Documentation index: repository `docs/index.md` is absent; the Phase288 Goal attachment and Phase287 committed evidence are authoritative.
- Claim contract: actual inquiry and accuracy evaluation are prohibited; the prior Phase287 request is preserved but classified `archived_not_actionable_due_to_permanent_unavailability` through a Phase288 sidecar contract.
- Guardrails: preserve the pre-existing staged 11, Phase279, final cube, Phase287 raw/provenance, and all protected hashes; use one Sol-approved Route A/B/C only.
- Status source: `reports/pohang_phase288_goal_status.md`.

## 2026-08-11 — Pohang Phase289 upper-actual analog validation

- Objective: improve the EMD × KSIC subclass × month estimation operators where possible, targeting an average error within 5% only on official upper-resolution actual tasks and never fabricating fine-resolution actual.
- Branch: `codex/pohang-phase289-upper-actual-analog-validation` from Phase288 closure `89e42f376c400ae3fe586978beef1f0f71d8411f`.
- Issue/backlog: none supplied; this entry is the minimum record required by `AGENTS.md`. The repository has no `docs/index.md`.
- Guardrails: freeze candidates, folds, metrics, cutoffs and stop rules before outer actual evaluation; preserve Phase279, final cube, protected 26 paths and the pre-existing nationwide staged 11.
- Status source: `reports/pohang_phase289_goal_status.md`.

## 2026-08-12 — Pohang Phase290 retrospective operator benchmark

- Objective: reclassify prior-exposed/latest-revised upper actual as development-only evidence and benchmark spatial, industry, and temporal allocation operators with nested blocked validation and cross-panel transfer tests.
- Branch: `codex/pohang-phase290-retrospective-operator-benchmark` from Phase289 closure `a5bd70f940b7585db24d31979ff721ddf674d1f0`.
- Issue/backlog: none supplied; this entry is the minimum record required by `AGENTS.md`. The repository still has no `docs/index.md`.
- Guardrails: no clean-confirmation or fine-accuracy claim, no pseudo-actual, no final-cube change, no outcome-driven candidate expansion, and preserve the pre-existing nationwide staged 11.
- Status source: `reports/pohang_phase290_goal_status.md`.

## 2026-08-12 — Pohang Phase291 additive axis recovery

- Objective: preserve Phase290 temporal baseline retention and recover one spatial-first, industry-fallback upper-resolution allocation axis with current-price additive, suppression-safe parent-child evidence.
- Branch: `codex/pohang-phase291-additive-axis-recovery` from Phase290 closure `4bf1029`.
- Issue/backlog: none supplied; this entry is the minimum record required by `AGENTS.md`. The repository still has no `docs/index.md`.
- Guardrails: no T4 rescue tuning, no target-result-driven route or threshold changes, no suppression reconstruction, no fine/production claim, and no final-cube or protected-artifact changes.
- Status source: `reports/pohang_phase291_goal_status.md`.

## 2026-08-12 — Pohang Phase292 token guard and contest submission transition

- Objective: recover historical feature evidence and spatial baseline parity only when an authoritative token percentage exceeds 20%; otherwise latch no-more-experiments and transition to contest submission.
- Branch: `codex/pohang-phase292-token-guard-submission` from Phase291 closure `f8b4834a4667ea0ddf89120de52dbbcc94d2f9e5`.
- Token signal: `UNKNOWN / UNAVAILABLE`; the Goal therefore applied `SOFT_STOP_PENDING_CONFIRMATION` and an irreversible submission transition latch.
- Experiment result: no source acquisition, actual parsing, model fit, prediction, metric, bootstrap, negative control, or panel-family expansion was run. Existing T0, Phase217 submission metric, Phase45 final cube, Phase279, protected paths, and nationwide staged 11 remain authoritative.
- Submission result: the idea-plan and optional poster PDFs are frozen; participant application, privacy consent, and pledge require the user's personal information and signature before email submission by 2026-08-14 18:00 KST.
- Status source: `reports/pohang_phase292_goal_status.md`.

## 2026-08-12 — Pohang Phase293 official Attachment 2 submission package

- Objective: finalize the official 2026 Pohang data-idea contest Attachment 2 from the supplied PDF/HWPX, preserving the exact ①–⑥ structure and a three-page ceiling.
- Branch: `codex/pohang-phase293-official-attachment2-finalization` from pushed Phase292 closure `b0395f4`.
- Source handling: parsed the official HWPX with kordoc 2.8.0, cross-checked the eight-page official PDF, and retained both authority hashes in the source receipt.
- Guardrails: `EXISTING_BASELINE_ONLY`; no new data, experiment, model fit, performance recalculation, final-cube change, or email transmission. Four original SVG/PNG figures contain no external assets.
- Terminal: `SUBMISSION_READY_PENDING_USER_SIGNATURES`; official-form and official embedded 휴먼명조 glyph-outline QA passed. Attachments 1, 3, and 4 remain explicitly watermarked and filename-marked for personal fields, consent, date, and signature.
- Status source: `submission/2026_pohang_data_idea/final/submission_manifest.json`.
- Content revision: expanded policy timing, data-quality controls, update provenance, and department-specific user/action flows while preserving the three-page, five-number, EXISTING_BASELINE_ONLY and signature-pending contracts.
