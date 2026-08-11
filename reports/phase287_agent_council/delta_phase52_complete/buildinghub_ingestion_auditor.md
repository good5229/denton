## 새 증거

- Run `phase287_buildinghub_20260811T141817`은 포항 남·북구의 현재 법정동 universe 257개 partition을 867 pages로 수집했다.
- 전체 raw rows, stable rows, unique `mgmPmsrgstPk`가 모두 73,008로 일치했다. 남구 42,910, 북구 30,098이며 두 구의 합도 전체와 일치한다.
- 빈 PK, exact duplicate, conflicting duplicate가 모두 0이었다. 257개 partition 재조회에서도 `totalCount`가 안정적으로 재현됐다.
- requested page size가 아니라 실제 응답과 누적 row/PK를 기준으로 종료했으며, Phase52의 조기 pagination 종료 결함은 이번 run에서 재현되지 않았다.
- 포항시 단일 unpartitioned query와 general-gu-only query는 API에서 지원되지 않았다. 따라서 이번 source의 실제 수집 universe는 **공식 법정동 코드 목록을 사용한 257개 partition union**이다. 지원되지 않는 상위 query와의 set equality는 complete gate로 사용할 수 없다.
- 법정동 코드의 effective-date coverage는 `LIMITED`다. 이번 73,008행은 현재 코드 universe에 대한 current snapshot의 완전 수집으로는 강한 증거지만, 폐지·분동 전 historical code까지 포함한 사건시점 universe의 완전성을 뜻하지 않는다.
- `totalCount`와 `mgmPmsrgstPk` cardinality의 공식 의미는 아직 확인되지 않았다. 관찰상 raw/stable/unique가 일치하지만, 공식 계약이 없어 terminal status는 `LIMITED_PK_SEMANTICS`다.
- Phase287 verifier는 PASS했고 protected outputs 및 기존 Phase267/268 staged 변경은 불변이다. 이 PASS는 구현된 수집·manifest·불변성 계약을 검증한 것이며, 미확인 공식 PK 의미를 해소했다는 뜻은 아니다.

## 이전 권고 유지/수정

이전의 “B1 conditional go, historical-vintage/F41-performance claim no-go”를 다음과 같이 수정한다.

- **수집 구현과 current-universe completeness:** `GO — technically completed`. 요청 page size 의존을 제거했고, raw/stable/unique equality, duplicate/conflict 0, 전 partition stable reprobe로 기존 pagination 결함을 실질적으로 수정했다.
- **공식 entity-completeness 판정:** `LIMITED_PK_SEMANTICS` 유지. 관찰된 PK uniqueness는 매우 강하지만, `totalCount`가 unique permit entities를 의미한다는 공식 정의를 대신하지 않는다.
- **공간·시점 coverage:** `LIMITED_EFFECTIVE_DATE`. 257개 current legal-dong partition union에는 complete라는 표현을 허용하되, “포항의 모든 historical permit entity” 또는 “사건 당시 행정구역 universe”라는 표현은 금지한다.
- **해석:** `current_snapshot_retrospective_reconstruction`과 `data_quality_impact_audit_only`를 계속 강제한다. historical as-of backtest, 독립 성능개선, candidate 채택, Phase279/final-cube 변경은 여전히 no-go다.
- **partition gate:** unsupported city/gu query는 실패가 아니라 공식 API capability 제한으로 기록한다. verifier는 257개 legal-dong union 내부 완전성을 gate로 사용하고, 존재하지 않는 상위 query 대조를 요구하지 않아야 한다.

## 수정 이유

이전에는 새 pagination이 실제 source에서 끝까지 진행되는지, retry/resume 뒤에도 동일 snapshot을 유지하는지, 중복 PK가 존재하는지 알 수 없었다. 이번 run은 73,008 raw/stable/unique equality와 전 partition reprobe 안정성을 보여 이 구현 위험을 크게 해소했다. 특히 legacy partial collection과 달리 수집 종료가 requested `numOfRows`가 아니라 actual response와 누적 cardinality에 의해 결정됐다는 점은 P0 수정 완료의 직접 증거다.

다만 empirical equality와 공식 semantics는 다른 주장이다. 동일한 숫자 세 개가 한 번 일치해도 API 공급자가 `totalCount`를 raw rows, current records, permit registers 또는 다른 단위 중 무엇으로 정의했는지는 확정되지 않는다. 또한 current legal-dong universe로 과거 사건일 행을 회수한 것은 historical code universe 또는 당시 공개 vintage를 복구한 것이 아니다. 그러므로 verifier PASS와 terminal LIMITED가 동시에 성립하는 현재 판정이 적절하다.

## 현재 가장 큰 blocker

가장 큰 blocker는 **`totalCount`와 `mgmPmsrgstPk`의 공식 cardinality·변경 생애주기 정의 부재**다. 필요한 답은 다음과 같다.

1. `getApBasisOulnInfo.totalCount`는 raw response rows인가, distinct `mgmPmsrgstPk`인가.
2. 하나의 허가에 변경허가·정정·취소가 발생하면 PK가 유지, 추가, 교체 또는 삭제되는가.
3. 기존 시스템→건축HUB PK 전환 뒤 old/new PK 중복 가능성이 있는가.
4. 현재 active legal-dong query가 폐지 법정동의 과거 허가를 포함하는지, 별도 폐지코드 query가 필요한가.
5. 기본개요에서 제외된 행과 폐쇄말소대장·허가취소 상태 사이에 공식 linkage가 있는가.

이 blocker가 남아 있어도 pagination bug 수정과 current-universe raw collection은 완료로 인정할 수 있다. 그러나 entity-level completeness, historical coverage, 상태 보존성을 PASS로 승격하거나 downstream 성능실험에 사용하는 것은 허용할 수 없다.

## 다음 단일 작업

국토교통부/건축HUB에 **PK·totalCount·폐지코드 의미를 묶은 단일 공식 질의**를 제출하고, 답변 전에는 terminal `LIMITED_PK_SEMANTICS`를 유지한다. 질의에는 endpoint, run ID, 한 partition의 `totalCount/raw/unique` 일치 사례만 포함하고 API key·target actual·성능값은 포함하지 않는다. 최소 요청 항목은 `totalCount` 정의, `mgmPmsrgstPk` cardinality/변경 규칙, old→new PK 전환표, 폐지 법정동 조회 규칙이다. 공식 활용가이드 또는 서면 답변을 확보하면 원문 SHA와 확인시각을 source ledger에 추가한 뒤 verifier의 semantic gate만 재판정한다.
