# 포항 Phase288 Uncertainty·Sensitivity 결과

선택 경로: `Route C — Baseline uncertainty metadata`
승인 행동: `VALIDATION_ONLY`
numeric scenario: `0개`
production sensitivity configuration: `0개`
상태: `METADATA_ONLY / OPEN_STRUCTURAL_UNCERTAINTY`

## 1. 결과 해석

Route C는 F41·F37 numeric proxy를 만들지 않고 기존 baseline을 값 비열람·hash-only reference로 보존한다. 따라서 scenario median·min·max·IQR, baseline gap, Aitchison distance, source-removal 범위 또는 확률구간을 산출하지 않는다.

범위가 0이라는 뜻이 아니다. 숫자로 표현할 근거가 없는 structural uncertainty를 공란이나 `NOT_ESTIMABLE` 상태로 보존한다.

## 2. 동결 scenario slot

| slot | 정의 | 실행상태 | 값 생성 |
| --- | --- | --- | --- |
| S0 | 보호 baseline reference | `REFERENCE_ONLY_NO_VALUE_READ_NO_ROW_EMISSION` | 없음 |
| S1 | BuildingHUB 허가일×연면적 | `NOT_EXECUTABLE_ROUTE_NOT_SELECTED` | 없음 |
| S2 | BuildingHUB 실착공일×연면적 | `NOT_EXECUTABLE_ROUTE_NOT_SELECTED` | 없음 |
| S3 | BuildingHUB 사용승인일×연면적 | `NOT_EXECUTABLE_ROUTE_NOT_SELECTED` | 없음 |
| S4 | 수행지×기준연도×F41 시공자별 공식 당해 직접시공 기성 | `NA_GATE_FAILED_AND_ROUTE_NOT_SELECTED` | 없음 |

S4는 허가건수·계약총액·기성/검수 blend로 대체하지 않는다. 비어 있는 slot은 값 0이나 변화 없음이 아니라 필수 source 부재를 뜻한다.

## 3. Production sensitivity budget

```text
named_slots=5
active_numeric_scenarios=0
production_local_sensitivity_configurations=0
production_global_sensitivity_configurations=0
production_source_removal_runs=0
baseline_to_scenario_gap_rows=0
metadata_validation_runs=1
V9_fail_closed_fixture_runs=1
```

metadata 검증과 V9 synthetic fixture는 empirical sensitivity run이나 독립 evidence로 세지 않는다.

## 4. 해소되지 않은 입력 불확실성

| 불확실성 | F41 | F37 | numeric envelope 포함 여부 |
| --- | --- | --- | --- |
| 현실 모집단 coverage | 토목·민간·수선·원하도급·기성 누락 규모 미상 | 발생지·역외유입·운영사업체 coverage 미상 | 제외 — 상한 없음 |
| 취소·변경·정정 | stable version/effective ledger 없음 | 시설 통폐합·처리구역 변경 lineage 없음 | 제외 |
| 공간귀속 | event-date 경계와 수행지→사업체 bridge 없음 | service fraction·polygon·유량계 없음 | 제외 |
| 산업 mapping | F41/F42·건축/토목·시공자 KSIC 부족 | 시설 activity→F37 사업체·청구 bridge 없음 | 제외 |
| historical vintage | current snapshot retrospective reconstruction | annual activity와 current GIS의 spatial vintage 불일치 | 제외 |
| source independence | BuildingHUB 한 usable family | K-eco 한 activity family, spatial mapping 없음 | 제외 |

이 항목은 `OPEN_STRUCTURAL_UNCERTAINTY_NOT_IN_ENVELOPE`다. 관측 scenario spread가 없다고 불확실성이 작아지는 것은 아니다.

## 5. 모형·가정 sensitivity 미실행 사유

### 건수 vs 면적 vs 금액

Route C는 proxy numerator를 사용하지 않는다. 허가건수·면적·계약금액·기성 중 결과가 좋아 보이는 항목을 선택하지 않는다.

### 허가 vs 착공 vs 사용승인

세 series는 같은 BuildingHUB raw family다. 서로 다른 event timing을 보여줄 수 있으나 독립 source가 아니며, Route A의 공간 hard gate 실패로 production share를 만들지 않는다.

### Lag·window

`event_to_activity_delay`와 `criterion_proxy_offset`을 구분해야 하지만 독립 criterion과 historical vintage가 없어 production lag grid를 실행하지 않는다. `t+1`은 정상 lag 후보로 바꾸지 않는다.

### 대형사업

관측 PK는 official stable project/version entity로 확정되지 않았고 당해 기성금액도 없다. top-1·top-3 제거, winsorization, duration spreading은 production에서 실행하지 않는다.

### Missingness

미관측 activity mass 또는 공식 상한이 없어 50:50·인구·면적·관측평균 endpoint를 만들지 않는다.

### Source removal

numeric source family가 0개이므로 leave-one-source-out 결과를 만들지 않는다. metadata row 제거는 evidence robustness가 아니다.

## 6. 조성자료 uncertainty

production composition 행은 0개이므로 epsilon을 적용하지 않는다.

- 빈 numeric table은 `(0,0)` activity가 아니다.
- 남·북구를 50:50으로 채우지 않는다.
- 공식 최소 보고단위가 없으면 epsilon을 만들지 않는다.
- V9 fixture에서만 양쪽 0 `NA`, one-sided boundary, 공식 `q_m` 기반 `{q/4,q/2,q}` 규칙을 시험한다.
- fixture 결과를 포항 empirical uncertainty로 해석하지 않는다.

## 7. Same-source disagreement의 위치

BuildingHUB 허가·실착공·사용승인·건수는 `BUILDINGHUB_ARCHPMS_CURRENT` 한 family다. K-eco 유입·처리·방류도 `KECO_PUBLIC_SEWER_FACILITY_ANNUAL` 한 family다.

Route C에서는 `n_numeric_proxy_families=0`, `n_independent_numeric_proxies=0`이다. same-family spread, source-pair disagreement, rank·direction agreement를 산출하지 않는다.

## 8. Current snapshot uncertainty

BuildingHUB의 과거 event date는 current response에 존재하는 날짜다. 다음을 알 수 없다.

- 당시 공개본에 같은 행·면적·상태가 있었는지
- 이후 취소·변경·정정이 어떻게 반영됐는지
- event 시점의 법정동·일반구 경계가 무엇인지
- 사라진 행과 PK 변경의 전체 lineage가 무엇인지

이 불확실성은 temporal placebo가 형식적으로 안정적이어도 제거되지 않는다. exact label `current_snapshot_retrospective_reconstruction`, `LIMITED_PK_SEMANTICS`, `LIMITED_EFFECTIVE_DATE`를 유지한다.

## 9. 허용되는 불확실성 metadata

각 source sidecar는 다음을 제공할 수 있다.

- reference period
- release/revision/retrieval date
- historical vintage status
- source family
- geography와 spatial gate
- construct role
- use decision
- raw path와 SHA
- limitation
- `NOT_ESTIMABLE_NO_INDEPENDENT_ACTUAL`
- `IDENTITY_REFERENCE_ONLY_NO_VALUE_READ`

baseline share, proxy median·min·max, interval 또는 confidence score는 제공하지 않는다.

## 10. 결론

Route C의 uncertainty 결과는 numeric range가 아니라 **어떤 불확실성이 관측 가능하지 않고 어떤 가정이 금지됐는지에 대한 재현 가능한 metadata**다. 가장 큰 불확실성은 수행지/서비스권역과 사업체 소재지 target의 construct·공간 bridge, historical vintage, 미관측 모집단 coverage이며 현재 자료로 수치화하지 않는다.

```text
scenario_rows=0
sensitivity_rows=0
baseline_gap_rows=0
confidence_interval_rows=0
open_structural_uncertainty=true
best_scenario_selected=false
```
