# 역할

`L reproducibility_accounting_git_guard` Round 0 독립 검토다. 범위는 Phase289 실험 전의 Checkpoint 0 재현, Phase287·288 manifest 보호 계약, Phase283 다해상도 회계, 중복·비유한·음수·합계보존, 기존 전국 staged 11개와 Git scope 감사에 한정한다. 모델 학습·candidate 선택·outer actual 열람은 수행하지 않았다.

- workspace: `/Users/bellhundred/git-repo/denton`
- branch: `codex/pohang-phase289-upper-actual-analog-validation`
- HEAD: `89e42f376c400ae3fe586978beef1f0f71d8411f`
- Phase289 Goal SHA-256: `6af708ec68787fa681bd2180185e66253daff4d7413bd644e81c24f11813bd9b`
- 상위 `AGENTS.md` SHA-256: `931d70c2a1962d3e8eb1699961fa7e489aa31e5c356c861ed6ff28a758d8a6b0`
- 기록 경로: `docs/dev-wiki/log.md` Phase289 entry

## 확인한 사실

Checkpoint 0 필수 명령을 현재 tree에서 재실행했다.

| 명령 | 판정 | 핵심 영수증 |
| --- | --- | --- |
| `.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py` | PASS | manifest 867행, coverage 263행, legal partition 257, raw/global unique PK 73,008/73,008, cross-partition duplicate 0, protected 26, staged 11 불변 |
| `.venv/bin/python scripts/verify_phase287_pohang_independent_validation.py` | PASS fail-closed | `NOT_ESTIMABLE`, holdout 0, prediction 0행, numeric metric 0, final cube false |
| `.venv/bin/python scripts/verify_phase288_pohang_no_actual_proxy_evidence.py` | PASS | Route C, source/sidecar 8/8, numeric output 0, independent actual 0, accuracy metric 0, protected 26, staged 11 불변 |
| `.venv/bin/python scripts/verify_pohang_performance_pipeline.py` | PASS | 기존 operational lineage 회귀; division/spatial reconciliation delta `2.220e-16`/`6.661e-16` |
| `.venv/bin/python scripts/verify_pohang_submission_metrics.py` | PASS | 기존 제출 metric contract 53행, final WAPE `3.039491%`; Phase289 성능이나 fine actual 증거가 아님 |
| `.venv/bin/python scripts/run_phase283_pohang_multiresolution_accounting_audit.py` | PASS | 27/27, duplicate key 0, nonfinite 0, negative 0, max reconciliation error `4.656612873077393e-10` |
| `.venv/bin/python scripts/verify_pohang_poster.py` | PASS | text-box overlap 0, `594×841mm` |
| `git diff --check` | PASS | output 0 |
| `git diff --cached --check` | PASS | output 0 |

Phase283 runner는 생성시각만 갱신하므로, 재실행 전 영수증으로 생성시각을 복원했다. 결정적 CSV·report·manifest SHA는 재실행 전과 같은 `c0b37ff0...0607`, `267b1886...7858`, `b403bc8d...77ca`로 복귀했다. 이 복원은 새 성능 결과를 만들지 않고 시각 metadata drift만 제거한 것이다.

Phase287 BuildingHUB manifest, Phase287 independent-validation manifest, Phase288 execution manifest의 현재 SHA-256은 각각 `9778e6b1...88be`, `4c3248fd...a8c`, `7cc6d7c4...b1aa`다. Phase287 manifest에서 추출한 보호 26-path canonical map SHA-256은 `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7`이고, Phase288 verifier가 현재 path digest와 26/26 exact match를 재확인했다. 주요 anchor는 final multiresolution cube `372abf8a...9f63`, Phase279 directory `b4650034...21c3`, Phase285 directory `6aa34897...00b`다.

현재 Git index는 정확히 기존 전국 Phase267/268 11개만 포함한다. 이 11개만 path-restricted한 cached binary patch SHA-256은 실행 전·후 모두 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`다. 11개 index blob ID도 Phase288 영수증과 전부 일치했다. 기존 unrelated tracked/untracked 변경은 존재하며 본 감사는 stage·commit·reset하지 않았다.

## 사용 가능한 데이터

본 역할에서 사용 가능하다는 뜻은 **성능 학습용**이 아니라 보호·회계·재현성 검증용이다.

| 영수증 | 사용 용도 | 경계 |
| --- | --- | --- |
| Phase287 BuildingHUB execution manifest·page manifest·coverage audit | raw hash, pagination, PK/cardinality, duplicate, 보호 26, staged 11 | current snapshot; historical vintage 아님; performance 미승인 |
| Phase287 independent-validation manifest·decision·header-only predictions | fail-closed, target actual 미열람, numeric metric 0, final cube false | 성능 판정 불가 |
| Phase288 execution manifest·source ledger·metadata-only output | Route C claim contract, source ID 중복 0, numeric output 0, protected/final-cube 불변 | actual accuracy 증거 아님 |
| Phase45 base cube·multiresolution cube의 Phase283 재집계 영수증 | 27 resolution key, 비유한·음수, child-parent sum 오차 | accounting integrity만 검증 |
| Git index·protected path digest | 소유권 경계, explicit pathspec commit 검증 | 전체 index hash가 아닌 보호 11 restricted receipt를 invariant로 사용 |

## 사용 불가능한 데이터

- 읍면동×KSIC 소분류×월 GVA/매출 actual은 없으며, 없는 actual을 pseudo-actual로 만들어 회계 PASS와 결합할 수 없다.
- Phase287 prediction 0행·numeric metric 0은 0 오차나 무변화 관측이 아니라 `NOT_ESTIMABLE`이다.
- Phase288 numeric-shaped output 0행은 Route C fail-closed이며 실험 input·criterion으로 승격할 수 없다.
- BuildingHUB 2026-08-11 retrieval은 `current_snapshot_retrospective_reconstruction`, `historical_vintage=false`, `atomic_snapshot=false`이므로 historical as-of fold feature로 사용할 수 없다.
- Phase279 숫자 cell과 final cube cell은 본 독립 감사에서 열지 않았다. directory/file digest와 black-box verifier만 사용했다.
- Phase289 outer actual·prediction·candidate metric은 Sol route lock·preregistration hash-lock 전에 열거나 생성할 수 없다.

## 권장 실험

1. Phase289 preregistration manifest에 `baseline_head`, Goal/AGENTS SHA, 보호 26 canonical map, staged 11 path·index blob·restricted patch, final cube/Phase279/Phase285 anchor digest를 pre-run 값으로 고정한다.
2. Implementation owner는 Sol이 승인한 최대 축별 1개·joint 1개 경로만 실행하고, 모든 prediction에 `pre_reconciliation_prediction`, `post_reconciliation_prediction`, `reconciliation_correction`, `parent_id`, `outer_fold`, `available_at_prediction_time`을 보존한다.
3. 축별 verifier는 key uniqueness, finite, nonnegative, parent sum, pre/post row-preservation을 재계산한다. 합계오차는 현행 `4.657e-10` 또는 preregistered unit-equivalent tolerance 이하여야 한다.
4. metric verifier는 WMAPE·macro·fold win·worst degradation·new >20% cell·parent-block bootstrap을 prediction과 actual에서 독립 재계산하고 manifest summary와 exact match한다. annual/parent sum 일치를 primary accuracy로 산입하지 않는 test를 둔다.
5. fold verifier는 train/inner/outer key 교집 0, scaler·imputer train-only, lag/rolling current period 제외, `available_from <= cutoff`, target-derived weight 0을 검사한다.
6. negative-control output을 정상 candidate와 동일 schema에 보존하고 target shuffle·label permutation·future placebo·reconciliation-only gain을 verifier가 분리한다.
7. 각 runner 전·후와 각 scoped commit 전·후에 보호 26 map과 staged 11 restricted receipt를 재산출한다. Phase289 allowlist의 exact pathspec만 `git commit --only -- <paths>`로 제출한다.

## 반증 가능한 가설

- **L-H1:** 모든 Phase289 run/commit 전·후 보호 26 canonical map이 `f2045e9c...15d7`과 일치한다. 한 path라도 다르면 반증된다.
- **L-H2:** 기존 staged 11 pathset·index blob·restricted patch `be602f7e...e9b4`가 모든 checkpoint에서 일치한다. 추가·누락·blob drift가 하나라도 있으면 반증된다.
- **L-H3:** 각 prediction 출력의 composite key duplicate, nonfinite, 허용되지 않은 negative가 모두 0이다. 한 행이라도 있으면 반증된다.
- **L-H4:** 각 parent block의 post-reconciliation child sum과 parent total 오차가 tolerance 이하이고, pre-reconciliation prediction이 소실되지 않는다. 한 block failure나 pre-only 소실이 있으면 반증된다.
- **L-H5:** 보고된 WMAPE, improvement, macro, fold win, worst degradation, >20% count, bootstrap이 row-level 독립 재계산과 일치한다. 단일 mismatch도 반증이다.
- **L-H6:** Phase289 execution manifest에 `fine_actual_available=false`, `fine_accuracy_metric_created=false`, `upper_validation_claim_only=true`, `final_cube_modified=false`가 유지된다. 별도 승인 Goal 없이 한 항목이라도 바뀌면 반증된다.
- **L-H7:** Phase289 commit changed pathset이 preregistered allowlist의 부분집합이며 nationwide 11·unrelated dirty/untracked path를 포함하지 않는다. 범위 밖 path 하나라도 포함하면 반증된다.

## Hard gate

| gate | Round 0 판정 | 중단 조건 |
| --- | --- | --- |
| Checkpoint 0 baseline reproduction | **PASS** | 필수 verifier·Phase283·poster·diff 중 하나라도 FAIL |
| Protected 26 | **PASS_AT_ENTRY** | canonical map 또는 26/26 path digest drift |
| Existing staged 11 | **PASS_AT_ENTRY** | path/blob/restricted patch drift |
| Duplicate/nonfinite/negative/accounting | **PASS for existing cube** | Phase283 duplicate/nonfinite/negative >0 또는 error `>=1e-6`; Phase289에는 더 엄격한 preregistered tolerance 적용 |
| Phase287/288 claim boundary | **PASS** | independent actual/accuracy metric/numeric output >0, Phase279/final cube modified |
| Phase289 model execution | **NO-GO YET** | Sol route lock·preregistration hash-lock·actual registry hard gate 전 학습/평가 |
| Scoped Git | **PASS_AT_ENTRY** | broad add/reset/clean, pathspec 없는 commit, ignored `data/` 광범위 force-add |

보호·Git 판정은 진입 시점의 `PASS_AT_ENTRY`이지 최종 PASS가 아니다. 구현·실험·commit 후 L의 post-run/post-commit 재감사가 필수다.

## 누수·개념 위험

- reconciliation 합계일치와 prediction accuracy를 혼동할 위험이 가장 크다. Phase283 `27/27 PASS` 및 `4.657e-10`은 회계 증거일 뿐이다.
- 기존 submission WAPE `3.039491%`를 Phase289 upper analog 또는 읍면동×소분류×월 accuracy로 재표현하면 claim leakage다.
- Phase287 BuildingHUB current snapshot을 historical vintage로 사용하면 future-revision leakage다.
- manifest summary만 신뢰하고 prediction row에서 metric·fold·reconciliation을 재계산하지 않으면 runner/verifier common-mode error를 못 잡는다.
- 지역·업종·시점 child를 독립 행으로 bootstrap하면 compositional dependence를 무시한다. parent block 단위로 재표집해야 한다.
- 현재 tree에 기존 nationwide staged 11, unrelated tracked/untracked, 동시에 생성 중인 Phase289 memo가 함께 있다. `git add .`는 소유권 계보를 훼손한다.
- 독립성 영수증 제한: 초기 키워드 검색에서 제외 glob이 의도대로 적용되지 않아 다른 Phase289 memo의 일부 검색 행이 출력에 노출됐다. 해당 파일을 의도적으로 열거나 결론에 사용하지 않았지만, 엄격한 blind Round 0로서는 완전 독립을 주장할 수 없다. 이 제한을 cross-review·Sol에 전달해야 한다.

## 참고한 공식자료·논문

- Phase289 Goal 전체 1,831행, SHA-256 `6af708ec...d9b`.
- 상위 `AGENTS.md`, SHA-256 `931d70c2...6b0`.
- `data/processed/phase287_buildinghub/execution_manifest.json` 및 `reports/reproducibility_git_audit_287.md`.
- `data/processed/phase287_independent_validation_manifest.json` 및 Phase287 fail-closed verifier.
- `data/processed/phase288_execution_manifest.json`, `reports/reproducibility_git_audit_288.md`, `reports/pohang_phase288_final_handoff.md`.
- `scripts/run_phase283_pohang_multiresolution_accounting_audit.py` 및 Phase283 audit CSV·manifest·report.
- 본 역할은 재현성·회계·Git 감사에 한정했으며, 모델 방법론 논문을 추가로 사용해 candidate를 선택하지 않았다.

## GO / LIMITED / NO-GO

**LIMITED — Checkpoint 0는 PASS, Phase289 모델 실행은 NO-GO YET.**

기존 baseline/verifier, 회계, protected 26, staged 11 보호선은 현재 시점에 재현됐으므로 upper-actual registry·cross-review·Sol route lock·preregistration 단계로 진행하는 것은 `GO`다. 다만 엄격한 Round 0 blind independence는 초기 검색 행의 비의도적 노출 때문에 `LIMITED`다. Sol lock과 hash-locked preregistration 전 model training·outer actual 평가는 `NO-GO`다. 본 memo는 성능 개선이나 5% 목표 달성을 판정하지 않는다.
