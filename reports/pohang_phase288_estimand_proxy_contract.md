# 포항 Phase288 Estimand·Proxy Contract

상태: `FROZEN_BEFORE_SOL_ROUTE_LOCK`
기준일: 2026-08-11
적용 범위: F41 Route A, F37 Route B, baseline Route C의 모든 runner·CSV·JSON·보고서·sidecar

## 1. 계약 목적

이 계약은 목표 매출과 공식 활동자료를 같은 관측치로 오인하지 않도록 경제개념, 공간기준, 시간기준, 산업범위와 허용 역할을 분리한다. 독립 target actual은 영구적으로 0행이며 Phase288은 target accuracy를 평가하지 않는다.

## 2. Estimand 비교표

| 항목 | Target | F41 후보 | F37 후보 | Baseline |
| --- | --- | --- | --- | --- |
| 경제개념 | 사업체의 연간 매출 | 공사 수행지의 건축·건설 행정·물리·금액 활동 | 하수 발생·서비스·시설 처리 활동 | 기존 Denton/indicator 및 Phase279 진단축 |
| 공간기준 | 사업체 소재 일반구 | 공사 수행지 | 발생지·서비스권역 또는 처리시설 | 기존 운영 정의 |
| 시간기준 | 연간 매출 인식기간 | 허가·실착공·사용승인·계약·당해 기성·지급 | 연간 유입·처리·방류·처리인구 | 기존 산출기간 |
| 산업범위 | KSIC 중분류 | F41 일부 또는 관련 건축활동; F42·토목·원하도급 분리 필요 | F37 관련 물리활동; 운영 사업체 산업·청구 bridge 필요 | 변경 금지 |
| 관측 직접성 | target actual일 때만 직접 | 활동 actual 또는 관련 proxy | 활동 actual 또는 관련 proxy | 운영 baseline |
| Phase288 허용 역할 | 정의·과거 discovery 경계 | hard gate 통과 시 shadow evidence | 공식 공간귀속 통과 시 shadow evidence | 숫자 유지·metadata 부착 |
| 금지 해석 | 미공개 값을 추정해 actual로 대체 | 수행지 activity를 사업체 소재지 매출로 동일시 | 시설주소·서비스권역 activity를 운영사업체 매출로 동일시 | baseline 근접도를 후보 선택 기준으로 사용 |

## 3. 공통 bridge diagram

```text
official source
  -> physical or administrative activity
  -> spatial attribution
  -> industry-scope mapping
  -> annual two-part activity composition
  -> optional shadow evidence metadata
  -> explicit gap from establishment-location annual sales target
```

각 화살표는 독립적으로 판정한다. 앞 단계의 PASS가 뒤 단계의 PASS를 자동으로 뜻하지 않는다.

| Bridge | 필요한 증거 | 실패 시 상태 |
| --- | --- | --- |
| source → activity | 공식 정의, reference period, release/revision, raw 원문, stable key | `data_collection_feasibility_only` 또는 source 제외 |
| activity → spatial attribution | 수행지 좌표·공식 구 코드 또는 versioned service polygon/fraction | `blocked_by_missing_spatial_attribution` |
| spatial attribution → industry mapping | 유효시점 KSIC, F41/F42, 건축/토목, 운영사업체 role | `route_rejected_by_construct_mismatch` 또는 진단 전용 |
| event/stock → annual flow | event semantics, 계약·기성·변경·취소·기간 | flow share 미산출 |
| activity composition → target | 사업체/local-unit 소재지와 회계상 매출의 공식 bridge | target-sales proxy 승격 금지 |

## 4. F41 Route A 계약

### 4.1 측정 가능한 활동

- BuildingHUB는 허가·실착공·사용승인일과 연면적이 붙은 공사 수행지 건축행정 event를 측정한다.
- 조달계약은 공공공사 계약 register를 측정한다. 계약총액은 당해 기성이 아니다.
- 포항시 지급 register는 포항시 발주 공사의 지급 event를 측정한다. 전체 민간·공공 건설 모집단이 아니다.
- 전국 건설수주는 상위지역의 수주 흐름이다. 남·북구 activity share가 아니다.

### 4.2 빠진 bridge

- 공사지 기준 당해 직접시공 기성
- 건축/토목, 민간/공공, 신축/수선의 모집단 coverage
- 원도급·하도급·공동도급 역할과 중복제거
- 시공자 stable ID, 유효시점 KSIC F41/F42, 사업체/local-unit 소재지
- 계약·변경·기성·준공·취소를 잇는 stable project/version key
- 공사 수행지 activity와 사업체 소재지 회계상 매출의 공식 연결
- historical release/revision archive와 유효시점 경계

### 4.3 허용 표현

BuildingHUB 기반 수치는 생성되더라도 `current_snapshot_retrospective_reconstruction`인 `building-permit-site administrative activity`다. 같은 raw family의 허가·착공·사용승인 series는 `within_source_method` 진단이며 독립 proxy 세 개가 아니다.

### 4.4 중단조건

당해 기성 source, 산업·계약역할 mapping, version ledger, 수행지→사업체 bridge 중 하나라도 필수인 분석에서 빠지면 F41 target-sales numeric mapping을 만들지 않는다.

## 5. F37 Route B 계약

### 5.1 측정 가능한 활동

- 한국환경공단 연간 파일은 시설별 물리적 유입·처리·방류와 운영 특성을 측정한다.
- 하수도정보시스템 GIS는 current 처리구역·시설 layer의 존재를 보여주지만 공개 재현 가능한 포항 versioned package가 확보되지 않았다.
- 포항시 시설 페이지는 시설 위치·용량·사업기간·수혜인구 summary다.

### 5.2 빠진 bridge

- 시설별 공식 처리구역 polygon 또는 시설×남·북구 service fraction
- 발생지별 관로·유량계 귀속과 역외·경계횡단 유입
- 시설 신설·폐지·분기·통합·처리구역 변경 crosswalk
- 운영 사업체/local-unit, KSIC F37, 청구·매출의 공식 연결

### 5.3 즉시 veto

다음은 공식 공간귀속을 대체하지 못한다.

- 시설주소 100% 단일귀속
- 시설용량 share
- 수혜인구 share
- 임의 인구·면적 가중
- 2015~2016 처리량을 방류량으로 이름 변경
- 사후 blend

현재 14개 canonical facility 모두 공식 남·북구 fraction이 없으므로 Route B numeric mapping은 `blocked_by_missing_spatial_attribution`이다.

## 6. Route C 계약

Route A와 B의 hard gate가 실패하면 기존 baseline 숫자를 그대로 유지한다. 허용되는 추가물은 source status, construct gap, spatial/vintage limitation, 실행가능·불가능 검증, evidence grade와 재개조건을 담은 sidecar뿐이다.

Route C sidecar에서 numeric shadow range가 근거 없이 생성돼서는 안 된다. 값이 존재하지 않으면 공란과 명시적 `NOT_ESTIMABLE` 상태를 유지한다.

## 7. 조성자료 계약

한 산업·연도·method family의 남구·북구 share는 한 개의 2-part composition이다.

```text
share_nam + share_buk = 1
z = log(share_nam / share_buk)
ilr = z / sqrt(2)
d_A = abs(z_1 - z_2) / sqrt(2)
```

구 행 두 개를 독립 표본 두 개로 세지 않는다. 두 값이 모두 0이면 composition은 `NA`다. one-sided zero는 zero provenance를 보존하고, 공식 최소 보고단위가 없는 상태에서는 임의 epsilon으로 finite 결과를 만들지 않는다.

## 8. Evidence와 accuracy 분리

다음은 evidence 또는 software·회계 진단일 수 있지만 target accuracy가 아니다.

- raw-row completeness와 PK 무결성
- share 합 1
- same-source method 간 방향 일치
- 상위축 additivity
- spatial permutation 결과
- synthetic recovery PASS
- scenario min·median·max·IQR
- evidence score와 grade

모든 최종 산출물은 `independent_actual_rows=0`, `accuracy_metric_rows=0`, `confidence_is_accuracy=false`를 유지해야 한다.

## 9. 불변식

```text
Phase279_modified=false
final_cube_modified=false
target_pseudo_actual_created=false
current_snapshot_label_preserved=true
same_source_counted_as_independent=false
two_gu_counted_as_two_independent_samples=false
address_shortcut_used=false
post_hoc_best_scenario_selected=false
```

하나라도 위반하면 runner와 verifier는 fail-closed로 종료한다.
