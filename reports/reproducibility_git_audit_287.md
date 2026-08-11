# Phase287 재현성·회계·Git 가드 감사

- 감사일: 2026-08-11 KST
- branch: `codex/pohang-phase287-evidence-recovery`
- 기준 HEAD: `724fe37ac4369781d4fd6511bb9a658e200a9931`
- 재현성·회계·Git verdict: **PASS**
- Phase287 성능 verdict: **NOT_ESTIMABLE / blocked_by_missing_outcome**
- 기존 성능 파이프라인 회귀검증: **PASS**

위 세 판정은 서로 다른 뜻이다. 이 감사의 PASS는 pagination, 해시, 회계, fail-closed, 보호경계와 Git index가 재현됐다는 뜻이다. Phase287 후보가 성능을 개선했다는 뜻이 아니다. Phase287은 독립 outcome 0개, prediction 0행, numeric metric 0개로 수치 성능평가를 실행하지 않았고 final cube에도 연결하지 않았다. 요청된 성능 파이프라인 verifier의 PASS는 기존 운영 파이프라인이 깨지지 않았다는 별도 회귀검증 결과일 뿐 Phase287 성능 PASS가 아니다.

## 1. 감사 경계와 비열람 계약

다음만 감사했다.

- Phase287 pagination tests, BuildingHUB manifest/verifier
- Phase287 metadata-only fail-closed runner/verifier
- 기존 포항 성능 파이프라인과 제출 지표 verifier
- Phase283 27-resolution 회계 runner
- poster verifier와 전체 pytest
- Phase286 guarded manifest, Phase287 보호 26경로, 현재 Git index
- raw/input/output SHA-256 영수증과 Git ignore/commit 범위

Target actual 파일과 Phase279 numeric output은 직접 열지 않았다. 성능 파이프라인은 요청된 블랙박스 verifier 명령으로만 실행했으며 그 내부 수치를 이 감사에 전사하지 않았다. Phase279 경로는 보호대상 이름과 디렉터리 hash만 대조했다.

## 2. 정확한 명령과 결과

모든 명령은 저장소 root `/Users/bellhundred/git-repo/denton`에서 실행했다.

1. `.venv/bin/python -m pytest -q tests/test_phase287_buildinghub_pagination.py`
   - PASS: `15 passed in 0.86s`
2. `.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py`
   - PASS: terminal `LIMITED_PK_SEMANTICS`, manifest rows 867(법정동 collection page 862 + support probe 5), coverage rows 263, legal partitions 257, raw/global-unique PK 73,008, cross-partition duplicate 0, `totArea` positive/zero/missing 64,950/8,058/0, protected paths 26, staged 11 unchanged
3. `.venv/bin/python scripts/run_phase287_pohang_independent_validation.py`
   - 정상 fail-closed 종료: `NOT_ESTIMABLE`, bounded state `data_quality_fix_only`, performance `blocked_by_missing_outcome`, holdout/prediction/numeric metric 0, final cube false
4. `.venv/bin/python scripts/verify_phase287_pohang_independent_validation.py`
   - PASS: status `NOT_ESTIMABLE`, holdouts 0, prediction rows 0, numeric metrics 0, final cube false
5. `.venv/bin/python scripts/verify_pohang_performance_pipeline.py`
   - PASS: 기존 운영 입력·선택·final-cube lineage 회귀검증 통과. 이 결과는 Phase287 성능 판정과 분리한다.
6. `.venv/bin/python scripts/verify_pohang_submission_metrics.py`
   - PASS: 53 rows, final WAPE 3.039491%, worse 0, >20% cells 8, poster 594.0×841.1mm
7. `.venv/bin/python scripts/run_phase283_pohang_multiresolution_accounting_audit.py`
   - PASS: 27/27 resolutions, maximum error `4.657e-10`
8. `.venv/bin/python scripts/verify_pohang_poster.py`
   - PASS: layout overlap 0, A1 594×841mm, shapes 865, text chars 4297
9. `.venv/bin/python -m pytest -q`
   - PASS: `188 passed in 12.44s`
10. `git diff --check`
    - PASS
11. `git diff --cached --check`
    - PASS

검증 runner는 계약대로 아래 5개를 재생성했다. 이외 파일은 본 감사가 수정하지 않았다.

- `data/processed/phase287_predictions.csv`
- `data/processed/phase287_metrics.csv`
- `data/processed/phase287_independent_validation_decision.json`
- `data/processed/phase287_independent_validation_manifest.json`
- `reports/partial_statistics_estimation_phase287_pohang_independent_validation.md`

Phase283 명령도 그 계약에 따라 audit CSV, execution manifest와 Phase283 report를 재생성했다. 내용 검증 결과는 동일했고 회계 상한을 유지했다.

## 3. 회계 불변식

Phase283 runner와 별도 in-memory 재계산이 함께 확인한 값은 다음과 같다.

| 항목 | 결과 |
| --- | ---: |
| base rows | 238,032 |
| 해상도 조합 | 27/27 |
| multiresolution duplicate keys | 0 |
| base nonfinite values | 0 |
| multiresolution nonfinite values | 0 |
| base negative values | 0 |
| multiresolution negative values | 0 |
| 상위합/직접 재집계 실패 조합 (`>=1e-6`) | 0 |
| 최대 절대 재집계 오차 | `4.656612873077393e-10` |

따라서 `4.657e-10`은 허용상한 아래의 부동소수점 잔차이고, 중복·비유한·음수·상위합 불일치는 없다. 이는 회계 무결성 증거이지 예측 정확도 개선 증거가 아니다.

## 4. raw·source/input·output hash

### BuildingHUB

- page manifest의 raw page 867개를 각각 로컬 raw 파일에 다시 SHA-256 계산: mismatch 0
- manifest가 선언한 output 4개(`raw_run`, page manifest, coverage audit, report): mismatch 0
- 성공 run: `phase287_buildinghub_20260811T141817`
- 성공 raw run: 2,255 files, 약 124MB
- 이전 실패 run 잔여물은 성공 run과 다른 디렉터리에 있으며 commit 범위에서 제외해야 한다.
- canonical query에는 credential/service key가 남지 않았고 verifier가 output/report credential persistence를 거부하는 계약도 PASS했다.

### Fail-closed validation

- independent-validation manifest input hashes 7개: mismatch 0
- output hashes 4개: mismatch 0
- semantic decision hash: verifier PASS
- predictions: exact header, 0 data rows
- metrics: status-only 1 row, numeric value count 0
- `target_actual_opened=false`
- `numerical_performance_evaluation_run=false`
- `wired_to_final_cube=false`

첫 재실행에서 predictions, metrics, decision, report의 파일 hash는 재실행 전과 동일했고 실행 manifest만 `executed_at` 갱신 때문에 달라졌다. 본 감사 파일 생성 후 runner를 다시 실행해 `reproducibility_audit_status=RECORDED`를 반영했으며, 동일 상태에서 재실행할 때도 의미 산출물은 고정되고 실행 metadata만 갱신되는지 재확인했다.

### Source ledger

`data/processed/phase287_source_ledger.csv` 33행을 별도로 순회했다.

- local-file receipt가 있는 source: 20/20 present
- local-file SHA-256 mismatch: 0
- metadata-only source: 13
- ledger에 path가 있으나 missing인 source: 0

이 검사는 파일 바이트 hash만 계산했으며 target actual이나 Phase279 numeric 내용을 파싱하지 않았다.

### Phase286 guarded manifest 상속

`data/processed/phase286_pohang_f37/execution_manifest.json`의 `guarded_final_artifact_hashes` 11개를 현재 파일/디렉터리에 재계산했다.

- missing: 0
- SHA-256 mismatch: 0
- Phase286 `wired_to_final_cube=false`

Phase287 보호집합은 이 11개에 legacy Phase52와 Phase279/285 lineage를 더한 정확히 26개다. BuildingHUB manifest의 pre/post/current hash가 모두 일치했다.

## 5. current와 historical label

BuildingHUB 의미 label은 다음과 같이 일관된다.

- `collection_label=current_retrieval_with_consistency_checks`
- `event_interpretation=current_snapshot_retrospective_reconstruction`
- `atomic_snapshot=false`
- `historical_vintage=false`
- `pk_semantics_status=LIMITED_PK_SEMANTICS`
- `terminal_status=LIMITED_PK_SEMANTICS`

따라서 2026-08-11 current retrieval을 historical as-of vintage, atomic snapshot, entity-complete official population 또는 성능평가 input으로 부를 수 없다. collection completeness PASS와 PK 의미 제한을 동시에 보존한 label이다.

## 6. Git index와 unrelated 변경 보존

감사 시작과 runner 실행 후 `git diff --cached --name-only`는 모두 아래 정확히 11개였다. cached patch SHA-256도 BuildingHUB pre/post/current에서 동일했다.

1. `nationwide/active_goal_2015_2025_collection_and_validation_status.md`
2. `nationwide/active_goal_requirement_audit_2015_2025.md`
3. `nationwide/collect_phase267_mof_port_cargo_nationwide.py`
4. `nationwide/data_sources_and_release_cycles.md`
5. `nationwide/run_active_goal_requirement_audit_2015_2025.py`
6. `nationwide/run_phase268_port_cargo_transport_gate.py`
7. `nationwide/run_source_coverage_audit_2015_2025.py`
8. `nationwide/source_coverage_audit_2015_2025.md`
9. `reports/partial_statistics_estimation_phase257_pps_api_smoke.md`
10. `reports/partial_statistics_estimation_phase267_mof_port_cargo_nationwide.md`
11. `reports/partial_statistics_estimation_phase268_port_cargo_transport_gate.md`

이 11개는 Phase287과 무관한 기존 staged 작업이다. 본 감사는 `git add`, `git reset`, commit, push, broad formatter를 실행하지 않았다. 기존 unstaged poster/Phase45 관련 6개와 과거 Phase269~285 untracked 산출물도 그대로 보존했으며 Phase287 commit에 섞지 않아야 한다.

## 7. 정확한 Phase287 commit scope

최종 Phase287 commit은 아래 일반 경로와 ignored data 경로만 대상으로 하는 `git commit --only`이어야 한다. red-team 보고서가 아직 생성 중이면 생성 전 commit하지 않는다.

### 일반 경로

1. `docs/dev-wiki/log.md`
2. `reports/phase287_agent_council/round_0/alternative_route_scout.md`
3. `reports/phase287_agent_council/round_0/buildinghub_ingestion_auditor.md`
4. `reports/phase287_agent_council/round_0/data_provenance_vintage_guard.md`
5. `reports/phase287_agent_council/round_0/f37_service_area_specialist.md`
6. `reports/phase287_agent_council/round_0/f41_construction_specialist.md`
7. `reports/phase287_agent_council/round_0/official_outcome_scout.md`
8. `reports/phase287_agent_council/round_0/regional_accounts_methodologist.md`
9. `reports/phase287_agent_council/round_0/repo_lineage_explorer.md`
10. `reports/phase287_agent_council/round_0/spatial_ksic_crosswalk_auditor.md`
11. `reports/phase287_agent_council/round_0/validation_preregistration_auditor.md`
12. `reports/phase287_agent_council/cross_reviews/alternative_route_scout__on__official_outcome_scout.md`
13. `reports/phase287_agent_council/cross_reviews/buildinghub_ingestion_auditor__on__repo_lineage_explorer.md`
14. `reports/phase287_agent_council/cross_reviews/data_provenance_vintage_guard__on__validation_preregistration_auditor.md`
15. `reports/phase287_agent_council/cross_reviews/f37_service_area_specialist__on__regional_accounts_methodologist.md`
16. `reports/phase287_agent_council/cross_reviews/f41_construction_specialist__on__regional_accounts_methodologist.md`
17. `reports/phase287_agent_council/cross_reviews/official_outcome_scout__on__alternative_route_scout.md`
18. `reports/phase287_agent_council/cross_reviews/official_outcome_scout__on__spatial_ksic_crosswalk_auditor.md`
19. `reports/phase287_agent_council/cross_reviews/regional_accounts_methodologist__on__f37_service_area_specialist.md`
20. `reports/phase287_agent_council/cross_reviews/regional_accounts_methodologist__on__f41_construction_specialist.md`
21. `reports/phase287_agent_council/cross_reviews/repo_lineage_explorer__on__buildinghub_ingestion_auditor.md`
22. `reports/phase287_agent_council/cross_reviews/spatial_ksic_crosswalk_auditor__on__official_outcome_scout.md`
23. `reports/phase287_agent_council/cross_reviews/validation_preregistration_auditor__on__data_provenance_vintage_guard.md`
24. `reports/phase287_agent_council/delta_phase52_complete/buildinghub_ingestion_auditor.md`
25. `reports/phase287_agent_council/delta_phase52_complete/data_provenance_vintage_guard.md`
26. `reports/phase287_agent_council/delta_phase52_complete/repo_lineage_explorer.md`
27. `reports/phase287_agent_council/sol_decision_round_2.md`
28. `reports/phase287_agent_council/final_route_decision.md`
29. `reports/phase287_buildinghub_complete_reingestion.md`
30. `reports/phase287_official_data_request_spec.md`
31. `reports/phase287_outcome_availability_audit.md`
32. `reports/phase287_preregistration.md`
33. `reports/partial_statistics_estimation_phase287_pohang_independent_validation.md`
34. `reports/pohang_current_experiment_status.md`
35. `reports/pohang_next_experiment_handoff_phase287.md`
36. `reports/pohang_phase287_goal_status.md`
37. `reports/red_team_review_287.md`
38. `reports/reproducibility_git_audit_287.md`
39. `scripts/run_phase287_buildinghub_complete_reingestion.py`
40. `scripts/verify_phase287_buildinghub_complete_reingestion.py`
41. `scripts/run_phase287_pohang_independent_validation.py`
42. `scripts/verify_phase287_pohang_independent_validation.py`
43. `tests/test_phase287_buildinghub_pagination.py`

### `.gitignore` 때문에 `git add -f -- <exact path>`가 필요한 경로

1. `data/processed/phase287_buildinghub/execution_manifest.json`
2. `data/processed/phase287_buildinghub_manifest.csv`
3. `data/processed/phase287_buildinghub_coverage_audit.csv`
4. `data/processed/phase287_candidate_registry.csv`
5. `data/processed/phase287_city_eligibility_registry.csv`
6. `data/processed/phase287_independent_validation_decision.json`
7. `data/processed/phase287_independent_validation_manifest.json`
8. `data/processed/phase287_metrics.csv`
9. `data/processed/phase287_outcome_source_registry.csv`
10. `data/processed/phase287_predictions.csv`
11. `data/processed/phase287_source_ledger.csv`
12. `data/raw/phase287_buildinghub/phase287_buildinghub_20260811T141817`

`data/` 전체가 `.gitignore:14`의 `data/` 규칙으로 무시되므로 일반 `git add`로는 이 영수증들이 포함되지 않는다. processed 11개는 반드시 force-add해야 한다. raw 성공 run은 exact-run offline verifier를 self-contained하게 만들려면 함께 force-add해야 한다. 2,255파일·약 124MB이므로 저장소 정책상 raw를 Git에 넣지 않을 경우에는 commit 전에 동일 directory hash를 갖는 immutable artifact URL/ID와 retrieval 절차를 manifest에 추가해야 한다. 아무 영수증 없이 raw를 제외하면 fresh-clone BuildingHUB verifier가 재현되지 않으므로 허용하지 않는다. 실패 run `phase287_buildinghub_20260811T135354`와 다른 `data/`는 범위 밖이다.

권장 순서는 다음과 같다.

1. 위 일반 43개를 정확한 pathspec으로 `git add -- ...` 한다.
2. 위 ignored 12개를 정확한 pathspec으로 `git add -f -- ...` 한다.
3. `git diff --cached --name-only`가 기존 전국 11개 + Phase287 범위만 포함하는지 확인한다.
4. `git commit --only -m "experiment(pohang): close Phase287 evidence recovery" -- <Phase287 exact paths>`를 사용한다.
5. commit 직후 cached 목록이 기존 전국 11개로 정확히 돌아왔는지 확인한다.

`git add .`, `git add -A`, `git reset`, broad formatter, 성공/실패 run root 전체 force-add는 금지한다.

## 8. 최종 판정

- 재현성·회계·Git 보호: **PASS**
- BuildingHUB 데이터 품질 복구 verifier: **PASS with LIMITED_PK_SEMANTICS**
- 최종 red-team: **blocked_by_missing_evidence**; 현재 pagination fix만 절차적으로 제한 승인, performance/final cube 불승인
- Phase287 수치 성능평가: **NOT_ESTIMABLE**, 성능 PASS 아님
- bounded end state: `data_quality_fix_only`
- performance disposition: `blocked_by_missing_outcome`
- predictions: 0행
- numeric metrics: 0개
- final cube: false
- protected paths: 26/26 unchanged
- existing staged paths: exact 11 unchanged
- unrelated worktree changes: preserved

따라서 현재 결과는 fail-closed 계약을 충족한다. 허용되는 주장은 complete pagination과 현재 snapshot raw-row/PK integrity의 재현뿐이며, historical backtest·독립 accuracy 개선·entity completeness·final-cube 채택 주장은 허용되지 않는다.
