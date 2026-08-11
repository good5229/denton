# 검토 대상과 독립성

검토 대상은 `reports/phase290_agent_memos/C_F_G_spatial_construct_validation.md` 한 문서이며, Phase290 actual·prediction·metric은 열거나 계산하지 않았다. 검토 초점은 공간 귀속 방법론(C), construct validity(F), nested validation(G)이 한 memo에 결합되면서 생긴 common-mode 위험이다.

결합 memo는 범위와 금지사항을 폭넓게 포착했지만, C가 정한 “동형 공간 문제”를 F가 독립적으로 반증하고 G가 별도 validation object로 번역한 흔적이 없다. 동일 저자가 parent-relative composition을 공통 객체로 먼저 채택한 뒤 construct와 validation을 그 객체에 맞추었기 때문에 다음 순환이 가능하다.

- parent closure가 가능하다는 사실이 geography attribution·estimand 동형성까지 보증한 것처럼 보인다.
- construct가 다르다고 등급만 낮춘 뒤에도 동일 share/log-ratio engine을 평가함으로써, 실제로는 다른 reporting unit과 생성과정을 같은 operator 문제로 취급할 수 있다.
- G의 fold·bootstrap 계약이 C/F가 만든 panel/block 정의를 그대로 사용하므로, 잘못된 공간 귀속이나 visible universe 정의를 통계적 반복으로 교정할 수 없다.

따라서 이 memo는 유용한 공동 초안이지 C와 F의 독립 교차승인 증거가 아니다. 실행 전에는 공간 귀속 판정표와 construct 판정표를 서로 독립된 veto로 분리하고, G는 두 표를 통과한 cell만으로 split universe를 다시 만들어야 한다.

## 동의

1. prior-exposed/latest-revised 자료를 retrospective development로 제한하고 fine accuracy·clean confirmation으로 승격하지 않는 경계는 타당하다.
2. GRVA, survey VA, 매출, 사업체, 종사자를 하나의 pooled metric으로 합치지 않고 `C0–C3`로 제한하려는 방향에 동의한다.
3. suppressed/missing을 0 또는 parent residual로 복원하지 않고 complete/incomplete block과 공개 mass coverage를 분리해야 한다.
4. child 행이 아닌 parent composition을 독립 정보 단위로 보고, 2-part 남·북구 composition의 자유도를 1로 보는 것은 옳다.
5. target-family actual-derived random effect, scaler, intercept를 사용하면 zero-retune transfer가 아니라 target adaptation이라는 구분에 동의한다.
6. feature selection, zero treatment, size threshold, shrinkage, fallback, reconciliation을 outer-train 내부 inner fold에 완전히 중첩해야 한다.
7. raw prediction 개선과 reconciliation-only closure를 분리하고, alias를 prediction hash 기준으로 병합해야 한다.
8. panel family 수가 적을 때 행 bootstrap이나 bootstrap 반복 횟수를 독립 증거로 해석하지 않는 제한은 필요하다.

## 강한 반박

**1. actual parent가 있어도 visible child composition은 자동으로 닫히지 않는다.**

memo의 `p_bj=y_bj/T_b`와 softmax closure는 complete child universe에만 그대로 적용할 수 있다. official actual parent `T_b`가 있고 공개 child 합 `V_b=Σ_visible y_bj`가 `T_b`보다 작다면, visible share 합은 `q_b=V_b/T_b<1`이다. visible child만 softmax해 합을 1로 강제하면 suppressed·other·out-of-universe mass를 공개 child에 재배분한다. 반대로 `T_b`를 분모로 쓴 visible share MAE는 “공개 child 사이의 shape”와 “공개 mass coverage”를 섞는다. actual parent는 denominator와 accounting anchor를 제공할 뿐, 보이지 않는 composition을 알려주지 않는다.

따라서 incomplete block에서는 최소한 다음 세 객체를 분리해야 한다.

- full composition: child universe가 완전하고 parent와 동일 construct일 때만 평가,
- visible conditional composition: `s_bj=y_bj/V_b`, 공개된 공통 support 안의 shape만 평가,
- visible mass coverage: `q_b=V_b/T_b`, 별도 accounting/coverage 진단.

`q_b`가 target actual로만 알려지는 경우 이를 예측 시점의 allocation input으로 사용할 수 없다. official residual/other category가 독립적으로 공개되지 않는 한 full-allocation promotion은 complete block으로 제한해야 한다. incomplete block의 conditional metric을 full parent allocation 성능으로 승격해서는 안 된다.

**2. spatial homology는 행정계층과 parent closure만으로 성립하지 않는다.**

공간 귀속은 workplace 대 residence, enterprise 본사 대 establishment, 생산시설 대 신고소재지, 수행지 대 소유지, 행정구역 대 기능지역을 구분해야 한다. 같은 시도→시군구 또는 시→구 계층이어도 reporting unit과 attribution rule이 다르면 같은 child-allocation operator가 아니다. 산업도 enterprise main activity, establishment activity, product, compiled balancing category가 다를 수 있다. boundary/KSIC crosswalk가 닫혀도 이 차이는 남는다.

특히 공식 GRVA가 고용·임금·사업체 지표를 이용해 편제된 값이라면 같은 지표로 GRVA share를 예측하는 실험은 독립 신호라기보다 공식 편제 규칙 재구성 또는 co-release leakage일 수 있다. source provenance와 편제 방법의 feature overlap을 조사하지 않고 이를 fine 공간 operator 전이 증거로 사용할 수 없다. S-MMS와 GRVA도 파일이 다르다는 이유만으로 독립 생성과정이라고 간주해서는 안 된다.

**3. zero-retune transfer 객체가 아직 너무 느슨하다.**

`feature_family_ranking`, `share_correction_strength`, `baseline_residual_function`은 target panel schema와 baseline을 어떻게 생성하는지에 따라 target 적응을 숨길 수 있다. zero-retune arm은 source panel들만으로 다음을 fit·선택·hash-lock한 단일 executable artifact여야 한다.

- feature 목록·순서·변환·결측 규칙·scaler,
- pseudocount/zero 처리와 reference composition,
- coefficient 또는 fitted model, shrinkage 강도, fallback,
- target schema mapping과 unseen level 처리,
- baseline 생성 cutoff와 lag 가용성.

target panel에서는 비-target feature를 사전고정 mapping으로 변환하고 inference만 해야 한다. target actual을 사용한 intercept, scaler, threshold, feature availability decision, pseudocount, fallback 선택은 모두 adaptation이다. zero-retune과 adaptation을 별도 arm으로 두고 후자를 transfer promotion 분모에서 제외해야 한다. 서로 다른 construct에서 feature ranking만 옮기는 것은 C2 진단이지 동일 성능 객체의 transfer가 아니다.

**4. nested blocked fold가 여러 blocking 축의 우선순위를 확정하지 않았다.**

“panel별 가장 강한 split”과 leave-province/year/industry/panel-family를 나열하는 것만으로는 outer test 독립성이 정해지지 않는다. 공간·시간·산업이 교차된 패널에서 한 축만 holdout하면 같은 region-year revision shock, 인접 시점 lag, 같은 industry compilation rule이 train에 남을 수 있다.

cross-panel zero-retune의 최상위 outer unit은 held-out physical panel/source family여야 한다. source panels 내부에서만 inner model selection을 하고 target family는 artifact 동결 전후 모두 label-blind여야 한다. same-panel development는 별도 protocol로 region-group × blocked-time 같은 crossed outer split 또는 사전선택된 가장 보수적인 group split을 써야 한다. lag feature가 있으면 필요한 purge/embargo를 둔다. 후보별로 가능한 fold가 다르거나 결과를 본 뒤 infeasible fold를 제거하면 안 되며, 최소 train length·inner origin 수·공통 eligible fold 표를 실행 전에 동결해야 한다.

outer block 세 개라는 숫자만으로 충분하지 않다. 세 block이 같은 workbook·revision·parent total을 공유하면 독립 복제가 아니며, leave-one-panel-family-out target을 여러 child block으로 쪼개도 family win은 한 번이다.

**5. `panel family → parent block` bootstrap은 의존구조가 겹칠 때 충분하지 않다.**

parent block은 composition의 최소 평가 단위지만 반드시 독립 cluster는 아니다. 동일 workbook 안의 여러 parent가 공통 parent total, revision, 지역, 산업, 연도를 공유할 수 있다. bootstrap unit은 행 수가 아니라 데이터 생성·outer assignment 단위와 일치해야 한다.

- 최상위는 physical source/compilation family다.
- 그 아래는 실제 outer held-out group 또는 겹치지 않는 parent cluster다.
- region과 year가 교차 의존하면 사전고정 multiway cluster bootstrap 또는 더 보수적인 outer-fold delta 집계를 사용한다.
- 같은 parent의 child 또는 겹치는 region-year block을 독립 resample하지 않는다.

family가 2개면 strict majority는 2/2이고, bootstrap `P≥0.80`은 확인적 확률 증거가 아니다. family가 하나면 panel-level bootstrap 자체가 식별되지 않는다. 이 경우 within-family development만 허용하고 transfer promotion을 금지해야 한다.

**6. APE downside gate가 zero/near-zero 계약과 충돌한다.**

memo는 near-zero cell에서 MAPE를 primary로 쓰지 말라고 하면서 promotion gate에 신규 `APE>20%` cell 수를 일반 조건으로 둔다. eligible denominator, zero/near-zero 제외 규칙, suppressed/incomplete support를 사전 정의하지 않으면 이 cell count는 threshold 선택에 따라 움직인다. `APE>20%` gate는 positive·observable·사전고정 minimum-denominator cell에만 적용하고, 나머지는 absolute/share error와 coverage downside로 대체해야 한다.

## 필수 수정

1. C와 F 산출물을 분리한다. C는 각 panel의 `reporting_unit`, `attribution_basis`, `headquarters/establishment`, `workplace/residence`, `boundary basis`, `industry assignment unit`을 판정하고, F는 별도로 `estimand`, `unit`, `coverage`, `parent/child universe`, `compilation method`, `feature–target provenance overlap`을 판정한다. 어느 하나라도 실패하면 G universe에서 제외한다.
2. block 계약에 `official_parent_value`, `visible_child_sum`, `visible_mass_ratio`, `composition_mode={FULL,VISIBLE_CONDITIONAL,UNUSABLE}`, `common_visible_support_hash`, `residual_category_observed`를 추가한다.
3. FULL은 same-construct official parent와 완전 child universe가 모두 확인된 block에만 허용한다. VISIBLE_CONDITIONAL은 shape 진단만 허용하고 parent allocation·5%·transfer promotion에 산입하지 않는다.
4. official compilation이 사용한 auxiliary 변수와 후보 feature의 overlap, release/revision 시점, co-release 여부를 provenance ledger에 추가한다. 편제 규칙 재구성 가능성은 별도 grade로 낮춘다.
5. zero-retune artifact의 source-only fit hash, target-label access prohibition, target schema mapping, cutoff, unseen-level fallback을 명시한다. adaptation arm은 별도 candidate/claim으로 등록한다.
6. split registry에 최상위 outer unit, crossed blocking 축, purge/embargo, 최소 train·inner-origin, 공통 eligible folds, target-family label-blind receipt를 넣는다.
7. bootstrap registry에 physical source, outer assignment cluster, parent composition, region/year multiway dependence를 기록하고, 데이터 구조별 허용 resampling algorithm을 하나만 동결한다.
8. metric을 FULL allocation, VISIBLE_CONDITIONAL shape, coverage/accounting으로 분리한다. pooled/macro와 downside는 construct·composition mode별로 계산하며 서로 합산하지 않는다.
9. `APE>20%` eligibility와 zero/near-zero 대체 downside를 고정한다.
10. C·F 판정자가 동일 memo를 작성한 common-mode limitation을 registry와 최종 claim에 명시하고, 독립 검토 전에는 construct/transfer gate를 PASS로 표기하지 않는다.

## 반증시험

1. **Visible-mass falsification:** complete block을 인위적으로 mask해 VISIBLE_CONDITIONAL로 만들고, softmax가 숨은 mass를 visible child에 재배분하는지 확인한다. full metric 개선이 mask 정도에 따라 커지면 현재 closure는 무효다.
2. **Parent-source falsification:** official parent를 child 합으로 대체한 재구성 경로가 실행 불가능한지 hash·schema test로 확인한다. 두 경로가 조용히 혼용되면 중단한다.
3. **Attribution-swap placebo:** workplace/residence, headquarters/establishment 또는 facility/reporting-location label을 가능한 panel에서 교환한다. 정상 attribution과 구별되지 않으면 spatial construct 해석을 기각한다.
4. **Compilation-overlap ablation:** 공식 편제에 사용된 것으로 확인된 feature family를 제거한다. 개선이 전부 소실되면 일반 전이보다 compilation reconstruction으로 분류한다.
5. **Zero-retune canary:** target actual·target-fitted scaler·random effect·threshold 파일 접근을 실패시키는 access guard 아래 source-only artifact를 실행한다. 접근 성공이나 target-dependent prediction hash 변화가 있으면 transfer를 기각한다.
6. **Adaptation separation:** zero-retune와 target-adapted arm을 별도 hash로 실행하되 adaptation 결과는 promotion에 쓰지 않는다. 두 hash가 같으면 adaptation 후보는 alias로 제거한다.
7. **Crossed-fold leakage test:** outer held-out family/group의 region, year, industry key가 preprocessing·feature selection·early stopping receipt에 0건인지 검사하고, lag 사용 시 purge window 교집합 0을 확인한다.
8. **Cluster placebo:** row, parent, outer-assignment, physical-source bootstrap을 진단적으로 비교한다. 더 세밀한 단위에서만 `P≥0.80`이면 승격을 거부한다.
9. **Composition closure test:** FULL block에서는 raw/reconciled 합계와 official parent를, VISIBLE_CONDITIONAL에서는 conditional 합 1과 coverage 분리를 각각 검증한다. 두 mode가 같은 metric row로 합쳐지면 중단한다.
10. 기존 target shuffle, spatial/industry permutation, baseline reconstruction, noise feature, reconciliation-only ablation은 같은 nested engine과 fit budget에서 유지한다.

## 판정

**`LIMITED_GO_FOR_CONTRACT_DECOMPOSITION_ONLY`; actual 파싱·metric·model 실행은 `NO-GO`.**

결합 memo는 suppression, cross-estimand, nested selection, downside 위험을 잘 식별했지만 C와 F의 독립 veto가 없고, official parent가 존재하는 incomplete visible composition을 full softmax allocation으로 오해할 여지가 있다. 또한 zero-retune artifact, crossed outer split, physical-source 수준 bootstrap이 실행 가능한 계약으로 충분히 고정되지 않았다. 이 상태에서 얻는 수치는 통계적으로 정교해 보여도 잘못 정의된 공간·construct 객체를 반복 평가할 수 있다.

## 다음 단계

1. actual 값을 열기 전에 C 공간귀속 표와 F construct/provenance 표를 별도 파일·별도 hash로 작성한다.
2. 두 표의 교집합에서 `FULL`, `VISIBLE_CONDITIONAL`, `UNUSABLE` block universe와 common-support hash를 생성한다.
3. G가 그 고정 universe만 받아 zero-retune outer hierarchy, same-panel crossed folds, fold feasibility, bootstrap algorithm, metric eligibility를 재작성한다.
4. source-only executable artifact와 target-label access guard, candidate/alias/fit budget을 Sol Lock에 동결한다.
5. 위 반증시험을 schema·synthetic fixture 수준에서 먼저 통과한 뒤에만 performance run 승인 여부를 다시 판정한다.

본 검토에서는 Phase290 actual·metric을 계산하지 않았고 code·data를 수정하지 않았다.
