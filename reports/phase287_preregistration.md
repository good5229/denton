# Phase287 Outcome Contract / Preregistration Skeleton

> **OUTCOME-CONTRACT/SKELETON ONLY — ROUTE LOCK 전 confirmatory preregistration이 아님**

```text
route_lock_status=NOT_LOCKED
preregistration_status=SKELETON_NOT_CONFIRMATORY
H1_independent_outcome_availability=PENDING
selected_sol_route=PENDING
numerical_performance_evaluation_authorized=NO
```

이 문서는 route lock 이전의 fail-closed 계약이다. `H1_independent_outcome_availability=PASS`와 `selected_sol_route=<LOCKED_ROUTE_ID>`가 모두 공식 Sol 결정문에 기록되기 전에는 target 값 열람, baseline 수치 재계산, discovery score, candidate score, placebo/control score, holdout score를 포함한 **어떠한 numerical performance/evaluation도 금지**한다. pre-lock에는 header·metadata·key·schema·hash·coverage의 비수치 성능 검증만 허용한다.

## 1. 상태와 아직 잠그지 않은 필드

| field | current value |
| --- | --- |
| selected route / sector | `PENDING` |
| direct indicator and conceptual bridge | `PENDING` |
| candidate formula / transforms | `PENDING` |
| exact windows / weights | `PENDING` |
| discovery/holdout city-year keys | `PENDING` |
| spatial mapping / KSIC crosswalk | `PENDING` |
| control sector | `PENDING` |
| permutation count and seed | `PENDING` (count must be at least 999) |
| outlier / top-k rule | `PENDING` |
| H1~H10 evidence table | `PENDING` |
| frozen analysis commit | `PENDING` |
| source manifest SHA-256 | `PENDING` |
| outcome key-manifest SHA-256 | `PENDING` |
| candidate registry SHA-256 | `PENDING` |
| preregistration hash | `PENDING` |
| preregistration lock commit | `PENDING` |

`PENDING`은 임의 hash나 route를 만들어 채우지 않는다는 뜻이다. 이 필드가 남아 있는 동안 이 문서를 confirmatory evidence로 인용할 수 없다.

## 2. Research question과 가설

**Research question.** outcome-blind하게 동결한 공식 direct indicator와 공간귀속이 Phase279와 동일한 일반구×KSIC 중분류×연간 매출 outcome population에서 Phase279 baseline보다 독립 holdout 오차를 실질적이고 안전하게 줄이는가?

**Primary hypothesis.** 선택된 candidate 하나가 필수 holdout 각각과 합산 population에서 Phase279 baseline보다 1-df `MAE_pp`를 엄격히 낮춘다.

**Safety hypothesis.** 최대 cell degradation이 2%p 이하이고 신규 `>20%p` cell이 0이며, WAPE·control·placebo·회계 gate를 모두 통과한다.

secondary diagnostics는 sector/city-year별 오차, 개선/악화 cell 수, `>10%p` 및 `>20%p` cell 수, 귀속률, 결측률, top-k concentration, large-project sensitivity다. secondary diagnostic은 primary failure를 뒤집지 못한다.

## 3. Phase279-identical outcome population contract

### 3.1 확인된 lineage와 값 비노출 정의

- Phase279 baseline runner 입력: `data/processed/partial_stats_phase43_pohang_gu_sales_cv_detail.csv`.
- 선행 source key: `year × general_gu × division_code`; source measures: `establishments`, `employees`, `sales`.
- 각 `city-year-division_code`에서 두 일반구의 `sales` 합을 분모로 `sales_share`를 만든다.
- Phase279 runner는 위 입력의 모든 `division_code` 행을 사용하고 별도 sector subset을 고르지 않는다.

정확한 Phase279 key list는 route lock 때 값 열을 제외하고 `division_code`와 필요한 식별 열만 읽어 정렬·직렬화한 key manifest로 동결한다. `phase279_population_key_sha256=PENDING`이다. key count, target 값 또는 baseline output을 이 skeleton에 미리 적지 않는다.

### 3.2 필수 outcome 열

```text
year
city_code
city_name
general_gu_code
general_gu_name
general_gu_type
division_code
division_name
ksic_revision
establishments
employees
sales
sales_unit
suppression_flag
missing_reason
population_definition
reference_period
provisional_final_flag
release_date
revision_date
source_id
source_row_key
```

Confirmatory city-year는 다음을 모두 만족해야 한다.

1. 정확히 두 개의 공식 일반구이고, 두 구의 경계 version과 유효기간이 확인된다.
2. Phase279와 동일한 조사모집단·매출 정의·KSIC revision·중분류 key universe를 사용한다.
3. 모든 필수 중분류에 두 구 행이 하나씩 존재하고, duplicate가 없으며, `sales`가 같은 공식 단위의 비음수 유한값이다.
4. suppression 또는 결측을 임의 보간하지 않는다. 한 구가 suppressed/missing이면 그 composition은 불완전하다. outcome 크기·후보오차를 본 뒤 cell을 빼지 않으며, 사전 완전성 규칙을 못 맞춘 city-year는 confirmatory population 전체에서 탈락시킨다.
5. 동일 city-year를 discovery와 holdout 양쪽에 쓰지 않는다.

### 3.3 1-df two-part composition

각 composition `i=(city, year, division_code)`에 대해 `s_i,A + s_i,B = 1`이다. primary share error는 canonical component A 하나만 계산한다.

- 포항 baseline의 A는 Phase279가 사용한 일반구 역할과 동일하게 유지한다.
- 비교도시는 outcome을 열기 전에 official `general_gu_code` 정렬 규칙으로 A/B를 정하고 mapping hash를 남긴다.
- B는 `1-A` 회계검증과 표시용으로만 생성한다. A와 B를 별도 독립 표본으로 세거나 MAE에 이중 포함하지 않는다.
- 예측 share는 `[0,1]`, A+B 합은 1이어야 하며 clipping이 필요하면 clipping 규칙 자체를 route lock 전에 candidate formula에 포함한다.

## 4. Outcome-blind city eligibility와 split 우선순위

도시·연도 eligibility는 outcome 값이나 baseline/candidate error가 아니라 다음 metadata로만 결정한다.

```text
exactly_two_general_gu
same_table_definition
same_ksic_revision
same_year_coverage
suppression_completeness_status
indicator_coverage_status
geography_stability
release_and_vintage_availability
```

검증 우선순위는 다음과 같다.

1. 복수 연도 rolling origin: 각 origin에서 당시 공개된 vintage만 사용하고 뒤 시점을 holdout으로 둔다.
2. discovery city와 holdout city의 완전 분리.
3. 사전 동결한 복수 city-year holdout.
4. 독립 actual이 1개뿐이면 수치평가를 하더라도 최대 `validated_limited_candidate`; 채택 불가.
5. 독립 actual이 0이면 prediction 0, metric 0으로 fail-closed 종료한다.

실제 `discovery_keys`, `selection_keys`, `holdout_keys`, origin, training window, refit 여부는 모두 `PENDING`이며 H1 PASS와 Sol route lock 때 outcome 값 없이 채운다. discovery outcome도 그 두 조건 이전에는 열거나 계산하지 않는다.

## 5. Candidate family와 search budget

route lock 문서는 아래 outer cap 이하의 **명시적 candidate ID 목록**을 고정한다.

- candidate family: 최대 4개
- window: 최대 3개
- weight combination: 최대 10개
- candidate registry 전체: 최대 40개; 4×3×10 전체곱을 자동 탐색하지 않는다.
- transform, imputation, clipping, outlier, mapping, tie-break 순서를 candidate ID에 포함한다.
- route-specific 실제 budget은 `PENDING`이며 outer cap보다 작을 수만 있다.

후보선택은 discovery/selection partition 안에서만 한다. tie는 outcome-independent candidate ID 사전순으로 끊는다. candidate 하나를 lock한 뒤 holdout을 한 번만 연다. holdout 결과를 보고 window, weight, variable, mapping, threshold, city, sector, missingness rule을 바꾸거나 새 candidate를 추가할 수 없다. family별/후보별 discovery 결과와 전체 시도 수는 숨기지 않는다.

## 6. Source, vintage, spatial mapping 계약

각 source manifest는 최소 다음 열을 갖는다.

```text
source_id, institution, source_url, query_or_table_id, retrieved_at,
reference_period, release_date, revision_date, historical_vintage_available,
geography, industry_definition, population_definition, unit,
license, encoding, schema_version, local_path, sha256
```

- current snapshot에서 event date를 복원했더라도 true historical vintage라고 부르지 않는다.
- indicator의 활동지/사업체 소재지/시설/서비스권역 개념을 구분하고, 공식 또는 재현 가능한 `attribution_fraction`만 사용한다.
- route별 mapping key는 `record_id`, `source_geography_code`, `mapped_general_gu_code`, `mapping_method`, `mapping_source_id`, `attribution_fraction`, `valid_from`, `valid_to`를 포함한다.
- target sector와 `division_code`의 KSIC crosswalk는 version, one-to-many 처리, 제외 사유를 outcome 전에 동결한다.
- source hash, mapping hash 또는 schema가 frozen manifest와 다르면 outcome을 열지 않고 중단한다.

## 7. Primary metrics와 필수 진단

composition index를 `i`, canonical actual share를 `s_i`, candidate를 `c_i`, Phase279 baseline을 `b_i`라 한다.

- **Primary `MAE_pp`:** `100 × mean_i(|c_i-s_i|)`. baseline에도 같은 index/weight로 계산한다.
- **Required WAPE:** 공식 sales amount가 있는 동일 두-구 cell에서 `100 × sum(|candidate_sales-actual_sales|) / sum(actual_sales)`로 계산한다. candidate sales는 frozen share와 해당 composition의 공식 총매출로 산출한다. 분모 0 처리 규칙은 route lock 전에 고정한다.
- **Cell absolute share error:** `100 × |c_i-s_i|`.
- **Cell degradation:** `100 × (|c_i-s_i|-|b_i-s_i|)`; 그 최대값을 보고한다.
- **New >20pp cells:** `candidate_error_pp > 20`이면서 `baseline_error_pp <= 20`인 composition 수.
- 추가로 최대 cell absolute share error, `>10pp`/`>20pp` 수, improved/degraded/tied cell 수, city-year별 및 sector별 결과를 전부 보고한다.

집계 평균만으로 채택하지 않는다. 모든 지표는 Phase279-identical key population과 동일 missingness mask에서 candidate/baseline을 paired 비교한다.

## 8. Negative controls와 sensitivity

1. **Spatial permutation (필수):** route lock 때 `N>=999`, seed, permutation unit, strata를 고정한다. candidate를 재튜닝하지 않고 gu mapping만 composition/허용 strata 안에서 permutation한다. 관측 MAE 개선이 permutation 개선분포의 95백분위보다 커야 하며 one-sided empirical `p<=0.05`여야 한다.
2. **t+1/future placebo (필수):** 동일 formula에 forecast origin 뒤 indicator를 넣되 튜닝하지 않는다. real-time candidate MAE가 placebo MAE보다 엄격히 작고, placebo가 독립적으로 adoption gates를 통과하지 않아야 한다. 실제 candidate에는 origin 뒤 release된 행이 0이어야 한다.
3. **F42 또는 prespecified control (필수):** F41 route이면 F42, 그 외 route이면 Sol이 outcome 전에 지정한 control sector를 쓴다. control은 baseline보다 악화되지 않고 target route와 동등하거나 더 큰 개선을 보이지 않아야 한다. exact control code는 `PENDING`이다.
4. **Randomized mapping (mapping route에 필수):** record-to-gu 귀속이 있는 route는 record mapping을 사전 strata 안에서 무작위화한다. 실제 mapping이 randomized mapping보다 우월하지 않으면 reject한다. 적용 불가 판정은 Sol이 outcome 전에 근거와 함께 lock해야 한다.
5. **Large-project sensitivity (project route에 필수):** largest-one 및 route lock 때 지정한 top-k를 제거해 candidate를 재튜닝 없이 재평가한다. 개선 방향이 반전하거나 최대악화/신규 고오차 gate가 깨지면 adoptable 판정을 금지한다. project 개념이 없는 route는 Sol이 `NOT_APPLICABLE` 근거를 lock한다.

control/placebo 정의와 pass/fail 방향은 holdout을 연 뒤 바꿀 수 없다.

## 9. Adoption gates

`validated_and_adoptable`은 아래를 **모두** 만족할 때만 가능하다.

1. H1~H10 전부 PASS, frozen source/prereg hashes 일치, holdout 무노출 증거 PASS.
2. 독립 city-year 최소 2개 또는 outcome 이전에 완전히 분리한 discovery/holdout 도시가 존재한다. 정확히 2개 holdout이면 두 곳 모두 MAE가 개선되어야 한다.
3. Phase279-identical population의 각 필수 holdout 및 합산에서 candidate `MAE_pp < baseline MAE_pp`.
4. required WAPE가 baseline보다 악화되지 않는다.
5. `maximum_cell_degradation_pp <= 2`.
6. `new_over_20pp_cells == 0`.
7. spatial permutation, t+1/future placebo, control sector 및 적용 가능한 randomized mapping/large-project gate 전부 PASS.
8. 귀속률, 결측률, suppression, top-k concentration, large-project sensitivity를 완전 보고한다.
9. duplicate 0, nonfinite 0, 허용되지 않은 음수 0, 두 구 share 합 및 상위 총량 보존, `accounting_max_abs_error <= 4.657e-10`.
10. red-team `approve`; methodology, provenance, reproducibility 중 veto 없음.

독립 actual 1개, conceptual coverage 제한, 또는 안전 gate 경계는 최대 `validated_limited_candidate`이며 final cube 연결은 금지한다. adoption gate를 통과해도 final cube 연결은 별도 명시 승인과 verifier 없이는 금지한다.

## 10. One-shot stop rule / no pivot

- H1이 PASS가 아니거나 Sol route가 lock되지 않으면 numeric evaluation 없이 `blocked_by_missing_*` 또는 `data_quality_fix_only`로 종료한다.
- route lock 뒤 source hash, schema, mapping, KSIC, population, split 또는 blindness 검증이 실패하면 holdout을 열지 않고 중단한다.
- candidate 하나를 lock하고 holdout을 연 순간 confirmatory evaluation은 단 한 번이다. primary/adoption/control gate 하나라도 실패하면 해당 route를 reject 또는 evidence 규칙상 limited로 판정하고 Goal을 끝낸다.
- 실패 후 다른 route, sector, family, city, window, weight, threshold, mapping으로 pivot하지 않는다. 실패한 holdout을 discovery로 이름만 바꾸지 않는다.
- 우발적 target 열람 또는 access-log 불명확성이 있으면 confirmatory 지위를 무효화하고 결과를 exploratory로만 표시하며 같은 Goal에서 재등록해 재평가하지 않는다.
- outcome 0이면 numeric prediction 0행, numeric metric 0행을 검증하는 fail-closed 산출물만 허용한다.

## 11. Freeze, hash, manifest lock process

현재 hash를 만들 자료와 route가 없으므로 모든 hash는 `PENDING`이다. route lock 시 다음 순서를 지킨다.

1. H1~H10 evidence와 outcome 무열람/access log를 Agent I/J/L/M이 확인한다.
2. Sol이 route 하나, actual candidate registry, split keys, metrics, controls, seeds, stop rule을 공식 결정문에 lock한다.
3. key-only Phase279 population manifest, source files, mapping/crosswalk, candidate registry를 canonical 정렬하고 각각 SHA-256을 계산한다. target value 열은 이 단계에서 읽지 않는다.
4. analysis code와 non-outcome contracts를 commit하고 그 commit을 `frozen_analysis_commit`으로 기록한다. 이후 평가 코드는 정확히 그 tree에서 실행한다.
5. 이 skeleton의 모든 route-specific `PENDING`을 채우고 `preregistration_status=LOCKED_CONFIRMATORY`로 바꾼다. 미해결 필드가 하나라도 있으면 lock 실패다.
6. preregistration hash는 UTF-8/LF 문서에서 `preregistration hash` 값만 고정 sentinel `HASH_EXCLUDED_SENTINEL`로 치환한 canonical bytes의 SHA-256으로 계산한다. 실제 hash와 계산 명령을 외부 execution manifest 및 lock receipt에 기록하고 preregistration을 별도 commit한다.
7. `run_id`, `git_commit_hash`, `execution_datetime`, `python_version`, `library_versions`, `random_seed`, `input_file_hashes`, `source_urls`, `retrieval_dates`, `reference_periods`, `release_dates`, `revision_dates`, `preregistration_hash`, `agent_memo_hashes`를 execution manifest에 기록한다.
8. 평가 직전 frozen commit·source/key/candidate/prereg hashes를 재검증한다. 하나라도 다르면 실행하지 않는다.

## 12. Amendment conditions and immutable log

- route lock 전 변경은 skeleton 편집일 뿐 confirmatory amendment가 아니다. 상태를 잠긴 것으로 소급 표기하지 않는다.
- lock 후 holdout/target 무열람 상태에서만 오탈자, 공식 schema drift, source 장애처럼 결과와 무관한 사유를 수정할 수 있다. 변경 전 Agent I/J와 Sol 승인, 이전/새 hash, 실제 시각, target access status를 기록한다.
- candidate family, split, primary metric, adoption threshold, control 방향 같은 실질 변경은 기존 preregistration의 amendment로 숨기지 않는다. target 미열람이면 새 버전으로 다시 lock하고 이전 버전을 보존한다.
- holdout 또는 target을 한 번이라도 연 뒤에는 confirmatory 설계를 수정하지 않는다. 오류면 stop하고 결과를 invalid/exploratory로 표시한다.
- amendment timestamp를 backdate하지 않으며 기존 행을 수정·삭제하지 않고 append-only로 추가한다.

Amendment log schema:

| amendment_id | recorded_at | reason | affected_clause | old_value_or_hash | new_value_or_hash | target_access_status | approvers | disposition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `NONE` | `PENDING` | No locked preregistration exists | — | — | — | `NOT_OPENED_BY_THIS_AUDIT` | — | `SKELETON_ONLY` |

## 13. 현재 판정

```text
current_authorization=NO_NUMERICAL_EVALUATION
current_decision=CONDITIONAL_NO_GO_UNTIL_H1_PASS_AND_SOL_ROUTE_LOCK
final_cube_connection=PROHIBITED
```

이 skeleton은 H1 PASS, 단일 Sol route lock, 모든 `PENDING` 해소, hash/commit freeze 이전에는 confirmatory 주장이나 성능 주장에 사용할 수 없다.
