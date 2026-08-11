# Phase286 재현성·Git 가드 감사

- 감사일: 2026-08-11
- verdict: **PASS — fail-closed 재현성 계약과 scoped commit 분리가 확인됨**
- 판정 범위: F37 후보 성능이나 매핑 성공이 아니라 `data_unavailable` 종료, 산출물 재현성, Git index 보존, final-cube 미연결에 대한 PASS다.

## 1. 기준 Git 상태

- branch: `main`
- HEAD: `c49329b4ac904f1c182aa911654bebbcc2782d3a`
- `.git/index.lock`: 없음
- 활성 Git 프로세스: 없음
- 본 감사에서는 `git add`, `git add .`, `git reset`, formatter, commit, push를 실행하지 않았다.

감사 시작 고정값인 cached 11개와 현재 `git diff --cached --name-only`는 정확히 일치했다. 아래 staged 변경은 Phase286과 무관한 기존 전국 작업이며 그대로 보존됐다.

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

현재 별도 unstaged tracked 변경은 6개다: `reports/partial_statistics_estimation_phase45_gva.md`, `scripts/generate_pohang_idea_plan_pdf.py`, `scripts/generate_pohang_poster.py`, `scripts/generate_pohang_poster_png.py`, `scripts/run_partial_statistics_phase45_gva.py`, `scripts/verify_pohang_poster.py`. Phase286 commit에 포함하면 안 된다. 그 밖의 과거 Phase269~285 untracked 산출물은 이번 scoped commit에서 제외한다. Goal 상태·갱신 handoff·본 실험의 개발 로그는 Phase286 종료 계약에 포함한다.

## 2. 실행·검증 결과

Root가 LF 줄끝 고정 후 10:51:13~10:51:20에 실행한 다음 네 명령은 모두 PASS했다.

1. `python3 scripts/run_phase286_pohang_f37_data_ingestion.py`
2. `python3 scripts/verify_phase286_pohang_f37_data_ingestion.py`
3. `python3 scripts/run_phase286_pohang_f37_independent_validation.py`
4. `python3 scripts/verify_phase286_pohang_f37_independent_validation.py`

감사 중 쓰기 없는 verifier 재확인도 모두 PASS했다.

```text
phase286 F37 ingestion verification: PASS raw_hashes=10 years=2015-2024 pohang_rows=124 crosswalk=14 service_area_gate=FAIL location_shortcut=false candidate_share=none final_cube=false
phase286 F37 independent-validation verification: PASS status=not_estimable mapping=FAIL holdouts=0 prediction_rows=0 numeric_metrics=0 location_shortcut=false guarded_hashes=unchanged final_cube=false
```

Phase283 회계 재검증은 27/27 해상도, 중복·비유한값·음수 0, 최대 재집계 오차 `4.656612873077393e-10`으로 PASS했다. 이는 정확도 개선 증거가 아니라 기존 회계 불변 증거다.

## 3. semantic hash와 실행 metadata 분리

Ingestion manifest는 의미 결과와 실행시각을 분리한다.

- semantic SHA-256: `9f75a4704b5b4a5d2f5e644fc051fbac1aca668e6f3175e15c80d9767078bfc7`
- semantic payload: source/normalized/mapping SHA, `mapping_gate=FAIL`, `decision=data_unavailable_for_candidate_mapping`, `wired_to_final_cube=false`
- execution metadata: `executed_at=2026-08-11T10:51:13+09:00`, `retrieval_date=2026-08-11`

Validation decision도 실행시각과 의미 판정을 분리한다.

- decision semantic SHA-256: `8b9140971546c6ce3b7242cf7744f622b358daf788bb6fc38070d08d00382a5b`
- 의미 상태: mapping FAIL, holdout 0, prediction 0행, numeric metric 0개, 소재지 shortcut false, candidate 계산 false, cube false
- 실행 metadata: `execution_at=2026-08-11T10:51:13+09:00`

따라서 실행시각이 달라져도 의미 payload의 안정성을 별도로 비교할 수 있다.

## 4. 스키마·인코딩·해시

| 산출물 | 행×열 | 인코딩 | SHA-256 |
| --- | ---: | --- | --- |
| `source_audit.csv` | 10×23 | UTF-8 BOM/LF | `9afa157f9337c48aef1c69902ad9878fa099091c100901120f837be92b733c21` |
| `normalized_facility_year.csv` | 124×40 | UTF-8 BOM/LF | `1f923a46898893f71aa34e5652d7991ecf04c809dd0174b0ba143d36b2d5ea44` |
| `mapping_audit.csv` | 14×19 | UTF-8 BOM/LF | `af37d26c9b5e7477b0305d60b5a8435ce94b6a4fa964e310067d38160b0bbaf0` |
| `predictions.csv` | 0×10 | UTF-8 BOM/LF | `9c2ae11ced24505848108191253e21f9b56d965dd45bd060687c3edbc1308c55` |
| `metrics.csv` | 1×7 | UTF-8 BOM/LF | `d7e6455aded3f511abced7cfc9a04d0dadfecee7462d74d71683f56d03a5ba2e` |
| `decision.json` | JSON | UTF-8 | `8b9c6d156ffc3e39f0e592868cce1b7aed243575a8f5fb425a5a763c35789873` |
| `execution_manifest.json` | JSON | UTF-8 | `c0039f3243b64b238eac98b62d5ece37ef49075fd15e42ff140e9e9c464fa620` |

원자료는 2015~2023이 CP949, 2024가 UTF-8 BOM이다. 10개 원파일 모두 source audit와 runner에 고정된 SHA가 일치한다. 2015·2016은 `방류량` 대신 `처리량` 열만 있어 의미를 분리했고, 2018 외 다수 연도는 유량 단위가 원헤더에 명시되지 않았다는 한계를 보존했다.

## 5. 보호 산출물과 final cube

Phase45·277·282의 guarded 11개 파일은 ingestion manifest, validation 실행 전, 실행 후, 현재 SHA가 모두 일치한다. 대표 SHA는 다음과 같다.

- Phase45 final cube: `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63`
- Phase45 accounting: `1311e76235b19e01c18d67b0aa8879efdf3783609687a7be79927fadb7edf5af`
- Phase277 registry: `3f461f586eee54711126cfb0ddd3ba603ab08fab9bea74cd90f5f33e16602bc3`
- Phase282 execution manifest: `3101b8bd52c48276371a3a4e8ce21cbba8452c3676c392641601805b05d386e0`
- Phase282 accuracy matrix: `1a3632164ea0864f3189c2930214a2e6944fb5da77d2e10ae2178c8c7427affa`

`wired_to_final_cube=false`는 ingestion manifest, decision semantic payload, verifier에서 모두 확인됐다. 후보 prediction 0행과 numeric metric 0개이므로 운영 큐브 연결 근거도 없다.

## 6. ignored data와 raw commit 정책

`.gitignore`는 `data/` 전체를 무시한다. 따라서 Phase286 processed 7개와 source registry는 명시적 `git add -f`가 필요하다.

공식 raw CSV 10개의 총량은 약 14MB다. 원파일은 로컬 `data/raw/keco/public_sewer_facilities/2026-08-11/`에 보존하되 **이번 commit에서는 제외**하는 것이 타당하다. `source_audit.csv`가 각 파일의 공식 download URL, attachment ID, 원파일명, 기준연도, 등록일, MIME, 인코딩, byte size, SHA-256을 보존하고 ingestion runner도 동일 SHA를 hard gate로 검사하므로 재다운로드와 무결성 확인이 가능하다. processed 7개는 총 약 152KB이고 fail-closed 결정 재현에 필요하므로 force-add 대상이다.

## 7. 정확한 scoped stage 후보

다음 파일만 Phase286 council·실행·red-team·재현성 bundle로 stage한다.

### 일반 파일

1. `reports/agent_memos/codebase_mapper.md`
2. `reports/agent_memos/comparison_city_scout.md`
3. `reports/agent_memos/construction_domain_reviewer.md`
4. `reports/agent_memos/methodology_auditor.md`
5. `reports/agent_memos/official_data_scout.md`
6. `reports/agent_cross_reviews/codebase_mapper__on__methodology_auditor.md`
7. `reports/agent_cross_reviews/comparison_city_scout__on__methodology_auditor.md`
8. `reports/agent_cross_reviews/construction_domain_reviewer__on__official_data_scout.md`
9. `reports/agent_cross_reviews/methodology_auditor__on__codebase_mapper.md`
10. `reports/agent_cross_reviews/methodology_auditor__on__comparison_city_scout.md`
11. `reports/agent_cross_reviews/official_data_scout__on__construction_domain_reviewer.md`
12. `reports/pohang_experiment_council_decision.md`
13. `reports/pohang_phase286_f37_preregistration.md`
14. `reports/red_team_prereg_review_286.md`
15. `reports/partial_statistics_estimation_phase286_pohang_f37_independent_validation.md`
16. `reports/red_team_review_286.md`
17. `reports/reproducibility_git_audit_286.md`
18. `scripts/run_phase286_pohang_f37_data_ingestion.py`
19. `scripts/verify_phase286_pohang_f37_data_ingestion.py`
20. `scripts/run_phase286_pohang_f37_independent_validation.py`
21. `scripts/verify_phase286_pohang_f37_independent_validation.py`
22. `reports/pohang_goal_status.md`
23. `reports/pohang_next_experiment_handoff_updated.md`
24. `docs/dev-wiki/log.md`

### `git add -f`가 필요한 ignored 파일

25. `data/research/pohang_source_registry.csv`
26. `data/research/comparison_city_feasibility.csv`
27. `data/processed/phase286_pohang_f37/execution_manifest.json`
28. `data/processed/phase286_pohang_f37/source_audit.csv`
29. `data/processed/phase286_pohang_f37/normalized_facility_year.csv`
30. `data/processed/phase286_pohang_f37/mapping_audit.csv`
31. `data/processed/phase286_pohang_f37/predictions.csv`
32. `data/processed/phase286_pohang_f37/metrics.csv`
33. `data/processed/phase286_pohang_f37/decision.json`

## 8. commit --only·push 권고

1. 위 24개 일반 파일을 **정확한 경로로** `git add -- <paths...>` 한다.
2. 위 9개 ignored 파일을 **정확한 경로로** `git add -f -- <paths...>` 한다.
3. cached 목록이 기존 전국 11개 + Phase286 33개인지 확인한다.
4. `git commit --only -m "experiment(pohang): audit F41 and F37 data feasibility" -- <Phase286 33 paths...>`로 Phase286만 커밋한다.
5. commit 직후 `git diff --cached --name-only`가 기존 전국 11개로 되돌아왔는지 확인한다.
6. `git push origin main`을 실행한다.

`git add .`, `git add -A`, `git reset`, broad formatter는 금지한다. 이 명령들은 기존 전국 staged 11개나 별도 unstaged·untracked 작업을 섞거나 해제할 수 있다.

## 9. diff check

- `git diff --check`: PASS
- `git diff --cached --check`: PASS
- 최종 verdict: **PASS**
