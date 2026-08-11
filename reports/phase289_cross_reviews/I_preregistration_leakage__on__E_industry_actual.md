# 검토 대상

- 대상: `reports/phase289_agent_memos/E_industry_actual_scout.md`
- 검토 역할: Agent I(`preregistration_leakage_auditor`)의 Round 1 역방향 교차검토
- 범위: 산업축의 clean outer, prior exposure, suppression·parent closure, KSIC revision crosswalk, candidate selection 및 one-shot confirmatory 경계
- 이 검토는 E의 source scout 결과를 수치실험 승인으로 바꾸지 않는다. 신규 outer actual 값, Phase289 prediction과 metric은 열지 않았다.

## 동의하는 점

- 기존 `DT_1FS1101` 2020~2024와 시군구 GRVA 2020~2023이 Phase5~9·19·109·269~275에서 값·오차·정책선택에 노출됐으므로 fold 이름을 바꿔 clean confirmatory outer로 만들 수 없다는 결론에 동의한다.
- 포항 제조업 local derivative에 same-universe official 제조업 parent row가 없고, 관측 가능한 child 합은 독립 parent actual이 아니라는 지적이 정확하다. 지역계정 제조업 GVA parent와 10인 이상 광업·제조업조사 child를 결합하는 것도 모집단 혼합이다.
- `X` suppression을 0·평균·잔차로 복원하지 않고, current snapshot·`LST_CHN_DE`를 historical as-of release로 승격하지 않으며, target-year co-released 종사자·사업체를 ex-ante predictor로 쓰지 않겠다는 제약에 동의한다.
- KSIC 8→9→10→11 관계에 one-to-many·many-to-one·scope change가 있고 공식 배분 weight가 없으므로 임의 단일코드 매핑을 금지해야 한다는 판정에 동의한다.
- 기존 panel 숫자실험은 최대 `prior_exposed_retrospective_development_analog`이고, fine-resolution accuracy·Grade A/B·운영 승격의 근거가 될 수 없다는 주장 범위가 적절하다.
- overall WMAPE뿐 아니라 industry-macro, small-cell downside, pre/post reconciliation을 함께 보겠다는 방향과 target variable을 GVA 하나로 고정하자는 제안도 타당하다.

## 반박 또는 누락

- “로컬에 없는 과거 연도”는 곧 clean outer가 아니다. 같은 official table이 이전 agent·notebook·보고서·remote 작업에서 열렸는지, source availability나 suppression pattern을 보고 연도를 골랐는지, 후보 계열이 그 연도 결과에 영향을 받았는지까지 exposure lineage로 반증해야 한다. 사후 hash-seal은 현재 byte 동일성만 증명하며 과거 무열람을 소급 증명하지 않는다.
- E 자신이 2020~2024의 양수·완전 child 16개와 연도별 21~23개 행, suppression 존재를 확인했다. 따라서 이 기간의 universe 정의는 이미 actual availability와 값 조건(`positive`)에 노출됐다. 16개 complete-case를 그대로 Phase289 eligibility 규칙으로 쓰는 것은 confirmatory universe가 아니라 discovery-derived selection이다.
- 과거 미수집 연도를 outer로 삼겠다는 경로에는 시간 순서 문제가 빠졌다. 새 outer가 2020 이전이면 rolling-origin train은 그보다 더 이전 자료만 써야 하며, 2020~2024를 train으로 쓰면 미래 actual 누수가 된다. 이전 train history·lag feature·당시 vintage가 없으면 “미노출 과거 3년”이 있어도 rolling confirmatory task는 성립하지 않는다.
- suppression-free complete case만 남기면 parent closure가 자동으로 해결되지 않는다. official parent가 suppressed child까지 포함하는 경우 관측 16개 예측 합을 full parent에 reconcile하면 미관측 mass가 관측 child에 재배분된다. 반대로 관측 child 합을 parent로 두면 closure는 tautology이며 official parent hard gate를 충족하지 않는다. 전체 fixed child universe가 공개되어야 하며, suppressed residual을 뺄셈으로 복원하는 것도 금지돼야 한다.
- “suppression-free common child universe”를 actual의 양수·완전 여부로 정의하면 survivorship selection이다. eligibility는 산업코드·표 coverage·공식 suppression status 같은 허용 metadata를 독립 custodian이 값 비노출로 봉인해야 하고, outer 값의 0·크기·오차로 산업을 제외할 수 없다. 0은 결측과 구분해 preregistered zero-denominator 규칙으로 처리해야 한다.
- E의 KSIC 적용일 계약(10차 2017-07-01~2024-06-30, 11차 이후)만으로 연간 조사표 2024의 실제 분류차수를 결정할 수 없다. 법정 시행일과 특정 KOSIS 표의 기준연도별 작성분류는 다를 수 있으므로 table metadata가 우선한다.
- `H-I4`의 “2024 포함 여부가 결과 방향을 바꾸지 않는다”는 사후 민감도 조건으로 읽힐 수 있다. primary에서 2024를 포함할지 제외할지는 결과 전에 단 하나로 고정해야 한다. crosswalk 확인 전에는 primary 제외이며, 사전등록된 secondary sensitivity가 primary 채택을 뒤집어서는 안 된다.
- one-to-many crosswalk에 official weight가 없을 때 개별 중분류 share를 유지하는 것은 불가능할 수 있다. target magnitude나 사업체·종사자 비중으로 분할 weight를 만들면 target-derived 또는 proxy-derived 정의 변경이다. 양 revision의 connected code set을 손실 없이 상위 공통 aggregate로 묶을 수 있을 때만 허용하고, 그렇지 않으면 해당 year를 route에서 제외해야 한다.
- 후보 제안은 아직 registry로 충분히 구체적이지 않다. “global pooled log-ratio residual 하나”에도 alpha, regularization, zero replacement, region/industry effects, train window, feature scaling, missing fallback, reconciliation, adaptive shrinkage strength와 tie-break가 남아 있다. safety policy가 inner residual을 보고 여러 shrinkage 중 최적을 고르면 그것도 candidate search다.
- legacy exposed actual에서 개발한 model family를 새 clean outer에 확정 검증하는 것은 가능하지만, outer 확보 뒤 family를 바꾸면 안 된다. “새 historical raw가 확보되면 후보를 설계”하는 순서는 availability·schema·suppression을 본 route-level overfitting을 허용할 수 있으므로, 허용 metadata와 후보 registry를 outer value 접근 전에 고정해야 한다.
- `t-1` GVA share도 자동으로 prediction-time feature가 아니다. forecast/refinement estimand와 cutoff를 먼저 정하고, t-1 확정치가 그 cutoff 전에 발표됐는지 fold별로 증명해야 한다. 최신 수정된 t-1 값을 당시 공개값처럼 쓰면 revision leakage다.
- E의 PASS 가설에는 Goal의 `bootstrap P(model better)>=0.80`가 빠져 있고, “최대 셀 악화 2%p”는 Goal의 산업축 표현과 단위를 exact metric formula로 고정해야 한다. 5% 목표도 upper actual primary WMAPE의 절대 보고 gate로 별도 preregister해야 한다.

## 필요한 추가 증거

- 모든 후보 `region×year×industry` block의 exposure ledger: 최초 local/remote retrieval, 최초 value read, 사용 phase·script·report, candidate selection 사용 여부, actor/process, timestamp, access mode와 `NEVER_OPENED_CONFIRMATORY | EXPOSED_DISCOVERY | EXPOSED_VALIDATION | UNKNOWN` 판정.
- 신규 outer raw에 대한 독립 custodian receipt: canonical KOSIS query, response header·page/row completeness, official table ID, retrieval timestamp, byte SHA-256, key-only manifest, exact value-path denylist와 pre-lock access log. 단순 filename·현재 hash만으로는 부족하다.
- 기준연도별 official release date, revision date, first-release archive 또는 historical vintage, predictor별 `available_from`, forecast/refinement cutoff. current revised snapshot밖에 없으면 confirmatory가 아니라 retrospective validation으로 제한해야 한다.
- 같은 table·같은 단위·같은 조사모집단의 official 제조업 parent row와 전체 child code universe. parent가 suppression을 포함하는지, 공개 child 합과의 차이, 기타/미분류 항목, rounding tolerance와 비가산 사유를 값 개봉 전에 계약화해야 한다.
- suppression metadata 계약: `X/0/missing/not-applicable` 구분, 완전성 판정자, whole-parent eligibility, 불완전 parent block의 fail-closed 처리, suppressed residual 역산 금지. 임의 complete-case child subset은 별도 estimand로만 허용한다.
- 기준연도별 공식 KSIC revision metadata와 crosswalk coverage report: source/target code 전체성, connected component, one-to-many·many-to-one 수, unmapped code, overlap·duplicate 0, common aggregate 정의와 aggregate 후 parent closure.
- exact candidate registry: baseline·residual·safety candidate ID, formula, feature와 lag, transform, zero replacement, scale/impute fit scope, hyperparameter grid, seed, inner selection, tie-break, reconciliation 순서와 stop rule. 축별 Sol 선택 candidate는 outer당 최대 1개여야 한다.
- metric registry: parent-block WMAPE와 share MAE의 식·단위·denominator, industry-macro, 5% absolute target, relative improvement 1%, fold majority, latest fold, worst degradation, new >20% cell, parent-block bootstrap과 `P>=0.80`, accounting tolerance.

## 반증 시험

1. **Exposure collision test:** 신규 outer key를 Phase5~9·19·109·269~275의 raw/processed/report key와 대조한다. value exposure 또는 provenance `UNKNOWN` key가 하나라도 outer에 있으면 confirmatory FAIL이다.
2. **Path-deny/access test:** prereg lock 전 implementation process가 normalized outer raw·derived share·metric path를 읽거나 hash·schema/row-count inspect하도록 시도했을 때 OS deny되고 실패 access log가 남아야 한다. self-declared guard뿐이면 최대 validation-only다.
3. **Chronology test:** 각 outer year t에 대해 train actual·feature의 reference period와 `available_from`이 cutoff보다 이른지 검사한다. t 이후 actual 또는 최신 revision byte가 하나라도 fit에 들어가면 FAIL이다.
4. **Parent closure test:** official parent와 공개 전체 child를 동일 unit·population·KSIC로 대조한다. suppression·기타항목·rounding을 제외한 사전 tolerance를 넘거나 parent를 observed-child 합으로 대체하면 official-parent gate FAIL이다.
5. **Suppression reconstruction test:** parent minus observed children, 지역/연도 평균, neighboring-industry pattern으로 `X`를 복원하는 fixture가 runner에서 반드시 거부되어야 한다. suppressed child가 있는 parent를 관측 child에 100% reconcile해도 FAIL이다.
6. **Universe invariance test:** outer actual 값·양수 여부·오차를 교란해도 eligible child code와 parent block이 바뀌지 않아야 한다. 값 변화로 complete-case 16개 집합이 바뀌면 selection leakage FAIL이다.
7. **KSIC round-trip test:** 각 공통 aggregate가 source·target revision 양쪽에서 중복 없이 정확히 한 aggregate에 매핑되고 합계가 보존돼야 한다. one-to-many를 magnitude weight로 분할하거나 unmapped code가 생기면 FAIL이다.
8. **2024 decision test:** 2024 revision metadata를 제거했을 때 primary pipeline이 fail-closed 또는 사전등록된 제외로 고정돼야 한다. 2024 결과 방향을 본 뒤 포함·제외할 수 있으면 FAIL이다.
9. **Train-only preprocessing test:** scaler·imputer·zero replacement·clip·regularization selection object에 outer key/hash가 없는지 검사한다. full-period fit 또는 outer residual 기반 shrinkage가 하나라도 있으면 FAIL이다.
10. **Candidate freeze/tamper test:** candidate·feature·split·metric·cutoff·crosswalk·denylist manifest 한 byte를 바꾸면 outer reader import 전에 verifier가 중단해야 한다. outer 결과 후 다른 shrinkage/fallback으로 전환하면 one-shot confirmatory FAIL이다.
11. **Negative-control test:** KSIC label permutation, 무관 산업 feature, target shuffle와 reconciliation-only reconstruction이 정상 candidate와 비슷하거나 더 큰 개선을 보이면 산업 연산자를 reject한다.

## gate 변경 제안

- E의 현재 `LIMITED`를 유지하되, numeric route 표기를 둘로 분리한다: 기존 exposed panel은 `GO_RETROSPECTIVE_DEVELOPMENT_ONLY`, 신규 source는 아래 모든 조건을 만족할 때만 `GO_ONE_SHOT_CONFIRMATORY`다.
- clean outer hard gate를 “로컬 미보유 과거 연도 3개”에서 “value 무열람·access log 완전·legacy key 충돌 0·chronological train 가능·historical predictor vintage 존재인 parent block 최소 3개”로 강화한다.
- official parent gate는 same-universe parent row 존재만으로 PASS시키지 않는다. fixed full child universe, suppression 없는 evaluable parent block, same unit/price basis/KSIC, parent-child closure tolerance가 모두 PASS해야 한다. suppression이 하나라도 있는 parent는 primary outer에서 block 전체를 사전 제외하되 그 제외는 custodian의 metadata-only 규칙으로 결정한다.
- complete-case 16개는 strict confirmatory primary universe로 금지하고 `EXPOSED_DISCOVERY_SUBSET`으로 고정한다. 신규 outer는 값·양수 조건이 아닌 code/suppression metadata 기반 fixed universe를 preregister한다.
- KSIC 2024는 official table-specific revision과 lossless common aggregate가 lock되기 전 primary에서 제외한다. one-to-many에 공식 weight가 없으면 connected super-aggregate만 허용하고 중분류 단위 성능 주장을 금지한다.
- 후보 gate에 exact registry·candidate budget·inner-only selection·outer당 단일 candidate·one-shot stop을 추가한다. adaptive shrinkage 또는 regret gate도 독립 candidate로 세고 outer를 본 뒤 strength를 바꾸지 않는다.
- feature gate에 `target_derived=false`, `fit_scope=train_only`, `available_from<=cutoff`, `historical_byte_verified=true`를 추가한다. target-year co-release와 최신 revised lag는 자동 제외가 아니라 hard FAIL 또는 사전등록 fallback으로 처리한다.
- 산업축 PASS에는 Goal의 상대개선 1%, outer year 과반, industry-macro 비악화, 최대 악화 2%p, 신규 20% APE 초과 0, parent-block bootstrap `P>=0.80`, accounting tolerance를 모두 요구한다. 상위 actual WMAPE 5% 이하는 별도 절대 목표이며 다른 gate를 대체하지 않는다.

## 결론

E memo의 핵심 진단은 강하다. 특히 현재 로컬 산업 actual의 strict clean outer가 0이고 official parent·vintage·KSIC·suppression gate가 미완료라는 결론에 동의한다. 따라서 기존 panel의 numeric replay는 `prior_exposed_retrospective_development_analog` 이상으로 승격할 수 없다.

수정 요구의 핵심은 “새 과거 연도 수집+hash-seal”을 clean confirmation의 충분조건으로 보지 않는 것이다. 독립 custodian과 OS-level path deny, complete exposure ledger, chronological train, historical feature vintage, suppression 없는 same-universe parent closure, lossless KSIC aggregate, exact candidate registry가 모두 lock되어야 한다. 하나라도 없으면 산업축은 `LIMITED_VALIDATION_ONLY` 또는 `baseline_retained / insufficient_clean_outer_evidence`로 닫아야 하며, Sol은 그 결과를 fine shadow 또는 Grade A/B 근거로 사용할 수 없다.
