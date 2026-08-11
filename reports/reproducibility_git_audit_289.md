# Phase289 재현성·회계·Git 감사

## 최종 판정

**`PASS_PRE_COMMIT`**

이 판정은 `blocked_by_missing_upper_actual`인 fail-closed, header-only 종료 패키지가
재현 가능하고 현재 mixed index에서 보호 계약을 지킨다는 뜻이다. **정확도 PASS,
성능 개선 PASS, 평균 5% 달성, 축별/joint PASS 또는 fine-resolution transfer PASS가
아니다.** Eligible upper-actual route는 0개이고 clean independent cluster도 0개다.
공간·산업·시간·joint route는 모두 `NONE`; prediction·metric·model·preregistration·
shadow cube는 생성되지 않았으며 Phase278/Phase44/45/Denton baseline과 기존 final
cube를 유지한다.

감사일은 2026-08-11, branch는
`codex/pohang-phase289-upper-actual-analog-validation`, HEAD는
`89e42f376c400ae3fe586978beef1f0f71d8411f`다. 저장소 instruction chain은
`/Users/bellhundred/git-repo/AGENTS.md` 하나다. 이 checkout에는 더 가까운
`AGENTS.md`와 계약이 가리키는 `docs/index.md`가 없다.

감사 중 세 provider ZIP은 파일 bytes만 streaming SHA-256으로 읽었다. archive를
열거나 list/decompress하지 않았고 target/prior prediction value, Phase279 cell 및
final-cube cell을 사람이 열람하지 않았다. 단, Goal이 명시한 Phase283 회계 runner와
performance/submission verifier는 각자의 기존 입력을 기계적으로 처리했다.

## 실행 영수증

| 명령 | 결과 |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_phase289_multiresolution_analog_validation.py` | **PASS**, `26 passed in 0.38s` |
| `PYTHONPYCACHEPREFIX=/private/tmp/phase289_pycache_final .venv/bin/python -m py_compile` + Phase289 code/test 8개 exact path | **PASS**, exit 0, workspace pycache write 없음 |
| `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider` | **PASS**, `249 passed in 17.90s` |
| `.venv/bin/python scripts/run_phase289_multiresolution_analog_validation.py` | **PASS**, bounded state `blocked_by_missing_upper_actual`, route `NONE`, 7 CSV/0 data row/0 metric row |
| `.venv/bin/python scripts/verify_phase289_multiresolution_analog_validation.py` | **PASS**, raw hash 3/3, access log 26, protected 26, final cube unchanged |
| `.venv/bin/python scripts/build_phase289_upper_actual_registry.py` | **PASS**, eligible route 0 |
| `.venv/bin/python scripts/run_phase289_spatial_analog_validation.py` | **PASS**, route `NONE`, rows 0 |
| `.venv/bin/python scripts/run_phase289_industry_analog_validation.py` | **PASS**, route `NONE`, rows 0 |
| `.venv/bin/python scripts/run_phase289_temporal_analog_validation.py` | **PASS**, route `NONE`, rows 0 |
| `.venv/bin/python scripts/run_phase289_joint_coarse_cube_validation.py` | **PASS**, route `NONE`, rows 0 |
| `.venv/bin/python scripts/verify_phase287_pohang_independent_validation.py` | **PASS**, `NOT_ESTIMABLE`, prediction 0, numeric metric 0 |
| frozen-11 temporary-index에서 `.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py` | **PASS**, `LIMITED_PK_SEMANTICS`, protected 26/staged 11 unchanged |
| frozen-11 temporary-index에서 `.venv/bin/python scripts/verify_phase288_pohang_no_actual_proxy_evidence.py` | **PASS**, independent actual 0, accuracy metric 0, final cube unchanged |
| `.venv/bin/python scripts/verify_pohang_performance_pipeline.py` | **PASS**, division delta `2.220e-16`, spatial delta `6.661e-16` |
| `.venv/bin/python scripts/verify_pohang_submission_metrics.py` | **PASS**, contract rows 53 |
| `.venv/bin/python scripts/run_phase283_pohang_multiresolution_accounting_audit.py` | **PASS**, 27/27, duplicate/nonfinite/negative 0, max error `4.657e-10` |
| `.venv/bin/python scripts/verify_pohang_poster.py` | **PASS**, layout overlap 0, 594×841 mm |
| `git diff --check` | **PASS**, no output |
| `git diff --cached --check` | **PASS**, no output |

Temporary-index compatibility runs used a byte copy of the real `.git/index` under
`/private/tmp`, removed only the two Phase289 extras from that copy, and did not alter the
real index. The exact commands were:

```bash
temp_index=$(mktemp /private/tmp/phase289-final-index.XXXXXX)
cp "$(git rev-parse --git-path index)" "$temp_index"
GIT_INDEX_FILE="$temp_index" git update-index --force-remove -- \
  reports/red_team_review_289.md \
  scripts/run_phase289_multiresolution_analog_validation.py
GIT_INDEX_FILE="$temp_index" PYTHONDONTWRITEBYTECODE=1 \
  .venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py
GIT_INDEX_FILE="$temp_index" PYTHONDONTWRITEBYTECODE=1 \
  .venv/bin/python scripts/verify_phase288_pohang_no_actual_proxy_evidence.py
```

## 독립 데이터·산출물 감사

Runner/verifier와 별도로 Python 표준 라이브러리로 raw bytes, JSONL action counters,
CSV header/row count, manifest semantic hash, code bytes, protected paths 및 Git index를
재계산했다.

### Raw provider bytes와 접근 로그

| provider file | bytes | SHA-256 | receipt |
|---|---:|---|---|
| `101_DT_1FS1001_S_Y_2020.zip` | 172,927 | `b99e815c968c589ad380a30018d4ed9c47e0481886e2759b64e0fbe4c7022c23` | match |
| `101_DT_1FS1001_S_Y_2021.zip` | 174,621 | `e9a19805f58b8b339ded2d8cef1025295911a8c97964e9e1a630820ec6cb73a2` | match |
| `101_DT_1FS1001_S_Y_2022.zip` | 175,126 | `b7a2ef8b536b53df9a2ae3a51671bac15ea10ac5cca8b8f333ea3561372c542b` | match |

Raw inventory는 expected/observed/missing/unexpected = `3/3/0/0`, aggregate SHA-256은
`4d5f5050814b06b0722911a4e067cba08db9b0327c90c8d3a097d5e5949ad5e8`다.
Access log는 sequence 1..26의 26행이며 다음 합계가 모두 0이다.

```text
target_value_read_success=0
value_parser_ran=0
schema_parser_ran=0
archive_decompressed=0
```

이는 current E1 batch의 기록된 접근만 증명한다. 역사상 모든 actor의 미열람을
증명하지 않으므로 exact historical access는 계속 `UNKNOWN`이다.

### Header-only와 금지 artifact

다음 7개 CSV는 LF header 정확히 1줄, data row 0이며 actual/target/value/prediction/
metric/error/accuracy 계열 result column이 0개다.

| CSV | exact header | rows |
|---|---|---:|
| spatial/industry/temporal/joint predictions 각 1개 | `schema_version,axis,route,execution_status,baseline_disposition,result_scope,empty_reason` | 각 0 |
| `phase289_policy_comparison.csv` | `schema_version,axis,route,policy_id,execution_status,selection_status,baseline_disposition,empty_reason` | 0 |
| `phase289_transferability_grades.csv` | `schema_version,operator,route,execution_status,transfer_grade,claim_scope,baseline_disposition,empty_reason` | 0 |
| `phase289_negative_controls.csv` | `schema_version,axis,route,control_id,execution_status,selection_status,empty_reason` | 0 |

다음은 모두 absent다: `reports/phase289_preregistration.md`,
`reports/pohang_phase289_preregistration.md`,
`data/processed/phase289_preregistration_manifest.json`,
`phase289_model_config.json`, `phase289_metrics.csv`, `phase289_shadow_cube.csv`,
`phase289_outer_predictions.csv`. Repo-wide Phase289 금지 glob에도 추가 model/metric/
outer-actual/shadow artifact가 없다.

### Code·manifest·semantic receipt

| path | SHA-256 |
|---|---|
| `scripts/run_phase289_multiresolution_analog_validation.py` | `6bee2938a400c01c68e009e32b2c85a5879c6b1b8788b464ad3e10cbd5dab9b2` |
| `scripts/verify_phase289_multiresolution_analog_validation.py` | `24ee79a8606f149c1fd408b0d0f42334b31065b49f20ac0028241dc25378bde4` |
| `scripts/build_phase289_upper_actual_registry.py` | `4b0c63c8e7e608e96b32c7f5f500ae03dbf4c84b638d65222799d4f9e8acd7d0` |
| `scripts/run_phase289_spatial_analog_validation.py` | `eb8caa837f0c3aa8127e189403ac32650f00bd7b0d39a36a5380bc85ed4109c7` |
| `scripts/run_phase289_industry_analog_validation.py` | `62c8bac29456938285865d148b4f90221ca8a582702dd67992028ec81b5415fb` |
| `scripts/run_phase289_temporal_analog_validation.py` | `c7835e39ecd48ff7b804cbde5f1607c973cefb906abcacdff1fca8c80531e108` |
| `scripts/run_phase289_joint_coarse_cube_validation.py` | `09270aab8571f669bde87939912990fc247d77c1d1d5d22b8c4be0e8d407aec6` |
| `tests/test_phase289_multiresolution_analog_validation.py` | `ec83d653e19ffb60d1517405d9d7a50c744914c3ab12fad7c0b3c46fcdc29a87` |
| `data/processed/phase289_execution_manifest.json` | `cc324d3ea549771b2a9bffd28ab7718d08ec79b3e3e9fa4ac9e1568d03a7aad6` |

Manifest `code_hashes`는 독립 재계산과 8/8 일치한다. Canonical semantic contract
SHA-256은 계산값·기록값 모두
`be9b89d995c09ed0a074eadb593caad2263b4067d861a4d920947321ef7ad828`다.
Runtime timestamp를 제외한 의미 계약은 재실행 전후 동일하다.

## 회계·보호 receipt

| 보호 단위 | 독립 계산 | 판정 |
|---|---|---|
| Phase287/288 protected map | 26 paths; `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7` | authority와 동일 |
| P0 final cube | `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63` | unchanged |
| P1 Phase279 directory | 3 files; `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3` | unchanged |
| Phase283 accounting | 27/27; duplicate/nonfinite/negative 0; max `4.657e-10` | PASS |

Phase283 합계보존은 기존 cube의 accounting integrity다. Phase289 accuracy 또는
reconciliation 전후 predictive gain으로 해석하지 않는다.

## 현재 Git/index receipt

실제 index는 13 paths다: frozen nationwide 11의 exact subset과 허용된 Phase289 extra
2개뿐이다. Frozen 11 restricted binary patch SHA-256은
`be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`다.

| frozen path | index blob |
|---|---|
| `nationwide/active_goal_2015_2025_collection_and_validation_status.md` | `0a40225a10666fa0eaff70421d79787d1602b284` |
| `nationwide/active_goal_requirement_audit_2015_2025.md` | `a90f0a563748d3a7243dbda37f8860ba6e198171` |
| `nationwide/collect_phase267_mof_port_cargo_nationwide.py` | `602505b252fea4cf29b1a03d5bffbd4d00eb58d9` |
| `nationwide/data_sources_and_release_cycles.md` | `3c6edd3c62e7f375236ee24716d936647696b6e8` |
| `nationwide/run_active_goal_requirement_audit_2015_2025.py` | `ed9fd9c98dff924de705c4b4d0aaed829c2fc071` |
| `nationwide/run_phase268_port_cargo_transport_gate.py` | `934f30dc606046a11491ed9df848bf03df1e8940` |
| `nationwide/run_source_coverage_audit_2015_2025.py` | `b341bd4519e07382be516ed18ca74715c35eaba6` |
| `nationwide/source_coverage_audit_2015_2025.md` | `9c47818bb06efbe1f81f895c667c5495bc3371f0` |
| `reports/partial_statistics_estimation_phase257_pps_api_smoke.md` | `24cf8d7566cffb6421b1de09c46305f1e9337dad` |
| `reports/partial_statistics_estimation_phase267_mof_port_cargo_nationwide.md` | `487f170e3a50170d0e0cfa082637732ac50485d7` |
| `reports/partial_statistics_estimation_phase268_port_cargo_transport_gate.md` | `773991cdebbc65544e2820bad2cee87abd278afe` |

| allowed Phase289 extra | index blob |
|---|---|
| `reports/red_team_review_289.md` | `98ed827a7fa83cca4d93c58335fe49d91455684c` |
| `scripts/run_phase289_multiresolution_analog_validation.py` | `fff5cba529cd4e7d59fc1c173ac832df2e7bf424` |

Unrelated Git-status receipt는 runner pre/post 모두 entry 56,
SHA-256 `f7e54fb00fc5490258a5bf8d8b9451b99ca1cf3ad171d3fe47204e2871ae520d`로
동일하다. Phase289-owned status 전환만 필터링했으며 poster/Phase45/Phase269~285/
nationwide 등 사용자 소유 경로는 건드리거나 stage하지 않았다. 본 감사는 real index에
stage/reset/checkout/clean/commit/push를 수행하지 않았다.

## Exact Phase289 allowlist

현재 machine-enforced mixed-index contract는 다음 exact paths와 prefixes만 frozen 11
옆의 extra로 허용한다.

```text
exact:
  docs/dev-wiki/log.md
  reports/red_team_review_289.md
  reports/reproducibility_git_audit_289.md
  scripts/build_phase289_upper_actual_registry.py
prefixes:
  reports/phase289_
  reports/pohang_phase289_
  scripts/run_phase289_
  scripts/verify_phase289_
  tests/test_phase289_
  data/processed/phase289_
  data/raw/phase289_
policy:
  FROZEN_11_SUBSET_PLUS_PHASE289_OWNED_EXTRAS_ONLY
```

Commit에는 prefix 자체를 쓰지 않고 아래 exact pathset만 쓴다. `data/`는 ignored이므로
그룹별 exact data paths에만 `git add -f --`를 사용한다.

## Exact five commit path groups

### 1 — goal / contracts / council / mappings

```text
docs/dev-wiki/log.md
reports/pohang_phase289_resolution_substitution_contract.md
reports/phase289_agent_memos/A_goal_lineage_guard.md
reports/phase289_agent_memos/B_resolution_contract.md
reports/phase289_agent_memos/C_spatial_actual_scout.md
reports/phase289_agent_memos/D_temporal_actual_scout.md
reports/phase289_agent_memos/E_industry_actual_scout.md
reports/phase289_agent_memos/F_provenance_vintage.md
reports/phase289_agent_memos/G_hierarchical_methodology.md
reports/phase289_agent_memos/H_construct_review.md
reports/phase289_agent_memos/I_preregistration_leakage.md
reports/phase289_agent_memos/L_reproducibility_round0.md
reports/phase289_cross_reviews/A_goal_lineage__on__L_reproducibility.md
reports/phase289_cross_reviews/B_resolution_contract__on__G_hierarchical_methodology.md
reports/phase289_cross_reviews/C_spatial_actual__on__H_construct_review.md
reports/phase289_cross_reviews/D_temporal_actual__on__F_provenance_vintage.md
reports/phase289_cross_reviews/E_industry_actual__on__I_preregistration_leakage.md
reports/phase289_cross_reviews/F_provenance_vintage__on__D_temporal_actual.md
reports/phase289_cross_reviews/G_hierarchical_methodology__on__B_resolution_contract.md
reports/phase289_cross_reviews/H_construct_review__on__C_spatial_actual.md
reports/phase289_cross_reviews/I_preregistration_leakage__on__E_industry_actual.md
reports/phase289_cross_reviews/L_reproducibility__on__A_goal_lineage.md
data/processed/phase289_resolution_mapping.csv
```

### 2 — registry / provenance / raw / Sol / E1

```text
scripts/build_phase289_upper_actual_registry.py
reports/pohang_phase289_upper_actual_availability.md
reports/phase289_prior_exposure_vintage_matrix.md
reports/pohang_phase289_sol_council_decision.md
reports/pohang_phase289_s_mms_evidence_delta.md
data/processed/phase289_upper_actual_registry.csv
data/processed/phase289_prior_exposure_ledger.csv
data/processed/phase289_s_mms_provenance_receipt.json
data/processed/phase289_s_mms_access_log.jsonl
data/processed/phase289_s_mms_schema_key_manifest.csv
data/raw/phase289_upper_actual/S_KOSIS_MMS_KSIC10_2020_2022/provider_original/101_DT_1FS1001_S_Y_2020.zip
data/raw/phase289_upper_actual/S_KOSIS_MMS_KSIC10_2020_2022/provider_original/101_DT_1FS1001_S_Y_2021.zip
data/raw/phase289_upper_actual/S_KOSIS_MMS_KSIC10_2020_2022/provider_original/101_DT_1FS1001_S_Y_2022.zip
```

### 3 — axis code / tests / reports / axis CSVs

```text
scripts/run_phase289_multiresolution_analog_validation.py
scripts/verify_phase289_multiresolution_analog_validation.py
scripts/run_phase289_spatial_analog_validation.py
scripts/run_phase289_industry_analog_validation.py
scripts/run_phase289_temporal_analog_validation.py
tests/test_phase289_multiresolution_analog_validation.py
reports/pohang_phase289_spatial_analog_validation.md
reports/pohang_phase289_industry_analog_validation.md
reports/pohang_phase289_temporal_analog_validation.md
data/processed/phase289_spatial_predictions.csv
data/processed/phase289_industry_predictions.csv
data/processed/phase289_temporal_predictions.csv
```

### 4 — joint / negative / manifest

```text
scripts/run_phase289_joint_coarse_cube_validation.py
reports/pohang_phase289_joint_coarse_cube_validation.md
reports/pohang_phase289_transferability_assessment.md
data/processed/phase289_joint_predictions.csv
data/processed/phase289_policy_comparison.csv
data/processed/phase289_transferability_grades.csv
data/processed/phase289_negative_controls.csv
data/processed/phase289_execution_manifest.json
```

### 5 — red-team / reproducibility / status / final handoff

```text
reports/red_team_review_289.md
reports/reproducibility_git_audit_289.md
reports/pohang_phase289_goal_status.md
reports/pohang_phase289_final_handoff.md
```

`reports/pohang_phase289_final_handoff.md`는 Goal-required final artifact이며 그룹 5
commit 전 존재·내용·claim ceiling을 확인해야 한다.

## Commit/push checklist

각 그룹마다 다음 순서를 반복한다.

1. `git diff --check`와 `git diff --cached --check`가 0인지 확인한다.
2. frozen 11 restricted patch SHA와 11 index blob을 위 receipt와 대조한다.
3. 해당 그룹의 non-data exact paths만 `git add -- <exact paths>`로 stage한다.
4. 해당 그룹의 ignored data exact paths만 `git add -f -- <exact data paths>`로 stage한다.
5. `git diff --cached --name-only`에서 frozen 11 + 아직 staged인 Phase289 allowlist만
   존재하고 다른 extra가 0인지 확인한다.
6. `git commit --only -m "..." -- <동일한 그룹 exact paths>`로 commit한다. Pathspec
   없는 commit, `git add .`, `git add -A`, broad force-add는 금지한다.
7. commit 직후 frozen 11 restricted patch/blob이 그대로 남았는지 재검산한다.
8. Phase289 verifier, targeted 26 tests 및 `git diff --check`/cached check를 재실행한다.

다섯 commit 후 index에는 frozen nationwide 11만 남아야 한다. 이 시점에 legacy
Phase287 BuildingHUB verifier와 Phase288 verifier를 **real index에서 직접** 다시
실행해 PASS를 확인한다. 현재 mixed-index에서 두 legacy verifier를 직접 실행하면
Phase289 두 extra를 모르는 exact-11 guard 때문에 예상대로 FAIL한다. Artifact/protection
검사는 frozen-11 temporary-index에서 PASS했으며, legacy code는 이 Phase에서 수정하지
않는다.

Push 전 최종 확인:

```text
git log --oneline -5
git status --short
git diff --check
git diff --cached --check
.venv/bin/python -m pytest -q tests/test_phase289_multiresolution_analog_validation.py
.venv/bin/python scripts/verify_phase289_multiresolution_analog_validation.py
.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py
.venv/bin/python scripts/verify_phase288_pohang_no_actual_proxy_evidence.py
git push -u origin codex/pohang-phase289-upper-actual-analog-validation
```

Push는 위 검사가 모두 PASS하고 commit tree에 다섯 그룹 외 Phase289 path 및 기존
nationwide 11이 들어가지 않았음을 `git show --name-only`로 확인한 뒤에만 수행한다.

## 알려진 한계와 release ceiling

1. Phase287/288 legacy verifier는 전체 index가 정확히 frozen 11이라고 가정하므로
   pre-commit mixed-index에서 직접 실행하면 false failure다. Temporary frozen-11
   compatibility PASS와 post-commit direct rerun으로 통제한다.
2. Phase289 verifier/tests는 runner의 계약 상수와 일부 helper를 import하므로 완전히
   독립된 두 구현은 아니다. 외부 byte hash, 표준-library CSV/JSONL 검사, manifest
   canonical hash, shell Git receipt 및 full pytest로 보완했다.
3. 금지 claim 검사는 exact phrase/token 중심이어서 미래의 모든 우회 표현을 일반적으로
   증명하지 않는다. 현재 5개 blocked report와 red-team/final claim ceiling은 수동으로
   함께 확인했다.
4. Access log의 zero action은 current batch만 증명한다. Prior exact-source historical
   access는 `UNKNOWN`, successor exposure는 `YES`이므로 confirmatory eligibility는
   계속 `NO`다.
5. Header-only 0행은 오차 0, control PASS 또는 성능 비악화를 뜻하지 않는다.

따라서 release 가능한 최대 문구는 다음이다.

> Phase289는 eligible upper actual 부재로 성능 평가를 시작하지 않았고, 7개
> header-only 0-row artifact와 baseline/final-cube 보존을 재현 가능하게 검증했다.

`PASS_PRE_COMMIT`은 이 제한된 blocked closure의 Git·재현성 release gate만 통과했다는
뜻이다.
