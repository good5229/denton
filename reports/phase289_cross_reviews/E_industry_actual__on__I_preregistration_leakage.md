# 검토 대상

검토 대상은 `reports/phase289_agent_memos/I_preregistration_leakage.md`다. Agent E의 산업 actual 관점에서 I가 제안한 outer 봉인, prior exposure, KSIC·suppression, parent closure, block 정의를 검토했다. 이번 교차검토는 outer actual 값이나 신규 성능 수치를 열지 않았으며 코드·모델 실행을 승인하지 않는다.

## 동의하는 점

- 포항 제조업 2020~2024, Phase278 공간자료, Phase279·285 매출 actual을 새 confirmatory outer로 재명명할 수 없다는 판정에 동의한다.
- `EXPOSURE_UNKNOWN`을 confirmatory가 아닌 validation-only로 강등하고, source·cell·fold와 이전 script/report를 잇는 exposure ledger를 먼저 동결해야 한다는 제안에 동의한다.
- target-bearing raw·processed·share·residual·metric·고오차 보고서까지 pre-lock denylist에 포함해야 한다. 단순히 raw actual만 닫으면 이전 derivative를 통한 우회열람을 막지 못한다.
- candidate·feature·split·cutoff·metric·zero rule·reconciliation·negative control·stopping rule을 canonical hash bundle로 one-shot 동결해야 한다.
- current snapshot의 과거 reference date를 historical as-of vintage로 가장할 수 없고, revised criterion actual과 future-revised predictor를 분리해야 한다.
- 같은 parent의 industry shares를 독립 행으로 세지 않고 parent-block bootstrap과 macro-industry metric을 사용해야 한다.
- `actual parent + predicted shares` allocation counterfactual과 forecast-parent end-to-end 결과, reconciliation 전·후 예측을 분리해야 한다.
- OS-level read denial이나 독립 custodian이 없으면 confirmatory blindness를 주장하지 않고 validation-only로 제한한다는 기준에 동의한다.

## 반박 또는 누락

1. **Suppression pattern은 단순 schema metadata가 아니다.** I는 row count와 suppression pattern이 route 선택에 영향을 줄 수 있으므로 허용 metadata를 사전 명시하자고 했다. 그러나 `X` 여부는 산업·지역 규모와 직접 연관된 outcome-side 정보다. outer `X`를 본 뒤 complete-case universe, fallback 또는 제외 parent를 정하면 target-dependent selection이다. outer suppression은 pre-lock route 선택정보가 아니라 one-shot 평가 중 발생하는 결측 상태로 취급해야 한다.
2. **Industry parent closure가 추상적으로만 정의됐다.** 로컬 `DT_1FS1101` derivative에는 `C00` 또는 별도 제조업 총계행이 없다. observed child value added를 합쳐 parent를 만들면 그것은 outer child actual에서 파생한 counterfactual total이지 독립 official parent actual이 아니다. I의 “prediction-time parent total” 규칙만으로는 Phase289 산업 hard gate를 통과할 수 없다.
3. **Same-universe parent 조건이 빠졌다.** 10인 이상 광업·제조업조사 child를 전체 사업체 지역계정 제조업 GVA parent에 맞추면 모집단·작성방법·가격기준이 섞인다. 부모는 같은 조사, 같은 10인 이상 establishment universe, 같은 가격·단위·KSIC·기준연도의 explicit official row여야 한다.
4. **전국 시군구 GRVA의 연쇄가격 비가산성이 언급되지 않았다.** 현재 raw bundle은 주로 2020년 기준 연쇄가격 또는 실질 GVA다. 공식 총부가가치와 산업 component가 비가산이면 parent-child closure 차이를 모델오차나 reconciliation error로 볼 수 없다. 경상가격 additive table 또는 공식 additivity audit가 먼저다.
5. **KSIC 2024 gate가 구체적이지 않다.** 로컬 계약상 KSIC 10차는 2024-06-30까지, 11차는 2024-07-01부터이고, 10→11에는 one-to-many·many-to-one·scope change가 있다. `DT_1FS1101`의 `KSIC10_current_table_inferred`는 공식 metadata가 아니다. 2024를 단순 동일 middle code로 연결하면 안 된다.
6. **Crosswalk는 code join이 아니라 common aggregate closure여야 한다.** official weight가 없는 one-to-many 관계를 단일 child로 축약하거나 임의 weight로 나누면 pseudo-actual이 된다. 모든 source/target child가 완전 포함되는 deterministic common aggregate만 허용하고 나머지는 사전 제외해야 한다.
7. **Block 정의가 산업 composition에 너무 넓다.** I의 `region-year 또는 year block과 leave-one-industry 진단`은 일반론으로는 맞지만, 한 parent의 child industries는 합이 1인 하나의 composition이다. leave-one-industry를 primary outer fold처럼 세면 의사반복이다. 포항 단일도시는 year가 primary outer block이고, 전국 pool은 region×year parent가 primary block이다. leave-one-industry는 transfer diagnostic일 뿐 fold win 분모가 아니다.
8. **기존 clean outer 수가 명시되지 않았다.** 포항 `DT_1FS1101` 2020~2024는 Phase5~9·109·269 이후 모두 development-exposed다. 전국 시군구 GRVA 2020~2023도 Phase19에서 전 지역·산업 정책평가에 사용됐다. 현 로컬 bundle의 strict clean confirmatory industry block은 0이다. 일부 region slice가 보고서에 없다는 이유만으로 미열람을 주장할 수도 없다.
9. **새 과거자료의 최소 요건이 필요하다.** 사용자가 2025 actual을 기다리지 않기로 했으므로 조건부 confirmatory 경로는 로컬에 없는 historical `DT_1FS1101` 연도를 raw value parse 전에 봉인하는 것이다. 최소 3개 year 또는 동등한 parent block, explicit same-universe parent, 공식 KSIC 차수와 release/revision evidence가 동시에 있어야 한다.
10. **Current-year 종사자 feature의 역할을 더 강하게 막아야 한다.** `DT_1FS1101`의 target-year 종사자와 부가가치가 같은 annual release bundle이면 종사자는 ex-ante 산업배분 feature가 아니다. 공표 후 refinement task로 별도 등록하지 않는 한 `available_from` 비교만으로 허용하면 안 된다.

## 필요한 추가 증거

- `DT_1FS1101` 또는 공식 연계표에서 같은 기준연도·같은 10인 이상 모집단의 제조업 total parent row가 존재한다는 원문과 raw path·SHA.
- 로컬에 없는 과거연도의 제공범위만 확인한 availability receipt, 값 parse 전 raw file SHA, 독립 custodian access log. 최소 3개 outer parent block이 필요하다.
- 기준연도별 공식 최초 공표일, revision date, table classification version과 `available_from` 증거. `LST_CHN_DE`만으로는 부족하다.
- 2024 `DT_1FS1101`의 공식 KSIC 차수와 10→11 common-middle aggregate audit. 관계별 source/target child coverage, 임의 mapping weight 0건을 증명해야 한다.
- suppression symbol 정의, explicit parent에 포함되는 suppressed mass, child별 관측·suppression 상태를 분리한 계약. `X→0`, 잔차복원, imputation은 모두 0건이어야 한다.
- 시군구 GRVA를 산업 보조 analog로 쓸 경우 경상가격 additive parent/child table 또는 연쇄가격 non-additivity를 분리하는 공식 accounting audit.
- `EXPOSED_DISCOVERY`, `EXPOSED_VALIDATION`, `EXPOSURE_UNKNOWN`을 table×year×region×industry key까지 내린 ledger. Phase19와 Phase5~9·109·269~275 lineage가 포함돼야 한다.
- target-year 종사자·사업체 feature가 target 부가가치보다 먼저 공표됐다는 독립 release evidence. 없으면 lagged feature만 허용한다.

## 반증 시험

1. **Parent-source test:** 산업 parent row를 제거하고 child 합으로만 재구성해도 route가 PASS한다면 official-parent gate 구현은 실패다.
2. **Universe-mismatch test:** 10인 이상 survey child와 지역계정 제조업 GVA parent를 연결했을 때 verifier가 즉시 중단하지 않으면 construct gate는 반증된다.
3. **Suppression-blindness test:** outer `X` mask를 다른 유효 mask로 치환했을 때 eligible universe·candidate·fallback·threshold가 변하면 preregistration은 outcome-side missingness에 의존한 것이다.
4. **Suppression-zero test:** `X`를 0으로 바꾼 fixture가 통과하거나 parent residual로 suppressed child가 복원되면 fail-closed 계약은 반증된다.
5. **KSIC permutation test:** 2024에 10차 identity map을 강제한 결과와 official common aggregate 결과가 다른데도 동일 route로 승인되면 KSIC gate는 실패다.
6. **Crosswalk closure test:** one-to-many source 또는 target child 중 하나를 누락해도 common aggregate가 PASS하면 분류 universe 검증은 반증된다.
7. **Block-dependency test:** 같은 region×year parent의 child를 여러 fold win으로 세거나 row bootstrap 결과를 채택 확률로 쓰면 composition block 계약은 반증된다.
8. **Exposure collision test:** outer key가 Phase19·Phase269 또는 이전 target-bearing derivative와 하나라도 겹치는데 `NEVER_OPENED_CONFIRMATORY`가 유지되면 exposure ledger는 실패다.
9. **Contemporaneous-feature test:** target-year 종사자 release evidence를 제거해도 ex-ante candidate가 그대로 실행되면 cutoff gate는 반증된다.
10. **Chain-additivity test:** 실질 GRVA official parent와 child sum 차이를 candidate correction으로 흡수하거나 model aggregation error로 보고하면 coarse industry analog는 기각해야 한다.

## gate 변경 제안

- I의 현재 `NO-GO_FOR_NUMERIC_EXPERIMENT_UNTIL_SOL_AND_PREREG_LOCK`을 산업축에 대해서는 다음 두 단계로 강화한다.

```text
INDUSTRY_CONFIRMATORY_GATE = FAIL_CURRENTLY
reason = clean_outer_blocks_0 + official_same_universe_parent_missing

INDUSTRY_RETROSPECTIVE_GATE = LIMITED_PENDING_SOL
label = prior_exposed_retrospective_development_analog
promotion_allowed = false
```

- `NEVER_OPENED_CONFIRMATORY`는 file-level이 아니라 `source_id×reference_year×region_parent×industry_parent` parent block 단위로 부여한다. 동일 raw file을 이전 전역 parser가 읽었고 access log가 없으면 하위 slice는 `EXPOSURE_UNKNOWN`이다.
- minimum outer는 포항 단일도시에서 **서로 다른 3개 미노출 year parent block**, 전국 pool에서 **독립된 3개 이상 region×year parent block과 year 과반 win**으로 고정한다. child industry 행 수는 outer block 수가 아니다.
- eligible child universe는 outer `X` mask를 보기 전에 train-era coverage와 official common aggregate로 고정한다. 평가 시 한 child라도 suppressed이면 사전규칙대로 해당 parent block을 `UNEVALUABLE_SUPPRESSION`으로 표시하며 다른 child subset으로 metric을 다시 정의하지 않는다.
- official parent는 same-source explicit row만 confirmatory parent로 인정한다. child actual sum parent는 `allocation_only_derived_parent_counterfactual`로 별도 표기하고 hard-gate parent evidence로 세지 않는다.
- 2024는 `official_ksic_version_verified=true`와 deterministic common aggregate coverage 100%가 아니면 제외한다.
- current-year 종사자·사업체는 `post_release_refinement` task를 별도로 사전등록하지 않으면 금지하고, primary ex-ante experiment에는 cutoff가 증명된 lag만 허용한다.
- 시군구 실질 GRVA는 additive closure가 증명되기 전에는 산업 composition numeric task에서 BLOCKED로 둔다.

## 결론

I의 preregistration·access-control 골격에는 동의하지만, 산업축에서는 그 골격만으로 numeric confirmatory GO가 되지 않는다. 현재 실제 blocker는 hash 형식보다 먼저 **clean outer block 0, same-universe official parent 부재, suppression-dependent universe, 2024 KSIC 불확정, current revised vintage**다.

따라서 현 로컬 자료에 대한 결론은 `NO-GO_FOR_INDUSTRY_CONFIRMATORY`, Sol이 기존 패널 replay를 특별히 승인할 경우에만 `LIMITED_VALIDATION_ONLY`다. 사용자가 2025 actual을 기다리지 않기로 한 조건에서 confirmatory 경로를 다시 열려면, 값 미열람 상태의 과거 official block 최소 3개와 같은 모집단 parent를 먼저 봉인해야 한다. 이 요건을 충족하지 못하면 산업축은 기존 직전연도 구조·Phase44/45 fallback을 유지해야 하며, prior-exposed replay를 Grade A/B나 fine-resolution 개선 근거로 사용할 수 없다.
