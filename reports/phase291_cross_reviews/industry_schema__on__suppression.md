# 상대 제안 요약

검토 대상은 `suppression_universe_auditor.md`와 `industry_schema_resolver.md` 두 memo뿐이다. target actual, numeric model, prediction, metric은 열거나 계산하지 않았다.

Suppression auditor는 local current-price GRVA metadata의 explicit parent/child 선언을 출발점으로 삼되, raw symbol/status와 expected/observed child set이 완전히 닫히기 전에는 numeric route를 열지 않는다. `X`, dash, ellipsis, blank, unknown other를 0 또는 residual로 복원하지 않고, official aggregate 또는 lossless official concordance만 coarsening에 허용한다. MMS는 missing `C/T06` parent와 `X` 때문에 현재 veto한다.

Industry schema 관점의 결론은 **gate 방향은 충분히 보수적이지만 parent-specific industry universe·KSIC bridge·coarsening value provenance·outer semantics가 더 필요하다**는 것이다. I1은 status-only conditional, 현 I2/I3 numeric은 veto다.

## supported

| 제안 | 판정 | 산업 route 관점의 이유 |
|---|---|---|
| symbol semantics 분리 | `SUPPORTED` | `-`=자료없음, `...`=미상, `X/x`=비밀보호, blank=unknown을 numeric zero와 분리한 계약은 I route의 완전 composition에 필수다. |
| residual recovery 금지 | `SUPPORTED` | official parent에서 visible children을 빼 suppressed/missing child를 만드는 행위는 confidentiality와 parent-child observability를 동시에 위반한다. |
| complete block 100% | `SUPPORTED` | expected set과 observed set exact equality, duplicate/unexpected/missing/suppression/unknown-other 0을 요구해야 `derived_complete_parent` 또는 full allocation이 가능하다. |
| explicit parent observed gate | `SUPPORTED` | Metadata label만으로 parent를 승인하지 않고 same item/unit/period/population의 raw observed parent를 요구한 점이 맞다. |
| ERS 구분 | `SUPPORTED` | `ERS 문화 및 기타서비스업`은 official broad child일 수 있으므로 이름의 “기타”만 보고 unknown residual로 버리지 않는 판단이 맞다. |
| MMS current veto | `SUPPORTED` | 현 receipt의 `MISSING_EXPLICIT_C_T06`, X 7,448, T06 unit blank, incomplete support는 I2 numeric 실행을 막기에 충분하다. |
| potential support 비승격 | `SUPPORTED` | Phase290 lexical support와 current-price eligibility를 구분하고 새 status-only audit을 요구한 점이 맞다. |

## conditionally_supported

| 제안 | 판정 | 필요한 조건 |
|---|---|---|
| I1 local candidate | `CONDITIONALLY_SUPPORTED` | 경북 A3, 전남·충북 T03의 `U10/총부가가치+16 activities` metadata는 유력하다. 그러나 각 region-year에서 total GVA가 동일 broad children의 explicit official parent인지, basic/current price·unit·population이 같은지 raw로 확인해야 한다. |
| official broad aggregate | `CONDITIONALLY_SUPPORTED` | Provider가 broad value를 직접 공표한 경우에는 그 broad level을 chosen child universe로 쓸 수 있다. Fine underlying cells에 X가 있어도 broad published value 자체가 observed이고 official parent와 closure되면 fine recovery 없이 broad allocation은 가능하다. |
| official concordance coarsening | `CONDITIONALLY_SUPPORTED` | Lossless mapping만으로 값이 생기지는 않는다. Mapping된 모든 fine child가 observed numeric/official structural zero이고 suppression 0일 때만 합산할 수 있다. Fine X를 포함한 합은 provider-published aggregate가 아니면 만들 수 없다. |
| derived complete parent | `CONDITIONALLY_SUPPORTED` | Exact official children, additive current-price unit, suppression/unknown-other 0, same revision/population, independent closure를 모두 통과한 block에만 허용하며 claim은 `EXPOST_ALLOCATION_ONLY`다. |
| displayed zero | `CONDITIONALLY_SUPPORTED` | Raw numeric zero와 provider-confirmed structural zero만 observed set에 포함한다. Omitted row, blank, UI default zero는 complete child가 아니다. |
| current MMS re-audit | `CONDITIONALLY_SUPPORTED` | 현 local MMS route는 veto지만, 별도 official table/API에서 explicit `C/T06` parent, item unit, exact C-child universe와 suppression-free 3/30/5 blocks가 새로 확보되면 새 lock 아래 schema를 재심사할 수 있다. |

## unsupported

1. **KSIC bridge가 충분히 닫히지 않았다.** Suppression memo의 `classification_version`과 generic lossless concordance 요구만으로는 MMS I2를 판정할 수 없다. `C/T06` parent 아래 exact C child codes, B mining 포함/제외, KSIC 10→11 L2 identity와 finer-level 변경을 별도 hash·official evidence로 고정해야 한다.
2. **“29 L2”를 parent-specific expected universe로 읽을 여지가 있다.** Table 전체 29는 mining+manufacturing일 수 있다. Manufacturing parent C의 child denominator와 동일하다는 공식 증거가 없으므로 `expected_child_set_hash`는 table level이 아니라 exact parent code별로 생성해야 한다.
3. **I1 parent의 national-accounts valuation 계약이 부족하다.** `U10/총부가가치` 이름과 current-price item만으로 basic-price GVA, product taxes exclusion, extra-regio/본사 귀속, other/unclassified 포함관계가 닫히지 않는다. Market-price GRDP와 broad GVA children을 혼합하지 않는 assert가 필요하다.
4. **Outer 의미가 불충분하다.** Kill criterion의 3/30/5 count가 spatial candidate 중심으로 적혀 있다. Industry에서는 child/activity 수가 outer 수가 아니며, exact eligible region-year/family cluster와 parent block을 명명해야 한다. 같은 region-year의 16 activities를 16 independent outer로 세면 안 된다.
5. **Symbol modifier 계약이 완전하지 않다.** `▽`는 표에 포함됐지만 `e` 추정치와 `p` 잠정치는 machine fields에 없다. 이들은 numeric zero/missing이 아니라 quality/vintage modifier로 보존해야 하며, `▽`는 official bridge 없이는 fold/block fail이어야 한다.
6. **MMS veto의 시간 범위가 모호하다.** “MMS로 재구제하지 않는다”는 현 Phase291 local schema에는 맞지만 provider family 전체의 영구 veto로 쓰면 Goal의 I2 재조사 가능성을 과도하게 닫는다. `VETO_CURRENT_RECEIPT`로 한정해야 한다.

## veto

다음은 industry route에서 즉시 veto다.

- Metadata의 `U10`, activity name list 또는 province/시군 list를 raw observed explicit parent/complete child 증거로 사용한다.
- `X`, dash, ellipsis, blank, unknown-other, parse error를 zero로 바꾸거나 parent residual로 복원한다.
- Official concordance만 있고 fine values에 X가 있는데 자체 합산 broad value를 만든다.
- Provider-published broad aggregate를 사용하면서 이를 underlying suppressed fine industries의 복원 또는 fine-level accuracy 근거로 표현한다.
- ERS official child를 unknown “기타”로 제거하거나, 별도 기타/미분류/분류불능을 ERS와 동일하게 자동 포함한다.
- Table 전체 29 L2를 검증 없이 manufacturing C의 complete child set으로 사용한다.
- Chain-volume/real GRVA, market-price GRDP, MMS survey VA를 current-price basic-price GVA children과 한 composition에 혼합한다.
- Activity/child row를 독립 outer로 세거나 lexical `potential_common_outer_count`를 eligible outer로 승격한다.
- 현 MMS를 visible sum, legacy16, adaptive broad grouping 또는 derived parent로 구제한다.
- Complete rate 100%, outer>=3, eligible parent block>=30, outer별>=5, unresolved crosswalk=0 전에 numeric I route를 실행한다.

## 필수 수정

1. Machine gate의 block identity를 I route별로 고정한다: I1 `(source, table, item, unit, price_basis, region, year, total_GVA_parent)`, I2 `(source, table, item, unit, region, year, C_parent)`, I3 `(source, official_parent, region, year, official_broad_mapping_hash)`.
2. Parent별 `expected_child_set_hash`를 저장한다. MMS는 exact C children과 B exclusion/inclusion, KSIC revision, 2024 bridge를 official concordance로 닫고 table-level 29를 재사용하지 않는다.
3. I1에 `valuation_basis`, `product_taxes_status`, `extra_regio_status`, `head_office_attribution`, `other_unclassified_in_parent`, `same_population_scope`를 추가한다. 하나라도 unknown이면 block FAIL이다.
4. Coarsening provenance를 두 mode로 분리한다: `PROVIDER_PUBLISHED_BROAD_VALUE`와 `DERIVED_FROM_ALL_OBSERVED_FINE_VALUES`. 후자는 fine suppression/missing 0과 lossless official mapping을 모두 요구한다. 두 mode 모두 mapping/value source hash를 저장한다.
5. Base value status와 modifier를 분리한다. `e/p`는 estimate/provisional modifier, `▽`는 discontinuity modifier로 보존하고, bridge 없는 `▽`는 fold/block에서 제거한다.
6. Industry coverage registry에 eligible outer key와 parent-block key를 각각 materialize한다. Child count·activity count·raw row count·potential count는 outer denominator에서 제외한다.
7. MMS 판정 문구를 `VETO_CURRENT_MMS_SCHEMA`로 바꾸고, 재심사 조건을 exact new official parent/unit/universe/suppression-free coverage를 모두 갖춘 새 source lock으로 제한한다. 같은 receipt의 visible regrouping은 재심사가 아니다.

## 최종 판정

**`APPROVE_WITH_REQUIRED_CORRECTIONS / INDUSTRY_NUMERIC_VETO_CURRENT`**.

- Symbol semantics와 complete-block machine gate는 산업축에 대체로 충분하다.
- I1은 local metadata가 있어 `CONDITIONAL_STATUS_AUDIT`이지만 national-accounts valuation, raw parent/children, ERS/other, coarsening provenance, eligible 3/30/5가 미폐쇄다.
- I2 MMS는 현 schema에서 `VETO_CURRENT_MMS_SCHEMA`다. Explicit C parent·unit·parent-specific child universe·suppression-free blocks를 갖춘 새 official source lock 없이는 재개할 수 없다.
- I3는 provider-published broad value 또는 all-observed fine values+official lossless mapping이 없으므로 현재 veto다.

Suppression auditor의 현재 numeric 차단 결론은 유지한다. 다만 MMS veto는 현재 receipt에 한정하고, official coarsening은 “mapping이 공식인가”뿐 아니라 “broad value가 어디서 관측됐는가”까지 고정해야 한다.
