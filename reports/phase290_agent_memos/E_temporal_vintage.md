# Phase 290 Round 0 — E temporal operator / H vintage leakage 독립 메모

## 범위와 감사 원칙

- 역할: `E_temporal_operator_methodologist`와 `H_vintage_leakage_guard`의 결합 독립 감사다.
- Phase 290 지시서와 상위 `AGENTS.md`, 기존 코드·패널·계약만 읽었다. 다른 Phase 290 agent memo는 열지 않았다.
- 이 문서는 사전등록 전 방법론 판단이다. Phase 290 후보를 적합하거나 점수화하지 않았고, 코드·data·result를 변경하지 않았다.
- `latest revised`, `pseudo-real-time`, `initial release`는 서로 다른 검증 모드다. 한 모드의 성능을 다른 모드의 근거로 이전하지 않는다.

## 현재 사실

### 구현과 alias

1. 저장소에서 확인한 진짜 proportional Denton 구현은 다음과 같다.
   - `scripts/denton_reci.py::proportional_denton`은 연간 합 제약 아래 benchmark/indicator 비율의 1차 차이를 최소화한다. indicator는 양의 유한값이어야 하며 선형계 풀이 실패 시 least-squares fallback을 쓴다.
   - `scripts/denton_all_industries.py`, `scripts/denton_sigungu.py`, `scripts/denton_rolling_forecast.py`는 위 함수를 재사용한다. 다만 rolling script의 미래 구간은 마지막 benchmark/indicator 비율 고정 외삽이므로 그 외삽 자체를 Denton 적합으로 부르면 안 된다.
   - `scripts/run_partial_statistics_phase36_gva.py::generalized_proportional_denton`은 분기 제약을 월별 NTS indicator에 배분한다. 비양수 해가 나오면 분기 내 비례배분으로 fallback한다. 이는 분기 control과의 회계 일관성 실험이지 월별 GVA actual 정확도 실험이 아니다.
   - `scripts/run_phase195_monthly_manufacturing_index_rebuild.py`와 일부 후속 스크립트에도 proportional Denton 형태가 있으나, Phase 290은 복제본을 후보 수로 세지 말고 canonical 구현·버전 하나를 고정해야 한다.
2. 저장소에는 독립적인 Chow–Lin, Fernández, Litterman 추정 구현이 확인되지 않았다.
   - `scripts/run_partial_statistics_phase15_gva.py`와 `scripts/run_partial_statistics_phase16_gva.py`의 명칭은 registry/policy 항목이다.
   - `scripts/run_partial_statistics_phase20_gva.py::temporal_methods`는 `T1_historical_seasonal`, `T2_indicator_proportional`, `T3_proportional_denton`, `T5_chow_lin`, `T6_fernandez_litterman`에 동일한 `child["estimated_gva"]`를 복사하고 policy id만 바꾼다. 따라서 이 경로에서 해당 이름들은 raw prediction alias이며 별도 방법·별도 승리로 셀 수 없다.
   - 같은 스크립트의 quarterly vintage는 `latest_local_project_benchmark`이고 release를 연말 proxy로 둔다. 공식 historical as-of archive가 아니다.
3. 그러므로 Phase 290의 T1 additive Denton, T2 Chow–Lin, T3 Fernández/Litterman은 실제 구현·단위검증·canonical spec hash가 생기기 전에는 후보가 아니다. 이름이 존재한다는 이유로 실행 예산이나 family win을 부여할 수 없다.

### temporal panel과 release/vintage 상태

1. `T_MODS_SIDO_QUARTERLY_REAL_GRDP_2015_2025`는 현재 가장 직접적인 temporal actual panel이다.
   - `data/processed/phase289_upper_actual_registry.csv`는 17개 시도, 14개 비중복 broad activity, 2015–2025 complete-year, annual-to-quarterly 구조로 등록한다.
   - 원본은 현재 시점의 공식 잠정 quarterly real GRDP workbook이며 registry의 `historical_vintage=LATEST_REVISED_SINGLE_VINTAGE`, `available_at_prediction_time=FALSE_NO_HISTORICAL_AS_OF` 판정이 맞다.
   - Phase 209/211/232/233 및 nationwide 경로에 이미 노출되었다. 따라서 구조·개발 upper analog에는 쓸 수 있지만 clean confirmation, historical real-time 또는 pseudo-actual이라고 부를 수 없다.
   - 경북·경기 등 같은 workbook의 subset/view는 독립 panel family가 아니다. view 수를 transfer replication 수로 세지 않는다.
   - 연쇄가중 실질 계열은 산업 구성항목의 비가법성이 공식적으로 고지된다. 시간축 parent/child 집계 규칙은 series별로 명시해야 하고 산업을 단순 합산해서 parent를 만들면 안 된다.
2. Phase 272 KEPCO historical electricity archive는 가장 강한 pseudo-real-time 가능 subset이다.
   - sealed panel은 source snapshot, source hash, `publication_date`, `source_period`를 보존하고 cutoff에서 `publication_date <= origin`인 snapshot만 고른다.
   - 다만 현재 검증된 범위는 포항 단일 지역·전력 단일 source family·2021–2024의 짧은 구간이다. 3개 forward outer test year를 만들면 첫 outer train은 1년뿐이어서 nested inner 선택이 불안정하거나 불가능하다.
   - 전력 자체를 child criterion으로 삼을 때 같은 전력을 predictor로 넣으면 항등 누출이다. 이 경우 별도 lagged/external indicator만 허용하거나 전력 panel을 leakage/placebo control로 한정한다.
   - raw inventory에 더 이른 파일이 보여도 publication metadata·schema·snapshot completeness를 계약으로 봉인하기 전에는 pseudo-real-time 범위를 소급 확장하지 않는다.
3. Phase 273 manufacturing real-time signal gate는 부분적 vintage feasibility다.
   - electricity는 publication-date safe지만 manufacturing production index의 historical vintage date는 증명되지 않았다. 전력의 마지막 확인 월로 production을 잘랐다는 사실은 production의 당시 가용성을 증명하지 않는다.
   - train 2022–2023 / evaluation 2024의 단일 외부 연도 annual nowcast 진단은 temporal operator 승격 증거가 아니다.
4. Phase 36 NTS-month / Phase 22 quarter-control 조합은 direct monthly GVA actual이 없으므로 회계·proxy 진단용이다. Phase 20의 project proxy vintage와 `data/raw/quarterly_grdp/release_20260718/request_metadata.json`의 미수집 상태도 공식 historical quarterly vintage로 승격할 수 없다.
5. 현 repository는 quarterly GRDP initial-release revision chain을 보유하지 않는다. 최신 개정 actual로 결과를 평가할 수는 있어도, initial-release 예측 성능이나 revision-robustness를 측정했다고 해석할 수 없다.

### 기존 fold와 preprocessing

1. Phase 143/144는 이전 연도만으로 route를 고르는 시간 순서를 지켰지만, candidate frame 생성과 preprocessing을 outer fold 안에서 다시 적합한 완전 nested design은 아니다.
2. `scripts/run_electricity_vintage_dry_run.py`는 as-of selector와 train-only median/mean/scale을 갖지만 ridge penalty를 inner forward validation이 아니라 train fit 기준으로 고른다. 이 선택은 Phase 290 nested benchmark로 재사용할 수 없다.
3. 같은 코드의 `leakage_latest=True`는 의도적 leakage upper bound다. sanity control로만 보존하고 후보표·winner selection에는 절대 넣지 않는다.

## 가정

- 공식 annual parent는 quarterly child와 같은 개념·가격기준·계절조정 상태·지리·산업 경계를 가져야 한다.
- current quarterly GRDP workbook은 latest-vintage structural actual일 뿐, 과거 origin 당시 보였던 값이 아니다.
- parent가 child actual의 합으로만 재구성되면 그 panel은 `ALLOCATION_ONLY_ACTUAL_PARENT`다. exact annual aggregation은 제약 충족이지 예측 정확도가 아니다.
- 독립 official annual parent를 origin 시점에 예측해야 하는 경우는 `END_TO_END_FORECAST_PARENT`로 분리한다. 두 결과를 pooling하지 않는다.
- 같은 physical workbook의 지역·산업 view는 한 panel family다. KEPCO는 물리적으로 독립 source이나 GVA와 construct가 다르므로 level transfer가 아니라 제한된 shrinkage/feature-order transfer만 검토한다.
- Phase 290에서 T3는 결과를 보기 전에 Fernández로 고정하는 것이 타당하다. 짧은 panel에서 추가 autocorrelation parameter를 선택하는 Litterman보다 random-walk disturbance 기반 Fernández가 후보 복잡도를 낮춘다. 이는 성능 우월성 가정이 아니라 사전 복잡도 통제다.

## 권장 실험

### Mode S — `LATEST_VINTAGE_STRUCTURAL`

1. 공식 시도 quarterly real GRDP를 개발 전용 direct criterion으로 사용한다. latest snapshot으로 target와 feature를 만들었다는 사실을 모든 표 제목에 표시한다.
2. primary split은 random leave-one-out이 아니라 expanding forward-year outer split으로 한다: outer test year `t`, training은 `<=t-1`만 허용한다. outer training 내부에 다시 forward-origin inner split을 만들어 후보·rho·shrinkage·penalty·fallback threshold를 고른다.
3. 최소 3개 유효 outer block을 요구한다. 강한 transfer 주장은 최소 2개 실제 독립 panel family에서 재현되어야 한다. 목표의 5% upper analog 주장은 최소 5개 outer block과 모든 promotion gate를 동시에 통과해야 한다.
4. 보조 스트레스는 leave-one-province, leave-one-activity, leave-one-physical-panel-family-out이다. 이들은 시간 forward outer test를 대체하지 않는다.
5. 세 결과를 분리 보고한다: benchmark 전 raw/preliminary child shape error, reconciled child error, annual aggregation residual. 산업 비가법 series는 허용된 aggregation operator 외의 annual/industry sum을 계산하지 않는다.

### Mode P — `PSEUDO_REALTIME_VINTAGE_FEASIBLE`

1. exact raw snapshot hash와 `available_from <= prediction_cutoff`가 증명된 row만 사용한다. release timestamp가 proxy·retrieval date·blank인 source는 제외한다.
2. 현재는 KEPCO Phase 272만 완전 vintage-safe subset으로 인정한다. 짧은 이력 때문에 fixed/pre-registered baseline diagnostic만 허용하고 adaptive candidate ranking이나 5% 주장을 하지 않는다.
3. production index는 historical release bytes와 as-of selector가 확보될 때까지 `PARTIAL_VINTAGE`로 격리한다. quarterly GRDP target의 first-release archive가 없으면 target 평가도 `LATEST_REVISED_OUTCOME`이라고 표시한다.
4. latest-snapshot leakage path, target shuffle, feature year `+1`, publication-date 무시 path를 negative controls로 실행하되 candidate pool에는 포함하지 않는다. leakage control이 정상 모델보다 좋아지는 것은 예상되는 경고이지 채택 사유가 아니다.

### fold-local 처리와 선택

- inner-train에서만 결측 대체, winsor/clipping, scale, PCA/factor, categorical level, feature selection, lag 가용성, Chow–Lin rho, residual correction 강도, candidate threshold를 적합한다.
- inner 선택을 마친 뒤 선택된 spec을 outer-train 전체에 한 번 재적합하고 outer-test를 한 번만 연다. outer score를 본 뒤 grid·indicator·fallback을 추가하지 않는다.
- panel/연도/parent 단위로 block bootstrap 또는 paired block difference를 사용한다. quarter row를 독립 표본처럼 bootstrap하지 않는다.
- latest-vintage와 pseudo-real-time 결과는 metric table, selector, family count, claim 문구를 전부 분리한다.

## 금지할 해석

- latest revised workbook 결과를 pseudo-real-time, initial-release, clean holdout, pseudo-actual 또는 fine-cell 정확도라고 부르지 않는다.
- annual constraint를 정확히 맞춘 것을 child-quarter accuracy 향상으로 부르지 않는다.
- child quarterly actual 합으로 만든 parent에서 reconciliation residual이 0인 것을 performance win으로 부르지 않는다.
- Phase 20의 Chow–Lin/Fernández/Litterman label을 실제 구현 또는 독립 후보로 세지 않는다.
- 동일 raw prediction hash의 label들을 여러 후보·여러 family win·여러 test로 세지 않는다.
- 같은 GRDP workbook의 지역 subset을 독립 panel family로 세지 않는다.
- KEPCO에서 electricity criterion과 같은 electricity predictor를 함께 써서 얻은 결과를 일반화 성능으로 부르지 않는다.
- electricity cutoff로 production을 자른 것을 production historical availability 증명으로 해석하지 않는다.
- reconciled error 개선만으로 operator의 raw shape가 개선됐다고 말하지 않는다.
- short panel의 row 수를 독립 시간 block 수처럼 해석하지 않는다.
- negative/leakage upper-bound가 이겼다는 이유로 운영 후보에 올리지 않는다.

## 필요한 데이터 계약

각 관측과 적합에 다음 필드를 필수화한다.

| 영역 | 필수 계약 |
|---|---|
| 출처 | `panel_family_id`, `physical_source_id`, `source_release_id`, `snapshot_id`, `raw_path`, `raw_sha256`, `retrieved_at` |
| 계열 의미 | `series_id`, `item_code`, `unit`, `nominal_real`, `price_basis`, `seasonal_adjustment`, `chain_linked`, `additivity_status` |
| 경계 | `geography_code/version`, `industry_code/version`, `boundary_revision`, `child_universe_id`, stable-subset rule |
| 시간·vintage | `reference_period`, `release_date`, `available_from`, `revision_date`, `first_release/latest_revised`, `provisional/final`, suppression/missing reason |
| parent-child | `parent_id`, `parent_value`, `parent_source`, `parent_available_from`, `aggregation_operator`, `ALLOCATION_ONLY`/`END_TO_END` mode |
| indicator | `indicator_id`, construct, observation period, release/revision/available-from, source hash, lag rule |
| fold | `prediction_cutoff`, `outer_fold_id/role`, `inner_fold_id/role`, train row ids/hash, evaluation release |
| 처리 | imputation/scaling/clipping/factor/feature-selection spec, preprocessing fit-row hash, code/spec hash |
| 출력 | preliminary/raw prediction, reconciled prediction, annual residual, 각 prediction hash, alias group id |
| claim | exposure mode, vintage mode, validation mode, allowed claim, prohibited claim |

추가 계약:

- chain-linked real GRDP는 산업 가법 여부와 허용된 시간 집계 operator를 series별로 고정한다.
- suppression과 structural zero를 같은 0으로 변환하지 않는다. 결측 원인과 fallback을 사전등록한다.
- source release가 없으면 retrieval timestamp를 release timestamp로 대체하지 않는다.
- geography realignment(예: 경북 시군 경계 변경)은 fixed mapping/version 없이는 fold를 구성하지 않는다.

## 예상 실패모드

1. label-only alias가 후보 budget과 family win을 부풀린다.
2. annual constraint가 raw quarterly shape 악화를 가려 reconciled metric만 좋아 보인다.
3. latest revised feature/target가 과거 origin으로 역주입된다.
4. inner fold 밖에서 결측 대체·scale·rho·feature ranking을 적합한다.
5. outer score를 본 뒤 indicator, rho grid, T3 variant 또는 fallback을 추가한다.
6. 첫 outer train이 너무 짧아 inner selection이 사실상 training-fit selection이 된다.
7. 동일 source의 province/activity view를 독립 replication으로 계산한다.
8. chain-linked 산업 구성항목을 합산해 가짜 parent를 만든다.
9. suppression·boundary change·schema drift가 실제 signal로 학습된다.
10. singular covariance/near-unit-root rho가 numerical fallback을 유발하고 fallback 경로가 후보별로 달라진다.
11. production index의 관측월과 release 가용일을 혼동한다.
12. electricity criterion과 electricity predictor의 자기복제로 거의 완벽한 결과가 생긴다.
13. pseudo-real-time feature를 썼다는 이유만으로 latest-revised outcome까지 real-time outcome이라 부른다.
14. multiple candidates/folds/metrics 중 최선만 보고해 선택 편향이 생긴다.

## 중단 기준

다음 중 하나면 수치 실행 전 panel 또는 후보를 중단한다.

- Sol Lock에 panel/candidate/fold/feature/metric/stop 계약과 hash가 없다.
- 같은 개념의 annual parent와 child aggregation rule을 증명할 수 없다.
- chain-link additivity, suppression, unit, seasonal adjustment, geography/industry boundary가 미해결이다.
- 유효 forward outer block이 3개 미만인데 adaptive 후보 선택을 요구한다.
- pseudo-real-time mode에서 exact snapshot hash와 `available_from <= cutoff`를 증명할 수 없다.
- fold-local preprocessing lineage와 fit row hash를 재현할 수 없다.
- 후보가 기존 raw prediction alias이거나 genuine implementation test가 없다.
- candidate가 nonfinite/invalid/negative output을 내며 사전등록 fallback이 없다.
- solver singularity 또는 fallback 비율이 사전등록 한도를 넘는다.
- target-shuffle 또는 feature-year-`+1` placebo가 promotion metric에서 통과한다.
- raw/unreconciled non-worse gate가 실패하거나 worst-block degradation이 2 percentage point를 넘는다.
- 결과를 본 뒤 candidate/grid/indicator/fold를 넓히자는 요청이 생긴다.

추가로, true pseudo-real-time 또는 revision claim은 official initial-release target archive가 확보될 때까지 중단한다. KEPCO-only short diagnostic은 별도 LIMITED 경로일 뿐 이 중단을 해제하지 않는다.

## 후보·fold·identity gate 제안

### 후보 사전등록

| ID | 제안 | 현재 판정 |
|---|---|---|
| T0 | Proportional Denton. `scripts/denton_reci.py`의 목적함수·양수 조건·solver/fallback을 canonical spec으로 동결 | 실행 가능 baseline |
| T1 | Additive Denton. level first-difference 목적함수, zero/negative 처리와 initial condition을 새 구현·검증 | 구현 전 BLOCKED |
| T2 | Chow–Lin. 고빈도 AR(1) disturbance covariance와 GLS/BLUP benchmark adjustment를 진짜 구현; rho는 inner-train에서만 추정 | 구현 전 BLOCKED |
| T3 | Fernández를 단독 prechoice. random-walk disturbance 사양을 고정하고 Litterman은 같은 round에서 제외 | 구현 전 BLOCKED |
| T4 | Denton + pooled log-ratio residual correction. correction/shrinkage는 inner에서만 선택; `alpha=0`은 T0 alias로 즉시 병합 | 조건부 |
| T5 | 다중 temporal-level의 독립 forecast가 실제 존재할 때만 combination/reconciliation. 단일 child를 다시 reconcile하면 제외 | 조건부/BLOCKED |

Chow–Lin 구현은 개념적으로

`y_hat = X beta_hat + V C' (C V C')^{-1} (y_L - C X beta_hat)`

를 만족하고, `C y_hat = y_L` 제약·rho 경계·rank-deficient indicator·constant indicator·known synthetic recovery를 단위검증해야 한다. Fernández도 disturbance covariance를 명시하고 같은 제약 검증을 통과해야 한다. 이 식을 문서에 적는 것만으로 구현으로 인정하지 않는다.

### fold gate

1. primary outer: expanding forward-year, 최소 3 block; 5% upper claim은 최소 5 block.
2. inner: 각 outer-train 안의 가능한 forward origins만 사용. inner가 2개 이상 만들어지지 않으면 fixed baseline 외의 tuning을 금지한다.
3. transfer: 물리적 source가 다른 panel family 최소 2개. 동일 workbook view는 한 family.
4. preprocessing: 모든 learned transform은 `inner-train -> inner-valid`, 최종은 `outer-train -> outer-test` 순서로만 적합한다.
5. reporting: fold별 raw child, reconciled child, annual residual, worst block, family holdout을 모두 남긴다.

### identity gate

- `model_spec_hash`: method, canonical code commit/blob, objective, constraints, initial condition, covariance/rho rule, grid, fallback, tolerance를 포함한다.
- `fit_data_hash`: outer/inner별 정확한 row id·value·cutoff·snapshot hash 순서를 포함한다.
- `feature_hash`: fold-local 처리 전 입력 bytes와 cutoff eligibility, 처리 spec/fit hash를 포함한다.
- `prediction_hash_raw`: benchmark/reconciliation 전 canonical float vector와 keys의 hash다. Denton은 indicator/preliminary BI path를 raw로 별도 저장하고 constrained output도 저장한다.
- `prediction_hash_reconciled`: 동일 key order의 benchmarked child vector hash다.
- raw hash가 같으면 label과 무관하게 alias group 하나로 병합하고 metric·family win·candidate budget을 한 번만 센다.
- strict canonical rounding 후 all-close까지 같으면 numerical alias로 표시해 수동 검토한다. 같은 reconciled hash지만 raw hash가 다르면 reconciliation collapse로 보고하며 독립 win으로 세지 않는다.
- alias merge는 점수 계산 전에 수행한다. fit count와 solver/fallback path도 receipt로 남긴다.

## 참고한 공식문서·논문

- International Monetary Fund, *Quarterly National Accounts Manual: 2017 Edition*, Chapter 6, “Benchmarking and Reconciliation.” Proportional Denton의 목적함수, indicator 품질, Chow–Lin과의 관계, distribution/interpolation/extrapolation의 구분 근거. <https://www.imf.org/external/pubs/ft/qna/index.htm> 및 <https://www.imf.org/external/pubs/ft/qna/pdf/2017/QNAManual2017text.pdf>
- 국가데이터처, 「분기 지역내총생산 잠정결과」 공식 게시물/첨부. 시도 분기 GRDP의 공식성·잠정치와 연쇄가중 실질 계열 비가법 주의의 근거. <https://sri.kostat.go.kr/board.es?act=view&bid=243&list_no=437329&mid=a10301130300>
- Chow, G. C. and Lin, A. (1971), “Best Linear Unbiased Interpolation, Distribution, and Extrapolation of Time Series by Related Series,” *Review of Economics and Statistics* 53(4), 372–375, DOI: <https://doi.org/10.2307/1928739>.
- Fernández, R. B. (1981), “A Methodological Note on the Estimation of Time Series,” *Review of Economics and Statistics* 63(3), 471–476, DOI: <https://doi.org/10.2307/1924371>.
- Litterman, R. B. (1983), “A Random Walk, Markov Model for the Distribution of Time Series,” Federal Reserve Bank of Minneapolis Staff Report 84. T3 대안의 원 사양 확인용이며 이번 제안에서는 Fernández를 prechoice한다. <https://fedinprint.org/item/fedmsr/4936>
- Dagum, E. B. and Cholette, P. A. (2006), *Benchmarking, Temporal Distribution, and Reconciliation Methods for Time Series*, Springer. Denton/Cholette 계열의 초기조건·benchmarking/reconciliation 구분 참고. <https://doi.org/10.1007/0-387-35439-5>
- Tashman, L. J. (2000), “Out-of-sample tests of forecasting accuracy: an analysis and review,” *International Journal of Forecasting* 16(4), 437–450, DOI: <https://doi.org/10.1016/S0169-2070(00)00065-0>.
- Varma, S. and Simon, R. (2006), “Bias in error estimation when using cross-validation for model selection,” *BMC Bioinformatics* 7:91, DOI: <https://doi.org/10.1186/1471-2105-7-91>.
- Cawley, G. C. and Talbot, N. L. C. (2010), “On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation,” *JMLR* 11, 2079–2107. nested selection과 외부 평가 분리의 근거. <https://www.jmlr.org/papers/v11/cawley10a.html>

## GO/LIMITED/NO-GO

- **GO — preregistration and implementation only:** `LATEST_VINTAGE_STRUCTURAL` mode의 official 시도 quarterly GRDP benchmark를 Sol Lock에 등록하고 T0 canonical baseline 및 아직 없는 T1/T2/T3를 구현·단위검증하는 작업. 실제 score run은 parent/aggregation/suppression/additivity/fold/identity 계약과 hash가 모두 잠긴 뒤에만 가능하다.
- **LIMITED — diagnostic only:** Phase 272 KEPCO snapshot을 이용한 fixed-spec pseudo-real-time leakage/selector 진단. 단일 지역·단일 family·짧은 이력 때문에 adaptive winner selection, strong transfer, 5% upper claim에는 부족하다. production index는 historical release provenance가 확보되기 전까지 partial vintage다.
- **NO-GO:** 현재 snapshot을 historical as-of로 소급하는 실험, Phase 20 label alias를 Chow–Lin/Fernández/Litterman 결과로 보고하는 실험, 다른 Phase의 prior-exposed latest actual을 clean confirmation으로 부르는 해석, fine-cell/운영 정확도 주장, first-release/revision 성능 주장, Sol Lock 전의 모든 Phase 290 수치 실험.

최종 방법론 판정은 **`LIMITED / GO_FOR_PREREGISTRATION_ONLY`**다. 현재 자료는 구조적 temporal operator 비교를 설계할 근거는 제공하지만, pseudo-real-time 또는 confirmatory accuracy의 근거는 제공하지 않는다.
