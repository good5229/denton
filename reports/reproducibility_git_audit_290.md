# Phase290 최종 재현성·회계·Git 감사

## 1. 판정

최종 판정은 **`PASS_PRE_COMMIT`**이다.

이 판정은 다음 범위에만 적용된다.

- Phase290의 유일한 수치 route
  `T_GRDP_CROSSREGION_EXPOST_LV`가 동결된 후보·grid·fold 안에서 재현된다.
- 결과는 `LATEST_REVISED_WITHIN_FAMILY_EXPOST_ALLOCATION_BENCHMARK`이며,
  의사결정은 `T0 BASELINE / RETAIN_BASELINE`이다.
- Red-team의 최종 판정 `APPROVE_WITH_LIMITS`와 일치한다.
- 코드·data·보호 자산·기존 nationwide staged 11을 commit하기 전의 기술적 준비 상태가
  통과했다.

이는 accuracy PASS, 독립 확증, pseudo-real-time, cross-family transfer, fine accuracy 또는
공식 5% 달성 판정이 아니다. Spatial·industry는 `NOT_ESTIMABLE_SCHEMA`, transfer는 독립
physical family 부족, joint는 upstream gate 때문에 미실행이다. 후보 승격은 없고 final cube는
불변이다.

## 2. 감사 기준과 현재 Git 상태

- branch: `codex/pohang-phase290-retrospective-operator-benchmark`
- baseline HEAD: `a5bd70f940b7585db24d31979ff721ddf674d1f0`
- Goal: attachment `082596f3-8182-4e7f-84bb-4955be6657a8/pasted-text.txt` 전체 1,061행
- repository authority: `/Users/bellhundred/git-repo/AGENTS.md`
- 상위 `AGENTS.md`가 안내한 `docs/index.md`와 `docs/rules/*`는 이 작업공간에 없었다. 따라서
  Goal, Phase289 handoff/repro audit, Phase290 preregistration·Delta locks·manifest를 직접
  권위로 사용했다.
- stage/commit/push는 감사 중 수행하지 않았다.

현재 real index에는 기존 nationwide staged 11만 있다. Phase290 path는 하나도 staged되지 않았다.

- staged path count: `11`
- restricted cached patch SHA-256:
  `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`
- extra staged path: `0`
- `git diff --cached --check`: PASS
- `git diff --check`: PASS

현재 worktree의 Phase269–285와 poster/Phase45 변경, nationwide staged 11은 Phase290 외부
변경이다. `docs/dev-wiki/log.md`의 tracked diff는 기존 Phase289 기록 뒤에 Phase290 기록 8행만
추가한 append-only patch이며, `AGENTS.md`의 최소 기록 의무를 충족하므로 Phase290 allowlist에
포함한다. 그 밖의 외부 변경은 수정·stage·commit 대상으로 삼지 않는다.

## 3. 실행 영수증

| 명령 | 최종 결과 |
|---|---|
| Phase290 runner/verifier/wrappers/test 7개 `py_compile` | PASS |
| `.venv/bin/python -m pytest -q tests/test_phase290_pohang_retrospective_multiresolution_operator_benchmark.py` | **28 passed in 1.90s** |
| `.venv/bin/python -m pytest -q` | **277 passed in 14.60s** |
| `.venv/bin/python scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py` | PASS; exit 0 |
| `.venv/bin/python scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py` | **PASS**, Delta3 mutable-status role split |
| spatial wrapper | PASS status-only, `NOT_ESTIMABLE_SCHEMA` |
| industry wrapper | PASS status-only, `NOT_ESTIMABLE_SCHEMA` |
| temporal wrapper | PASS status-only, `EXECUTED_LIMITED_LATEST_REVISED_WITHIN_FAMILY` |
| transfer wrapper | PASS status-only, `NO_GO_UNTIL_TWO_ELIGIBLE_C0_C1_PHYSICAL_FAMILIES` |
| `.venv/bin/python scripts/run_phase283_pohang_multiresolution_accounting_audit.py` | **PASS 27/27**, max error `4.657e-10` |
| `.venv/bin/python scripts/verify_pohang_performance_pipeline.py` | PASS; division `2.220e-16`, spatial `6.661e-16` |
| `.venv/bin/python scripts/verify_pohang_submission_metrics.py` | PASS; rows 53, final WAPE `3.039491%` |
| `.venv/bin/python scripts/verify_pohang_poster.py` | PASS; 594×841 mm, overlap 0 |
| `.venv/bin/python scripts/verify_phase288_pohang_no_actual_proxy_evidence.py` | PASS; numeric/accuracy rows 0, protected 26 |
| current dirty tree의 Phase289 verifier | 예상된 FAIL: `unrelated Git-state receipt drift` |
| Phase290와 후속 `docs/log`만 제거한 clonefile 임시 workspace의 Phase289 verifier | **PASS**, header-only 7×0, raw 3/3, access log 26 |
| `git diff --check` / `git diff --cached --check` | PASS / PASS |

Runner 전후 외부 post-review artifact 네 개의 SHA가 같았다.

- red-team: `84fbf1f305efcc42eda40e9e421220984cd70c3f3dc81d42f8e67d465f974768`
- Sol decision: `074daabedb0fdf1fe77728d0b577faafb876f9eecb3ad8c1096397c1e5c51c3f`
- final handoff: `ca2a466993248898e0acbc7eb922eea0929fb9319ef1f5dbfdd390476a4d9eca`
- 본 reproducibility audit의 runner 실행 전 draft:
  `542e047ba46eea0d2d91ef3d3a1eb13049b70fc72cb88fe2d6e1c2f3b9e3bc48`

Manifest의 `post_review_artifact_role_separation.runner_owns_content=false`이고 네 경로는
`output_hashes`에 없다. 따라서 runner가 독립 red-team·Sol·repro·handoff를 생성하거나
덮어쓰는 순환 구조는 제거됐다.

## 4. Delta3 mutable goal-status 계약 수정 감사

최종화 중 `reports/pohang_phase290_goal_status.md`가 immutable preregistration authority로
hash-lock되어 있으면서 Goal 요구대로 100% 상태로 갱신되어 targeted test 4개와 full test 4개가
실패하는 계약 오류를 본 감사가 탐지했다. 단순히 현재 상태 SHA를 과거 lock SHA로 바꾸면
preregistration을 사후변경하는 것이므로 허용하지 않았다.

Delta3는 다음처럼 역할을 분리했다.

- lock-time status snapshot SHA:
  `668ac0735257ed4ccaa5f96dfde78836f6d0c663afb12cf91853ea63b2c52b46`
- current mutable status SHA:
  `79a9a71a6acdd46cc1d8f62aa39b31407ef80c76dcb009453cf80e1ca97bd7eb`
- baseline receipt role: `LOCK_TIME_STATUS_SNAPSHOT_HASH_ONLY`
- current policy: `OBSERVED_CURRENT_AT_EXECUTION_NOT_PREREG_AUTHORITY`
- previous semantic: `597b36dd79cf66318e85b2bbdb7089f8924d489fb5b9f394a85c0d4ccbeb80a8`
- Delta3 semantic:
  `aa95d4aba1b6fa7ca8ae7d133f3a060a9845472ce3e6ee75d03eaab08a186e2d`
- Delta3 report SHA:
  `840f30448bf8d526f3499960abd1bc76b0d87770de5593d59d897cf8dc6ba1f8`
- amendment log: 3 rows, SHA
  `82938f979df4038d9649ac9193e319e337c7a6010f91b5dea73464021026c1cf`

Candidate/grid/fold/metric/result는 바뀌지 않았고 최종 targeted 28 및 full 277 tests와 독립
verifier가 모두 통과했다. 이는 outcome-driven amendment가 아니라 mutable finalization artifact를
immutable pre-result authority에서 분리한 재현성 계약 수정이다.

## 5. 입력·lock·authorization hash

| artifact/contract | SHA-256 또는 receipt | 결과 |
|---|---|---|
| candidate registry | `08ca4db0b1fd5d5f9423f41fbf016bd07cc7e0dc029bab053fcedf3cd5735fba` | frozen match |
| fold registry | `e94ae74dc2d6d1c822a58e4f05841abb68c41b419ff56f24e7019738c156fd52` | frozen match |
| numeric route authorization CSV | `cd9b4b04ca2193a2d789febeb0261c6d558865341548cfe74f8cb91bc512ce74` | match |
| Sol Delta Lock 2 | `b306ec9e2c4a7cfe3ab8dc3e0573d0180b01621ee80fa4a133f935a81e83021b` | match |
| authorized route contract | `5b321ac1e0eec267fe27197b7aee2ca2cb7e911a5a3de27db66c21a858720bb8` | match |
| prereg manifest bytes | `66db8efdd25c902d5737d85982e2cb46c411efe81b19ea5cfc869e801554279e` | current Delta3 bytes |
| prereg semantic | `aa95d4aba1b6fa7ca8ae7d133f3a060a9845472ce3e6ee75d03eaab08a186e2d` | self-hash PASS |
| schema key manifest | `f58f2eee9ec41e5eaf9385327dbbc19417fb16a671ba773ab7e0b0c924c42957` | match |
| execution manifest | `44b4f8577bc08321dede7ef685c3a8a9bad62cdef7f4b0cd01d775c32ab1cf12` | post-run |

`blanket_numeric_authorized=false`이고 authorization은
`T_GRDP_CROSSREGION_EXPOST_LV` 한 route뿐이다. Prereg receipt는 23개 immutable path를 검사하고,
mutable goal status는 별도 execution-time receipt로 관측한다.

Physical-source 주요 receipt도 재현됐다.

- canonical quarterly GRDP workbook:
  `5b129a6b4fad128a48cb8a0a98ad27d6278573ca908405d5908fb32b41bc29c7`
- Phase289 MMS exact provider directory:
  `4d5f5050814b06b0722911a4e067cba08db9b0327c90c8d3a097d5e5949ad5e8`
- MMS successor provider digest:
  `91d4f82ce3eb72f4350bcff4d5d7928ba7becba786acea83c81365de1b14ead4`
- sigungu GRVA:
  `9e1bbfd7c2329135aa14083074ac49ba680f65f77b3aab9fbc5db8a05475060a`
- Pohang business survey:
  `5d95e158863e2b15648efe29c019ebf24b0a483623d158c5345215b3bf62c5a5`

First-release PDF route와 Phase20 proxy는 계속 noncanonical/excluded이며 수치 route로 승격되지
않았다.

## 6. 코드·manifest·산출물 재현

Manifest의 code hash 7개를 현재 bytes와 독립 비교했고 mismatch는 0이었다.

| path | SHA-256 |
|---|---|
| `scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py` | `9982b80399dd8892993eda3fad172ce9c284c34efb45c18ce7d552a2c768c859` |
| `scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py` | `4d987b6bf5f2992b62f031ca63977ebddca5bbbe66a5c720e42902a9d3893546` |
| `scripts/run_phase290_spatial_benchmark.py` | `dc0fd8f082799346cfe597fade87987c596148be129859d4488764533fb0708f` |
| `scripts/run_phase290_industry_benchmark.py` | `e8456c8be76d7f009f743c08bffda6bfed591db03417146a9fdfc4404fdcf568` |
| `scripts/run_phase290_temporal_benchmark.py` | `5f73fad89e9f832e8591ccbaba1a0016663bcbd0377d8e989ae9d5f2fe97852e` |
| `scripts/run_phase290_cross_panel_transfer.py` | `06b4d935a82cdacaf675cdc955b046df73bb4992bf662ab092260426b6bfa8f2` |
| `tests/test_phase290_pohang_retrospective_multiresolution_operator_benchmark.py` | `8272c6223bbace0f30d51e33d3273a243e786762b41559d0ec731d691ce9790c` |

Manifest가 소유한 output hash 22개는 현재 bytes와 전부 일치했고 row receipt 22개도 일치했다.
Goal 필수 report 15개, data 14개, code/test 7개는 모두 존재한다. 추가 schema·authorization·
implementation receipt도 존재한다.

### CSV schema와 row count

| CSV | columns | data rows |
|---|---:|---:|
| upper panel registry | 26 | 10 |
| resolution contract | 9 | 4 |
| prior exposure ledger | 14 | 10 |
| fold registry | 17 | 22 |
| candidate registry | 18 | 22 |
| candidate implementation receipt | 8 | 22 |
| dependency status | 8 | 7 |
| schema expansion spatial | 13 | 75 |
| schema expansion industry | 13 | 30 |
| schema expansion temporal | 13 | 45 |
| schema key manifest | 31 | 1,448 |
| spatial predictions | 30 | 0 |
| industry predictions | 30 | 0 |
| temporal predictions | 30 | 33,320 |
| axis metrics | 44 | 40 |
| cross-panel transfer | 12 | 0 |
| joint metrics | 6 | 0 |
| negative controls | 14 | 9 |
| candidate grades | 21 | 5 |
| numeric route authorization | 25 | 7 |

Header-only 0행은 성능 0%가 아니라 fail-closed status receipt다. Spatial·industry·transfer·joint
0행을 성능 PASS로 해석하지 않는다.

Temporal receipt는 다음과 같다.

- parsed target rows: `10,472`
- prediction rows: `33,320`
- metric rows: `40`
- common outer years: `2019–2025`, 7개
- official fit attempts: `95,249`
- spec evaluations: `700`
- operator block evaluations: `8,330`
- candidate allowlist: `T0–T4`
- `candidate_grid_fold_changed=false`
- `loop2=true`
- best: `T0 / BASELINE / RETAIN_BASELINE`

Negative controls는 9/9 `executed=true`, 9/9 PASS, veto 0이며 candidate eligible 행은 0이다.
Candidate grades는 T0 `BASELINE`, T1–T3 `D`, T4 `C / RESEARCH_REFERENCE_ONLY`다.

## 7. 보호·회계 감사

| receipt | expected/current | 결과 |
|---|---|---|
| protected 26 canonical map | `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7` | unchanged |
| P0 final cube | `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63` | unchanged |
| P1 Phase279, 3 files | `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3` | unchanged |
| staged 11 restricted patch | `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4` | unchanged |
| staged 11 index blob map | manifest pre/post/current | exact match |
| Phase283 accounting | 27/27, max `4.657e-10` | PASS |

Execution manifest의 protection pre/post가 같고 `unchanged=true`다. Phase290은 final cube, Phase279,
shadow cube를 수정하지 않았다.

## 8. Phase289 legacy dirty-state 설명과 compatibility

현재 real tree에서 Phase289 verifier는
`Phase289 blocked verification FAIL: unrelated Git-state receipt drift`로 종료한다. 이는
Phase289가 자기 종료 시점의 unrelated porcelain receipt를 byte-equivalent하게 동결했기 때문이다.
후속 Phase290 report/code와 `docs/dev-wiki/log.md`가 추가되어 현재 status receipt가 달라졌으므로
예상되는 historical verifier 실패다. Raw hash, header-only output, protection 또는 회계 실패가
아니다.

이를 확인하기 위해 `/private/tmp` 아래 clonefile 임시 workspace를 만들고, 그 복제본에서만
Phase290 report/code/test와 후속 `docs/log` 변경을 제거했다. Real `.git/index`는 복사조차 수정하지
않았다. 그 환경에서 Phase289 verifier는 다음으로 PASS했다.

`bounded_state=blocked_by_missing_upper_actual`, route `NONE`, header-only CSV 7개, data row 0,
metric row 0, raw hash 3/3, access log 26, protected 26, final cube unchanged.

임시 workspace는 확인 후 삭제했다. 따라서 Phase289 legacy 계산/보호 호환성은 유지되고,
현재 dirty 실패는 후속 작업 존재를 감지하는 의도된 fail-closed 동작이다.

## 9. Phase290 exact allowlist

아래 62개만 Phase290 commit allowlist다. Existing raw provider bytes는 기존 provenance input이므로
새 commit 대상이 아니다.

### Governance·memo·review reports

1. `reports/pohang_phase290_claim_contract.md`
2. `reports/pohang_phase290_upper_panel_registry.md`
3. `reports/pohang_phase290_agent_council.md`
4. `reports/pohang_phase290_preregistration.md`
5. `reports/pohang_phase290_delta_review_1.md`
6. `reports/pohang_phase290_sol_delta_lock_2.md`
7. `reports/pohang_phase290_delta_review_3.md`
8. `reports/phase290_agent_memos/B_upper_panel_architect.md`
9. `reports/phase290_agent_memos/C_F_G_spatial_construct_validation.md`
10. `reports/phase290_agent_memos/D_industry_operator.md`
11. `reports/phase290_agent_memos/E_temporal_vintage.md`
12. `reports/phase290_cross_reviews/B_upper_panel__on__H_vintage.md`
13. `reports/phase290_cross_reviews/G_validation__on__C_F_spatial_construct.md`
14. `reports/phase290_cross_reviews/G_validation__on__D_industry.md`
15. `reports/phase290_cross_reviews/G_validation__on__E_temporal.md`
16. `reports/phase290_cross_reviews/H_vintage__on__B_upper_panel.md`
17. `reports/phase290_cross_reviews/H_vintage__on__D_industry.md`
18. `reports/phase290_cross_reviews/K_reproducibility__on__I_implementation.md`

### Code/test

19. `scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`
20. `scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`
21. `scripts/run_phase290_spatial_benchmark.py`
22. `scripts/run_phase290_industry_benchmark.py`
23. `scripts/run_phase290_temporal_benchmark.py`
24. `scripts/run_phase290_cross_panel_transfer.py`
25. `tests/test_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`

### Generated/axis/final reports

26. `reports/pohang_phase290_schema_expansion_audit.md`
27. `reports/pohang_phase290_schema_key_closure.md`
28. `reports/pohang_phase290_spatial_operator_benchmark.md`
29. `reports/pohang_phase290_industry_operator_benchmark.md`
30. `reports/pohang_phase290_temporal_operator_benchmark.md`
31. `reports/pohang_phase290_cross_panel_transfer.md`
32. `reports/pohang_phase290_joint_operator_benchmark.md`
33. `reports/pohang_phase290_negative_controls.md`
34. `reports/red_team_review_290.md`
35. `reports/reproducibility_git_audit_290.md`
36. `reports/pohang_phase290_sol_decision.md`
37. `reports/pohang_phase290_goal_status.md`
38. `reports/pohang_phase290_final_handoff.md`

### Ignored processed data — exact `git add -f` paths

39. `data/processed/phase290_upper_panel_registry.csv`
40. `data/processed/phase290_resolution_contract.csv`
41. `data/processed/phase290_prior_exposure_ledger.csv`
42. `data/processed/phase290_fold_registry.csv`
43. `data/processed/phase290_candidate_registry.csv`
44. `data/processed/phase290_numeric_route_authorization.csv`
45. `data/processed/phase290_preregistration_manifest.json`
46. `data/processed/phase290_preregistration_amendment_log.jsonl`
47. `data/processed/phase290_candidate_implementation_receipt.csv`
48. `data/processed/phase290_dependency_status.csv`
49. `data/processed/phase290_schema_expansion_spatial.csv`
50. `data/processed/phase290_schema_expansion_industry.csv`
51. `data/processed/phase290_schema_expansion_temporal.csv`
52. `data/processed/phase290_schema_key_manifest.csv`
53. `data/processed/phase290_spatial_predictions.csv`
54. `data/processed/phase290_industry_predictions.csv`
55. `data/processed/phase290_temporal_predictions.csv`
56. `data/processed/phase290_axis_metrics.csv`
57. `data/processed/phase290_candidate_grades.csv`
58. `data/processed/phase290_cross_panel_transfer.csv`
59. `data/processed/phase290_joint_metrics.csv`
60. `data/processed/phase290_negative_controls.csv`
61. `data/processed/phase290_execution_manifest.json`

### Repository-required append-only record

62. `docs/dev-wiki/log.md`

62번의 허용 범위는 파일 전체의 임의 변경이 아니라 다음 exact patch뿐이다.

- `## 2026-08-12 — Pohang Phase290 retrospective operator benchmark` heading 1행
- objective, branch, issue/backlog, guardrails, status source 5개 bullet
- 기존 Phase289 마지막 행 이후의 선행 blank 1행과 heading 뒤 blank 1행

`git diff -- docs/dev-wiki/log.md`에서 기존 행 삭제·수정은 0이고 위 Phase290 section 8행만
추가된 것을 확인했다.

`.gitignore:14`의 `data/` 규칙 때문에 39–61은 각각 exact path로만 `git add -f -- <path>` 해야
한다. `git add -f data/processed/phase290_*`, directory pathspec, glob, `git add .`,
`git add -A`는 금지한다.

## 10. Exact five commit path groups

### Commit 1 — contracts, registries, council, preregistration and amendments

- allowlist 1–18
- allowlist 39–46

Commit message 예: `phase290: freeze development benchmark contracts`

### Commit 2 — common engine, verifier, tests and schema receipts

- allowlist 19, 20, 25–27
- allowlist 47–52

Commit message 예: `phase290: add reproducible benchmark engine and schema audit`

### Commit 3 — spatial, industry and temporal axis execution

- allowlist 21–23, 28–30
- allowlist 53–57

Commit message 예: `phase290: run frozen axis benchmarks`

### Commit 4 — transfer, joint, controls and execution manifest

- allowlist 24, 31–33
- allowlist 58–61

Commit message 예: `phase290: record transfer controls and execution manifest`

### Commit 5 — independent review, final decision, status and handoff

- allowlist 34–38, 62

Commit message 예: `phase290: finalize limited baseline-retained decision`

각 path는 정확히 한 group에만 있으며 union은 62-path allowlist와 같다.

## 11. Staged 11을 보존하는 commit 절차

### 권장: 별도 temporary index

Real index의 staged 11을 전혀 건드리지 않는 방식이다.

```bash
tmp_dir=$(mktemp -d /private/tmp/phase290-commit-index.XXXXXX)
tmp_index="$tmp_dir/index"
GIT_INDEX_FILE="$tmp_index" git read-tree HEAD
```

각 commit에서 해당 group의 non-ignored path만 exact `git add --`하고, data path만 하나씩 exact
`git add -f --`한다. 예를 들어 Commit 5는 다음과 같다.

```bash
GIT_INDEX_FILE="$tmp_index" git add -- \
  docs/dev-wiki/log.md \
  reports/red_team_review_290.md \
  reports/reproducibility_git_audit_290.md \
  reports/pohang_phase290_sol_decision.md \
  reports/pohang_phase290_goal_status.md \
  reports/pohang_phase290_final_handoff.md
GIT_INDEX_FILE="$tmp_index" git diff --cached --name-only
GIT_INDEX_FILE="$tmp_index" git diff --cached --check
GIT_INDEX_FILE="$tmp_index" git commit -m "phase290: finalize limited baseline-retained decision"
```

Commit 1–4도 §10의 exact group만 같은 방식으로 추가한다. 한 commit이 끝나면 temporary index가
새 HEAD와 일치하므로 다음 group을 이어서 추가할 수 있다. 각 commit 직전
`GIT_INDEX_FILE="$tmp_index" git diff --cached --name-only`가 해당 group과 정확히 같은지 확인한다.

Temporary index를 쓰더라도 branch HEAD는 전진한다. 따라서 다른 agent가 commit하지 않는 단일
writer 구간에서만 실행한다. 완료 후 exact temp directory만 삭제한다.

### 대안: real index + `git commit --only`

각 group path를 exact `git add --`, ignored data를 exact `git add -f --`한 뒤 다음 형태를 쓴다.

```bash
git commit --only -m "<message>" -- <그 group의 exact path 전부>
```

`--only` 없는 `git commit`은 기존 staged 11을 같이 commit하므로 금지한다. 이 대안은 매 commit
전후에 아래 세 영수증을 반드시 확인해야 한다.

```bash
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
git diff --cached --check
```

Expected SHA는 항상 `be602f7e…e9b4`다. `git reset`, `git restore --staged`, `git add .`,
`git add -A`로 real index를 정리하려 해서는 안 된다.

## 12. Post-commit·push checklist

각 commit 후 및 최종 push 전 다음을 확인한다.

1. `git show --name-only --format= HEAD`가 해당 commit group exact paths만 포함한다.
2. `git diff --cached --name-only`가 기존 nationwide staged 11을 계속 포함한다.
3. staged 11 restricted patch SHA가 `be602f7e…e9b4`다.
4. protected map `f2045e9c…15d7`, P0 `372abf8a…9f63`, P1 `b4650034…21c3`가 같다.
5. Phase290 targeted 28 tests, full 277 tests, runner, independent verifier, 4 wrappers를 다시
   실행한다.
6. Phase283 27/27, performance, submission, poster, Phase288 verifier를 다시 확인한다.
7. `git diff --check`와 `git diff --cached --check`가 PASS다.
8. `git status --short`에서 Phase290 allowlist 밖의 변경이 commit되지 않았고,
   `git show --format= -- docs/dev-wiki/log.md`가 exact Phase290 append-only section만 포함하는지
   확인한다.
9. `git log --oneline -5`와 `git show --stat`로 정확히 5개 scoped commit을 확인한다.
10. branch를 push한 뒤 remote commit 5개의 tree/path scope를 확인한다.
11. Push 후에도 real index의 staged 11은 로컬에 남아 있어야 한다. Push는 index를 지우지 않는다.

## 13. 알려진 한계와 최종 결론

- Actual은 prior-exposed, latest-revised, single physical family다.
- Parent는 target quarterly actual의 child-sum으로 만든 ex-post annual allocation parent다.
- Indicator도 같은 workbook family의 target-excluded contemporaneous cross-region composition이다.
- Spatial·industry 수치 benchmark와 independent-family transfer는 실행되지 않았다.
- T4의 small/near-small 개선은 pooled/raw·outer-majority·primary bootstrap 실패를 상쇄하지 않는다.
- Primary outer-year bootstrap `P(candidate better)=0.0409`와 secondary parent-block macro
  `0.9754`는 estimand와 resampling unit이 달라 모순이 아니며, secondary는 promotion 근거가
  아니다.
- Phase289 current-tree verifier의 unrelated-status 실패는 후속 Phase 존재에 따른 historical
  fail-closed이며 temp-clean compatibility PASS로 계산·보호 손상이 아님을 확인했다.

따라서 Phase290은 **성능 제한을 명시한 baseline-retained closure**로 commit 준비가 끝났다.
최종 판정은 **`PASS_PRE_COMMIT`**이며, commit/push는 §9–12의 exact allowlist와 staged-11 보호
절차를 지킬 때만 허용된다.

## 14. Post-commit tracked-or-ignored compatibility delta — append-only

### 14.1 발생 조건과 원인

§10의 다섯 scoped commit은 다음 순서와 exact group으로 생성됐다.

| order | commit | subject | paths |
|---:|---|---|---:|
| 1 | `0aa79eb` | `phase290: freeze development benchmark contracts` | 26 |
| 2 | `cdc3c8d` | `phase290: add reproducible benchmark engine and schema audit` | 11 |
| 3 | `8cd1aec` | `phase290: run frozen axis benchmarks` | 11 |
| 4 | `472cef6` | `phase290: record transfer controls and execution manifest` | 8 |
| 5 | `23589b4` | `phase290: finalize limited baseline-retained decision` | 6 |

각 commit의 `git show --name-only`를 독립 확인했고 다섯 group의 disjoint union은 §9의 62-path
allowlist와 정확히 같다. Commit 5에는 repository 기록인 `docs/dev-wiki/log.md`의 Phase290
append-only section이 포함됐다. Nationwide staged 11은 어느 commit에도 들어가지 않았다.

그러나 force-tracked data commit 이후 runner가 실패했다. 원인은 생성 data 자체나 성능 결과가
아니라 `ignored_data_receipt()`가 모든 generated path에 `git check-ignore` 성공만 요구한 데 있다.
Git은 `.gitignore` pattern과 일치하더라도 이미 tracked된 파일을 기본 `check-ignore` 결과에서
제외한다. 즉 pre-commit에는 “untracked+ignored”라 PASS했던 exact data가 `git add -f` commit 후
정상적으로 tracked되자 동일 runner가 FAIL하는 lifecycle 계약 결함이었다.

### 14.2 수정의 최소성

수정된 판단식은 각 generated path에 대해 다음과 같다.

`valid = git_check_ignore(path) OR git_ls_files_error_unmatch(path)`

따라서 허용되는 상태는 정확히 두 개다.

1. 아직 commit 전이라 untracked이지만 repository `data/` 규칙으로 ignored인 상태.
2. audited `git add -f` 이후 tracked인 상태.

Untracked이면서 unignored인 output은 계속 fail-closed다. Result path universe, 후보, grid, fold,
metric, control, protection 계약은 바꾸지 않았다.

Post-commit compatibility patch의 code/data 범위는 다음 네 파일뿐이다.

- `scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`:
  tracked-or-ignored predicate 추가 및 fail message 수정.
- `scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`:
  동일 receipt의 오류 문구만 tracked-or-ignored로 정정.
- `tests/test_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`:
  post-commit tracked state regression test 1개 추가.
- `data/processed/phase290_execution_manifest.json`:
  새 code hash와 현재 committed HEAD/protection receipt로 runner가 재생성.

본 append-only delta가 있는 `reports/reproducibility_git_audit_290.md`를 포함하면 후속 commit은
정확히 위 네 path와 이 report, 총 **5 paths**인 단일 narrow compatibility fix여야 한다.

### 14.3 Post-commit 재실행 영수증

| 검증 | 결과 |
|---|---|
| Phase290 code/test 7개 `py_compile` | PASS |
| targeted Phase290 pytest | **29 passed in 1.99s** |
| full pytest | **278 passed in 14.87s** |
| runner at tracked-data HEAD `23589b4` | PASS |
| independent Phase290 verifier | PASS |
| spatial/industry/temporal/transfer wrappers | 4/4 PASS status-only |
| Phase283 accounting | PASS 27/27, max `4.657e-10` |
| performance verifier | PASS; division `2.220e-16`, spatial `6.661e-16` |
| submission verifier | PASS; rows 53, final WAPE `3.039491%` |
| poster verifier | PASS; 594×841 mm, overlap 0 |
| Phase288 verifier | PASS; numeric/accuracy rows 0, protected 26 |
| `git diff --check` / cached check | PASS / PASS |

Manifest의 generated-data receipt 16개는 모두 `true`다. 현재는 16개 모두 tracked 상태이며,
runner가 그 상태를 재현했다. Regression test는 대표 tracked paths인 axis metrics와 execution
manifest가 `True`로 수용되는지 검사한다.

### 14.4 결과·결론 불변

Runner 재실행 전후 핵심 result/report SHA-256은 다음과 같이 동일했다.

| artifact | unchanged SHA-256 |
|---|---|
| temporal predictions | `4c2ac6c55a4eb5f5293b8921f303f581e52ef2a46e5a4920d60c321de12eb63b` |
| axis metrics | `8b574ab9d7f28c4bd0c453117e9d682b864d453b3ee287f843ecbd94f330dcda` |
| candidate grades | `6c9e8a4c5826ca03e37747130cc2dac2bda88b185aa79e6f0b03892c2a2c49e8` |
| negative controls | `485444b64ce1ebb0e1ca7aec6ae32acd683f2c2b5276893ad2397bd7d641f5b6` |
| temporal benchmark report | `7a3faa8f4401171a7a00feb0f048ef242ea0256401676cdc03a3d4847ae0a802` |
| red-team | `84fbf1f305efcc42eda40e9e421220984cd70c3f3dc81d42f8e67d465f974768` |
| Sol decision | `074daabedb0fdf1fe77728d0b577faafb876f9eecb3ad8c1096397c1e5c51c3f` |
| final handoff | `ca2a466993248898e0acbc7eb922eea0929fb9319ef1f5dbfdd390476a4d9eca` |

Execution manifest bytes는 의도적으로 바뀌었다. 변경은 새 runner/verifier/test code hashes,
`git_head=23589b4...`, generated timestamp, 그리고 Commit 5에서 `docs/dev-wiki/log.md`가 tracked되어
unrelated dirty receipt가 57개에서 56개로 줄어든 내용이다. `output_hashes`의 predictions,
metrics, grades, controls는 위 hash 그대로다.

성능 결론도 동일하다.

- best: `T0 / BASELINE / RETAIN_BASELINE`
- T4: `Grade C / RESEARCH_REFERENCE_ONLY`
- candidate promotion: 없음
- red-team ceiling:
  `LATEST_REVISED_WITHIN_FAMILY_EXPOST_ALLOCATION_BENCHMARK + RETAIN_BASELINE`
- fine/transfer/pseudo-real-time/5% claim: 계속 veto
- final cube modified: `false`

### 14.5 보호·Git 및 추가 commit 투명성

- protected 26 map:
  `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7`
- P0 final cube:
  `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63`
- P1 Phase279:
  `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3`
- existing staged 11 restricted patch:
  `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`
- extra staged paths: 0

최초 계획은 5 commits였지만 post-commit lifecycle bug는 force-tracked 상태가 된 뒤에만
재현됐다. 이를 숨기거나 기존 commit을 rewrite하지 않는다. 권장 다섯 commit 뒤에 다음 exact
5-path **한 개의 narrow sixth commit**을 추가한다.

1. `scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`
2. `scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`
3. `tests/test_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`
4. `data/processed/phase290_execution_manifest.json`
5. `reports/reproducibility_git_audit_290.md`

Commit message 예시는 `phase290: support tracked generated-data receipts`다. Existing staged 11을
보호하려면 §11과 같이 temporary index를 사용하거나, 위 다섯 exact path를 먼저 추가한 뒤 반드시
`git commit --only -- <위 다섯 path>`를 사용한다. Manifest는 force-tracked data이므로 exact
`git add -f -- data/processed/phase290_execution_manifest.json`만 허용한다. Commit 후 targeted 29,
full 278, runner, verifier, wrappers, protection/staged hash를 한 번 더 확인한 뒤 push한다.

### 14.6 최종 post-commit verdict

이 delta는 pre/post-commit Git 상태 호환성을 복구하는 좁은 재현성 수정이며 성능 결과나 claim을
변경하지 않는다. 테스트·runner·독립 verifier·legacy 회계·보호·Git receipt가 모두 통과했고
추가 commit scope도 5 paths로 고정됐다.

따라서 §1과 §13의 pre-commit 판정은 이 post-commit 감사로 갱신되며, 현재 최종 판정은
**`PASS_PRE_PUSH`**다. 단, push 전에 위 exact 5-path sixth commit을 생성하고 post-commit
checklist를 다시 통과해야 한다.
