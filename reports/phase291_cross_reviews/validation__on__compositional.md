# Phase291 Round 1 — validation statistician on compositional operator

## 검토 대상과 독립성

검토 대상은 `nested_validation_statistician.md`와 `compositional_operator.md` 두 문서뿐이다. 다른 Phase291 memo, cross-review, registry, status, actual, prediction, metric은 열지 않았고 수치실험도 수행하지 않았다. 따라서 아래 판정은 C1의 실행 전 식별성·검증 가능성·promotion 안전성에 관한 계약 심사이며 성능 판정이 아니다.

총평은 **CONDITIONAL**이다. `C1_OFFSET_SOFTMAX_RIDGE_V1` 한 family와 baseline만 common feasible folds에서 비교하는 축소 설계는 validation 계약에 맞는다. 그러나 pooling mode, zero metadata, native raw output, fold failure 및 alias 처리까지 route lock에 포함되지 않으면 C1은 실행 불가다.

## 동의

| 쟁점 | 판정 | 근거 |
|---|---|---|
| 후보·설정 budget | **SUPPORTED** | baseline 외 C1 한 후보, 작은 고정 Ridge grid, deterministic fit은 후보 최대치·candidate별 configuration 상한·seed 상한보다 보수적이다. 별도 CLR/ALR, ElasticNet, XGBoost 및 rescue grid를 금지한 것도 selection budget과 부합한다. |
| common folds | **SUPPORTED** | baseline parity, complete child universe, feature cutoff, schema gate를 먼저 닫고 baseline과 C1을 동일 common feasible outer fold에서 비교한다는 순서가 맞다. child row가 아니라 parent block을 fit·win·bootstrap 단위로 삼는 것도 pseudo-replication veto와 일치한다. |
| genuine target zero | **SUPPORTED** | cross-entropy가 공개 numeric target zero를 직접 허용하므로 response log transform용 임의 epsilon이 필요 없다. suppression·dash·unknown을 zero로 바꾸지 않는 계약도 맞다. |
| partial pooling의 표본 단위 | **SUPPORTED** | pooled slope와 shrinkage child intercept는 child-specific slope나 unpooled child model보다 보수적이다. pooling이 독립 block 또는 physical source family 수를 늘리지 않는다고 명시한 점도 타당하다. |
| raw/reconciled 경계 | **SUPPORTED** | softmax closure를 C1 native operator 안에 두고 그 뒤의 행정·산업 hierarchy projection만 reconciliation으로 분리하는 경계는 raw non-worse gate를 보존한다. |
| alias | **SUPPORTED** | canonical raw prediction hash 또는 엄격한 equality를 metric 판정 전에 병합하고, link equivalence와 exact prediction alias를 구분하는 규칙은 중복 후보·중복 win을 막는다. |
| physical-family claim ceiling | **SUPPORTED** | pooling, child 수, region 수가 늘어도 single physical family가 독립 확인·transfer 증거가 되지 않는다는 제한은 필수다. latest-revised 또는 derived-parent 조건에 따른 retrospective/ex-post ceiling도 유지해야 한다. |

## 강한 반박

첫째, industry에서 key-only support gate 결과에 따라 `u_i`를 켜거나 끄는 것은 두 mode가 하나의 candidate라는 이유만으로 configuration budget 밖에 놓일 수 없다. 서로 다른 route가 사전 잠금된 mode를 갖는 것은 허용되지만, 같은 route·fold에서 mode를 고르거나 실패 뒤 fully pooled로 후퇴하면 selection 또는 rescue다. `pooling_mode`, intercept penalty, unseen-child fallback을 fit 전에 route manifest에 고정해야 한다.

둘째, zero 때문에 발생한 수치 실패를 사후에 “infeasible fold”로 빼면 common-fold intersection이 결과 의존적으로 바뀐다. suppression token과 official zero metadata로 정해지는 eligibility만 value-blind exclusion에 사용할 수 있다. 공개 actual을 연 뒤 발견된 baseline-zero ambiguity나 invalid replacement는 해당 fold 삭제가 아니라 route failure로 전파해야 한다.

셋째, softmax로 합을 맞춘 share를 다시 “reconciled improvement”로 셀 수 없다. C1의 native raw는 이미 simplex에 닫힌 share이며, parent를 곱한 native allocation까지가 raw operator output이다. 그 이후 별도 hierarchy projection만 reconciled다. pre-softmax score는 진단값이지 baseline과 비교할 raw prediction이 아니다.

넷째, block-weighted loss는 child row pseudo-replication을 줄이지만 독립성을 새로 만들지는 않는다. outer win은 child·year-row가 아니라 사전 고정 outer cluster 하나당 하나이고, bootstrap도 physical family 내부 cluster uncertainty만 기술한다. child별 loss contribution, multiple regions 또는 여러 outer folds를 independent-family replication으로 promotion에 재사용하면 veto다.

## 필수 수정

- route manifest에 C1 canonical spec을 하나만 기록한다: feature list와 order, standardization fit scope, loss와 block weight, Ridge grid, tie-break, deterministic seed, `pooling_mode`, child-intercept constraint와 penalty, unseen-key behavior, zero policy, native raw key/order/precision/hash. 이 중 하나가 다르면 별도 configuration으로 budget에 계산한다.
- 각 route의 pooling mode는 key·support metadata만으로 outer 결과 전에 고정한다. inner 또는 outer 실패 뒤 mode 변경, penalty 변경, child-specific slope 추가는 금지한다. mode support가 fold마다 달라 common spec을 유지할 수 없으면 공통의 더 단순한 spec으로 사전 downgrade하거나 route를 중단한다.
- baseline zero는 official structural/rounded/true-zero 분류와 source resolution이 잠기기 전까지 **UNSUPPORTED**다. rounded-zero replacement가 허용되는 경우에도 replacement formula는 고정하고 epsilon search를 금지한다. suppression, missing, dash, unknown에는 replacement와 residual recovery를 모두 금지한다.
- common folds는 baseline과 C1 및 모든 enabled output에 동일해야 한다. schema·token·release metadata로만 lock하며, fit/metric 이후 fold 삭제는 허용하지 않는다. numerical failure는 predeclared failure로 기록하고 dependent aggregate decision에 전파한다.
- raw를 native softmax share와 그 parent allocation으로 정의하고, 별도 hierarchy projection만 reconciled로 정의한다. raw non-worse가 실패하면 reconciled 결과를 열더라도 promotion은 불가하다.
- alias 검사는 metric과 win count 전에 fold별 및 전체 canonical prediction에 수행한다. baseline alias, 다른 candidate alias, reconciliation collapse는 별도 evidence가 아니며 candidate·win·seed 반복으로 세지 않는다.
- claim label에 `physical_source_family_count=one`과 applicable vintage/derived-parent ceiling을 고정한다. primary·secondary bootstrap 모두 이 ceiling을 올릴 수 없으며 independent validation, transfer 또는 pseudo-real-time 표현을 금지한다.

## 반증시험

모든 시험은 prediction value를 보기 전에 실행 계약과 verifier assertion으로 잠가야 한다.

- **Budget falsifier:** canonical spec의 Cartesian product를 계산해 숨은 feature subset, zero rule, pooling mode, penalty 또는 seed가 configuration 상한 밖에 존재하면 C1을 중단한다.
- **Fold-identity falsifier:** baseline과 C1의 ordered outer/inner block-key hash가 하나라도 다르거나, actual 공개 뒤 eligibility가 바뀌면 route를 중단한다.
- **Zero falsifier:** baseline zero가 target-support 가능인데 official type·resolution이 없거나, suppression token이 fit 가능한 numeric으로 변환되면 route를 중단한다.
- **Pooling falsifier:** held-out target 정보로 child intercept 또는 mode를 정하거나, unseen child가 학습된 효과를 상속하거나, any fold에서 locked support gate가 깨지면 route를 중단한다.
- **Raw/reconciled falsifier:** native closure를 reconciliation gain으로 다시 세거나 raw gate보다 reconciled gate를 먼저 판정하면 promotion을 veto한다.
- **Alias falsifier:** canonical raw equality인 fit을 별도 candidate, outer win, panel win 또는 bootstrap evidence로 세면 결과 전체를 무효화한다.
- **Dependence falsifier:** child row, repeated year-row, outer fold 또는 region을 physical-family independent replicate로 재표본화하거나 claim을 승격하면 promotion을 veto한다.
- **Promotion falsifier:** common-fold baseline parity, raw non-worse, pooled/macro, outer-majority, panel-majority, large/small/near-zero, worst-block, primary bootstrap, reconciliation, accounting/identity 및 negative-control gate 중 하나라도 실패하면 C1을 유지 후보로 승격하지 않는다.

## 판정

`C1_OFFSET_SOFTMAX_RIDGE_V1`: **CONDITIONAL**. Simplex-native offset softmax, block-weighted Ridge, 한 후보·작은 deterministic grid, common-fold comparison 자체는 지원한다. 다음 세 상태는 구분한다.

- **SUPPORTED:** route-level pooling mode와 full fit spec, zero metadata, common fold keys, native raw/reconciled boundary, alias rule이 모두 hash-lock된 경우.
- **UNSUPPORTED:** baseline zero의 종류·resolution이 불명확하거나 partial-pooling support와 unseen-key behavior가 잠기지 않은 경우.
- **VETO:** suppression 치환, 사후 fold 제거, rescue mode/grid/feature 변경, reconciliation-only promotion, alias의 별도 win 계산, single-family를 독립 transfer로 해석하는 경우.

이 조건을 통과해도 promotion은 자동이 아니다. 모든 사전등록 gate를 동일 common folds에서 통과해야 하며, physical family가 하나인 한 최종 claim은 retrospective within-family development 또는 더 낮은 applicable ceiling에 머문다.

## 다음 단계

Sol은 numeric authorization 전에 route별 canonical C1 spec과 pooling mode, official zero classification, common outer/inner key hashes, native raw/reconciled identity, alias receipt, physical-family claim ceiling을 하나의 manifest dependency로 고정해야 한다. 하나라도 닫히지 않으면 baseline-only로 종료한다. 닫힌 경우에도 첫 실행은 baseline 대 C1의 단일 비교이며, 실패한 C1을 다른 composition transform·pooling mode·feature·seed로 대체하지 않는다.
