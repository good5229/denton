# 역할

- Agent I(`preregistration_leakage_auditor`)로서 Phase289의 상위 해상도 유사검증을 **outer actual 값 비열람 상태에서 사전동결할 수 있는지** 감사한다. 이 Round 0의 산출물은 감사 제안이며 preregistration 또는 실행 승인이 아니다.
- 직접 읽은 권위 범위는 Phase289 Goal 전체, 상위 `AGENTS.md`, Phase44/45·278·279·285·287·288의 관련 runner·manifest·handoff·claim·preregistration·red-team·reproducibility 문서다. 이 agent는 다른 Phase289 memo, 신규 상위 actual의 값 열, Phase289 candidate prediction 또는 metric을 열지 않았다.
- 확인 시점 branch는 `codex/pohang-phase289-upper-actual-analog-validation`, 기준 HEAD는 `89e42f376c400ae3fe586978beef1f0f71d8411f`다. 기존 전국 staged 11개는 Phase289 범위 밖 보호 대상이다.
- 핵심 임무는 candidate registry, feature set, split, cutoff, metric, grid, stopping rule을 Sol 승인 뒤 actual 개봉 전에 lock하고 discovery·validation·confirmatory 결과를 분리하는 것이다. 이 memo에서는 hash 값을 만들거나 모델을 학습하지 않는다.

## 확인한 사실

- 최종 target인 읍면동×KSIC 소분류×월간 GVA/매출에는 직접 actual이 없다. Phase289의 수치평가는 공식 상위 해상도 child actual이 있는 동형 유사과제에만 허용되며, 상위 PASS를 세부 target 정확도로 표현할 수 없다.
- Phase278의 2023 읍면동×중분류 사업체·종사자 공간자료, Phase279·285의 2024 남·북구×중분류 매출, Phase269·285의 포항 제조업 2020~2024 actual은 이미 결과 선택·진단에 노출됐다. 같은 cell/fold를 새 confirmatory outer 성과로 재사용하면 안 된다.
- Phase278은 outer 목표산업 actual을 가중치 선택에서 제외했지만, 같은 도시·시점의 다른 산업 actual로 inner weight를 골랐다. Phase279도 목표산업을 outer로 제외했지만 같은 도시·연도의 다른 산업을 학습·inner validation에 사용했다. 이는 각각 산업 전이 진단에는 유용하나 독립 미래연도·독립지역 confirmatory holdout은 아니다.
- Phase285는 2024 건설 F41 결과를 명시적으로 `discovery_candidate_only`로 격하했고, 목표 actual을 본 뒤 업종별 fallback을 선택하는 것을 금지했다. 이 선례를 Phase289 전 축에 확장해야 한다.
- Phase287 preregistration은 H1·Sol route lock 이전 수치평가 금지, canonical sentinel self-hash, frozen analysis commit, one-shot holdout, append-only amendment를 설계했으나 `SKELETON_NOT_CONFIRMATORY`로 종료했다. Phase288은 target actual 0행·metric 0행과 보호 hash를 fail-closed로 검증했다.
- Phase289의 5% 목표는 상위 official actual task의 frozen primary metric에 대한 **절대 보고 기준**일 수 있을 뿐, outer 결과를 보며 후보·feature·shrinkage를 조정하는 최적화 목표가 될 수 없다. `WMAPE<=5%`만으로 채택하지 않고 상대개선·macro·worst-group·신규 고오차·bootstrap·회계 gate를 모두 적용해야 한다.
- reconciliation으로 강제된 parent 합 일치는 정확도 증거가 아니다. actual parent를 넣은 allocation-only counterfactual과 forecast parent를 넣은 end-to-end 결과를 별도 result family로 고정해야 한다.

## 사용 가능한 데이터

- **사전등록 설계용 metadata:** Phase289 upper actual registry의 25개 계약열, source/path/SHA, geography·KSIC·period key, release/revision/vintage, suppression·coverage 상태는 값 비열람 단계에서 사용할 수 있다. 단, row count·suppression pattern도 route 선택에 영향을 줄 수 있으므로 허용 metadata 열을 사전에 명시하고 로그를 남겨야 한다.
- **Discovery-only legacy evidence:** Phase44/45 산업 MAE, Phase278 공간 MAE, Phase279 구 매출 MAE, Phase269/285 제조업 rolling 결과, Phase232 등 과거 상위유사 실험은 baseline 강도·후보 budget 설계에 사용할 수 있다. 이미 노출된 cell은 `EXPOSED_DISCOVERY`로 표기하고 새 confirmatory 성과에는 포함하지 않는다.
- **Inner training/validation:** Sol이 고른 한 축에서 outer block과 완전히 분리된 과거 region×industry×period block은 feature·hyperparameter·shrinkage 선택에 사용할 수 있다. 모든 fit·impute·scale·clip·PCA·feature selection·early stopping은 해당 fold의 train 부분에서만 수행한다.
- **Prediction-time parent total:** 공식 parent total이 실제 배분 운영시점에 이용 가능하고 cutoff를 만족하면 reconciliation 입력으로 사용할 수 있다. 다만 `actual parent + predicted shares`는 allocation-operator counterfactual로만 보고하고, target child actual에서 만든 weight나 feature로 사용하지 않는다.
- **Outer criterion actual:** frozen route, candidate, split, metric, cutoff, code commit과 hash receipt가 모두 PASS한 뒤 단 한 번 읽을 수 있다. revised/latest actual을 criterion으로 쓸지 first-release actual을 쓸지는 개봉 전에 고정하고 두 결과를 사후 유리하게 선택하지 않는다.

## 사용 불가능한 데이터

- 읍면동×소분류×월 GVA/매출 pseudo-actual, 상위합에서 역산한 synthetic child actual, baseline에 근접하도록 만든 proxy는 학습·선택·평가 모두 금지한다.
- Phase278의 2023 EMD actual, Phase279·285의 2024 남·북구 매출, 포항 제조업 2020~2024처럼 과거 결과 보고서에서 성능과 고오차 cell이 공개된 panel은 confirmatory outer로 사용할 수 없다. 사용할 경우 명칭은 discovery replay 또는 validation-only다.
- outer target year·region·industry의 child actual, child share, residual, 순위, suppression pattern에서 만든 weight·fallback·exclusion·winsor threshold는 금지한다. outer actual parent/child 비율에서 만든 생산성 또는 target-derived weight도 금지한다.
- 전체기간 scaler·imputer·clipping quantile·category frequency·target encoding, outer period를 포함한 rolling statistic, 전체 panel로 고른 feature stability는 금지한다.
- prediction cutoff 뒤 발표되거나 수정된 indicator를 과거 fold의 predictor로 사용할 수 없다. current snapshot 안의 과거 reference date는 historical as-of vintage가 아니며, portal 수정일은 record availability 증거가 아니다.
- Sol route lock 뒤 outer 결과를 보고 추가한 업종 family, 지역 subset, window, lag, grid point, 결측 대체, reconciliation 순서, safety gate는 confirmatory 경로에서 사용할 수 없다.
- 2024 포항 남·북구 discovery 결과, Phase278/279 고오차 업종 목록, 이미 공개된 Phase232/269 cell metric을 새 outer winner 선택에 재사용할 수 없다.

## 권장 실험

1. **Exposure ledger를 먼저 동결한다.** 모든 후보 actual block에 `NEVER_OPENED_CONFIRMATORY`, `KEY_OR_SCHEMA_ONLY`, `EXPOSED_VALIDATION`, `EXPOSED_DISCOVERY`, `EXPOSURE_UNKNOWN`을 부여한다. `EXPOSURE_UNKNOWN`은 confirmatory가 아니라 validation-only로 강등한다. lineage에는 이전 phase·script·report와 사용 목적을 연결한다.
2. **Sol route당 exact candidate registry를 만든다.** 축별 baseline 1개, 통계 후보 최대 2개, ML residual 1개, 안전정책 1개 이하로 ID를 열거한다. 각 ID에 수식, feature, lag/window, transformation, zero 처리, imputation, scaling, clipping, regularization/grid, reconciliation, shrinkage, seed, compute budget, tie-break를 포함한다. outer 개봉 후 동적으로 조합하지 않는다.
3. **Feature registry를 fold-aware하게 만든다.** `feature_name, source_id, reference_period, release_date, revision_date, available_from, historical_vintage, transform, fit_scope, target_derived=false`를 필수화한다. `available_from<=prediction_cutoff_date`가 아니면 해당 fold에서 feature를 제거하는 것이 아니라 사전 규칙대로 route를 fail 또는 정해진 fallback으로 보낸다.
4. **Split을 key manifest로 고정한다.** 공간은 region-year block, 산업은 region-year 또는 year block과 leave-one-industry 진단, 시간은 rolling-origin year block, joint는 실제 available parent block을 사용한다. train/inner/outer key hash, 최소 fold 수, 최근 fold, refit 여부와 동일 parent의 composition dependency를 명시한다.
5. **전처리를 pipeline 내부로 제한한다.** scaler·imputer·quantile·outlier cutoff·category mapping은 train-only fit 후 inner/outer에 transform한다. parent-relative share·rank·z-score는 같은 outer parent 안에서 prediction 시점에 모두 관측 가능한 **predictor 값만**으로 deterministic 계산할 때만 허용하며 target child actual은 참조하지 않는다.
6. **Metric과 5% 판정을 동결한다.** primary는 축별 Goal의 WMAPE 또는 share MAE 하나, secondary는 macro·median·p90·rank·Aitchison/log-ratio·turning point로 고정한다. `upper_resolution_primary_metric<=5%`를 별도 absolute target으로 기록하되, 채택에는 상대개선 1% 이상과 모든 downside gate를 동시에 요구한다. 5% 초과 개선은 `improved_but_above_5pct`, 5% 이하이지만 baseline 비개선은 `below_5pct_not_adopted`로 구분한다.
7. **Negative control을 같은 lock에 포함한다.** axis label permutation, target shuffle, future-release placebo, 무관 feature, reconciliation-only reconstruction의 seed·strata·반복 수·pass 방향을 사전등록한다. control이 후보와 유사한 개선을 보이면 reject하며 control 결과로 후보를 재설계하지 않는다.
8. **One-shot stop rule을 적용한다.** 축별 outer에는 Sol이 선택한 candidate 최대 1개와 baseline만 투입한다. 하나의 PASS gate라도 실패하면 baseline 유지로 종료하고 같은 Goal에서 다른 feature·window·route로 pivot하지 않는다. 코드 오류는 outcome-independent 재현으로 입증되고 설정이 완전히 동일할 때만 append-only amendment와 Sol·Agent I·red-team 승인 후 재실행한다. 결과를 이미 해석했다면 confirmatory 지위를 잃는다.
9. **hash-lock은 semantic bundle과 execution bundle을 분리한다.** canonical UTF-8/LF·정렬 JSON을 사용하고 self-hash field는 `HASH_EXCLUDED_SENTINEL`로 치환한다. semantic bundle에는 resolution mapping, actual exposure ledger, eligible-universe key manifest, feature registry, candidate registry, split, cutoff/vintage, baseline, metric/gate, negative-control, joint order, stop rule를 포함한다. execution bundle에는 frozen analysis commit, code/test hashes, environment lock, input byte hashes, agent memo·cross-review·Sol decision hashes를 포함한다.
10. **outer value path deny를 물리적·기계적으로 분리한다.** pre-lock process에는 정규화한 outer actual 원문, target-bearing processed file, 과거 metric/prediction derivative의 exact realpath denylist를 주고 value allowlist는 빈 집합으로 둔다. symlink·hardlink·directory alias 우회를 막기 위해 realpath와 file identity·byte hash를 함께 검사한다. 가능한 경우 Agent L 또는 별도 custodian만 key/hash manifest를 만들고 implementation owner의 OS read 권한은 lock 전 제거한다. 모든 `open/read/hash/schema/row-count` 시도를 성공·실패 모두 append-only access log에 남긴다. shared filesystem에서 OS 권한분리를 구현하지 못하고 self-declared guard만 쓰면 confirmatory blindness를 주장하지 않고 최대 validation-only로 강등한다.
11. **평가 전 verifier가 모두 재검산한다.** bundle entry는 bytewise 정렬한 `relative_path + NUL + sha256 + LF`의 aggregate hash로 묶는다. threshold와 seed는 locale/float 차이를 피하려고 canonical decimal string으로 저장한다. preregistration 문서 hash·manifest semantic hash·Git commit·denylist hash가 일치하지 않으면 outer reader module을 import하거나 호출하지 않는다. PASS 뒤에는 exact allowlist의 outer value file만 별도 one-shot process에 capability로 전달하며, 실행 후 access log, exact command, result hash와 amendment chain을 execution manifest에 기록한다.

## 반증 가능한 가설

- **H-blindness:** 모든 confirmatory outer block은 lock 시점까지 값 열 성공 접근 0건이며 legacy exposure와 key 중복이 없다. 성공 접근 또는 로그 공백이 하나라도 있으면 반증된다.
- **H-cutoff:** 각 outer prediction의 모든 feature가 cutoff 이전 release이고, 당시 byte 또는 공식 historical vintage가 재현된다. cutoff 후 release·future revision·current-snapshot 소급 사용이 한 행이라도 있으면 반증된다.
- **H-preprocessing:** 모든 scaler·imputer·clip·feature selection이 train-only fit이다. outer 또는 전체기간 통계가 fit 상태에 포함되면 반증된다.
- **H-no-target-derived-weight:** candidate weight·fallback·exclusion이 outer child actual, share, residual 또는 metric과 독립이다. target-derived 값이 하나라도 candidate 입력·선택에 들어가면 반증된다.
- **H-performance:** frozen candidate가 eligible official upper-resolution actual에서 baseline 대비 primary WMAPE를 상대 1% 이상 개선하고 outer block 과반을 이긴다. 하나라도 미달하면 축 PASS는 반증된다.
- **H-5pct:** frozen primary metric이 상위 analog task에서 5% 이하다. 초과하면 5% 목표 달성 주장은 반증되지만, 사전등록된 다른 PASS gate 판단 자체는 별도로 보고한다.
- **H-safety:** macro metric 비악화, worst group 악화 2%p 이하, 신규 20% APE 초과 cell 0, bootstrap `P(model better)>=0.80`, 회계 tolerance를 모두 만족한다. 하나라도 실패하면 채택 가설은 반증된다.
- **H-control:** future placebo·label permutation·target shuffle·reconciliation-only gain은 정상 candidate와 같은 개선을 보이지 않는다. 하나라도 유사하거나 더 좋으면 causal/structural transfer 해석은 반증된다.
- **H-transfer-claim:** 결과 산출물에 `fine_actual_available=false`, `upper_validation_claim_only=true`, `final_cube_modified=false`가 유지된다. fine accuracy metric 또는 final cube 변경이 생기면 Phase289 claim contract는 반증된다.

## Hard gate

- **현재 gate:** `NO-GO_FOR_NUMERIC_EXPERIMENT_UNTIL_SOL_AND_PREREG_LOCK`. Round 0와 registry 구축은 진행 가능하지만 이 memo 자체는 candidate training, outer actual 개봉 또는 prereg hash 생성을 승인하지 않는다.
- `actual_or_proxy=actual`, 공식 parent/child 정의, 최소 outer block 수, geography·KSIC·period crosswalk, suppression·duplicate·nonfinite 계약이 모두 PASS해야 한다. proxy-only 또는 비동형 task는 metric 0행으로 BLOCKED 처리한다.
- 실제 confirmatory outer는 exposure ledger에서 `NEVER_OPENED_CONFIRMATORY`이고 train/inner/legacy discovery key와 중복이 0이어야 한다. 값 비열람을 증명할 수 없으면 최대 validation-only다.
- Sol은 축별 경로 최대 1개, candidate 최대 1개, joint 경로 최대 1개를 actual 개봉 전에 선택해야 한다. route·feature·grid·split·metric·threshold·joint order·fallback의 `PENDING`이 하나라도 남으면 lock 실패다.
- 각 fold에서 모든 predictor의 `available_from<=prediction_cutoff_date`가 기계적으로 확인되어야 한다. revised actual은 criterion vintage로 사전 지정할 수 있으나 future-revised predictor는 금지한다.
- preregistration manifest, semantic aggregate hash, source/key/candidate/feature/split/crosswalk/code hashes, frozen analysis commit과 append-only access log가 평가 직전 일치해야 한다. 한 byte mismatch면 actual reader 전에 중단한다.
- pre-lock outer denylist는 actual 원문뿐 아니라 actual에서 파생된 share·residual·metric·prediction·고오차 보고서까지 닫아야 한다. OS-level read denial 또는 독립 custodian 없이 같은 implementation owner가 경로에 자유롭게 접근할 수 있으면 `NEVER_OPENED_CONFIRMATORY`를 증명할 수 없으므로 numeric run은 최대 `LIMITED_VALIDATION_ONLY`다.
- outer 개봉 후 candidate·threshold·split 변경은 금지한다. 실패 시 baseline을 유지하며 동일 Goal에서 재등록해 재평가하지 않는다.
- PASS하더라도 주장은 `upper-resolution validated transfer candidate` 범위다. fine-resolution accuracy와 운영 final cube 교체는 항상 이 Phase의 gate 밖이다.

## 누수·개념 위험

- **Legacy exposure masquerading as confirmation:** 이미 Phase232·269·278·279·285에서 실제값과 오차가 공개된 panel을 이름만 outer로 바꾸는 것이 가장 큰 위험이다. cell-level exposure lineage가 없으면 confirmatory 지위를 주지 않는다.
- **Target-derived contemporaneous weight:** outer child actual의 매출·GVA·share·생산성 또는 이를 합한 weight를 predictor처럼 넣는 위험이다. official parent total은 allocation counterfactual에만 허용하고 child target-derived weight는 전면 금지한다.
- **Full-period preprocessing:** 전체기간 평균·표준편차·결측대체·winsor quantile·범주목록이 미래분포를 전달할 수 있다. fold-local fit object와 train key hash를 manifest에 기록해야 한다.
- **Revision leakage:** 최신 수정본의 과거 observation을 당시 이용 가능 지표처럼 쓰면 backtest가 낙관된다. reference, release, revision, retrieval을 분리하고 historical byte 부재는 `current_snapshot_not_realtime`으로 제한한다.
- **Route-level researcher overfitting:** 실제값을 직접 보지 않아도 prior report의 고오차 업종과 승자 feature를 보고 route를 고르면 사후선택이다. legacy 성능은 discovery ledger에 격리하고 Sol 점수는 actual 직접성·동형성·vintage·fold 수·누수 위험으로만 결정해야 한다.
- **Composition pseudoreplication:** 같은 parent의 child shares는 합이 1이며 독립 cell이 아니다. parent block bootstrap과 macro metric을 사용하고 행 단위 bootstrap으로 확률을 부풀리지 않는다.
- **Reconciliation gain inflation:** parent 합을 맞춘 결과를 predictive gain으로 세는 위험이다. pre/post reconciliation prediction을 모두 보존하고 aggregation error는 회계검사로만 보고한다.
- **Absolute 5% gaming:** 5%에 맞추기 위해 큰 cell 가중, 작은 지역 제외, metric 전환, denominator 변경을 하면 목표가 사후튜닝 기준이 된다. universe·weight·denominator·zero rule·macro metric을 lock하고 5%는 상위 actual의 사전 정의된 primary metric에만 적용한다.
- **Concept transfer overclaim:** 광역시도 GVA·시군구 매출·사업체 종사자·생산지수는 서로 다른 estimand다. 상위 analog PASS는 동형 feature·변환·모델 구조의 근거일 뿐 읍면동×소분류×월 actual 정확도를 입증하지 않는다.

## 참고한 공식자료·논문

- 저장소 권위자료: `reports/pohang_phase288_final_handoff.md`, `reports/pohang_phase288_no_actual_claim_contract.md`, `reports/pohang_phase288_estimand_proxy_contract.md`, `reports/pohang_phase288_sol_council_decision.md`, `reports/red_team_review_288.md`, `reports/reproducibility_git_audit_288.md`, `reports/pohang_next_experiment_handoff.md`, Phase44/45·278·279·285 보고서와 runner·manifest.
- Phase287 선례: `reports/phase287_preregistration.md`, Agent I Round 0 및 provenance cross-review. sentinel self-hash, frozen commit, one-shot stop, append-only amendment 구조를 Phase289 다축 registry에 확장했다.
- IMF, *Quarterly National Accounts Manual*, 특히 temporal disaggregation과 benchmark/indicator의 시점 구분. Annual total 일치는 quarter shape 정확도와 구분해야 한다.
- Eurostat, *Manual on regional accounts methods*. 지역귀속, 생산단위·활동지 개념과 상위/하위 지역계정의 정의 정합성을 확인하는 기준으로 사용한다.
- Tashman (2000), *Out-of-sample tests of forecasting accuracy*, DOI `10.1016/S0169-2070(00)00065-0`. rolling origin과 복수 test period 사전고정의 근거다.
- Croushore & Stark (2003), *A Real-Time Data Set for Macroeconomists: Does the Data Vintage Matter?*, DOI `10.1162/003465303322369759`. reference date와 real-time vintage를 분리하는 근거다.
- Nosek et al. (2018), *The preregistration revolution*, DOI `10.1073/pnas.1708274114`, Wagenmakers et al. (2012), *An Agenda for Purely Confirmatory Research*, DOI `10.1177/1745691612463078`. discovery·validation·confirmation 분리와 분석 자유도 동결의 근거다.
- Aitchison (1982), *The Statistical Analysis of Compositional Data*, DOI `10.1111/j.2517-6161.1982.tb01195.x`. child share를 독립 행으로 취급하지 않고 log-ratio·parent-block 단위로 평가하는 근거다.

## GO / LIMITED / NO-GO

**NO-GO — 현재 수치실험·outer actual 개봉·preregistration hash 생성은 승인하지 않는다.** 독립 Round 0만 완료됐고 Sol route lock, actual exposure ledger, exact candidate/feature/split/cutoff/metric/negative-control registry, frozen code commit, access log와 canonical hash bundle이 아직 존재하지 않는다.

다음 단계의 조건부 GO는 가능하다. Agent Round 0·cross-review와 upper actual hard gate가 끝난 뒤 Sol이 축별 최대 한 경로를 선택하고, 모든 `PENDING`을 값 비열람 상태에서 해소하며, verifier가 semantic/execution bundle과 cutoff를 actual reader 호출 전에 재검산할 때만 one-shot upper-resolution evaluation을 허용한다. 이전에 노출된 panel 또는 historical vintage가 없는 source는 `LIMITED_VALIDATION_ONLY`로 남긴다. 결과가 5% 이내라도 상대개선·downside·negative-control·회계 gate를 통과하지 못하면 baseline을 유지한다.
