# Cross-review: validation_preregistration_auditor → data_provenance_vintage_guard

## 상대 memo에서 가장 강한 주장

- J의 가장 강한 주장은 **reference date, release date, revision date, retrieval date와 historical vintage를 분리해야 한다**는 것이다. 특히 current BuildingHUB snapshot의 과거 event date가 prediction cutoff 당시 실제로 이용 가능했던 byte release를 뜻하지 않는다는 판정은 Phase287의 t+1/future leakage 차단과 직접 연결된다.
- `local_file`이 있을 때만 현재 byte의 SHA-256을 기록하고, 공식 연파일·current API·catalog·local discovery artifact의 증거 등급을 나누려는 enum은 유용하다. 공식 service polygon/fraction 없는 시설 소재지 귀속을 금지한 것도 source provenance와 spatial concept를 함께 본 강한 gate다.
- J가 Phase279 target-bearing input과 성능 output을 열거나 hash하지 않았다고 명시한 점은 Agent I skeleton의 `route_lock_status=NOT_LOCKED`, `preregistration_status=SKELETON_NOT_CONFIRMATORY`, H1+Sol lock 이전 수치평가 금지와 방향이 일치한다.
- Route P와 Q의 구분도 타당하다. cutoff 이전 release를 입증할 수 없는 current snapshot은 데이터 품질·coverage 감사에는 쓸 수 있어도 confirmatory historical prediction evidence에는 쓸 수 없다.

## 가장 약한 증거

- J memo는 “ledger enum”과 결론을 제시하지만 실제 ledger row, local path, source별 SHA-256, 계산 명령, 계산 시각, verifier 결과를 포함하지 않는다. 따라서 Phase286 연파일의 hash가 모두 일치했다는 주장은 이 memo만으로 독립 재현할 수 없다.
- “target actual 파일을 열거나 hash하지 않았다”는 자기진술은 blindness 증거가 아니다. 어떤 사용자·process가 언제 어떤 path에 접근했는지, 접근 실패도 기록되는지, holdout이 별도 권한/보관자 아래 봉인됐는지 보여주는 append-only access log가 없다.
- `accessed_at`을 ledger 작성 시각으로 정의했지만 최초 다운로드·최초 열람·최초 hash·최초 schema inspection 시각은 복원하지 못한다. 사후 작성 ledger는 preregistration 이전 무노출을 소급 증명할 수 없다.
- 현재 파일 hash는 그 byte의 동일성만 증명한다. 그 파일이 공식 endpoint에서 어떤 canonical query로 완전 수집됐는지, official release였는지, 이전에 target 선택에 쓰이지 않았는지, API `totalCount`와 완전한지는 증명하지 않는다.
- 공식 portal의 페이지 수정일은 dataset-level current metadata일 수 있다. record별 availability 또는 cutoff 당시 release 상태와 동일하다는 증거가 없고, current URL을 다시 호출해 얻은 response도 historical vintage가 아니다.
- schema drift 위험을 지적했지만 source별 canonical field map, required/optional field fingerprint, 허용 변환, unit/encoding regression test와 unexpected-field fail 조건은 아직 제시되지 않았다.
- preregistration hash를 요구했지만 canonicalization, self-hash 처리, frozen analysis commit과 preregistration lock commit의 순서, amendment 전후 hash chain을 실제로 검증하는 절차가 memo에는 없다.

## 누락된 공식 source

- 포항 일반구×KSIC 중분류 사업체조사 outcome의 공식 table/file identifier, 조사모집단, KSIC revision, 매출 정의·단위, suppression 규칙, 확정/잠정 구분, 최초 release·revision 이력, license 및 공식 archive 정책이 필요하다.
- KOSIS 후보는 current metadata API만이 아니라 표별 공표·정정 이력과 과거 release 보존 정책을 보여주는 공식 문서 또는 archived release가 필요하다. 삭제된 과거 metadata가 보이지 않는다는 설명만으로 cutoff vintage를 만들 수 없다.
- MDIS 후보는 조사명 catalog를 넘어 실제 인가용 변수목록, 일반구 식별 가능 수준, 산업·매출 변수 정의, 신청·승인·추출 ID, 비밀보호/반출 심사 결과, 추출시각, revision policy의 공식 기록이 필요하다.
- BuildingHUB는 endpoint/version, pagination semantics, `totalCount`와 stable PK 정의, 수정·취소·말소의 반영 규칙, 과거 snapshot/archive 제공 여부를 설명하는 공식 명세 또는 기관 회신이 필요하다.
- spatial evidence는 SGIS boundary year만으로 부족하다. 통계 reference year에 적용되는 일반구 법적 유효기간, code change/crosswalk, geometry version/hash와 route별 공식 service-area 또는 activity-location 귀속 원문이 필요하다.
- 각 official source의 이용조건과 재배포/원문보존 허용범위가 필요하다. license 문자열만 적는 것으로 raw byte 보존의 적법성과 재현 가능성이 자동 증명되지는 않는다.

## 개념 불일치

- **Reference date ≠ release date ≠ retrieval date ≠ revision date.** 이 네 시점을 한 `accessed_at` 또는 portal modified date로 대체하면 real-time availability를 판정할 수 없다.
- **Event history ≠ historical vintage.** current snapshot에 과거 허가일·시설연도가 있어도 당시 forecaster가 보았던 record 상태와 byte를 복원하지 못하면 pseudo-vintage다.
- **Hash integrity ≠ official authenticity/completeness/blindness.** SHA-256 일치는 현재 local byte가 변하지 않았음을 뜻할 뿐, 공식 source provenance, pagination 완전성 또는 analyst 무열람을 뜻하지 않는다.
- **Schema sameness ≠ semantic sameness.** 열 이름과 개수가 같아도 KSIC revision, 단위, 모집단, status 정의, suppression이 달라질 수 있다. 반대로 encoding/열 수 변화만으로 semantic incompatibility라고 단정해서도 안 되며 공식 logical-field mapping이 필요하다.
- **Facility/worksite geography ≠ business-location sales geography.** 공식 파일이라는 사실은 target과의 공간 생산경계를 정합하게 만들지 않는다. mapping provenance와 conceptual attribution gate는 별도 PASS여야 한다.
- **Source availability ≠ independent outcome availability.** catalog나 제한접근 가능성은 H1 PASS가 아니다. 필요한 cell이 실제 승인·suppression 후 남고, holdout이 outcome-blind하게 봉인됐다는 증거가 있어야 한다.

## 누수 또는 사후선택 위험

- J의 self-attestation만으로는 과거 agent, script, notebook, shell command 또는 생성 보고서가 target을 읽었는지 배제할 수 없다. 이미 열린 outcome의 hash를 나중에 계산해도 새 holdout blindness가 생기지 않는다.
- key-only/header-only inspection도 row count, suppression pattern, city-year availability를 노출한다. 이 metadata를 도시선택에 쓸 항목과 금지할 항목을 preregistration 전에 열거하고, 값 열 접근과 분리된 reader를 사용해야 한다.
- source registry에 후보를 추가·삭제한 시각과 사유가 없으면 availability 또는 schema를 본 뒤 유리한 city/year/source만 남기는 사후선택이 가능하다. 모든 조사 source와 실패 상태를 append-only로 보존해야 한다.
- historical vintage가 없는 route를 discovery로 사용한 뒤 그 결과에 따라 Route P/Q 또는 sector를 고르면 route-level leakage다. Sol route lock은 indicator discovery 결과의 허용 범위와 candidate budget까지 포함하고 target 개봉 전에 끝나야 한다.
- holdout source의 release/hash를 평가 환경에서 직접 생성하면 동일 process가 값도 읽을 수 있다. 가능한 경우 독립 custodian 또는 최소권한 자동화가 hash/key manifest를 만들고 evaluator에게는 lock 전 값 read 권한을 주지 않아야 한다.
- schema 오류를 이유로 amendment할 때 target을 이미 열었는지 입증하지 못하면 window·mapping·missingness 변경을 기술 수정으로 가장할 수 있다. amendment에는 실제 시각, access 상태, 이전/새 hash, 승인자와 disposition이 필요하며 backdating을 금지해야 한다.

## 필수 반증시험

1. **Blindness/access test:** holdout path와 값 열을 별도 권한 또는 독립 custodian 아래 봉인하고, `actor/process`, command 또는 executable hash, path/source ID, access mode, success/failure, timestamp, prereg status를 append-only log로 남긴다. route lock 전 성공한 value read가 하나라도 있거나 log coverage를 증명하지 못하면 H2 FAIL이다.
2. **Cutoff-vintage test:** 각 holdout과 indicator에 대해 prediction cutoff, official release timestamp, revision timestamp, retrieved byte hash를 연결한다. cutoff 뒤 release된 candidate input이 하나라도 있거나 cutoff 당시 byte/archive를 재현하지 못하면 historical route를 reject한다.
3. **Independent byte reproduction:** clean environment에서 canonical URL/query 또는 archived official file로 다시 확보해 manifest SHA-256과 비교한다. 동일 URL이 다른 byte를 반환하면 retrieval별 raw 보존과 official revision 설명 없이는 reproducibility PASS를 금지한다.
4. **Hash-tamper test:** raw byte, canonical query, mapping, schema fingerprint, candidate registry 또는 preregistration 중 하나를 한 byte 바꿨을 때 pre-run verifier가 반드시 중단해야 한다. URL·filename만 같은 경우를 PASS시키면 실패다.
5. **Schema-drift test:** 모든 허용 vintage에 대해 required field set, logical type, unit, encoding, status enum과 semantic mapping을 검증한다. unknown column/status, unit change, duplicate key, unmapped field가 하나라도 있으면 자동 fail하고 묵시적 coercion을 금지한다.
6. **Completeness test:** API route는 partition별 canonical query, raw pages, page hash, actual returned count, stable unique PK와 official `totalCount`를 대조한다. hash가 모두 있어도 `received_unique_rows != totalCount`, duplicate, 조기 빈 page가 있으면 completeness FAIL이다.
7. **Prereg freeze test:** Agent I skeleton의 모든 `PENDING`을 해소하고 canonical sentinel 방식의 prereg hash, source/key/candidate hashes, frozen analysis commit을 기록한 뒤 평가 직전에 전부 재검증한다. circular self-hash 또는 미기록 field가 있으면 실행 금지다.
8. **Amendment test:** lock 후 의도적으로 schema mismatch를 발생시켜 append-only amendment row와 old/new hash chain이 생성되는지 확인한다. target access 후 substantive amendment가 허용되거나 기존 row 수정·삭제가 가능하면 confirmatory workflow FAIL이다.
9. **Negative provenance control:** current snapshot의 과거 event date만 가진 source를 verifier에 넣었을 때 `historical_vintage_available=yes`가 되지 않아야 한다. portal modified date만으로 cutoff PASS가 되면 실패다.

## 수정 후 go/no-go

**현재는 no-go.** J memo는 위험을 정확히 식별했지만 실제 source ledger rows, 독립 access log, official release archive, canonical query/raw-page linkage, schema fingerprints, frozen hashes/commit, preregistration hash와 append-only amendment chain을 아직 증명하지 않는다. 따라서 H1 outcome availability, H2 blindness, H5 temporal vintage, H10 reproducibility를 PASS로 올릴 수 없으며 numerical performance/evaluation은 금지한다.

수정 후에도 go는 조건부다. 위 반증시험이 모두 PASS하고, official outcome과 indicator가 cutoff 이전 release로 봉인되며, Agent I skeleton의 `PENDING`이 target 무열람 상태에서 해소되고 Sol이 단 하나의 route를 lock한 경우에만 one-shot confirmatory evaluation을 허용한다. 하나라도 실패하면 Route Q의 데이터 품질 복구/공식 자료 요청으로 제한하고 성능 주장·route pivot·final cube 연결은 no-go다.
