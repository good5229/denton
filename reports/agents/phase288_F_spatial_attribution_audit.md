# 역할

Phase288 Round 0의 `spatial_attribution_and_gis_auditor`로서 법정동·행정동·일반구의 시점별 경계, BuildingHUB 공사 수행지, 하수처리시설 점과 처리 서비스권역, 사업체 소재지의 서로 다른 geometry를 감사한다. 이 메모는 다른 Phase288 agent memo를 읽지 않은 독립 자문이다. Phase287의 universe·manifest·공간 metadata와 Phase286 F37 mapping metadata만 확인했고, target actual 및 그 수치 파일은 열지 않았다. 이 감사의 품질축은 ISO 19157-1:2023의 completeness, logical consistency, positional accuracy, temporal quality, thematic accuracy를 따른다. 공간귀속 coverage는 매출 정확도가 아니다.

## 현재 사실

### 공간개념과 현재 증거

| 객체 | 요구되는 공간개념 | 현재 로컬 증거 | 현재 판정 |
|---|---|---|---|
| Target | 기준연도 사업체 local unit의 소재지 | target actual 미열람. 사업체 local-unit point/parcel 및 본사·지점·다사업장 규칙도 현재 감사 입력에 없음 | `NOT_AUDITABLE` |
| BuildingHUB | 허가대장의 공사 수행 필지 | 원행에는 `sigunguCd`, `bjdongCd`, `platPlc`, `bun`, `ji`가 있으나 좌표·필지 polygon·CRS가 없음 | 공식 코드 partition audit만 가능; point-in-polygon(PIP) 미실행 |
| F37 시설 | 처리시설 물리적 소재지 point | 시설 주소와 주소에서 읽은 구는 audit field로 존재 | service origin 귀속에 사용 금지 |
| F37 서비스 | 하수 발생지를 시설로 연결하는 처리구역/관망 polygon 또는 공식 구별 fraction | 시설×남·북구 fraction 14/14 공란, mapping gate 14/14 `FAIL` | 즉시 `NO_GO` |
| 일반구 경계 | 기준일에 유효한 남구·북구 polygon | SGIS 2025Q2 원천에는 일반구 source feature 2개가 있으나 현 GPKG는 이를 포항시 1개 geometry로 union함 | current city extent 확인용; 남·북 PIP용 아님 |
| 법정동/행정동 | 기준일에 유효한 별도 경계와 공식 temporal crosswalk | 법정동 코드 universe만 있음. 행정동 polygon 및 법정동↔행정동 시점별 crosswalk는 없음 | 혼용 금지 |

### 경계·유효기간 감사

- 포항시는 일반시 내부의 비자치 일반구 2개이며 현재 공식 코드는 남구 `47111`, 북구 `47113`이다. 자치구·부모 시·일반구를 같은 단위로 취급할 수 없다.
- `korea_sigungu_boundary_inventory.csv`의 선택 layer는 `bnd_sigungu_00_2025_2Q.shp`, 기준 `2025Q2`(base date 2025-06-30), CRS `EPSG:5179`이다. 이는 2015~2024의 historical boundary series가 아니다.
- `korea_sigungu_geometry.gpkg`의 포항 row는 SGIS source code `37011|37012`를 `general_district_aggregation`으로 합친 포항시 1개 MultiPolygon이다. 남·북구 사이 내부 경계가 제거되어 구별 PIP에 사용할 수 없다.
- Phase287 요청 universe는 남구 113, 북구 144, 합계 257 partition이다. `effective_from`과 `effective_to`가 채워진 포항 row는 0개다. 251개는 `active_or_unknown`, 6개는 `abolished_or_unknown`이다.
- 수집기는 `abolished_flag != "abolished"`만 제외하므로 실제 enum `abolished_or_unknown` 6개도 포함했다. 이 6개는 대보면 계열 남구 5개와 북구 대흥동 1개이며 모두 0행이지만, 0행은 올바른 historical universe였음을 증명하지 않는다. universe 상태 `LIMITED_EFFECTIVE_DATE`는 타당하다.

### 현재 attribution 품질 수치

- Phase287 BuildingHUB: legal-dong partition 257개, raw row 73,008개(남구 42,910; 북구 30,098), partition 내부 raw/total/unique PK 일치, missing/duplicate/conflict 0. 남구 zero-row partition 6개, 북구 2개다.
- 위 수치는 **query-code assignment coverage**이지 PIP coverage가 아니다. 좌표가 없으므로 `within`, `touches`, boundary distance, positional error, code-vs-geometry agreement는 모두 미측정이다.
- city/general-gu query shape는 official universe와 같은 의미를 보장하지 않아 `NOT_SUPPORTED_CROSSCHECK`다. legal-dong 합을 city query 결과와 비교해 공간 완전성을 주장할 수 없다.
- F37는 canonical facility 14개 모두 `service_fraction_south`, `service_fraction_north`, `fraction_sum`이 공란이고 `mapping_gate=FAIL`; 시설소재지 shortcut 적용은 0건이다.
- 현재 확인된 미귀속률·다중귀속률·경계오차율은 각각 **산출불가**다. 0%로 기록하면 안 된다. BuildingHUB의 행정코드 100%와 F37 시설주소 구 식별은 이 지표들의 대체물이 아니다.

## 확인된 증거

### 정확한 공간귀속 audit schema

산출물 `data/processed/phase288_spatial_attribution_audit.csv`의 grain은 `source_object_version × reference_interval × boundary_version × candidate_general_gu` 1행이다. 한 객체가 미귀속이면 `candidate_general_gu_code`가 빈 1행을 반드시 남기고, polygon이 두 구에 합법적으로 걸치면 구별 2행을 남긴다. target 매출값은 이 파일에 넣지 않는다.

| 묶음 | 정확한 열(형식/허용값) |
|---|---|
| 식별·계보 | `schema_version`(string=`phase288_spatial_v1`), `audit_run_id`(string), `attribution_row_id`(string unique), `source_id`(string), `source_sha256`(64-hex), `source_object_type`(`buildinghub_worksite|sewer_facility_point|sewer_service_area|establishment_location`), `source_object_id`(string), `source_record_id`(string), `source_version_id`(string) |
| 시간 | `reference_start`(ISO date), `reference_end`(ISO date), `event_date`(ISO date/null), `release_date`(ISO date/null), `revision_date`(ISO date/null), `retrieved_at`(ISO datetime), `historical_vintage_status`(`historical_as_of|current_snapshot_retrospective_reconstruction|unknown`), `temporal_status`(`pass|overlap|gap|unknown`) |
| 원 geometry | `geometry_role`(`worksite|facility_point|service_origin_area|establishment_local_unit`), `source_geometry_type`(`point|parcel|multipolygon|address_only|admin_code_only|none`), `source_geometry_id`(string/null), `source_geometry_sha256`(64-hex/null), `source_geometry_path`(string/null), `source_crs`(EPSG/URN/null), `coordinate_precision_m`(number/null), `geometry_valid_before`(bool/null), `geometry_valid_after`(bool/null), `geometry_repair_method`(string/null) |
| 주소·코드 | `raw_address`(string/null), `raw_sigungu_cd`(string/null), `raw_bjdong_cd`(string/null), `code_system`(string/null), `code_valid_from`(date/null), `code_valid_to`(date/null), `code_status_on_event`(`valid|invalid|unknown`), `geocode_method`(`official_parcel|official_coordinate|source_code|none`), `geocoder_version`(string/null), `geocode_match_status`(`exact|ambiguous|failed|not_attempted`) |
| 경계 | `boundary_source_id`(string), `boundary_version_id`(string), `boundary_valid_from`(date), `boundary_valid_to`(date/null), `boundary_release_date`(date/null), `boundary_revision_date`(date/null), `boundary_crs`(EPSG/URN), `boundary_geometry_sha256`(64-hex), `boundary_level`(`legal_dong|administrative_dong|general_gu`), `boundary_reference_match`(`pass|mismatch|unknown`) |
| crosswalk | `crosswalk_source_id`(string/null), `crosswalk_version_id`(string/null), `crosswalk_valid_from`(date/null), `crosswalk_valid_to`(date/null), `crosswalk_rule`(`direct_official_code|official_temporal_crosswalk|point_in_polygon|polygon_overlay|official_service_fraction|none`), `crosswalk_cardinality`(`1:1|1:M|M:1|M:M|none`), `crosswalk_status`(`pass|ambiguous|missing|out_of_period|not_required`) |
| 공간연산 | `analysis_crs`(string=`EPSG:5179`), `spatial_predicate`(`within|covers|touches|intersects|none`), `on_boundary`(bool/null), `boundary_distance_m`(number/null), `intersection_area_m2`(number/null), `source_area_m2`(number/null), `area_fraction`([0,1]/null), `official_service_fraction`([0,1]/null), `assignment_weight`([0,1]/null), `candidate_assignment_count`(integer≥0) |
| 결과 | `candidate_general_gu_code`(`47111|47113|null`), `candidate_general_gu_name`(`남구|북구|null`), `assignment_method`(`official_time_valid_code|point_in_polygon|polygon_overlay|official_service_fraction|manual_review|none`), `assignment_status`(`assigned_single|assigned_split_official|unassigned|multiassigned_error|boundary_ambiguous|excluded_out_of_period`), `failure_category`(아래 enum/null), `manual_review_required`(bool), `evidence_id`(string), `notes`(string/null) |
| 활동가중(선택) | `activity_weight_field`(string/null), `activity_weight_value`(number/null), `activity_weight_unit`(string/null). 매출 actual은 금지하며 count-rate와 activity-weighted rate를 항상 분리한다. |

`failure_category` enum은 정확히 `missing_geometry|missing_crs|invalid_geometry|missing_address|geocode_failure|ambiguous_geocode|invalid_admin_code|code_boundary_disagreement|boundary_version_missing|boundary_vintage_mismatch|crosswalk_missing|crosswalk_out_of_period|outside_boundary|boundary_touch|overlap_topology_error|multiple_candidate_regions|service_area_missing|service_fraction_missing|facility_link_missing|establishment_unit_missing|multi_site_unresolved|unresolved_other`다.

요약 파일은 source/object type/reference period별로 다음을 계산한다. 분모 `N_eligible`에는 unassigned와 multiassigned를 포함하고 out-of-period만 별도 제외한다.

```text
assignment_rate       = N(assigned_single or assigned_split_official) / N_eligible
unassigned_rate       = N(unassigned) / N_eligible
multiassignment_rate  = N(multiassigned_error) / N_eligible
legitimate_split_rate = N(assigned_split_official) / N_eligible
boundary_ambiguity_rate = N(boundary_ambiguous) / N_eligible
vintage_mismatch_rate = N(boundary_vintage_mismatch or crosswalk_out_of_period) / N_eligible
code_geometry_disagreement_rate = N(code_boundary_disagreement) / N(objects having both code and geometry)
```

가중률은 동일 식의 `activity_weight_value` 합으로 별도 suffix `_weighted`를 붙인다. `assigned_split_official`의 객체별 `assignment_weight` 합은 허용오차 `1e-9` 이내 1이어야 한다. error multiassignment의 weight를 사후 정규화하지 않는다. count와 PK가 다르면 두 denominator를 모두 보고하고 어느 것도 숨기지 않는다.

### 재현 가능한 assignment 규칙

1. 원 geometry와 경계를 원 CRS로 보존하고, 연산 복사본만 `EPSG:5179`로 변환한다. axis order·단위·transform pipeline을 manifest에 기록한다.
2. 객체의 `event_date` 또는 reference midpoint에 유효한 boundary와 code/crosswalk만 선택한다. 날짜가 없거나 유효기간이 겹치면 `unknown/overlap`으로 fail closed한다.
3. Point는 polygon interior의 `within`으로 단일 귀속한다. `touches=true` 또는 두 polygon이 point를 `covers`하면 자동 tie-break하지 않고 `boundary_ambiguous`다. 공식 time-valid source code가 독립적으로 같은 구를 지지할 때만 근거를 기록한 수동 판정이 가능하다.
4. boundary-distance 진단은 1m·10m·50m buffer에 대해 별도로 보고하되 assignment를 바꾸지 않는다. source scale/공식 positional accuracy가 없으면 이 buffer 결과는 sensitivity일 뿐 정확도 판정이 아니다.
5. Polygon은 유효성 검사 후 구별 exact intersection을 계산한다. 두 구에 걸치는 처리구역은 오류 multiassignment가 아니라 `assigned_split_official`; 다만 F37 활동배분에는 공식 service fraction/발생량/유량이 우선이며 면적 fraction을 대체 weight로 쓰지 않는다.
6. 법정동→일반구는 공식 시점 유효 코드로만 직접 연결한다. 행정동 자료가 들어오면 공식 시점별 many-to-many crosswalk를 별도 적용하며 이름 일치는 사용하지 않는다.
7. BuildingHUB는 좌표가 확보되기 전 `official_time_valid_code` audit만 가능하다. query partition, response `sigunguCd+bjdongCd`, 필지주소의 3-way 일치와 event-date code validity를 모두 검사한다.
8. 사업체는 기준연도 local unit geometry를 사용하고 본사주소, 공사 수행지, 시설주소, 운영사 주소를 대체하지 않는다. 다사업장은 공식 local-unit ID별 별도 객체로 유지한다.

### ISO 19157 계열 품질 판정표

| 품질요소 | 필수 검사 | 현재 상태 |
|---|---|---|
| Completeness | universe omission/commission, zero-row 및 폐지코드, unassigned 보존 | BuildingHUB raw retrieval은 양호하나 temporal universe commission 미해결; F37 service area omission 치명적 |
| Logical consistency | schema/domain, 유효기간 non-overlap, topology gap/overlap, split weight 합 | 구 union geometry만 있어 내부경계 검사 불가; F37 fraction 미존재 |
| Positional accuracy | point/parcel 대 공식 polygon, boundary distance, code-geometry disagreement | BuildingHUB 좌표 없음; 미측정 |
| Temporal quality | event/reference date와 boundary/crosswalk/service plan effective date 일치 | BuildingHUB `LIMITED_EFFECTIVE_DATE`; F37 plan/change effective date 없음 |
| Thematic accuracy | worksite/facility/service origin/establishment role과 지역코드 분류 정확성 | 역할은 분리했으나 target establishment bridge 없음 |

## 불확실한 가정

- BuildingHUB 응답의 `sigunguCd+bjdongCd`가 각 event 시점의 공사 필지 코드인지, 현재 정정된 코드인지 공식 semantics가 확인되지 않았다.
- `mgmPmsrgstPk`가 변하지 않는 공사 객체인지 revision/version row인지 불명확하다. PK 1개를 site 1개로 세는 것은 공간 단위 가정이다.
- SGIS 2025Q2 일반구 source feature가 2015~2024 모든 event에 동일했다고 가정할 근거가 없다.
- 시설 이름 alias가 동일 물리시설의 연속성인지, 단계 증설·통폐합 후 새 service network인지 effective-date bridge가 없다.
- official service polygon이 확보되더라도 면적이 실제 하수 발생/유입 fraction을 대표한다는 가정은 성립하지 않는다.
- 사업체조사 지역귀속이 local unit 소재지이며 공사 수행지 또는 운영사 본사에 특례 귀속되지 않는다는 원 집계지침을 이 감사에서 확인하지 못했다.

## 치명적 위험

### Hard shortcut bans

다음 중 하나라도 발생하면 spatial gate는 `FAIL`이며 share를 산출하지 않는다.

- 시설주소·시설 point·시설이 위치한 구를 서비스권역 또는 발생지 100% 귀속으로 사용.
- 시설용량, 구 인구, 면적, 수혜인구를 공식 service fraction/flow 없이 임의 weight로 사용하거나 사후 blend.
- 공사 수행지, 발주기관 주소, 계약상대자 주소, 운영사 본사 주소를 사업체 local-unit 소재지로 대체.
- BuildingHUB query partition 또는 코드 5자리 prefix만으로 event-date 유효성을 확인하지 않고 역사 귀속.
- current 2025Q2 경계 또는 current API snapshot을 2015~2024 historical vintage로 소급.
- 법정동과 행정동, 일반구와 부모 시/자치구를 이름·문자열·prefix·nearest centroid로 연결.
- 좌표/CRS가 없거나 axis order가 불명확한 점에 PIP를 수행; 지리좌표 degree를 meter처럼 사용.
- 경계 위 point를 임의 한 구로 밀기, jitter, nearest polygon, 작은 buffer majority로 자동귀속.
- polygon centroid/representative point로 두 구에 걸친 service area를 단일 구에 귀속.
- topology overlap으로 생긴 다중귀속을 weight 정규화로 숨기거나 합계 1 강제를 품질 증거로 사용.
- unassigned·failed geocode·폐지코드·boundary mismatch를 denominator에서 삭제.
- invalid geometry를 원본 hash·repair method·면적변화 없이 조용히 `make_valid`.
- 한 객체의 여러 점/필지/사업장을 PK dedup으로 한 지역에 합치거나, legitimate split과 error multiassignment를 같은 값으로 기록.
- geocoding success, code coverage, accounting sum을 경제적 귀속 또는 target 정확도 증거로 해석.
- 공식 서비스 polygon이 없는데 PDF 그림 digitizing, 주소 Voronoi, 관로 추정, 시설 최근접으로 대체.

가장 큰 현재 위험은 BuildingHUB의 `73,008/73,008` retrieval completeness가 공간·시점 attribution completeness로 오인되는 것이다. 다음은 F37 시설소재지와 서비스 origin의 혼동이며, 세 번째는 남·북 source polygon을 union한 현 GPKG를 구 경계로 잘못 쓰는 것이다.

## 추천 경로

**권고: `blocked_by_missing_spatial_attribution`을 기본 판정으로 두고 evidence recovery만 conditional 진행.**

- Route A/F41: `CONDITIONAL`. 73,008행은 current code-partition 구조진단에만 사용한다. 우선 폐지 enum 필터를 바로잡고, 모든 법정동의 `effective_from/effective_to` 및 event-date code status를 확보한다. 그 다음 공식 지번 point/parcel geometry를 얻어 3-way code/address/PIP audit를 통과해야 한다. 통과해도 이는 worksite activity 귀속이지 establishment-location sales 귀속이 아니다.
- Route B/F37: `NO_GO NOW`. 14개 facility에 official service polygon/fraction이 없으므로 현 상태에서 즉시 veto한다. 시설주소 control은 falsification에만 쓰며 candidate mapping에는 쓰지 않는다.
- Establishment bridge: target actual을 열지 않은 상태에서 기준연도 local-unit geometry와 공식 소재지 규칙을 별도 확보해야 한다. 이 bridge 없이 F41/F37 공간 activity가 target 소재지와 같다는 주장은 금지한다.
- Sol hard gate에는 최소 `boundary_reference_match=pass`, `assignment_rate` 보고, `unassigned_rate`, `multiassignment_rate`, `boundary_ambiguity_rate`, `vintage_mismatch_rate` 보고, source-role 분리를 넣어야 한다. 숫자를 계산할 수 없는 지표는 0이 아니라 `NOT_ESTIMABLE`이며 gate FAIL이다.

## 필요한 신규 데이터

1. **경계·코드:** 2015~2024 및 2025Q2 남구·북구·법정동·행정동 공식 vector, `boundary_id, area_type, area_code, parent_code, valid_from, valid_to, release_date, revision_date, CRS, geometry`, 변경고시/분합·명칭변경 ledger, 원본 SHA-256.
2. **BuildingHUB 수행지:** record/version ID, event date, `sigunguCd, bjdongCd, bun, ji`, 공식 지번 좌표 또는 cadastral parcel ID/geometry, 좌표 CRS·정밀도·geocoder version, 주소정정/변경 이력. PK entity/revision semantics도 필요하다.
3. **F37 서비스:** `facility_id, treatment_area_id, geometry, CRS, plan_version, valid_from, valid_to`, 시설연결표, 시설×세부공간×연도 공식 처리인구/하수발생량 또는 관로·유량계 flow, 역외유입·우회·통폐합 effective-date ledger.
4. **사업체 소재지:** 기준연도 official local-unit ID와 point/parcel, 본사/지점/다사업장 flag, `valid_from/valid_to`, KSIC revision/code, 지역귀속 집계지침. 매출값 없이 geometry bridge부터 감사 가능해야 한다.
5. **crosswalk:** 법정동↔행정동↔일반구의 시점별 공식 crosswalk와 cardinality, source/target code validity, 변경사유. 이름 기반 자체 crosswalk는 불충분하다.
6. 모든 source에 `source_id, url, reference_period, release_date, revision_date, retrieved_at, historical_vintage_status, license, local_raw_path, sha256`가 필요하다.

## 즉시 중단 조건

- event/reference date에 유효한 일반구 polygon 또는 공식 code validity를 식별할 수 없음.
- BuildingHUB worksite 좌표/parcel이 없고 source code도 event-date 유효성을 증명하지 못함.
- F37 공식 처리구역 polygon, 공식 남·북 service fraction, 또는 관로/유량계 발생지 귀속표 중 어느 것도 없음.
- service polygon과 facility ID·effective date 연결이 끊기거나 외부유입/통폐합을 분리할 수 없음.
- 사업체 local-unit 소재지와 worksite/service origin 사이 공식 bridge가 없음에도 동일 공간으로 취급하려 함.
- unassigned·multiassigned·boundary ambiguous를 보존하지 않거나 denominator에서 제외함.
- current snapshot/current boundary를 historical as-of로 라벨링함.
- target actual이나 Phase279 결과를 열어 mapping rule, tolerance, crosswalk, geocoder, source를 선택하려 함.
- final cube 수정 또는 spatial evidence를 accuracy evidence로 승격하려 함.

## 참고문헌·공식자료

- ISO, [ISO 19157-1:2023 Geographic information — Data quality — Part 1](https://www.iso.org/standard/78900.html). 품질요소와 보고구조의 방법론 근거이며 특정 포항 geometry의 정확도를 보증하지 않는다.
- 국가데이터처/SGIS, [행정구역 통계 및 경계](https://www.data.go.kr/data/15129688/fileData.do), 2025Q2. 로컬 inventory SHA-256 `3f517984bfdf4bbe43ee2a8849cff010d70ac5a826f880e6976b9a1f2b30611b`.
- 국토교통부, [건축HUB 건축인허가정보 서비스](https://www.data.go.kr/data/15136267/openapi.do). current monthly snapshot이며 공식 historical as-of endpoint는 확인되지 않았다.
- 포항시, [하수처리장 현황](https://pohang.go.kr/dept/contents.do?mid=0201020000). 시설 위치·용량 정보이지 구별 서비스권역 근거가 아니다.
- KDI PIMAC, [포항 공공하수처리시설 개선사업 공고](https://pimac.kdi.re.kr/notice/accept_view.jsp?pageNo=7&seq_no=21980&showListSize=10). 2012·2020 기본계획 변경자료와 연계처리 존재의 단서일 뿐 공개 GIS가 아니다.
- 로컬 Phase287 metadata: `data/processed/phase287_buildinghub_manifest.csv`, `phase287_buildinghub_coverage_audit.csv`, `buildinghub_legal_dong_request_universe.csv`, `korea_sigungu_boundary_inventory.csv`, `korea_sigungu_geometry.gpkg`, `korea_sigungu_geometry_crosswalk.csv`.
- 로컬 F37 metadata: `data/processed/phase286_pohang_f37/mapping_audit.csv`, `execution_manifest.json`, `reports/partial_statistics_estimation_phase286_pohang_f37_independent_validation.md`.
