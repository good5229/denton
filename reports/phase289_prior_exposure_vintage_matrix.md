# Phase289 prior-exposure·vintage matrix

## 목적과 비열람 경계

이 문서는 Checkpoint 1의 추가증거 batch를 **값 비노출 metadata 감사**로 마감한다. 대상은 Phase19·20·44·45·209·211·232·269·278·279·285의 기존 노출과 Phase289 공식 상위 actual 후보다. actual 셀 값과 신규 예측·성능 수치는 이 문서와 ledger에 기록하지 않았다.

감사 단위는 가능한 최소의 `source_id × region/industry/period block`이다. 동일 파일이라도 선행 단계에서 지역·기간별 역할이 달랐으면 별도 block으로 나눴다. 반대로 Phase285처럼 새 actual을 만들지 않고 여러 기존 panel을 다시 감사·선택한 단계는 별도 가상 source를 만들지 않고 각 원 source의 `exposure_history`에 기록했다.

machine-readable 원본은 `data/processed/phase289_prior_exposure_ledger.csv`다. 이 문서는 그 schema·판정·검증 계약을 정의한다. 두 파일은 actual 값이나 신규 metric을 포함하지 않는다.

## 결론

- 현재 ledger에서 `confirmatory_eligibility=YES`인 block은 없다.
- 전국 시군구 연간 GRVA와 시도 분기 GRDP XLSX는 공식 actual이지만 current/latest revised snapshot이며 선행 실험에서 값·후보·metric이 이미 노출됐다.
- Phase20의 분기 target은 공식 direct GRDP가 아니라 development proxy다. Phase20 indicator registry도 observation-level release·revision·historical byte가 없어 strict fold feature로 사용할 수 없다.
- 2015 포항 산업구조와 2020~2024 포항 제조업 panel 그리고 2023 읍면동·2024 일반구 사업체조사 panel은 각각 Phase44/45·269·278·279·285의 candidate 또는 metric 선택에 이미 사용됐다.
- `S-MMS`는 이 batch에서 **target value unopened**다. 동시에 Phase289용 `DT_1FS1001_S` raw와 SHA가 **not acquired**다. 이 두 사실은 서로 다른 필드로 보존하며 하나로 축약하지 않는다.
- `S-MMS`의 schema-only 상태는 clean confirmation을 뜻하지 않는다. predecessor/successor table 중복 여부와 과거 value exposure 그리고 suppression universe와 same-universe parent와 first-release/revision이 미확정이므로 `CONDITIONAL`일 뿐이다.
- first-release와 revised actual은 별도 필드다. 현재 확보된 quarterly first-release PDF는 XLSX level actual과 동일 변수가 아니므로 ledger의 level first-release 증거로 사용하지 않았다.

## block별 판정 요약

| record | source/block | 최초 확인 phase | prior exposure | vintage/lineage | confirmatory |
| --- | --- | --- | --- | --- | --- |
| R01 | current API 전국 시군구 연간 GRVA | Phase12 | Phase19 candidate·metric·selection과 Phase285 audit | raw·derived SHA 있음; historical release/revision archive 없음 | NO |
| R02 | Phase20 quarterly development proxy | Phase20 | proxy candidate·metric·selection | official criterion raw 자체가 materialize되지 않음 | NO |
| R03 | Phase20 indicator families | Phase20 | feature family·lag policy selection | latest local snapshot; observation-level release ledger 없음 | NO |
| R04 | 2015 포항 경제총조사 산업구조 | Phase42 | Phase44 selection·metric; Phase45 adoption; Phase285 audit | raw·derived SHA 있음; official release history 없음 | NO |
| R05 | latest XLSX 경기도 2020~2023 | Phase209 | value·candidate·metric 및 workbook 재사용 | 동일 single latest/revised workbook | NO |
| R06 | latest XLSX 경기도 2024~2025 | Phase211 | value·candidate·metric·selection | 동일 single latest/revised workbook | NO |
| R07 | latest XLSX 경북 2021~2025 | Phase232 | value·candidate·metric·selection | 동일 single latest/revised workbook | NO |
| R08 | latest XLSX 전국 2016~2025 | Phase233/전국 장기검증 | workbook-wide region×activity×year metric | raw·derived·prior report SHA 있음; vintage chain 미완료 | NO |
| R09 | 포항 광업제조업조사 2020~2024 | Phase5 | Phase5~9·109·269~275·285 값/선택/metric | processed SHA 있음; raw는 per-file Phase9 inventory만 있음 | NO |
| R10 | 포항 2023 읍면동×중분류 사업체·종사자 | Phase42 | Phase43·278 candidate·metric·selection; Phase285 family audit | ZIP·derived SHA 있음; official posting/revision sidecar 없음 | NO |
| R11 | 포항 2024 일반구×중분류 사업체·종사자·매출 | Phase42 | Phase43·279 candidate·metric·selection; Phase285 proxy/F41 selection | ZIP·derived SHA 있음; official posting/revision sidecar 없음 | NO |
| R12 | `S-MMS` archived KSIC10 candidate 2020~2022 | Phase289 schema-only | target value·candidate·metric 모두 unopened | supporting schema metadata만 있음; target raw/hash not acquired | CONDITIONAL |

## Phase별 prior-exposure 해석

### Phase19·20

Phase19는 current API 전국 시군구 GRVA bundle의 평가기간 actual과 candidate policy·metric을 열었다. 같은 bundle의 다른 slice를 Phase289에서 다시 나누더라도 `prior_dataset_exposure=true`를 해제할 수 없다. 또한 snapshot의 과거 reference year가 많다는 사실은 historical as-of vintage가 여러 개 존재한다는 뜻이 아니다.

Phase20은 official quarterly GRDP direct source 부재를 기록하고 project proxy와 indicator family를 개발했다. 따라서 Phase20 proxy는 official criterion으로 승격할 수 없고 indicator는 exact release date·revision policy·historical byte 없이 prediction-time available feature로 판정할 수 없다.

### Phase44·45

2015 포항 경제총조사 산업구조는 Phase42에서 수집·가공됐고 Phase44에서 target-parent-out weight와 fallback의 candidate·metric·selection에 사용됐으며 Phase45 operational anchor로 이어졌다. Phase285도 이 baseline lineage를 다시 검토했다. raw와 processed byte hash가 있어 계보 식별은 가능하지만 prior exposure가 제거되지는 않는다.

### Phase209·211·232

세 단계는 같은 2026Q1 latest/revised XLSX와 그 long derivative를 지역·기간별로 재사용했다. 이후 Phase233 및 전국 장기검증이 17개 시도와 비중복 활동의 장기 panel을 열었으므로 workbook 전체는 `pristine_confirmatory=false`다.

XLSX의 reference quarter와 release vintage를 혼동하지 않는다. 여러 reference year는 단일 latest release 안의 여러 기간일 뿐이다. 2025Q1~2026Q1 PDF first-release archive는 성장률·기여도 계열이며 XLSX level과 동일-변수 pair가 아니므로 level first-release status는 `UNAVAILABLE`로 유지한다.

### Phase269·278·279·285

포항 제조업 panel은 Phase269 전에 이미 Phase5~9·109에서 값·schema·선택에 노출됐고 Phase269~275와 Phase285에서 반복 사용됐다. current processed file의 raw body chunks는 존재하지만 response header·original request·first-release archive가 없다.

2023 읍면동 사업체조사와 2024 일반구 사업체조사는 raw ZIP과 derived SHA가 존재한다. 그러나 Phase42/43 이후 각각 Phase278·279의 candidate·metric·selection과 Phase285 source-family selection에 사용됐다. Phase285는 새 독립 actual을 추가하지 않았고 기존 panel의 source family·direct proxy·건설 feature를 비교했으므로 원 block들의 exposure history에 포함된다.

## current snapshot과 historical as-of 계약

`historical_as_of`는 reference period가 과거인지가 아니라 **그 fold cutoff 당시 존재한 동일 byte 또는 공식 archive를 재현할 수 있는지**를 뜻한다.

- `NO`: current/latest snapshot뿐이거나 fold 당시 byte·release/revision chain이 없다.
- `PARTIAL`: 연도별 archived file의 생성시점 metadata는 있으나 first-release·revision chain이 완결되지 않았다.
- `UNKNOWN`: 증거가 없어 판정할 수 없다.
- `NOT_APPLICABLE`: official actual이 아닌 proxy/metadata 역할이라 actual-vintage 질문이 적용되지 않는다.

`fold_available_at_prediction_time`는 criterion coverage와 별개다. actual은 retrospective criterion으로 쓸 수 있어도 같은 current snapshot의 lag 또는 co-released 항목을 predictor로 사용하려면 각 observation의 `available_from <= prediction_cutoff`가 추가로 증명돼야 한다. 현재 ledger의 기존 official panel은 이 strict feature gate를 통과하지 않는다.

## first-release와 revised actual 계약

- `first_release_actual_status=UNAVAILABLE`: 동일 variable·unit·price basis·classification의 first-release raw가 없다.
- `UNPROVEN`: archive file은 보이지만 first release임이 증명되지 않았다.
- `NOT_APPLICABLE`: official actual이 아닌 proxy/feature metadata다.
- `revised_actual_status=AVAILABLE_LATEST_ONLY`: current/latest revised byte만 식별된다.
- `NOT_ACQUIRED`: candidate target raw 자체를 아직 받지 않았다.

retrieval date·filesystem birth·provider generation date·`LST_CHN_DE`는 official first release date를 대체하지 않는다. ledger는 이들을 `retrieval_evidence`와 `release_date`에 분리한다.

## S-MMS 분리 판정

`R12`에는 다음 두 상태가 동시에 기록된다.

1. `value_opened=false`, `prior_exposure_status=SCHEMA_ONLY_UNOPENED`: Phase289 scout는 target value를 열지 않았다.
2. `raw_path_status=NOT_ACQUIRED`, `raw_hash_status=NOT_ACQUIRED`, `derived_path_status=NOT_ACQUIRED`, `derived_hash_status=NOT_ACQUIRED`: Phase289 target raw·derived bytes와 SHA가 아직 없다.

supporting `DT_1FS1101` current metadata는 `metadata_path`에만 기록했다. 이것은 `DT_1FS1001_S` target raw를 대신하지 않는다. 이 구분 때문에 `confirmatory_eligibility=CONDITIONAL`이며 `YES`가 아니다. raw/hash seal만 추가해도 과거 무열람이 자동 증명되는 것은 아니며 predecessor/successor exposure collision과 independent access log를 따로 닫아야 한다.

## CSV exact schema

CSV는 UTF-8과 LF를 사용한다. header는 다음 49개 열이며 순서가 계약이다.

| 열 | type/domain | 의미 |
| --- | --- | --- |
| `ledger_version` | string; 현재 `1.0` | schema version |
| `record_id` | unique string | 사람이 읽는 row ID |
| `source_id` | enum-like string | source family ID |
| `block_id` | string | source 내부 최소 region/industry/period block |
| `axis` | `spatial_industry|temporal|industry|spatial` | 주 검증축 |
| `geography_scope` | string | parent→child 또는 지역 범위 |
| `industry_scope` | string | 산업 universe·분류수준 |
| `period_scope` | string | source block의 기간·빈도 |
| `target_variable` | string | source가 관측하는 변수; 값은 저장하지 않음 |
| `actual_or_proxy` | `OFFICIAL_ACTUAL|DEVELOPMENT_PROXY|FEATURE_SOURCE|OFFICIAL_CANDIDATE_UNOPENED` | criterion 역할 |
| `first_open_phase` | `PhaseN` | 확인 가능한 최초 value/schema open phase |
| `exposure_evidence_artifact` | repo-relative path | 가장 강한 inspected prior-exposure receipt |
| `exposure_evidence_artifact_sha256` | lowercase SHA-256 or `UNKNOWN` | 위 artifact byte receipt |
| `exposure_phases` | `|`-delimited string | 관련 모든 선행 phase/작업 |
| `exposure_history` | `|`-delimited `phase:role` | phase별 value/candidate/metric/selection 역할 |
| `exposure_type` | exact enum below | row의 최고 노출 등급 |
| `value_opened` | `true|false` | target/source value가 열린 적이 있는지 |
| `candidate_exposed` | `true|false` | candidate 결과가 이 block에서 생성·비교됐는지 |
| `metric_exposed` | `true|false` | 성능 metric이 공개됐는지 |
| `selection_exposed` | `true|false` | policy·feature·fallback·family 선택에 쓰였는지 |
| `prior_exposure_status` | exact enum below | confirmation 관점의 노출 상태 |
| `confirmatory_eligibility` | `NO|CONDITIONAL` | 현재 clean confirmation 가능성; `YES` 없음 |
| `confirmatory_reason` | string | eligibility 근거 |
| `reference_start` | string | 관측 기준기간 시작 |
| `reference_end` | string | 관측 기준기간 끝 |
| `release_date` | string | official release 또는 명시적 `UNKNOWN/NOT_APPLICABLE` |
| `revision_date` | string | revision 또는 명시적 상태 문자열 |
| `retrieval_date` | ISO date or `UNKNOWN/NOT_ACQUIRED` | local retrieval; official release와 분리 |
| `retrieval_evidence` | `FILESYSTEM_ONLY|UNKNOWN|NOT_ACQUIRED` | retrieval date 증거 강도 |
| `available_from` | string | fold availability 근거; period mapping 허용 |
| `historical_as_of` | `NO|PARTIAL|UNKNOWN|NOT_APPLICABLE` | fold 당시 byte/archive 재현 상태 |
| `vintage_type` | exact enum below | snapshot/vintage 유형 |
| `raw_path` | repo-relative path | exact raw file 또는 directory; 미확보 후보는 예정 path |
| `raw_sha256` | lowercase SHA-256 or controlled sentinel | raw receipt |
| `raw_path_status` | `PRESENT|PARTIAL|NOT_ACQUIRED|NOT_MATERIALIZED` | raw path 상태 |
| `raw_hash_status` | `VERIFIED|PARTIAL_DIRECTORY_INVENTORY|NOT_ACQUIRED` | raw hash 상태 |
| `derived_path` | repo-relative path | 대표 normalized/registry artifact |
| `derived_sha256` | lowercase SHA-256 or controlled sentinel | derived receipt |
| `derived_path_status` | `PRESENT|NOT_ACQUIRED` | derived path 상태 |
| `derived_hash_status` | `VERIFIED|NOT_ACQUIRED` | derived hash 상태 |
| `metadata_path` | repo-relative path | provenance/exposure supporting artifact |
| `metadata_sha256` | lowercase SHA-256 or `UNKNOWN` | metadata receipt |
| `metadata_path_status` | `PRESENT` | metadata path 상태 |
| `metadata_hash_status` | `VERIFIED|MISSING` | metadata hash 상태 |
| `lineage_status` | exact enum below | raw→derived→evidence 완결성 |
| `fold_available_at_prediction_time` | `NO|UNKNOWN` | strict fold feature availability 판정 |
| `first_release_actual_status` | `UNAVAILABLE|UNPROVEN|NOT_APPLICABLE` | same-variable first release actual 상태 |
| `revised_actual_status` | `AVAILABLE_LATEST_ONLY|NOT_APPLICABLE|NOT_ACQUIRED` | revised/latest actual 상태 |
| `missing_evidence` | string | confirmatory·vintage·lineage 잔여 결손 |

복합 primary key는 `(source_id, block_id)`이고 `record_id`도 unique다. source 전체가 prior-exposed여도 지역·기간별 역할 차이를 보존하기 위해 같은 `source_id`의 여러 block을 허용한다.

## exact enums

`exposure_type`:

- `VALUE_CANDIDATE_METRIC_SELECTION`
- `PROXY_CANDIDATE_METRIC_SELECTION`
- `FEATURE_CANDIDATE_SELECTION`
- `VALUE_CANDIDATE_METRIC`
- `SCHEMA_ONLY`

`prior_exposure_status`:

- `EXPOSED_SELECTION`
- `EXPOSED_VALIDATION`
- `PROXY_DEVELOPMENT_EXPOSED`
- `SCHEMA_ONLY_UNOPENED`

`vintage_type`:

- `CURRENT_REVISED_API_SNAPSHOT`
- `DEVELOPMENT_PROXY`
- `LATEST_LOCAL_SNAPSHOT`
- `DOWNLOADED_CURRENT_API_BODY`
- `LATEST_RELEASE_CURRENT_REVISED_HISTORY`
- `CURRENT_LOCAL_PROCESSED`
- `DOWNLOADED_CURRENT_FILE`
- `ARCHIVED_YEAR_FILE_FIRST_RELEASE_UNPROVEN`

`lineage_status`:

- `PARTIAL_NO_RELEASE_REVISION_ARCHIVE`
- `NO_OFFICIAL_RAW_PROXY_ONLY`
- `PARTIAL_FEATURE_METADATA_ONLY`
- `COMPLETE_BYTES_INCOMPLETE_VINTAGE`
- `PARTIAL_RAW_CHUNK_HASH_INVENTORY`
- `COMPLETE_BYTES_INCOMPLETE_RELEASE_HISTORY`
- `SCHEMA_EVIDENCE_ONLY_TARGET_RAW_NOT_ACQUIRED`

controlled SHA sentinels are `NOT_ACQUIRED`, `PER_SOURCE_NOT_FROZEN`, `PER_FILE_PHASE9_INVENTORY`, and `UNKNOWN`. A status of `VERIFIED` always requires a 64-character lowercase hexadecimal SHA. `PRESENT` paths must exist. `NOT_ACQUIRED` and `NOT_MATERIALIZED` paths are allowed not to exist and must not be silently upgraded by filesystem inference.

## confirmatory eligibility 규칙

`NO`는 다음 중 하나만 성립해도 부여한다.

- value 또는 metric 또는 selection prior exposure가 있음;
- source가 official actual이 아닌 development proxy임;
- whole-workbook/global parser exposure로 slice first-touch를 증명할 수 없음;
- current snapshot뿐이고 strict historical/prediction-time route를 주장하려는 경우.

`CONDITIONAL`은 value unopened metadata-only 후보에만 허용하되 다음을 모두 닫기 전 `YES`로 승격하지 않는다.

- raw byte와 SHA 및 provider retrieval receipt;
- source×region×industry×period prior-exposure collision 0;
- OS-level deny 또는 independent custodian access log;
- first-release/revision/historical-as-of 계약;
- official parent와 complete observable child universe;
- suppression·boundary·KSIC crosswalk;
- fold별 predictor `available_from`.

## raw→derived lineage 판정

1. raw와 derived가 모두 `PRESENT/VERIFIED`여도 official release·revision sidecar가 없으면 lineage는 `COMPLETE_BYTES_INCOMPLETE_*` 또는 `PARTIAL_*`이다.
2. directory source는 단일 directory SHA 대신 기존 per-file inventory만 있으면 `PARTIAL_DIRECTORY_INVENTORY`다.
3. official source가 없고 proxy registry만 있으면 `NO_OFFICIAL_RAW_PROXY_ONLY`다.
4. candidate raw 미확보는 `NOT_ACQUIRED`; value unopened은 `false`다. 두 상태를 같은 열에 합치지 않는다.
5. derived file만의 hash는 raw sheet/item/parser provenance를 대체하지 않는다.

## 검증 계약과 결과

다음 검사를 값 열람 없이 수행한다.

- 표준 `csv` parser로 12 rows·49 columns parse;
- `record_id`와 `(source_id, block_id)` duplicate 0;
- boolean·axis·exposure·status·vintage·lineage enum 위반 0;
- `PRESENT`로 선언한 raw/derived/metadata/exposure artifact path 존재;
- `VERIFIED` hash의 lowercase 64-hex 형식 및 현재 byte 재계산 일치;
- `NOT_ACQUIRED/NOT_MATERIALIZED/PARTIAL` path·hash sentinel 정합성;
- `S-MMS`에서 `value_opened=false`와 target raw/derived `NOT_ACQUIRED` 동시 유지;
- prior exposed row에서 `confirmatory_eligibility=NO` 유지;
- `git diff --check` 통과.

검증은 actual-bearing CSV/XLSX/ZIP의 내용을 parse하지 않고 path 존재와 byte SHA만 검사한다. 따라서 이 receipt는 provenance·노출 판정이며 actual 성능 영수증이 아니다.

## 남은 증거와 다음 gate

추가 evidence batch 뒤에도 strict numeric confirmatory route는 열리지 않는다. 다음 최소 증거가 필요하다.

1. `S-MMS` target raw를 독립 custodian이 값 비열람로 수집하고 exact SHA·HTTP header·provider file date를 봉인한다.
2. `DT_1FS1001_S`와 기존 `DT_1FS1101`의 period×region×industry×item overlap을 value 없이 key/schema와 access history로 감사한다.
3. same-universe official parent·suppression symbol·complete child composition을 확정한다.
4. 각 candidate feature의 first release·revision·historical byte와 fold cutoff를 연결한다.
5. latest-revised retrospective track과 strict historical-as-of track을 분리하고 전자는 `registered reanalysis after prior exposure`로만 표시한다.

이 증거가 없으면 기존 panel은 retrospective development/validation-only이고 `S-MMS`는 schema-only conditional 상태를 유지한다.
