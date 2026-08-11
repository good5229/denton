# Phase290 Round 1 — B upper-panel architect on H vintage / E temporal 역방향 교차검토

## 검토 대상과 독립성

- 직접 검토 대상은 `reports/phase290_agent_memos/E_temporal_vintage.md`와 그에 대한 `reports/phase290_cross_reviews/G_validation__on__E_temporal.md`다.
- D 산업 operator 메모의 `explicit parent`, `source-defined universe`, `visible-child sum`, suppression, release/vintage 분리 원칙은 축 공통성 확인을 위한 보조 기준으로만 사용했다.
- actual·prediction·성능을 열거나 계산하지 않았다. 이 문서는 panel/mode/candidate/joint의 차단 범위와 numeric 실행 전 계약을 검토한다.
- 독립성 한계: E와 G가 이미 같은 Goal·Phase289 권위 계약을 공유하므로 이 검토는 새로운 독립 성능 증거가 아니다. 설계상 과잉 차단·과소 차단과 의존성 전파를 점검하는 방법론 리뷰다.

## 동의하는 점

1. **release/vintage mode 분리**에 동의한다. 단일 latest-revised quarterly GRDP workbook은 `LATEST_VINTAGE_STRUCTURAL` 개발 criterion이지 historical as-of, initial-release, pseudo-real-time actual이 아니다. 시간순 fold를 지켜도 이 label은 바뀌지 않는다.
2. Phase20에서 서로 다른 temporal method label이 동일 prediction을 복제하는 문제는 실제 alias다. 진짜 T1/T2/T3 구현, synthetic recovery, constraint·solver·fallback 시험과 code/spec hash가 없으면 후보로 세면 안 된다.
3. 동일 workbook의 province/activity view는 서로 다른 parent block일 수 있으나 독립 panel family는 아니다. shared revision·작성방법·물리파일 의존성을 family 최상위에 두어야 한다.
4. forward outer와 그 안의 forward inner, fold-local preprocessing, 공통 eligible fold universe, candidate별 alias/fallback receipt가 필요하다는 G의 지적에 동의한다.
5. annual aggregation residual, raw child-shape loss, post-reconciliation loss를 분리해야 한다. 연간 제약을 맞춘 사실은 quarterly operator 성능이 아니다.
6. KEPCO snapshot은 exact release가 봉인된 제한적 vintage diagnostic이 될 수 있지만, 전력을 GVA와 같은 estimand의 두 번째 transfer family로 셀 수 없고 동일 전력을 criterion과 predictor로 동시에 사용하면 무효다.
7. chain-linked real series의 산업 비가산성 때문에 활동을 합쳐 가짜 parent를 만들 수 없다. 다만 동일 활동의 연간→분기 composition은 해당 series의 공식 시간 집계 규칙이 확인되면 별도 평가 가능하다.
8. blocked candidate를 같은 round에서 새 후보로 교체하지 않고, 구현 완료는 새 preregistration round로 다루어야 한다.

## 가장 강한 반박

G의 가장 큰 과잉은 **panel-family 과반을 모든 numeric promotion의 공통 필수조건처럼 배치한 점**이다. 이 조건은 cross-panel transfer 또는 strong-transfer grade에는 필수지만, 단일 official workbook 안의 `within-family retrospective development` 수치 평가 자체를 금지하는 조건은 아니다.

판정 층위를 분리해야 한다.

| 질문 | family=1에서 가능 여부 | 최대 claim |
| --- | --- | --- |
| complete parent blocks에서 fixed baseline을 재현할 수 있는가 | 가능 | baseline diagnostic |
| 같은 workbook 안에서 candidate가 forward outer blocks에서 baseline보다 안정적인가 | 다른 gate 통과 시 가능 | within-family retrospective development |
| 다른 physical panel로 operator가 전이되는가 | 불가능 | not estimable |
| cross-panel transfer 또는 strong transfer인가 | 불가능 | no-go |
| clean confirmation / pseudo-real-time인가 | latest workbook만으로 불가능 | no-go |

따라서 family=1은 hierarchical family bootstrap과 transfer claim을 차단하지만, year/parent-block paired evidence까지 삭제하지 않는다. 반대로 within-family 수치가 가능하다는 이유로 family independence가 생기거나 transfer가 입증되는 것도 아니다.

두 번째 반박은 E와 G 모두 suppression을 언급하지만 **visible subcomposition의 허용 범위**를 충분히 명시하지 않았다는 점이다.

- 한 `region×activity×year`의 4개 quarterly child 중 하나라도 suppressed/missing이면 관측 quarter만 재정규화해 full-year composition으로 만들 수 없다. parent residual 복원도 금지한다.
- 공식적으로 정의된 complete lower-frequency bucket으로 lossless coarsen할 수 없다면 해당 parent block만 predictive metric에서 제외한다.
- 특정 province/activity series의 block 실패는 metadata로 사전 고정된 다른 complete series까지 자동 차단하지 않는다. 이것이 panel-local block exclusion이다.
- 다만 그 실패 block을 포함해야 하는 J-IT cell/joint outer cluster는 함께 차단된다. joint가 불완전한 child cube를 residual로 채워서는 안 된다.
- complete visible subset을 사용한다면 `visible_subcomposition`이라고 명시하고, full official universe와 분리된 subset ID, 포함·제외 block 수, 제외 mass/coverage, 사전고정 coverage threshold를 보고해야 한다. subset 결과를 전체 시도·활동으로 확대하지 않는다.

## 필수 수정

### 1. panel-local failure와 joint propagation matrix

Sol lock/manifest에 아래 상태 전파를 기계판독 가능하게 추가해야 한다.

| 실패 | 직접 차단 | dependent joint 전파 | 차단하지 않는 범위 |
| --- | --- | --- | --- |
| first-release/as-of archive 부재 | 해당 panel의 `PSEUDO_REALTIME`·revision claim | 같은 target/feature vintage를 요구하는 J-IT/J-ST/J-SIT pseudo-real-time mode | `LATEST_VINTAGE_STRUCTURAL`, 독립 S/I route |
| quarterly parent/child construct·aggregation 불명 | 해당 temporal series/panel mode | 그 series를 사용하는 모든 joint cell/cluster | 다른 공식 series와 독립 S/I panel |
| 한 parent block suppression/incomplete | 해당 block metric | 해당 block을 포함하는 joint outer cluster | 사전등록된 다른 complete blocks |
| chain-linked industry nonadditivity | 산업합 parent 및 그 joint margin | 산업합을 요구하는 J-IT/J-SIT | 개별 활동의 annual→quarter route |
| 유효 forward outer 부족 | 해당 panel-mode의 adaptive candidate comparison | 선택된 T operator를 요구하는 joint promotion | fixed baseline receipt, 독립 S/I experiment |
| candidate alias/implementation failure | 해당 candidate identity | joint에서 그 candidate를 구성요소로 쓰는 경로 | T0 또는 다른 READY candidate |
| physical panel family=1 | cross-panel transfer/strong-transfer claim | 독립-family 승리를 요구하는 joint promotion | within-family retrospective numeric evaluation |
| KEPCO construct mismatch | GVA same-estimand transfer count | KEPCO를 GVA joint actual로 쓰는 경로 | cross-estimand leakage/selector diagnostic |

`panel_status`, `mode_status`, `candidate_status`, `block_status`, `joint_dependency_status`를 한 개의 blanket PASS/FAIL로 축약하지 않아야 한다.

### 2. visible-subcomposition 계약

각 metric row 전에 다음을 잠근다.

- `official_child_universe_id`, `visible_child_universe_id`, complete/incomplete 사유.
- `parent_source`: official annual parent / complete child-sum counterfactual / unavailable.
- `subcomposition_mode`: full official / lossless coarsened / visible complete subset / blocked.
- suppression·missing·structural zero symbol map.
- block별 child coverage와 mass coverage, 전역 사전고정 최소 coverage.
- incomplete block의 renormalization/residual fill 금지 assertion.

visible subset은 값이나 성능을 본 뒤 선택하면 안 된다. schema, symbol, boundary, release 기준으로 사전 정의해야 한다.

### 3. release/vintage 계약

E의 계약을 다음처럼 더 엄격히 분리한다.

- `target_physical_source_id`, `target_snapshot_id`, `target_release_date`, `target_revision_date`, `target_available_from`.
- feature별 동일한 다섯 필드와 `feature_cutoff_eligible`.
- `evaluation_vintage_mode`: `LATEST_REVISED_STRUCTURAL`, `PSEUDO_REALTIME_FEATURES_LATEST_OUTCOME`, `PSEUDO_REALTIME_TARGET_AND_FEATURES`, `INITIAL_RELEASE_REVISION_STUDY` 중 하나.
- target과 feature가 같은 workbook/작성체계이면 `shared_revision_lineage=true`로 기록하고 external transfer로 세지 않는다.
- retrieval timestamp나 연말 proxy를 official release date로 대체하지 않는다.

현재 quarterly GRDP는 첫 번째 mode만 가능하다. KEPCO feature가 vintage-safe여도 GRDP outcome이 latest revised이면 두 번째 mode이지 true pseudo-real-time outcome이 아니다.

### 4. numeric GO 상태기계

E의 “GO for preregistration/implementation”과 G의 “성능 NO-GO” 사이를 다음 상태로 명확히 한다.

1. `GO_SCHEMA_IMPLEMENTATION_ONLY`: T0 canonical receipt, T1/T2/T3 genuine implementation/unit tests, fold-feasibility·universe·vintage manifest. actual score 금지.
2. `GO_FIXED_BASELINE_DIAGNOSTIC`: complete blocks와 parent contract가 닫힌 뒤 T0만 수치 재현. candidate promotion 금지.
3. `LIMITED_NUMERIC_WITHIN_FAMILY`: READY baseline+candidate가 있고, 공통 eligible forward outer가 최소 3개이며 adaptive 후보에는 outer-train별 유효 inner origin이 최소 2개, 모든 selection/preprocessing이 nested되고 visible-subcomposition coverage·alias·negative-control gate가 잠겼을 때만.
4. `LIMITED_NUMERIC_PSEUDOREALTIME_DIAGNOSTIC`: exact snapshot/release cutoff가 확인된 KEPCO 등에서 fixed spec만. 동일 estimand GVA transfer와 adaptive winner selection 금지.
5. `NO_GO_TRANSFER`: 독립 same-estimand physical panel family가 2개 미만이면 cross-panel/strong-transfer claim 금지.
6. `NO_GO_5PCT_SUPPORTED`: 최소 5 eligible forward outer, pooled+macro, relative improvement, strict fold majority, downside, raw non-worse, paired bootstrap, negative controls를 모두 통과하지 않으면 금지. 통과해도 single latest workbook이면 `within-family retrospective upper analog`가 상한이며 fine claim이 아니다.

현재 상태는 1번만 GO다. 2~4번은 각 계약을 통과할 때의 조건부 LIMITED이고, 5~6번은 현 evidence에서 NO-GO다.

### 5. promotion gate의 적용 범위

- pooled/macro co-gate, 상대개선, strict outer majority, worst degradation, 신규 고오차, small/large downside, raw non-worse, paired block bootstrap, negative controls는 within-family candidate adoption에 적용한다.
- strict panel-family majority는 cross-panel transfer에만 추가한다.
- family=1에서 family bootstrap 확률을 만들지 않는다. year/parent-block paired bootstrap을 development heuristic으로만 표시한다.
- candidate와 baseline은 같은 complete block universe에서 비교한다. 후보별 가용 fold가 다르면 교집합을 사전 고정하고 baseline-only extra folds를 분리한다.

## 반증시험

1. **Vintage cutoff falsification:** 각 outer cutoff 이후 release인 feature를 한 행이라도 허용하면 selector가 실패해야 한다. release를 retrieval date로 바꾼 fixture도 FAIL이어야 한다.
2. **Latest-vintage label test:** 모든 연도를 latest snapshot에서 읽어도 forward split만으로 mode가 pseudo-real-time으로 바뀌지 않아야 한다.
3. **Revision swap test:** latest target과 historical feature, historical target과 latest feature를 서로 다른 mode ID 없이 결합하면 verifier가 거부해야 한다.
4. **Visible-quarter mask test:** 4개 quarter 중 하나를 `suppressed`로 바꾼 synthetic block은 full composition metric에서 제외되어야 하며 관측 3개 quarter가 1로 재정규화되면 FAIL이어야 한다.
5. **Panel-local isolation test:** 한 activity-year block의 suppression이 다른 complete activity-year의 temporal status나 독립 industry/spatial route를 차단하지 않아야 한다.
6. **Joint propagation test:** 위 실패 block을 요구하는 J-IT joint cluster는 반드시 BLOCKED가 되어야 한다. residual fill로 joint가 PASS하면 FAIL이다.
7. **Nonadditivity test:** chain-linked activity들을 단순 합산해 parent를 만든 route는 차단하고, 공식 aggregation이 확인된 단일 activity annual→quarter route는 독립 판정을 받아야 한다.
8. **Fold feasibility test:** adaptive candidate가 최소 inner-origin 조건을 충족하지 못한 early outer를 candidate win 분모에 넣으면 FAIL. T0-only receipt는 별도 허용한다.
9. **Alias/reconciliation-collapse test:** raw prediction이 같은 label은 selection 전에 병합하고, raw는 다르나 post-reconciliation이 같으면 독립 win으로 세지 않아야 한다.
10. **Family relabel test:** 동일 workbook slice의 이름만 바꿔 family 수를 2로 만들면 transfer gate가 FAIL해야 한다.
11. **Construct transfer test:** KEPCO outcome을 두 번째 GVA family로 등록하거나 electricity criterion과 predictor를 동일 series로 두면 FAIL해야 한다.
12. **Negative controls:** target/temporal/industry permutation, `t+1`, noise feature, irrelevant-industry indicator, baseline reconstruction, feature-family removal을 동일 nested engine에서 실행한다. 정상 후보와 구별되지 않거나 future placebo가 promotion에 들어가면 중단한다.

## 판정

**판정: `LIMITED — GO_FOR_SCHEMA_IMPLEMENTATION_ONLY; NUMERIC_CONDITIONAL; TRANSFER_NO-GO`.**

- E의 temporal/vintage 분리와 G의 nested/alias/dependence 보강은 대체로 채택한다.
- 현재 즉시 허용되는 것은 candidate 구현·unit test·fold feasibility·release/universe manifest뿐이다.
- official quarterly GRDP의 numeric structural 평가는 blanket 영구 NO-GO가 아니라, complete visible-subcomposition, same-concept parent, 최소 공통 forward folds/inner origins, candidate identity, nested preprocessing, full within-family gate가 모두 잠긴 뒤 `LIMITED_NUMERIC_WITHIN_FAMILY`로 조건부 가능하다.
- first-release 부재는 pseudo-real-time/revision claim을 차단하지만 latest-vintage structural route를 자동 차단하지 않는다.
- family=1은 cross-panel transfer를 차단하지만 within-family retrospective block evidence를 자동 삭제하지 않는다.
- temporal panel/mode/candidate의 local 실패는 그 dependency를 사용하는 joint에만 전파한다. 독립 spatial/industry route나 해당 실패와 무관한 complete temporal blocks에는 전파하지 않는다.
- 어떤 결과도 clean confirmation, fine-cell accuracy, 2025/운영 성능, supported 5% 또는 final-cube 변경을 허용하지 않는다.

## 다음 단계

1. actual score 전에 temporal panel dependency DAG와 위 failure-propagation matrix를 Sol lock에 넣는다.
2. official/visible/coarsened child universe, suppression, parent source, coverage threshold를 metadata-only manifest로 고정한다.
3. target·feature release/vintage를 별도 field와 hash로 잠그고 현재 GRDP를 `LATEST_REVISED_STRUCTURAL`로 명시한다.
4. 연도별 outer/inner feasibility 표를 만들어 T0-only folds와 adaptive-candidate common folds를 분리한다.
5. READY/BLOCKED candidate, alias representative, fit budget, solver fallback, negative-control veto를 hash-lock한다.
6. 이 계약을 독립 verifier와 synthetic 반증시험이 통과한 뒤에만 별도 Sol이 `LIMITED_NUMERIC_WITHIN_FAMILY` 개방 여부를 판정한다.
7. joint는 축별 결과를 단순 승격하지 말고 dependency가 모두 PASS인 cell/outer cluster에 한해 새 preregistration으로 연다.
