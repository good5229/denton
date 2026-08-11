# Phase287 Sol Route Decision — Round 2

## Decision status

```text
decision=no-performance-route
H1_independent_outcome_PASS_count=0
authorized_action=DQ-BH52-COMPLETE-REINGESTION
authorized_action_class=data_quality_repair_only
implementation_owner_count=1
numerical_performance_evaluation_authorized=false
soft_scoring_authorized=false
outcome_opened=false
final_cube=false
```

This decision applies the Goal's H1–H10 hard gates before any soft scoring. No performance route has a current H1 PASS, so none may be selected or assigned a numeric soft score. The only approved action is the bounded Phase52 BuildingHUB complete reingestion and integrity audit, owned by one implementation owner. It is not a performance route and cannot change Phase279 or the final cube.

## Evidence reviewed without opening target values

- The full Phase287 Goal attachment.
- All ten independent Round 0 memos A–J in `reports/phase287_agent_council/round_0/`.
- All twelve Round 1 cross-review memos in `reports/phase287_agent_council/cross_reviews/`.
- Metadata-only registries `phase287_outcome_source_registry.csv`, `phase287_city_eligibility_registry.csv`, and `phase287_source_ledger.csv`.
- The outcome-contract skeleton `reports/phase287_preregistration.md`, whose current status remains `SKELETON_NOT_CONFIRMATORY` and `NOT_LOCKED`.

No target cell, target-bearing data file, Phase279 numeric performance output, Phase279 candidate performance result, or Phase287 candidate performance result was opened for this decision.

## Agreed facts

1. **Independent outcome availability has no PASS.** Public KOSIS/standard MDIS evidence does not establish the required general-gu × KSIC-division × annual establishment-location sales outcome. Economy Census and MDIS/RDC are access leads only: joint fields, release permission, pairwise non-suppression, population equivalence, and at least two prespecified independent city-years remain unconfirmed.
2. **Administrative eligibility is not outcome availability.** Pohang, Anyang, Ansan, Cheonan, and Jeonju form the frozen current exact-two-general-gu universe, but only administrative structure is established across the comparison set. A same-definition comparison-city table, historical boundary stability, native/common KSIC mapping, and pairwise suppression status are not PASS.
3. **The Phase52 collector has a real pagination defect.** It derives page count from requested size even when the response supplies fewer items. The legacy verifier does not prove row completeness, PK integrity, supported partition equivalence, retry/resume safety, or immutable raw-page provenance.
4. **Complete current retrieval is not historical evidence.** A current BuildingHUB retrieval containing past event dates is a retrospective reconstruction. No official as-of archive or snapshot token has been established, so even internally stable retrieval cannot be labelled historical or atomic.
5. **F41 stage data are not establishment-location sales.** Permit, start, completion, and floor-area stock are worksite administrative/physical signals; F41/F42 separation, civil-work coverage, private/public coverage, contractor-establishment linkage, period earned amount, and historical state remain missing.
6. **F37 service origin is not producer location.** Facility address, service polygon, source-area flow, operator local unit, and establishment sales are different spatial concepts. Neither official service fractions nor the producer-local-unit monetary bridge are available.
7. **Alternative indicators do not cure missing actuals.** Factory registration, NTIS institution/project metadata, and procurement notices do not currently provide an immutable, complete, KSIC- and location-aligned direct indicator plus an independent outcome.
8. **The preregistration is not locked.** Route, split, hashes, access proof, candidate list, controls, source vintage, and frozen analysis commit are still pending. It cannot authorize numerical evaluation.
9. **Operational protection remains mandatory.** Legacy Phase52 artifacts, Phase279/Phase285 artifacts, Phase45/277/282 protected outputs, the Phase279 operational baseline, and the final cube must remain unchanged. The pre-existing nationwide Phase267/268 staged set of eleven paths must remain staged exactly as found.

## Remaining disagreements and Sol resolution

### A ↔ B: `totalCount`, raw rows, and PK integrity

Both reviews agree on sequential pagination, raw preservation, retry/resume tests, and fail-closed interpretation. Their narrow disagreement is whether `received_unique(mgmPmsrgstPk) == totalCount` may be used immediately as the completeness equation.

Sol resolves this as follows:

- **Raw-row completeness** and **unique-PK integrity** are separate ledgers and separate verdicts.
- For every supported partition, `received_raw_rows == stable_response_totalCount` is the row-retrieval check.
- Independently record non-empty PK count, unique PK count, exact duplicate rows, cross-page duplicate rows, conflicting same-PK rows, and missing PKs. Never collapse a conflicting same-PK row without an official version/order rule.
- Promote `unique_pk_count == totalCount` to a completeness gate only if the official operation guide or written source semantics establishes that `totalCount` counts unique permit entities and the observed data agree. Until then, unresolved cardinality is `LIMITED_PK_SEMANTICS`, not PASS and not a reason to discard raw rows.
- The Goal's unique-row equality requirement therefore remains unsatisfied until PK/`totalCount` semantics are resolved; a raw-row-complete collection alone cannot be reported as the Goal's final complete-reingestion PASS.

### Supported partitions and retrieval semantics

- Probe city-wide, general-gu, and legal-dong query support before fixing the reconciliation graph. Compare only queries proven to implement the same universe and retrieval semantics.
- An unsupported city-wide or unpartitioned cross-check is `NOT_SUPPORTED_CROSSCHECK`, not fabricated missing data. An omitted official legal-dong partition or an unexplained set difference in a supported same-universe cross-check is FAIL.
- Freeze an official, effective-date-bearing legal-dong universe before the full run. Record unknown, retired-code, unassigned, overlap, and boundary-vintage exceptions without result-dependent reclassification.
- Without an API snapshot token, label the artifact `current_retrieval_with_consistency_checks` and the event interpretation `current_snapshot_retrospective_reconstruction`. Re-probe page 1 and prespecified boundary/sample pages after collection; drift triggers restart or a limited/source-unstable verdict. Stable re-probes do not establish an atomic snapshot.

### Other preserved disagreements

- Agent C retains a conditional metadata-recovery possibility for Economy Census or MDIS/RDC; Agents G/H correctly reject treating that possibility as an H1 PASS. Sol preserves the lead but authorizes no actual opening or performance work.
- Agent E considers official period earned amount the strongest possible future F41 family; Agent D vetoes it until an official project–contractor–establishment monetary/local-unit bridge and full coverage exist. Sol keeps the family screened but failed.
- Agent F supports service GIS/flow recovery for a service-origin study; Agent D notes that it still does not answer producer-location F37 sales. Sol requires the producer-local-unit bridge before service mapping can become a performance route.
- Agents I/J consider one-shot validation possible after tamper-evident access, vintage, hash, and amendment controls exist. Those artifacts do not yet exist, so their current verdict remains no-go.
- Agent G proposes no alternative performance route under current evidence. Sol agrees; the C30 row below is retained only as a screened failure record, not a selected proposal.

## Immediate P0 work

Only `DQ-BH52-COMPLETE-REINGESTION` is approved. One implementation owner may:

1. Build a Phase287-only sequential-page collector, tests, verifier, raw-page manifest, partition coverage audit, and data-quality impact report.
2. Add the required fixtures for requested-versus-returned page size, raw-row versus PK cardinality, transient and terminal failures, early empty/repeated pages, response metadata drift, schema drift, resume mutation, and supported-partition overlap/reconciliation.
3. Preserve canonical queries without credentials, raw response bytes and hashes, response metadata, actual item counts, raw and PK diagnostics, retries, elapsed time, retrieval window, schema fingerprint, and source metadata.
4. Compare the certified current retrieval with legacy Phase52 only as a discovery/data-quality impact audit. No target actual or performance output may be read or recalculated.

No other implementation, data acquisition, candidate generation, prediction, metric, baseline re-estimation, or final-cube work is authorized in this checkpoint.

## Outcome and mapping investigation order

This is the frozen order for a later evidence checkpoint, not authorization to expand sources now.

1. **H1 joint outcome contract first:** verify in one product/vintage the general-gu code, KSIC division, annual establishment-location sales, unit, population, suppression flag, and release/revision metadata. Apply the same schema-only test to the complete fixed five-city administrative universe; do not select a convenient city from observed availability.
2. **Access order:** Economy Census exact codebook/data-preview, then an MDIS/RDC written output-and-disclosure contract, then the fixed municipal archive set under the same schema test. Public absence and restricted-access possibility remain distinct statuses.
3. **Common geography/industry gates:** verify historical general-gu codes/boundaries, two explicit district rows, native KSIC revision or a lossless prespecified common aggregate, and pairwise suppression without residual recovery.
4. **Only after H1 PASS:** investigate a direct indicator. For F41, obtain the project–contractor–establishment–period monetary bridge and building/civil, public/private, main/subcontract coverage. For F37, obtain facility–operator-establishment–year and monetary/KSIC linkage first; service polygon/flow is secondary mechanism evidence. Alternative-sector indicators may be considered only after the same H1 PASS and a new Sol gate review.
5. Stop at the first unresolved hard gate. Do not use additional sectors, cities, or sources to search around a failure.

## Route registry

| route_id | class | metadata-only target | current decision | strongest blocker |
| --- | --- | --- | --- | --- |
| `DQ-BH52-COMPLETE-REINGESTION` | non-performance data-quality repair | none opened or required | `APPROVE_DATA_QUALITY_REPAIR_ONLY` | complete row/PK/partition semantics still must be demonstrated |
| `R1-F41-BUILDING-STAGE` | performance | establishment-location general-gu × F41 annual sales share | `REJECT_CURRENT_EVIDENCE` | H1 failure plus worksite/industry/vintage/coverage mismatch |
| `R1-F41-EARNED-AMOUNT` | performance | same F41 outcome contract | `REJECT_CURRENT_EVIDENCE` | H1 failure plus absent monetary unit bridge and full-population ledger |
| `R2-F37-PRODUCER-BRIDGE` | performance | establishment-location general-gu × F37 annual sales share | `REJECT_CURRENT_EVIDENCE` | H1 failure plus missing producer-location and service/mapping evidence |
| `R3-C30-FACTORY-SHIPMENT` | screened alternative | establishment-location general-gu × C30 annual sales share | `SCREENED_OUT_NOT_PROPOSED` | H1 failure plus current-registry, KSIC, production-value, and coverage gaps |

## H1–H10 hard gates before soft scoring

Enum: `PASS`, `FAIL`, `UNKNOWN`, `NOT_APPLICABLE`. `UNKNOWN` is not PASS. The data-quality row is not a performance route, so performance gates are not applicable.

| route_id | H1 | H2 | H3 | H4 | H5 | H6 | H7 | H8 | H9 | H10 | overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `DQ-BH52-COMPLETE-REINGESTION` | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| `R1-F41-BUILDING-STAGE` | FAIL | UNKNOWN | UNKNOWN | FAIL | FAIL | FAIL | FAIL | FAIL | UNKNOWN | FAIL | FAIL |
| `R1-F41-EARNED-AMOUNT` | FAIL | UNKNOWN | UNKNOWN | FAIL | FAIL | FAIL | FAIL | FAIL | UNKNOWN | FAIL | FAIL |
| `R2-F37-PRODUCER-BRIDGE` | FAIL | UNKNOWN | UNKNOWN | FAIL | FAIL | FAIL | FAIL | FAIL | UNKNOWN | FAIL | FAIL |
| `R3-C30-FACTORY-SHIPMENT` | FAIL | UNKNOWN | UNKNOWN | FAIL | FAIL | UNKNOWN | FAIL | FAIL | UNKNOWN | FAIL | FAIL |

Gate meanings are the Goal's: H1 independent outcome/holdout, H2 outcome blindness and lockability, H3 comparable geography, H4 KSIC/direct-indicator industry link, H5 reference/release/vintage, H6 official or verifiable attribution, H7 coverage/missingness, H8 Phase279-identical baseline population, H9 controls, and H10 immutable reproducibility.

`H1_independent_outcome_PASS_count=0`. There are no all-gate-PASS routes. Accordingly, no soft-score table is produced and every `soft_score` in the candidate registry is blank.

## Outcome not yet opened

The following remain unopened and unauthorized:

- sales-value cells for Pohang or any comparison city's general-gu × KSIC-division × year outcome;
- any target-bearing local data file or workbook cell beyond already-recorded metadata/schema facts;
- Phase279 numeric baseline performance and candidate outputs;
- Phase287 discovery, candidate, placebo, control, holdout, prediction, or metric values;
- suppression patterns or value-dependent completeness information that could be used to select city, year, sector, or split.

## Selected route, authorized scope, and search budget

- **Selected performance route:** `no-performance-route`.
- **Approved non-performance action:** `DQ-BH52-COMPLETE-REINGESTION` as `data_quality_repair_only`.
- **Implementation owner:** exactly one implementation owner; no concurrent writer to its code, test, raw, manifest, audit, or report paths.
- **Performance search budget:** zero candidate families, zero windows, zero weight combinations, zero discovery runs, zero holdout openings, zero numeric metrics, and zero pivots.
- **Data-quality execution:** one bounded Phase52 repair implementation with deterministic tests and retry/resume as needed to reach a valid terminal ingestion verdict. API pages and integrity probes are not performance-search trials.
- **Final cube:** `final_cube=false`; connection remains prohibited.

## Protection boundary

The owner must write only new Phase287 BuildingHUB paths and must not overwrite, regenerate, edit, stage, or normalize:

- legacy Phase52 raw/processed/report artifacts;
- Phase279 and Phase285 code, inputs, manifests, reports, or outputs;
- Phase45/277/282 protected outputs and their recorded hashes;
- the operational baseline or any final-cube path;
- the pre-existing Phase267/268 nationwide staged eleven-path set.

Before and after the run, record protected hashes and the exact cached/staged path list. Use explicit Phase287 pathspecs only; broad staging is forbidden.

## Stop condition for the next checkpoint

Stop and return to Sol—without opening an outcome—when either terminal condition occurs:

1. **Data-quality terminal PASS candidate:** all required tests pass; supported partitions reach raw-row completeness; PK integrity and official cardinality semantics satisfy the Goal's unique-row requirement; supported same-universe reconciliations have no unexplained differences; retry/resume/schema/provenance checks pass; re-probes show no detected drift; labels remain current/non-atomic; and every protected hash plus the staged eleven-path set is unchanged.
2. **Data-quality terminal limited/blocked:** API/query support, total/PK semantics, total/schema/order stability, retry exhaustion, partition universe, or unexplained set differences prevent PASS. Preserve the raw/error evidence and label the exact limitation; do not weaken the gate, invent an exception, or pivot to performance work.

The next checkpoint may reconsider H1 only on new official schema/access evidence. Complete reingestion by itself cannot change any performance route's H1, historical-vintage, production-boundary, or independent-validation status.

## Exact directive to the implementation owner

> Implementation owner K: implement only `DQ-BH52-COMPLETE-REINGESTION` as `data_quality_repair_only` in new Phase287 paths. Probe supported city/general-gu/legal-dong partition semantics first; collect sequential pages using actual responses; record raw-row `totalCount` completeness separately from unique-PK integrity; never collapse unresolved conflicting PK rows; and report unresolved PK cardinality as `LIMITED_PK_SEMANTICS`. Label the result `current_retrieval_with_consistency_checks` and `current_snapshot_retrospective_reconstruction`, never historical or atomic. Do not open any target actual or performance output, do not run or tune a candidate, do not change Phase279 or the final cube, and do not modify or stage legacy/protected outputs or the existing Phase267/268 staged eleven paths. Stop at the first terminal PASS, LIMITED, or source/API failure and return the evidence to Sol; do not pivot.

## Source and memo references

- Round 0: A `repo_lineage_explorer`, B `buildinghub_ingestion_auditor`, C `official_outcome_scout`, D `regional_accounts_methodologist`, E `f41_construction_specialist`, F `f37_service_area_specialist`, G `alternative_route_scout`, H `spatial_ksic_crosswalk_auditor`, I `validation_preregistration_auditor`, J `data_provenance_vintage_guard`.
- Cross-reviews: all twelve files under `reports/phase287_agent_council/cross_reviews/`, especially the reciprocal A↔B, C↔H, D↔E, D↔F, G↔C, and I↔J reviews.
- Metadata registries: `data/processed/phase287_outcome_source_registry.csv`, `data/processed/phase287_city_eligibility_registry.csv`, `data/processed/phase287_source_ledger.csv`.
- Contract skeleton: `reports/phase287_preregistration.md`.

