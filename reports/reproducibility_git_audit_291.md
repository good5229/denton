# Phase291 최종 재현성·Git 감사

## 1. Verdict

**PASS_PRE_COMMIT**

이 판정은 `BLOCK_ALL_NUMERIC_ROUTES / BLOCKED_FEATURE_CUTOFF` closure를 안전하게 commit할 준비가 됐다는 뜻이다. Accuracy PASS, 성능 개선, candidate promotion 또는 final cube adoption 판정이 아니다.

Phase291의 code, tests, raw receipts, registries, route/execution manifests, blocked outputs/reports, council, red-teams, final handoff/status와 repository log를 독립 검산했다. Protected26, P0, P1 및 기존 nationwide staged11은 불변이다. Real index는 audit 동안 stage/unstage/commit 없이 보존됐다.

## 2. 현재 권위와 final closure

| 항목 | 검산 결과 |
|---|---|
| branch | `codex/pohang-phase291-additive-axis-recovery` |
| baseline HEAD | `4bf102900a6bc6d259d58f25fa0d282b5bc5b8df` |
| terminal state | `BLOCKED_FEATURE_CUTOFF` |
| Sol verdict | `BLOCK_ALL_NUMERIC_ROUTES` |
| temporal authority | `T0_BASELINE_RETAINED` |
| spatial | `SCHEMA_RECOVERED_NUMERIC_NOT_RUN` |
| industry | `NOT_SELECTED_BY_SOL` |
| final red-team | `APPROVE_WITH_LIMITS_BLOCKED_CLOSURE` |
| final handoff SHA-256 | `fb17a5d3608facfa2abe1d247c5a9a15fea4572e40370c1d06515e7df04a7d8f` |
| goal status SHA-256 | `8b06ab45a5d6af9ad41fac1747db9223acb0e78ad35931ae01df571d2b7c7db4` |
| execution manifest SHA-256 | `cd08c8deb3ba2810a3bc5aa8f75ff81e74733f8939ad7cbccae20d256c15fac1` |
| route-lock semantic SHA-256 | `595b0ae76f32ba7751ba11a6b1e7282c6fbe0ee94c3cfa7e0f8e9d5c38b98e2e` |
| final red-team SHA-256 | `70cc2180dedbece0712fcd22f46511795b9d78d3c520dd17288b8afa847b28b1` |

Goal status는 final red-team의 stale-checkpoint finding을 반영해 `Final blocked closure complete / 100%`로 갱신됐고 handoff와 일치한다.

## 3. 실행 검증 영수증

| 검증 | 결과 |
|---|---|
| Phase291 code/test 5개 `py_compile` | PASS; pycache는 `/tmp`로 격리 |
| targeted Phase291 tests | **19 passed** |
| full repository tests | **297 passed** |
| final runner temp execution | PASS; real output 불변 |
| independent Phase291 verifier | PASS; numeric rows 0, P0/P1 unchanged |
| Phase283 accounting temp execution | PASS `27/27`, max error `4.657e-10` |
| performance verifier | PASS; division `2.220e-16`, spatial `6.661e-16` |
| submission verifier | PASS; rows `53`, final WAPE `3.039491%` |
| poster verifier | PASS; layout overlaps `0`, size `594×841mm` |
| Phase290 independent verifier | PASS; Delta3 role split preserved |
| `git diff --check` | PASS |
| `git diff --cached --check` | PASS |

실행 명령:

```bash
PYTHONPYCACHEPREFIX=/tmp/denton_phase291_pycache .venv/bin/python -m py_compile \
  scripts/run_phase291_schema_acquisition.py \
  scripts/run_phase291_pohang_additive_axis_recovery.py \
  scripts/verify_phase291_pohang_additive_axis_recovery.py \
  tests/test_phase291_schema_acquisition.py \
  tests/test_phase291_pohang_additive_axis_recovery.py

PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider \
  tests/test_phase291_schema_acquisition.py \
  tests/test_phase291_pohang_additive_axis_recovery.py
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/verify_phase291_pohang_additive_axis_recovery.py
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/verify_pohang_performance_pipeline.py
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/verify_pohang_submission_metrics.py
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/verify_pohang_poster.py
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py
```

## 4. Mutating runner와 Phase283의 격리 재현

Final runner는 five CSV, four reports와 execution manifest를 쓰고 manifest의 생성시각을 갱신한다. 따라서 real workspace에서 재실행하지 않고 import 후 output/report roots만 `TemporaryDirectory`로 교체했다. Authority, schema receipts, protected paths와 Git index는 real workspace를 read-only로 검증했다.

- temp runner terminal output: `BLOCK_ALL_NUMERIC_ROUTES / BLOCKED_FEATURE_CUTOFF / numeric_rows=0`
- 생성시각을 제외한 temp execution manifest semantic SHA-256: `b0945fc4d88a35efe7d533e82221f56ff7374f0f8bd9a4168e9ed8f80fe36f7b`
- 현재 execution manifest의 동일 semantic SHA-256: `b0945fc4d88a35efe7d533e82221f56ff7374f0f8bd9a4168e9ed8f80fe36f7b`
- real five CSV + four reports + manifest, 총 10개 artifact의 runner 전후 byte hash: 모두 동일

Phase283도 `OUT`과 `REPORT`만 temp roots로 교체해 실행했다. Real Phase283 files와 final cube를 쓰지 않고 `27/27` accounting을 재현했다.

## 5. Header-only output, report와 manifest 계약

| output | rows | SHA-256 |
|---|---:|---|
| `data/processed/phase291_predictions.csv` | `0` | `a35a16f0ded65ebbe83a4e637a1a71d5790e252f0f6562d62b7892ff37466e4b` |
| `data/processed/phase291_metrics.csv` | `0` | `b9811ed86c4f35a0b44c54af831639fb54d0658e1421096866109729ecb446a2` |
| `data/processed/phase291_size_bin_metrics.csv` | `0` | `103cc4694968eac12e78973255a1409bcc4ed603c6e1cb76319f9973a2cd9bf4` |
| `data/processed/phase291_bootstrap_results.csv` | `0` | `e1005f4b38d87ae292305862cb73151fda9d558f3debe39c4a294d5b2cb173a9` |
| `data/processed/phase291_negative_controls.csv` | `0` | `ccd6a541f0eb64b5c99249e65c5bd0bf635c459c3993fcb6c73f457bd4d5d06d` |

모든 header가 runner/verifier의 exact schema와 일치하고 manifest receipt의 hash/row count도 일치한다.

| report | status | manifest hash 일치 |
|---|---|---|
| baseline parity | `BLOCKED_FEATURE_CUTOFF` | PASS |
| spatial benchmark | `BLOCKED_FEATURE_CUTOFF` | PASS |
| industry benchmark | `NOT_SELECTED_BY_SOL` | PASS |
| negative controls | `NOT_EXECUTED_NUMERIC_BLOCKED` | PASS |

Execution manifest의 model fit, prediction, metric, size, bootstrap와 control counts는 모두 `0`이다. Baseline/challenger execution, performance claim, final cube/Phase279 modification과 shadow cube 생성도 모두 `false`다.

## 6. Raw, schema와 ignored data

Final audit에서는 raw provider bodies를 parse하지 않고 bytes만 hash했다.

| raw artifact | SHA-256 | receipt |
|---|---|---|
| `data/raw/phase291_schema_acquisition/S_GB37/current_price_response.json` | `cc077d3a58633e484edca10a5b0f7471f8400006d8d73c91d93d460c537c6f63` | PASS |
| `data/raw/phase291_schema_acquisition/S_GB37/metadata_statHtmlContent.html` | `76f10d7f166c76aff5d6835dbc3e211a087c06826c2616bc5f061ff3b0a28e86` | PASS |

Receipt에는 API key가 `<REDACTED>`이고 `api_key_persisted=false`다. Six schema registries의 hashes, rows와 columns는 schema manifest와 일치한다. Schema red-team의 `APPROVE_SCHEMA_ONLY` 및 spatial-only additivity ceiling도 Sol lock에 반영됐다.

Phase291 data 20개는 모두 `.gitignore`의 `data/` 규칙 대상이다. Broad glob을 쓰지 말고 아래 Commit별 exact `git add -f --` 경로만 사용해야 한다.

## 7. Protection, P0/P1와 real index

| guard | 현재 값 | 판정 |
|---|---|---|
| protected inventory | `26` paths | authority/current 일치 |
| protected canonical map | `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7` | PASS |
| P0 final cube | `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63` | PASS |
| P1 Phase279 | `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3` | PASS |
| staged paths | 기존 nationwide `11`만 | PASS |
| staged11 restricted patch | `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4` | PASS |
| real `.git/index` audit SHA-256 | `8e5295a45e035517581cddea0ba4eb396eb349b901bae8ecc99beeab310d1a7d` | stage/unstage 없음 |

`git diff --cached --name-only`에는 frozen nationwide11만 있다. Phase291 commit에는 이 11개가 들어가면 안 된다.

## 8. Repository log

`docs/dev-wiki/log.md`의 tracked diff는 기존 Phase290 section 이후 Phase291 section 8행을 append한 것뿐이다. 기존 행 삭제·수정은 없다. 현재 file SHA-256은 `e160f65c9477b7c379a764d04669f6adc9c98d05a71dd040c29ff9b3a0174e81`다.

이 append는 `AGENTS.md`의 “변경에는 기록을 남긴다”는 최소 계약을 충족하며 Phase291 allowlist에 포함한다.

## 9. Exact Phase291 allowlist와 5 scoped commit groups

아래 다섯 그룹의 합집합 **62 paths만** Phase291 allowlist다. Path-set SHA-256은 `2adb1191d95d5b6a9979326797eca8e1ad261772f8efb7d7d76143455e3d07c1`이다. Audit 작성 전 존재한 61개 path+content receipt aggregate SHA-256은 `c6ab899a9bc636872137007e988acc95f2453422d3ef799de0143415c5efc0c4`다.

### Commit 1 — governance, independent council와 lineage (26 paths)

```text
docs/dev-wiki/log.md
reports/phase291_agent_memos/additivity_accounting.md
reports/phase291_agent_memos/compositional_operator.md
reports/phase291_agent_memos/feature_cutoff_auditor.md
reports/phase291_agent_memos/industry_schema_resolver.md
reports/phase291_agent_memos/lineage_guard.md
reports/phase291_agent_memos/nested_validation_statistician.md
reports/phase291_agent_memos/official_panel_scout.md
reports/phase291_agent_memos/sol_director_proposal.md
reports/phase291_agent_memos/spatial_schema_resolver.md
reports/phase291_agent_memos/suppression_universe_auditor.md
reports/phase291_cross_reviews/additivity__on__industry_schema.md
reports/phase291_cross_reviews/additivity__on__spatial_schema.md
reports/phase291_cross_reviews/compositional__on__validation.md
reports/phase291_cross_reviews/feature_cutoff__on__official_panel.md
reports/phase291_cross_reviews/industry_schema__on__additivity.md
reports/phase291_cross_reviews/industry_schema__on__suppression.md
reports/phase291_cross_reviews/lineage__on__sol_director.md
reports/phase291_cross_reviews/official_panel__on__feature_cutoff.md
reports/phase291_cross_reviews/sol_director__on__lineage.md
reports/phase291_cross_reviews/spatial_schema__on__additivity.md
reports/phase291_cross_reviews/suppression__on__industry_schema.md
reports/phase291_cross_reviews/validation__on__compositional.md
reports/pohang_phase291_agent_council_round0.md
reports/pohang_phase291_cross_reviews.md
reports/pohang_phase291_lineage_and_lock_audit.md
```

### Commit 2 — schema acquisition, raw receipts와 registries (14 paths)

```text
data/processed/phase291_additivity_registry.csv
data/processed/phase291_feature_availability.csv
data/processed/phase291_geography_crosswalk.csv
data/processed/phase291_industry_crosswalk.csv
data/processed/phase291_parent_child_contract.csv
data/processed/phase291_schema_acquisition_manifest.json
data/processed/phase291_upper_panel_registry.csv
data/raw/phase291_schema_acquisition/S_GB37/current_price_response.json
data/raw/phase291_schema_acquisition/S_GB37/data_receipt.json
data/raw/phase291_schema_acquisition/S_GB37/metadata_receipt.json
data/raw/phase291_schema_acquisition/S_GB37/metadata_statHtmlContent.html
reports/pohang_phase291_additivity_schema_audit.md
scripts/run_phase291_schema_acquisition.py
tests/test_phase291_schema_acquisition.py
```

Exact ignored-data add:

```bash
GIT_INDEX_FILE="$phase291_index" git add -f -- \
  data/processed/phase291_additivity_registry.csv \
  data/processed/phase291_feature_availability.csv \
  data/processed/phase291_geography_crosswalk.csv \
  data/processed/phase291_industry_crosswalk.csv \
  data/processed/phase291_parent_child_contract.csv \
  data/processed/phase291_schema_acquisition_manifest.json \
  data/processed/phase291_upper_panel_registry.csv \
  data/raw/phase291_schema_acquisition/S_GB37/current_price_response.json \
  data/raw/phase291_schema_acquisition/S_GB37/data_receipt.json \
  data/raw/phase291_schema_acquisition/S_GB37/metadata_receipt.json \
  data/raw/phase291_schema_acquisition/S_GB37/metadata_statHtmlContent.html
```

### Commit 3 — Sol route lock와 schema red-team (5 paths)

```text
data/processed/phase291_candidate_registry.csv
data/processed/phase291_fold_registry.csv
data/processed/phase291_route_lock_manifest.json
reports/phase291_schema_red_team.md
reports/pohang_phase291_sol_route_lock.md
```

Exact ignored-data add:

```bash
GIT_INDEX_FILE="$phase291_index" git add -f -- \
  data/processed/phase291_candidate_registry.csv \
  data/processed/phase291_fold_registry.csv \
  data/processed/phase291_route_lock_manifest.json
```

### Commit 4 — final fail-closed implementation (13 paths)

```text
data/processed/phase291_bootstrap_results.csv
data/processed/phase291_execution_manifest.json
data/processed/phase291_metrics.csv
data/processed/phase291_negative_controls.csv
data/processed/phase291_predictions.csv
data/processed/phase291_size_bin_metrics.csv
reports/pohang_phase291_baseline_parity.md
reports/pohang_phase291_industry_axis_benchmark.md
reports/pohang_phase291_negative_controls.md
reports/pohang_phase291_spatial_axis_benchmark.md
scripts/run_phase291_pohang_additive_axis_recovery.py
scripts/verify_phase291_pohang_additive_axis_recovery.py
tests/test_phase291_pohang_additive_axis_recovery.py
```

Exact ignored-data add:

```bash
GIT_INDEX_FILE="$phase291_index" git add -f -- \
  data/processed/phase291_bootstrap_results.csv \
  data/processed/phase291_execution_manifest.json \
  data/processed/phase291_metrics.csv \
  data/processed/phase291_negative_controls.csv \
  data/processed/phase291_predictions.csv \
  data/processed/phase291_size_bin_metrics.csv
```

### Commit 5 — final red-team, status, handoff와 reproducibility (4 paths)

```text
reports/pohang_phase291_final_handoff.md
reports/pohang_phase291_goal_status.md
reports/red_team_review_291.md
reports/reproducibility_git_audit_291.md
```

## 10. Real-index 보존 commit 절차

현재 real index에는 nationwide11이 있으므로 일반 `git add`, `git add -A` 또는 plain `git commit`을 사용하지 않는다. 별도 temporary index에서 각 commit을 만든다.

```bash
phase291_tmpdir="$(mktemp -d)"
phase291_index="$phase291_tmpdir/index"
real_index_before="$(shasum -a 256 .git/index)"

# 각 Commit 1~5 시작 시 현재 HEAD를 읽는다.
GIT_INDEX_FILE="$phase291_index" git read-tree HEAD

# 해당 group의 non-ignored paths만 exact path로 추가한다.
GIT_INDEX_FILE="$phase291_index" git add -- <EXACT_NON_IGNORED_PATHS>

# 위에 제시한 data paths만 exact `git add -f --`로 추가한다.
GIT_INDEX_FILE="$phase291_index" git diff --cached --name-only
GIT_INDEX_FILE="$phase291_index" git diff --cached --check
GIT_INDEX_FILE="$phase291_index" git commit -m "phase291: <SCOPED_MESSAGE>"

# 다음 group은 새 HEAD로 다시 시작한다.
GIT_INDEX_FILE="$phase291_index" git read-tree HEAD
```

각 commit 직전 `GIT_INDEX_FILE=... git diff --cached --name-only`가 해당 그룹의 exact 목록·개수와 같은지 검산한다. Commit 5 후에는 다음을 확인한다.

```bash
shasum -a 256 .git/index
git diff --cached --name-only
git diff --cached --binary -- \
  nationwide/active_goal_2015_2025_collection_and_validation_status.md \
  nationwide/active_goal_requirement_audit_2015_2025.md \
  nationwide/collect_phase267_mof_port_cargo_nationwide.py \
  nationwide/data_sources_and_release_cycles.md \
  nationwide/run_active_goal_requirement_audit_2015_2025.py \
  nationwide/run_phase268_port_cargo_transport_gate.py \
  nationwide/run_source_coverage_audit_2015_2025.py \
  nationwide/source_coverage_audit_2015_2025.md \
  reports/partial_statistics_estimation_phase257_pps_api_smoke.md \
  reports/partial_statistics_estimation_phase267_mof_port_cargo_nationwide.md \
  reports/partial_statistics_estimation_phase268_port_cargo_transport_gate.md | shasum -a 256
```

Real index hash는 audit 값과 같아야 하고 staged 목록은 nationwide11만, restricted patch는 `be602f...e9b4`여야 한다. Temp-index commit 과정에서 hooks가 있으면 `GIT_INDEX_FILE`이 hook에도 상속되는지 확인하고, 불일치 시 push하지 않는다.

## 11. 금지 scope와 known limitations

- 기존 nationwide staged11은 어느 Phase291 commit에도 포함하지 않는다.
- Phase269–285, poster/Phase45의 unrelated dirty files를 stage·commit하지 않는다.
- `.gitignore`를 변경하거나 `data/` 전체를 force-add하지 않는다.
- `__pycache__`, `.pytest_cache`, local environment, secrets 또는 runtime config를 commit하지 않는다.
- Raw files는 public aggregated KOSIS receipts이며 API key는 redacted됐다. Raw body는 audit에서 hash-only로 취급했다.
- Latest/current snapshot schema recovery는 first-release, pseudo-real-time 또는 independent confirmation이 아니다.
- Feature cutoff가 막혀 baseline/challenger/control이 실행되지 않았다. Header-only artifacts는 성능 증거가 아니다.
- Outer breadth는 promotion 기준에 미달한다. Candidate promotion, accuracy claim과 final cube replacement는 veto다.
- Industry는 `NOT_SELECTED_BY_SOL`이며 성능 실패 결과가 아니다.

## 12. Post-commit / pre-push checklist

1. `git log --oneline -5`에서 정확히 위 다섯 scoped commits와 순서를 확인한다.
2. 각 commit의 `git show --name-only --format=`이 해당 group exact path와 일치하는지 확인한다.
3. 다섯 commit의 union이 62-path allowlist와 정확히 같고 outside path가 0인지 확인한다.
4. `docs/dev-wiki/log.md` commit diff가 Phase291 append-only section만 포함하는지 확인한다.
5. 모든 ignored data가 intended commit에 tracked됐고 다른 ignored file은 추가되지 않았는지 확인한다.
6. Real index SHA, staged11 path set과 restricted patch SHA가 불변인지 확인한다.
7. Phase291 `py_compile`, targeted 19, full 297, temp runner semantic audit와 independent verifier를 다시 실행한다.
8. Phase283, performance, submission, poster와 Phase290 verifier를 다시 실행한다.
9. Protected26, P0, P1 및 execution manifest receipts를 다시 hash한다.
10. `git diff --check`, `git diff --cached --check`와 allowlist outside-path audit를 통과시킨다.
11. Branch가 `codex/pohang-phase291-additive-axis-recovery`인지 확인한 뒤에만 push한다.
12. Push 후 remote commit range와 local five commits가 일치하는지 확인하고, blocked closure/성능 미실행 한계를 handoff에 그대로 유지한다.

## 13. 최종 판단

Phase291은 공간 schema 일부를 회계적으로 복구했지만 feature evidence 부족 때문에 수치 경로를 열지 않은 fail-closed closure다. 모든 검증과 Git guard가 green이므로 **PASS_PRE_COMMIT**이다. Stage, commit과 push는 이 audit에서 수행하지 않았다.

## 14. Post-push completion correction

최초 5개 scoped commit과 push 후 attachment §18.1을 requirement-by-requirement로 다시 대조하면서
필수 사람이 읽는 산출물 `reports/pohang_phase291_panel_inventory.md`가 누락된 것을 발견했다.
기계판독 `phase291_upper_panel_registry.csv`가 존재한다는 사실만으로 별도 named report 요구를
충족한 것으로 간주하지 않고 fail-closed로 보정했다.

보정 내용은 다음 두 경로로만 제한한다.

1. `reports/pohang_phase291_panel_inventory.md` — 기존 raw/schema/feature/Sol receipt의 사람이 읽는
   inventory. 신규 모델·prediction·metric·route 선택은 없다.
2. `reports/reproducibility_git_audit_291.md` — 이 post-push addendum.

따라서 최종 Phase291 allowlist는 기존 62개에 panel inventory 1개를 더한 **63 paths**이며,
Git 이력은 기존 5개 scoped commit 뒤 completion correction 1개를 추가한 **6 commits**다.
Attachment의 5개 commit 구성은 `권장` 사항이고, 이미 push된 history를 force-rewrite하지 않고
명시 누락을 투명한 보정 commit으로 추가하는 편이 provenance와 사용자 변경 보존에 더 안전하다.

이 보정은 terminal state `BLOCKED_FEATURE_CUTOFF`, numeric row `0`, raw·schema bytes,
protected26/P0/P1, nationwide staged11 또는 기존 5개 commit을 변경하지 않는다. 보정 commit 전후
Phase291 verifier, targeted tests, 전체 suite와 remote-tip 검사를 다시 수행해야 한다. 최종 verdict는
그 검사가 통과하는 경우에만 `PASS_POST_PUSH_COMPLETION_CORRECTED`로 승격한다.
