# Phase291 Round 1 — additivity accounting on spatial schema resolver

## 상대 제안 요약

Spatial schema resolver는 S1 current-price GVA를 `CONDITIONAL_GO_S1_CURRENT_PRICE_STABLE_CONTRACT`로
두고, 아직 numeric GO는 아니라고 명시한다. 핵심 제안은 16개 지방작성 KOSIS 표의
2020–2022 공통 구간에서 시도 parent→직접 시·군/자치구 child 구조를 수집하고, symbol-free,
complete universe, official-parent closure, reference-year geography crosswalk를 모두 통과한 block만
사용하는 것이다. S1 full mix가 실패하면 S3 homogeneous stratum을 한 번 검토하고, S2 전국→시도는
동형성이 약한 control 후보로 낮춘다.

포항 직접 후보 S-GB37의 확인된 schema는 `216/DT_GRDP202037_02`, item
`A3 지역내총부가가치(명목)`, unit 백만원, metadata 기간 2020–2023, 경상북도 parent와 포항을
포함한 23개 declared children이다. Resolver는 current-price actual 미수집, current snapshot의
release/vintage 한계, closure·symbol·boundary·feature hard gate를 이유로 아직 실행을 막는다.

## supported

1. **S-GB37 current-price item:** `A3 지역내총부가가치(명목)`을 `A9 실질`과 분리한 것은
   supported다. A3와 백만원 level을 선택하면 Phase290 chain-linked component-sum 문제를 피할 수
   있다. 다만 current price라는 사실은 가산성의 필요조건이지 complete universe의 충분조건은
   아니다.
2. **Declared explicit parent와 23 children:** 같은 table geography dimension에 경상북도와 포항
   등 23개 시군이 함께 열거된다는 key-level 설명은 supported다. 이를
   `explicit_official_parent_candidate`와 `declared_child_universe_candidate`로 등록할 수 있다.
3. **기간과 vintage:** Metadata period 2020–2023과 current/latest snapshot이라는 분리는
   supported다. Retrieval/renewal 시점을 reference period나 first release로 소급하지 않는 계약도
   타당하다.
4. **Chain-linked actual 배제:** 기존 `expanded_sigungu_grva_real`을 additive parent-child actual로
   재사용하지 않고 A3 current-price를 새로 수집·해시해야 한다는 결론은 supported다.
5. **일반구·자치구·시군 분리:** 일반구와 상위 시를 동시에 child로 세지 않고, complete general-gu
   rollup만 lossless many-to-one으로 허용하는 원칙은 supported다.
6. **성과 전 schema lock:** current-price source, symbol, child set, crosswalk, feature availability를
   target 결과 전에 고정하고 baseline parity 전 candidate를 금지하는 순서는 supported다.

## conditionally_supported

1. **S-GB37를 우선 공간 route로 삼는 것:** 포항 relevance와 명확한 A3 item 때문에
   conditionally supported다. 다음을 모두 만족해야 한다.
   `same item/unit/population`, expected 23-child set exact, duplicate 0, X/dash/blank/unknown-other 0,
   explicit parent observed, closure within preregistered rounding tolerance, unresolved boundary 0,
   target-independent feature gate PASS.
2. **2020–2023 전 기간 사용:** 2020–2022는 공통 2020-base stable-contract 후보로 조건부 지지한다.
   2023은 경북 행정경계 변화의 효력일과 provider의 annual attribution rule을 확인하기 전에는
   같은 outer universe에 넣을 수 없다. 2023을 제외하면 outer year가 정확히 3개이므로 한 outer의
   실패가 전체 route를 즉시 죽인다는 점을 preregistration에 명시해야 한다.
3. **Explicit parent 판정:** 표에 parent row가 있다는 의미의 `explicit_parent_key=true`는 조건부
   지지한다. `explicit_official_parent_complete=true`는 parent status observed, children과 같은
   valuation/population, closure PASS 뒤에만 부여해야 한다.
4. **Parent-child closure:** 사전 unit-precision/rounding tolerance와 raw unrounded 제공 여부를
   table-specific하게 잠그는 경우에만 조건부 지지한다. Closure를 맞추기 위한 residual allocation,
   비례조정 또는 block-specific tolerance 확대는 금지한다.
5. **S3 stable stratum fallback:** schema-only 규칙으로 광역시→자치구 또는 도→시군 중 하나를
   사전 선택하고 minimum coverage가 남는 경우에만 조건부 지지한다. Full S1 결과를 본 뒤 더 잘
   나온 stratum을 선택하면 안 된다.
6. **16-table common contract:** 모든 table에 공통 semantic fields를 두는 것은 조건부 지지하지만,
   physical family와 item mapping은 provider/table별이어야 한다. 공통 regex가 개별 table의 명목
   identity·symbol·population evidence를 대신할 수 없다.

## unsupported

1. **“16개 subregional metadata 모두 current-price item을 보유”라는 포괄 진술:** Additivity
   독립 감사에서는 로컬 2020계열 14개 중 12개만 item label로 명목/당해년가격을 직접 확정했고,
   인천·경기는 generic item 구조였다. Resolver가 별도 subdimension evidence를 제시했더라도 각
   table의 exact item/subitem code와 unit receipt가 표에 없으므로 전체 16개 자동 PASS는
   unsupported다. S-GB37처럼 명확한 table부터 개별 승인해야 한다.
2. **Potential block 수로 coverage PASS를 추론하는 것:** `16×17×3`, S-GB37의 `17×year`는 schema
   상한일 뿐이다. Symbol, child completeness, boundary, parent status를 적용한 eligible block count가
   아니므로 numeric coverage 근거로 사용할 수 없다.
3. **`crosswalk_weight=1`만으로 동일 universe를 증명하는 것:** Direct code mapping은 spatial
   geometry 손실을 막지만 본사/사업장 귀속, extra-regio, 산업 attribution, annual boundary rule의
   동일성을 증명하지 않는다. Accounting population receipt가 별도로 필요하다.
4. **Current-price이면 자동 closure라는 해석:** Current-price level은 chain non-additivity를
   제거하지만 지방작성 parent와 children이 반드시 합계일치한다는 것을 보장하지 않는다.
   실제 official parent/child closure 전 full allocation 표현은 unsupported다.
5. **237 dash의 원인을 영세/비존재 산업으로 암시하는 것:** Resolver도 입증되지 않았다고
   밝혔으므로 원인 가설은 selection/coarsening 근거로 사용할 수 없다. Current A3 symbol audit가
   독립적으로 필요하다.

## veto

다음 중 하나라도 발생하면 S-GB37 또는 전체 S route를 veto한다.

1. A3가 아닌 A9/실질/연쇄가격 component 합을 parent 또는 child actual로 사용한다.
2. Parent row 존재만으로 `complete official parent`를 선언하거나, X/dash/blank를 0으로 바꾼다.
3. `parent - visible child sum`으로 누락·비밀보호 cell을 복원하거나 visible children에 residual을
   재배분한다.
4. 2023 경계·귀속 rule 미확정 상태에서 current code를 소급하거나, 군위 등 변경 지역을 중복·누락
   없이 처리했다는 근거 없이 2020–2023 단일 universe로 묶는다.
5. Current snapshot을 first-release, historical-as-of 또는 pseudo-real-time panel로 표현한다.
6. Feature가 A3 target/current-year child share에서 파생되거나 outer cutoff 뒤 공개됐는데도 S0A
   parity/candidate에 사용한다.
7. Full S1 결과를 본 뒤 homogeneous stratum, table, activity 또는 tolerance를 선택한다.
8. Reconciliation으로 closure를 강제한 뒤 이를 raw predictive improvement로 보고한다.

## 필수 수정

1. S-GB37 registry status를 단계별로 분리한다.

   - `current_price_item_verified=true` — A3/백만원 receipt
   - `explicit_parent_key_present=true` — 경상북도 row receipt
   - `declared_child_count=23` — exact child-set hash
   - `complete_official_parent_child=false` — symbol/population/closure 전 기본값

2. 2020–2022와 2023을 별도 boundary segment로 preregister한다. 2023은 official valid_from/to와
   provider annual attribution rule가 PASS할 때만 합친다. 2020–2022만 남으면 outer=3 hard minimum을
   완화하지 않는다.
3. Block key를 최소
   `(physical_source_hash, table_id, item_id=A3, unit=백만원, parent_code, child_set_version,
   activity_code, reference_year, geography_version, population_scope)`로 고정한다.
4. 각 block machine gate에 expected/observed child-set hash exact, duplicate 0,
   suppression/dash/blank/unknown-other 0, parent observed, same item/unit/population, crosswalk unresolved
   0, raw closure tolerance PASS를 포함한다. 하나라도 실패하면 해당 block을 제외한다.
5. Tolerance는 display precision과 expected children 수에서 result-blind하게 정하고 semantic hash에
   포함한다. Table note로 설명되지 않은 residual을 reconciliation으로 지우지 않는다.
6. `raw_parent_minus_child_sum`, `reconciled_parent_minus_child_sum`, raw prediction metric,
   reconciled metric을 별도 artifact/column으로 설계한다. Accounting closure는 accuracy claim이
   아니다.
7. Feature gate를 schema gate와 동등한 hard gate로 승격한다. 사업체·종사자·인구 feature마다
   source hash, reference period, available_from, target-derived=false, geography crosswalk hash를
   요구한다. S0A가 실패하면 사전 계약대로 S0B lagged share로 낮추되 evidence ceiling도 낮춘다.
8. “16개 모두 current-price” 문장은 table별 evidence matrix로 교체한다. Generic item table은
   `UNKNOWN_UNIT_FAIL`을 기본값으로 두고 공식 codebook이 있을 때만 해제한다.

## 최종 판정

**`conditionally_supported`**.

S-GB37의 A3 명목/백만원, 경상북도 explicit-parent key, 포항 포함 23 declared children,
2020–2023 current snapshot은 spatial-first 후보로 충분히 구체적이다. 그러나 현재 증거는
`CURRENT_PRICE_ADDITIVE_SCHEMA_CANDIDATE`까지이며 `COMPLETE_ADDITIVE_PANEL`은 아니다. 2023 boundary
segment, symbol-free 23-child support, 동일 accounting population, raw closure, cutoff-safe feature를
모두 닫기 전에는 numeric route를 열 수 없다. 수정된 gate를 통과하면 S-GB37을 첫 baseline-parity
route로 잠그는 데 동의하며, 하나라도 실패하면 결과를 보지 않고 사전 정의된 S3/다음 route로
이동해야 한다.
