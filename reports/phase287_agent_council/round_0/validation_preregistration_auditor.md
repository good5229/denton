# 역할

- Agent I(`validation_preregistration_auditor`)로서 discovery와 confirmation의 경계를 감사하고, target outcome을 열기 전에 검증 모집단·후보 탐색 한도·분할·지표·negative control·채택 및 중단 규칙을 고정하는 역할이다.
- 이번 Round 0에서는 Goal 원문, 적용되는 상위 `AGENTS.md`, 그리고 값이 아닌 모집단·열·변환 경로를 확인하는 데 필요한 Phase279/선행 generic code만 읽었다. 다른 Phase287 Round 0 memo, cross-review, target actual, target 성능값, 생성 output 값은 읽지 않았다.
- 현재 branch는 `codex/pohang-phase287-evidence-recovery`이고 확인 당시 HEAD는 `724fe37ac4369781d4fd6511bb9a658e200a9931`이다. 이 작업에 연결된 issue는 확인하지 못했다. 상위 지침이 안내하는 `docs/index.md`는 저장소에 존재하지 않았고, 두 파일만 쓰라는 작업 범위 때문에 별도 backlog/log 항목은 만들지 않았다.

## 확인한 사실

- Phase279 runner는 `data/processed/partial_stats_phase43_pohang_gu_sales_cv_detail.csv`의 전체 행을 `division_code` 순으로 읽으며, Phase279 자체에서 업종을 추가 선택하거나 제외하지 않는다.
- 선행 generic code상 위 입력은 연간 일반구×KSIC 중분류 사업체조사 표에서 만들어진다. 원자료 키는 `year`, `general_gu`, `division_code`이고 값 열은 `establishments`, `employees`, `sales`이다. 각 중분류 안에서 두 일반구 합으로 `*_share`를 정규화한다.
- Phase279 평가는 남구 행의 `sales_share` 하나를 사용한다. 북구 share는 `1 - 남구 share`이므로 각 도시-연도-중분류 composition의 통계적 자유도는 1이다. 양쪽 구를 독립 관측처럼 세면 표본수와 오차를 이중계산한다.
- Phase279의 outer loop는 중분류 하나를 제외하고 다른 중분류로 학습하며, inner leave-one-industry-out으로 family/모수를 선택한다. 이는 같은 시점·같은 도시의 산업 간 검증이지 독립 연도 또는 독립 도시 holdout은 아니다.
- Phase287 hard gate H1은 독립 actual 또는 사전 분리 holdout의 존재이고, H2는 outcome 값 확인 전에 route·split·candidate를 lock할 수 있어야 한다. H1이 PASS이고 Sol이 단 하나의 route를 lock하기 전에는 discovery를 포함한 수치 성능평가를 허용할 수 없다.
- route lock 전 공통 상한은 family 최대 4개, window 최대 3개, weight 조합 최대 10개, 명시적으로 열거한 총 후보 최대 40개다. 전체 조합을 자동 생성해 40개를 넘길 수 없고 holdout은 후보선택에 사용할 수 없다.
- 채택 최소조건에는 Phase279와 동일 outcome population, 독립 city-year 최소 2개 또는 사전 분리 discovery/holdout 도시, 최대 셀 악화 2%p 이하, 신규 20%p 초과 셀 0, negative control 통과, 회계오차 상한 통과가 포함된다.

## 확인하지 못한 사실

- H1 독립 outcome availability의 PASS 여부, outcome의 공개/제한접근 상태, 독립 city-year 수와 discovery/holdout 도시가 아직 확정되지 않았다.
- Phase279 원표의 KSIC 정확한 revision, 비밀보호 규칙, 모집단 정의 문구, 확정/잠정 상태, release/revision date는 generic code만으로 확정할 수 없었다.
- Phase279의 정확한 중분류 key 목록과 key hash는 의도적으로 값 파일을 열지 않았으므로 아직 동결되지 않았다. route lock 때 값 열을 읽지 않는 key-only 절차로 고정해야 한다.
- route, indicator, 공간귀속, 허용 window/weight, control sector, outlier 및 대형사업 규칙, source hash, frozen analysis commit은 아직 확정되지 않았다.
- target actual, Phase279 수치 성능, 후보 수치 성능은 의도적으로 확인하지 않았다.

## 현재 실험설계의 가장 큰 위험 3개

1. 이미 알려진 동일 도시·동일 시점 outcome에 후보·window·weight·도시를 맞춘 뒤 독립검증이라고 부르는 사후선택 위험이다. 과거에 열린 outcome은 discovery로만 격하하고, 새로운 holdout의 key와 접근 로그를 lock해야 한다.
2. 두 구 share를 두 표본으로 세거나 동일 city-year의 여러 산업을 완전 독립 반복으로 간주하는 의사반복 위험이다. primary error는 composition당 canonical component 하나만 계산하고 city-year 단위 결과를 함께 공개해야 한다.
3. current snapshot, suppression, 행정구역/KSIC 변화 또는 비공식 공간 mapping이 성능 차이를 만드는 위험이다. vintage·공간귀속·완전한 cell key가 outcome 이전에 PASS하지 않으면 수치평가를 중단해야 한다.

## 제안 route 최대 2개

- **V1 — rolling-origin + frozen city-year holdout:** 동일 정의의 복수 연도와 당시 이용 가능 vintage가 있을 때, 과거 origin만으로 discovery/selection을 수행하고 사전 동결한 뒤쪽 city-year들을 한 번에 개봉한다. 복수 도시가 있으면 최종 city holdout도 유지한다.
- **V2 — discovery-city / holdout-city separation:** 충분한 historical vintage가 없지만 동일 표 정의의 정확히 두 일반구 도시가 여럿이면, outcome-blind metadata로 discovery 도시와 외부 holdout 도시를 먼저 나눈다. holdout outcome은 candidate 하나가 lock된 뒤 한 번만 연다.

## 각 route의 hard gate

- **V1:** H1~H10 전부 PASS; Phase279와 동일한 KSIC 중분류 key universe; 연도별 동일 모집단·두 일반구 정의; 각 origin 당시의 source vintage와 release date; 최소 2개 독립 holdout city-year; rolling origin·window·재학습 규칙 사전 고정; holdout 무노출 증거가 필수다.
- **V2:** H1~H10 전부 PASS; 도시 eligibility를 outcome 값 없이 `exactly_two_general_gu`, 표 정의, KSIC revision, 기간, suppression, indicator coverage, geography stability로 결정; discovery/holdout 도시를 outcome 전에 고정; 같은 중분류 key universe; holdout은 후보선택에 전혀 사용하지 않아야 한다. 독립 actual이 1개뿐이면 채택은 금지하고 최대 `validated_limited_candidate`까지만 허용한다.
- **공통:** 어느 gate든 FAIL이면 numeric performance를 만들지 않는다. 평가를 시작한 route가 실패하면 다른 route·sector·candidate로 pivot하지 않는다.

## 필요한 공식 데이터와 정확한 열

- **Outcome:** `year`, `city_code`, `city_name`, `general_gu_code`, `general_gu_name`, `general_gu_type`, `division_code`, `division_name`, `ksic_revision`, `establishments`, `employees`, `sales`, `sales_unit`, `suppression_flag`, `missing_reason`, `population_definition`, `reference_period`, `provisional_final_flag`, `release_date`, `revision_date`, `source_id`, `source_row_key`.
- **도시 eligibility/경계:** `city_code`, `general_gu_code`, `general_gu_name`, `general_gu_type`, `valid_from`, `valid_to`, `boundary_version`, `exactly_two_general_gu`, `table_geography_definition`, `geography_stability`, `official_source_id`.
- **Indicator/mapping:** `record_id`, `reference_date_or_year`, `release_date`, `revision_date`, `vintage_timestamp`, `division_code`, `indicator_value`, `unit`, `activity_location_type`, `source_geography_code`, `mapped_general_gu_code`, `mapping_method`, `mapping_source_id`, `attribution_fraction`, `missing_flag`, `cancellation_or_status`, `project_id_or_facility_id`.
- **Provenance/manifest:** `source_id`, `institution`, `source_url`, `query_or_table_id`, `retrieved_at`, `reference_period`, `release_date`, `revision_date`, `historical_vintage_available`, `license`, `encoding`, `schema_version`, `local_path`, `sha256`.
- 두 일반구 중 하나라도 suppression/missing이면 임의 보간하지 않는다. exact Phase279 key universe에서 cell을 outcome 크기나 오차로 제외하지 않으며, 사전 규칙상 불완전한 city-year는 confirmatory population 전체에서 제외한다.

## 적용 가능한 학술·공식 레퍼런스

- Tashman, *Out-of-sample tests of forecasting accuracy* ([DOI](https://doi.org/10.1016/S0169-2070(00)00065-0)): rolling origin, fixed/rolling window, 복수 test period를 명시하는 근거다. 공간독립성이나 source vintage를 스스로 보장하지는 않는다.
- Bergmeir, Hyndman & Koo, *A note on the validity of cross-validation for evaluating autoregressive time series prediction* ([DOI](https://doi.org/10.1016/j.csda.2017.11.003)): 시계열 CV의 타당성이 오차구조 등 조건에 의존함을 보여준다. 현재 산업횡단 leave-one-out을 독립 미래검증으로 간주하는 근거가 되지 않는다.
- Nosek et al., *The preregistration revolution* ([DOI](https://doi.org/10.1073/pnas.1708274114)) 및 Wagenmakers et al., *An Agenda for Purely Confirmatory Research* ([DOI](https://doi.org/10.1177/1745691612463078)): discovery/confirmation 분리와 분석 자유도 사전고정에 적용한다. 부정확한 outcome·mapping을 교정해 주는 근거는 아니다.
- Croushore & Stark, *A Real-Time Data Set for Macroeconomists: Does the Data Vintage Matter?* ([DOI](https://doi.org/10.1162/003465303322369759)): 당시 이용 가능 vintage와 최신 수정 snapshot을 구분하는 근거다.
- Aitchison, *The Statistical Analysis of Compositional Data* ([DOI](https://doi.org/10.1111/j.2517-6161.1982.tb01195.x)): 두 구 합이 1인 자료를 1-df composition으로 처리하는 근거다. 표본 독립성 자체를 해결하지는 않는다.
- Eurostat, *Manual on regional accounts methods* ([DOI](https://doi.org/10.2785/33649))와 [IMF QNA Manual Chapter 6](https://www.elibrary.imf.org/display/book/9781475589870/ch006.xml): 공식 지역귀속과 총량 reconciliation을 설계하는 근거다. proxy와 사업체 소재지 매출의 개념 일치를 자동으로 입증하지 않는다.

## 반증 가능한 가설

- **H-primary:** frozen candidate는 각 필수 holdout과 합산 population에서 Phase279 baseline보다 1-df MAE(pp)를 낮춘다. 어느 필수 holdout에서도 개선하지 못하면 반증된다.
- **H-safety:** candidate의 최대 cell degradation은 2%p 이하이고 신규 `>20%p` cell은 없다. 하나라도 넘으면 반증된다.
- **H-spatial:** 실제 mapping의 MAE 개선은 사전 seed로 만든 spatial permutation 분포의 95백분위보다 크다. 그렇지 않으면 공간 메커니즘 가설이 반증된다.
- **H-temporal:** 시점 t에서 이용 가능했던 indicator가 동일 규칙의 t+1/future placebo보다 holdout MAE가 작고, candidate source 중 forecast origin 뒤 release가 없다. 둘 중 하나라도 실패하면 반증된다.
- **H-control:** F41 route라면 F42, 그 외에는 route lock 때 지정한 control sector가 baseline보다 악화되지 않고 target route와 동등하거나 더 큰 개선을 보이지 않는다. 실패하면 특이성 또는 spillover 가설이 반증된다.
- **H-robustness:** record-to-area mapping 또는 대형 project가 있는 route는 randomized mapping과 사전 지정 top-project exclusion 뒤에도 개선 방향과 안전 gate를 유지한다. 방향 반전 또는 gate 실패 시 반증된다.

## 권고: go / conditional / no-go

**conditional.** 지금은 `route_lock_status=NOT_LOCKED`이고 H1 및 H3~H10 증거가 완성되지 않았으므로 수치평가는 no-go다. H1 independent-outcome availability가 PASS하고, Sol이 hard gate를 모두 통과한 단 하나의 route·candidate budget·split·control을 outcome 이전에 lock하며, source/prereg hash와 frozen commit이 기록된 경우에만 일회성 confirmatory evaluation으로 진행할 수 있다.
