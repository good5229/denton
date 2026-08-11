## 새 증거

`phase287_buildinghub_20260811T141817`은 legacy Phase52와 분리된 raw run, page manifest, coverage audit, execution manifest를 남겼다. 257개 법정동 partition의 867쪽에서 raw=stable `totalCount`=unique PK=73,008행을 얻었고, 남구 42,910행(113 partition), 북구 30,098행(144 partition)이다. missing PK, exact/cross-page duplicate, conflicting same-PK는 모두 0이며, 선택 페이지 재probe도 안정적이었다.

이는 Round 0에서 지적한 requested `numOfRows`와 실제 response page size의 혼동을 새 collector가 순차 pagination과 response metadata/page hash/PK 진단으로 차단했음을 뒷받침한다. 테스트는 1000 요청/100 반환, raw-row와 PK cardinality 분리, retry·early-empty·repeat/non-progress, drift, schema, resume mutation, partition reconciliation을 다룬다. 독립 verifier는 PASS했고 legacy·protected hashes와 기존 staged 11개가 변하지 않았음을 확인했다.

다만 city 및 unpartitioned general-gu query는 nonempty legal-dong universe에 0건을 반환하여 `NOT_SUPPORTED_CROSSCHECK`로 기록됐다. 법정동 universe의 effective date도 `LIMITED_EFFECTIVE_DATE`다. 실행본은 `current_retrieval_with_consistency_checks` 및 `current_snapshot_retrospective_reconstruction`으로 한정되고, historical vintage·atomic snapshot·performance evaluation·target outcome·final cube는 모두 false다.

## 이전 권고 유지/수정

유지: Phase52는 data-quality repair만 conditional go이고, 성능평가·F41 재평가·Phase279/final-cube 연결은 no-go다. raw-row completeness와 PK entity integrity를 분리하고, legacy output을 덮어쓰지 말며, 현행 조회본을 historical vintage로 부르지 말아야 한다는 A↔B 권고와 Sol Round 2 결정도 유지한다.

수정: 이제 “수집이 미완료”가 아니라 “지원된 법정동 partition에 대한 raw-row retrieval은 완결”로 기록한다. 그러나 Goal이 요구한 unique-row 완전성 PASS는 아니다. 관측된 `unique PK == totalCount`는 257 partition에서 성립하지만 공식 `totalCount` 단위와 `mgmPmsrgstPk`의 entity/version cardinality가 확인되지 않아 terminal verdict는 정확히 `LIMITED_PK_SEMANTICS`여야 한다. city/gu equality 역시 필수 FAIL이 아니라 `NOT_SUPPORTED_CROSSCHECK` limitation으로 유지한다.

## 수정 이유

새 증거는 기존의 pagination 결함과 provenance/retry/resume 공백을 실질적으로 해소했다. 특히 73,008 raw rows가 모든 stable partition total과 일치하고, 재probe와 verifier가 통과했으므로 legacy 부분수집의 영향감사를 위한 현재 조회 원장은 재현 가능하게 보존됐다.

반대로 관측상 PK가 중복되지 않았다는 사실은 공식 PK 의미를 증명하지 않는다. `totalCount`가 API raw row 수인지 unique permit entity 수인지, 같은 PK의 변경·정정 행이 합법적으로 복수일 수 있는지에 대한 문서 근거가 없다. 그 상태에서 equality를 entity-completeness PASS로 승격하거나 rows를 canonicalize하면 A↔B가 경고한 잘못된 PASS/영구 FAIL 또는 임의 최신행 선택 위험을 다시 만든다. city/gu 0건과 effective-date 없는 universe도 legal-dong raw retrieval 자체의 결손으로 재분류할 근거는 없다.

## 현재 가장 큰 blocker

공식 `totalCount`↔`mgmPmsrgstPk` cardinality/변경 semantics 부재다. 따라서 완전한 raw-row retrieval과 관측된 unique equality가 있어도 Goal의 entity-level complete-reingestion PASS를 선언할 수 없다. 이 blocker는 performance route의 H1, historical vintage, production-boundary/공간귀속 실패를 해소하지도 않는다.

## 다음 단일 작업

BuildingHUB의 해당 operation 활용가이드 또는 서면 source 답변을 확보·hash하여 `totalCount`의 단위, `mgmPmsrgstPk`의 uniqueness/변경·정정 cardinality, ordering/version 규칙을 판정하라. 그 문서가 unique permit entity equality를 명시하고 실행 관측과 합치할 때만 별도 verifier checkpoint에서 PK gate 승격 여부를 검토한다. 문서가 없거나 불일치하면 현 `LIMITED_PK_SEMANTICS`를 유지하고 performance 작업으로 전환하지 않는다.
