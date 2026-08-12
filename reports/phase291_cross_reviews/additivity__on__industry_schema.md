# 상대 제안 요약

검토 대상은 `industry_schema_resolver.md`와 `additivity_accounting.md` 두 memo뿐이다. Target actual, numeric model, prediction, metric은 열거나 계산하지 않았다.

Industry resolver는 I1 current-price regional GVA broad activities를 가장 유력한 metadata scout로, I2 MMS를 missing `C/T06` parent와 X 때문에 blocked로, I3 official coarsening을 계약 부재로 blocked로 판정한다. Explicit official parent 또는 complete additive child sum만 허용하고 derived mode를 `EXPOST_ALLOCATION_ONLY`로 제한한다.

Accounting 관점에서 큰 결론과 current numeric NO-GO는 맞다. 그러나 local current-price metadata가 이미 존재한다는 근거, MMS unit authority, I3 broad value provenance, explicit/derived parent의 서로 다른 closure 의미, raw/reconciled 저장 계약이 보완돼야 한다.

## supported

| 상대 판단 | 판정 | 회계 근거 |
|---|---|---|
| I1 current-price GVA 우선 | `SUPPORTED` | Basic-price current GVA와 official broad activities는 동일 national-accounts construct의 additive allocation 후보이며 chain-volume보다 적합하다. |
| Chain-real source 배제 | `SUPPORTED` | `annual_grva_real`·expanded real 계열을 current-price parent로 재사용하지 않은 판단이 맞다. |
| I2 current block | `SUPPORTED` | Missing C/T06 parent와 X만으로도 current numeric I2를 막을 수 있다. Unit과 construct blocker를 더하면 판정은 더 강해진다. |
| MMS/GVA construct 분리 | `SUPPORTED` | 10인 이상 MMS survey VA와 regional-accounts GVA는 같은 명칭이어도 estimand가 다르므로 parent와 child로 혼합할 수 없다. |
| Explicit parent 우선 | `SUPPORTED` | Same item/unit/region/year/population의 official parent가 complete children sum보다 더 직접적인 accounting authority다. |
| Derived parent ceiling | `SUPPORTED` | Complete additive children에만 허용하고 parent forecast/end-to-end claim을 금지한 것이 맞다. |
| I3 adaptive coarsening 금지 | `SUPPORTED` | Value/suppression pattern을 본 broad grouping은 additivity schema를 결과에 맞춰 바꾸므로 금지해야 한다. |
| 3/30/5 coverage 비승격 | `SUPPORTED` | Potential child/key support를 accounting-eligible block count로 바꾸지 않은 판단이 맞다. |

## conditionally_supported

| 상대 판단 | 판정 | 조건 |
|---|---|---|
| I1 local availability | `CONDITIONALLY_SUPPORTED` | “닫힌 panel 없음”은 맞지만 “metadata acquisition only”는 너무 약하다. 대구 T03, 경북 A3 등 local current-price metadata 후보는 이미 있다. 상태를 `LOCAL_METADATA_PRESENT / RAW_CLOSURE_MISSING`으로 바꿔야 한다. |
| U10 explicit parent | `CONDITIONALLY_SUPPORTED` | `총부가가치(기초가격)` code/name과 16 activity metadata는 expected parent/universe 후보다. Raw observed parent, product taxes, extra-regio, other, population, rounding closure가 닫혀야 explicit official parent로 승인한다. |
| I1 동일 table | `CONDITIONALLY_SUPPORTED` | Parent·children이 같은 table/item/unit이면 construct risk가 줄지만 지방정부별 작성·revision·attribution 이질성은 table-specific contract로 닫아야 한다. |
| I3 official aggregate | `CONDITIONALLY_SUPPORTED` | Provider-published broad current-price value 또는 all-observed fine current-price values+official lossless mapping일 때만 허용한다. Official mapping만 있고 fine X가 있으면 값을 만들 수 없다. |
| KSIC stable subset | `CONDITIONALLY_SUPPORTED` | L2 identity는 key continuity receipt로 쓸 수 있지만 current-price unit, additive closure, parent universe 또는 finer-level concordance를 증명하지 않는다. |
| Original I1→I2→I3 order | `CONDITIONALLY_SUPPORTED` | Goal canonical 순서를 보존한다는 점은 맞다. 다만 현 I2는 unit/parent/X hard fail이므로 schema research triage를 I1→I3→I2로 바꾸려면 value-blind Sol amendment를 먼저 남겨야 한다. |

## unsupported

1. **I1 current-price source가 사실상 미획득이라는 인상은 unsupported다.** Local metadata audit에는 포항을 포함한 경북 A3, 대구 T03 및 다수 시도 current-price/명목 item, 백만원, U10+16 broad activities가 있다. 부족한 것은 source discovery가 아니라 raw status·complete block·closure다.
2. **MMS unit을 `million_KRW`로 확정한 표현은 unsupported다.** Phase290 registry 선언과 달리 additivity audit이 확인한 `DT_1FS1101` table-level T06 unit은 blank다. Item-specific official unit/codebook 또는 raw header로 해소하기 전에는 `UNKNOWN_UNIT_FAIL`이다.
3. **I2 blocker를 parent+suppression만으로 요약하면 accounting blocker가 누락된다.** Unit, 10인 이상 survey population, national-accounts GVA와 다른 VA definition, exact C-child universe도 동시에 닫혀야 한다.
4. **Derived parent closure를 independent validation처럼 사용할 수 없다.** `parent=sum(children)`으로 parent를 만들면 같은 children에 대한 closure는 정의상 성립한다. 이는 complete-set/accounting construction receipt일 뿐 official parent accuracy나 forecast evidence가 아니다.
5. **I3의 “official broad mapping/aggregate”가 하나의 mode로 뭉쳐 있다.** Provider-published broad value와 fine observed values의 derived sum은 provenance·suppression·claim ceiling이 다르므로 분리해야 한다.
6. **Raw/reconciled 계약이 충분히 구체적이지 않다.** Industry memo는 closure와 EXPOST label은 말하지만 raw share, parent-multiplied level, operator-internal normalization, external hierarchy reconciliation, 각각의 hash/metric을 정의하지 않는다.
7. **Current-price면 자동 additive라는 해석은 unsupported다.** Price basis는 필요조건이며 same item/unit/population/revision, complete official universe, status, other/extra-regio와 rounding tolerance가 별도로 필요하다.

## veto

다음은 회계 관점의 즉시 veto다.

- T03/A3/U10 metadata name만으로 raw observed parent와 16-child closure를 승인한다.
- Chain-linked/real/index/previous-year-price long series를 current-price I parent 또는 child와 합친다.
- Blank MMS T06 unit을 다른 table·과거 registry·통상 관행에서 추정해 numeric I2를 실행한다.
- X/dash/blank/unknown-other가 있는 children을 0·residual·비례배분으로 채워 derived parent를 만든다.
- MMS survey VA를 regional-accounts GVA total 또는 broad activity와 한 accounting cube에서 혼합한다.
- Official crosswalk만으로 suppressed fine cells를 포함한 broad value를 자체 계산한다.
- Derived complete parent를 official independent actual, parent forecast, end-to-end level accuracy 또는 5% claim 근거로 사용한다.
- Softmax/simplex operator 내부 normalization을 reconciliation improvement로 세거나 reconciled-only gain으로 candidate를 승격한다.
- Baseline과 candidate에 다른 parent/support/reconciliation map을 적용한다.
- Numeric 결과를 본 뒤 I1/I2/I3 순서, table, support, coarsening 또는 closure tolerance를 변경한다.

## 필수 수정

1. I1 상태를 `LOCAL_CURRENT_PRICE_METADATA_PRESENT / NUMERIC_NOT_ELIGIBLE`로 수정하고 exact candidate table/item metadata를 registry에 기록한다. Source discovery와 raw closure를 분리한다.
2. Additivity enum을 각 source/item에 강제한다: `CURRENT_PRICE_ADDITIVE_CANDIDATE`, `PREVIOUS_YEAR_PRICE_LIMITED`, `CHAIN_LINKED_NONADDITIVE`, `INDEX_NONADDITIVE`, `UNKNOWN_UNIT_FAIL`.
3. I1 block key에 `table_id,item_id,unit_code,price_basis,valuation_basis,region,year,U10,activity_universe_version,population_scope,revision`을 포함하고 expected/observed child hashes, suppression, other, extra-regio, duplicate를 저장한다.
4. I2 unit을 unknown으로 되돌리고 official item-level unit receipt가 생길 때까지 fail-closed한다. Unit 이후에도 C parent, exact C children, KSIC bridge, X/other 0, survey population, 3/30/5를 모두 독립 gate로 유지한다.
5. Parent provenance를 `EXPLICIT_OFFICIAL_PARENT`와 `DERIVED_COMPLETE_PARENT`로 분리한다. Explicit mode는 observed parent-to-child closure를, derived mode는 complete-set construction identity를 기록하며 후자는 항상 `EXPOST_ALLOCATION_ONLY`다.
6. I3를 `PROVIDER_PUBLISHED_BROAD_VALUE`와 `DERIVED_ALL_FINE_OBSERVED` 두 mode로 나눈다. 후자는 fine suppression/missing 0, official lossless mapping, same unit/revision을 요구한다.
7. Raw accounting을 `raw_share`와 `raw_level=authorized_parent×raw_share`로 저장한다. Operator-internal softmax/normalization은 raw의 일부이며 별도 reconciliation이 아니다.
8. Reconciled는 raw 이후 사전 고정 external hierarchy map으로만 정의하고 baseline/candidate에 동일 적용한다. Raw/reconciled prediction hash·metric·closure를 각각 저장하고 reconciled-only improvement를 veto한다.
9. I1→I3→I2 schema triage를 원하면 Goal canonical order와 별도 필드·Sol amendment hash로 기록한다. Current I2 hard fail을 이유로 하되 result-based route switching을 금지한다.

## 최종 판정

**`APPROVE_WITH_ACCOUNTING_CORRECTIONS / CURRENT_NUMERIC_NO_GO`**.

Industry resolver의 I1 우선, I2/I3 current block, explicit parent 우선, derived parent ceiling은 회계 원칙과 일치한다. 그러나 I1 local metadata는 이미 존재하므로 문제를 acquisition이 아니라 raw complete-status/closure로 정확히 바꿔야 한다. MMS는 unit을 unknown으로 되돌려야 하며 parent·X 외 construct와 population blocker도 명시해야 한다.

수정 후에도 I1은 current-price **candidate**일 뿐 numeric PASS가 아니다. I3 broad value provenance와 I2 unit/C universe가 닫히지 않았으므로 모든 industry numeric gate를 유지한다. Schema triage I1→I3→I2는 value-blind Sol amendment가 있을 때만 허용한다.
