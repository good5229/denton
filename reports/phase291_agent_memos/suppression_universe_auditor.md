# Phase291 Round 0 — suppression·universe 독립 감사

## 결론

현재 판정은 **공간 current-price GRVA `CONDITIONAL`, 산업 GRVA broad-activity fallback
`CONDITIONAL`, MMS 산업 `VETO_CURRENT`**다. Local metadata에는 current-price item, explicit
province parent, declared child codes가 존재하지만 metadata만으로 complete block 100%를 입증할 수
없다. KOSIS에서 `-`, `...`, `x`, `▽`, blank는 서로 다른 상태이며 모두 numeric zero와 다르다.

Numeric route를 열려면 각 `(source, item, unit, parent, year, activity)` 공간 block 또는
`(source, item, unit, region, year, parent_activity)` 산업 block에서 official expected-child set과
observed row set이 정확히 같고, 모든 child status가 허용 상태이며, suppression·unknown other가
0건임을 machine gate로 증명해야 한다. `X`/dash를 0으로 바꾸거나 official parent에서 visible
children을 빼 residual을 만드는 것은 항상 금지한다.

Phase290 key-only receipt의 실질 GRVA 237 dash와 MMS T06 7,448 X는 current-price route의 직접
수치가 아니지만, 같은 source 계보에서 suppression을 가정으로 무시할 수 없다는 강한 선행
경고다. Phase291 current-price item에 대해 status-only gate를 새로 계산해야 하며, 이전 실질
support 결과를 복사해 PASS시킬 수 없다.

## 직접 확인한 저장소·데이터 근거

1. `data/raw/kosis_216_DT_GRDP202037_02_metadata.json`은 경북 current-price item `A3`, 단위
   백만원, 경상북도 parent+23 시군, 총부가가치 parent+16 activity를 선언한다. Metadata의
   `existCmmtKor=Y`, `existStblCmmtKor=Y`지만 `smblYn`은 비어 있다. 즉 comment/symbol 정의를
   raw export와 함께 보존해야 하며 metadata name list만으로 complete numeric support를 선언할 수
   없다.
2. 전남 `215/DT_2020Y36GRDP2`와 충북 `212/DT_2020Y33GRDP2`도 T03 명목, 백만원,
   province parent+children, U10+16 activities를 선언한다. `ERS 문화 및 기타서비스업`은 공식
   activity child다. 이것은 unknown residual “기타/미분류”와 구별해야 하며 이름에 “기타”가
   있다는 이유로 제외·재배분하면 안 된다.
3. Phase290 status-only registry `data/processed/phase290_schema_key_manifest.csv`는 실질 GRVA
   route에서 17,859 unique keys, 17,622 numeric-like, dash 237, explicit parent가 모든 연도에
   존재하는 region 5개, `VISIBLE_STABLE_SUBSET_ONLY`를 기록했다. Numeric value를 보존하지 않은
   lexical audit이며 complete block은 열리지 않았다.
4. 같은 Phase290 receipt는 MMS 전체에서 X 7,448건, official L2 child 29개, explicit `C/T06`
   parent 없음, region-year별 visible support가 흔히 29보다 작음을 기록했다. 이는 MMS visible
   children 합을 manufacturing total로 호칭하거나 residual로 X를 역산할 수 없다는 직접 schema
   근거다.
5. `data/raw/kosis_101_DT_1FS1101_metadata.json`에는 산업 level 2가 29개라고 선언돼 있지만
   item T06의 table-level unit은 blank이고 official C/T06 parent row는 Phase290 audit에서
   발견되지 않았다. 따라서 MMS는 explicit parent도 derived-complete parent도 현재 성립하지
   않는다.
6. 본 감사에서는 cell numeric value, target model, prediction, metric을 열거나 계산하지 않았다.
   위 건수는 이미 생성된 Phase290 lexical status receipt를 읽은 것이며 Phase291 current-price
   eligibility count가 아니다.

### 상태 분류 계약

| raw token/status | 의미 | Phase291 처리 |
|---|---|---|
| numeric-like observed | 공개 관측값 후보 | parser/type/range 검증 후 observed |
| explicit provider structural zero code | 구조적 0 | provider table-specific codebook가 해당 item에 0을 명시할 때만 zero |
| `-` | KOSIS 공통표기상 자료없음 | missing; block FAIL |
| `...` | 미상자료 | unknown; block FAIL |
| `x`/`X` | 비밀보호 | suppressed; block FAIL, 복원 금지 |
| `▽` | 시계열 불연속 | value 상태와 별도로 break; bridge 없으면 fold/block FAIL |
| blank/null/whitespace | 의미 미확정 | provider-specific codebook 없으면 UNKNOWN, block FAIL |
| displayed `0` | 숫자 0일 가능성 | structural/observed zero를 source status와 분리; UI default zero면 FAIL |
| `ERS 문화 및 기타서비스업` | 공식 broad activity | 정상 child 후보; unknown residual로 취급 금지 |
| 기타/미분류/분류불능 row | universe member 또는 residual 가능 | 공식 포함관계와 parent coverage가 명시되지 않으면 block FAIL |

## 외부 공식·학술 근거

접근일은 모두 **2026-08-12**다.

1. KOSIS/통계청, [통계표 기호 공식 답변](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=13074).
   **직접근거:** `e=추정치`, `p=잠정치`, `-=자료없음`, `...=미상자료`, `x=비밀보호`,
   `▽=시계열 불연속`이라고 설명한다. **현재 실험에 대한 추론:** dash, X, blank를 같은 missing
   또는 0으로 변환하지 않고 별도 status code로 보존해야 한다.
2. 국가데이터연구원, [매크로데이터의 민감한 셀 결정방법 사례 연구](https://www.kostat.go.kr/board.es?act=view&bid=11912&list_no=382216&mid=a90103010300).
   **직접근거:** 집계표 형태의 macrodata에서도 사업체 비밀보호와 민감 cell 노출위험이 존재한다.
   **추론:** 공개 parent에서 visible children을 빼 X를 역산하면 보호 의도를 우회할 수 있으므로
   residual recovery를 금지한다.
3. KOSIS current-price GRVA 공식 표:
   [경북](https://kosis.kr/statHtml/statHtml.do?orgId=216&tblId=DT_GRDP202037_02&conn_path=I2),
   [전남](https://kosis.kr/statHtml/statHtml.do?orgId=215&tblId=DT_2020Y36GRDP2&conn_path=I2),
   [충북](https://kosis.kr/statHtml/statHtml.do?orgId=212&tblId=DT_2020Y33GRDP2&conn_path=I2).
   **직접근거:** 각 provider의 current official table 경로다. **추론:** UI에서 parent·child label이
   함께 보여도 raw export의 symbol/status와 complete child universe가 확인되기 전에는 full
   allocation panel이 아니다.
4. KOSIS/국가데이터처, [시군구 GRDP 표준화 관련 공식 답변](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=24926).
   **직접근거:** 광역지자체별 계정과 시군구 생산계정의 작성 주체가 다르고, 시도별 DB item
   명칭과 명목/실질 표기가 이질적이다. **추론:** 한 source의 symbol/codebook을 다른 source에
   자동 적용하지 않고 table-specific contract를 요구한다.
5. 국가데이터처, [통계표 반올림 설명](https://www.kostat.go.kr/board.es?act=view&bid=3219&list_no=306868&mid=a10502010000).
   **직접근거:** 공식 비율 합도 반올림 때문에 99.9 또는 100.1이 될 수 있다고 설명한다.
   **추론:** current-price level closure에도 사전 고정 rounding tolerance는 필요하지만, tolerance가
   missing/suppression을 허용하는 수단이 되어서는 안 된다.

## 적용 가능한 가정

1. Official metadata의 parent/child code list를 expected universe의 출발점으로 사용할 수 있다.
   다만 raw extract에 없는 code를 implicit zero로 만들지 않는다.
2. 동일 item·unit·period·population에서 explicit official parent와 expected children 전부가 observed
   또는 provider-confirmed structural zero면 full block을 구성할 수 있다.
3. `ERS`처럼 official taxonomy에 포함된 broad activity는 정상 child다. 반면 별도
   기타/미분류/분류불능 row가 있으면 그것까지 expected set에 포함하거나 provider가 parent 밖임을
   명시해야 한다.
4. Rounding closure tolerance는 unit precision과 provider display rounding에서 사전 계산할 수
   있다. Closure PASS는 completeness의 보조조건이지 suppression을 상쇄하지 않는다.
5. 공식 geography 또는 industry concordance가 lossless many-to-one이면 사전 coarsening할 수 있다.
   Source가 직접 broad aggregate를 공표한 경우 그 aggregate를 별도 official child로 사용할 수 있다.

## 확인되지 않은 가정

1. 경북·전남·충북 current-price item에서 Phase290 실질 route의 dash가 사라진다는 가정.
2. Metadata에 열거된 child code가 모든 year×activity raw extract에서 전부 존재한다는 가정.
3. Blank가 structural zero이거나 단순 UI formatting이라는 가정. Codebook 없이는 모두 UNKNOWN이다.
4. Province parent가 시군 children과 extra-regio, 본사/사업장 귀속, 산업 재분류에서 동일 universe라는
   가정.
5. U10/총부가가치가 16 broad activities의 complete official parent이고 별도 unknown activity가
   없다는 가정.
6. Long panel의 activity taxonomy와 geography가 연속적이라는 가정.
7. MMS 29 L2를 suppression-safe broad aggregate로 만들 공식 coarsening table이 있다는 가정.

## hard blocker

- Expected child set과 raw child set이 불일치하면 block FAIL. 누락 child를 0으로 추가하지 않는다.
- X, dash, ellipsis, blank-unknown, nonfinite, parse-error, unknown-other 중 하나라도 있으면 full block
  FAIL.
- Explicit parent status가 observed가 아니거나 parent unit/item/population이 child와 다르면 FAIL.
- `parent - sum(visible children)`으로 suppressed/missing child를 만들거나 visible children에
  비례배분하면 route-level veto.
- Derived parent는 모든 official children이 present하고 suppression/unknown other 0이며 동일
  additive unit일 때만 허용한다. 그렇지 않으면 derived parent 생성 자체가 금지된다.
- Official coarsening은 provider-published aggregate 또는 사전 공식 concordance의 lossless union만
  허용한다. 결과를 보고 group을 만들거나 suppressed cell을 다른 group에 숨기면 veto.
- Complete rate는 eligible block 안에서 정확히 100%여야 한다. 99%나 visible-only closure는 full
  allocation으로 승격할 수 없다.

## 권장 route와 이유

공간 current-price GRVA를 먼저 status-only로 감사한다. 경북은 포항 relevance가 높지만 Phase290
실질 receipt에서 경북이 2019–2023 stable/complete가 아니었으므로, current A3 2020–2023에 대해
새 raw schema receipt 없이는 우선권만 있고 PASS는 없다. 전남은 Phase290 stable key subset에
포함됐으므로 두 번째 유력 route지만 T03 current-price status를 별도로 확인해야 한다. 충북은
장기 coverage가 크지만 boundary break 위험 때문에 stable subset gate가 선행돼야 한다.

공간이 모두 hard fail이면 산업 fallback은 current-price GRVA `U10/총부가가치 → 16 official
broad activities`가 MMS보다 우선이다. 동일 table에서 explicit parent와 official broad children을
검증할 수 있기 때문이다. MMS는 7,448 X와 missing C/T06 parent가 이미 확인되어 현재
`VISIBLE_SUBCOMPOSITION_ONLY`조차 parent-relative full metric에는 부적격이다.

### 최소 raw/schema fields

모든 source row는 다음 필드를 원문 그대로 가져야 한다.

`source_id`, `physical_file_sha256`, `provider_table_id`, `provider_release_or_renewal`,
`reference_year`, `item_id`, `item_name`, `unit_code`, `price_basis`, `population_scope`,
`parent_code`, `parent_name`, `child_code`, `child_name`, `child_level`, `official_parent_flag`,
`official_child_universe_version`, `value_text`, `raw_symbol`, `status_code`,
`other_unclassified_flag`, `classification_version`, `geography_version`, `source_row_id`.

`value_text`는 status classification 단계에서는 lexical token으로만 읽고 원문을 보존한다. Numeric
parser는 Sol route lock 뒤에 complete-status PASS block에만 열어야 한다.

### machine gate

각 block에 대해 다음을 모두 assert한다.

```text
expected_child_set_hash == observed_child_set_hash
duplicate_child_rows == 0
missing_expected_children == 0
unexpected_children == 0
suppression_x == 0
missing_dash == 0
unknown_ellipsis == 0
blank_unknown == 0
unknown_other_unclassified == 0
nonfinite_or_parse_error == 0
explicit_parent_observed == true
same_item_unit_period_population == true
crosswalk_unresolved == 0
complete_block_flag == true
```

Derived-parent mode에서는 `explicit_parent_observed` 대신
`derived_parent_allowed = all_official_children_complete AND additive_unit AND no_suppression AND
no_unknown_other`를 요구하고 claim을 `EXPOST_ALLOCATION_ONLY`로 고정한다. Numeric 후에는
`abs(parent-sum(children)) <= preregistered_rounding_tolerance`도 필요하지만, 이 식은 status gate를
대체하지 않는다.

## kill criterion

1. Current-price spatial source에서 complete-status block이 30개 미만, outer cluster 3개 미만,
   outer당 5개 미만이면 numeric route를 열지 않는다.
2. Suppression-safe block을 만들기 위해 X/dash를 0 또는 residual로 바꿔야 한다면 즉시 kill한다.
3. Stable subset 또는 official coarsening을 사전 고정해도 complete rate 100%가 아니면 해당 route를
   kill한다.
4. ERS 또는 other/unclassified 포함관계를 공식 문서로 확정하지 못하면 industry block을 kill한다.
5. 공간 hard fail 후 GRVA broad-activity fallback도 explicit/derived complete parent를 확보하지
   못하면 `BLOCKED_ALL_NUMERIC_ROUTES`; MMS로 재구제하지 않는다.

## 다음 agent가 반박해야 할 핵심 주장

**Metadata에 explicit parent와 모든 child 이름이 존재하는 것만으로 complete universe가 아니다.
Phase291 numeric unlock은 각 current-price block에서 official expected-child set의 100% 존재,
suppression/unknown-other 0건, 동일 모집단, 사전 tolerance closure를 별도로 증명할 때만 가능하다.**

다음 agent는 provider raw export가 위 최소 fields와 raw symbol을 실제로 보존하는지, current-price
A3/T03에서 complete block 30개를 만들 수 있는지, ERS와 기타/미분류 포함관계를 공식적으로
닫을 수 있는지를 반박해야 한다. 이를 증명하지 못하면 visible support가 많아도 numeric full
allocation route는 열리지 않는다.
