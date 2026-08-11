# 포항 Phase288 F41 Proxy Triangulation 감사

판정일: 2026-08-11
Route: `A — F41 construction activity`
자료 해석: `current_snapshot_retrospective_reconstruction`
현재 상한: `data_collection_feasibility_only`
target-sales numeric mapping: `미생성`

## 1. 검토 목적

F41 Route A는 허가·실착공·사용승인·계약·기성 등 공식 건설활동 source가 남구·북구의 공사 수행지 activity를 어느 범위까지 재현하는지 감사한다. 이 활동은 사업체 소재 일반구의 연간 매출 target과 다른 estimand이며, 독립 target actual을 사용한 평가는 수행하지 않는다.

## 2. BuildingHUB 완전수집본 재감사

Phase287 manifest의 법정동 collection page 862개를 다시 열어 raw item을 직접 파싱했다.

| 항목 | 직접 재계산 | 판정 |
| --- | ---: | --- |
| legal-dong partitions | 257 | frozen current universe |
| legal-dong collection pages | 862 | 연속 page manifest |
| raw rows | 73,008 | current retrieval raw-row completeness |
| observed unique PK | 73,008 | 관측 PK 중복 없음 |
| 남구 rows | 42,910 | query sigungu code 기준 |
| 북구 rows | 30,098 | query sigungu code 기준 |
| cross-partition duplicate PK | 0 | 관측 PK-set 무결성 |
| `totArea` nonempty | 73,008 | 0 포함 |
| `totArea` positive | 64,950 | 물량값 존재 |
| `totArea` zero | 8,058 | zero provenance 필요 |
| `totArea` missing | 0 | API universe 내 |

위 결과는 동결한 current API universe의 수집·관측 PK 무결성이다. F41 경제활동 전체 coverage, official entity cardinality, historical completeness 또는 target 적합성의 PASS가 아니다.

## 3. Event field availability

같은 73,008 raw item에서 event·분류 field의 비결측을 직접 계산했다.

| field | 의미 | nonempty | empty | 사용 제한 |
| --- | --- | ---: | ---: | --- |
| `archPmsDay` | 허가일 | 72,907 | 101 | 현재 snapshot에 남은 과거 행정일 |
| `realStcnsDay` | 실착공일 | 36,418 | 36,590 | 미착공·미신고·결측을 구분할 status 없음 |
| `useAprDay` | 사용승인일 | 35,092 | 37,916 | 미완료·미승인·결측 구분 불가 |
| `crtnDay` | 응답 record 생성일 계열 | 73,008 | 0 | official release/revision timestamp로 승격 금지 |
| `totArea` | 총 연면적 | 73,008 | 0 | 금액·기성·F41 생산량이 아님 |
| `archGbCd/Nm` | 건축 구분 | 42,750~42,751 | 30,257~30,258 | F41/F42 또는 건축/토목 계약분류가 아님 |
| `mainPurpsCd/Nm` | 주용도 | 42,740 | 30,268 | contractor KSIC가 아님 |
| `platPlc` | 대지 위치 문자열 | 73,008 | 0 | 수행지 단서이며 사업체 주소가 아님 |
| `sigunguCd/bjdongCd` | 조회 공간코드 | 73,008 | 0 | current code partition, historical boundary 제한 |
| `mgmPmsrgstPk` | 관측 관리 PK | 73,008 | 0 | official project/version cardinality 미확정 |

raw schema 42개 field에는 명시적인 취소상태, 변경 전후 version, 원 event revision ID, 계약·기성·준공금액, 시공자 KSIC, 원·하도급 역할이 없다. 따라서 취소·변경·장기공사 flow를 완전하게 재구성할 수 없다.

## 4. Event semantics

| Event/source | 측정하는 것 | 측정하지 않는 것 |
| --- | --- | --- |
| 허가 | 건축행정상 허가 event와 신고 면적 | 실제 공사진행·당해 생산·기성 |
| 실착공 | 착공신고 날짜가 존재하는 event | 신고되지 않은 실제 진척·금액 |
| 사용승인 | 행정상 사용승인 event | 시공자의 연도별 매출·하도급 생산 |
| 계약 | 공공계약 체결·변경 register | 민간공사·당해 기성·완료 production |
| 지급 | 일부 공공공사의 지급 event | 전체 F41 모집단·회계상 매출 |
| 당해 기성 | 개념상 수행지 연간 생산에 가장 가까운 flow | 현재 포항 구별 공식 source로 미확보 |

허가·실착공·사용승인 면적을 합산하면 같은 사업의 여러 단계를 이중계상할 수 있다. 각 event는 별도 method sensitivity로만 다루고, 하나의 numerator로 섞지 않는다.

## 5. Source-family와 독립성

| 후보 | upstream lineage | independent family 판정 |
| --- | --- | --- |
| 허가연면적 | BuildingHUB permit register | 동일 family |
| 실착공연면적 | BuildingHUB permit register | 동일 family |
| 사용승인연면적 | BuildingHUB permit register | 동일 family |
| 허가건수 | BuildingHUB permit register | 동일 family |
| 나라장터 계약 | public procurement contract register | 별도 family 가능, 수행지 hard gate FAIL |
| 포항시 지급 | municipal payment register | 별도 family 가능, structured 수행지·coverage hard gate FAIL |

현재 남·북구 share로 공통 mapping 가능한 것은 BuildingHUB 한 family뿐이다. 따라서 `independent proxy >= 2`는 충족되지 않는다. 같은 family의 event series 일치는 `WITHIN_SOURCE_METHOD_DIAGNOSTIC`으로만 표기한다.

## 6. Target bridge gap

```text
BuildingHUB permit-site event
  -> building project stage and gross floor area
  -> worksite current legal-dong code
  -> Nam-gu/Buk-gu worksite activity composition
  -> [missing] F41/F42 and building/civil scope
  -> [missing] contractor role and annual earned amount
  -> [missing] contractor establishment/local-unit geography
  -> establishment-location annual sales target
```

누락된 세 bridge가 공식 자료로 채워지지 않으면 수행지 activity composition을 target-sales proxy로 승격하지 않는다.

## 7. Spatial·temporal limitation

- `sigunguCd`와 `bjdongCd`는 API가 반환한 수행지 code다. target의 사업체 소재 일반구가 아니다.
- 257개 partition universe는 current retrieval에 동결됐지만 과거 연도별 법정동 효력기간은 불완전하다.
- raw item에는 좌표가 없으므로 event-date historical parcel PIP를 독립 재검증하지 못한다.
- 과거 event date가 현재 응답에 존재해도 당시 공개 가능했던 historical vintage가 아니다.
- `crtnDay`는 release/revision archive 전체를 제공하지 않는다.

모든 BuildingHUB 기반 산출물은 `current_snapshot_retrospective_reconstruction` label을 보존해야 한다.

## 8. 현재 실행가능한 V1~V9 범위

| Validation | 상태 | 허용 해석 |
| --- | --- | --- |
| V1 completeness | `EXECUTABLE_API_UNIVERSE_ONLY` | raw/page/PK/schema/field completeness |
| V2 construct | `EXECUTABLE_DOCUMENTARY` | 관련 건축 activity proxy, target과의 gap |
| V3 convergence | `WITHIN_SOURCE_METHOD_DIAGNOSTIC` | 같은 family event timing 차이 |
| V4 industry control | `NOT_EXECUTABLE_NO_F41_F42_MAPPING` | spatial shuffle만 pipeline diagnostic 가능 |
| V5 higher level | `INTERNAL_ADDITIVITY_ONLY` 또는 semantic | 구 합계·전국 수주가 구 target 근거는 아님 |
| V6 event | `NOT_EXECUTABLE_NO_LOCKED_INDEPENDENT_EVENT_REGISTRY` | raw에서 대형 row를 event로 역선택 금지 |
| V7 spatial falsification | `PIPELINE_DIAGNOSTIC_ONLY` | historical geometry·독립 criterion 없음 |
| V8 temporal placebo | `NOT_EXECUTABLE_NO_INDEPENDENT_CRITERION` | t+1 series 생성만으로 PASS 금지 |
| V9 synthetic recovery | `EXECUTABLE_SOFTWARE_ONLY` | mapping·lag·zero·closure 코드 exact test |

미실행 상태를 0점이나 PASS로 치환하지 않는다.

## 9. Scenario 충돌과 잠금 필요

Round 0에서 제안된 S4는 `permit-count`와 `contract/performance` 두 정의가 충돌했다. Sol route lock 전에는 어느 것도 선택하지 않는다.

공통 잠금 원칙은 다음과 같다.

- S0는 보호 baseline 비교축이며 proxy envelope에 포함하지 않는다.
- 허가·착공·사용승인·건수는 모두 BuildingHUB 한 family다.
- 계약·기성 slot이 수행지 hard gate를 실패하면 다른 결과가 좋아 보이는 후보로 교체하지 않는다.
- named scenario는 최대 5개다.
- lag·window·대형사업·missingness 처리는 scenario가 아니라 sensitivity configuration이다.
- target actual 또는 baseline과의 근접도로 scenario를 선택하지 않는다.

## 10. Large-project·missingness 진단 제한

- 관측 `mgmPmsrgstPk`는 API 행 PK이며 official stable project/version entity로 확정되지 않았다.
- top-1/top-3 제거와 winsorization은 `totArea` row sensitivity로만 가능하며 공사금액 또는 경제성과 해석하지 않는다.
- project-duration spreading은 official start/end/interruption/version lineage가 없으므로 실행하지 않는다.
- 관측되지 않은 토목·민간·하도급 activity mass의 크기나 상한이 없어 missing-mass endpoint를 임의 50:50·인구·면적으로 채우지 않는다.
- current snapshot revision uncertainty와 target bridge uncertainty는 numeric envelope 밖의 `OPEN_STRUCTURAL_UNCERTAINTY`다.

## 11. 재개조건

F41 activity 연구를 확장하려면 하나의 공식 lineage에서 최소 다음을 확보해야 한다.

1. 공사지와 reference year가 있는 당해 직접시공 기성
2. stable project/contract/version과 취소·변경·정정
3. 건축/토목·민간/공공·신축/수선 coverage
4. contractor KSIC F41/F42와 원·하도급·공동도급 역할
5. 수행지 좌표·유효시점 경계
6. 사업체/local-unit 소재지와 회계상 매출 bridge
7. historical release/revision metadata

## 12. 현재 판정

```text
route=F41
buildinghub_raw_rows=73008
buildinghub_source_families=1
independent_spatially_usable_proxy_families=1
target_bridge_complete=false
historical_vintage=false
numeric_target_mapping_created=false
performance_metric_created=false
current_status=data_collection_feasibility_only
```

현재 허용되는 결과는 source registry, event-field availability, schema·coverage·construct gap과 재개조건이다. Sol이 별도 route와 검증 행동을 승인하기 전에는 scenario share나 evidence confidence를 산출하지 않는다.
