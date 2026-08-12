# 상대 제안 요약

검토 대상은 `additivity_accounting.md`와 `industry_schema_resolver.md` 두 memo뿐이다. Target actual, numeric model, prediction, metric은 열거나 계산하지 않았다.

Additivity auditor는 current-price monetary level을 additive 후보로, chain-linked volume/index/unknown unit을 fail-closed로 분류한다. Industry fallback은 I1→I3→I2를 권고하고, I1은 local KOSIS T03/A3의 `U10 총부가가치(기초가격)+16 broad activities`, I3는 official coarsening, I2는 blank unit·missing C parent·X 때문에 마지막으로 둔다. Explicit official parent를 우선하고 complete child sum만 `derived_complete_parent / EXPOST_ALLOCATION_ONLY`로 허용하며 raw/reconciled를 분리한다.

Industry schema 관점에서 회계 원칙은 지지한다. 다만 I1→I3→I2는 **현 schema의 triage 순서**로만 조건부 승인할 수 있다. Goal의 canonical I1→I2→I3를 영구 변경하거나 numeric 결과를 본 뒤 순서를 바꾸는 것은 별도 Sol amendment 없이는 불가하다. 최종 판정은 **I1 metadata candidate conditional, I2/I3 current numeric veto**다.

## supported

| 제안 | 판정 | 산업 schema 관점의 이유 |
|---|---|---|
| Current-price/chain-volume 분리 | `SUPPORTED` | 동일 current-price 화폐 level은 additive parent-child의 필요조건이고 chain-linked component sum은 parent 구성에 쓸 수 없다. |
| Unknown unit fail-closed | `SUPPORTED` | Item/unit/price basis가 generic·blank이면 `UNKNOWN_UNIT_FAIL`로 막아야 한다. 명칭 “부가가치”만으로 가산 단위를 추정할 수 없다. |
| I1 우선 | `SUPPORTED` | National-accounts GVA broad activities는 MMS survey VA보다 parent/child construct와 current-price item이 명확할 가능성이 높다. |
| MMS current veto | `SUPPORTED` | T06 table-level unit blank, `MISSING_EXPLICIT_C_T06`, X, other/universe 미폐쇄는 현 I2를 실행하지 않기에 각각 충분한 blocker다. |
| Explicit parent 우선 | `SUPPORTED` | Same table/item/unit/region/year/population의 observed official total GVA를 우선하는 것이 derived parent보다 강한 회계 근거다. |
| Derived parent 제한 | `SUPPORTED` | Complete additive official children에만 허용하고 `EXPOST_ALLOCATION_ONLY`로 제한한 계약은 parent forecast·end-to-end claim을 막는다. |
| Closure/accuracy 분리 | `SUPPORTED` | Reconciliation closure가 predictive accuracy가 아니며 raw non-worse를 별도로 요구한 원칙이 맞다. |
| Legacy source 배제 | `SUPPORTED` | 과거 nominal tracker와 chain-real raw를 official current-price industry actual로 재사용하지 않은 판단이 맞다. |

## conditionally_supported

| 제안 | 판정 | 조건 |
|---|---|---|
| I1 local panel 후보 | `CONDITIONALLY_SUPPORTED` | 대구 T03, 경북 A3 등 metadata에 current-price/백만원/U10+16이 있다. 그러나 각 region-year에서 U10 parent와 16 children이 observed이고 동일 universe라는 raw status·closure 증거가 필요하다. |
| `U10 총부가가치(기초가격)` explicit parent | `CONDITIONALLY_SUPPORTED` | Metadata의 parent code/name은 expected parent 후보일 뿐이다. Raw parent row, product taxes exclusion, extra-regio/본사 귀속, other/unclassified 포함관계가 닫혀야 explicit observed parent다. |
| I1→I3→I2 | `CONDITIONALLY_SUPPORTED` | 현 MMS I2가 즉시 hard fail이므로 schema investigation resource를 I3에 먼저 쓰는 triage로는 타당하다. Canonical route priority 변경은 value access 전 Sol amendment와 route-order hash가 있어야 한다. |
| I3 official aggregate | `CONDITIONALLY_SUPPORTED` | Provider-published broad value 또는 suppression 0인 모든 fine values+lossless official mapping일 때만 current-price aggregate로 쓸 수 있다. Mapping만으로 hidden value를 만들 수 없다. |
| Previous-year-price 횡단면 | `CONDITIONALLY_SUPPORTED` | 동일 기준가격 연도의 동일 table 횡단면 closure 진단에만 제한할 수 있다. Phase291 primary long-panel I route나 서로 다른 기준연도 합에는 쓰지 않는다. |
| Raw/reconciled 저장 | `CONDITIONALLY_SUPPORTED` | Operator-internal simplex normalization은 raw 정의에 포함하고, 그 뒤 사전 고정한 external hierarchy map만 reconciled로 부를 때 타당하다. |
| Parent×share raw level | `CONDITIONALLY_SUPPORTED` | Parent가 explicit/allowed derived actual인 ex-post allocation에서만 가능하다. 이를 parent forecast 또는 independently predicted end-to-end level로 표현하지 않는다. |

## unsupported

1. **Current-price label만으로 additivity blocker가 해소됐다는 해석은 unsupported다.** Price basis는 필요조건일 뿐 parent/child population, status, universe, revision, other, boundary와 actual closure를 보장하지 않는다.
2. **I1→I3→I2를 Goal의 새 영구 우선순위로 쓰는 것은 unsupported다.** 현 evidence에서 I2를 immediate fail하고 I3를 조사하는 것은 가능하지만, canonical I1→I2→I3를 바꾸려면 Sol의 value-blind amendment가 필요하다.
3. **I3의 “official coarsening과 unit 확보”만으로는 부족하다.** Broad numeric value가 provider-published인지, 아니면 all-observed fine values에서 파생됐는지 provenance를 분리해야 한다. Fine X가 있으면 official crosswalk만으로 합산할 수 없다.
4. **MMS의 29 L2 metadata는 C parent universe가 아니다.** I2에는 exact `C/T06` parent-specific children, B mining 포함/제외, KSIC bridge와 other가 필요하다. Unit을 해결해도 parent/universe/suppression blocker는 남는다.
5. **Generic simplex projection/비례 정규화를 reconciled 방법으로 열어 두는 것은 unsupported다.** C1 같은 softmax raw는 이미 합 1이다. 어떤 projection을 쓸지 결과 후 선택하면 rescue이며 baseline/candidate에 다른 map을 적용할 위험이 있다.
6. **Metadata상 province parent+children 존재를 industry U10 parent의 observed closure로 전이할 수 없다.** Geography parent-child와 activity parent-child는 같은 workbook 안에서도 별도 block과 expected-set hash가 필요하다.
7. **`raw_child_level=official_parent×raw_share`가 raw share의 독립적 predictive gain을 보장하지 않는다.** Parent actual을 곱한 level은 ex-post allocation output이며 raw share metric·parent provenance를 별도로 보고해야 한다.

## veto

다음은 즉시 industry route veto다.

- Chain-linked/real/index/unknown unit component를 current-price parent 또는 child와 합친다.
- Metadata name만으로 U10 또는 C/T06을 explicit observed parent로 승인한다.
- Incomplete children, X, dash, blank, unknown other를 0·residual·비례배분으로 닫아 derived parent를 만든다.
- MMS blank unit을 registry 관행이나 다른 table 단위로 추정하고 numeric I2를 실행한다.
- Regional-accounts GVA와 MMS survey VA를 같은 parent-child composition에 혼합한다.
- Official mapping만으로 suppressed fine cells의 broad value를 자체 생성하거나 adaptive group으로 X를 숨긴다.
- Numeric 결과를 본 뒤 I1/I2/I3 순서, table, coarsening, support, reconciliation map을 바꾼다.
- Raw C1/simplex output이 이미 coherent한데 후처리 projection 변화분을 predictive improvement로 센다.
- Reconciled만 개선되거나 raw가 악화됐는데 candidate를 승격한다.
- Derived parent allocation을 official parent forecast, end-to-end accuracy, independent actual 또는 5% 달성 근거로 표현한다.

## 필수 수정

1. Route registry에 `canonical_goal_order=I1>I2>I3`와 `schema_triage_order=I1>I3>I2`를 분리하고, 후자는 `I2_CURRENT_HARD_FAIL` 근거와 Sol amendment hash가 있을 때만 사용한다.
2. I1 block key를 `(source, table, item, unit, price_basis, region, year, U10_parent, activity_universe_version)`로 고정하고 expected/observed child-set hash, raw parent status, suppression, other, duplicate를 기록한다.
3. I1 valuation fields에 `basic_vs_market_price`, `product_taxes`, `extra_regio`, `head_office_attribution`, `population_scope`, `revision`, `rounding_tolerance`를 추가한다. 하나라도 unknown이면 numeric block FAIL이다.
4. I3 provenance를 `PROVIDER_PUBLISHED_BROAD_VALUE`와 `DERIVED_ALL_FINE_OBSERVED`로 분리한다. 후자는 fine suppression/missing 0, official lossless mapping, same unit/revision을 모두 요구한다.
5. I2는 official item-level T06 unit, explicit C parent, parent-specific C child set, KSIC 10→11 bridge, X/other 0, 3/30/5가 모두 새 source lock에서 닫힐 때만 `UNKNOWN_UNIT_FAIL` 재심사를 허용한다.
6. Parent provenance를 `EXPLICIT_OFFICIAL_PARENT`와 `DERIVED_COMPLETE_PARENT`로 분리하고 prediction row마다 claim label을 저장한다. Derived mode는 언제나 `EXPOST_ALLOCATION_ONLY`다.
7. Raw를 `operator-produced share + ex-post allocated level`, reconciled를 `fixed external hierarchy map after raw`로 정의한다. Operator-internal softmax/normalization은 raw이며 reconciliation으로 세지 않는다.
8. Baseline/candidate에 동일 reconciliation map·support·parent를 적용하고 raw/reconciled prediction hash와 metric을 각각 저장한다. Parent-only projection이 coherent raw를 tolerance 밖에서 바꾸면 implementation fail이다.

## 최종 판정

**`APPROVE_WITH_REQUIRED_ACCOUNTING_AMENDMENT / CURRENT_INDUSTRY_NUMERIC_VETO`**.

Additivity memo의 current-price 분류, MMS unknown-unit veto, explicit-parent 우선, derived-parent claim ceiling, raw non-worse 원칙은 승인할 수 있다. Local T03/A3와 U10+16 metadata는 I1을 가장 유력한 industry schema scout로 만든다.

그러나 I1은 아직 metadata candidate이며 raw parent/complete activity/valuation/closure/coverage가 닫히지 않았다. I3는 broad value provenance가 없고, I2는 unit·C parent·suppression·exact universe가 모두 막혀 있다. I1→I3→I2는 현 schema triage로만 허용하고 Goal route order를 변경하는 Sol amendment 전에는 numeric lock에 사용할 수 없다. 위 수정 전에는 모든 I route의 numeric gate를 닫아 둔다.
