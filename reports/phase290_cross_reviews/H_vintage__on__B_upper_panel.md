# Phase 290 Round 1 — H vintage leakage guard on B upper-panel architect

## 교차검토 범위

- 검토 대상은 `reports/phase290_agent_memos/B_upper_panel_architect.md`와 본인의 `E_temporal_vintage.md`뿐이다. 다른 Phase 290 memo·registry·status는 열지 않았다.
- actual/prediction/performance를 읽거나 계산하지 않았고 코드·data·result를 수정하지 않았다.
- 질문은 B의 panel route gate가 `latest revised`, `current snapshot`, `available_from`, suppression, first release를 실제보다 강하게 말하는지 여부다.

## 총평

B의 핵심 판정은 타당하다. B는 current/latest 자료를 clean confirmation이나 historical as-of로 승격하지 않았고, suppression을 0 또는 residual로 복원하지 않으며, 같은 물리 source의 view를 독립 family로 세지 않는다. 특히 S-MMS와 metadata-only nominal GRDP를 즉시 실행하지 않고, 시도 quarterly GRDP를 `LATEST_VINTAGE_STRUCTURAL`로만 제한하며, `PSEUDO_REALTIME`에는 first-release/as-of byte 증명을 요구한 점은 H gate와 합치한다.

그러나 현재 B 문구에는 숫자실험 전에 고쳐야 할 네 가지 여지가 있다.

1. **header/schema-only 검사는 eligibility를 확정할 수 없다.** B의 “schema-closure dry run”은 header와 metadata만으로 `ELIGIBLE_DEVELOPMENT`를 낼 수 있게 읽힌다. header는 item/unit 후보와 symbol legend 존재 여부만 확인할 뿐, 실제 suppression 패턴, complete child universe, duplicate/revision overwrite, historical availability를 증명하지 않는다.
2. **retrieval, release, available-from, revision은 대체 불가능한 별도 시각이다.** B의 provenance 계약은 필드를 열거하지만, current retrieval date를 release date 또는 `available_from`으로 대체하지 못한다는 machine gate가 충분히 명시되지 않았다.
3. **“route-local failure 비전파”는 dependency-aware여야 한다.** S-MMS 실패가 독립 temporal route를 막을 이유는 없지만, 실패한 axis/panel을 입력으로 쓰는 `J_IT`, `J_ST`, 3축 descendant는 반드시 함께 차단되어야 한다.
4. **visible child sum은 suppression closure가 아니다.** published child 가운데 보이는 값만 더한 parent는 full-universe parent가 아니라 조건부 subcomposition이다. fixed stable subset을 target value를 보기 전에 정하거나, 공식적으로 발행된 coarser aggregate로 올리지 못하면 allocation-only accuracy조차 과장할 수 있다.

따라서 B의 `LIMITED` 결론은 유지하되, 현재 어떤 panel도 numeric route `GO`로 바꾸면 안 된다.

## panel별 반박과 route gate 수정

| Panel / route | B의 적절한 제한 | 남은 과장 위험 | 숫자실험 전 필수 수정 |
|---|---|---|---|
| `S_KOSIS_MMS_KSIC10_2020_2022` | exact-source, parent, suppression, boundary, KSIC 미확정으로 `NO-GO now` | 저장소의 연도별 provider ZIP이 “과거 연도 파일”이라는 사실을 “그 당시 first-release archive”로 오인할 수 있다. 현재 내려받은 historical-period file은 current/revised extract일 수 있다. | 각 연도·release의 공식 게시 timestamp, revision status, immutable provider bytes/hash, observation별 `available_from`을 연결한다. historical-period와 historical-vintage를 분리한다. 이 증명 전에는 `LATEST_VINTAGE_STRUCTURAL`도 schema-only preregistration을 넘지 못한다. |
| `S_KOSIS_PROVINCIAL_SIGUNGU_NOMINAL_GRDP_2020_2022` | raw actual 미수집으로 `NO-GO` | metadata의 작성연도·기준연도를 release/vintage로 오인할 수 있다. | raw capture 이후에도 release/revision ledger와 source-specific suppression legend를 별도 확보한다. metadata timestamp는 observation availability가 아니다. |
| `J_SI_SIGUNGU_REAL_GRVA_2019_2023` | current revised, activity별 allocation-only, 산업 합 금지 | current file의 reference year를 historical availability로 오인하거나, 관측 child 합을 official parent로 해석할 위험이 있다. | 모든 row를 `LATEST_REVISED_OUTCOME`, `available_at_origin=UNKNOWN/FALSE`로 고정한다. official same-concept parent가 없으면 `VISIBLE_SUBCOMPOSITION_ONLY`를 추가하고 full-universe·end-to-end claim을 차단한다. 동일 activity의 시간/지역 합 operator도 공식 price/chain rule로 확인한다. |
| `S_POHANG_EMD_BUSINESS_EMPLOYMENT_2023` | own-variable diagnostic, current snapshot | 한 해의 current snapshot은 forward/as-of outer block이 없는데 “transfer”라는 말이 미래 일반화를 암시할 수 있다. suppression-free complete-case가 outcome-dependent selection일 수도 있다. | `CURRENT_SNAPSHOT_RETROSPECTIVE`, single-release diagnostic으로 라벨링한다. stable child universe와 suppression rule은 target value와 무관한 source metadata로 고정한다. pseudo-real-time·temporal transfer 문구를 금지한다. |
| `S_POHANG_GENERAL_GU_SALES_2024` | 2-child, prior-exposed, locked diagnostic | 2-child exact closure와 current snapshot이 operator robustness로 과대해석될 수 있다. | `CURRENT_SNAPSHOT_RETROSPECTIVE`, two-child sensitivity check로만 둔다. release date와 `available_from`을 증명하지 못하면 cutoff-based test를 만들지 않는다. suppression된 한 child를 parent residual로 복원하지 않는다. |
| Phase44 2015 census | frozen baseline parity | 오래된 reference year가 archive vintage를 뜻하지 않으며 single release는 outer-time evidence가 아니다. | reference period, source publication date, retrieval date를 분리하고 parity-only를 machine-readable claim으로 고정한다. |
| `I_POHANG_MMS_VALUE_ADDED_2020_2024` | current revised, official parent 없음, conditional allocation-only | 16개 complete-case universe가 과거 target/suppression을 보고 선택됐다면 selection leakage다. visible child sum은 suppressed mass를 제거한 조건부 분포일 뿐이다. | candidate/target value를 열기 전에 공식 KSIC rule로 stable coarsening을 고정한다. 한 cell이라도 unresolved suppression이면 해당 official aggregate block 전체를 제외하거나 공식 coarser aggregate를 쓴다. “complete visible”과 “complete official universe”를 별도 gate로 둔다. |
| `T_MODS_SIDO_QUARTERLY_REAL_GRDP_2015_2025` | single latest workbook, `LATEST_VINTAGE_STRUCTURAL`, as-of 금지 | latest-revised target와 fold-origin 당시 이용 불가능한 current feature가 함께 들어갈 수 있다. 같은 workbook의 target-derived indicator는 fold 차단만으로 누출이 사라지지 않는다. | target-vintage와 feature-vintage를 독립 필드로 둔다. 모든 feature는 exact snapshot hash와 `available_from <= cutoff`를 통과하거나 전체 실험을 `LATEST_SNAPSHOT_STRUCTURAL`로 격리한다. contemporaneous/future child-derived feature는 전 fold에서 금지한다. first-release outcome archive 없이는 revision 또는 real-time claim을 금지한다. |
| `J_IT` | temporal panel과 같은 물리 source, axes 통과 뒤 제한 | 같은 source의 두 view가 두 축을 통과했다는 이유로 독립 재현처럼 보일 수 있다. | `physical_source_family_id`로 한 family만 센다. I 또는 T upstream gate가 하나라도 실패하면 J_IT에 차단을 전파한다. joint reconciliation gain은 base raw axis gain과 분리한다. |
| Phase287/288, `J_ST`, 3축 | actual로 `NO-GO` | current snapshot proxy의 coverage를 historical feature availability 또는 actual outcome으로 바꿀 위험 | `OUTCOME_NONE`, `CURRENT_SNAPSHOT_PROXY`, `available_from` 미증명 상태를 유지하고 actual/performance route 생성 자체를 verifier가 거부한다. |

## 숫자실험 전 필수 수정

### 1. 2단계가 아니라 3단계 gate로 분리

1. `DISCOVERY_ONLY`: header·metadata·파일 존재·hash만 확인한다. 이 단계에서는 `ELIGIBLE_*`를 발급하지 않는다.
2. `STRUCTURAL_CLOSURE`: item/unit/construct, official parent 또는 사전고정 subcomposition, child universe, suppression legend와 실제 unresolved-cell count, boundary/KSIC mapping, aggregation operator를 확인한다.
3. `VINTAGE_VALIDATION_CLOSURE`: source release bytes, release timestamp, revision identity, `available_from`, prediction cutoff, target/feature snapshot을 확인한다.

`ELIGIBLE_DEVELOPMENT`는 2와 해당 mode에 필요한 3을 모두 통과한 뒤에만 발급한다. current/latest structural mode도 각 row가 어느 current release에서 왔는지는 알아야 하며, pseudo-real-time은 origin별 bytes까지 필요하다.

### 2. non-substitution timestamp 계약

각 source/row에 다음을 별도 필드로 강제한다.

- `reference_period`
- `official_release_timestamp`
- `first_available_timestamp`
- `revision_timestamp`
- `retrieval_timestamp`
- `snapshot_sha256`
- `vintage_class`: `FIRST_RELEASE_ARCHIVE`, `HISTORICAL_AS_OF`, `LATEST_REVISED_SINGLE_VINTAGE`, `CURRENT_SNAPSHOT_RETROSPECTIVE`, `UNKNOWN`
- `availability_evidence`: official release page/archive manifest/provider receipt 등

`retrieval_timestamp`, 파일 mtime, reference year, table update year, companion source의 release date는 `official_release_timestamp`나 `first_available_timestamp`의 fallback이 될 수 없다. 값이 없으면 빈칸 대신 `UNKNOWN_BLOCKING`으로 남긴다.

### 3. suppression/universe 계약 강화

- source symbol map과 observation별 raw token을 보존한다. `0`, blank, `X`, 비공개, 없음, 해당없음을 분리한다.
- complete-case subset은 target 값을 보기 전의 공식 universe/mapping rule로만 정한다. 과거 metric이나 실제 suppression pattern을 보고 고르지 않는다.
- `visible_child_sum`에는 `VISIBLE_SUBCOMPOSITION_ONLY`를 부여한다. full official universe closure와 같은 뜻으로 쓰지 않는다.
- complementary suppression을 parent residual로 복구하지 않는다. 공식 coarser aggregate가 없으면 block을 제외한다.
- fold별로 suppression mask가 달라지면 동일 universe 비교를 중단하거나 모든 fold에 공통인 사전고정 stable block으로 coarsen한다.

### 4. dependency graph와 claim matrix

- 각 joint route가 소비하는 upstream panel/axis gate를 machine-readable DAG로 만든다.
- 독립 route 실패는 다른 독립 route로 전파하지 않되, 모든 descendant joint에는 전파한다.
- 각 결과 행에 `target_vintage_class`, `feature_vintage_class`, `exposure_class`, `validation_mode`, `allowed_claim`, `forbidden_claim`을 저장한다.
- `LATEST_REVISED_OUTCOME + HISTORICAL_AS_OF_FEATURES`도 전체 결과를 real-time outcome으로 만들지 않는다. 허용 명칭은 “as-of-feature / latest-revised-outcome retrospective evaluation”이다.

## 필수 반증시험

아래 시험은 결과를 보고 추가하지 말고 Sol Lock에 미리 등록한다. 본 교차검토에서는 실행하지 않는다.

1. **snapshot cutoff test**: 각 outer origin에서 선택된 모든 target/feature snapshot에 대해 `first_available_timestamp <= cutoff`를 assert하고, 위반 row count가 0이 아니면 pseudo-real-time route를 중단한다.
2. **latest leakage contrast**: 올바른 as-of selector와 의도적 latest-snapshot selector를 병렬 negative control로 둔다. latest path는 후보가 아니며, 동일 hash가 나오면 archive가 실질적으로 single vintage인지 조사한다.
3. **date-shift placebo**: feature availability를 `+1 year` 또는 미래 release로 이동한 경로가 정상 경로보다 좋아지는지 확인한다. 통과하면 publication gating 또는 feature lineage를 중단한다.
4. **target-derived feature test**: target/child workbook hash와 feature provenance hash의 ancestor graph를 비교한다. 동일 release의 child actual 또는 future revision에서 파생된 feature가 있으면 fold와 무관하게 차단한다.
5. **first-vs-latest revision test**: 진짜 initial-release archive가 생긴 subset에서 first-release와 latest-revised target score를 별도 표로 산출한다. 차이가 있으면 최신치 결과를 real-time 결과로 대표하지 않는다.
6. **suppression-mask perturbation**: suppression/unknown cell을 0으로 바꾸는 잘못된 control, block exclusion, official coarsening을 비교해 route가 disclosure mask를 학습하는지 확인한다. 잘못된 0-imputation은 후보가 아니라 탐지용 negative control이다.
7. **universe closure test**: official child key 목록과 관측 key 목록을 fold별로 대조한다. 누락·중복·unexpected key가 하나라도 있으면 full-universe flag를 거부한다.
8. **stable-subset provenance test**: stable subset을 생성한 rule/hash가 target/metric 접근 이전에 잠겼는지 확인한다. 과거 complete-case/metric에서 유도됐으면 재선택으로 판정한다.
9. **physical-source duplication test**: 파생 panel들의 raw ancestor hash를 추적해 같은 workbook이면 family count를 1로 강제한다.
10. **dependency propagation test**: upstream I/T/S gate를 의도적으로 하나씩 fail시켜 모든 descendant joint가 `BLOCKED_UPSTREAM_*`가 되는지 확인한다.
11. **fold-local lineage test**: imputation, scale, mapping, feature selection, rho/penalty의 fit rows가 inner/outer train 밖을 참조하지 않는지 hash로 검증한다.
12. **identity/alias test**: raw prediction hash가 같은 candidate label은 metric 전에 병합한다. 이는 B의 panel count와 별도로 operator label inflation을 막는다.

## 중단 기준

다음 중 하나면 해당 numeric route를 중단한다.

- discovery/header-only 단계가 structural 또는 vintage eligibility를 발급한다.
- `official_release_timestamp`, `first_available_timestamp`, snapshot bytes/hash 중 mode에 필요한 하나를 retrieval/reference metadata로 대체한다.
- `PSEUDO_REALTIME`인데 target 또는 feature 어느 한쪽이라도 cutoff 당시 bytes를 증명하지 못한다.
- current/latest-revised result에 clean, confirmation, first-release, pseudo-real-time, forecast-accuracy claim이 붙는다.
- suppression token/other/unclassified를 0 또는 parent residual로 복구한다.
- stable child subset이 target/suppression pattern/metric을 본 뒤 선택된다.
- same-concept official parent도 fixed complete subcomposition도 없다.
- same physical source view를 둘 이상의 independent transfer family로 센다.
- upstream 실패가 dependent joint에 전파되지 않는다.
- target-derived contemporaneous/future feature가 남는다.
- outer/inner fold-local preprocessing 및 candidate identity hash를 재현할 수 없다.
- 반증시험 중 cutoff, date shift, source duplication, dependency, identity gate가 실패한다.

## 최종 GO / LIMITED / NO-GO

- **GO:** 없음. B가 제안한 panel 중 현재 상태로 숫자실험을 즉시 승인할 route는 없다.
- **LIMITED:** B 메모를 위 필수 수정대로 고쳐 `DISCOVERY_ONLY -> STRUCTURAL_CLOSURE -> VINTAGE_VALIDATION_CLOSURE` 계약과 verifier를 작성하는 작업. latest/current 자료는 closure 후에도 retrospective structural 또는 locked diagnostic claim만 허용한다. Phase 272처럼 별도 검증된 as-of feature source를 쓰더라도 target vintage class를 별도로 표시해야 한다.
- **NO-GO:** header-only eligibility, provider historical-period ZIP을 first-release archive로 간주, current snapshot을 `available_at_origin`으로 간주, visible child sum을 full-universe parent로 간주, suppression residual 복원, latest-revised/current 결과의 clean/real-time/forecast claim, upstream-failed joint route, initial-release archive 없는 revision claim.

**Round 1 판정: `LIMITED — B의 방향은 유지하되 위 네 가지 필수 수정과 반증시험을 Sol Lock에 넣기 전에는 numeric GO 없음`.**
