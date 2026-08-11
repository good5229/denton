# Phase 290 Round 1 — H vintage leakage guard on D industry operator

## 검토 대상과 독립성

- 이번에 추가로 읽은 문서는 `reports/phase290_agent_memos/D_industry_operator.md` 하나다. 다른 Phase 290 memo·registry·status는 열지 않았다.
- 본 검토는 H 관점에서 explicit parent, visible subcomposition, suppression symbol, 2024 KSIC, outer-fold chronology/release vintage, dependent joint failure propagation을 감사한다.
- actual·prediction·performance를 읽거나 계산하지 않았고 코드·data·result를 수정하지 않았다.

## 동의

1. D의 전체 `LIMITED` 판정에 동의한다. `DT_1FS1101`은 자기 estimand인 10명 이상 사업체 조사 부가가치의 산업 composition을 연구하는 prior-exposed retrospective panel일 뿐, 지역계정 GVA·fine GVA·clean confirmation panel이 아니다.
2. `legacy_positive_complete_16`이 공식 universe가 아니라 실제 값의 5년 관측·양수 조건으로 사후 선택된 disclosure/outcome-selected subset이라는 판정은 정확하다. primary·adoption·5% claim에서 제외해야 한다.
3. 같은 포항×연도×표×`T06`의 explicit `C 제조업` parent를 최우선으로 하고, explicit parent와 child sum을 별도 route로 둔 것은 옳다. parent가 알려진 allocation 평가와 end-to-end total forecast도 분리해야 한다.
4. `X`, `...`, `-`, `▽`, UI의 0 표시를 actual zero와 분리하고 residual reconstruction을 veto한 것은 필수다.
5. 2024 KSIC는 공식 연계표에 따른 identity 또는 lossless/many-to-one bridge만 허용하고 one-to-many·fuzzy name·share 역배분을 금지해야 한다.
6. target-year `T01/T02`는 같은 current release의 companion item이므로 pre-release predictor가 아니라 `POST_PUBLICATION_ALLOCATION_FEATURE`라는 판정에 동의한다.
7. Track Y-C에 historical first-release bytes가 없으면 `LATEST_VINTAGE_CHRONOLOGICAL_ORDER_ONLY`로 제한하고, candidate-evaluable outer가 0~2면 numeric performance를 만들지 않는 기준은 타당하다.
8. 같은 KOSIS survey의 여러 지역은 outer cluster를 늘릴 수 있어도 독립 source family를 늘리지 않는다는 규칙도 유지해야 한다.

## 강한 반박

1. **`Track Y-S`는 blocked chronological evaluation이 아니다.** leave-one-year-out의 training에 outer test 이후 연도가 들어갈 수 있으므로 이는 nonchronological retrospective structural interpolation이다. latest-revised snapshot에서는 미래 연도의 revision·suppression pattern·2024 분류 변화까지 training에 들어갈 수 있다. “target year를 숨겼다”는 사실만으로 prediction-time leakage가 사라지지 않는다.
2. **visible-child sum은 parent의 약한 대체물이 아니라 다른 estimand다.** official child list가 모두 “보인다” 해도 explicit parent와 other/unclassified, rounding, disclosure treatment가 동일하다는 source 계약이 없으면 full manufacturing composition이 아니다. `ALLOCATION_ONLY_VISIBLE_CHILD_SUM_COUNTERFACTUAL`은 오직 fixed subcomposition 내부 share 진단으로만 허용해야 하며 actual parent·parent accuracy로 호칭하면 안 된다.
3. **suppressed mass가 있으면 “공개 actual mass coverage”도 식별되지 않을 수 있다.** explicit parent가 관측되고 same-universe임이 확인된 경우에만 `known visible sum / explicit parent`를 descriptive lower-bound receipt로 낼 수 있다. parent가 `X`이거나 universe가 다르면 value-mass coverage percentage를 만들 수 없으며 key/status coverage만 보고해야 한다.
4. **2024 bridge는 table renewal date나 code/name 안정성으로 입증되지 않는다.** official KSIC correspondence의 적용 reference year, 양방향 edge, level, 조사표 적용시점이 모두 필요하다. many-to-one은 공식 edge로 완전해야 하며 outer target의 값·누락·오차를 보고 coarsening을 선택하면 leakage다.
5. **release chronology와 reference chronology는 다르다.** 2020~2024 reference year 순서가 있어도 현재 단일 table snapshot만 있으면 각 당시 availability를 재현하지 못한다. current table의 lagged T06도 historical origin 당시의 값이 아니라 현재 개정된 lag일 수 있다. 그러므로 Y-C는 순서 stress일 뿐 as-of/forecast test가 아니다.
6. **산업 gate 실패는 dependent joint로 전파되어야 한다.** D는 산업축 중단기준을 잘 정의했지만, I gate가 실패했을 때 `J_IT`와 모든 I-dependent joint/3축 route가 `BLOCKED_UPSTREAM_INDUSTRY`가 된다는 machine rule이 없다. 실패를 독립 S/T route에 전파할 필요는 없지만 descendant joint에는 반드시 전파해야 한다.
7. D의 `GO: schema-only/codebook-only closure audit`은 비수치 provenance 작업이라는 의미에서만 GO다. schema-only 결과가 explicit parent same-universe, suppression closure, 2024 bridge, vintage eligibility까지 “통과”시켜서는 안 된다.

## 필수 수정

1. Track Y-S를 `NONCHRONOLOGICAL_LATEST_SNAPSHOT_STRUCTURAL_LOYO`로 명명하고 미래 reference year가 train에 들어감을 manifest에 표시한다. 이 track의 허용 claim은 within-panel structural stability뿐이며 forward, blocked forecast, as-of, vintage-safe, 5% claim은 금지한다.
2. Track Y-C의 각 outer row에 `reference_year`, `target_official_release_timestamp`, `target_snapshot_sha256`, `feature_reference_period`, `feature_official_release_timestamp`, `feature_snapshot_sha256`, `prediction_cutoff`를 둔다. retrieval date·renewal date·reference year는 release/available-from의 fallback이 될 수 없다.
3. feature를 두 갈래로 분리한다.
   - `POST_PUBLICATION_ALLOCATION`: target-year companion `T01/T02` 허용, prediction claim 금지.
   - `HISTORICAL_AS_OF`: exact snapshot bytes와 `available_from <= cutoff`를 증명한 feature만 허용. current snapshot의 lagged T06도 자동 통과시키지 않는다.
4. parent route를 machine-readable하게 분리한다.
   - `EXPLICIT_SAME_UNIVERSE_PARENT`: same item/unit/population/region/year/hierarchy 및 parent status가 증명됨.
   - `VISIBLE_SUBCOMPOSITION_ONLY`: target-blind fixed child set 내부의 조건부 composition. explicit parent와 metric pooling 금지.
   - `NO_VALID_PARENT`: explicit parent 불명/억제이고 official complete subcomposition도 없음. numeric route 중단.
5. suppression manifest에 raw token, normalized status, source legend version, parent status, child status, complementary-suppression risk를 보존한다. chart/API에서 보이는 0은 raw token과 source status가 actual zero임을 함께 증명할 때만 0이다.
6. value-mass coverage는 explicit same-universe parent가 관측된 block에서만 descriptive receipt로 허용한다. 그 외에는 official-key coverage와 status count만 보고하며 suppressed value를 추정하지 않는다.
7. `U_STABLE_BRIDGE`는 official 2024 correspondence edge와 적용연도만으로 actual 접근 전에 고정한다. edge별 `identity/many_to_one/one_to_many`, source document/hash를 저장하고 one-to-many가 하나라도 필요한 block은 제외한다.
8. outer/inner preprocessing뿐 아니라 universe, bridge, family, zero policy, ILR support, fallback도 outer test 값 접근 전에 고정한다. early chronological outer에서 inner fold가 부족하면 I2/I4/I5 tuning을 금지한다.
9. joint dependency DAG에 `I -> J_IT`, `I -> all three-axis routes`를 등록한다. I-A~I-F, KSIC, suppression, parent, fold, vintage 중 하나라도 fail하면 descendant에 `BLOCKED_UPSTREAM_INDUSTRY_<reason>`을 전파한다.
10. D의 GO 문구를 `GO_FOR_NONVALUE_PROVENANCE_AUDIT_ONLY`로 좁힌다. numeric GO는 없다.

## 반증시험

다음은 actual 결과를 보기 전에 Sol Lock에 등록하되 본 검토에서는 실행하지 않는다.

1. **explicit-parent identity test:** parent와 child가 table/item/unit/population/region/reference year/KSIC revision에서 동일 universe인지 assert한다. 하나라도 다르면 explicit route를 중단한다.
2. **parent-child accounting diagnostic:** same-universe가 입증된 관측 block에서만 explicit parent와 published child sum 차이를 회계 receipt로 계산한다. 차이를 residual allocation으로 “수정”하거나 성능 metric으로 쓰지 않는다.
3. **visible-subcomposition invariance test:** fixed child key hash가 모든 fold에서 동일한지 확인한다. target/suppression/metric을 본 뒤 key가 바뀌면 fail한다.
4. **raw-symbol round-trip test:** `X/.../-/▽/actual zero` raw token이 parse→serialize 뒤 같은 status로 남는지 확인한다. UI 0을 주입한 negative fixture는 반드시 거부되어야 한다.
5. **complementary-suppression attack:** parent 또는 sibling으로 suppressed child를 역산하려는 fixture가 verifier에서 차단되는지 확인한다.
6. **coverage identifiability test:** explicit parent가 억제되거나 universe가 다를 때 mass-coverage percentage 생성을 거부하고 key/status coverage만 내는지 확인한다.
7. **2024 bridge bidirectionality test:** official correspondence에서 child→super-aggregate가 total·deterministic인지 확인한다. one-to-many 또는 document-unmatched code가 있으면 2024 primary를 차단한다.
8. **2024 exclusion sensitivity contract:** bridge 실패 시 2024가 자동으로 primary에서 빠지고 별도 `BLOCKED_KSIC_REVISION`이 되며, 2020~2023 candidate/grid가 결과를 본 뒤 변하지 않는지 확인한다.
9. **chronology test:** Y-C의 모든 train/inner reference period가 outer test보다 이르고 모든 historical-as-of feature release가 cutoff 이하인지 assert한다. current single snapshot은 순서 조건만 통과하고 vintage 조건은 통과하지 못해야 한다.
10. **companion-feature leakage test:** target-year T01/T02를 `HISTORICAL_AS_OF` track에 넣은 fixture가 거부되고 `POST_PUBLICATION_ALLOCATION`에서만 허용되는지 확인한다.
11. **future-year contamination test:** Y-S에 future year training row가 있을 때 output claim이 자동으로 nonchronological structural로 제한되는지 확인한다.
12. **nested-selection test:** bridge/universe/family/ILR basis/imputation/penalty의 fit provenance가 outer test row를 참조하지 않는지 hash로 검증한다.
13. **physical-family test:** 여러 지역이 같은 `DT_1FS1101` snapshot ancestor를 가지면 독립 panel family count가 1로 유지되는지 확인한다.
14. **dependent-joint propagation test:** 산업 parent, suppression, KSIC, vintage gate를 하나씩 의도적으로 fail시켜 모든 I-dependent joint가 차단되는지 확인한다.
15. **alias test:** raw prediction hash가 같은 I 후보/fallback은 metric 전에 병합하고 candidate win을 한 번만 세는지 확인한다.

## 판정

- **GO:** `GO_FOR_NONVALUE_PROVENANCE_AUDIT_ONLY`. 공식 hierarchy, symbol legend, explicit-parent key, 2024 correspondence, release/vintage field를 값·성능 없이 manifest로 만드는 작업만 승인한다.
- **LIMITED:** 위 필수 수정과 반증시험을 잠근 뒤, `EXPLICIT_SAME_UNIVERSE_PARENT` 또는 사전고정 `VISIBLE_SUBCOMPOSITION_ONLY`에서 prior-exposed/latest-snapshot retrospective allocation 진단. Y-S는 nonchronological structural, Y-C는 first-release bytes가 없으면 chronological-order-only다.
- **NO-GO:** 현재 상태의 numeric industry comparison, legacy 16 primary, suppression residual 복원, unidentified mass coverage, 2024 bridge 미해결 pooled evaluation, target-year companion item의 pre-release 해석, current snapshot의 as-of 해석, 3개 미만 chronological outer에서 adaptive tuning, 산업 gate 실패 후 dependent joint 실행, clean/fine/forecast/5% claim.

최종 판정은 **`LIMITED — D의 핵심 설계는 유지하되 numeric GO는 없고, chronology·mass coverage·joint propagation을 수정해야 함`**이다.

## 다음 단계

1. actual을 열기 전에 explicit parent key와 official child hierarchy, suppression raw-token map, 2024 KSIC correspondence, release/vintage non-substitution 필드를 manifest로 잠근다.
2. H verifier에 15개 반증시험과 industry→joint dependency propagation을 구현한다.
3. D의 Y-S/Y-C 이름과 allowed-claim matrix를 수정하고 `U_LEGACY_16`을 legacy-only로 강제한다.
4. structural·vintage closure를 모두 통과한 route만 별도 preregistration으로 넘긴다. 하나라도 실패하면 산업축은 baseline retained, dependent joint는 blocked로 종료한다.
