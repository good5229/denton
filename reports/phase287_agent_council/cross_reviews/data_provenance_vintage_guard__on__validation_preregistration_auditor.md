## 상대 memo에서 가장 강한 주장

I memo와 preregistration skeleton의 가장 강한 부분은 현재 문서를 명시적으로 `SKELETON_NOT_CONFIRMATORY`로 규정하고, H1 PASS와 단일 Sol route lock 전에는 numerical evaluation을 금지하며, 모든 hash와 commit이 `PENDING`인 상태를 confirmatory evidence로 소급 사용하지 못하게 한 점이다. 특히 다음은 provenance 원칙과 잘 맞는다.

- source, key, candidate, preregistration 및 analysis code를 outcome 개봉 전에 순서대로 동결한다.
- preregistration 자기 hash의 순환성을 `HASH_EXCLUDED_SENTINEL` canonicalization으로 해결하려 한다.
- 평가 직전 frozen commit과 모든 manifest hash를 다시 검증하고 하나라도 다르면 실행하지 않는다.
- lock 이후 amendment를 target 미열람 상태로 제한하고 이전/새 hash와 승인자를 append-only log에 남긴다.
- current snapshot의 과거 event date를 true historical vintage로 부르지 않으며, 각 forecast origin 당시 공개된 release만 허용한다.

따라서 skeleton은 “아직 lock되지 않았다”는 상태표현에는 정직하다. 문제는 이 원칙들이 현재 자동 검증 가능한 증거계약으로 충분히 구체화되지 않았다는 점이다.

## 가장 약한 증거

1. **Frozen commit은 아직 재현성 봉인이 아니다.** `frozen_analysis_commit` 필드만 있고, full 40-character commit, tree hash, clean-worktree 상태, 실행 파일 목록, Git 밖의 ignored/untracked input, interpreter/container hash를 함께 묶는 lock receipt가 없다. 특히 `data/`가 Git ignore 대상이면 commit만으로 raw/source bytes를 복원할 수 없다.
2. **Hash 절차가 서술일 뿐 executable contract가 아니다.** UTF-8/LF와 sentinel 치환은 제안했지만 canonicalizer/verifier의 경로·hash·정확한 명령·실패조건과 golden test가 없다. CSV 정렬, BOM, Unicode normalization, JSON key order, newline 차이를 어느 층에서 byte drift로 보고 어느 층에서 semantic equivalence로 보는지도 고정되지 않았다.
3. **Outcome access log가 증거로 정의되지 않았다.** “outcome 무열람/access log 확인”은 있으나 `actor, process, command, opened_path, access_mode, timestamp, purpose, result, target_classification, prior_access_status` schema, 수집 주체, 허용목록, tamper protection이 없다. 자기신고만으로 holdout 무노출을 입증할 수 없다.
4. **Value-blind key manifest가 target-bearing file과 분리되지 않았다.** skeleton은 Phase279 target-bearing input에서 식별 열만 읽겠다고 하지만, 어떤 versioned script가 정확히 어떤 열만 projection하고 stdout/stderr/cache에 무엇을 남기는지 고정하지 않았다. key count와 missingness/suppression completeness가 split eligibility에 영향을 주는 순간, 값 비노출과 outcome-informed selection의 경계도 모호해진다.
5. **Source/revision drift는 hash mismatch stop만으로 부족하다.** 동일 URL의 portal 수정일, attachment ID, release status, provisional/final 상태, schema/KSIC 변경을 언제 재조회하고 무엇과 비교할지 없다. URL이 같고 bytes가 달라진 경우뿐 아니라 URL이 바뀌거나 source가 철회된 경우의 disposition도 없다.
6. **Amendment log는 일반 Markdown 표라 append-only가 아니다.** 과거 행 수정·삭제와 backdating을 막는 hash chain, 별도 commit/receipt, monotonic timestamp source가 없다. 승인자 문자열만으로 실제 승인 시점과 target access 이전임을 검증할 수 없다.
7. **Real-time vintage 계약의 cutoff가 불완전하다.** `release_date`만으로는 공표 시각·timezone·forecast origin 시각, 장중/일중 접근 가능성, provisional/final 허용 규칙, 수정본의 as-of 상태가 정해지지 않는다. annual date만 맞아도 future revision이 섞일 수 있다.

## 누락된 공식 source

- Outcome별 KOSIS `table_id/stat_id`, 통계설명 API의 조사대상·공표범위·적용분류·공표시기, 목록 API의 `SEND_DE`, 원 attachment 또는 API response bytes가 route lock receipt에 필요하다. current metadata만으로 과거 metadata state를 복원할 수 없으면 `historical_vintage_available=unknown` 또는 `no`로 내려야 한다.
- MDIS route라면 조사목록 URL만으로 부족하다. 신청 ID, 승인 범위, extract ID, 추출시각, 적용 disclosure control, 반출승인 receipt, codebook/KSIC revision, revision policy를 공식 증빙으로 보존해야 한다.
- 공간귀속에는 SGIS의 `boundary_reference_year, adm_cd, adm_nm, geometry, CRS` 원응답과 hash, 행정구역 유효기간 및 source-to-boundary code crosswalk가 필요하다. API 문서 hash만으로 실제 사용 geometry를 동결할 수 없다.
- 포항 사업체조사 route에는 게시물/attachment별 reference period, registration/revision timestamp, 공식 population definition, unit, suppression rule, license, encoding과 raw attachment hash가 필요하다.
- BuildingHUB route에는 건축인허가 API뿐 아니라 폐쇄말소대장/PK 전환 metadata, 호출 당시 portal modified date, canonical query, raw page response 및 HTTP metadata가 필요하다. current snapshot을 historical release로 승격할 공식 archive가 없으면 confirmatory real-time route에서 제외해야 한다.
- F37 route에는 시설 listing이 아니라 공식 처리구역 도형 또는 facility×year×general-gu의 served population/generated volume/service fraction 원문이 필요하다.

## 개념 불일치

- **Git identity ≠ data identity.** commit은 tracked tree를 식별하지만 ignored/untracked raw files, API response, restricted extract의 byte 상태를 식별하지 않는다. frozen commit과 input manifest는 별도이면서 상호 참조돼야 한다.
- **Reference period ≠ release ≠ retrieval ≠ revision ≠ vintage.** 현재 manifest schema는 이 필드를 갖지만 real-time eligibility는 `available_at <= forecast_origin`과 “그 시점에 이용 가능한 정확한 bytes/revision”을 동시에 증명해야 한다. date-only 비교로는 부족하다.
- **같은 key universe ≠ 같은 population.** `city-year-division_code` key가 같아도 조사모집단, KSIC revision, 단위, 일반구 경계, suppression 및 provisional/final 상태가 다르면 Phase279-identical outcome이 아니다.
- **Schema hash ≠ semantic contract.** 열 이름이 같아도 단위·코드북·분류 의미가 바뀔 수 있고, 열 순서만 바뀌어도 byte hash는 달라질 수 있다. byte hash, normalized schema hash, semantic metadata hash를 분리해야 한다.
- **Current snapshot with event dates ≠ historical vintage.** t 시점 사건을 담은 2026 snapshot은 t 시점에 관측 가능했다는 증거가 아니다. historical release가 없으면 discovery/data-quality audit에만 허용해야 한다.
- **시설·공사 위치 ≠ 사업체 소재지 매출 또는 서비스권역.** mapping hash가 존재해도 mapping source의 공식 공간개념이 outcome의 귀속개념과 다르면 provenance PASS가 아니다.

## 누수 또는 사후선택 위험

- key-only extractor가 target-bearing file 전체를 로드하거나 dataframe preview, exception, notebook display, cache, shell history에 value 열을 남길 수 있다. “선택한 열만 사용”은 “다른 열을 읽지 않음”과 다르다.
- `suppression_completeness_status`, key count, city-year 탈락 여부를 차례로 보면서 split 또는 도시 eligibility를 수정하면 값의 크기를 보지 않아도 outcome availability에 맞춘 사후선택이 된다. eligibility source와 적용 순서를 route lock 전에 고정해야 한다.
- source hash/schema failure 뒤 “공식 schema drift” amendment로 mapping, candidate, split 또는 missingness 규칙을 바꾸면 실패한 route를 사실상 재설계할 수 있다. schema-only amendment 허용범위와 semantic-change stop rule이 필요하다.
- 동일 URL 재수집 시 최신 수정본으로 raw를 덮어쓰면 forecast-origin 뒤 revision이 조용히 유입된다. immutable retrieval directory와 create-only write가 필요하다.
- 기존 target actual이나 성능 output이 같은 workspace에 있는 상태에서 사용자·agent·subprocess가 이미 접근했는지 중앙 access ledger가 없으면 holdout blindness를 입증할 수 없다. “이번 audit에서 열지 않았다”는 actor-local 진술만으로 충분하지 않다.
- preregistration hash를 문서 내부에 넣는 과정, lock commit 생성, manifest 갱신 순서가 원자적이지 않으면 서로 다른 byte state를 가리키는 여러 “최종” hash가 생길 수 있다.
- holdout 개봉 후 source revision이 발견됐을 때 새 revision으로 다시 계산하면 사실상 두 번째 evaluation이다. 사전 규칙은 기존 frozen bytes로 판정하거나 evaluation invalid로 종료하는 두 선택만 허용해야 한다.

## 필수 반증시험

1. **Clean-room freeze replay:** fresh checkout에서 full commit/tree hash를 검증하고, manifest에 적힌 ignored/untracked input만 별도 immutable bundle로 주입한다. frozen verifier가 source/key/candidate/prereg hashes를 동일하게 재생성하지 못하면 lock을 반증한다.
2. **Forbidden-read test:** value-blind key extractor를 target 열에 고유 sentinel 값을 넣은 fixture와 file-open tracing 아래 실행한다. 허용 식별 열 외 byte/column 접근, stdout/stderr/cache 유출 또는 결과 hash의 target sentinel 의존성이 하나라도 있으면 blindness를 반증한다.
3. **Access-log completeness/tamper test:** target-classified 경로의 read/open을 허용·차단 양쪽으로 시도한다. 모든 시도가 actor/process/command/time/result와 함께 기록되지 않거나 기존 행 수정·삭제가 검출되지 않으면 holdout 무노출 증거를 반증한다.
4. **Canonical hash perturbation test:** source의 한 byte, BOM, line ending, CSV row order, JSON key order, Unicode normalization, schema unit/KSIC metadata를 각각 바꾼다. byte drift와 semantic drift가 사전 정의된 층에서 정확히 중단되지 않으면 hash contract를 반증한다.
5. **Origin-vintage injection test:** indicator 한 행의 `available_at/release/revision`을 forecast origin 뒤로 바꾸거나 current snapshot으로 교체한다. verifier가 evaluation 전에 fail하지 않으면 real-time vintage 계약을 반증한다.
6. **Official revision-drift test:** frozen attachment ID/hash/schema/portal modified timestamp와 다른 mock 또는 재수집 response를 제공한다. silent refresh가 일어나거나 old/new 상태·disposition이 manifest에 남지 않으면 source lock을 반증한다.
7. **Population semantic-equivalence test:** 동일 key를 유지한 채 KSIC revision, population definition, sales unit, boundary version, provisional/final flag 중 하나를 바꾼다. key hash만으로 PASS하면 Phase279-identical population gate를 반증한다.
8. **Amendment immutability test:** 과거 행 수정, 삭제, backdate, old/new hash 교환, target access 이후 amendment를 각각 시도한다. hash-chain/commit receipt가 이를 거부하지 않으면 append-only claim을 반증한다.
9. **Post-open drift test:** holdout 개봉 뒤 source drift를 주입한다. verifier는 재평가나 amendment를 허용하지 않고 `invalid/exploratory_stop`으로 종료해야 한다. 두 번째 metric run이 가능하면 one-shot 계약을 반증한다.
10. **Manifest closure test:** execution manifest의 모든 local input이 존재하고 SHA-256이 일치하며, 모든 source_id가 source ledger의 reference/release/retrieval/revision/license/encoding과 연결되는지 검사한다. orphan input, blank required provenance 또는 hash 없는 local file 하나라도 있으면 실행을 금지해야 한다.

## 수정 후 go/no-go

**현재는 no-go**다. Skeleton의 원칙은 타당하지만 frozen commit/hash, access log, value-blind key manifest, source/revision drift, amendment, real-time vintage가 아직 검증 가능한 artifact로 구현되지 않았다.

다음이 모두 충족되면 **route lock 및 단 한 번의 confirmatory evaluation에 한해 conditional go**로 수정할 수 있다.

1. full commit과 tree hash, clean-worktree 증거, 실행 코드 목록, 환경 lock, 별도 immutable input bundle hash를 하나의 signed/hashed lock receipt로 연결한다.
2. versioned canonicalizer/verifier와 golden tests로 source/key/candidate/preregistration/execution manifest hash를 재생성한다.
3. 중앙 access log schema, target path classification, file-open tracing, actor별 prior-access attestation, tamper-evident hash chain을 동결한다.
4. target-bearing 원파일과 분리된 key-only export 또는 deny-by-default extractor를 만들고 Forbidden-read test를 통과한다.
5. 각 origin×source별 `reference_period, released_at, revised_at, retrieved_at, available_at, provisional_final, raw_sha256` matrix를 동결하고 `available_at <= forecast_origin`을 자동 검증한다.
6. byte/schema/semantic revision drift의 비교 규칙과 `stop | use_frozen_bytes | invalidate` disposition을 outcome 개봉 전에 고정한다.
7. amendment log를 append-only hash chain과 별도 Git receipt로 봉인하고 post-access amendment를 기술적으로 거부한다.
8. 공식 outcome·boundary·mapping source의 raw bytes, schema/codebook, license, encoding 및 historical release가 source ledger와 완전히 연결된다.

어느 하나라도 실패하면 numerical evaluation은 계속 **no-go**이며, current-snapshot completeness/data-quality audit만 허용한다.
