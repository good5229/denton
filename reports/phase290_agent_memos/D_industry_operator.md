# Phase290 Round 0 — D industry operator methodologist 독립 메모

## 판정 요약

**전체 판정은 `LIMITED`다.** KOSIS `DT_1FS1101`은 포항시×연도×광업·제조업 산업계층에 사업체수·종사자수·부가가치를 함께 제공하는 공식 조사표이므로, 자기 estimand인 **10명 이상 사업체 조사 부가가치의 산업 composition**을 연구하는 retrospective development panel로는 가치가 있다. 그러나 현재 16개 관측 업종은 공식 codebook universe가 아니라 Phase269 코드가 값의 5개년 완전성·양수 여부로 사후 선택한 subset이다. explicit 제조업 parent, suppression `X`, 2024 KSIC revision을 먼저 닫지 않으면 numeric industry-operator 실험은 `NO-GO`다.

이 메모는 actual 값이나 성능을 새로 계산하지 않았고, 코드·data·result를 수정하지 않았다. Phase289의 clean-confirmation 차단과 기존 baseline/final cube 보호를 유지한다.

## 1. 현재 사실

### 공식 schema와 산업계층

- 공식 기관/표: 국가데이터처 KOSIS 광업제조업조사 `101/DT_1FS1101`, 표명 `시도(시군구)/산업분류별 주요지표(10명 이상)`.
- 지역 차원 `A`는 시도와 시군구의 2단계 계층이다.
- 산업 차원 `B`는 5단계 계층이며 metadata 기준 level 1에 `0 광업 및 제조업`, `B 광업(05~08)`, `C 제조업(10~34)`가 있다. level 2는 전체 광업·제조업 중분류 계층이고, 더 아래 단계가 존재한다.
- 항목은 `T01 사업체수`, `T02 종사자수`, `T03 급여액`, `T04 출하액`, `T05 주요생산비`, `T06 부가가치`, `T07 유형자산 연말잔액`이다.
- 표의 현재 metadata는 2020~2024 연간 범위를 보이며 renewal date는 현재 metadata의 갱신시각일 뿐 각 연도의 first-release 또는 revision chain이 아니다.
- codebook은 `X`를 비밀보호, `...`를 미상자료, `-`를 자료없음, `▽`를 시계열 불연속으로 구분한다. 차트가 비공개 값을 0으로 보일 수 있다는 UI 경고가 있으므로 차트 표시값을 actual zero로 사용할 수 없다.

### 포항 16개 관측 universe의 생성 방식

Phase269의 포항 loader는 다음 순서로 subset을 만들었다.

1. 지역명이 포항시이고 산업 코드가 `C`로 시작하며 metric이 부가가치 또는 종사자인 행을 선택한다.
2. 연도×산업코드×산업명 단위로 두 metric을 pivot한다.
3. 2020~2024 다섯 연도 모두에서 부가가치와 종사자가 관측된 산업만 남긴다.
4. 두 metric의 모든 관측이 양수인 산업만 남긴다.
5. 그 결과 16개 중분류로 고정해 직전연도 부가가치 share와 당해연도 종사자 share를 비교했다.

따라서 `legacy_positive_complete_16`은 다음 성격이다.

- 공식 `C 제조업(10~34)`의 완전한 level-2 child universe가 아니다.
- suppression 또는 미공개가 없는 산업만 남았을 가능성이 있어 disclosure-selected universe다.
- actual 부가가치와 종사자의 값 존재·양수 여부를 사용해 선택됐으므로 outcome-blind universe가 아니다.
- Phase5~9·109·269~275에서 value/candidate/metric/selection에 이미 노출됐다.
- retrospective 재현 benchmark로 freeze할 수는 있지만, 전체 제조업·미관측 업종·fine 포항 GVA로 일반화하거나 clean test로 사용할 수 없다.

### Phase269에서 계승할 방법론적 사실

- 질문은 제조업 총부가가치가 알려진 post-publication allocation 상황에서 직전연도 부가가치 composition에 목표연도 종사자 composition을 혼합할지였다.
- 목표연도 종사자는 부가가치와 같은 조사표에서 나오는 companion item이므로 real-time 또는 pre-release feature가 아니다.
- alpha 선택을 이전 pseudo-holdout 연도로 제한한 점은 보존할 가치가 있으나, 16개 universe 자체의 사후 선택과 current-revised vintage 문제를 제거하지는 않는다.
- Phase269의 선택 결과를 Phase290 candidate 성능의 사전 우열로 재사용하지 않는다. 다만 I0을 강한 고정 기준선으로 두고 단순 종사자 혼합을 자동 채택하지 않는 안전 원칙은 계승한다.

## 2. 가정

아래는 검증 전 가정이며 사실로 취급하지 않는다.

1. `C 제조업`의 `T06` parent와 level-2 제조업 `T06` child가 동일한 10명 이상 사업체 조사 universe일 수 있다. 실제 item/unit/population/region/year key로 확인해야 한다.
2. 2020~2023 산업 코드는 동일 KSIC revision 또는 lossless common bridge로 정렬될 수 있다.
3. 2024의 산업코드 개정은 공식 revision metadata로 판별할 수 있고, 필요한 경우 many-to-one stable super-aggregate로만 연결할 수 있다.
4. suppression 없는 complete block이 충분히 존재하면 allocation-only retrospective development는 가능하다.
5. 다른 지역의 동일 표를 추가할 경우 지역별 작성 정의와 산업 코드가 같아 region-transfer development를 설계할 수 있다. 이는 독립 source-family가 늘어난다는 뜻은 아니다.

## 3. panel gate

### Gate I-A — estimand와 단위

- target item은 `T06 조사 부가가치` 하나로 고정한다.
- `T04 출하액`, 지역계정 GVA, Phase44 매출과 합치거나 서로 actual로 대체하지 않는다.
- 금액 단위와 scaling은 parent/child에서 동일해야 한다.
- **실패 시:** `NO-GO_CONSTRUCT_OR_UNIT`.

### Gate I-B — explicit parent 우선순위

1. 최우선 parent는 같은 포항시×연도×표×항목의 explicit `C 제조업(10~34)` `T06` row다.
2. explicit parent가 관측되고 child universe가 완전하면 `ALLOCATION_ONLY_ACTUAL_PARENT_EXPLICIT`로 표기한다. parent가 알려진 조건부 배분 평가이지 end-to-end 제조업 total forecast가 아니다.
3. explicit parent가 없거나 `X`이면 visible-child sum을 official parent로 부르지 않는다.
4. visible-child sum은 source-defined child 목록 전체가 관측되고 other/unclassified 처리가 닫힌 block에서만 `ALLOCATION_ONLY_VISIBLE_CHILD_SUM_COUNTERFACTUAL`로 쓸 수 있다.
5. 일부 child가 `X`/missing인데 parent residual로 복원하거나 공개 child에 비례 배분하면 즉시 veto다.

### Gate I-C — source-defined child universe

세 universe를 분리한다.

- `U_OFFICIAL_L2`: 해당 연도 codebook의 제조업 `C` 아래 공식 level-2 전체 목록.
- `U_STABLE_BRIDGE`: 모든 평가연도에서 identity 또는 사전 명시 many-to-one으로 연결되는 공통 super-aggregate 목록.
- `U_LEGACY_16`: Phase269의 positive complete-case 16개. 재현 진단 전용.

Primary universe는 `U_STABLE_BRIDGE`여야 한다. `U_LEGACY_16`의 결과는 반드시 `postselected_legacy_subset`으로 별도 표기하며 primary/adoption/5% claim에 쓰지 않는다.

### Gate I-D — suppression와 coverage

- 셀 상태를 `positive_observed`, `true_zero`, `rounded_zero`, `suppressed_X`, `unknown_ellipsis`, `not_available_dash`, `discontinuity`로 분리한다.
- `X`, `...`, `-`는 0이 아니며 imputation·residual reconstruction 금지.
- whole composition에 비공개 child가 있으면 공식 other bucket으로 닫거나 stable super-aggregate로 coarsen하지 못하는 한 metric block을 제외한다.
- 포함/제외 parent-year 수, child 수, 공개 actual mass coverage를 별도 보고한다. coverage threshold는 값 확인 전에 Sol이 고정해야 한다.

### Gate I-E — 2024 KSIC revision

- 2024를 primary에 넣기 전 table-specific KSIC revision, code/name pair, discontinuity marker, official correspondence를 확인한다.
- identity 또는 lossless/many-to-one bridge만 허용한다.
- one-to-many 분해, 산업명 fuzzy match, 종사자·사업체 share 기반 역배분은 금지한다.
- 증거가 없으면 primary는 2020~2023 stable subset으로 제한하고 2024는 `BLOCKED_KSIC_REVISION` 또는 별도 sensitivity로 둔다.

### Gate I-F — exposure와 vintage

- 전 기간을 `PRIOR_EXPOSED_DEVELOPMENT`로 기록한다.
- historical first release가 증명되지 않으면 `LATEST_REVISED` 또는 `CURRENT_SNAPSHOT_RETROSPECTIVE`다.
- 같은 release의 target-year 사업체수·종사자수는 `POST_PUBLICATION_ALLOCATION_FEATURE`이며 pseudo-real-time feature가 아니다.
- latest-revised track 결과는 clean confirmation, forecast, nowcast, 2025 성능으로 승격할 수 없다.

## 4. candidate proposal

I3 XGBoost는 5개 연도·단일 포항 composition의 작은 독립 block 수에 비해 과도하고 사용자 지정 후보에도 포함되지 않으므로 **사전 제외**한다. 후보 identity는 아래 5개로 고정한다.

| ID | 고정 정의 | 허용 feature | tuning / 안전조건 | 주의 |
| --- | --- | --- | --- | --- |
| `I0` | 직전 관측연도 VA share. 직전연도가 없는 structural fold는 frozen Phase44/45 industry structure를 별도 fallback으로 사용 | outer-train 이전 VA와 frozen baseline만 | tuning 없음 | 두 fallback의 결과를 합쳐 하나의 모델 승리로 세지 않음 |
| `I1` | target block의 종사자 share를 primary deterministic baseline으로 사용 | 동일 표 `T02`; 사업체 share는 사전등록 sensitivity | primary tuning 없음 | post-publication allocation-only. Phase269식 alpha blend와 구분 |
| `I2` | I0 share의 ILR/log-ratio residual에 Ridge 또는 ElasticNet | lagged VA, 허용된 사업체·종사자 share, 산업 family, 연도; 모두 track별 cutoff 표시 | penalty 최대 8개, inner-only | zero/suppressed cell에 CLR 직접 적용 금지; stable positive support 또는 predeclared ILR 처리 |
| `I4` | industry-family partial pooling residual model | I2와 같은 feature + source-defined family | shrinkage/config 최대 12개, inner-only | family는 오차를 본 뒤 만들지 않음; family holdout에서 cold-family fallback 고정 |
| `I5` | I0 log-share를 offset으로 둔 compositional softmax | I2와 같은 feature | L2/config 최대 12개, inner-only; nonnegative, sum-to-one | 단순 reconciliation gain을 model gain으로 세지 않음 |

공통 규칙:

- 모든 후보는 같은 parent total, 같은 child universe, 같은 nonnegative/simplex closure를 사용한다.
- raw composition과 parent-scaled prediction을 구분해 보존한다.
- `model_spec_hash`, `fit_data_hash`, `feature_hash`, raw/post-closure prediction hash를 저장하고 alias를 병합한다.
- outer별 고유 fit은 Phase289/290 budget 이내로 제한하며 outer 결과를 보고 grid를 늘리지 않는다.
- I1 사업체 sensitivity가 별도 candidate로 승격되면 사전에 후보 budget을 다시 잠그고 actual을 보기 전 결정한다.

## 5. fold proposal

### Track Y-S: year-blocked latest-vintage structural

- 목적: forecasting이 아니라 current/latest-revised panel에서 산업 composition operator의 구조적 안정성을 본다.
- outer unit: `target_year`; conditional full panel이면 2020~2024의 5개 year blocks, 2024 gate 실패 시 2020~2023의 4개 blocks.
- 각 outer에서 target-year T06 child vector 전체를 숨긴다. inner fold는 남은 year blocks에서 동일한 leave-one-year-out으로 feature 선택, scaling, hyperparameter와 fallback threshold를 고른다.
- I0의 직전연도 rule을 평가할 때 outer test보다 미래인 연도 VA를 사용하지 않는다. 2020처럼 lag가 없는 block은 frozen fallback 상태로 별도 표기한다.
- target-year T01/T02를 쓰는 I1/I2/I4/I5는 `POST_PUBLICATION_ALLOCATION_FEATURE` track에서만 허용한다. pseudo-real-time track에는 들어가지 않는다.
- 4개 outer면 limited point estimate만 가능하다. 5개여도 prior exposure 때문에 confirmatory 또는 fine-target 5% 주장은 금지된다.

### Track Y-C: chronological rolling-origin stress

- outer test는 2023, 2024처럼 최소한의 이전 inner years가 확보된 연도만 사용하고 train/selection은 그 이전 연도에 한정한다.
- first-release bytes가 없으면 `LATEST_VINTAGE_CHRONOLOGICAL_ORDER_ONLY`로 표시한다.
- candidate-evaluable outer가 0~2이면 numeric performance를 만들지 않고 `INSUFFICIENT_NO_NUMERIC`으로 종료한다. 이 track은 Track Y-S 결과를 실시간 성능으로 바꾸는 장치가 아니다.

### Track F: leave-one-industry-family-out

family는 KSIC codebook만으로 값 접근 전에 고정한다. 예시 사전안은 다음과 같으며 실제 `U_STABLE_BRIDGE` code 목록에 맞춰 manifest에서 확정한다.

- food/light/consumer manufacturing
- chemicals/nonmetal/basic metals/fabricated materials
- electronics/electrical/machinery
- transport equipment/repair/other manufacturing

두 질문을 분리한다.

1. `F_RESIDUAL_TRANSFER`: held-out family의 과거 VA lag는 I0 offset으로 허용하되, residual model의 family-specific parameter는 학습에서 제외한다.
2. `F_COLD_FAMILY`: held-out family의 모든 VA를 training에서 제거한다. I0은 frozen Phase44/45 fallback만 사용하고, unknown-family shrinkage/fallback을 사전에 고정한다.

outer win 단위는 child row가 아니라 held-out family block이다. family가 3개 미만으로 줄거나 한 family가 visible mass를 지배해 유효 비교가 불가능하면 이 track은 중단한다.

### Track R: region transfer

- 같은 `DT_1FS1101`, 같은 item/unit, 같은 KSIC bridge와 suppression 계약을 통과한 타 시군구 panel만 사용한다.
- strongest design은 다른 지역들에서 candidate와 hyperparameter를 모두 잠근 뒤 포항을 zero-retuning outer region으로 한 번 적용하는 것이다.
- 개발 단계의 nested design은 leave-one-region-out outer, outer-train 안의 region×year 또는 year inner blocks다.
- region cluster는 지역×연도 composition이며 child 산업 행 수를 독립표본으로 세지 않는다.
- 동일 survey source의 여러 지역은 더 많은 outer cluster일 수는 있어도 독립 panel family 여러 개로 세지 않는다.
- 지역별 suppression coverage, 산업 support, 대도시/산업도시 구조 차이를 macro로 따로 보고한다. 포항 성능을 보고 유사도 높은 지역만 사후 선택하지 않는다.

### 우선 실행 순서

1. schema-only gate I-A~I-F와 explicit parent 존재/상태 확인.
2. `U_OFFICIAL_L2`와 `U_STABLE_BRIDGE` manifest 작성; `U_LEGACY_16`은 별도 legacy receipt.
3. Track Y-S preregistration과 synthetic candidate-discrimination test.
4. Track F를 값 비의존 family 정의로 preregister.
5. 타 지역이 동일 계약을 통과할 때만 Track R.
6. Track Y-C는 historical byte 한계를 명시한 보조 stress로 마지막에 수행.

## 6. 권장 실험

첫 실험은 모델 fit이 아니라 **parent/universe closure audit**이어야 한다.

- 각 포항×연도에 explicit `C/T06` parent 상태와 공식 level-2 child key 목록을 비교한다.
- `X/.../-/▽` 상태별 block disposition을 만든다.
- 2020~2023과 2024의 code/name/hierarchy delta를 metadata 기준으로 비교하고 lossless bridge 여부를 판정한다.
- legacy 16이 official universe에서 어떤 규칙으로 제외됐는지 “값”이 아니라 missing/suppression/code 상태별 count로 설명한다.
- 모든 gate가 통과한 뒤에만 5개 후보를 nested fold로 실행한다.

adoption은 pooled child-value WMAPE 한 개만으로 결정하지 않는다. macro parent-block non-worse, 독립 fold majority, worst-block degradation, 신규 고오차 block, paired cluster uncertainty를 함께 gate로 둔다. 서로 다른 construct나 universe의 metric을 평균하지 않는다.

## 7. 금지할 해석

- `U_LEGACY_16`을 포항 제조업 전체 또는 공식 중분류 universe로 해석.
- positive complete-case selection 이후 결과를 clean confirmatory evidence로 해석.
- 조사 부가가치를 국민계정 GVA, 출하액, 매출과 동일시.
- explicit parent와 visible-child sum을 같은 종류의 actual parent로 보고 결과를 합침.
- `X`, `...`, `-`, 차트의 0 표시를 actual zero로 사용.
- 2024 revision이 불명인데 코드명 일치만으로 2020~2024를 연결.
- target-year 종사자·사업체를 pre-release predictor 또는 2025 forecast feature로 해석.
- industry child 행이나 산업 수를 독립 outer sample 수로 계산.
- 같은 KOSIS survey의 여러 지역을 독립 panel family로 중복 계산.
- reconciliation 후 개선만으로 candidate의 predictive gain을 주장.
- 상위 조사-panel 결과로 fine 포항 읍면동×소분류×월 성능 또는 5% 달성을 주장.

## 8. 필요한 데이터 계약

최소 manifest 열은 다음과 같다.

`source_id, org_id, table_id, table_renewal_date, retrieval_date, reference_year, region_code, region_name, industry_revision, industry_level, industry_code, parent_code, item_id, item_name, unit, population_scope, cell_status, suppression_symbol, explicit_parent_present, parent_status, child_universe_id, official_child_count, observed_child_count, excluded_child_count_by_reason, other_unclassified_rule, boundary_version, prior_exposure_class, vintage_class, feature_available_from, raw_sha256, processed_sha256, allowed_validation_mode, allowed_claim`

추가 sidecar:

- official hierarchy edge list `parent_code → child_code`와 year/revision.
- 2024 KSIC correspondence의 direction과 lossless/many-to-one/one-to-many 판정.
- explicit parent와 child sum의 accounting delta는 성능과 분리한 audit field.
- legacy 16의 code list와 selection rule hash; primary universe와 혼동하지 않는 `legacy_only=true`.
- fold별 train/inner/test year·region·family, feature cutoff, model/fit/prediction hash.

## 9. 예상 실패모드

1. explicit `C/T06`이 level-2 child와 다른 subtotal 또는 disclosure 처리로 구성됨.
2. 포항에서 일부 산업이 `X`라 visible-child sum이 공개 대형업종만의 composition이 됨.
3. legacy 16이 안정적인 산업이 아니라 “항상 공개되고 양수인 산업”을 선택해 성능이 낙관적으로 보임.
4. 2024 산업 revision 또는 시계열 불연속을 단순 코드 문자열로 덮음.
5. single-region five-year panel에서 flexible I4/I5가 year identity를 외움.
6. target-year T01/T02 동시공표 정보를 pseudo-real-time feature로 backdate함.
7. family를 잔여오차를 본 뒤 재정의해 leave-family-out이 selection test가 됨.
8. region transfer에서 포항과 잘 맞는 도시만 사후 선택함.
9. explicit parent와 child-sum parent 결과를 pooled metric으로 섞음.
10. simplex closure/reconciliation이 모든 후보를 비슷하게 만들어 alias를 서로 다른 모델로 셈.

## 10. 중단 기준

다음 중 하나면 해당 numeric route를 중단한다.

- `T06`, 단위, 10명 이상 모집단 또는 산업 level 의미가 불명확.
- explicit parent를 쓰는 route에서 같은 universe임을 증명하지 못함.
- visible-child route에서 official child list 전체와 other/unclassified closure가 없음.
- suppression을 제거·coarsen할 수 없어 complete composition을 만들지 못함.
- 2024를 포함하면서 lossless/many-to-one KSIC bridge가 없음.
- `U_STABLE_BRIDGE`가 값/오차를 본 뒤 선택됨.
- outer fold가 3개 미만이거나 inner-only tuning을 구현할 수 없음.
- feature available date와 latest/current vintage label을 고정하지 못함.
- candidate/family/hyperparameter budget이 actual 확인 뒤 바뀜.
- duplicate, nonfinite, negative, zero denominator 규칙이 사전 고정되지 않음.
- protected baseline/final cube 또는 Phase289 decision을 수정해야만 실험이 가능함.

## 11. 참고한 공식문서·논문

- 국가데이터처 KOSIS `DT_1FS1101`, `시도(시군구)/산업분류별 주요지표(10명 이상)` metadata/codebook: 산업 5단계 계층, 항목 `T01~T07`, 2020~2024 current table, 비밀보호 기호의 근거.
- 국가데이터처 「광업제조업조사」 공식 통계 metadata: 조사 모집단·통계단위·공표 및 분류개정은 numeric 실행 전 원문 계약으로 추가 확인해야 한다.
- 한국표준산업분류 공식 분류표와 개정 연계표: identity/many-to-one stable bridge만 허용하는 근거. 현재 local table metadata만으로 2024 bridge는 확정하지 않았다.
- Aitchison (1982), “The Statistical Analysis of Compositional Data,” DOI 10.1111/j.2517-6161.1982.tb01195.x — share vector, log-ratio/ILR 모델의 근거.
- Varma & Simon (2006), “Bias in Error Estimation When Using Cross-validation for Model Selection” — nested selection 필요성.
- Cawley & Talbot (2010), “On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation” — small-fold model selection bias와 outer/inner 분리.
- Tashman (2000), “Out-of-sample Tests of Forecasting Accuracy” — chronological blocked evaluation과 retrospective structural LOYO를 구분하는 근거.
- Rao & Molina, *Small Area Estimation*, 2nd ed. (2015) — domain/universe와 partial pooling 설계의 근거.

## 12. GO / LIMITED / NO-GO

- **GO:** schema-only/codebook-only closure audit. actual 값이나 성능을 계산하지 않는 `U_OFFICIAL_L2`, `U_STABLE_BRIDGE`, explicit-parent, suppression, 2024-revision manifest 작성.
- **LIMITED:** gates I-A~I-F 통과 뒤 prior-exposed/latest-revised 포항 panel에서 I0/I1/I2/I4/I5를 Track Y-S로 개발 평가. Track F와 R은 source-defined family 및 동일-contract 타 지역이 확보될 때만. 결과 label은 `retrospective industry-operator development evidence`가 상한이다.
- **NO-GO:** legacy 16만으로 primary 성능 산출, `X` residual 복원, 2024 revision 미해결 상태의 5년 pooled 평가, pseudo-real-time/clean confirmation/fine-target/5% 지원 주장, baseline 또는 final cube 변경.

즉, 다음 단계는 `legacy 16 재실행`이 아니라 **공식 대→중 hierarchy와 explicit parent를 기준으로 source-defined universe를 재구성하고 suppression·2024 bridge를 닫는 일**이다. 이 단계가 실패하면 산업축은 baseline retained로 종료한다.
