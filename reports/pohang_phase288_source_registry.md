# 포항 Phase288 공식 Source Registry

갱신일: 2026-08-11
권위 machine-readable ledger: `data/processed/phase288_source_ledger.csv`
ledger 행·열: `8 × 20`
신규 보존 raw: `12개`
target actual 포함 여부: `없음`

## 1. Registry 목적과 판정 규칙

이 문서는 F41과 F37 공식 source의 존재 여부뿐 아니라 source가 실제로 지지하는 주장, 공간귀속, reference period, vintage, 산업범위와 사용 제한을 고정한다. 공식기관 source라는 이유만으로 구별 target-sales proxy에 사용할 수 있는 것은 아니다.

판정은 다음 층을 분리한다.

1. 공식 source·원문 존재
2. reference period와 release/revision 식별
3. raw 보존과 SHA-256
4. 활동의 경제개념
5. 남·북구 공간귀속
6. F41/F37 산업범위
7. target과의 bridge
8. 허용 사용과 hard veto

## 2. F41 source 요약

| source_id | 공식기관·자료 | 관측 내용 | status | 허용 사용 | 주요 제한 |
| --- | --- | --- | --- | --- | --- |
| `F41_BUILDINGHUB_ARCHPMS` | 국토교통부 건축HUB 인허가 API | 수행지 parcel·법정동, 연면적, 허가·실착공·사용승인일 | `PASS_METADATA_ROUTE_LIMITED` | 건축 event shadow·schema/coverage 진단 | current snapshot, 기성·토목·산업·취소/변경 lineage 없음 |
| `F41_PPS_CONTRACT` | 조달청 나라장터 계약정보 | 공공공사 계약금액·기간·변경·삭제 | `PASS_METADATA_SPATIAL_FAIL` | 수행지 key 확보 가능성 audit | 발주기관·업체 주소는 수행지 아님, 민간 누락, 계약액은 당해 기성 아님 |
| `F41_POHANG_PAYMENT` | 포항시 공사대금지급 register | 공사명·계약부서·업체·지급유형·금액·일자 | `PASS_LIVE_REGISTER_ROUTE_LIMITED` | structured linkage feasibility | 시 발주만 포함, 제목은 공식 수행지 key 아님, historical lineage 없음 |
| `F41_KOSIS_ORDERS` | 국가통계 건설수주 방법론 | 공공/민간·건축/토목 수주 정의 | `PASS_HIGHER_LEVEL_ONLY` | semantic·상위축 benchmark | 전국 수주이며 남·북구 당해 기성·매출 아님 |

### F41 현 판정

공식 source는 존재하지만 단일 lineage에서 `공사지 × 연도 × 시공자 × 당해 기성 × 계약/version × 산업/역할`을 제공하는 source는 확보되지 않았다. 수행지 activity를 사업체 소재지 target으로 연결하는 공식 bridge도 없다. 따라서 F41은 현재 `data_collection_feasibility_only` 상한이며 target-sales numeric allocation에는 사용하지 않는다.

## 3. F37 source 요약

| source_id | 공식기관·자료 | 관측 내용 | status | 허용 사용 | 주요 제한 |
| --- | --- | --- | --- | --- | --- |
| `F37_KECO_FACILITY_YEAR` | 한국환경공단 공공하수처리시설 2015~2024 | 시설별 유입·처리·방류·용량·운영 속성 | `PASS_ACTIVITY_SPATIAL_FAIL` | 공식 service mapping 확보 후 activity history | 시설주소는 발생권역 아님, 구별 fraction·origin flow 없음 |
| `F37_HASUDO_GIS` | 국가하수도정보시스템 current GIS | 처리구역·시설 interactive layer | `FAIL_ROUTE_B_HARD_GATE` | 현 mapping에서 제외 | 포항 versioned export·라이선스·historical polygon·구 fraction 미확보 |
| `F37_POHANG_FACILITIES` | 포항시 하수처리장 현황 | 시설위치·용량·공사기간·수혜인구 | `PASS_SUMMARY_SPATIAL_FAIL` | facility-lineage 탐색 | undated current summary, 실제 flow·서비스권역·통폐합 이력 없음 |
| `F37_SEWER_STATS_METHOD` | 국가통계 하수도통계 방법론 | 처리인구·행정자료 편제 정의 | `PASS_SEMANTICS_ONLY` | 정의 확인 | 포항 시설 polygon·구 fraction·유량계 자료 미제공 |

### F37 현 판정

시설 14개 모두 공식 남·북구 service fraction이 없고, 재현 가능한 versioned 처리구역 polygon 또는 관망·유량계 발생지 귀속도 확보되지 않았다. Route B는 `FAIL_ROUTE_B_HARD_GATE / blocked_by_missing_spatial_attribution`이다. 시설주소·용량·수혜인구를 대체가중으로 사용하지 않는다.

## 4. 원문·vintage·SHA registry

| source_id | historical_vintage_status | local raw | SHA-256 |
| --- | --- | --- | --- |
| `F41_BUILDINGHUB_ARCHPMS` | `current_snapshot_retrospective_reconstruction` | `data/raw/phase288_official_data_registry_20260811/buildinghub_archpms_api.html` | `ee6c7472bfa3f04eba3e3e9641946ac6da1f0252f934aac192ca515b6f6f2182` |
| `F41_PPS_CONTRACT` | `queryable_current_register_with_change_and_delete_history` | `data/raw/phase288_official_data_registry_20260811/pps_contract_api.html` | `4789acdcdb19511d4124af12767930861c64b96f0db06dadaf153af10266a793` |
| `F41_POHANG_PAYMENT` | `current_live_register_not_historical_vintage` | `data/raw/phase288_official_data_registry_20260811/pohang_construction_payment_current.html` | `77472cf8dd081a11b3edd14f41e42dbfb86a13d509fcf675fe0473c626f350c3` |
| `F41_KOSIS_ORDERS` | `historical_methodology_document` | `data/raw/phase288_official_data_registry_20260811/domestic_construction_orders_quality_report.pdf` | `8b3f04ad131a45801f02df608f9084b5e3567d181175d42fa3452c1b9ed0dc8f` |
| `F37_KECO_FACILITY_YEAR` | `annual_reference_files_with_release_lag` | `data/raw/phase288_official_data_registry_20260811/keco_public_sewer_facilities.html` | `87bcc9f5eae5fc98e1614a21dd0ea5acb7753d2b2689d887a95caf81651c04a8` |
| `F37_HASUDO_GIS` | `current_snapshot_only` | `data/raw/phase288_official_data_registry_20260811/hasudoinfo_mytown_current.html` | `0a8b118db216e23b3d9d7af65fe4f070b2a3081b6ad5ad5d050a58728e7ece17` |
| `F37_POHANG_FACILITIES` | `current_undated_summary` | `data/raw/phase288_official_data_registry_20260811/pohang_sewer_facilities.html` | `eb303c647d76c915949d534bedbde2ba9c4d414082545aabd30d2dbbdb8a0c62` |
| `F37_SEWER_STATS_METHOD` | `historical_methodology_document` | `data/raw/phase288_official_data_registry_20260811/sewer_statistics_quality_report.pdf` | `7273883fd686bfd7cc50fb4572f542b3f982dab352f7fc8b755b85281f0744b3` |

ledger에는 위 8개 외에도 source title, institution, URL/DOI, source type, reference period, release/revision/retrieval date, geography, industry classification, spatial attribution rule, supported claim, limitation과 use decision이 저장돼 있다.

### 보조 raw 4개

대표 ledger 행의 `local_raw_path`와 별도로 official page 해석·재현에 필요한 보조 원문 네 개도 execution manifest의 닫힌 inventory에 포함한다.

| 역할 | local raw | SHA-256 |
| --- | --- | --- |
| 하수도 GIS layer 설정 | `data/raw/phase288_official_data_registry_20260811/hasudoinfo_layer_config.js` | `5a50400b1407e04cb1b225d5910c48ff148750fb119f040343d46c83bc62a731` |
| 하수도 GIS main script | `data/raw/phase288_official_data_registry_20260811/hasudoinfo_main.js` | `17fee36437f545d06e40bcc5fe00f497cb5ae4bbc4e28c51c40b9684b43668ce` |
| 포항시 지급 register PDF capture | `data/raw/phase288_official_data_registry_20260811/pohang_construction_payment_current.pdf` | `cab71533478e23afe9f45d8e7925d93df545ef1089ae8051eb0b77e6329da1b5` |
| 하수도정비기본계획 현장열람 안내 | `data/raw/phase288_official_data_registry_20260811/pohang_sewer_plan_access_notice.html` | `83b3412309494d3555720782270801aca0604ce1802a23b6a5c7f8a78589ed95` |

따라서 raw inventory는 `primary_count=8`, `auxiliary_count=4`, `total_count=12`다. Verifier는 이 12개 exact pathset과 SHA를 모두 다시 계산한다.

## 5. Hard gate 판정

| Hard gate | Route A F41 | Route B F37 | 해석 |
| --- | --- | --- | --- |
| 공식 source 존재 | PASS | PASS | 자료 존재만 확인 |
| 공식 남·북구 공간귀속 | 제한/target bridge FAIL | FAIL | 수행지 code와 target 소재지는 다르며 F37 fraction 없음 |
| reference period 식별 | 부분 PASS | 부분 PASS | event/activity 기간은 있으나 일부 live/undated source 존재 |
| raw 원문 보존 | PASS | PASS | ledger SHA와 로컬 raw 보존 |
| target/proxy 구분 | PASS | PASS | 구분 문서화는 route 적격성을 뜻하지 않음 |

점수나 공식기관 지위는 공간귀속·construct hard gate를 상쇄하지 못한다.

## 6. Coverage와 결측의 구분

- BuildingHUB의 `73,008 raw rows = 73,008 observed unique PK`는 동결한 current API universe의 pagination·관측 PK 무결성이다.
- 이 수치는 전체 F41 경제활동, historical entity population, 토목·민간·원하도급·기성 coverage가 아니다.
- K-eco 2015~2024 파일은 시설 activity history지만 포항 남·북구 발생지 coverage를 제공하지 않는다.
- 미제공 공간·산업·vintage 분모를 0% 결측으로 기록하지 않는다. `NOT_ESTIMABLE` 또는 explicit hard-gate failure로 기록한다.

## 7. Source independence

기관이나 파생 series 이름이 다르다는 이유만으로 independent source로 세지 않는다.

- BuildingHUB 허가·실착공·사용승인은 공통 PK·면적·공간코드·revision을 공유하는 한 source family다.
- 나라장터 계약·변경·삭제도 동일 upstream contract register lineage를 공유할 수 있다.
- K-eco 유입·처리·방류는 같은 facility-year reporting lineage의 여러 field다.
- 독립성은 upstream register, 측정 메커니즘, key·revision lineage와 공간귀속이 분리된 경우에만 인정한다.

현 등록자료만으로 Route A/B 어느 쪽도 `independent proxy >= 2`를 확정하지 않는다.

## 8. 향후 재개에 필요한 단일 자료계약

### F41

`공사지 × 연도 × 시공자 × 당해 직접시공 기성` 원천에 stable project/contract/version, 취소·변경, 건축/토목, 민간/공공, 원하도급·공동도급 역할, 유효시점 KSIC와 사업체/local-unit 소재지가 함께 있어야 한다.

### F37

하나의 versioned spatial package에 facility ID·valid_from/to가 있는 처리구역 polygon, 남·북구 service fraction 또는 발생지 유량계, 역외유입과 시설 통폐합 crosswalk가 함께 있어야 한다. 공간 gate가 해소된 뒤에도 운영 사업체/local-unit·청구·매출 bridge는 별도로 필요하다.

## 9. 외부 행동 제한

독립 target actual은 영구 부재로 확정돼 있으므로 MDIS/RDC 또는 기관에 actual 제공 문의를 발송하지 않는다. 신규 source 탐색은 공식 proxy evidence의 정의·공간귀속·vintage·coverage를 확인하는 범위로만 허용된다.
