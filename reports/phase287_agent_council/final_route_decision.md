# Phase287 Final Route Decision

## Final disposition

```text
decision=no-performance-route
final_bounded_end_state=data_quality_fix_only
performance_disposition=blocked_by_missing_outcome
buildinghub_terminal_status=LIMITED_PK_SEMANTICS
H1_independent_outcome_PASS_count=0
target_actual_opened=false
numerical_performance_evaluation_run=false
route_pivot_allowed=false
final_cube=false
```

The Phase52 delta establishes a successful, reproducible repair of the pagination defect over the supported legal-dong retrieval universe. It does not establish an official atomic or historical snapshot, resolve the official relationship between API `totalCount` and `mgmPmsrgstPk`, or supply an independent sales outcome. The final bounded end state is therefore `data_quality_fix_only`, not an adopted or limited performance candidate.

For performance, H1 is still the first failing gate. No performance route is selected, no soft score is assigned, no outcome is opened, and no pivot is permitted.

## Phase52 delta evidence

| item | verified delta |
| --- | --- |
| run | `phase287_buildinghub_20260811T141817` |
| supported retrieval universe | 257 legal-dong partitions |
| page manifest | 867 pages |
| aggregate raw rows | 73,008 |
| aggregate stable `totalCount` | 73,008 |
| aggregate observed unique PKs | 73,008 |
| Nam-gu retrieval | 42,910 raw/stable/observed-unique |
| Buk-gu retrieval | 30,098 raw/stable/observed-unique |
| missing PK | 0 |
| exact duplicate rows | 0 |
| cross-page duplicates | 0 |
| conflicting same-PK rows | 0 |
| selected-page reprobes | all stable |
| city/general-gu unpartitioned probes | `NOT_SUPPORTED_CROSSCHECK` |
| official universe effective dates | `LIMITED_EFFECTIVE_DATE` |
| official `totalCount` ↔ PK cardinality semantics | unresolved |
| collection terminal status | `LIMITED_PK_SEMANTICS` |
| verifier | PASS |
| protected legacy/operational paths | unchanged |
| pre-existing Phase267/268 staged eleven | unchanged |
| target/performance/final-cube access | none |

The equality `raw rows = stable totalCount = observed unique PKs` is strong empirical integrity evidence. It is not promoted to an official entity-cardinality claim because the source has not documented whether `totalCount` counts unique permit entities across all valid states and revisions. Raw-row completeness and PK integrity remain separate claims.

The unsupported city/general-gu probe shapes are capability limitations, not missing rows. The supported legal-dong partitions were collected and re-probed consistently. Because the official legal-dong universe lacks complete effective dates, the report may claim completeness only for the hash-frozen supplied universe, not for every historically valid partition.

The permitted labels remain:

- `current_retrieval_with_consistency_checks`
- `current_snapshot_retrospective_reconstruction`

The forbidden labels remain `atomic snapshot`, `historical vintage`, `as-of release`, and `confirmatory performance evidence`.

## What the delta changes

- The legacy requested-page-size pagination defect is repaired and covered by deterministic tests and a fail-closed verifier.
- Supported legal-dong row retrieval, observed PK integrity, retry/resume/schema controls, raw hashes, page provenance, and stable selected-page reprobes are now demonstrated.
- The prior truncated Phase52 collection must remain legacy evidence and must not be reused as a confirmatory input.
- The new collection can support a data-quality impact audit only.

## What the delta does not change

- H1 independent outcome availability remains FAIL with zero PASS sources.
- The current BuildingHUB retrieval is not a historical vintage.
- F41 worksite activity remains conceptually different from establishment-location sales.
- F41/F42 separation, civil-work coverage, period earned amount, contractor-establishment attribution, and full-population coverage remain unavailable.
- F37 facility location and service origin remain different from producer establishment location; the operator monetary bridge remains unavailable.
- Comparison-city table equivalence, historical geography, KSIC comparability, pairwise suppression, and preregistered independent holdouts remain unconfirmed.
- The preregistration remains non-confirmatory and no performance source/hash/split lock exists.
- Phase279 and the final cube remain unchanged.

## Final route registry

| route_id | class | delta effect | final decision | first decisive blocker |
| --- | --- | --- | --- | --- |
| `DQ-BH52-COMPLETE-REINGESTION` | non-performance repair | pagination and supported-universe retrieval verified; official semantics remain limited | `COMPLETE_AS_DATA_QUALITY_FIX_ONLY` | not a performance route |
| `R1-F41-BUILDING-STAGE` | performance | indicator-ingestion evidence improved, but no outcome or conceptual bridge changed | `NO_ROUTE` | H1 FAIL |
| `R1-F41-EARNED-AMOUNT` | performance | no official earned-amount or establishment bridge added | `NO_ROUTE` | H1 FAIL |
| `R2-F37-PRODUCER-BRIDGE` | performance | no producer-location monetary or service mapping evidence added | `NO_ROUTE` | H1 FAIL |
| `R3-C30-FACTORY-SHIPMENT` | screened alternative | no independent outcome or immutable annual production source added | `SCREENED_OUT_NOT_PROPOSED` | H1 FAIL |

## H1–H10 hard-gate decision

Enum: `PASS`, `FAIL`, `UNKNOWN`, `NOT_APPLICABLE`. `UNKNOWN` is not PASS. H1 is applied before all downstream route comparison. The repair row is not a performance route and is outside the performance gate set.

| route_id | H1 | H2 | H3 | H4 | H5 | H6 | H7 | H8 | H9 | H10 | overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `DQ-BH52-COMPLETE-REINGESTION` | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| `R1-F41-BUILDING-STAGE` | FAIL | UNKNOWN | UNKNOWN | FAIL | FAIL | FAIL | FAIL | FAIL | UNKNOWN | FAIL | FAIL |
| `R1-F41-EARNED-AMOUNT` | FAIL | UNKNOWN | UNKNOWN | FAIL | FAIL | FAIL | FAIL | FAIL | UNKNOWN | FAIL | FAIL |
| `R2-F37-PRODUCER-BRIDGE` | FAIL | UNKNOWN | UNKNOWN | FAIL | FAIL | FAIL | FAIL | FAIL | UNKNOWN | FAIL | FAIL |
| `R3-C30-FACTORY-SHIPMENT` | FAIL | UNKNOWN | UNKNOWN | FAIL | FAIL | UNKNOWN | FAIL | FAIL | UNKNOWN | FAIL | FAIL |

Gate interpretation:

- **H1 outcome:** FAIL for every performance route; no independent actual or prespecified holdout availability is PASS.
- **H2 blindness:** target remained unopened, but no executable route/split/candidate lock is complete; UNKNOWN is not PASS.
- **H3 geography:** the fixed exact-two-general-gu universe exists, but same-definition outcome rows and historical boundaries are unconfirmed.
- **H4 industry:** no route has a complete official direct-indicator-to-KSIC mapping.
- **H5 temporal:** the Phase52 delta is a current retrieval, not a historical vintage; other route vintages also remain incomplete.
- **H6 attribution:** worksite, facility, service-origin, factory-site, and establishment-location concepts are not bridged by the required official evidence.
- **H7 coverage:** Phase52 API retrieval improved, but F41 industry coverage and all other route-population coverage gates remain failed. A source-ingestion subgate cannot substitute for route-level coverage.
- **H8 baseline:** no Phase279-identical independent outcome population is available for paired reproduction.
- **H9 controls:** controls are designable but cannot be executed without a valid locked route and outcome.
- **H10 reproducibility:** the Phase52 indicator-ingestion component is reproducible and verifier-PASS, but no complete performance route has locked outcome, mapping, preregistration, and analysis provenance. Route-level H10 therefore remains FAIL.

`H1_independent_outcome_PASS_count=0`. There is no all-gate-PASS performance route, so a soft-score table is prohibited. No route receives a numeric `soft_score`.

## Data-quality fix versus blocked status

The statuses apply to different questions and are not contradictory:

- **Bounded Goal end state:** `data_quality_fix_only`. The collector defect was repaired, supported-universe retrieval was completed, limitations were preserved rather than hidden, the verifier passed, and protected state was unchanged.
- **BuildingHUB completeness claim:** `LIMITED_PK_SEMANTICS` with `LIMITED_EFFECTIVE_DATE`. This is not a false PASS and is not an API retrieval failure.
- **Performance experiment:** `blocked_by_missing_outcome`. H1 has no PASS, so no numerical validation can begin.
- **Not selected:** `blocked_by_api_or_source_failure` is not the primary final status because supported legal-dong retrieval completed; the remaining BuildingHUB limitations are explicit source-semantics limitations.
- **Not applicable:** no `validated_and_adoptable`, `validated_limited_candidate`, or `validated_rejected` outcome exists because no performance evaluation occurred.

## No-pivot and search budget

```text
authorized_performance_routes=0
authorized_candidate_families=0
authorized_windows=0
authorized_weight_combinations=0
authorized_discovery_runs=0
authorized_holdout_openings=0
authorized_numeric_metrics=0
authorized_route_pivots=0
```

The completed BuildingHUB retrieval must not be used to reopen a target, choose permit/start/completion windows, tune weights, select a sector, or refresh a discarded F41 performance claim. Failure of H1 cannot be bypassed by moving to F37, C30, M70, M71, C14, or J61. Any future route requires new official evidence, a new hard-gate review, and a fully locked preregistration before any target value is opened.

## Outcome remains unopened

No general-gu × KSIC-division × annual sales value was opened for Pohang or any comparison city. No Phase279 numeric performance output, Phase287 candidate output, placebo/control result, prediction, or metric was opened or generated. The Phase52 counts above are ingestion-integrity evidence, not target or performance values.

## Minority opinions preserved

- **A/B ingestion minority:** observed raw/unique equality is compelling evidence, but official `totalCount`/PK semantics remain unresolved. The final decision preserves both the empirical equality and the limited official claim.
- **C/H outcome minority:** Economy Census or MDIS/RDC may eventually provide a restricted or custom outcome, and the fixed five-city administrative universe remains a valid metadata starting point. Neither possibility is a current H1 PASS.
- **D/E F41 minority:** official period earned amount could be the strongest future F41 indicator, but methodology veto remains until a project–contractor–establishment monetary bridge, industry separation, historical vintage, and complete coverage exist.
- **D/F F37 minority:** service GIS/flow recovery can answer service-origin questions, but it does not allocate producer establishment sales. The producer-local-unit monetary bridge must come first for this target.
- **I/J validation minority:** a one-shot confirmatory evaluation may be possible after independent outcome access, tamper-evident blindness, vintage, hash, and amendment controls are implemented. Those preconditions are absent now.
- **G alternative-route position:** no alternative proposal should be promoted while H1 is failed. The final decision agrees.

## Next single official action

Submit one schema-only written request to the national statistical authority/MDIS-RDC for the exact outcome contract, without requesting or opening cell values at this checkpoint. The request must ask whether a privacy-reviewed export can jointly provide:

```text
reference_year
establishment_location_general_gu_code
general_gu_type
ksic_revision
ksic_division_code
annual_sales_amount
sales_unit_and_definition
population_and_establishment_unit
suppression_or_confidentiality_flag
provisional_final_flag
release_date
revision_date
```

The same request must obtain written disclosure rules and a value-blind availability count showing whether the prespecified exact-two-general-gu universe retains at least two independent city-years with both district cells available on a Phase279-identical population. It must prohibit residual reconstruction, zero substitution, or city/sector selection from observed cell availability.

Until that written contract establishes H1 PASS, stop. Do not open an actual, expand sectors, generate a candidate, or run a metric. Separate BuildingHUB requests for official `totalCount`/PK cardinality and legal-dong effective dates remain documented reopening conditions for upgrading the collection claim, but they do not precede or replace the missing-outcome action.

## Final protection and cube decision

- Legacy Phase52 artifacts remain immutable and separately labelled.
- Phase279/Phase285 inputs, outputs, and claims remain unchanged.
- Phase45/277/282 protected outputs and recorded hashes remain unchanged.
- The pre-existing Phase267/268 staged eleven remain unchanged.
- No broad staging or unrelated cleanup is authorized.
- `final_cube=false`; final-cube connection is prohibited.

## Final directive

Close the current performance route portfolio as `no-performance-route`. Retain run `phase287_buildinghub_20260811T141817` only as a verified Phase52 data-quality repair with terminal `LIMITED_PK_SEMANTICS`. Preserve every raw page, manifest, audit, verifier result, legacy/protected hash, and staged-path receipt. Perform no target access, candidate search, numeric evaluation, route pivot, Phase279 replacement, or final-cube connection. Resume only after the next single official schema/access request yields an H1 PASS and a new Sol decision locks one route outcome-blind.

## Evidence references

- `reports/phase287_buildinghub_complete_reingestion.md`
- `data/processed/phase287_buildinghub_manifest.csv`
- `data/processed/phase287_buildinghub_coverage_audit.csv`
- `reports/phase287_agent_council/sol_decision_round_2.md`
- `data/processed/phase287_candidate_registry.csv`
- all ten Round 0 memos and all twelve cross-reviews under `reports/phase287_agent_council/`
- `data/processed/phase287_outcome_source_registry.csv`
- `data/processed/phase287_city_eligibility_registry.csv`
- `data/processed/phase287_source_ledger.csv`
- `reports/phase287_preregistration.md`
