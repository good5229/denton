# 독립 대리검토 고지

이 파일은 Round 1의 `methodology_auditor` memo를 작성한 thread가 아니라, 원 `codebase_mapper` 작성 thread와 분리된 `comparison_city_scout` thread가 **파일명상 methodology_auditor 역할을 대리해 수행한 독립 교차검토**다. 검토자는 `reports/agent_memos/codebase_mapper.md`와 해당 memo가 지목한 실행 코드·manifest를 대조했으며, 원 codebase memo 작성에는 참여하지 않았다.

# 교차검토 결론

`codebase_mapper`는 Phase278이 최종 큐브 input이고 Phase279·285는 검증축이라는 경계, Phase285 manifest/verifier의 입력 해시·holdout 검증 누락, 기존 전국 staged 변경 보존 필요성을 정확히 찾았다. Phase286을 evaluation-only로 만들고 Phase45·277·282를 수정하지 말자는 권고에도 동의한다.

그러나 제안된 golden regression, manifest, 파일격리, Git 경계와 테스트만으로는 **방법론적 holdout이 보장되지 않는다**. 가장 큰 결함은 다음 네 가지다.

1. Phase279 `predict()`는 포항 남구 share 하나를 예측하는 binary composition 함수다. 사전 비교도시인 수원 4구·고양 3구·용인 3구에 그대로 적용할 수 없다. 70행 golden regression은 기존 포항 결과를 재현할 뿐 비교도시 baseline의 정의 타당성을 보장하지 않는다.
2. runner가 holdout actual을 읽은 뒤 target F41만 제외하고 다른 산업 매출로 model/spec을 재학습할 수 있다. split ID disjoint와 manifest 표기만으로는 이 target-industry pseudo-holdout을 strict city holdout으로부터 격리하지 못한다.
3. 모든 output hash 동일을 요구하면서 manifest/report에 실행시각을 넣으면 byte-for-byte determinism은 원리상 실패한다. 안정 산출물 hash와 비결정 metadata를 분리해야 한다.
4. `git_head`는 untracked Phase278/279/285와 dirty Phase45 코드를 식별하지 못한다. 실제 실행 스크립트·dependency·prereg·입력·매핑의 파일 hash를 기록하지 않으면 같은 HEAD에서도 다른 실험이 가능하다.

따라서 Phase286은 source gate가 통과하더라도 즉시 모델링하면 안 된다. 먼저 K-part baseline/candidate 정의, prediction-before-actual 2단계 실행경계, 안정 hash contract, dirty-worktree provenance를 사전등록하고 verifier가 이를 기계적으로 강제해야 한다.

# 근거 없이 가정한 부분

## 1. Phase279 helper가 비교도시 baseline이 된다는 가정

`scripts/run_phase279_pohang_gu_sales_full_nested_cv.py`의 `predict(spec, train, target)`은 각 산업당 `establishments_share`, `employees_share`, `sales_share` 스칼라 하나를 받는다. 여기서 share는 남구 share이고 북구는 `1-share`로 암묵 결정된다. 함수는 지역 차원을 인자로 받지 않으며 K개 구의 composition을 동시에 예측하지 않는다.

따라서 다음은 서로 다른 주장이다.

- 기존 포항 70개 산업을 bit-for-bit 재현한다.
- 3~4개 구 비교도시에 동일 baseline을 적용한다.

첫 번째 golden test가 두 번째를 증명하지 않는다. 다구 도시에서는 구별 vector를 각각 독립 logit으로 예측하면 합이 1이 되지 않고, 사후 정규화하면 Phase279와 다른 모델이 된다. 두 구로 임의 집계하면 공간묶음 선택이라는 새 자유도가 생긴다. K-part softmax/compositional baseline이나 outcome-blind 고정 이분할을 별도 사전등록하지 않으면 설계는 구현 불가다.

## 2. “strict external baseline”을 helper 추출로 얻는다는 가정

Phase279 outer loop는 목표산업 F41만 제외하고 같은 포항 2024의 다른 산업 `sales_share`로 사양을 고르고 회귀계수를 학습한다. 이 코드를 holdout 도시에 그대로 재실행하면 holdout 도시의 non-F41 actual을 학습에 사용한다. 이는 F41 target-industry-out 검증이지 city-level external holdout이 아니다.

strict external lane은 다음 중 하나여야 한다.

- 포항 discovery 자료만으로 family·hyperparameter·계수까지 고정해 holdout에는 prediction-only로 적용.
- discovery 비교도시만으로 전체 규칙을 고정한 뒤 별도 holdout 도시에는 어떤 매출 actual도 읽지 않고 prediction 생성.

단순히 `discovery_or_holdout` 열을 manifest에 남기는 것으로는 코드가 holdout 다른 산업 actual을 읽지 않았다는 사실을 증명하지 못한다.

## 3. Phase286 번호와 파일경계가 누수를 막는다는 가정

새 phase 번호와 별도 디렉터리는 namespace 충돌을 줄이지만 selection leakage를 막지 않는다. 같은 Phase286 runner가 source screen, 후보선택, holdout join, scoring을 한 프로세스에서 수행하면 실제 값이 메모리에 들어온 뒤 조건분기·예외처리·도시 제외가 가능하다. holdout 보장은 디렉터리명이 아니라 **데이터 접근 단계의 분리**로 만들어야 한다.

# 실제 접근 불가능하거나 미확정인 자료

- exact comparison-city 구×F41 매출 actual은 아직 확인되지 않았다. 이 상태에서 Phase286 skeleton을 independent validation으로 명명하면 data-availability audit와 실제 검증이 혼동된다.
- 비교도시의 non-F41 매출도 공개되지 않을 수 있으므로 Phase279 재학습 lane은 입력 자체가 없을 가능성이 높다.
- 2015 경제총조사를 outcome으로 쓰면 t-1 건축연도는 2014인데, 현재 BuildingHUB snapshot에서 2014 수행지·취소·변경 history가 완전하다는 증거가 없다.
- 공식 `release_date`, `revision_date`, 과거 `vintage`가 source registry에 빈칸 없이 들어간다고 해서 값의 진실성이 입증되지는 않는다. source 문서 또는 retrieval artifact hash와 연결돼야 한다.
- 중앙 manifest schema가 없다는 codebase memo의 지적은 맞다. 따라서 required-key 검사는 형식만 확인할 뿐 provenance의 사실성을 자동 보장하지 않는다.

# holdout을 오염시키는 선택

## 1. 한 실행기에서 source screen과 score를 함께 수행

actual 파일을 열어 F41 셀 존재, suppression, 결측, 분모보존을 확인한 뒤 “자료 품질” 사유로 도시를 제외하면 outcome-related selection이 가능하다. Phase286은 최소 세 단계로 분리해야 한다.

1. `source_gate`: actual 값을 반환하지 않는 schema/metadata와 proxy coverage만 보고 도시·연도·역할을 고정.
2. `frozen_prediction`: holdout actual 경로를 인자로 받지 않고 baseline/candidate predictions를 생성·hash.
3. `one_time_score`: frozen prediction hash와 봉인된 actual을 join해 metrics/decision만 계산하며 모델·mapping·도시선택 코드를 호출하지 않음.

verifier는 2단계 실행 manifest의 input 목록에 holdout actual path/hash가 **없음**을 assert하고, 3단계에서 prereg·prediction hash가 정확히 일치함을 확인해야 한다.

## 2. holdout non-F41 actual을 사용한 재학습

codebase memo는 strict external과 target-industry pseudo-holdout을 별도 열로 나누라고 제안한다. 분리 보고는 필요하지만, 같은 decision gate에 두 lane을 함께 넣으면 pseudo-holdout 결과가 후보 판단에 영향을 줄 수 있다. 1차 판정은 strict external lane만 사용하고 pseudo-holdout은 봉인된 보조분석으로 후순위 실행하거나 다음 experiment로 미뤄야 한다.

## 3. golden 값 사후 고정

Phase279 전체 MAE와 F41 수치를 현재 산출물에서 복사해 test constant로 넣는 것은 baseline 코드 회귀를 찾는 데는 유용하다. 그러나 그 값은 이미 2024 actual을 사용해 생성됐으므로 F41 후보선택이나 비교도시 규칙을 정당화하는 새 독립 근거가 아니다. golden PASS를 “holdout integrity PASS” 또는 “baseline validity PASS”라고 부르면 안 된다.

## 4. backup 도시의 사후 교체

manifest에 primary/backup을 기록해도 전환 조건을 코드로 제한하지 않으면 primary 성능이 나쁠 때 backup을 열 수 있다. 전환 허용사유는 `download unavailable`, `schema mismatch discovered before any value read`, `all F41 cells suppressed`처럼 outcome 비의존 enum으로 사전등록하고, primary actual이 개봉된 뒤에는 backup 전환을 금지해야 한다.

# 경제적 인과가 약한 proxy에 대한 누락

codebase memo는 주소→구, 중복·취소, F41/F42 mapping test를 요구하지만 test 통과가 경제적 타당성을 보장하는 것처럼 읽힐 여지가 있다. 건축허가는 공사 **수행지**, 사업체조사 매출은 사업체 **소재지** 귀속일 수 있다. 주소 mapping이 100%여도 양자의 공간개념은 불일치할 수 있다.

따라서 manifest에 단순 `location_basis` 문자열만 두지 말고 다음 assertion이 필요하다.

- proxy location basis와 outcome location basis를 별도 필드로 기록.
- 둘이 다르면 `causal_location_match=false`와 제한 판정 상한을 자동 적용.
- 수행지 귀속률과 별개로 본사/지점 매출귀속 정의의 문서 근거 path/hash를 기록.
- 토목 미포함과 대형현장 집중이 F41 전체를 대표하지 못한다는 제한을 decision에 강제.

# 구현할 수 없는 설계

1. **현 Phase279 helper를 3~4구 도시에 그대로 적용**: 지역 vector가 없으므로 불가능하다.
2. **모든 output의 동일 hash 재현**: `created_at`이 매번 바뀌는 manifest/report까지 포함하면 불가능하다.
3. **Git HEAD만으로 재현**: 권위 baseline scripts가 untracked/dirty이므로 불가능하다.
4. **release cutoff test로 과거 vintage 보증**: current snapshot의 event date와 공식 release date만 비교해서는 당시 존재했던 레코드·취소상태를 복원할 수 없다.
5. **2구 share 합 test를 비교도시에 적용**: 비교도시는 K구이므로 `Σ_g share=1`, 모든 구의 nonnegative/finite, TV metric 검증으로 바꿔야 한다.
6. **Phase283 회계 PASS로 F41 정확도 또는 격리 증명**: Phase283은 Phase45 cube의 총량보존을 검사한다. evaluation-only Phase286이 정확하거나 holdout이 깨끗하다는 증거는 아니다. pre/post cube hash 불변을 보이는 격리 보조검사일 뿐이다.

# manifest에 추가로 필요한 보증

codebase memo가 제안한 provenance 필드에 다음을 추가해야 한다.

- `experiment_stage`: `source_gate | frozen_prediction | one_time_score`
- `holdout_actual_accessed`: 각 stage별 boolean, score 이전에는 반드시 false
- `actual_first_opened_at`, `actual_opened_by_stage`
- `discovery_ids`, `holdout_ids`, `backup_ids`와 pairwise disjoint assertion
- `baseline_training_city_years`, `baseline_training_industries`
- `baseline_uses_holdout_non_target_actual`: strict lane에서는 false
- `candidate_config_sha256`, `baseline_config_sha256`, `mapping_config_sha256`
- `preregistration_sha256`와 prereg 이후 변경 여부
- 실행 script뿐 아니라 import dependency들의 `path, sha256`
- dirty worktree의 실행대상 파일 hash 및 `git_head`; HEAD만 기록하지 않음
- deterministic artifact와 runtime metadata의 구분
- `wired_to_final_cube:false`, `operational_registry_modified:false`, `release_bundle_modified:false`
- proxy/outcome 각각의 `location_basis`와 `causal_location_match`
- suppression·결측을 반영한 outcome composition 분모보존 여부

manifest verifier는 단순 key 존재가 아니라 stage별 금지조건을 검사해야 한다. 예를 들어 `experiment_stage=frozen_prediction`인데 input 목록에 holdout actual hash가 있거나 `baseline_uses_holdout_non_target_actual=true`이면 즉시 실패해야 한다.

# evaluation/cube 격리 검토

codebase memo의 코드 계보 판정은 대체로 정확하다.

- Phase278 prediction은 `run_partial_statistics_phase45_gva.py::validated_spatial_shares()`를 통해 실제 cube input이다.
- Phase279는 `final_diagnostics()`와 status 숫자에만 들어가며 `build_cube()` input은 아니다.
- Phase285는 evaluation-only이고 Phase277/282에 연결되지 않는다.

다만 “Phase279는 cube allocator가 아니다”와 “Phase279 변경이 운영 산출물에 영향이 없다”는 동일하지 않다. Phase45를 재실행하면 Phase279 결과가 final diagnostics, status, report에 들어간다. 따라서 Phase279 helper refactor 후 Phase45를 실행하면 cube parquet이 같더라도 운영 status/report가 달라질 수 있다.

Phase286 격리 test는 다음을 모두 비교해야 한다.

1. Phase45·277·282 실행 코드 SHA 불변.
2. Phase45 base/multiresolution cube SHA 불변.
3. Phase45 status·diagnostics·report SHA 불변.
4. Phase277 registry/manifest SHA 불변.
5. Phase282 artifact list/claim matrix/manifest SHA 불변.
6. Phase286 decision의 `wired_to_final_cube=false`.

가능하면 Phase279 원본을 refactor하지 말고 Phase286에서 frozen adapter를 새로 구현한 뒤, 원본 input/output을 읽기 전용 golden fixture로 쓰는 편이 운영경계에 더 안전하다. 공통 helper 추출이 꼭 필요하면 별도 baseline-refactor commit과 Phase45 전체 pre/post artifact 비교를 먼저 끝내고 실험 commit과 분리해야 한다.

# Git 경계 검토

codebase memo가 기존 전국 staged 11개를 건드리지 말라고 한 것은 옳다. 그러나 “Phase278/279/285와 Phase45 변경을 동일 scoped commit에 포함”은 의존성 측면에서는 이해되지만, 현재 dirty worktree에서 소유권이 불명확한 변경을 한 번에 커밋할 위험이 있다.

방법론적으로 필요한 것은 먼저 **실행 provenance의 완전성**이지 하나의 큰 commit이 아니다.

- commit 전에도 실행대상 모든 파일의 SHA를 manifest에 남길 수 있다.
- Git 단계에서는 `git add .`를 금지하고 명시적 allowlist만 사용한다.
- 전국 staged 목록의 `git diff --cached --name-only`와 각 staged blob hash를 전후 비교한다.
- 포항 baseline commit, Phase286 prereg/ingestion commit, one-time result commit을 가능하면 분리한다.
- untracked baseline을 포함하지 못하면 결과를 “reproducible from repository”라고 부르지 말고 `dirty-worktree reproducible with explicit file hashes`로 제한한다.
- Git commit 실패는 실험 결과를 무효화하지 않지만, immutable prereg 증거가 약해진 사실을 final audit에 남긴다.

# 누락된 테스트와 negative control

codebase memo의 unit/integration 목록은 좋은 출발점이지만 다음이 빠졌다.

## holdout 보증 테스트

- prediction stage가 holdout actual 파일을 열 수 없는 별도 CLI/schema인지 검사.
- discovery/holdout city-year뿐 아니라 source file hash가 disjoint인지 검사.
- 후보·baseline·mapping config hash가 prereg 이후 바뀌지 않았는지 검사.
- score stage가 model fitting, city selection, candidate enumeration 함수를 import/호출하지 않는지 검사.
- primary holdout 개봉 뒤 backup 전환 금지 test.
- holdout F41뿐 아니라 holdout non-F41 sales 사용 금지 test.

## 다구 composition 테스트

- K개 구별 candidate/baseline/actual share 합이 각각 1.
- 각 share가 [0,1]이고 finite.
- `TV=0.5*Σ|p-s|` 산식 fixture.
- 2구일 때 TV와 single-share AE가 동치라는 regression test.
- 구 순서 변경에 metric이 불변.
- 임의 이분할 또는 사후 정규화 경로가 없음을 확인.

## negative controls

- F42에 F41 후보를 자동 채택하지 않고 negative-control 결과로만 저장.
- `t+1` 건축 신호를 비선택 time-leakage control로 저장; 더 좋아도 후보 변경 금지.
- 고정 seed 구-label permutation control로 단순 concentration 효과 확인.
- one-largest-project-out와 미귀속 면적 남/북(또는 각 구) 극단배정 민감도.

## determinism·provenance 테스트

- CSV/parquet/decision처럼 안정 산출물은 두 번 실행해 content hash 동일.
- manifest의 timestamp를 제외한 canonical JSON hash 동일.
- script/import/input/output hashes를 실제 파일에서 재계산.
- source URL·release/vintage 필드와 원문 artifact hash 연결.
- current snapshot이면 real-time claim이 자동 false.

# 최종 권고

`codebase_mapper`의 Phase286 evaluation-only 경계와 baseline 회귀고정 원칙은 채택하되, 구현 순서를 다음처럼 바꿔야 한다.

1. exact actual source gate가 통과하기 전에는 independent-validation runner를 만들지 말고 unavailable-evidence ingestion/audit만 만든다.
2. 통과하면 먼저 K-part baseline/candidate/TV metric을 사전등록하고, 기존 Phase279 golden test는 “포항 binary baseline regression”으로만 명명한다.
3. source gate, prediction, score를 서로 다른 CLI·manifest·입력계약으로 분리한다. prediction 단계에는 holdout actual 경로 자체가 없어야 한다.
4. Phase279 원본 refactor와 Phase286 실험을 분리하고 Phase45/277/282의 코드·산출물 SHA를 전후 비교한다.
5. 안정 산출물과 timestamp metadata를 분리해 semantic determinism을 검증한다.
6. Git HEAD와 함께 모든 untracked/dirty 실행파일 SHA를 기록하고, 명시적 allowlist로만 stage/commit한다.

이 보완 전에는 baseline 재현 PASS, manifest required-key PASS, Phase283 회계 PASS, final cube SHA 불변을 모두 얻어도 “방법론적 독립 holdout 보장”이라고 판정하면 안 된다. 그것들은 각각 코드회귀·형식·회계·운영격리를 검사할 뿐, actual 미열람·도시분리·후보동결을 직접 증명하지 않는다.
