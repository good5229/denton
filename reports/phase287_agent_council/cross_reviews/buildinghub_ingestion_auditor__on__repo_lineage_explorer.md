## 상대 memo에서 가장 강한 주장

Agent A의 가장 강한 주장은 legacy 결함을 막연한 “pagination 문제”가 아니라 **정확한 코드 경로와 응답 metadata 불일치**로 닫았다는 점이다. 요청 `numOfRows=1000`을 page-count 분모로 사용한 코드, response body의 effective `numOfRows=100`, 실제 100개 item, response `pageNo` 미검증, retry 부재, 기존 verifier의 coverage 무검증을 하나의 계보로 연결했다. 특히 새 Phase287 경로를 legacy Phase52 raw/output과 분리하고, immutable input hash 없이는 downstream adapter가 읽지 못하게 하자는 격리 원칙은 재현성과 폐기값 추적에 직접 유효하다.

또한 “complete current snapshot”과 “historical vintage”를 분리하고, 완전 재수집 자체는 data-quality repair일 뿐 독립 성능검증이 아니라고 한 제한은 타당하다. 이는 코드 수정이 잘 되었더라도 연구 해석이 자동으로 개선되지는 않는다는 핵심 veto다.

## 가장 약한 증거

가장 약한 부분은 `received_unique(mgmPmsrgstPk) == totalCount`를 곧바로 complete gate로 제안하면서도, 같은 memo에서 `mgmPmsrgstPk`의 공식 cardinality와 변경·취소 semantics가 미확인이라고 인정한 점이다. API `totalCount`가 raw response row 수이고 같은 허가 PK가 합법적으로 복수 행을 가질 수 있다면, unique count equality는 원리상 성립하지 않는다. 반대로 현재 partial sample의 PK uniqueness는 관찰일 뿐 전수·전기간의 보장이 아니다. 따라서 먼저 `received_raw_rows == stable totalCount`를 검증하고, PK uniqueness를 별도 entity-quality gate로 분리해야 한다. 공식 semantics가 없는데 두 수를 같은 분모로 간주하면 새 verifier도 잘못된 PASS 또는 영구 FAIL을 만들 수 있다.

두 번째 약점은 포항 전체/남구/북구 query를 법정동 union과 대조하는 경로가 실제 API에서 동등한 query universe를 가진다는 runtime 또는 공식 명세 증거가 아직 없다는 점이다. `sigunguCd=47111/47113`은 일반구 query지만 “포항 전체”에 상응하는 하나의 시 코드를 API가 허용하는지는 별개다. 지원되지 않는 city query를 필수 equality로 두면 데이터 누락이 아니라 query capability 차이로 전체 run이 실패한다.

세 번째는 retry/resume를 요구하면서 정확한 재개 원자성이 약하다는 점이다. 단순히 cached page를 재사용하면 중단 전후 `totalCount`, ordering, schema 또는 행 내용이 달라진 mixed snapshot을 만들 수 있다. response hash 보존만으로는 서로 다른 retrieval window의 page 결합을 막지 못한다.

## 누락된 공식 source

- [국토교통부 건축HUB 건축인허가정보 서비스](https://www.data.go.kr/data/15136267/openapi.do)의 첨부 `OpenAPI활용가이드-_건축HUB_건축인허가_1.0.zip`: operation별 요청/응답 schema, `totalCount`, response `numOfRows`, PK 정의와 filter semantics를 hash와 함께 고정해야 한다. metadata landing page만으로 cardinality를 단정할 수 없다.
- [건축HUB Open API 소개](https://www.hub.go.kr/portal/psg/idx-intro-openApi.do): 인허가·건축물대장·폐쇄말소대장이 분리된 서비스라는 공식 근거다. Agent A의 상태/취소 논의에는 이 서비스 경계가 명시적으로 필요하다.
- [국토교통부 건축HUB 폐쇄말소대장정보 서비스](https://www.data.go.kr/data/15137093/openapi.do)와 첨부 PK 전환 규칙: 기본개요에서 사라진 행을 취소·폐쇄로 추정하지 않기 위한 공식 source다. 다만 폐쇄말소는 건축물대장 계열이므로 허가 취소와 동일한 상태표로 간주해서는 안 된다.
- 행정안전부 또는 국토교통부의 기준일 있는 법정동 코드 원장: `sigunguCd`, `bjdongCd`, 명칭, 시행/폐지일을 보존해야 현재 active-code universe와 historical event location을 구분할 수 있다.
- BuildingHUB PK 이전 전후 전환표: 포털이 PK 변경을 명시하므로 old/new system PK가 섞이는 경우 duplicate/conflict를 판정하는 공식 근거가 필요하다.

## 개념 불일치

1. **raw row completeness와 entity completeness:** `totalCount`는 API query가 반환하는 행 수이고 `mgmPmsrgstPk`는 추정 entity key다. 공식 cardinality 확인 전에는 `raw_rows == totalCount`, `nonempty_pk`, `unique_pk`, `duplicate_classification`을 별도 gate로 둬야 한다.
2. **query partition과 행정구역 모집단:** 법정동 union, 일반구 query, 시 전체 query가 같은 universe라는 보장은 없다. query capability, 코드 기준일, 미귀속·폐지동을 먼저 정의하지 않고 set equality를 요구하면 “partition mismatch”를 “수집 누락”으로 오분류한다.
3. **API 기본개요와 상태 이력:** 현재 basic-outline row는 허가 사건의 현행 표현이지 변경허가·취소·폐쇄의 완전 event log가 아니다. `crtnDay` 또는 과거 사건일을 revision timestamp나 당시 이용가능 시점으로 취급할 수 없다.
4. **완전 재수집과 F41 성능:** current snapshot의 전수 회수는 legacy truncation 영향감사를 가능하게 할 뿐 사업체 소재지 매출, 토목공사 coverage, historical as-of availability를 충족하지 않는다. R-B는 이 조건을 하나라도 우회해 numeric 후보선정으로 넘어가면 안 된다.

## 누수 또는 사후선택 위험

- Legacy downstream 경로에 complete-current data를 연결해 이미 열린 target에 대해 window, 용도, 면적/건수, top-project 처리 규칙을 다시 선택하면 data-quality audit가 후보 재탐색으로 변한다.
- 중단 후 resume하면서 서로 다른 API 상태의 page를 결합하면 미래 정정·행 추가가 과거 page와 섞인다. 이를 단일 snapshot으로 라벨링하면 revision leakage다.
- schema drift가 발생했을 때 새 필드가 “유용해 보인다”는 이유로 후보 feature에 포함하면 사후 family 확장이다. additive field는 raw 보존만 허용하고 preregistered canonical schema에는 자동 편입하지 않아야 한다.
- city/gu/legal-dong set difference를 결과에 유리하게 exception 처리하거나, 불일치 partition만 재수집해 aggregate share가 안정될 때 중단하면 outcome-aware stopping이다. exception taxonomy와 restart rule을 run 전 고정해야 한다.
- PK 충돌에서 “최신” 행을 `crtnDay`, page order 또는 면적값 기준으로 임의 선택하면 상태 semantics를 발명하게 된다. 공식 update timestamp가 없으면 conflict는 unresolved로 남겨야 한다.

## 필수 반증시험

1. **1000→100 pagination mock:** 요청 1000, 실제 100, `totalCount`가 큰 fixture에서 사전 page ceiling 없이 equality까지 진행하고 마지막 partial page까지 수집하는지 검증한다.
2. **raw/unique cardinality 분리:** (a) exact duplicate row, (b) 같은 PK·동일 내용, (c) 같은 PK·상충 내용, (d) 빈 PK를 각각 주입한다. raw equality와 entity gate가 서로 독립적으로 올바른 상태를 내야 한다.
3. **response metadata mismatch:** request `pageNo=n`인데 response `pageNo=n-1`, response `numOfRows`와 actual item count 불일치, `totalCount` 감소/증가를 주입한다. 모두 PASS가 아니라 `UNSTABLE_SOURCE` 또는 명시적 failure여야 한다.
4. **early-empty/repeat-page:** equality 전 empty page, 이전 page hash/PK set 반복, new unique PK 0인 non-progress page에서 중단하되 성공 처리하지 않는지 검증한다.
5. **retry taxonomy:** 5xx, timeout, resultCode 01/04/05, rate limit 22/23 후 bounded exponential backoff+jitter로 성공하는 경우와 terminal failure를 분리하고 retry count·elapsed·final status를 manifest에 남긴다.
6. **resume snapshot integrity:** page N 이후 중단한 fixture에서 동일 query/schema/total/page hashes면 resume PASS, total/schema/기존 page hash 중 하나라도 변하면 partition 전체 restart 또는 failure여야 한다. partial output은 atomic final manifest에 승격되지 않아야 한다.
7. **schema drift:** optional additive field는 새 schema fingerprint와 raw 보존 후 canonical extraction은 계속 가능하되 review flag를 남긴다. required field 삭제·타입 변경·PK field 결측은 즉시 FAIL이어야 한다.
8. **partition reconciliation:** 지원되는 query만 대상으로 Nam/Buk union과 legal-dong union의 PK set을 대조한다. overlap, 폐지동, 미귀속을 fixture로 주입하고 사전 정의 exception 외의 차이를 fail하도록 한다. 포항 city query가 미지원이면 이를 누락으로 만들지 않고 `LIMITED_PARTITION_COMPARABILITY`로 둔다.
9. **current-snapshot interpretation test:** 보고서·manifest·status에서 `historical vintage`, `as-of backtest`, `independent performance improvement` 같은 금지 표현이나 final-cube wiring이 발생하면 verifier가 실패해야 한다.

## 수정 후 go/no-go

**수정 후 R-A는 conditional go, R-B의 performance evaluation은 no-go다.** R-A는 다음 수정을 모두 반영해야 한다.

- 완전성 gate를 `received_raw_rows == stable totalCount`와 PK 품질 gate로 분리한다. 공식 문서가 `totalCount == unique permit entities`를 명시하고 실측까지 일치할 때에만 unique equality를 completeness gate로 승격한다.
- 실제 지원되는 partition universe를 diagnostic GET/공식 가이드로 먼저 잠그고, 지원되지 않는 city query는 `LIMITED_PARTITION_COMPARABILITY`로 명시한다.
- resume은 canonical query hash뿐 아니라 run ID, retrieval window, schema fingerprint, stable total, 기존 raw page hash가 모두 같은 경우에만 허용한다. mixed snapshot을 final artifact로 승격하지 않는다.
- additive schema drift와 breaking drift를 분리하고, required field/PK/type break만 hard fail한다. 새 필드는 후보 family에 자동 추가하지 않는다.
- output을 `current_snapshot_retrospective_reconstruction` 및 `data_quality_impact_audit_only`로 강제하고 legacy Phase52·downstream·protected output을 덮어쓰지 않는다.

R-B는 complete collection이 PASS하더라도 공식 historical vintage, 독립 outcome, production-boundary/공간귀속 gate가 모두 별도 통과하기 전까지 numeric 성능평가와 후보 채택을 해서는 안 된다. 폐기된 target을 다시 보며 rule을 바꾸는 adapter라면 즉시 no-go다.
