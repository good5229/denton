# 포항 Phase288 F37 공간귀속 Feasibility

판정일: 2026-08-11
Route: `B — F37 wastewater activity`
현재 hard-gate 상태: `FAIL_ROUTE_B_HARD_GATE`
bounded 상태: `blocked_by_missing_spatial_attribution`
numeric 남·북구 mapping: `미생성`

## 1. 검토 목적

F37 Route B는 시설별 물리적 유입·처리·방류 활동을 남구·북구의 하수 발생·서비스권역 activity로 귀속할 수 있는지를 평가한다. 시설이 위치한 구는 하수가 발생한 구나 서비스권역과 동일하지 않으며, 서비스권역 activity도 운영 사업체 소재지 매출과 동일하지 않다.

## 2. 확보한 공식 활동자료

| 자료 | 확보 범위 | 직접 관측 | 사용할 수 있는 역할 |
| --- | --- | --- | --- |
| 한국환경공단 공공하수처리시설 | 2015~2024 annual files | 시설별 유입·처리·방류·용량·운영 속성 | 시설 activity history |
| Phase286 정규화 | 포항 124 facility-year, canonical facility 14개 | 시설명·연도 crosswalk와 원 필드 | 정의·coverage audit |
| 국가하수도정보시스템 GIS | 2026-08 current interactive service | 처리구역·시설 layer의 존재 | 공개 spatial package 탐색 근거 |
| 포항시 하수처리장 현황 | current undated web summary | 시설위치·용량·공사기간·수혜인구 | 시설 lineage 탐색 |
| 하수도통계 방법론 | annual 통계 정의 | 처리인구와 행정자료 편제 | semantic reference |

위 자료 중 어느 것도 시설별 남·북구 발생지 flow를 직접 제공하지 않는다.

## 3. Spatial hard gate

Goal은 다음 세 자료 중 하나를 최소 조건으로 요구한다.

1. 시설별 공식 처리구역 도형
2. 시설×남구·북구 공식 service fraction
3. 관로·유량계 기준 발생지 귀속표

현재 판정은 다음과 같다.

| Gate | 결과 | 관측 근거 | 처리 |
| --- | --- | --- | --- |
| 공식 service fraction | `FAIL` | canonical facility 14/14에서 남·북구 fraction 공란 | share 미생성 |
| 재현 가능한 처리구역 polygon | `FAIL` | 시설 ID·유효기간·라이선스가 결합된 포항 전역 export 미확보 | overlay 미실행 |
| 발생지 관망·유량계 | `FAIL` | meter ID·위치·관로 edge·상하류·구별 분할 없음 | network tracing 불가 |
| 역외·경계횡단 유입 | `FAIL` | 연계처리량의 원 발생지와 반입/관로 구분 없음 | 남·북구·역외 분리 불가 |
| 시설 통폐합·처리구역 변경 | `FAIL` | official valid-from/to와 승계·분기·통합 crosswalk 없음 | historical mapping 불가 |

공식 공간귀속을 확보하지 못했으므로 `GO_WITH_LIMITATION`도 성립하지 않는다.

## 4. 공간개념 분리

```text
sewage origin / service area
  -> sewer network and cross-boundary transfer
  -> treatment facility physical flow
  -> facility operator / local unit
  -> KSIC F37 billing and annual sales
```

- 시설주소는 처리시설 point다.
- 처리구역은 하수 발생·수집의 service geography다.
- 관로와 역외반입은 발생지와 처리시설 사이의 흐름을 바꾼다.
- 처리시설 activity를 운영 사업체의 소재지·청구·매출로 연결하려면 별도 operator/local-unit bridge가 필요하다.

따라서 공식 service area를 향후 확보하더라도 바로 target-sales proxy가 되는 것은 아니다.

## 5. 금지된 shortcut

다음 대체규칙은 모두 `address_shortcut_used=true` 또는 동등한 hard failure로 처리한다.

- 시설주소가 속한 구에 activity 100% 귀속
- 시설용량 비중으로 실제 유량 배분
- 수혜인구 비중으로 시설 flow 배분
- 남·북구 인구 또는 면적을 임의 가중
- current 처리구역을 모든 과거연도에 적용
- 시설명 출현·소멸만으로 통폐합 추정
- 2015~2016 `처리량`을 명시적 `방류량`으로 이름 변경
- 실패한 fraction을 사후 평균·blend로 대체

## 6. 연도·필드 semantic 제한

- 2015~2016 원자료의 `처리량`은 이후 연도의 명시적 `방류량`과 같은 이름으로 강제 통일하지 않는다.
- 일부 연도 원 열에서 유량단위가 명확하지 않으면 unit을 추정하지 않고 limitation으로 보존한다.
- annual reference file은 연도별 활동자료지만, 시설·처리구역·관망의 historical spatial vintage를 자동으로 제공하지 않는다.
- current 시설 페이지와 interactive GIS를 과거 as-of 원본으로 부르지 않는다.

## 7. Attribution 품질지표 상태

| 지표 | 현재 값/상태 | 해석 |
| --- | --- | --- |
| canonical facilities | 14 | 정규화된 시설 universe |
| official fraction available | 0/14 | 공간귀속 hard gate FAIL |
| candidate share rows | 0 | fail-closed |
| facility-location shortcut rows | 0 | 금지규칙 유지 |
| district attribution rate | `NOT_ESTIMABLE` | 0%로 대체하지 않음 |
| unassigned rate | `NOT_ESTIMABLE` | 공식 denominator 부재 |
| multiassignment rate | `NOT_ESTIMABLE` | polygon/network 부재 |
| boundary ambiguity rate | `NOT_ESTIMABLE` | versioned geometry 부재 |
| vintage mismatch rate | `NOT_ESTIMABLE` | historical lineage 부재 |

## 8. No-actual validation 실행가능성

| Validation | 상태 | 이유 |
| --- | --- | --- |
| V1 source-file completeness | 부분 가능 | K-eco annual file·facility-year audit 가능 |
| V2 construct audit | 가능 | 시설 activity와 service/target 차이 문서화 |
| V3 flow proxy convergence | `NOT_EXECUTABLE_FOR_GU` | 구별 fraction 없음 |
| V4 facility-address control | `PIPELINE_DIAGNOSTIC_ONLY` | 정상 mapping 자체가 없음 |
| V5 higher-level aggregate | semantic only | 시 전체 합은 구 share evidence가 아님 |
| V6 facility event | `NOT_EXECUTABLE` | versioned independent event registry 없음 |
| V7 spatial falsification | `NOT_EXECUTABLE` | 정상 polygon·network mapping 없음 |
| V8 temporal placebo | `NOT_EXECUTABLE_FOR_GU` | 구별 historical series 없음 |
| V9 synthetic recovery | 코드 구현 시 가능 | 실제 포항 evidence로 점수화 금지 |

실행불가 검사를 0점 결과나 PASS로 바꾸지 않는다.

## 9. 재개조건

Route B numeric mapping은 하나의 공식·versioned spatial package가 다음을 함께 제공할 때만 재개한다.

1. `facility_id`, `valid_from`, `valid_to`가 있는 처리구역 polygon
2. 시설×남구·북구 공식 service fraction 또는 발생지별 연간 유량계
3. 역외·경계횡단 유입 구분
4. 시설 신설·폐지·분기·통합·처리구역 변경 crosswalk
5. 공개 재현 가능한 export와 이용조건

operator/local-unit·KSIC F37·청구/매출 bridge가 없으면 위 spatial package를 확보한 뒤에도 결과는 service-area activity shadow에 한정한다.

## 10. 최종 판정

```text
route=F37
official_activity_source=true
official_service_fraction=false
reproducible_service_polygon=false
origin_flow_mapping=false
facility_lineage_complete=false
address_shortcut_used=false
numeric_mapping_created=false
bounded_end_state=blocked_by_missing_spatial_attribution
```

Route B는 현 증거에서 종료한다. 추가 검색이 같은 current GIS·시설주소·용량·인구 shortcut만 반복한다면 evidence loop를 재개하지 않는다.
