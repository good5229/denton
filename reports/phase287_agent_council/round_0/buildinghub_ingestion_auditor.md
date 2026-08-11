# 역할

Phase287 Agent B — BuildingHUB ingestion auditor. 이 메모는 Round 0 독립 감사이며 다른 Phase287 agent memo를 열람하지 않았다. 목적은 Phase52의 BuildingHUB 수집을 **현행 원장(current snapshot)의 완전한 회수**로 검증할 수 있게 만드는 것이지, 현재 원장을 과거 시점의 historical vintage로 재명명하는 것이 아니다.

## 확인한 사실

- 기존 수집기 `scripts/run_partial_statistics_phase52_building_permit_events.py`의 `collect()`은 `numOfRows=1000`을 요청한 뒤 `pages = ceil(total / 1000)`을 산출한다. `verify_partial_statistics_phase52_building_permit_events.py`에는 `received_rows == total_count` 또는 PK uniqueness 검사가 없다.
- 저장된, 서비스키가 제거된 포항 남구 법정동 응답을 2026-08-11 KST에 다시 검사했다. 파일 `data/raw/phase52_building_permit_events/ap_basis_47111_11000_1_02bac9f0da691f81d2.json` (SHA-256 `2dfcb0816305f824a11cbcf3356825b7983876acdc19177935e72f4bbdb0a534`)은 요청 `sigunguCd=47111`, `bjdongCd=11000`, `pageNo=1`, `numOfRows=1000`에 HTTP 200 JSON, `totalCount=11,874`, 실제 `item` 100개, 첫/마지막 `mgmPmsrgstPk=122651/12266654`를 기록한다. 즉 요청 크기는 effective page size의 증거가 아니다.
- 동일 과거 raw에는 위 partition의 page 1~12까지가 있고 모두 100행이다. 원래 알고리즘은 12쪽까지만 요청하므로, 이 partition 하나만 보아도 11,874개 중 최대 1,200 raw 행에서 멈춘다.
- 기존 manifest의 포항 범위는 남구 42,910 total / 10,494 received (24.456%), 북구 30,098 / 12,782 (42.468%), 합계 73,008 / 23,276 (31.881%)다. 저장된 부분 표본에서는 `permit_register_pk`가 23,276개 모두 비어 있지 않고 unique였지만, 이는 부분 표본 내부의 중복 부재일 뿐 complete 수집의 증명이 아니다.
- [건축HUB 인허가 API](https://www.data.go.kr/data/15136267/openapi.do)는 국토교통부의 REST, JSON+XML 서비스이며 기본개요부터 대지위치·동/층/호별 개요 등을 제공한다고 명시한다. 포털은 기존 민간개방시스템에서 HUB로 이전하며 PK가 변경됐고 PK 전환 규칙 문서를 제공한다고 밝힌다. 해당 페이지의 등록일은 2024-09-11, 수정일은 2026-07-10이며 시간범위는 명시하지 않는다 (2026-08-11 KST 확인).
- [건축HUB Open API 소개](https://www.hub.go.kr/portal/psg/idx-intro-openApi.do)는 인허가·건축물대장·폐쇄말소대장을 별도 데이터군으로 열거한다. [폐쇄말소대장 API](https://www.data.go.kr/data/15137093/openapi.do)는 별도의 기본개요·표제부·층별개요 등을 제공하고 역시 PK 변경 및 전환 규칙을 명시한다. 따라서 인허가 기본개요의 행 소실/상태변경을 closed register의 존재만으로 자동 해석할 수는 없다.
- 포털 API 설명에는 historical as-of snapshot, 정정 이력, event-date filter의 의미가 보이지 않는다. `archPmsDay`, `realStcnsDay`, `useAprDay`는 현재 조회된 행의 사건일일 수 있으나, 2026-08-11 조회 원본은 2023년 당시 이용 가능했던 정보집합을 재현하지 않는다.

### Source ledger

| source_id | agent | source_type | title / institution | url_or_doi | accessed_at | reference_period / release / revision | historical_vintage_available | geography / industry_definition | claim_supported | limitations | local_file / sha256 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B-01 | B | official API metadata | 건축HUB 건축인허가정보 / 국토교통부 | https://www.data.go.kr/data/15136267/openapi.do | 2026-08-11 KST | registered 2024-09-11; revised 2026-07-10; time range `-` | not documented | national; no KSIC | REST/JSON+XML, attributes, PK migration, error/traffic contract | does not define as-of history or effective page size | none |
| B-02 | B | official system page | 건축서비스산업 정보체계 Open API / 국토교통부·REB | https://www.hub.go.kr/portal/psg/idx-intro-openApi.do | 2026-08-11 KST | current page | not documented | national; no KSIC | separate permit, building-register, closed-register services | not a row-level schema or state-transition spec | none |
| B-03 | B | official API metadata | 건축HUB 폐쇄말소대장정보 / 국토교통부 | https://www.data.go.kr/data/15137093/openapi.do | 2026-08-11 KST | registered 2024-09-19; revised 2026-07-10; time range `-` | not documented | national; no KSIC | closed register is a separate source and has changed PKs | does not establish permit cancellation/change linkage | none |
| B-04 | B | local sanitized API response | Phase52 Pohang Nam-gu page-1 capture / public API | `http://apis.data.go.kr/1613000/ArchPmsHubService/getApBasisOulnInfo` | inspected 2026-08-11 KST | retrieval time absent from legacy payload | no; current-snapshot capture | `47111/11000`; no KSIC | requested 1,000 but returned 100, `totalCount=11,874`, PK field present | legacy payload has no retrieval timestamp and is an incomplete collection | `data/raw/phase52_building_permit_events/ap_basis_47111_11000_1_02bac9f0da691f81d2.json` / `2dfcb0816305f824a11cbcf3356825b7983876acdc19177935e72f4bbdb0a534` |
| B-05 | B | methodology reference | Real-time data sets / Croushore & Stark | https://doi.org/10.1162/003465303322369759 | goal-provided reference, applied 2026-08-11 KST | real-time/vintage principle | applicable principle | distinguishes revised/current data from information available then | does not validate this API's revision process | none |

## 확인하지 못한 사실

- 공식 활용가이드의 endpoint별 maximum/effective page size, page ordering 안정성, `totalCount`와 `mgmPmsrgstPk`의 정확한 cardinality/coverage 정의를 이 Round 0에서 독립 확인하지 못했다. 새 run이 소규모 diagnostic query로 이를 기록해야 한다.
- `mgmPmsrgstPk`가 법정동 간 이동·변경허가·재발급에서도 하나의 permit entity인지, `mgmBldrgstPk`와 어떤 다대일 관계인지, 그리고 취소 허가가 기본개요에서 보존되는지 확인되지 않았다.
- 인허가 API와 폐쇄말소대장의 PK crosswalk 파일을 아직 다운로드·검증하지 않았고, 취소·변경·철거의 공식 상태 코드/시점을 포항 전수 수준에서 확인하지 못했다.
- 포항 전체 query, 남·북구 query, 법정동 query가 API에서 모두 허용되는지와 이들의 `totalCount` universe가 같은지 아직 runtime evidence가 없다. 특히 legal-dong code universe의 기준일과 경계변경 처리도 미확인이다.
- historical as-of snapshots, amendment history, source modified date per record, 그리고 event-date filters의 어떤 날짜에 대한 filter인지 공식 명세로 확인하지 못했다.

## 현재 실험설계의 가장 큰 위험 3개

1. **조기 종료 재발:** `requested_num_rows`를 page size로 가정하거나 empty page 하나를 성공 종료로 해석하면 31.881% 같은 불완전 수집이 다시 PASS할 수 있다. `totalCount`가 변하는 동시 갱신 중에는 단순 equality도 불안정하다.
2. **PK/partition 과대해석:** 법정동 partition들의 합과 구/시 query의 합은 중복·경계/코드 변경·변경허가로 달라질 수 있다. raw-row equality가 아니라 문서화한 entity PK set과 overlap을 각각 감사하지 않으면 “완전”이 잘못된 의미가 된다.
3. **vintage·상태 누수:** 현행 기본개요의 과거 사건일을 as-of predictor로 쓰거나, 폐쇄말소 자료를 무근거로 허가 취소/변경의 완전 상태표로 결합하면 회고적 구조 진단을 실시간 백테스트 및 F41 매출 예측 성능으로 과장하게 된다.

## 제안 route 최대 2개

### Route B1 — 안정화된 현행 인허가 snapshot의 전수 회수·영향감사

포항 전체/남구/북구/법정동 전수를 같은 retrieval run 안에서 재수집한다. primary entity key는 원문 문자열 보존 후 정규화한 `mgmPmsrgstPk`다. **요청 값과 무관하게** pageNo를 1부터 하나씩 증가시키며 매 page의 실제 item 수와 PK set을 기록한다.

알고리즘은 다음과 같다.

1. `partition_id`, endpoint, canonical request (serviceKey 제외), query/universe hash, `pageNo=1`, requested size, retrieval window를 manifest에 먼저 쓴다.
2. 성공 응답마다 response `totalCount`, effective `actual_items_count`, ordered first/last PK, page PK set hash, response SHA-256, schema fingerprint, status/retry/elapsed time을 append-only raw manifest에 기록한다.
3. `totalCount`와 schema fingerprint가 partition 안에서 변하면 현재 run을 `UNSTABLE_SOURCE`로 fail-closed 하고 새 stable run을 시작한다. API 결과 코드 01/04/05/22/23, timeout, parse failure에는 capped exponential backoff+jitter 후 재시도하고, 최종 실패면 PASS 불가다.
4. page ordering을 신뢰하지 않는다. 종료는 (a) `unique_pk_count == stable_total_count` 또는 (b) `actual_items_count==0` **후에도** unique gate가 equality인 경우뿐이다. equality 전 empty page, repeat-only page, `unique > total`, non-progress page는 hard failure다. 서버가 end page를 반복할 때 무한 loop를 막기 위해 `max_pages` safety limit을 manifest에 남기되 safety stop은 success가 아니다.
5. resume은 `(partition_id, canonical query hash, response schema fingerprint, stable_total_count)`가 같은 성공 raw pages만 재사용하고, 각 page/PK hash를 재검증한다. 새 query, 다른 total, altered schema, corrupt raw는 해당 partition을 처음부터 다시 돌린다.
6. raw 이벤트와 canonical permit table을 분리한다. raw table은 page provenance를 유지하고, canonical table은 `mgmPmsrgstPk` 별 최신 current record 한 행이다. duplicate policy는 `exact_duplicate` (같은 canonical raw hash/row hash)는 별도 집계 후 제거 가능, 같은 PK·상충 값은 `CONFLICTING_PK`로 수동 조사하며 자동 승격하지 않는다.
7. 모든 partition이 stable PASS된 뒤에만 시 전체↔구↔법정동 PK-set reconciliation과 기존 truncated 자료의 year/use/area/gu share 영향감사를 한다. 2024 actual과 비교하더라도 `discovery_data_quality_audit_only`로 표기한다.

### Route B2 — 별도 폐쇄말소·변경 상태 감사 (B1의 보조, F41 후보 아님)

폐쇄말소대장 API의 전수 수집 가능 여부와 공식 PK 전환 rule을 먼저 수집·hash한다. 가능하다면 basic/heading-level entity key와 폐쇄/말소일, 상태/원인, old/new PK mapping만 별도의 event-state ledger에 적재한다. 인허가 기본개요에 없는 행을 “취소”로 간주하지 않고 `unresolved_absence`로 둔다. B2는 B1 canonical permit의 상태·생존성 limitation을 정량화하는 audit이며, 연면적/허가 이벤트를 수정하거나 매출 candidate로 만드는 route가 아니다.

## 각 route의 hard gate

| route | PASS 조건 | LIMITED / FAIL 조건 | 산출물 |
| --- | --- | --- | --- |
| B1 pagination | partition별 raw pages·hash·retry 기록; stable `totalCount`; `received_unique_permit_pk == totalCount`; equality 전 empty/non-progress page 없음; unexplained conflicting PK 0; required core fields/schema mismatch 0 또는 versioned approved additive drift; finite area 또는 explicit missing category | equality가 깨짐, total이 run 중 변함, total/PK semantics 불명, unclassified duplicate, terminal retry error, schema removal/type conflict는 PASS 금지 | raw responses, page manifest, canonical table, partition reconciliation, verifier report |
| B1 partitions | 포항 전체, 남구, 북구, 법정동 universe가 모두 재현 가능; `Nam ∪ Buk == Pohang` PK set, `legal-dong union == gu union` (또는 공식 경계/중복 exception ledger로 정확히 설명); unassigned/overlap 0 또는 사전 정의된 official exception | 구/동 query semantics가 다르거나 API가 전체 query를 지원하지 않으면 `LIMITED_PARTITION_COMPARABILITY`; 설명 없는 set 차이는 FAIL | partition universe, set hashes, exception ledger |
| B1 resume/retry | mid-run interruption 뒤 append-only page records와 PK hash를 재검증하여 same stable partition을 재개; no duplicated canonical entity | resume이 response drift를 숨기거나 already-written page의 hash가 다르면 FAIL/restart | resume checkpoint + mock tests |
| B1 interpretation | output label `current_snapshot_retrospective_reconstruction`; event dates/area validness and state limitations reported | `historical vintage`, real-time/OOS predictor, F41 total coverage, 매출 성능 주장으로 승격하면 FAIL | source-vintage statement + discovery-only audit |
| B2 state audit | official operation, PK conversion material, state date/code and linkage semantics are documented; records remain separate | address/name heuristic linkage, absence⇒cancellation, or B2 join used to infer historical vintage = FAIL | independent closed-register manifest + linkage ledger |

## 필요한 공식 데이터와 정확한 열

| needed source | minimum exact fields / artifact | why | acceptance rule |
| --- | --- | --- | --- |
| BuildingHUB permit basic outline (15136267) | response header `resultCode/resultMsg`; body `totalCount`; request `pageNo`,`numOfRows`,`sigunguCd`,`bjdongCd`; `mgmPmsrgstPk`, `mgmBldrgstPk`, `sigunguCd`, `bjdongCd`, `archPmsDay`, `realStcnsDay`, `useAprDay`, `totArea`, `platArea`, `mainPurpsCd`, `mainPurpsCdNm`, `crtnDay`/`updtDay` if provided | complete page/entity reconciliation and event/area audit | raw response plus hash; field schema and types frozen per run |
| official legal-dong request universe | `sigungu_cd`, `bjdong_cd`, official name, effective_from/to, source version | prove all Nam/Buk legal partitions and handle code changes | hash/versioned source; no inferred code universe |
| official API guide / endpoint schema | maximum/effective page behaviour, page ordering, `totalCount` definition, PK uniqueness and filter semantics | resolves whether equality gate is valid | guide hash and citation; unresolved semantics means LIMITED, not PASS |
| BuildingHUB closed-register API (15137093) and PK conversion attachment | old PK, new PK, record/entity key, closed/removed date, reason/status code, source revision date | distinguish a status audit from missing-row guesses | official linkage only; never address/name-only matching |
| immutable retrieval metadata | request timestamp start/end, HTTP headers/content type, raw bytes hash, source page revision date, parser/schema version, code commit | repeatability and vintage boundary | per response/page, service key excluded |

## 적용 가능한 학술·공식 레퍼런스

- 국토교통부 [건축HUB 인허가 API](https://www.data.go.kr/data/15136267/openapi.do)는 JSON/XML, 오류 코드, traffic constraint 및 PK migration을 명시하므로, retry taxonomy·raw preservation·PK conversion ledger의 공식 근거다. 그러나 page size/ordering/as-of history를 명시하지 않으므로 이를 가정하는 근거는 아니다.
- [건축HUB Open API 안내](https://www.hub.go.kr/portal/psg/idx-intro-openApi.do)와 [폐쇄말소대장 API](https://www.data.go.kr/data/15137093/openapi.do)는 state-related data가 별도 API군임을 뒷받침한다. 다만 두 API의 동일 entity linkage를 보장하지 않는다.
- Croushore & Stark (2003), [Real-Time Data](https://doi.org/10.1162/003465303322369759)는 수정되는 현행 데이터와 당시 공개된 정보집합을 구분해야 한다는 원칙에는 적용된다. 이 논문은 BuildingHUB의 revision policy나 사건일 필드 정의를 대신 증명하지 않는다.

## 반증 가능한 가설

1. **H-B1 (pagination):** B1 재수집에서 모든 stable partition의 `unique(mgmPmsrgstPk) == totalCount`가 성립한다. 반증은 한 partition이라도 equality 전 empty page, terminal error, total drift, unique mismatch, 또는 설명 불가 PK conflict가 발생하는 것이다.
2. **H-B2 (cross-partition):** 동일 retrieval window에서 `PK(Nam) ∪ PK(Buk) = PK(Pohang)`이고 법정동 union도 같은 집합이다. 반증은 공식 경계/PK semantics로 설명되지 않는 set difference 또는 overlap이다.
3. **H-B3 (legacy-bias):** full B1의 구별·연도별 permit entity/area 분포가 legacy partial sample과 다르며, 최소한 하나의 gu/year/use/area stratum에서 legacy coverage가 균일하지 않다. 반증은 사전 명시한 strata 모두에서 complete와 legacy coverage가 실질적으로 동일하다는 결과다. 어느 경우도 2024 매출 actual 기반 후보 채택 근거는 아니다.
4. **H-B4 (state):** 공식 closed-register PK conversion/state fields가 basic permit entity와 문서화된 방식으로 link될 수 있다. 반증은 공식 link key/semantic이 없거나 mismatch rate를 설명할 수 없는 경우다; 그 경우 B2는 `no-go`다.

## 권고: go / conditional / no-go

**Conditional go for B1; conditional no-go for any historical-vintage or F41-performance claim.** Phase52 pagination repair는 P0로 즉시 진행할 가치가 크고, 위 hard gate와 mock test (1000→100, duplicate, 5xx retry, early empty, schema add/remove, resume, partition overlap)를 구현한 뒤에만 raw reingestion을 시작해야 한다. 현행 API의 complete recovery가 PASS해도 이는 current-snapshot data-quality recovery일 뿐이다. 공식 as-of archive/변경이력과 F41 수행지·토목 coverage가 없는 한, 완전 재수집을 독립 예측 성능 개선이나 historical backtest PASS로 승격하지 말아야 한다. B2는 PK conversion guide와 explicit state linkage를 확보한 경우에만 보조 audit으로 go이며, 그렇지 않으면 no-go다.
