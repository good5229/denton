# 역할

Phase288 Round 0의 `proxy_triangulation_validation_methodologist`로서 독립 target actual이 0개인 조건에서 사용할 V1~V9 검증 배터리를 사전 설계한다. 이 설계의 판정 대상은 **남구·북구 매출 정확도**가 아니라 데이터 완전성, 측정구성 정합성, 독립 source 간 구조적 수렴, 무관 구조와의 구별, 공간·시점 매핑의 반증 가능성 및 파이프라인 회복성이다. proxy agreement는 source agreement이고, target accuracy가 아니다. 회계합 일치와 synthetic truth 회복도 구현 검증일 뿐 실제 포항 정확도 증거가 아니다.

본 memo는 다른 Phase288 agent memo를 읽기 전에 작성한 독립 자문이다. 구현·가중치 선택·final cube 변경은 하지 않는다.

## 현재 사실

- target은 `일반구 소재지 × KSIC 중분류 × 연간 매출비중`이며 independent actual은 영구적으로 0개다. 새 MAE/WAPE, confirmatory holdout, accuracy improvement 및 final-cube 연결은 불가능하다.
- Phase279 actual은 `historical_discovery_and_failure_analysis_only`이며 source, lag, threshold, scenario 또는 중단규칙 선택에 사용하지 않는다.
- Phase287 BuildingHUB는 73,008개 관측 row와 73,008개 nonempty observed PK value를 포함한다. 남구 42,910행, 북구 30,098행, 관측 cross-partition duplicate PK 0, `totArea` 결측 0, 양수 64,950, 0면적 8,058이다. 이 수치는 공식 사업/공사 cardinality가 아니라 수집·필드 진단이다.
- BuildingHUB에는 `sigunguCd`, `bjdongCd`, `mgmPmsrgstPk`, `totArea`, `archGbCd/Nm`, `archPmsDay`, `realStcnsDay`, `useAprDay`, `crtnDay`, 용도 필드가 있다. 따라서 동일 record의 허가·실착공·사용승인 날짜와 면적을 이용한 retrospective event series는 만들 수 있다.
- 해당 자산의 고정 label은 `current_snapshot_retrospective_reconstruction`이고 terminal limitation은 `LIMITED_PK_SEMANTICS`, 경계 universe limitation은 `LIMITED_EFFECTIVE_DATE`이다. `crtnDay`는 공식 release/revision/as-of date로 해석하지 않는다.
- 해당 자산만으로는 취소·변경 lineage, 계약·기성액, 계약상대자 주소/KSIC, geometry, 독립 공식 event list, 독립 상위축 actual을 얻을 수 없다. 따라서 BuildingHUB 내부 허가·착공·사용승인은 세 방법 변형이지 세 독립 source가 아니다.
- 두 구 share는 하나의 2-part composition이다. 남구와 북구를 표본 2개로 세거나 73,008행을 검증 표본수로 삼지 않는다.

### 공통 표기와 분석 단위

proxy family를 `p`, 일반구를 `g∈{남, 북}`, 연도를 `t`, BuildingHUB record/관측 PK를 `i`, 법정동을 `d`라 한다. 사전 정의된 event rule에 따른 물량을 `x_{ipgt}`라 하고 `X_{pgt}=Σ_i x_{ipgt}`, 남구 share를 `s_{pt}=X_{p,남,t}/(X_{p,남,t}+X_{p,북,t})`로 정의한다. 분모가 0이면 share를 만들지 않고 `NOT_ESTIMABLE_ZERO_DENOMINATOR`로 둔다. 조성 좌표는 `z_{pt}=log((s_{pt}+ε)/(1-s_{pt}+ε))`이며, 0/1이 존재할 때만 전체 positive mass의 절반보다 작은 사전 고정 multiplicative-replacement `ε`를 manifest에 기록한다. 관측 결과를 보고 ε를 바꾸지 않는다.

두 2-part composition `p,q`의 Aitchison 거리는 `d_A(p,q,t)=|z_{pt}-z_{qt}|/√2`, absolute share gap은 `|s_{pt}-s_{qt}|`이다. `Δz_{pt}=z_{pt}-z_{p,t-1}`이다. 독립 추론 단위는 source family, 연도 block, 독립 event 또는 법정동 trajectory이고, row나 남·북 cell이 아니다.

### 공통 leakage·vintage·선택 통제

1. source set, transform, 유효 날짜, lag `{-2,-1,0,+1}`, event window, permutation strata, seed, primary metric, scenario 5개 이하 및 중단조건을 결과 계산 전에 hash-lock한다.
2. Phase279 actual과 final cube는 어떤 선택에도 열지 않는다. protected baseline은 `S0` 보고 기준일 뿐 tuning outcome이 아니다.
3. source release/revision/retrieval date를 분리한다. 기준연도 `t` 분석에 사용 가능한 historical vintage가 없으면 retrospective라고 표기하며, 사후 수정 가능성을 제거했다고 주장하지 않는다.
4. 동일 API·동일 record에서 파생한 허가/착공/사용승인은 `one_source_family`로 묶는다. 이들의 일치는 method agreement이며 cross-source replication count는 1이다.
5. 모든 permutation은 한 record의 면적·날짜·용도 필드를 함께 이동시켜 within-record dependence를 보존한다. 한 PK의 여러 event를 독립 관측으로 세지 않는다.
6. 반복되는 연도와 event가 있으면 source family 또는 project-cluster 단위 leave-one-cluster-out을 보고한다. row-level bootstrap, cell-level t-test, nominal p-value는 금지한다.
7. 동일 데이터로 source/lag를 고른 뒤 같은 데이터에서 control 대비를 보고하지 않는다. 제한된 후보를 모두 병렬 보고하고 `best`를 선택하지 않는다.

## 확인된 증거

### V1 — 데이터 완전성

**대상과 exact metric.** source가 제공한 stable `totalCount` 합을 `N_source`, 수신 raw row를 `N_recv`라 하면 `received_rows/source_total=N_recv/N_source`. 이는 API 응답 universe 내 수신 완전성이지 현실 세계 건축활동 coverage가 아니다. 함께 다음을 계산한다.

- `unique_key_rate = n_distinct(nonempty observed PK)/N_recv`; PK 의미가 공식 확인되지 않으면 이름을 `observed_pk_value_uniqueness_rate`로 제한한다.
- 필수 필드별 `missing_rate(f)=n(blank or null f)/N_recv`.
- `valid_area_rate=n(finite totArea≥0)/N_recv`, `positive_area_rate=n(totArea>0)/N_recv`, `zero_area_rate=n(totArea=0)/N_recv`.
- event `e`별 `valid_date_rate(e)=n(valid YYYYMMDD date_e)/N_recv`; 달력상 불가능한 날짜는 invalid다. 예정착공일은 실제착공일 대체값으로 쓰지 않는다.
- `district_attribution_rate=n(exactly one of {47111,47113})/N_eligible`, `unassigned_rate=n(0 assignments)/N_eligible`, `multiassigned_rate=n(>1 assignments)/N_eligible`.
- event별 `temporal_coverage_e = n(years in preregistered 2015–2024 window with positive denominator in both gu)/10`; 연도별 row·양수면적·0면적도 병기한다.
- `revision_trace_rate=n(records with documented original↔revision/cancellation link)/n(records requiring status resolution)`. denominator나 공식 lineage가 없으면 0으로 만들지 않고 `NOT_ESTIMABLE_NO_REVISION_CONTRACT`다.

**null/permutation unit.** V1에는 귀무분포가 없다. exact count와 source-declared total의 재계산이다. PK, 법정동, 연도별로 cluster 집계해 동일 누락을 반복 독립 증거로 세지 않는다.

**Phase287 BuildingHUB 실행 가능 범위.** 수신률, observed PK uniqueness, 필드 누락, 면적 유효성, 직접 sigungu 귀속, 날짜 유효성, 2015–2024 event coverage는 지금 실행 가능하다. 현실 coverage, 취소/변경 trace, historical as-of completeness는 실행 불가다.

**stop.** `N_recv≠N_source`, hash/schema 불일치, duplicate/conflicting PK 미해결, 필수 날짜/면적 parsing 실패, 미귀속·다중귀속이 사전 허용한도를 넘거나 revision denominator가 불명확하면 후속 share 생성은 중단한다. 임계값은 결과 전에 Sol이 고정해야 하며 이 memo는 임의 수치를 만들지 않는다.

### V2 — Construct alignment

각 source를 0~4로 판정하되 점수마다 다음 다섯 문장을 필수 기록한다: 측정 경제활동, 공간기준, 시간기준, 산업범위, target까지의 누락·이중계상·공간전이. 등급은 `4=target과 직접 연결되는 공식 활동 actual`, `3=target에 가까운 공식 물량/금액`, `2=관련 활동 proxy`, `1=원격 proxy`, `0=개념 불일치`다.

BuildingHUB `totArea×허가/실착공/사용승인일`은 공사 수행지의 건축 물량을 나타내며 사업체 소재지 F41 매출, 토목·민간/공공·원/하도급·기성금액을 직접 측정하지 않는다. 현재 계약하에서는 잠정 2등급 후보이고, 3 또는 4로 승격할 근거가 없다. `sigunguCd`가 직접 구를 주더라도 공간귀속이 target 공간개념과 같아지는 것은 아니다.

**null/permutation unit.** rubric audit에는 permutation이 없다. 두 명 이상의 독립 reviewer가 source 설명을 보되 proxy result는 blind 상태에서 근거문을 작성하고, 불일치 점수와 이유를 그대로 보존한다. reviewer 수를 accuracy sample로 세지 않는다.

**stop.** 수행지→사업체 소재지 bridge가 공식 자료 없이 가정에 의존하거나, F41/F42·건축/토목 범위를 구분할 수 없거나, 0/1등급이면 해당 route는 `route_rejected_by_construct_mismatch`; 수치가 좋아 보여도 진행하지 않는다.

### V3 — Cross-proxy convergence

독립 source family pair `(p,q)`와 공통 완전연도에 대해 다음을 모두 보고한다.

- `direction_agreement = Σ_t 1[sign(Δz_pt)=sign(Δz_qt)]/n_common_changes`; 한쪽 0, 다른 쪽 nonzero는 불일치, 둘 다 0은 일치다.
- `rank_agreement = Spearman(z_p,z_q)` 및 `change_rank_agreement=Spearman(Δz_p,Δz_q)`; tie-aware ranks 사용.
- `median_Aitchison_distance`, `max_Aitchison_distance`, `median_absolute_share_gap`.
- `source_pair_disagreement_t=d_A(p,q,t)`의 연도별 전체 열과 source-removal 변화.

autocorrelation을 보존하는 null은 한 source family의 **전체 연도 trajectory**를 공통연도 원 위에서 `k=1,…,T-1`만큼 circular shift하는 exact set이다. source pair가 3개 이상이면 각 family trajectory를 하나의 unit으로 두고 최대 9,999개 restricted joint shift를 고정 seed로 생성한다. 관측 metric의 null percentile은 구조적 대비로만 보고하며 `p-value`, `유의`, accuracy를 쓰지 않는다.

허가·실착공·사용승인처럼 동일 BuildingHUB row에서 파생한 pair에는 `within_source_method_convergence` label을 붙인다. 이것만으로 `independent proxy 2개` gate를 PASS할 수 없다. 독립 계약/기성 source가 추가돼야 cross-source convergence가 된다. 불일치를 평균·가중합으로 숨기지 않는다.

**stop.** 공통 완전연도 4개 미만, 한 series 상수, source family 독립성 불명, 동일 source 중복 파생만 존재, 또는 방향과 거리 metric이 상충하면 판정을 `INSUFFICIENT/CONFLICTING`으로 두고 합성 shadow weight를 만들지 않는다.

### V4 — Discriminant/negative-control validation

사전 control은 F41의 F42/비건설 공식 series, 수행지 label permutation, year-shift, `t+1` future proxy다. primary contrast는 `C_dir=direction_agreement_intended−median(direction_agreement_controls)`, `C_rank=change_rank_agreement_intended−median(change_rank_agreement_controls)`, `C_dist=median(d_A_controls)−median(d_A_intended)`다. 큰 positive contrast는 의도 proxy가 controls와 구별된다는 구조적 증거일 뿐 target accuracy가 아니다.

control의 permutation unit은 (a) industry control은 전체 industry-year trajectory, (b) year control은 source-family trajectory의 circular shift, (c) spatial control은 V7의 법정동 trajectory, (d) future control은 V8의 고정 lag다. controls를 row로 풀어 표본수를 늘리지 않는다. intended와 control에 동일 완전연도·transform·missing rule을 적용한다.

Phase287 BuildingHUB에는 계약상대자 KSIC가 없어 F42/비건설 control을 만들 수 없다. 공간/year/future placebo용 데이터셋은 만들 수 있지만, 독립 criterion/event가 없으면 `pipeline_diagnostic_only`다. 용도코드를 비건설 업종 pseudo-control로 부르지 않는다.

**stop.** negative control을 결과를 본 뒤 교체했거나, intended가 사전 primary metric 과반에서 control median보다 낫지 않거나, F42 mapping이 없으면 discriminant PASS를 선언하지 않는다. control보다 구별력이 없으면 confidence hard veto다.

### V5 — Higher-level aggregate validation

독립 공식 상위축 `Y_t`와 정의가 명시된 경우에만 city aggregate `X_{pt}=X_{p,남,t}+X_{p,북,t}`를 비교한다. level이 아니라 annual movement를 primary로 하여 `u_pt=Δlog(1+X_pt)`, `v_t=Δlog(1+Y_t)`를 만들고 `direction_agreement(u,v)`, `Spearman(u,v)`, median standardized absolute movement gap을 보고한다. lag `{-2,-1,0,+1}`은 모두 고정 보고하며 결과로 최적 lag를 고르지 않는다. null은 상위축의 전체 annual-change trajectory circular shift다.

정의표에는 geography, industry, price/nominal basis, annual/period basis, release/revision vintage를 의무 기록한다. 같은 BuildingHUB API의 시 합계와 구 합의 동일성은 additivity test이지 독립 상위축 validation이 아니다. 전국·경북·포항 총량 방향 일치도 남·북구 share accuracy를 증명하지 않는다.

Phase287 BuildingHUB만으로는 구→시 additivity와 event-date 집계 재현만 실행할 수 있다. 독립 포항 건축총량, 경북 건설 GVA, 전국 건설기성 등 target value가 추가되면 위 movement test를 실행할 수 있으나, target 매출 actual은 필요하지 않다.

**stop.** 공통 annual change 4개 미만, 정의·vintage 미상, 동일 source 재집계뿐, 또는 상위축을 보고 source/lag를 선택했다면 higher-level evidence를 부여하지 않는다.

### V6 — Event validation

proxy 결과를 열기 전에 독립 공식 문서에서 event ID, 발표/발생일, 수행지, 종류, 예상 방향, 허용 lag/window를 동결한다. BuildingHUB 월별 반응은 event `e`, 의도구 `g_e`, 반대구 `g_o`, source `p`에 대해 다음 difference-in-differences로 계산한다.

`R_ep=σ_e{[log(1+X_p,g_e,W_e)−median_h log(1+X_p,g_e,W_e,h)]−[log(1+X_p,g_o,W_e)−median_h log(1+X_p,g_o,W_e,h)]}`,

여기서 `σ_e∈{-1,+1}`은 사전 예상 방향, `W_e`는 고정 event window, `h`는 직전 최대 3년의 동일 calendar-month matched window다. `event_direction_rate=Σ_e1[R_ep>0]/E`, `median_event_response=median_e R_ep`, `cross_proxy_event_agreement`를 보고한다. 독립 단위는 event이며 동일 대형사업의 허가·착공·준공을 하나의 event family로 cluster한다. leave-one-event-family-out을 병기한다.

null은 event family 전체의 구·날짜 label을 교환 가능한 후보 사이에서 재배치하되 계절과 event type을 보존하는 최대 9,999개 restricted assignment다. 독립 event가 3개 미만이면 descriptive case study만 허용한다. BuildingHUB에서 큰 row를 골라 event list를 역생성하면 circular validation이므로 금지한다.

Phase287 BuildingHUB는 월별 event response 계산 엔진에 사용할 수 있지만 독립 공식 event list가 없으므로 현재 V6 evidence는 실행 불가다. synthetic event로는 V9 code test만 할 수 있다.

**stop.** event list가 proxy 관측 후 작성됨, 위치/시점/방향이 사전 명시되지 않음, 같은 사업을 복제 event로 셈, 대조월 coverage 부족이면 event validation을 중단한다.

### V7 — Spatial falsification

primary permutation unit은 **법정동의 2015–2024 전체 record·연도·proxy trajectory**다. 법정동을 all-period activity decile로 층화하고 각 층에서 남/북 label 수를 보존한 채 label을 최대 9,999회 교환한다(고정 seed). 한 record의 모든 event와 면적은 함께 이동한다. 정상 mapping과 각 permuted mapping에서 V3 거리/방향 metric 및, 독립 event가 있을 때 V6 localization metric을 다시 계산한다. `observed_minus_null_median`, null 5–95% 범위, observed percentile을 구조적 falsification diagnostic으로 보고한다.

별도 falsification은 (1) 수행지와 계약상대자 주소 swap, (2) 시설주소 shortcut, (3) boundary buffer perturbation이다. 각 대체 mapping의 귀속률·다중귀속률·event localization·cross-source convergence를 정상 mapping과 비교한다. 다만 공통 spatial label을 모든 proxy에 함께 적용하면 공통 오류 때문에 convergence가 높아질 수 있으므로 event localization 또는 독립 geometry/source 없이 V7 PASS를 주지 않는다.

Phase287 BuildingHUB는 `bjdongCd/sigunguCd`를 사용한 법정동 trajectory permutation을 실행할 수 있다. 계약상대자 주소 swap과 경계 perturbation은 주소/geometry가 없어서 실행 불가다. universe가 `LIMITED_EFFECTIVE_DATE`이므로 연도별 historical boundary test도 불가하며 current crosswalk를 historical truth로 간주하지 않는다.

**stop.** 층 안에 교환 가능한 양 구 법정동이 없거나, historical boundary version이 필요한데 없거나, 정상 mapping 우위가 독립 event에서는 사라지면 spatial evidence를 부여하지 않는다. permutation 우위만으로 accuracy 또는 통계적 유의성을 주장하지 않는다.

### V8 — Temporal placebo (`t-2`…`t+1`)

criterion year `t`에 대해 proxy `P_{t+ℓ}`, `ℓ∈{-2,-1,0,+1}`를 동일 공통연도에서 비교한다. criterion은 독립 상위축 movement(V5) 또는 독립 event response(V6)만 허용한다. lag별 primary metric은 direction agreement와 change-rank agreement 또는 median event response이며 모든 lag를 표로 남긴다. null은 criterion trajectory를 source-family 단위 circular shift한다.

`future_dominance_flag=TRUE`는 `t+1`이 `-2,-1,0` 모두보다 direction agreement와 rank/event metric에서 동시에 크고, 이 패턴이 독립 source family 과반에서 반복될 때다. 이는 leakage/revision 조사 trigger이지 자동 기각·정확도 판정이 아니다. current snapshot source는 flag가 없어도 historical vintage로 승격하지 않는다.

Phase287 BuildingHUB는 고정 lag series를 생성할 수 있으나 독립 criterion이 없으면 placebo contrast는 실행 불가다. `crtnDay≤t` 필터를 as-of reconstruction으로 사용하지 않는다. 공식 revision semantics와 그 시점에 실제 공개됐던 vintage가 없기 때문이다.

**stop.** lag별 common years가 달라짐, `t+1`을 포함한 뒤 lag를 선택함, release date와 event date 혼동, future dominance 발생 시 해당 historical-use 주장을 중단하고 `blocked_by_missing_historical_vintage`를 검토한다.

### V9 — Synthetic recovery

고정 seed와 hand-calculated fixture로 두 구·여러 법정동·project family를 생성한다. fixture에는 0/1 share, multi-event PK, 0면적, missing date, 취소/변경 link, boundary reassignment, known lag, one large project, source disagreement를 반드시 포함한다. 실제 BuildingHUB 값의 분포를 답으로 사용하지 않는다.

exact assertions는 (1) 각 scenario 남+북 share의 오차 `≤1e-12`, (2) no-noise expected share의 absolute recovery error `≤1e-12`, (3) cancellation/revision inclusion count exact match, (4) lag-bin assignment exact match, (5) unassigned/multiassigned/coverage count exact match, (6) top-1/top-3 removal 및 95/99% cap 결과가 hand-calculated expected value와 일치, (7) source removal과 permutation이 고정 seed에서 byte-reproducible, (8) nonfinite/negative share 0이다.

Monte Carlo를 추가할 경우 simulation replicate가 단위이고 project row가 단위가 아니다. nominal interval coverage는 synthetic data-generating process에 대한 software diagnostic으로만 `synthetic_coverage`라 표기한다. 실제 포항 coverage/accuracy로 전환하지 않는다.

**stop.** fixture leakage(실제 target 또는 Phase279 수치 사용), expected output을 같은 production 함수로 생성, seed/manifest 불일치, 하나라도 exact assertion 실패 시 실제-data diagnostic 실행과 shadow 산출을 중단한다.

### 시나리오 상한과 판정표

최대 5개만 사전등록한다: `S0 protected baseline`, `S1 permit-area (archPmsDay×totArea)`, `S2 actual-start-area (realStcnsDay×totArea)`, `S3 use-approval-area (useAprDay×totArea)`, `S4 permit-count`. 예정착공일 대체, 사후 blend, outcome 기반 weight는 금지한다. S1~S4는 같은 BuildingHUB family의 sensitivity scenarios이고 독립 source 4개가 아니다. raw/top-project removal/winsorization/duration spreading은 scenario를 추가하지 않고 각 시나리오의 진단 열로 둔다. target actual이 없으므로 `best scenario`는 선택하지 않으며, denominator·coverage gate 실패 시 해당 scenario를 만들지 않는다.

## 불확실한 가정

- `mgmPmsrgstPk`가 revision을 가로질러 어떤 실체를 식별하는지 공식 계약이 불명확하다. observed uniqueness를 project uniqueness로 승격할 수 없다.
- `totArea`가 허가·착공·사용승인 각 시점의 경제적 물량을 같은 방식으로 대표하고 변경 전후 면적을 추적한다는 보장이 없다.
- 현재 snapshot에 과거 취소·변경·삭제가 어떻게 반영됐는지, 과거 공개 당시 무엇이 보였는지 알 수 없다.
- BuildingHUB 건축 수행지 활동과 F41 사업체 소재지 매출 사이에는 토목 누락, F42 혼입 가능성, 본사/현장 전이, 원·하도급 중복, 공사기간과 매출인식 차이가 남는다.
- 법정동 universe의 effective date가 제한돼 과거 경계에 current mapping을 적용할 때의 오귀속 크기를 알 수 없다.
- cross-proxy convergence가 나타나도 공통 API, 공통 면적, 공통 mapping 및 공통 수정과정 때문에 생긴 correlated error일 수 있다.
- 상위축 official series나 event list가 추가되더라도 정의 차이와 짧은 연도수가 크므로 숫자 threshold 기반 PASS보다 패턴·제한 공개가 우선이다.

## 치명적 위험

1. 73,008 row를 표본수로 삼아 매우 정밀한 p-value를 만드는 pseudo-replication.
2. 남·북 두 share cell을 독립 관측으로 세거나 합계 1을 evidence로 해석하는 compositional 오류.
3. 동일 BuildingHUB record의 허가·착공·사용승인을 독립 source 3개로 세는 source inflation.
4. 공통 spatial mapping 또는 공통 revision bias 때문에 생긴 agreement를 accuracy로 부르는 common-method bias.
5. current snapshot의 과거 날짜를 historical vintage로 오인하는 look-ahead/revision leakage.
6. 대형사업·lag·winsorization·source 조합을 Phase279 또는 placebo 결과에 맞춰 고르는 researcher degrees of freedom.
7. BuildingHUB에서 큰 관측을 골라 event list를 만든 뒤 같은 자료로 event success를 주장하는 circular validation.
8. 상위 시·도·전국 movement 일치를 남·북구 share 정확도로 하향 전이하는 ecological inference.
9. synthetic recovery 또는 회계 closure를 실제 포항 예측 성능으로 보고하는 category error.

## 추천 경로

우선 Route A의 **진단 전용 BuildingHUB battery**를 실행하되 V1, V2, V7의 제한된 permutation, V9와 S1~S4 sensitivity까지만 현재 실행 가능으로 표기한다. V3은 `within_source_method_convergence`, V5는 `internal_additivity_only`, V4/V6/V8은 독립 criterion 부재로 `NOT_EXECUTABLE` 또는 `pipeline_diagnostic_only`여야 한다. 이 상태만으로 shadow-use qualification이나 confidence A/B를 부여하지 않는다.

다음 실행 전 manifest에 analysis unit, source-family ID, 2015–2024 window, 날짜 우선순위, 5개 scenario, permutation seed와 9,999 상한, zero-denominator/epsilon rule, stop condition을 hash-lock한다. 결과는 metric별 numerator/denominator, common-year count, source-family count, event-family count를 항상 함께 출력한다. `agreement_score`와 `accuracy` 컬럼을 분리하고 accuracy row는 0으로 유지한다.

독립 공사 수행지 계약/기성 source와 독립 공식 event/상위축 series가 확보된 뒤에만 V3~V8을 증거 배터리로 재실행한다. 그때도 결과는 evidence quality와 uncertainty metadata이고 final cube는 그대로 둔다. 복수 지표가 불일치하면 평균을 만들지 말고 pairwise disagreement와 source-removal을 공개한다.

## 필요한 신규 데이터

- F41: 공사 수행지 기준 당해연도 계약·변경·기성·검수·준공 금액, 건축/토목, 민간/공공, 원/하도급, 연결키 및 각 release/revision vintage.
- construct/discriminant: 계약상대자 KSIC와 소재지(공개·합법적 집계 수준), F41/F42 공식 구분 series, 비건설 negative-control series.
- event: proxy를 보지 않고 작성할 수 있는 공식 대형 공동주택·산단·공공공사 event registry(위치, 발표/착공/준공일, 상태, expected direction 포함).
- higher aggregate: 정의·가격기준·reference period·release/revision이 있는 포항 건축활동/건설금액, 경북 건설 GVA, 전국 기성·수주 series.
- spatial: 연도별 법정동/일반구 geometry와 effective date, 수행지 geometry, 계약상대자 주소를 분리한 mapping 자료.
- vintage: 실제 당시 공개된 BuildingHUB snapshot 또는 변경·취소 이력과 as-of reconstruction을 허용하는 공식 semantics.
- F37을 검토할 경우 시설별 공식 처리구역 polygon 또는 공식 시설×구 service fraction과 유량·처리인구의 historical vintage. 시설주소는 대체 불가다.

## 즉시 중단 조건

- independent actual, Phase279 actual 또는 final cube를 source/lag/threshold/weight 선택에 사용하려는 경우.
- current snapshot을 historical as-of predictor로 부르거나 `crtnDay`를 검증되지 않은 revision cutoff로 쓰는 경우.
- source hard gate(공식 source, 공간귀속 규칙, reference period, raw 보존, target/proxy 구분) 중 하나가 실패한 경우.
- BuildingHUB 세 event를 independent proxies로 세거나 남·북 cell/row를 독립 표본으로 세는 경우.
- V1 completeness, V9 exact recovery 또는 protected-path check가 실패한 경우.
- 공식 독립 event/상위축 없이 V4/V6/V8 PASS를 선언하거나, 정상 mapping이 controls와 구별되지 않는 경우.
- scenario가 5개를 넘거나 결과를 보고 scenario/lag/permutation rule을 바꾸는 경우.
- proxy convergence, synthetic recovery, accounting equality를 MAE·accuracy improvement·독립검증으로 서술하는 경우.
- 독립 source가 계속 1개이고 spatial/vintage 한계를 해소하지 못하면 최대 3회 evidence loop를 기다리지 않고 `baseline_only_with_uncertainty_metadata`, `blocked_by_missing_historical_vintage` 또는 `data_collection_feasibility_only`를 검토한다.

## 참고문헌·공식자료

- OECD/JRC, *Handbook on Constructing Composite Indicators: Methodology and User Guide*, DOI: https://doi.org/10.1787/9789264043466-en — proxy 선택, 결측, sensitivity와 uncertainty의 투명한 보고.
- Campbell, D. T. & Fiske, D. W. (1959), “Convergent and discriminant validation by the multitrait-multimethod matrix,” DOI: https://doi.org/10.1037/h0046016 — convergence와 discriminant evidence 및 common-method 문제.
- Aitchison, J. (1982), “The Statistical Analysis of Compositional Data,” DOI: https://doi.org/10.1111/j.2517-6161.1982.tb01195.x — 2-part composition, log-ratio와 Aitchison distance.
- IMF, *Quarterly National Accounts Manual*, Chapter 6, DOI: https://doi.org/10.5089/9781475589870.069 — indicator movement, benchmarking 및 회계 제약과 accuracy의 분리.
- Eurostat, *Manual on regional accounts methods*, DOI: https://doi.org/10.2785/33649 — 지역활동 귀속과 top-down/bottom-up/pseudo-bottom-up 해석 한계.
- ISO 19157-1:2023, *Geographic information — Data quality — Part 1* — completeness, logical consistency, positional·temporal·thematic quality.
- 저장소 Phase287 BuildingHUB collection contract: `reports/phase287_buildinghub_complete_reingestion.md`, `data/processed/phase287_buildinghub/execution_manifest.json`, `data/processed/phase287_buildinghub_coverage_audit.csv` — 2026-08-11 current retrieval의 coverage와 고정 limitation. 이는 Phase288 결론 memo가 아니라 입력 계보 자료다.
