# 상대 제안 요약

검토 대상은 `industry_schema_resolver.md`와 `suppression_universe_auditor.md` 두 memo뿐이다. target actual, numeric model, prediction, metric은 열거나 계산하지 않았다.

상대 제안은 I1→I2→I3 순서를 유지하면서 I1 current-price broad-activity GVA를 metadata scout로 우선하고, MMS I2는 explicit `C/T06` parent 부재와 `X`, I3는 official coarsening 계약 부재로 막는다. `derived_complete_parent`는 complete additive children에만 `EXPOST_ALLOCATION_ONLY`로 허용하고, potential outer count를 eligible count로 쓰지 않는다. 큰 방향은 suppression 감사와 일치한다.

다만 suppression memo가 확인한 로컬 current-price metadata 후보와 status taxonomy가 상대 memo에 충분히 반영되지 않았다. 경북 `A3`, 전남·충북 `T03` metadata에는 province/시군 및 `U10/총부가가치+16 broad activities` 구조가 선언돼 있다. 이것은 I1의 local metadata 후보를 지지하지만, raw export에서 parent/child status가 observed이고 complete하다는 증거는 아니다. 따라서 최종 범위는 **I1 status-only conditional; I2/I3 current numeric veto**다.

## supported

| 쟁점 | 판정 | 근거 |
|---|---|---|
| MMS explicit parent | `SUPPORTED` | Phase290 receipt의 `MISSING_EXPLICIT_C_T06`를 근거로 I2를 막은 판단이 맞다. 중분류 파일·key 존재를 section-wide official parent 존재로 바꾸지 않았다. |
| `X` 처리 | `SUPPORTED` | `X`를 suppression으로 유지하고 0·missing numeric·parent residual로 복원하지 않는 계약이 suppression memo와 같다. MMS `X` 영수증은 current I2를 막기에 충분하다. |
| derived parent | `SUPPORTED` | official children 100%, suppression/missing/unknown-other 0, 동일 unit/year/geography/classification일 때만 허용하고 `EXPOST_ALLOCATION_ONLY`로 제한한 판단이 맞다. |
| complete child universe | `SUPPORTED` | raw row 또는 visible key가 많아도 complete eligible parent block이 아니라는 지적이 맞다. `complete_block_count=0`을 numeric unlock으로 뒤집지 않았다. |
| I3 coarsening | `SUPPORTED` | provider-published broad aggregate 또는 사전 official lossless mapping만 허용하고 visible pattern·legacy16 기반 adaptive grouping을 금지한 판단이 맞다. |
| outer count | `SUPPORTED` | Pohang potential 2와 national potential 29를 eligible outer/block으로 세지 않은 판단이 맞다. coverage gate는 exact complete-status block registry로 다시 계산해야 한다. |
| construct 분리 | `SUPPORTED` | MMS survey VA와 regional-accounts GVA를 같은 parent-child cube에서 혼합하지 않은 판단이 confidentiality뿐 아니라 universe 일치에도 필요하다. |

## conditionally_supported

| 쟁점 | 판정 | 조건 |
|---|---|---|
| I1 우선 | `CONDITIONALLY_SUPPORTED` | local current-price metadata 후보가 있으므로 I1을 MMS보다 먼저 status-only 감사하는 것은 타당하다. 단, item/unit/population/price basis와 raw symbol을 table별로 닫기 전에는 panel 또는 explicit observed parent라고 부를 수 없다. |
| I1 explicit parent | `CONDITIONALLY_SUPPORTED` | 경북·전남·충북 metadata는 province parent, 시군 children, `U10/총부가가치`, 16 broad activity 이름을 선언한다. `expected_child_set`의 출발점은 되지만 raw parent status와 동일-universe closure는 미확인이다. |
| `ERS 문화 및 기타서비스업` | `CONDITIONALLY_SUPPORTED` | provider taxonomy에 ERS가 official activity child로 선언된 표에서는 정상 child다. 이름의 “기타” 때문에 unknown residual로 제외해서는 안 된다. 반대로 별도 기타/미분류/분류불능 row는 포함관계가 닫힐 때까지 FAIL이다. |
| KSIC bridge | `CONDITIONALLY_SUPPORTED` | 2020–2024 L2 code/name identity와 no-many-to-one receipt는 stable L2 key audit에만 쓸 수 있다. official concordance, lower-level bridge, value/population universe 또는 complete block의 대체 증거는 아니다. |
| official broad coarsening | `CONDITIONALLY_SUPPORTED` | provider가 broad aggregate를 직접 공표했거나 official concordance가 lossless union을 정의하고, coarsened block 자체의 suppression/unknown-other가 0일 때만 허용된다. fine cell의 X를 broad total 속에서 역산·은폐해서는 안 된다. |
| displayed numeric zero | `CONDITIONALLY_SUPPORTED` | raw token이 실제 numeric `0`이고 provider status가 observed/structural zero로 확인될 때만 child observed로 셀 수 있다. blank/UI default zero는 포함하지 않는다. |

## unsupported

1. **I1 local evidence의 기술이 불완전하다.** “닫힌 current-price panel이 없다”는 결론은 유지되지만, local current-price metadata 자체가 미획득인 것처럼 읽힐 수 있다. 경북 `kosis_216_DT_GRDP202037_02_metadata.json`, 전남 `215/DT_2020Y36GRDP2`, 충북 `212/DT_2020Y33GRDP2` 후보와 `A3/T03`, 백만원, `U10+16 activities` 선언을 명시해야 한다. 판정은 `SOURCE_METADATA_PRESENT / RAW_STATUS_CLOSURE_MISSING`이어야 한다.
2. **상태 taxonomy가 부족하다.** 상대 memo는 `X`, dash, ellipsis, blank, other를 구분하지만 KOSIS `▽` 시계열 불연속과 `e/p` 추정·잠정 상태를 contract field로 요구하지 않는다. `▽`는 zero/missing과 별개로 bridge 없이는 fold/block FAIL이어야 하고, `e/p`는 value status·vintage label로 보존해야 한다.
3. **MMS expected-child denominator가 모호하다.** table-level L2 29는 mining+manufacturing universe일 수 있지만 I2의 parent는 `C/T06` 제조업이다. expected set을 단순 “29”로 고정하지 말고 exact official parent 아래 child code set hash로 정의해야 한다. KSIC C의 중분류 집합과 B 포함 여부가 닫히지 않으면 complete rate를 계산할 수 없다.
4. **MMS unit authority가 완전히 닫히지 않았다.** Phase290 registry의 `million_KRW` 선언과 별개로 suppression memo가 본 `DT_1FS1101` metadata의 T06 table-level unit은 blank다. item-specific unit/codebook 또는 raw header로 unit을 재확인하기 전에는 additive VA parent contract를 승인할 수 없다.
5. **`other/unclassified`를 하나의 일반 상태로만 다룬다.** ERS official child, provider-defined 기타, 미분류, 분류불능, extra-regio는 각각 expected universe member인지 parent 밖인지 별도 flag와 official 근거가 필요하다.

## veto

다음 해석·구현은 즉시 route-level veto다.

- Metadata에 parent/child 이름이 열거된 사실을 raw observed parent 또는 complete block으로 승격한다.
- `X`, `-`, `...`, blank/null, parse error, unknown other를 0으로 바꾸거나 parent에서 visible children을 빼 복원한다.
- `ERS 문화 및 기타서비스업`을 이름만 보고 unknown residual로 제외·재배분하거나, 반대로 모든 “기타/미분류”를 ERS와 같은 official child로 간주한다.
- MMS table-level 29 L2 key를 검증 없이 `C/T06`의 complete manufacturing child set으로 간주한다.
- apparent 29/29 key support, potential outer 29, Pohang potential outer 2 또는 raw row 수를 eligible outer/parent block 수로 보고한다.
- X가 있는 fine cells를 결과를 본 broad grouping에 넣어 “suppression-free”라고 부르거나, official broad total로 X 값을 역산한다.
- source/table/item/unit/population/revision이 다른 parent와 child를 합치거나 MMS survey VA와 regional-account GVA를 혼합한다.
- complete-status 100%, outer>=3, eligible parent block>=30, outer별>=5, unresolved crosswalk=0을 모두 닫기 전에 numeric I route를 실행한다.

## 필수 수정

1. I1 registry에 경북·전남·충북 local metadata 후보를 추가하되 상태를 `METADATA_PRESENT_NOT_NUMERIC_ELIGIBLE`로 고정한다. `source_id`, table/item/unit/price basis, parent/child code, release/revision, raw symbol/comment definition을 필수 필드로 둔다.
2. KOSIS base-value status를 `NUMERIC_OBSERVED`, `PROVIDER_STRUCTURAL_ZERO`, `DASH_MISSING`, `ELLIPSIS_UNKNOWN`, `X_SUPPRESSED`, `BLANK_UNKNOWN`, `NONFINITE/PARSE_ERROR`로 분리하고, modifier를 `TRIANGLE_BREAK`, `E_ESTIMATE`, `P_PROVISIONAL`로 별도 보존한다. Complete block의 base status에는 첫 두 상태만 허용한다. `e/p` numeric은 quality/vintage modifier로 유지할 수 있지만, `▽`는 공식 bridge 없이는 fold/block FAIL이다.
3. I1/I2/I3 각각 `expected_child_set_hash == observed_child_set_hash`, duplicate 0, unexpected 0, suppression/missing/blank/unknown-other 0을 machine assert한다. Metadata list와 value row set을 별도 hash로 남긴다.
4. I2 expected universe를 `official_parent_code=C` 아래 exact official child codes로 다시 정의한다. B mining 포함 여부, `C10…` 범위, KSIC version, 2024 bridge, T06 unit을 official metadata로 닫고 “29”를 범용 denominator로 사용하지 않는다.
5. `ERS`, 기타, 미분류, 분류불능, extra-regio 각각에 `official_child_flag`, `other_unclassified_flag`, `included_in_parent`, `provider_evidence`를 기록한다. 한 항목이라도 unknown이면 block FAIL이다.
6. Coarsening registry에 `provider_published_aggregate` 또는 `official_lossless_crosswalk` 증거, 사전 mapping hash, coarsened expected set, suppression count를 저장한다. observed value pattern을 mapping 입력에서 배제한다.
7. Coverage count는 위 status gate를 통과한 exact parent blocks만 대상으로 다시 계산한다. `potential_common_outer_count`는 진단 필드로만 남기고 promotion denominator에서 제외한다.

## 최종 판정

**`APPROVE_WITH_REQUIRED_CORRECTIONS / CURRENT_NUMERIC_VETO`**.

- I1: `CONDITIONAL_STATUS_ONLY`. Local current-price metadata 후보는 존재하지만 raw symbol/status, explicit observed parent, complete official children, ERS/other 포함관계, same-universe closure, 3/30/5 coverage가 닫히지 않았다.
- I2: `VETO_CURRENT`. `MISSING_EXPLICIT_C_T06`, X suppression, ambiguous exact C-child universe/unit, eligible complete block 0을 동시에 해소해야 한다. 현 MMS를 broad visible sum이나 derived parent로 구제할 수 없다.
- I3: `VETO_CURRENT`. Provider-published suppression-free aggregate 또는 official lossless coarsening contract가 없다. Adaptive broad grouping은 영구 금지다.

상대 memo의 `CURRENT_LOCAL_NUMERIC_NO-GO`는 유지한다. 수정은 I1 local metadata 후보와 status taxonomy를 더 정확히 기록하는 범위이며 numeric unlock이 아니다.
