# Round 1 교차검토 — Repo Lineage Explorer on BuildingHUB Ingestion Auditor

검토 범위는 Agent A와 Agent B의 Round 0 memo뿐이다. Target actual, 2024 성능값, 다른 Phase287 memo는 열지 않았다.

## 상대 memo에서 가장 강한 주장

Agent B의 가장 강한 주장은 **요청 `numOfRows`를 page size로 신뢰하지 않고, pageNo를 순차 증가시키며 실제 item·PK·response hash를 append-only로 기록하되 current snapshot과 historical vintage를 분리해야 한다**는 것이다. 특히 다음은 그대로 채택할 가치가 있다.

- 성공조건을 requested-size 기반 `ceil(total/requested)`가 아니라 실제 응답과 completeness gate로 바꾼다.
- page별 `response totalCount`, actual item count, first/last PK, page PK-set hash, raw response SHA, schema fingerprint, retry·elapsed를 보존한다.
- completion 전 empty/repeat-only/non-progress page, total drift, terminal retry failure를 성공으로 처리하지 않는다.
- resume 시 query hash·schema·total·raw hash가 같은 page만 재사용한다.
- 현행 조회본의 과거 사건일은 당시 이용가능한 historical vintage가 아니므로 F41 성능·실시간 백테스트 근거로 승격하지 않는다.

이는 기존 Phase52가 `numOfRows=1000` 요청을 effective 1000 rows로 오해해 조기 종료한 결함과 verifier의 coverage 공백을 직접 차단한다.

## 가장 약한 증거

가장 약한 부분은 B1 hard gate가 아직 공식적으로 확인되지 않은 두 의미를 이미 확정한 듯 결합한다는 점이다.

1. **`totalCount`의 단위와 `mgmPmsrgstPk`의 단위를 동일시한다.** API의 `totalCount`가 raw response row 수인지 permit entity 수인지, 하나의 permit PK가 변경·정정·복수 row를 가질 수 있는지 미확인인데 `received_unique_permit_pk == totalCount`를 유일한 PASS 등식으로 둔다. 먼저 `received_raw_rows == stable_totalCount`를 행 completeness gate로 분리하고, PK uniqueness는 별도의 entity-integrity gate로 두어야 한다. 공식 PK cardinality가 확인되지 않으면 raw rows를 삭제·축약하지 않고 `LIMITED_PK_SEMANTICS`로 남겨야 한다.
2. **동일 retrieval run을 원자적 snapshot처럼 취급한다.** 시작·종료 `totalCount`가 같아도 중간에 행 교체나 ordering 변화가 발생할 수 있다. API에 snapshot token/as-of version이 없으면 “stable current snapshot”보다 `current_retrieval_with_consistency_checks`가 정확하다. 첫 page와 표본 page를 종료 후 재조회해 hash/PK set을 확인하고, 변화 시 restart/limited로 두되, 변화가 없더라도 원자적 snapshot이라고 주장하지 말아야 한다.
3. **포항 전체 query의 지원을 전제한다.** 현재 확인된 query contract는 `sigunguCd`와 `bjdongCd`이고 포항의 운영 일반구 코드는 남구·북구다. 포항시 통합 query와 general-gu query의 실제 지원 여부는 B 스스로 미확인으로 둔다. 지원하지 않는 cross-query를 전체수집의 절대 PASS 조건으로 만들면 완전한 legal-dong collection도 영구 FAIL이 된다.

## 누락된 공식 source

- BuildingHUB endpoint별 활용가이드 원문: response `numOfRows`, ordering, last-page, `totalCount` 정의, maximum page size, filter semantics가 명시된 버전·hash가 필요하다.
- 공식 PK 전환 규칙 attachment: old/new `mgmPmsrgstPk`의 변환·cardinality·변경허가 처리 규칙을 다운로드해 hash와 문서 버전을 고정해야 한다. 포털 소개문에 attachment가 있다는 사실만으로 PK semantics가 입증되지는 않는다.
- 공식 인허가 상태·변경·취소 schema: 기본개요와 폐쇄말소대장 사이의 join key, 상태코드, 발생일, 변경/취소/말소 사유를 정의한 문서가 필요하다.
- 기준일이 있는 공식 법정동 코드 universe: `sigungu_cd`, `bjdong_cd`, effective-from/to, 폐지·분할·통합 관계가 필요하다. 현 local universe의 310행만으로 query partition 완전성을 증명할 수 없다.
- API response의 source version/as-of identifier 또는 그 부재를 확인하는 공식 답변: 이것이 없으면 current retrieval과 historical release를 엄격히 분리해야 한다.

## 개념 불일치

### `totalCount` row completeness와 PK entity completeness

B memo는 raw table과 canonical table을 구분하는 방향은 맞지만, `unique PK == totalCount`와 “PK별 최신 current record 한 행”을 동시에 요구한다. 동일 PK의 상충 row가 합법적 변경이력일 수 있고 공식 정렬/수정시점이 없다면 “최신”을 고를 근거가 없다. 수정안은 다음과 같다.

- raw completeness: 각 partition의 성공 page raw row 합이 stable `totalCount`와 일치한다.
- page completeness: pageNo 연속, response pageNo 일치, premature empty/non-progress 없음.
- PK integrity: non-empty candidate PK 수, unique 수, exact duplicate, cross-page duplicate, conflicting duplicate를 별도 보고한다.
- canonicalization: exact byte/row duplicate만 원본 보존 후 제거할 수 있다. conflicting same-PK row는 공식 version/order field 없이는 collapse하지 않는다.
- official semantics가 `totalCount == unique permit PK`를 확인할 때만 unique equality를 추가 PASS gate로 승격한다.

### partition union과 query universe

`Nam ∪ Buk == Pohang`은 세 query가 같은 universe를 제공할 때만 의미가 있다. 포항시 query가 지원되지 않으면 남·북구의 공식 legal-dong universe별 partition completeness를 각각 증명하고, 두 구 union을 “정의된 포항 collection universe”로 명시해야 한다. `legal-dong union == gu query`도 gu-level unpartitioned query가 지원되고 동일 기준일·동일 상태범위를 반환할 때만 비교한다. 미지원 query는 `NOT_SUPPORTED_CROSSCHECK`이지 자동 data-collection FAIL은 아니며, 공식 universe 누락이나 설명 불가능 set 차이는 FAIL이다.

### current retrieval과 historical snapshot

사건일(`archPmsDay`, `realStcnsDay`, `useAprDay`)은 event date이고 retrieval vintage가 아니다. Phase287 완전수집은 “현재 조회된 원장에 기록된 과거 사건의 회고적 재구성”일 뿐이다. `totalCount`와 page hash가 run 중 안정적이어도 과거 공표 당시 정보집합을 복원하지 못한다.

## 누수 또는 사후선택 위험

- 완전 재수집 후 legacy 대비 구 share·연도·용도·면적 분포를 보는 것은 data-quality 영향감사로 허용되지만, 그 결과로 candidate window·event type·top-k·weight를 고르면 outcome을 직접 보지 않았더라도 재수집 데이터에 대한 사후 최적화가 된다. 영향감사 결과는 discovery-only로 동결해야 한다.
- 이미 폐기된 Phase285 F41 screen에 새 events를 조용히 덮어써 재실행하면, 같은 report/manifest 경로가 서로 다른 input을 가리키고 폐기값 계보가 사라진다. 새 Phase287 input과 impact report를 별도 경로로 유지해야 한다.
- 현행 원장의 과거 event date를 과거 origin에 사용하면 future revisions/late entries가 포함될 수 있어 vintage leakage다. historical archive가 없으면 rolling/OOS predictor로 쓰지 않는다.
- B2의 closed-register linkage를 이용해 현재 누락행을 취소로 사후 분류하면 상태 누수와 false linkage가 생긴다. 공식 key·상태시점이 없는 absence는 `unresolved`로 남긴다.
- 완전수집 분포를 본 뒤 비교도시·F41/F42·건축/토목 범위를 바꾸는 것도 route lock 전 discovery로만 허용되며 confirmatory candidate selection에는 사용할 수 없다.

## 필수 반증시험

1. **1000→100 pagination mock:** requested 1000, response effective 100, total 73,008에서 사전 page ceiling 없이 마지막 row까지 진행하고 raw count/PK diagnostics를 기록한다.
2. **row-vs-PK semantics mock:** total raw rows는 맞지만 같은 PK의 exact duplicate 및 conflicting row가 있는 경우, raw completeness와 PK integrity가 서로 다른 상태로 판정되고 conflict가 자동 collapse되지 않아야 한다.
3. **ordering drift mock:** totalCount는 고정된 채 page 사이 row가 이동·교체되는 경우 repeated/omitted PK와 종료 후 re-probe hash 차이를 검출해 PASS를 거부한다.
4. **early empty/repeat-only/5xx mock:** equality 전 empty page, 같은 last page 반복, 일시적 5xx와 terminal failure를 각각 retry/restart/FAIL로 구분한다.
5. **resume mutation mock:** 중단 후 동일 page raw hash가 바뀌거나 schema/total/query universe가 달라지면 cache를 혼합하지 않고 partition을 재시작한다.
6. **partition support test:** city/gu/unpartitioned query의 실제 지원 여부를 먼저 probe하고, 지원 query만 동일 retrieval window에서 legal-dong union과 set 비교한다. 미지원과 설명 불가 mismatch를 별도 status로 구분한다.
7. **boundary vintage test:** 공식 법정동 universe의 기준일·폐지코드를 적용하고 unknown/unassigned/overlap PK를 exception ledger에 남긴다.
8. **protection test:** Phase287 run 전후 legacy Phase52 raw/output, Phase279/285 artifacts, Phase45/277/282 protected artifacts의 SHA가 동일하고, 기존 nationwide staged 11개가 보존되는지 verifier가 확인한다.

## 수정 후 go/no-go

**수정 후 conditional go — Phase52 data-quality reingestion만 허용.** 다음 수정이 구현계약에 들어가야 한다.

- 새 `data/raw/phase287_buildinghub/<retrieval_run>/`, `data/processed/phase287_buildinghub_*`, `reports/phase287_buildinghub_complete_reingestion.md`에만 기록하고 legacy Phase52 output을 덮어쓰지 않는다.
- raw-row completeness와 PK-entity integrity를 분리한다. Official semantics 확인 전에는 `unique PK == totalCount` 단일 등식만으로 PASS/FAIL하지 않는다.
- query 지원 여부를 먼저 probe하고, 지원되는 동일-universe partition만 set reconciliation한다. 전체 query 미지원은 명시적 limitation, 공식 universe 누락·설명 불가 mismatch는 FAIL이다.
- total/page/order 안정성 검사를 통과해도 결과명은 `current_retrieval_with_consistency_checks`로 제한하고 historical vintage/atomic snapshot이라고 부르지 않는다.
- 기존 Phase52, Phase279, Phase285, Phase45/277/282 protected paths와 staged Phase267/268 11개를 수정·stage하지 않는다. Phase287 파일만 명시 pathspec으로 다룬다.

이 조건을 만족하면 pagination 수정·완전수집·legacy 영향감사에는 go다. Historical backtest, F41 performance claim, Phase279 교체, final cube 연결은 독립 actual·historical vintage·개념귀속·사전등록이 별도로 PASS할 때까지 **no-go**다.
