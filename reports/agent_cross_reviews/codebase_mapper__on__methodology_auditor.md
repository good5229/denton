# 검토자 및 독립성

이 파일은 Round 1의 `methodology_auditor` 또는 `codebase_mapper` 메모를 작성한 thread가 아니라, 별도 thread가 **codebase_mapper 대리 reviewer** 역할로 수행한 독립 교차검토다. 파일명은 Goal 5.2의 지정 reviewer role을 따르며, 본 검토는 방법론 메모의 결론을 그대로 수용하지 않고 현재 저장소의 코드·CSV·manifest·verifier를 직접 대조했다.

# 결론

`methodology_auditor`의 핵심 원칙은 대부분 타당하다. 두 구 share를 두 독립표본처럼 세지 않는 것, city-year AE와 paired delta를 쓰는 것, 포항 2024를 discovery로 봉인하는 것, 후보를 `t-1 허가연면적 share` 하나로 고정하는 것, holdout-local Phase279를 완전한 도시 외부검증이라고 부르지 않는 것, 대형공사·미귀속·vintage gate를 사전등록하는 것은 구현 방향으로 채택할 수 있다.

그러나 **현재 코드와 데이터에서는 제안된 confirmation을 실행할 수 없다.** 단순히 새 validation 스크립트가 없기 때문만이 아니라, 입력 자체를 막는 중대한 수집 결함과 baseline serialization 부재가 있다.

1. Phase52 BuildingHUB 수집기는 실제 응답 페이지 크기 100행을 1,000행으로 가정해 대규모 under-pagination을 일으킨다.
2. 포항 Phase52 manifest의 `total_count`는 73,008인데 `received_rows`는 23,276으로 **31.88%만 수집**됐다. 남구 coverage는 24.46%, 북구는 42.47%로 차등적이어서 남구 share 자체가 체계적으로 왜곡될 수 있다.
3. 현재 비교도시 feasibility에서 usable F41 actual을 가진 holdout은 0개다. primary로 예약된 고양도 exact gu×middle sales actual이 확인되지 않았다.
4. Phase279는 포항 단일 city-year 전용이고, discovery 도시에서 동결한 F41 baseline 계수·모형 artifact를 저장하지 않는다.
5. city cluster bootstrap, preregistration hash, holdout sealing, cutoff/vintage 검증, 수행지·대형공사 gate를 강제하는 실행·검증 경로가 없다.

따라서 현 checkpoint는 “후보·metric 동결 가능”이지 “독립검증 실행 가능”이 아니다. **Phase52 수집 완전성 수정·재수집과 동일 정의 holdout actual 확보 전에는 모델 코드를 실행하면 안 된다.**

# 방법론 메모에서 유지할 제안

## split

- 포항 2024는 discovery 전용으로 잠그고 재평가를 confirmation으로 부르지 않는다.
- independent evaluation unit은 `city-year`다. 남·북구는 합이 1인 하나의 composition이므로 두 셀로 표본 수를 늘리지 않는다.
- holdout 도시의 F41을 제외하더라도 같은 도시의 다른 산업 매출로 재학습한 Phase279는 `holdout-local target-industry pseudo-holdout`으로 별도 보고한다.
- 실제 도시 외부 baseline은 포항 discovery에서 학습한 모형·계수를 동결한 뒤 holdout 도시의 사업체수·종사자수 share에 적용해야 한다.

## metric

- 1차 지표 `AE_pp = 100 * abs(candidate_south_share - actual_south_share)`는 현재 데이터 구조와 맞는다.
- `delta_loss = candidate_AE - baseline_AE`, 최대 city-year 악화, 신규 10%p·20%p 초과 여부는 직접 구현 가능하다.
- 두 구 WAPE는 동일 정보를 중복하므로 1차 지표로 둘 필요가 없다. APE도 작은 actual share에서 불안정하므로 배제하는 것이 맞다.
- 한두 개 holdout에서는 bootstrap CI·유의성 대신 모든 paired cell과 worst-case를 그대로 보고하는 것이 구현·해석 모두 안전하다.

## 단일 후보와 중단 gate

- confirmatory primary를 `target year t의 F41 share <- t-1 permit floor-area site share` 하나로 고정하는 것은 구현 가능하다.
- F42는 별도 candidate가 아니라 그림자 대조군으로 계산 가능하며, 현재 Phase285도 동일 building share와 F42 actual의 오차를 저장한다.
- candidate AE가 baseline 이상, city-year 악화 2%p 초과, 신규 20%p 초과, 미귀속 worst-case에서 순위 반전, top-1 LOO에서 순위 반전 같은 중단조건은 코드로 자동화할 수 있다.

# 현재 코드에서 구현되지 않거나 직접 재사용할 수 없는 부분

## Phase279 frozen baseline

[run_phase279_pohang_gu_sales_full_nested_cv.py](../../scripts/run_phase279_pohang_gu_sales_full_nested_cv.py)는 `partial_stats_phase43_pohang_gu_sales_cv_detail.csv` 한 파일을 읽는 포항 2024 전용 스크립트다.

- `city` 또는 여러 `year` 차원이 없다.
- 각 outer 산업마다 48개 사양을 내부 선택하고, target 도시의 나머지 산업으로 다시 회귀한다.
- output에는 선택 family·hyperparameter·예측값은 있지만 회귀계수 `beta`, feature order, EPS, fit-row hash가 독립 frozen artifact로 저장되지 않는다.
- execution manifest에도 input/output hash나 F41 frozen coefficient bundle이 없다.

그러므로 방법론 메모의 “discovery 도시만으로 학습·동결한 Phase279 함수/계수”는 개념적으로 옳지만 **현재 산출물만으로 holdout에 적용할 수 없다.** 다음 두 baseline 경로를 새 코드에서 분리해야 한다.

1. `baseline_strict_frozen_pohang`: 포항 non-F41 행으로 fit한 F41 spec·beta·feature order·fit input hash를 preregistration 전에 저장하고, holdout에서는 재학습 없이 적용
2. `baseline_holdout_local_pseudo`: holdout의 non-F41 actual로 Phase279 nested selection을 다시 수행하되 외부 baseline이 아니라 보조 내부 비교로 라벨링

두 경로가 동일 열에 덮어써지면 독립검증 주장이 무효다.

## 비교도시 split

현재 [comparison_city_feasibility.csv](../../data/research/comparison_city_feasibility.csv)의 상태는 다음과 같다.

- 포항: actual 1개년, `discovery_locked`
- 고양: same-definition gu×middle sales actual 0개년, `provisional_holdout_primary_source_gate_closed`
- 용인: 0개년, backup source gate closed
- 수원: 0개년, provisional discovery source gate closed
- 나머지 후보도 exact actual 또는 경계조건 미확인

따라서 methodology가 제안한 도시 split은 schema상 표현 가능하지만 현재 **평가행을 생성할 수 없다.** `assigned_role`이 존재한다는 사실을 holdout 확보로 착각하면 안 된다. holdout actual이 열리기 전까지 expected predictions·metrics 행은 0이어야 하고 verifier도 이를 허용해야 한다.

## city cluster bootstrap

현재 F41 평가 panel은 독립 city-year가 0개다. 포항 2024는 discovery라 bootstrap 대상이 아니며, 고양·용인 등은 actual이 없다. 저장소에 다른 작업용 cluster bootstrap 구현이 존재하지만 F41의 compositional one-row-per-city-year schema와 frozen baseline refit 정책을 구현한 공용 함수는 없다.

- holdout 1개: bootstrap을 실행하지 말고 `not_estimable_n_clusters_lt_3`로 봉인
- holdout 2개: 정확한 paired 결과만 보고 CI는 금지
- 독립도시 3개 이상: city를 cluster로 재표집하고 각 도시의 모든 연도를 유지하는 새 구현 필요

bootstrap 반복수를 먼저 정하거나 기존 전국 스크립트의 bootstrap을 import하는 것은 검증된 재사용이 아니다.

## preregistration·holdout sealing

현재 `reports/pohang_<next_phase>_f41_preregistration.md`, Phase286 ingestion/validation runner·verifier, holdout-open log가 없다. Phase285 manifest는 건축 event source, F41 actual source, preregistration hash를 포함하지 않으며 verifier도 다음을 검사하지 않는다.

- candidate id와 window가 하나로 고정됐는지
- discovery/holdout city-year가 분리됐는지
- actual 파일을 처음 연 시점이 preregistration 이후인지
- release date와 source cutoff를 지켰는지
- BuildingHUB 원자료·mapping·actual·baseline coefficient artifact hash
- `wired_to_final_cube:false`

따라서 현재 verifier PASS를 confirmation 근거로 재사용할 수 없다.

# 새로 발견한 치명적 코드·데이터 문제

## Phase52 BuildingHUB pagination 결함

[run_partial_statistics_phase52_building_permit_events.py](../../scripts/run_partial_statistics_phase52_building_permit_events.py)는 요청 파라미터 `numOfRows=1000`을 보내고 페이지 수를 다음처럼 계산한다.

```text
pages = ceil(totalCount / 1000)
```

그러나 캐시된 실제 응답 body는 요청과 달리 `numOfRows="100"`이며 각 page item도 100행이다. 예를 들어 `47111/10100`의 page 1은 요청 1,000행, 응답 100행, `totalCount=1017`, item 100행이다. 코드가 2페이지만 요청해 200/1,017행만 받는다.

Phase52 collection manifest를 직접 합산하면 다음과 같다.

| 범위 | legal dongs | total_count | received_rows | 수집률 | 불일치 dongs |
| --- | ---: | ---: | ---: | ---: | ---: |
| 포항 전체 | 257 | 73,008 | 23,276 | 31.88% | 159 |
| 포항 남구 | 113 | 42,910 | 10,494 | 24.46% | 66 |
| 포항 북구 | 144 | 30,098 | 12,782 | 42.47% | 93 |
| 고양 전체 | 53 | 68,493 | 9,840 | 14.37% | 52 |

이 결함은 단순 표본축소가 아니다. 남구와 북구의 수집률이 다르고 각 법정동에서 API 정렬의 앞부분만 가져오므로 event date·연면적 share가 비무작위로 왜곡될 수 있다. 따라서 방법론 메모가 근거로 든 아래 수치는 **현재 불완전 수집본에 대한 수치**일 뿐이다.

- 2023 허가 816건
- 2023 허가연면적 남구 share 0.201497
- 후보오차 7.169%p
- top-1 32.6%, top-5 55.0%
- top-1 LOO 최대오차 약 16.92%p

Phase285의 discovery 숫자는 입력 불완전성이 확인됐으므로 성능 증거로 더 이상 인용하면 안 된다. P1이라는 가설 자체는 사전 후보로 남길 수 있지만, 완전 재수집 후 포항 숫자는 discovery로만 다시 작성해야 한다.

## verifier가 수집 완전성을 검사하지 않음

[verify_partial_statistics_phase52_building_permit_events.py](../../scripts/verify_partial_statistics_phase52_building_permit_events.py)는 다음만 확인한다.

- 도시 집합이 고양·포항인지
- manifest가 310 legal dongs인지
- event row count가 status와 같은지
- 월·이벤트 타입·양의 총면적이 존재하는지

`total_count == received_rows`, raw page error, 응답 `numOfRows`, page 연속성, PK completeness를 검사하지 않는다. 그래서 불완전 수집본이 PASS했다. 새 ingestion verifier는 법정동별 `received_rows == total_count`를 강제하고, API가 반환한 실제 `numOfRows`로 page 수를 계산해야 한다. 0건 동은 정상 0과 request failure를 분리해야 한다.

# 제안 split의 실제 구현 가능성 판정

| 제안 | 현재 구현 가능성 | 필요한 조치 |
| --- | --- | --- |
| 포항 2024 discovery 봉인 | 가능 | discovery registry와 hash 고정 |
| 포항 과거 2개년 rolling | 불가 | 동일 정의 남·북구×F41 매출 actual 없음 |
| 포항 discovery + 비교도시 holdout | 현재 불가 | exact peer actual + 완전 BuildingHUB + frozen 2권역 필요 |
| strict frozen Phase279 baseline | 현재 불가 | F41 spec·beta serialization과 generic apply 함수 필요 |
| holdout-local Phase279 pseudo baseline | 조건부 가능 | peer 전체 중분류 actual 수집 후 generic nested runner 필요 |
| city-year AE/paired delta | 구현 가능 | 새 predictions schema에서 단순 집계 |
| city cluster bootstrap | 현재 불가·불필요 | 독립도시 3개 이상일 때만 새 구현 |
| 단일 P1 candidate | 정의는 가능, 데이터는 불가 | Phase52 pagination 수정·완전 재수집·vintage gate |
| F42 shadow control | 조건부 가능 | peer F42 actual 필요; F42 예측은 절대 수정하지 않음 |
| 대형공사 LOO·미귀속 worst-case | 부분 가능 | 완전 event cohort와 mapping audit 먼저 필요 |
| automatic adoption gate | 새 코드 필요 | decision.json + verifier required assertions |

# metric 구현 계약

새 validation predictions는 최소 다음 grain을 가져야 한다.

```text
one row = evaluation_city + target_year + division_code(41 primary; 42 shadow)
```

필수 열은 다음과 같다.

- `assigned_role`, `actual_opened_after_preregistration`
- `actual_south_share`
- `baseline_strict_frozen_share`, `baseline_strict_frozen_ae_pp`
- `baseline_holdout_local_pseudo_share`, `baseline_holdout_local_pseudo_ae_pp`
- `candidate_id=P1_tminus1_permit_floor_area`
- `candidate_south_share`, `candidate_ae_pp`
- `delta_vs_strict_pp`, `delta_vs_local_pseudo_pp`
- `new_over_10pp`, `new_over_20pp`, `worsen_over_2pp`
- `record_attribution_rate`, `floor_area_attribution_rate`
- `unattributed_all_south_ae_pp`, `unattributed_all_north_ae_pp`
- `top1_share`, `top5_share`, `leave_top1_out_candidate_ae_pp`
- `source_vintage_status`, `wired_to_final_cube=false`

summary MAE를 먼저 만들고 cell 행을 나중에 복원하는 방식은 금지한다. 모든 gate는 cell-level predictions에서 재계산돼야 한다.

# 단일 후보와 F42 구현상 수정할 점

- `P1`은 calendar `permit_date.year == t-1`과 `total_floor_area > 0`을 사전 고정해야 한다. 현재 Phase285의 cumulative 2021~2023·2020~2023 화면은 confirmation 코드에서 제거하거나 exploratory sealed output으로 분리한다.
- current snapshot의 `total_floor_area`가 이후 변경을 반영했을 수 있으므로, historical vintage가 없으면 `strict_asof=false`를 강제하고 independent temporal holdout으로 세지 않는다.
- F42를 negative control로 계산할 수는 있지만 building activity와 경제적으로 무관한 strict null이 아니다. 코드상 역할은 `shadow_spillover_control`이어야 한다.
- F41 candidate가 F42 prediction을 덮어쓰거나 F41+F42 city total을 재배분하는 로직은 없어야 한다. evaluation-only phase는 최종 큐브 코드를 import하거나 수정하지 않는 편이 안전하다.

# 중단 gate의 구현 가능성과 누락

방법론 메모의 중단 gate는 모두 코드화할 수 있지만 현재 verifier에는 하나도 구현되지 않았다. 새 verifier는 최소 아래를 hard fail로 검사해야 한다.

1. preregistration hash가 실행 manifest와 일치하지 않음
2. primary candidate가 정확히 1개가 아님
3. holdout actual open timestamp가 preregistration timestamp보다 빠름
4. discovery city-year가 metrics에 포함됨
5. Phase52 법정동별 `received_rows != total_count`
6. source vintage가 strict holdout 요건을 충족하지 않는데 external/strict label 사용
7. weighted 수행지 귀속률 <95% 또는 unknown
8. 미귀속 양극단에서 candidate 우위 반전
9. top-1 LOO에서 candidate 우위 반전
10. candidate AE >= strict baseline AE
11. 어느 city-year든 strict baseline보다 2%p 초과 악화
12. 신규 20%p 초과 셀 발생
13. F42 prediction 또는 최종 cube artifact 변경
14. share 합 오차, 음수·비유한값·중복 발생
15. input/output hash 또는 row/column contract 불일치

holdout이 1개뿐인 경우 10~15를 통과해도 `decision=limited_candidate_max`를 강제해야 한다. 독립 actual이 0개면 모델을 실행하지 않고 `decision=data_unavailable`이어야 한다.

# methodology_auditor에 대한 구체적 반박

## 반박 1 — Phase285 수치를 안전성 근거로 사용할 수 없음

메모는 Phase285의 winner's curse를 정확히 지적했지만, Phase52 under-pagination을 발견하지 못했다. 따라서 “top-1을 빼도 Phase279보다 낮다”는 문장은 대형공사 민감도만 다룰 뿐, 모집단의 68%가 빠진 수집 편향을 해결하지 못한다. 이 수치는 완전 재수집 전 폐기해야 한다.

## 반박 2 — frozen Phase279는 현 artifact로 재사용 불가

“discovery 도시만으로 학습·동결한 Phase279 함수/계수”는 현재 저장된 Phase279 결과가 제공하지 않는 새 baseline이다. 함수가 있다는 사실과 학습된 계수가 frozen artifact로 존재한다는 사실은 다르다. 새 phase에서 계수를 명시적으로 fit·serialize·hash해야 한다.

## 반박 3 — city cluster bootstrap은 현재 실행계획이 아님

재표집 단위 제안은 맞지만 usable holdout city가 0개다. 지금 bootstrap 코드를 작성·실행하는 것은 진척으로 보일 뿐 통계적 의미가 없다. data gate가 독립도시 3개 이상을 확보했을 때만 활성화하고, 그 전에는 not estimable을 자동 판정해야 한다.

## 반박 4 — “후보 하나만 동결”보다 먼저 수집정의가 동결돼야 함

P1 이름만 고정해도 API page completeness, 변경허가 PK, 0면적, 취소·말소, 대지위치, `totArea` 의미, calendar cutoff가 바뀌면 실제 후보가 달라진다. 사전등록은 변수명뿐 아니라 ingestion contract와 hash까지 포함해야 한다.

## 반박 5 — F42를 strict negative control로 해석하면 안 됨

F42는 건물설비·전기·통신·마감 등 동일 건축현장 activity를 포함한다. 코드상 동일 signal을 그림자 계산하는 것은 가능하지만, 기대효과 0의 placebo가 아니라 F41 신호의 자동확장을 막는 spillover control이다. F42에서 상관이 나오면 F41 후보가 무효라는 식의 gate는 구현해서는 안 된다.

# 즉시 중단할 조건

- Phase52 pagination 결함을 고치지 않은 23,276행 파일로 P1 confirmation 또는 비교도시 validation을 실행한다.
- `received_rows == total_count`를 verifier가 강제하지 않은 새 ingestion을 승인한다.
- Phase279 output에 beta가 없는데도 “frozen Phase279”라고 부르며 holdout-local 재학습값을 strict baseline으로 사용한다.
- exact F41 actual 0개인 provisional 도시를 holdout으로 간주해 빈 셀·proxy를 actual로 대체한다.
- 포항 2024 또는 incomplete Phase52 수치로 candidate·window·대형공사 rule을 다시 선택한다.
- independent city가 0~2개인데 cluster bootstrap CI나 유의성을 보고한다.
- historical vintage가 없는데 current snapshot을 strict pseudo-holdout으로 분류한다.
- F42를 건축활동과 무관한 null control로 가정하거나 candidate prediction으로 덮어쓴다.

# 추천 구현 순서

1. **Phase52 수집기부터 수정·검증한다.** 응답 body의 실제 `numOfRows`로 page 수를 계산하고 모든 법정동에서 `received_rows == total_count`를 강제한다. raw cache key와 재수집 시각·응답 page metadata를 manifest에 남긴다.
2. **data gate만 실행한다.** 비교도시 exact actual·경계·KSIC·vintage를 outcome-blind하게 확인하고 usable holdout이 0이면 validation runner를 실행하지 않는다.
3. **그 다음에 evaluation-only Phase286을 만든다.** frozen Phase279 coefficient artifact, P1 하나, cell predictions, hard decision gate, `wired_to_final_cube:false`를 구현하고 holdout actual을 한 번만 연다.

# 최종 판정

- 방법론 원칙: **대체로 승인**
- 현 코드에 바로 적용 가능: **아니오**
- 가장 큰 blocker: **Phase52 under-pagination으로 인한 비완전·차등 수집**
- 그다음 blocker: **동일 정의 holdout actual 0개 및 frozen Phase279 coefficient artifact 부재**
- 현 단계에서 허용할 작업: 수집기 수정, source/data gate, preregistration·skeleton
- 현 단계에서 금지할 작업: 성능평가, bootstrap CI, 채택판정, 최종 큐브 연결
