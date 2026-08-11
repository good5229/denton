## 새 증거

- `run_id=phase287_buildinghub_20260811T141817`은 2026-08-11 05:18:18~05:23:19 UTC에 실행된 **current retrieval**이다. 실행 manifest가 이를 `current_retrieval_with_consistency_checks`, `current_snapshot_retrospective_reconstruction`, `historical_vintage=false`, `atomic_snapshot=false`로 정확히 라벨링했다.
- frozen partition universe는 257개 법정동 partition이고 SHA-256은 `407726b3bc5d55e9f285972b4c661dd8600c9d5c4f290aaa870b6de9f49afcd8`이다. 다만 universe 상태는 `LIMITED_EFFECTIVE_DATE`다.
- 867개 수집 page에서 raw 73,008행을 보존했다. 공식 API가 `numOfRows=1000` 요청에도 실제 100행을 반환하는 것을 page manifest가 requested/response/actual count로 분리했고, supported partition마다 누적 raw rows와 stable response `totalCount`가 일치한다.
- page manifest에는 canonical query와 hash, universe/source version, 요청·응답 page number/size, `totalCount`, 누적 raw rows, page PK 진단, raw path/SHA-256, schema fingerprint, HTTP/result metadata, retrieval 시작·종료시각, retry count와 terminal status가 있다. attempt별 raw response와 `attempts.jsonl`, checkpoint도 별도 보존되어 기존 Phase52 manifest보다 byte provenance가 실질적으로 강화됐다.
- raw run은 2,255개 파일의 집합 hash `15f4bcabf413e3c115a2bf6b6af4946ccfd11835414a1975e813b96e626ae5c8`로 봉인됐다. page manifest와 coverage audit hash도 execution manifest에 기록됐다.
- selected-page reprobe는 관측된 page PK set의 안정성을 지지한다. 그러나 관측된 raw count·nonempty PK·unique PK의 일치는 공식 entity cardinality 또는 공식 PK 정의로 승격되지 않았고, terminal verdict가 `LIMITED_PK_SEMANTICS`로 유지됐다.
- verifier PASS는 위 manifest/raw/hash/coverage 및 fail-closed 상태의 내부 일관성 PASS다. 공식 `totalCount` 의미, PK 계약, partition 유효기간, historical vintage 또는 atomic snapshot PASS가 아니다.
- manifest상 target outcome은 열리지 않았고 performance evaluation은 승인되지 않았으며 final cube 연결은 false다. protected paths와 기존 staged 11개는 pre/post 동일하다.

## 이전 권고 유지/수정

**부분 수정하되 핵심 권고는 유지한다.** 이전의 “기존 Phase52 pagination completeness를 입증할 수 없음”은 이제 다음으로 좁힌다.

- **수정:** frozen 257-partition query universe 안에서, 이 current retrieval의 raw-row pagination coverage와 byte-level 재현성은 PASS로 볼 수 있다. legacy undercollection 결함을 그대로 반복한 상태는 아니다.
- **유지:** 공식 PK/`totalCount` 의미론과 partition effective date가 해결되지 않았으므로 entity-level “완전 재수집”은 `LIMITED_PK_SEMANTICS`다.
- **유지:** 이 run은 historical release도 atomic snapshot도 아니므로 과거 forecast-origin feature, confirmatory 성능 근거 또는 final cube input으로 사용하는 것은 no-go다. Route Q의 data-quality repair evidence로만 허용한다.

## 수정 이유

새 collector는 기존에 없던 raw response bytes, page/attempt ledger, canonical query, retrieval timestamp, schema fingerprint, retry/checkpoint 및 aggregate hash를 남겼다. 실제 반환 page size를 신뢰해 pagination했고 raw rows와 stable `totalCount`를 partition별로 대조했으므로, “무엇을 언제 어떤 query로 받았는가”는 상당 부분 재현 가능해졌다.

반면 provenance가 좋아진 것과 source semantics가 확인된 것은 다르다. 현재 equality는 API 관측사실일 뿐, `totalCount`가 허가건·대장행·현재상태 entity 중 무엇의 cardinality인지, 사용한 PK가 공식적으로 유일하고 시간에 안정적인지, 변경·취소·폐쇄·PK 전환이 어떤 행 모델을 만드는지에 대한 공식 계약이 없다. 또한 5분여에 걸친 multi-request collection은 response version/ETag/as-of token이 없어 동시 갱신이 없었다고 증명할 수 없다. 법정동 universe hash도 목록의 byte 상태를 고정할 뿐 각 코드의 `valid_from/valid_to`를 증명하지 않는다.

따라서 verifier PASS는 collector의 정직한 fail-closed 구현을 지지하지만, terminal limitation을 해제하지 않는다. event date가 과거라는 이유로 2026-08-11 retrieval을 과거 당시 이용 가능 vintage로 바꿀 수도 없다.

## 현재 가장 큰 blocker

가장 큰 blocker는 **공식 source contract의 부재**다. 구체적으로 다음이 하나의 결합 gate로 남는다.

- `getApBasisOulnInfo.totalCount`의 공식 cardinality 정의
- 공식 PK 또는 composite key의 정확한 열, 유일성 범위와 변경 안정성
- 변경·취소·폐쇄·중복·PK 전환의 row lifecycle 의미
- 257개 법정동 partition의 공식 `valid_from/valid_to`와 폐지·신설 code 처리
- 한 run을 원자적으로 묶는 response version/as-of token 또는 historical release archive

앞의 네 항목이 없으면 current snapshot entity completeness를 PASS로 올릴 수 없고, 마지막 항목이 없으면 historical real-time claim은 어떤 경우에도 PASS가 아니다.

## 다음 단일 작업

**국토교통부/건축HUB에 위 source contract를 하나의 공식 질의서로 제출하고, 회신 원문을 byte-preserved evidence로 동결한다.** 질의서는 endpoint와 실제 관측 예시를 명시해 `totalCount`, official PK, lifecycle, partition effective dates, snapshot/version/archive 가능 여부를 각각 답하도록 해야 한다. 회신에는 수신시각, 기관·담당부서, reference/release/revision date, attachment/header, encoding/license, raw SHA-256을 기록한다.

공식 회신 전에는 현재 `LIMITED_PK_SEMANTICS`를 유지한다. 회신이 current entity semantics만 해결하면 entity-completeness verifier를 재판정하되 historical 사용은 계속 금지하고, as-of/historical archive까지 제공될 때만 별도 preregistered vintage gate를 검토한다.
