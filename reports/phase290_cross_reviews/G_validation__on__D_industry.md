# 검토 대상과 독립성

검토 대상은 `reports/phase290_agent_memos/D_industry_operator.md`이며, G(`nested_validation_statistician`) 관점에서 fold feasibility, legacy16 사후선택, parent·visible composition, cluster 단위, 후보 탐색 budget, promotion·control을 독립 검토했다. Phase290 actual·prediction·metric은 열거나 계산하지 않았다.

D 메모는 산업 construct와 suppression 위험을 상당히 정확히 제한한다. 다만 “5개 연도 LOYO”라는 겉보기 outer 수가 lagged VA feature lineage와 inner selection을 반영한 실제 공통 fold 수와 다를 수 있고, 산업·지역·연도가 같은 composition 및 동일 조사표 안에서 중첩된다는 점이 실행 계약으로 충분히 닫히지 않았다. schema gate가 통과해도 아래 통계 gate를 통과하기 전 numeric run은 승인할 수 없다.

## 동의

1. `DT_1FS1101 T06`을 10명 이상 사업체 조사 부가가치라는 자체 estimand로 한정하고 지역계정 GVA·매출·출하액과 합치지 않는 것은 타당하다.
2. `legacy_positive_complete_16`이 actual 존재·양수·5개년 완전성을 이용한 disclosure/outcome-selected subset이며 primary·adoption·5% 근거가 될 수 없다는 판정에 동의한다.
3. explicit `C 제조업/T06` parent를 우선하고, visible-child sum을 official parent라고 부르지 않으며 suppression residual 복원을 금지한 것은 필수다.
4. official hierarchy, suppression 상태, 2024 KSIC bridge를 actual 성능보다 먼저 닫아야 한다.
5. target-year T01/T02가 같은 release의 companion item이면 post-publication allocation feature일 뿐 pseudo-real-time predictor가 아니라는 구분이 옳다.
6. industry child 행을 독립 sample로 세지 않고 family 또는 parent composition을 outer unit으로 취급해야 한다.
7. 동일 KOSIS 조사표의 여러 지역은 region outer cluster를 늘릴 수 있어도 독립 panel family를 늘리지 않는다는 제한에 동의한다.
8. raw와 post-closure prediction, alias, fallback을 분리하고 flexible XGBoost를 작은 panel에서 사전 제외한 방향은 합리적이다.

## 강한 반박

**1. Track Y-S의 비연대기 LOYO는 lagged VA를 통해 outer target이 train feature로 되돌아올 수 있다.**

outer에서 연도 `t`의 T06 child vector를 숨겨도 training에 `t+1`이 남아 있고 그 행의 lagged VA feature가 `t`의 T06을 사용하면 outer actual이 training feature에 유입된다. 예를 들어 2022를 outer test로 두고 2023을 train에 남기면 I0/I2/I4/I5의 2023 lag가 2022 outer target을 참조할 수 있다. “test보다 미래인 VA를 I0에 쓰지 않는다”만으로는 부족하며 후보·feature 전체에 lineage purge가 필요하다.

- 각 outer `t`에서 `t`의 target을 feature ancestor로 사용하는 모든 train/inner row를 제거한다.
- lag 1이면 적어도 `t+1` train row를 purge하고, rolling/window feature면 전체 dependency window를 purge한다.
- purge 후 모든 후보가 공유하는 outer/inner fold 수를 다시 계산해야 한다.
- candidate-specific leakage 제거로 서로 다른 fold를 쓰지 말고, tuning 후보 간 비교는 공통 eligible fold에서만 수행한다.

연도 5개에서 outer 하나와 그 feature descendants를 제거하면 inner 선택에 남는 독립 year composition은 매우 적다. 8개 penalty 또는 12개 config를 선택할 만큼 inner origin이 확보되지 않을 가능성이 높다. outer `≥3`은 표면적인 연도 수가 아니라 purge·lag·fallback·suppression·KSIC gate 후의 공통 feasible outer 수여야 한다.

Track Y-C도 메모 자체가 candidate-evaluable outer 0–2이면 `INSUFFICIENT_NO_NUMERIC`이라고 정했다. 2023·2024 두 origin만 제안된 현재 형태에서는 numeric stress 결과를 만들 수 없으며, 이 track을 Y-S promotion의 보조 승리로 세어서는 안 된다.

**2. I0은 현재 하나의 후보가 아니라 fold에 따라 identity가 바뀌는 복합 정책이다.**

직전 VA share와 Phase44/45 frozen fallback은 서로 다른 정보·construct를 쓰는 prediction rule이다. 2020 또는 purge로 lag가 없는 fold에서 fallback을 쓰고 나머지 fold에서 lag rule을 쓰면, 한 candidate의 outer 평균이 서로 다른 operator를 합친다. D가 “하나의 모델 승리로 세지 않음”이라고 했지만 metric·promotion에서 어떻게 분리할지가 없다.

사전에 하나의 deterministic missing-lag policy를 model spec의 일부로 잠그고, `I0_LAG`와 `I0_FROZEN_FALLBACK`의 fold receipt를 별도로 보고해야 한다. 공통 비교에서는 모든 후보에 같은 fold universe와 동일한 lag-availability 조건을 적용하거나, fallback-only fold를 promotion 분모에서 제외해야 한다. 제외는 결과 확인 전에 결정해야 한다.

**3. `U_STABLE_BRIDGE`가 official parent의 full child universe라는 보장이 없다.**

explicit parent가 관측되어도 stable bridge가 일부 suppression·unmapped·other industry를 제외하면 `Σ_visible y_j/T<1`이다. 이때 visible child만 softmax로 합 1을 만들면 숨은 mass를 공개 산업에 재배분한다. 반대로 visible-child sum을 분모로 쓰면 official-parent allocation이 아니라 공개 subcomposition shape 문제다.

각 block을 다음처럼 나눠야 한다.

- `FULL_OFFICIAL`: explicit same-construct parent와 official child universe 전체가 관측·bridge됨.
- `VISIBLE_CONDITIONAL`: 공개 공통 support의 `y_j/Σ_visible y`만 평가하며 coverage `Σ_visible y/T`를 별도 보고.
- `COUNTERFACTUAL_CHILD_SUM`: explicit parent가 없지만 source-defined child 목록 전체가 관측된 별도 counterfactual.
- `UNUSABLE`: suppression·other·bridge 때문에 위 어느 것도 닫히지 않음.

VISIBLE_CONDITIONAL과 COUNTERFACTUAL 결과는 explicit-parent full allocation metric, pooled WMAPE, promotion, 5%에 섞을 수 없다. actual parent는 accounting anchor이지 보이지 않는 산업 composition을 복원하는 정보가 아니다. `U_LEGACY_16`은 모든 연도에서 관측된 공개 subcomposition일 뿐 FULL_OFFICIAL이 아니다.

**4. legacy16은 별도 진단으로 재실행해도 selection bias가 사라지지 않는다.**

legacy16은 전 기간 actual의 존재·양수를 사용했으므로 chronological fold에서도 미래 outcome status가 universe selection에 들어 있다. 따라서 재현 결과는 historical prediction backtest가 아니라 이미 노출된 고정 subset의 기술적 reproduction이다.

- legacy16에서 나온 alpha 우열, 산업별 오차, 좋은/나쁜 연도는 Phase290 후보·grid·threshold·family·control calibration에 재사용하면 안 된다.
- “I0이 강하다”는 prior knowledge는 보수적 baseline 유지 이유일 수 있지만 새 promotion의 독립 증거가 아니다.
- legacy16 fold 승리나 bootstrap row는 primary outer/family/region majority에 산입하지 않는다.
- official universe를 구성한 뒤 legacy16과의 차이를 actual magnitude가 아니라 code/status/selection-rule receipt로만 비교한다.

**5. industry-family와 region의 cluster hierarchy가 서로 다른 질문에 맞게 분리되지 않았다.**

Track F에서 held-out family가 outer win 단위라면 같은 family의 여러 year·region 관측은 하나의 transfer cluster에 속한다. Track R에서 leave-one-region-out을 하면 최상위 outer win 단위는 region이며, `region×year composition`을 서로 독립 cluster로 세면 region-level 반복수가 부풀려진다. 동일 조사 source의 revision·suppression 정책은 모든 지역 위의 공통 dependence다.

- Track F: industry family를 최상위 평가 cluster로 하고, 그 안의 region/year는 반복 측정으로 취급한다.
- Track R: region을 최상위 outer cluster로 하고, 그 안의 year/family는 반복 측정으로 취급한다.
- 결합 분석: physical survey source를 최상위 provenance family로 보존하고 region과 industry-family가 교차하면 사전고정 multiway cluster 또는 outer-fold delta 집계를 사용한다.
- parent composition의 child 산업 행을 bootstrap하지 않는다.

F_RESIDUAL_TRANSFER에서 held-out family의 과거 T06 offset을 허용하는 것은 cold-family transfer가 아니라 residual-function 일반화다. ILR/softmax 좌표는 composition 전체를 공동 변환하므로 held-out part의 target 정보나 full-composition normalization이 train transform에 유입되지 않는지 별도 검증해야 한다. F_COLD_FAMILY만 unseen-family transfer 증거이며, 두 track을 합산하면 안 된다.

**6. 명목상 후보 5개라도 effective search budget은 작은 fold 수에 비해 과도하다.**

I2의 “Ridge 또는 ElasticNet”은 하나를 사전선택하지 않으면 두 model family다. I0의 fallback도 별도 identity이고, I1 사업체 sensitivity가 후보가 되면 registry 수가 늘어난다. 여기에 I2 8개, I4 12개, I5 12개 config를 3–5개 year block에서 고르면 selection variance가 지배할 가능성이 높다.

- Ridge/ElasticNet 중 하나, family definition, reference/ILR basis, zero rule을 lock 전에 고정한다.
- 후보 수뿐 아니라 총 config × inner fold × outer fold fit 수와 effective train blocks/config 비율을 gate로 둔다.
- 최소 inner origin 수를 충족하지 못하는 flexible I4/I5는 `BLOCKED_INFEASIBLE`로 두고 결과를 본 뒤 단순화하거나 대체하지 않는다.
- Track Y, F, R에서 같은 이름이라도 feature availability와 fit universe가 다르면 서로 다른 identity/hash로 관리한다.

**7. promotion·negative-control 계약이 서술형이라 실행 판정이 모호하다.**

“macro non-worse, fold majority, worst block, 신규 고오차, paired uncertainty”는 방향만 있고 수치·엄격한 분모가 없다. 산업축 promotion에는 최소 다음 co-gate가 모두 필요하다.

- 같은 construct·같은 composition mode에서 pooled WMAPE 상대개선 `≥1%`.
- macro parent-block WMAPE 비열화 또는 사전고정 `≥0.5%` 개선.
- common eligible outer fold의 엄격한 과반 승리.
- Track F에서는 industry-family, Track R에서는 region의 엄격한 과반 승리. 동일 source 여러 지역을 panel-family 과반으로 바꾸지 않는다.
- worst eligible parent-block 열화 `≤2.0%p`.
- positive·observable·사전 minimum denominator cell에 한정한 신규 `APE>20%` 증가 gate와 zero/near-zero absolute/share-error gate.
- 올바른 cluster 단위 paired bootstrap `P(candidate better)≥0.80`; cluster가 적으면 완화하지 않고 grade를 낮춘다.
- raw operator 비열화, suppression/bridge/alias/leakage veto 0.

현재 D 메모에는 full falsification suite가 없다. 최소 target shuffle, industry-label/family permutation, year-order 또는 lag shift, baseline reconstruction, random-noise feature, feature-family removal, target-year companion-feature permutation, reconciliation-only ablation을 같은 nested engine과 fit budget으로 실행해야 한다. control은 후보 pool이 아니며, 결과를 보고 후보/grid를 수정하는 근거로 사용할 수 없다.

## 필수 수정

1. 연도별 target/feature lineage DAG를 만들고 outer target을 ancestor로 쓰는 train·inner row의 purge 규칙을 hash-lock한다.
2. suppression·KSIC·lag·purge 후 후보 공통 outer/inner feasibility 표를 만든다. 최소 outer 3, 최소 inner origin 수, 공통 fold 제외 사유를 결과 전 동결한다.
3. I0 lag/fallback identity와 metric 분모를 분리하고, 후보별 fold 차이를 금지한다.
4. block registry에 `composition_mode`, explicit parent 상태, official child count, visible child sum, visible mass coverage, common-support hash, other/unclassified 상태를 추가한다.
5. legacy16을 `DESCRIPTIVE_REPRODUCTION_ONLY`로 잠그고 candidate selection·promotion·control threshold·fold majority 입력을 모두 금지한다.
6. zero-retune region transfer는 source regions만으로 candidate·hyperparameter·preprocessing을 잠그고 포항 target label 접근 0 receipt를 남긴다. 포항 적응 arm은 별도 claim으로 분리한다.
7. Track F와 R 각각의 최상위 cluster, 반복 측정, multiway dependence, paired bootstrap algorithm을 하나씩 사전등록한다.
8. I2 family 선택, 전체 config/fit budget, 최소 blocks/config, infeasible candidate 대체 금지를 candidate registry에 넣는다.
9. 위의 pooled+macro·outer/family/region majority·downside·bootstrap·raw·veto gate를 정확한 metric schema로 동결한다.
10. negative-control별 expected direction과 실패 시 중단 규칙을 작성한다.

## 반증시험

1. **Lag ancestry test:** outer year `t`를 숨겼을 때 모든 train/inner feature의 source keys에 `t/T06`이 0건인지 검사한다. `t+1` lag에서 발견되면 fold를 purge하고 feasibility를 재계산한다.
2. **Common-fold test:** 모든 비교 후보의 outer/inner test-key hash가 동일한지 확인한다. 후보별 hash가 다르면 metric을 열지 않는다.
3. **Legacy selection placebo:** official universe에서 공개·positive 여부만으로 legacy rule을 재현하되 값과 성능을 사용하지 않고 selection receipt가 과거 16개와 일치하는지만 확인한다. 불일치는 legacy 재현 label도 철회한다.
4. **Visible-mass mask test:** synthetic complete composition 일부를 suppressed로 mask한다. visible-only softmax가 숨은 mass를 재배분하거나 FULL metric으로 남으면 pipeline을 기각한다.
5. **Parent-route test:** explicit parent, visible conditional, child-sum counterfactual의 metric table·hash·claim label이 절대 합쳐지지 않는지 확인한다.
6. **ILR holdout leakage test:** held-out industry family actual이 basis, centering, zero rule, scaler, normalization에 사용되지 않는지 access log로 검증한다.
7. **Region zero-retune canary:** 포항 actual·target-fitted scaler·random effect 접근을 실패시키고 source-only artifact prediction hash가 유지되는지 확인한다.
8. **Cluster placebo:** child-row, region×year, region, industry-family, physical-source 단위 bootstrap을 진단 비교한다. 더 세밀한 단위에서만 `P≥0.80`이면 promotion을 거부한다.
9. **Alias/fallback test:** raw prediction hash와 사전 tolerance로 alias를 inner selection 전에 합치고, I0 fallback 선택률과 I4/I5 baseline fallback률을 outer별 보고한다.
10. **Negative controls:** target shuffle, industry-family permutation, temporal lag shift, baseline reconstruction, noise injection, feature removal, companion-feature permutation, reconciliation-only ablation을 동일 fold·budget에서 실행한다.

## 판정

**`LIMITED_GO_FOR_SCHEMA_AND_VALIDATION_LOCK_ONLY`; numeric actual·metric·model run은 `NO-GO`.**

D의 construct·suppression·legacy16 제한은 타당하지만, 현 Track Y-S는 lagged VA 때문에 nonchronological outer target이 이후 train feature로 유입될 수 있다. purge 후 common feasible folds와 inner selection capacity가 확인되지 않았고, official parent/full composition과 visible subcomposition의 metric 분리, industry-family/region cluster hierarchy, 전체 promotion·control gate도 아직 실행 가능한 수준으로 잠기지 않았다. 이 문제는 model 선택 이전의 validation design 결함이므로 schema gate 통과만으로 성능 실행을 승인할 수 없다.

## 다음 단계

1. actual 값을 열기 전에 schema/codebook으로 official parent·child universe·suppression·2024 bridge와 composition mode를 확정한다.
2. target/feature lineage와 purge를 적용한 후보 공통 fold-feasibility manifest를 만든다.
3. I0 fallback, I2 model family, I4/I5 feasibility, 전체 config/fit budget을 잠그고 blocked 후보 대체 금지를 명시한다.
4. Track Y/F/R별 outer unit과 bootstrap unit, zero-retune access guard, full promotion·negative-control gate를 Sol Lock에 반영한다.
5. synthetic fixture로 lag leakage, visible-mass, ILR holdout, alias/fallback, cluster placebo를 통과한 뒤 numeric run 승인 여부를 다시 판정한다.

본 검토에서는 Phase290 actual·metric을 계산하지 않았고 code·data를 수정하지 않았다.
