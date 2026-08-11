# 역할

`resolution_contract_methodologist`의 독립 Round 0 메모다. 지역·시간·업종 배분 연산자를 직접 actual이 존재하는 상위 해상도의 동형 과제에서 검증하기 위한 해상도 대체 계약을 정의한다. 이 메모는 다른 Phase289 agent memo를 열람하지 않고 작성했다.

검토한 권위 입력은 Phase289 Goal 원문, 저장소 `AGENTS.md`, Phase288 final handoff·no-actual claim contract·estimand/proxy contract, Phase45·278·279·285 보고서다. `docs/index.md`는 현재 저장소에 존재하지 않아 읽을 수 없었다. 현재 브랜치는 `codex/pohang-phase289-upper-actual-analog-validation`, 기준 HEAD는 `89e42f376c400ae3fe586978beef1f0f71d8411f`다.

이 역할의 결정 범위는 검증 과제, 변환, metric, 주장과 hard gate의 방법론 계약까지다. 실제 source 가용성 확정, route 선택, 모델 구현, 성능 판정은 각각 source scout, Sol, implementation owner와 red-team의 책임이다.

## 확인한 사실

1. 최종 관심대상은 `읍면동 × KSIC 소분류 × 월간 GVA/매출`이나, 같은 정의의 직접 actual은 없다. 따라서 이 해상도에서 pseudo-actual, MAE·WMAPE 또는 “평균 오차 5% 이내” 주장은 만들 수 없다.
2. Phase288의 bounded end state는 `baseline_only_with_uncertainty_metadata`이며 Phase279와 final cube는 불변이다. F41 수행지 건축활동과 F37 처리시설 활동은 사업체 소재지 매출 actual이 아니므로 Phase289의 criterion으로 승격할 수 없다.
3. 현재 권위 baseline 숫자는 산업 중분류 구조 8.4941%p, 읍면동×중분류 공간구조 2.8744%p, 남·북구×중분류 매출구조 8.8019%p, 소분류 fallback 4.9754%p다. 이들은 대부분 share MAE의 **퍼센트포인트**이며, value WMAPE 5%와 단위·표본·가중이 다르다. 4.9754%p가 5%보다 작다는 이유로 “평균 예측오차 5% 이내”라고 해석해서는 안 된다.
4. Phase285에서 업종군 공간보정은 2.874%p에서 2.871%p로 0.004%p만 개선되어 안전·materiality gate를 통과하지 못했다. 구 단위 업체수·종사자수 직접혼합도 8.802%p에서 9.588%p로 악화됐다. 강한 baseline과 목표업종 actual을 제외한 선택이 필수다.
5. 포항 2024 남·북구 매출은 이미 discovery와 후보 screen에 노출됐고 독립 연도는 하나뿐이다. 새 confirmatory 성과로 재사용할 수 없다.
6. reconciliation으로 `sum(child)=parent`를 강제한 결과는 coherence 또는 회계검사다. held-out child actual의 분포를 맞혔다는 증거는 아니다. IMF QNA Manual도 benchmarking을 고빈도 움직임을 보존하면서 저빈도 benchmark에 맞추는 제약 문제로 설명하며, Denton도 독립 annual total과의 일치 및 인위적 단절 억제가 목적이다.
7. 상위 검증은 단순히 더 큰 지역·더 긴 기간·더 넓은 업종이면 되는 것이 아니다. target construct, local-unit 기준, parent-child 연산, feature family, parent 내부 변환, baseline residual, 정보시점과 평가 단위가 동형이어야 한다.
8. GVA analog의 PASS는 GVA 배분에만, 매출 analog의 PASS는 매출 배분에만 직접 적용된다. 매출과 GVA를 하나의 criterion으로 섞거나 한쪽의 PASS를 다른 쪽의 정확도 근거로 사용할 수 없다.
9. 상위 actual을 이용한 결과도 “세부 정확도 검증”이 아니라 `upper-resolution validated transfer candidate`의 근거일 뿐이다. fine cube의 정확도와 operational adoption은 별도 Goal과 직접 actual 없이는 승인할 수 없다.

## 사용 가능한 데이터

| 자료 | 직접 관측 construct | 해상도·기간 | 방법론상 허용 역할 | 현재 한계 |
| --- | --- | --- | --- | --- |
| 포항 제조업 부가가치·종사자 | GVA·종사자 | 포항시 × 제조업 중분류 16개 × 연, 2020~2024 | 제조업 전체→중분류의 산업축 GVA analog, rolling-year 평가 | 한 지역뿐이며 feature vintage와 최초공표값 확인 필요 |
| 포항 사업체수·종사자 | 사업체수·종사자 | 29개 읍면동 × 중분류 74개 × 연, 2023 | fine spatial feature family의 availability·변환·회계 검증 | GVA·매출 child actual이 아니며 외부 연도 1개 |
| 포항 사업체수·종사자·매출 | 사업체수·종사자·매출 | 남·북구 × 검증 중분류 약 70개 × 연, 2024 | discovery 진단 및 metric software check | discovery 노출, 두 child·한 연도라 confirmatory outer test 불가 |
| Phase278 예측비중·오차 | 읍면동 중분류 공간구조 | 29개 읍면동 × 74개 중분류 | 현행 공간 baseline과 split 설계의 기준 | GVA·매출 fine actual은 아님 |
| Phase279 예측비중·오차 | 남·북구 중분류 매출구조 | 2개 구 × 약 70개 중분류, 2024 | 구 단위 강한 baseline과 discovery exposure ledger | 새 confirmatory actual로 재사용 금지 |
| Phase45 산업 앵커와 소분류 fallback | 중·소분류 구조 | 시·산업, 서로 다른 기준시점 | 산업 baseline과 제한 fallback | current fine cube 직접 정확도가 아님 |
| Phase285 과거 backtest | 제조업 연간 및 제한된 실시간 신호 | 2020~2024 또는 2024 단일 외부연도 | 실패 후보·selection exposure·baseline strength 확인 | 6월 단일 개선을 일반화할 수 없음 |

현재 즉시 실행 가능성이 가장 높은 것은 `포항 제조업 전체 GVA → 제조업 중분류 GVA`의 연도 rolling 산업 analog다. 다만 최초 두 연도를 학습에 사용해도 독립 outer year 수와 feature availability가 hard gate를 만족하는지 사전검토가 필요하므로 즉시 GO가 아니라 LIMITED다.

source scout가 공식 child actual을 확보할 경우 사용할 우선 후보는 다음과 같다. 후보 순서는 actual을 열기 전에 고정한다.

| 우선순위 | 축 | 동형 상위 유사과제 | 필요한 공식 actual | 동형성 판단 |
| ---: | --- | --- | --- | --- |
| 1 | 지역 S-A | 광역시도 부모 → 시군구 child, 동일 산업·연도 | 동일 construct의 parent·child GVA 또는 매출 | 지역 분할 연산과 parent-relative feature를 그대로 재현할 수 있어 가장 강함 |
| 2 | 지역 S-B | 시군구 부모 → 일반구 child, 동일 중분류·연도 | 같은 local-unit 기준의 구별 매출 또는 GVA | fine EMD와 한 단계 차이나지만 2-child·단년도이면 표본이 부족함 |
| 1 | 시간 T-A | 연간 부모 → 분기 child, 동일 지역·산업 | 공식 분기 GVA 또는 매출과 연간 benchmark | 월 share 대신 분기 share를 예측하며 indicator→share→Denton residual 구조가 동형 |
| 2 | 시간 T-B | 연간→월 예측을 분기 actual로 평가 | 공식 분기 criterion과 월별 as-of indicator | 월 개별 accuracy가 아니라 분기 합산 shape만 검증 가능 |
| 1 | 업종 I-A | 제조업 전체 부모 → 제조업 중분류 child | 포항 2020~2024 중분류 GVA | 현재 확인된 actual 중 가장 직접적이며 GVA 산업 연산에 한정해 동형 |
| 2 | 업종 I-B | 대분류 부모 → 중분류 child, 복수 지역·연도 | 동일 construct·KSIC revision의 child GVA 또는 매출 | fine 중분류→소분류와 동일한 산업계층 연산을 재현할 수 있음 |
| 1 | 결합 J-SI | 광역시도/시군구 × 중분류 × 연 | 동일 cell의 공식 GVA 또는 매출 | 공간×산업 pairwise 검증만 허용 |
| 2 | 결합 J-IT | 광역시도 × 중·대분류 × 분기 | 동일 cell의 공식 GVA 또는 매출 | 산업×시간 pairwise 검증만 허용 |

## 사용 불가능한 데이터

1. `읍면동 × KSIC 소분류 × 월간 GVA/매출` actual은 0행이다. 이 target의 train, validation, test, oracle tuning과 numeric accuracy claim은 모두 불가능하다.
2. 2023 읍면동 사업체수·종사자와 F41/F37·공장·시설 activity는 feature 또는 proxy일 수 있으나 GVA·매출 criterion actual로 사용할 수 없다.
3. 2024 남·북구 매출은 한 개 outer year이고 discovery에 노출됐다. 새로운 confirmatory fold로 셀 수 없다.
4. 현재 지정 문서만으로는 공식 `지역 child × 동일 산업 × 동일 연도` GVA/매출 패널, 공식 분기 GVA/매출 criterion, 또는 2축·3축 결합 actual 큐브의 사용 가능성이 입증되지 않았다. source scout가 raw·schema·vintage를 검증하기 전에는 숫자를 만들 수 없다.
5. current snapshot을 과거 예측시점의 historical vintage로 사용할 수 없다. release date가 없는 lag도 누수 여부를 판정할 수 없으므로 제외한다.
6. 서로 다른 경제개념을 붙인 혼합 criterion은 사용할 수 없다. 예를 들어 종사자 actual로 GVA candidate를 평가하거나 시설 처리량으로 매출 accuracy를 평가해서는 안 된다.
7. 상위합이 알려진다는 사실만으로 child actual을 역산한 값, interpolation 결과, reconciled output 또는 baseline output을 actual로 사용할 수 없다.
8. 비밀보호·마스킹 cell을 0으로 해석하거나 parent 잔차로 역산해 child actual을 만들 수 없다. suppression 때문에 composition이 닫히지 않으면 해당 parent block은 사전규칙에 따라 제외하거나 BLOCKED로 둔다.

## 권장 실험

**1. 해상도 대체의 불변 연산 계약**

각 축은 다음 하나의 공통 문제로 표현한다. parent block을 `g`, 그 안의 child를 `c`, 공식 actual을 `y_gc`, parent total을 `T_g=sum_c(y_gc)`, actual share를 `s_gc=y_gc/T_g`, 사전동결 baseline share를 `b_gc`라 한다.

```text
train-only official child actual
  -> parent 내부 actual composition s
  -> parent 내부 baseline composition b
  -> ilr/clr(s) - ilr/clr(b) residual
  -> parent-relative feature로 global pooled residual 예측
  -> inverse log-ratio composition
  -> nonnegative child shares summing to 1
  -> parent total reconciliation
```

zero가 존재하면 임의 epsilon을 사후 선택하지 않는다. 구조적 zero, sampling zero와 suppression을 구분하고, 사전등록된 zero-aware two-part model 또는 검증 가능한 multiplicative replacement만 허용한다. zero provenance를 판정할 수 없으면 Aitchison metric과 log-ratio 후보는 그 block에서 BLOCKED다.

**2. 세부 target과 analog의 변환 대응표**

| 연산 단계 | 세부 적용 | 상위 analog | 동형성을 증명하는 불변식 | 금지되는 대체 |
| --- | --- | --- | --- | --- |
| 지역 parent-child | 포항시/상위산업·연 총량 → 읍면동 | 광역시도→시군구 또는 시군구→일반구 | 경계 안 child가 parent를 완전·배타적으로 분할 | 시설주소, 수행지 또는 기관주소를 local-unit 소재지로 간주 |
| 시간 parent-child | 연간 총량 → 12개월 | 연간→4분기 또는 분기→월 | flow 변수는 child 합이 parent flow와 동일 | stock·누계·event를 연간 flow처럼 합산 |
| 업종 parent-child | 중분류 총량 → 소분류 | 대분류→중분류 또는 제조업 전체→중분류 | 동일 KSIC revision에서 child 코드가 parent를 완전 분할 | KSIC revision 혼합, 분류불능 잔차의 임의 배분 |
| 경제적 target | GVA 또는 매출을 별도 산출 | 같은 GVA 또는 같은 매출 | 가격기준·명목/실질·사업체/local-unit·회계기간 동일 | GVA PASS를 매출 PASS로, 종사자를 target actual로 전용 |
| feature family | 사업체·종사자·생산·시설·고빈도 활동 | 같은 source family를 상위 child로 집계 | fine 적용 시 실제 이용 가능한 원자 feature만 사용 | 상위에만 존재하는 GVA-derived feature 사용 |
| normalization | parent 내부 share·mean ratio·rank·z·LQ·lag | 동일 공식과 train-only parameter | 분모, winsor, scaling, missing rule가 동일 | 전체기간 scaler, target-year parent/child actual-derived weight |
| baseline | Phase278/44·45/Denton·직전구조 | 해당 analog의 같은 indicator/Denton/직전구조 | candidate는 baseline log-ratio residual만 보정 | 약한 uniform baseline만 제시해 개선 부풀리기 |
| response | 미관측 fine child share | held-out 공식 child share | analog에서만 actual response를 열고 같은 simplex 표현 사용 | reconciled prediction을 response로 사용 |
| model | global pooled Ridge/제한 residual·shrinkage | 동일 계열 또는 더 단순한 동형 계열 | 후보·grid·stopping rule 사전동결 | 결과를 본 뒤 축·업종별 모델 교체 |
| reconciliation | predicted share×parent total | predicted share×official 또는 forecast parent | raw와 reconciled prediction을 모두 보존 | 합계오차 0을 accuracy 개선으로 계산 |
| split | fine 적용에는 학습된 frozen operator만 사용 | region/year/industry parent block outer holdout | outer child actual은 selection·fit에 0회 사용 | child 행을 무작위 분할해 같은 composition이 train/test에 걸침 |
| 주장 | 구조적 전이 후보 | upper-resolution actual 성능 | analog 해상도·construct·기간을 문구에 명시 | fine 3D accuracy 또는 operational adoption 주장 |

**3. 축별 실행 설계**

- 지역: 다른 지역 또는 다른 연도 parent block으로 학습한 뒤 `region×industry×year`를 통째로 holdout한다. province→sigungu가 가능하면 leave-one-province-out을 주 진단으로 추가한다. 구가 두 개뿐인 포항 2024는 software fixture/discovery로만 남긴다.
- 시간: rolling-origin으로 target year `t`의 모든 분기를 outer test로 둔다. `t` 이후 공표·수정 지표는 제외하고 annual→quarter Denton을 강한 baseline으로 둔다. annual sum 오차는 회계 metric, quarter shape 오차는 predictive metric이다.
- 업종: year block, leave-one-middle-industry-out, 가능하면 leave-one-region-out을 사용한다. 포항 제조업 2020~2024는 GVA analog만 평가하며 한 지역 의존성을 transfer limitation으로 기록한다.
- 결합: 개별 축 PASS 후 실제로 존재하는 같은-cell actual에서만 J3 또는 pairwise J2를 실행한다. 3축 actual이 없으면 pairwise 결과를 full 3D 성능으로 확대하지 않는다.

**4. aggregation check와 predictive validation의 분리**

| 구분 | 입력 | 계산 | 판정할 수 있는 것 | 판정할 수 없는 것 |
| --- | --- | --- | --- | --- |
| aggregation check | parent total, reconciled child predictions | `abs(sum(child)-parent)` | coherence, 단위·키·부호·중복·부동소수점 회계 | child 배분 정확도, baseline 우월성 |
| allocation-only predictive validation | held-out child actual, **actual parent**, predicted shares | actual parent×predicted share와 child actual 비교 | 배분 연산자 자체의 shape error | parent forecasting error 포함 운영 성능 |
| end-to-end predictive validation | held-out child actual, prediction-time parent forecast | forecast parent×predicted share와 child actual 비교 | parent+allocation의 결합 오차 | fine target 직접 정확도 |
| reconciliation effect | raw와 reconciled prediction 모두 | metric(after)-metric(before) | coherence correction의 영향 | correction 자체가 정보적 개선이라는 주장 |

reconciliation 전후 metric은 같은 held-out child actual로 별도 보고한다. actual parent counterfactual과 forecast parent run도 분리하고, `parent total error`, `allocation error`, `interaction/reconciliation correction`을 혼합하지 않는다.

**5. “평균 5% 이내”의 사전등록 정의**

사용자 목표는 fine target이 아니라 **각 공식 상위 analog의 confirmatory outer parent block 평균**에만 적용한다. parent block `g`의 allocation WMAPE와 그 macro 평균은 다음과 같이 고정한다.

\[
L_g=100\frac{\sum_{c\in g}|y_{gc}-\hat y_{gc}|}{\sum_{c\in g}|y_{gc}|},\qquad
M=\frac{1}{|G|}\sum_{g\in G}L_g.
\]

주 primary label은 `upper_analog_macro_parent_wmape_pct=M`이다. 대형 지역·산업·연도가 결과를 지배하는 것을 막기 위해 동일가중 `M`을 “평균”의 주 지표로 사용하고, pooled overall WMAPE도 함께 5.00% 이하여야 한다. metric은 반올림 전 값으로 판정한다.

actual parent를 사용한 allocation-only 평가에서는 `L_g=100*sum_c(abs(s_gc-s_hat_gc))`, 즉 share L1 distance와 같다. child 수 `n_g`가 일정하고 share MAE가 단순 child 평균 퍼센트포인트라면 `block WMAPE = n_g × share MAE(%p)`다. 2-part 남·북구 composition이면 5% WMAPE는 한쪽 share 절대오차 2.5%p에 해당한다. 다만 Phase278·279의 집계식·표본가중을 원자료에서 확인하기 전에는 기존 MAE를 이 식으로 재표현하지 않는다.

다음 조건을 **동시에** 만족할 때만 `<axis> upper analog 평균오차 5% 이내`라고 쓸 수 있다.

1. `macro_parent_wmape_pct <= 5.00` 및 `pooled_wmape_pct <= 5.00`.
2. 적어도 5개의 정보적으로 독립적인 confirmatory outer parent block. Goal의 최소 3개 block은 numeric 실험 진입 조건일 뿐, 5% 일반화 문구에는 부족하다. 3~4개면 `POINT_ESTIMATE_ONLY_INSUFFICIENT_BLOCKS_FOR_5PCT_CLAIM`이다.
3. parent-block bootstrap에서 `P(M <= 5.00%) >= 0.80`이며 동시에 `P(candidate better than baseline) >= 0.80`.
4. baseline 대비 overall WMAPE 상대개선 1% 이상, outer block 과반 개선, macro region/industry/period 비악화, worst group 악화 2%p 이하, 신규 20% APE 초과 cell 0이라는 Goal gate를 모두 통과.
5. share MAE(%p), median APE, p90 APE, worst block, material degradation count와 Aitchison/log-ratio 진단을 숨기지 않음.
6. 5% threshold, rounding, zero denominator, suppression, bootstrap unit와 fold universe를 outer actual 공개 전에 hash-lock.

5% 미달은 연구 실패를 숨기는 모델 확대 사유가 아니다. 사전등록 후보가 미달하면 해당 축은 baseline을 유지한다. share MAE, Aitchison distance, rank correlation에는 “5%”라는 공통 threshold를 적용하지 않는다.

**6. 허용 주장 범위**

| 증거 상태 | 허용 문구 | 금지 문구 |
| --- | --- | --- |
| 축별 hard gate+5% 계약 PASS | “`[해상도·construct·기간]` 상위 analog의 macro parent-block WMAPE가 5% 이내였다” | “읍면동×소분류×월 정확도 5%” |
| Goal PASS이나 5% 계약 미달 | “상위 analog에서 baseline 대비 개선된 구조적 전이 후보” | “평균 5% 달성” |
| 3~4 outer block, point estimate ≤5 | “상위 analog point estimate 5% 이하, 독립 block 부족으로 제한” | “5% 성능 검증 완료” |
| 일부 축만 PASS | `partial_axis_improvement_only` | 전체 fine cube 개선 |
| pairwise joint만 PASS | `validated_pairwise_transfer_candidate` | 3축 joint accuracy |
| accounting만 PASS | “합계보존·회계검사 PASS” | “예측검증 PASS” |
| fine actual 0 | `upper-resolution validated transfer candidate` | fine MAE·WMAPE·정확도·actual 대체 |

## 반증 가능한 가설

1. **S-H1 공간 동형성:** 공식 동일-construct 공간 child actual에서 global pooled log-ratio residual 후보는 Phase278형 indicator baseline보다 macro parent-block WMAPE를 1% 이상 상대개선하고 Goal의 downside gate를 모두 통과한다. 하나라도 실패하면 공간 후보를 기각한다.
2. **T-H1 시간 동형성:** historical as-of 지표만 사용한 후보는 annual→quarter official actual에서 proportional Denton보다 quarter macro parent-block WMAPE를 1% 이상 개선한다. annual reconciliation만 개선되거나 최근 outer year가 악화되면 기각한다.
3. **I-H1 산업 동형성:** 제조업 전체/대분류→중분류 official GVA 또는 매출에서 pooled residual 후보는 직전구조·종사자 share·Phase44/45형 baseline보다 개선되고 leave-one-industry 및 rolling-year downside gate를 통과한다. construct별로 별도 판정한다.
4. **J-H1 결합 유지:** 축별 PASS 연산자의 결합은 available pairwise/joint official actual에서 baseline joint WMAPE를 1% 이상 개선하고 모든 available margin macro metric을 비악화시킨다. 축별 개선이 결합 후 사라지면 fine shadow 연결을 금지한다.
5. **H-5% 절대목표:** 각 축의 confirmatory analog에서 candidate의 macro parent-block WMAPE와 pooled WMAPE가 모두 5.00% 이하이고 block bootstrap 확률 계약을 만족한다. 불만족하면 “평균 5% 이내” 문구를 사용하지 않는다.
6. **H-transfer:** 상위에서 유효한 residual의 방향과 shrinkage가 held-out region·year·industry block에서도 안정적이다. majority fold win, worst degradation 또는 negative control 중 하나가 실패하면 fine transfer grade를 C 이하로 제한한다.
7. **H-control:** target/label permutation, future-vintage placebo, 무관 feature와 reconciliation-only 정책은 정상 candidate의 confirmatory 개선을 재현하지 못한다. control이 비슷하게 개선되면 candidate를 기각한다.
8. **H-parent:** allocation-only 개선이 end-to-end에서도 유지된다. actual-parent run만 개선되고 forecast-parent run이 악화되면 병목은 parent total이며 운영 성능 개선으로 주장하지 않는다.

## Hard gate

아래는 순차 gate다. 앞 gate가 실패하면 뒤 단계 metric을 만들지 않고 header-only·0행과 명시적 BLOCKED 상태를 남긴다.

| 순서 | Gate | PASS 증거 | 실패 상태 |
| ---: | --- | --- | --- |
| 1 | 공식 actual 직접성 | 기관·통계명·단위·가격기준·통계단위가 문서화된 child actual | `BLOCKED_BY_MISSING_UPPER_ACTUAL` |
| 2 | construct 일치 | GVA↔GVA 또는 매출↔매출, local-unit/사업체·회계기간 일치 | `BLOCKED_BY_NON_ISOMORPHIC_VALIDATION` |
| 3 | parent-child 폐쇄 | child가 parent를 완전·배타 분할하고 suppression 잔차를 임의 생성하지 않음 | BLOCKED |
| 4 | 해상도·변환 동형성 | fine에 쓸 feature family·normalization·baseline residual·model을 analog에서 동일하게 재현 | NON_ISOMORPHIC / NO-GO |
| 5 | 지역·KSIC·시점 crosswalk | 유효시점 코드, 경계개편, KSIC revision, flow/stock 규칙 완전 | BLOCKED |
| 6 | historical vintage | reference/release/revision/available-from 기록, fold cutoff 전에 이용 가능 | NO-GO leakage |
| 7 | 독립 outer support | 축별 최소 3개 block; 5% 확정 문구에는 최소 5개 block | BLOCKED 또는 LIMITED |
| 8 | discovery 격리 | Phase279·285에 노출된 2024 actual은 model/feature/threshold 선택에 미사용 | NO-GO leakage |
| 9 | 사전등록 hash | universe·split·feature·candidate≤5·grid·metric·bootstrap·gate·fallback 동결 | NO-GO |
| 10 | 강한 baseline | 현행 Phase278/44·45, proportional Denton, 직전구조 등과 동일 outer fold 비교 | NO-GO weak comparison |
| 11 | compositional validity | parent block 단위 split/bootstrap, zero·suppression 규칙, child 독립표본 오인 0 | NO-GO invalid inference |
| 12 | negative controls | label/target shuffle, future placebo, irrelevant feature, reconciliation-only gain 분리 | `REJECTED_BY_NEGATIVE_CONTROL` |
| 13 | 성능·downside | Goal의 1% 개선·fold·macro·worst·20% cell·bootstrap gate 전부 PASS | baseline 유지 |
| 14 | accounting | nonnegative, finite, key unique, available margins tolerance 이내 | implementation FAIL |
| 15 | 결합·claim | joint/pairwise actual PASS와 red-team 승인, fine claim 0 | joint/fine 연결 금지 |

특히 `aggregation error <= tolerance`는 Gate 14일 뿐 Gate 13의 predictive evidence를 대체하지 않는다. 하나의 composition 안 child 행을 독립 fold 또는 bootstrap observation으로 세는 것도 금지한다.

## 누수·개념 위험

| 위험 | 왜 문제인가 | 차단 규칙 |
| --- | --- | --- |
| 2024 남·북구 discovery 재사용 | 후보·산업별 fallback이 actual에 적응됨 | confirmatory metric에서 제외하고 exposure ledger에 고정 |
| actual parent 사용의 오해 | allocation-only counterfactual이 운영 parent forecast 오차를 제거 | actual-parent와 forecast-parent 결과를 별도 표·claim으로 저장 |
| reconciliation gain 포장 | sum 제약은 child 분포 정보가 없어도 0 가능 | aggregation error를 primary metric에서 제외, raw/after metric 병기 |
| target-derived share·LQ | outer child actual이 feature에 역류 | target-year child actual 파생 feature 전면 금지 |
| 전체기간 scaling·imputation | outer 분포 정보가 train transform에 유입 | fold별 train-only fit, fitted parameter hash 저장 |
| current revised vintage | 과거에는 알 수 없던 수정값이 predictor가 됨 | `available_from <= cutoff`, 최초공표/최신수정 결과 분리 |
| 기준시점 불일치 | 2023 EMD, 2024 구, 과거 산업구조를 같은 동시 actual처럼 결합 | reference period를 key로 유지, 허용 lag 사전등록 |
| GVA·매출·고용 혼합 | 경제적 생산성·가격·회계범위가 다름 | target construct별 model·metric·grade 분리 |
| local-unit·수행지·시설지 혼합 | 공간연산의 estimand 자체가 바뀜 | 사업체 소재지와 활동지 source를 구분, 공식 bridge 없으면 feature도 제한 |
| KSIC revision drift | parent-child closure와 산업 의미가 변함 | 유효시점 crosswalk 및 ambiguous/many-to-many mass 별도 보고 |
| suppression residual 역산 | 미공개 actual을 pseudo-actual로 생성 | 잔차 배분 금지, 불완전 block 제외/BLOCKED |
| 대형 block 지배 | pooled WMAPE가 small region/industry 실패를 숨김 | macro block WMAPE를 5% primary로, p90·worst·20% cell 병기 |
| sparse cell APE 폭발 | 0 또는 작은 분모에서 불안정 | WMAPE denominator gate, share·log-ratio·material threshold 보조진단 |
| compositional 의존성 | child shares 합 1이라 행이 독립이 아님 | parent block split·bootstrap, Aitchison/ILR 사용 |
| post-hoc route switching | 실패 결과를 본 뒤 다른 analog로 이동하면 다중탐색 | 축별 후보 최대 2개와 route order hash-lock |
| 5% threshold shopping | MAE %p, WMAPE %, MAPE를 바꾸면 달성처럼 보임 | metric name·식·가중·block·rounding을 사전동결 |
| upper-to-fine extrapolation | 상위 PASS가 fine heterogeneity를 보장하지 않음 | transfer grade와 fine accuracy를 분리, final cube 불변 |

## 참고한 공식자료·논문

1. [IMF, *Quarterly National Accounts Manual—2017 Edition*, Chapter 6](https://www.elibrary.imf.org/display/book/9781475589870/ch006.xml). Benchmarking은 고빈도 indicator의 움직임을 보존하며 연간 benchmark와 일치시키는 문제이고, reconciliation은 복수 집계 제약을 맞추는 절차다. 따라서 annual sum 일치는 quarter shape predictive validation과 분리해야 한다.
2. [Eurostat, Regional accounts methodology](https://ec.europa.eu/eurostat/web/national-accounts/methodology/european-accounts/regional-accounts). 지역계정은 국민계정의 지역적 명세로 같은 개념을 따르지만 산업 세분도와 측정에 제약이 있고 revision이 존재한다. 이는 같은 construct·classification·vintage gate의 근거다.
3. [Denton (1971), “Adjustment of Monthly or Quarterly Series to Annual Totals”](https://doi.org/10.1080/01621459.1971.10482227). 독립 연간 total과의 일치 및 움직임 보존을 위한 constrained quadratic adjustment를 제안한다. Denton은 강한 temporal baseline이지 child actual 없이 정확도를 증명하는 절차가 아니다.
4. [Chow and Lin (1971), “Best Linear Unbiased Interpolation, Distribution, and Extrapolation of Time Series by Related Series”](https://doi.org/10.2307/1928739). related series를 이용한 regression-based temporal disaggregation 후보의 근거이며, outer rolling actual과 vintage 검증이 별도로 필요하다.
5. [Aitchison (1982), “The Statistical Analysis of Compositional Data”](https://doi.org/10.1111/j.2517-6161.1982.tb01195.x). 합이 고정된 share는 Euclidean 독립자료가 아니므로 log-ratio/ILR와 composition 단위 추론을 사용해야 한다.
6. [Rao and Molina (2015), *Small Area Estimation*, 2nd ed.](https://www.wiley-vch.de/en/areas-interest/mathematics-statistics/small-area-estimation-978-1-118-73578-7). 작은 지역에 다른 영역의 정보를 빌리는 모형은 연결모형 가정에 의존하므로 leave-region 검증과 transfer limitation이 필요하다.
7. [Tashman (2000), “Out-of-sample tests of forecasting accuracy”](https://doi.org/10.1016/S0169-2070(00)00065-0). rolling origin, 여러 test period와 명시적 split 규칙은 시간축 외부검증의 재현성과 일반화 근거다.
8. [Wickramasuriya, Athanasopoulos and Hyndman (2019), “Optimal forecast reconciliation … through trace minimization”](https://robjhyndman.com/publications/mint/). hierarchy coherence를 만드는 reconciliation과 base forecast의 predictive quality는 구분해야 한다.
9. Phase45·278·279·285의 저장소 보고서. 강한 현행 baseline, nested/leave-one-industry selection, discovery exposure와 실패 후보를 Phase289 비교·누수 계약에 반영했다.
10. Phase288 final handoff·claim contract·estimand/proxy contract. fine actual 0, pseudo-actual 금지, F41/F37 construct·공간 bridge 실패, baseline/final cube 불변을 Phase289의 하한 계약으로 유지했다.

## GO / LIMITED / NO-GO

| 항목 | 판정 | 근거 | 다음 gate |
| --- | --- | --- | --- |
| 해상도 대체 계약과 preregistration 준비 | **GO** | 동형 연산, 변환, metric, claim 및 hard gate를 사전 정의할 수 있음 | Sol과 preregistration auditor가 hash-lock |
| 산업 I-A 포항 제조업 전체→중분류 GVA | **LIMITED** | 2020~2024 공식 GVA actual이 확인됐고 5개 연도 구조가 있음 | feature vintage, 최소 train/outer 분리, exposure, one-region limitation 확인 |
| 복수지역 대분류→중분류 I-B | **LIMITED / EVIDENCE REQUIRED** | 가장 동형적인 산업 analog이나 현재 지정 문서에서 패널이 확정되지 않음 | source scout의 raw·crosswalk·outer block 증거 |
| 공간 S-A/S-B numeric 실험 | **NO-GO CURRENTLY** | 동일 construct의 공식 parent-child GVA/매출 confirmatory 패널이 현재 입증되지 않음; 포항 2024는 discovery·단년도 | 새로운 독립 상위 actual이 최소 3 blocks로 확인될 때 재판정 |
| 시간 T-A/T-B numeric 실험 | **NO-GO CURRENTLY** | 공식 분기 child criterion과 historical as-of 월·분기 indicator의 결합이 현재 입증되지 않음 | source/vintage scout PASS 후 재판정 |
| 결합 J numeric 실험 | **NO-GO CURRENTLY** | 동일-cell 2축 또는 3축 official actual이 현재 입증되지 않음 | 축별 PASS와 joint actual registry 필요 |
| 상위 analog “평균 5% 이내” 주장 | **LIMITED, CONDITIONAL** | 공식 actual·최소 5 outer blocks·macro와 pooled WMAPE·bootstrap·downside gate를 모두 통과할 때만 가능 | outer actual 공개 전 식·universe·threshold hash-lock |
| 읍면동×소분류×월 “평균 정확도 5% 이내” 주장 | **NO-GO** | 같은 target의 직접 actual이 없어 검증 불가능 | 직접 actual이 생기는 별도 Goal 전까지 영구 금지 |
| fine shadow 또는 final cube 교체 | **NO-GO CURRENTLY** | 최소 2축과 available joint PASS, red-team·회계 PASS가 없음 | Goal의 Grade A/B 조건 및 별도 승인 |

종합 판정은 **`LIMITED — PROCEED_TO_UPPER_ACTUAL_REGISTRY_AND_PREREGISTRATION_ONLY`**다. 현재 증거로는 산업 GVA analog만 제한적으로 실행 후보이며, 공간·시간·결합 route는 source hard gate 전까지 숫자를 만들지 않는다. “평균 5% 이내”는 달성을 약속하는 tuning 목표가 아니라 상위 actual confirmatory test에서만 판정할 사전등록된 절대오차 gate다. fine-resolution final cube와 Phase278·279 baseline은 유지한다.
