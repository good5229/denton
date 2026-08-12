# Phase291 Round 0 — official panel scout 독립 감사

## 결론

공간 우선 후보를 정확히 3개로 제한한다.

1. **S-GB37: 경상북도 시도→23개 시군, 명목 GRVA** — 포항을 직접 포함하므로 1순위.
2. **S-JN36: 전라남도 시도→22개 시군, 명목 GRVA** — 2005–2023 장기 schema 후보.
3. **S-CB33: 충청북도 시도→12개 시군, 명목 GRVA** — 2000–2023 장기 schema 후보.

세 후보 모두 KOSIS metadata에 백만원 단위, 명목/current-price GVA item, 시도 parent, 시군구
children, 17개 broad activity가 명시되어 있어 **schema discovery는 PASS**다. 그러나 현 단계에는
cell symbol·suppression·other, 동일 모집단 parent-child closure, boundary vintage를 값 비노출
방식으로 완전히 증명할 receipt가 없다. 따라서 어느 후보도 numeric GO가 아니며 상태는
`CONDITIONAL_SCHEMA_DISCOVERY_ONLY`다.

공간 세 후보가 hard gate를 통과하지 못할 때의 산업 fallback은 정확히 1개만 제시한다.
**I-JN36: 전라남도 지역×총부가가치(U10)→16 broad activities, 명목 GRVA**다. MMS
`DT_1FS1101`은 10명 이상 사업체 조사, table-level unit blank, suppression/parent 계약 미확정이므로
fallback 후보에서 제외한다.

## 직접 확인한 저장소·데이터 근거

이 감사에서는 JSON metadata의 table/item/class/period/unit/revision fields와 웹의 공식 게시물만
확인했다. Target numeric value, prediction, model, metric은 열거나 계산하지 않았다.

### 공간 후보 inventory

| field | S-GB37 | S-JN36 | S-CB33 |
|---|---|---|---|
| local metadata | `data/raw/kosis_216_DT_GRDP202037_02_metadata.json` | `data/raw/kosis_215_DT_2020Y36GRDP2_metadata.json` | `data/raw/kosis_212_DT_2020Y33GRDP2_metadata.json` |
| physical family | `PF_GB_GRDP_CURRENT_SNAPSHOT` | `PF_JN_GRDP_CURRENT_SNAPSHOT` | `PF_CB_GRDP_CURRENT_SNAPSHOT` |
| provider/table | 경상북도 / `216/DT_GRDP202037_02` | 전라남도 계열 / `215/DT_2020Y36GRDP2` | 충청북도 / `212/DT_2020Y33GRDP2` |
| item | `A3 지역내총부가가치(명목)` | `T03 지역내총부가가치(명목)` | `T03 지역내총부가가치(명목)` |
| unit | 백만원 | 백만원 | 백만원 |
| metadata period | 2020–2023 | 2005–2023 | 2000–2023 |
| KOSIS renewal date | 2026-07-03 | 2026-06-28 | 2026-04-21 |
| release/vintage | exact first-release date 미확인; current/latest metadata snapshot | exact first-release date 미확인; current/latest metadata snapshot | exact first-release date 미확인; current/latest metadata snapshot |
| explicit parent | 경상북도 1행 | 전라남도 1행 | 충청북도 1행 |
| declared children | 포항시 포함 23개 시군 | 22개 시군 | 12개 시군 |
| activity support | 총부가가치+16 broad activities | U10 총부가가치+16 broad activities | U10 총부가가치+16 broad activities |
| potential parent-year-activity blocks | 4×17=68 | 19×17=323 | 24×17=408 |
| complete children | metadata name list는 complete 후보; cell support 100%는 미확인 | metadata name list는 complete 후보; cell support 100%는 미확인 | metadata name list는 complete 후보; cell support 100%는 미확인 |
| suppression/dash | symbol codebook·cell status 미확인 | symbol codebook·cell status 미확인 | symbol codebook·cell status 미확인 |
| other/unclassified | activity list에는 명시적 other/unclassified parent residual 없음; compilation 포함관계 미확인 | `ERS 문화 및 기타서비스업`은 공식 broad activity이나 unknown residual과 동일시하면 안 됨 | 동일 |
| crosswalk | 2020–2023 현행 시군 code list 후보; 군위 이동 등 경북 장기 연결은 별도 | 장기 boundary/stable code audit 필요 | 청주·청원 통합 등 장기 boundary audit 필요 |
| coverage 가능성 | Goal 최소 3 outer year, 30 blocks를 schema상 충족 가능 | 충분 | 충분 |
| 현 판정 | `CONDITIONAL_SCHEMA_DISCOVERY_ONLY` | `CONDITIONAL_SCHEMA_DISCOVERY_ONLY` | `CONDITIONAL_SCHEMA_DISCOVERY_ONLY` |

직접 확인된 사실은 metadata에 parent와 child name/code가 함께 있고 current-price item과 백만원이
명시된다는 점이다. “모든 parent-year-activity에서 child numeric support가 100%이고 parent와
정확히 닫힌다”는 아직 확인되지 않은 가정이다. Potential block 수는 metadata dimension의
곱이며 eligible numeric block 수나 성능 수치가 아니다.

### 산업 fallback inventory

| field | I-JN36 |
|---|---|
| source | S-JN36과 동일한 `215/DT_2020Y36GRDP2` current snapshot |
| parent | 각 region-year의 `U10 총부가가치(기초가격)` × item `T03 명목` |
| children | A00, B00, C00, D00, F00, G00, H00, I00, J00, K00, L00, MN0, O00, P00, Q00, ERS의 16 broad activities |
| explicit parent | metadata상 YES |
| unit/period | 백만원, 2005–2023 |
| potential region-year blocks | metadata상 23 region levels×19 years; parent 포함 여부와 실제 support를 반영한 eligible 수는 미확인 |
| suppression/other | cell symbols 미확인; ERS는 공식 activity label이며 suppression residual로 사용 금지 |
| KSIC | broad activity code 안정성·revision 적용시점 미확인 |
| vintage | latest/current snapshot; first-release 또는 historical-as-of 아님 |
| 현 판정 | `INDUSTRY_FALLBACK_CONDITIONAL_ONLY` |

`data/raw/kosis_101_DT_1FS1101_metadata.json`도 시도 18, 시군구 265, 산업 다계층,
2020–2024와 T06 부가가치를 선언하지만 unit이 blank이고 조사대상이 10명 이상 사업체다. 이는
지역계정 GRVA와 다른 construct이며 explicit C/T06 parent 및 X 처리가 미해결이어서 이번 최대 1개
fallback slot에 넣지 않았다.

## 외부 공식·학술 근거

접근일은 모두 **2026-08-12**다. 아래에서 “직접근거”와 “현재 실험에 대한 추론”을 구분한다.

1. KOSIS 공식 표 URL:
   [경북](https://kosis.kr/statHtml/statHtml.do?orgId=216&tblId=DT_GRDP202037_02&conn_path=I2),
   [전남](https://kosis.kr/statHtml/statHtml.do?orgId=215&tblId=DT_2020Y36GRDP2&conn_path=I2),
   [충북](https://kosis.kr/statHtml/statHtml.do?orgId=212&tblId=DT_2020Y33GRDP2&conn_path=I2).
   **직접근거:** 로컬 metadata의 `serverUrl=https://kosis.kr`, org/table ID, 공식통계 승인번호
   (`216006`, `215004`, `212005`)가 이 URL과 연결된다. **추론:** KOSIS에 노출됐다는 사실만으로
   complete children이나 additivity가 PASS하는 것은 아니다.
2. 경상북도, [2023년 기준 경상북도 시군단위 지역내총생산 추계 결과](https://www.gb.go.kr/Sub/open_contents/section/datastat/page.do?BD_CODE=stat_grdp&B_LEVEL=0&B_NUM=260618201&B_STEP=260618200&Start=0&V_NUM=21&cmd=2&mnu_uid=7879).
   **직접근거:** 경상북도가 2023년 기준 시군 추계 결과와 공표 파일을 게시했다. Local metadata도
   작성기관 경상북도, 승인번호, 포항 포함 23개 시군을 선언한다. **추론:** 이 게시물의 release
   timestamp가 KOSIS 각 reference-year cell의 first-release date라는 뜻은 아니므로 vintage는
   `LATEST_CURRENT_SNAPSHOT`으로 제한한다.
3. 전라남도, [시군별 지역내총생산 게시판](https://www.jeonnam.go.kr/M4604/boardList.do?menuId=jeonnam0508080000).
   **직접근거:** 기준년별 시군 GRDP 공표 목록이 존재하며 2020 기준년 2023 결과도 게시된다.
   **추론:** 여러 기준년 파일을 무조건 연결하지 않고 2020계열 metadata와 공식 bridge가 확인된
   stable subset만 사용해야 한다.
4. 충청북도, [통계정보시스템](https://www.chungbuk.go.kr/stat/index.do) 및 local metadata의
   [지역내총생산 게시 경로](https://www.chungbuk.go.kr/stat/selectBbsNttList.do?bbsNo=186&key=1411).
   **직접근거:** 작성기관 통계 시스템과 2023 시군단위 GRDP 추계 관련 게시가 존재하고, local
   metadata에는 공식 승인번호와 담당부서 연락처가 있다. **추론:** 2000–2023이라는 긴 reference
   span은 boundary-consistent panel을 자동 보장하지 않는다.
5. KOSIS/국가데이터처, [시도별 시군구 GRDP 항목 표준화 관련 공식 답변](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=24926).
   **직접근거:** 국가데이터처는 광역지자체별 계정과 시군구 생산계정의 작성 주체가 다르다고
   설명한다. 해당 공식 페이지는 시도 DB의 item 명칭과 명목/실질 표기가 일관되지 않는 문제도
   기록한다. **추론:** 세 table은 하나의 physical family로 합치지 않고 각 provider/table
   snapshot을 별도 family로 취급하며, 공통 regex가 아니라 table별 item contract를 잠근다.
6. 국가데이터처 통계설명자료 링크는 각 metadata의 `statLinkInfo.linkStatComment`가
   [국가통계 설명자료](https://www.k-stat.go.kr/metasvc/msba100/statsdcdta)를 가리킨다.
   **직접근거:** 각 표가 승인통계와 작성기관 설명자료에 연결된다. **추론:** exact table-specific
   symbol/price methodology 문서가 회수되기 전 suppression과 other gate는 UNKNOWN이다.

## 적용 가능한 가정

1. 공식 item label이 `지역내총부가가치(명목)`이고 unit이 `백만원`인 동일 table slice는
   current-price level 후보로 취급할 수 있다.
2. 같은 metadata dimension에 있는 시도 1행은 explicit parent 후보, 나머지 시군 행은 declared
   child universe 후보로 취급할 수 있다.
3. Reference period와 KOSIS renewal/retrieval 시점은 분리한다. 이번 세 panel은 모두
   `LATEST_CURRENT_SNAPSHOT_RETROSPECTIVE`이며 first-release 주장을 하지 않는다.
4. Provider/table가 다른 세 source는 서로 다른 physical family 후보로 둘 수 있다. 단, 이후
   identical upstream compiled file/hash가 발견되면 즉시 한 family로 병합한다.
5. ERS “문화 및 기타서비스업”은 공식 broad activity child이지 suppressed residual bucket이
   아니다. 이름에 “기타”가 있다는 이유로 삭제하거나 다른 child에 재배분하지 않는다.

## 확인되지 않은 가정

1. Parent와 children이 같은 사업장 귀속, extra-regio, product tax, industry attribution을 사용한다.
2. 모든 declared child가 모든 year×activity에서 numeric observed이고 X, dash, blank가 없다.
3. Parent가 child 합과 rounding tolerance 내에서 닫힌다.
4. 경북 2020–2023, 전남 2005–2023, 충북 2000–2023의 geography code가 기간 내 complete·unique다.
5. 각 source의 KOSIS `renewalDate`가 revision date인지 단순 metadata 갱신일인지 확정돼 있다.
6. 사업체·종사자 등 target-independent feature가 각 outer cutoff 이전에 사용 가능하다.
7. 전남 industry activity 16개가 모든 period에서 동일 classification universe다.

## hard blocker

- Item/unit이 표별 official codebook으로 current price임을 확정하지 못하면
  `UNKNOWN_UNIT_FAIL`.
- X, dash, blank, 비밀보호 또는 unknown other가 한 child라도 남으면 그 block은 제외한다. 0 대체,
  parent residual 복원, 성능을 본 coarsening은 금지한다.
- Explicit parent와 child가 동일 item·unit·period·population이 아니면 route를 차단한다.
- Complete child rate가 eligible block 안에서 100%가 아니거나 crosswalk unresolved row가 1개라도
  있으면 numeric 실행을 열지 않는다.
- Eligible outer cluster<3, parent block<30, outer당 block<5면 후보 실행을 금지한다.
- Current snapshot을 historical first-release/as-of로 backdate하거나 여러 provider table을 근거 없이
  independent family로 세면 veto다.

## 권장 route와 이유

`S-GB37`을 첫 schema-resolution 대상으로 권한다. 포항을 직접 child로 포함하고, 경북 parent와
23개 시군, A3 명목 GRVA, 백만원, 4개 year, 17 activity가 한 table metadata에 명시돼 Goal의
spatial-first relevance가 가장 높다. 다만 68개는 potential block일 뿐이므로 symbol/status-only
audit에서 30개 이상 complete block과 3개 outer year를 확인해야 한다.

경북이 suppression 또는 boundary hard fail이면 결과를 보지 않은 고정 순서로 `S-JN36`, 이어서
`S-CB33`을 검사한다. 두 장기 표는 potential coverage가 크지만 boundary/revision 위험도 더 크다.
세 공간 후보가 모두 실패한 경우에만 `I-JN36` broad-activity current-price allocation으로 한 번
전환한다. MMS를 두 번째 산업 fallback으로 추가하지 않는다.

Route lock 전 필수 registry fields는 source hash, table/item/unit, reference years, KOSIS renewal,
first-release-known flag, physical family, explicit parent code, complete child code list, raw symbol map,
other status, geography/industry crosswalk hash, potential/eligible block count다.

## kill criterion

1. S-GB37에서 complete current-price block 30개, outer year 3개, outer당 block 5개 중 하나라도
   미달하면 경북 numeric은 kill하고 S-JN36으로 이동한다.
2. S-JN36/S-CB33의 긴 span을 유지하려면 one-to-one 또는 lossless many-to-one crosswalk가
   필요하다. Stable subset으로도 coverage minimum을 못 채우면 해당 후보를 kill한다.
3. 세 공간 후보 모두 suppression-safe complete block 또는 target-independent feature를 확보하지
   못하면 공간 route를 종료한다.
4. I-JN36에서 U10 parent와 16 child가 complete하지 않거나 KSIC/activity bridge가 lossless하지
   않으면 `BLOCKED_ALL_NUMERIC_ROUTES`로 종료한다.
5. 어떤 후보도 raw value를 열어 usable subset을 정한 뒤 registry를 고치는 방식으로 구제하지
   않는다. 그러한 선택이 필요하면 즉시 veto다.

## 다음 agent가 반박해야 할 핵심 주장

**경상북도 `216/DT_GRDP202037_02`는 포항을 포함한 spatial-first current-price additive panel의
가장 직접적인 공식 후보이며, symbol·closure·boundary·feature gate만 값/결과 비의존적으로 닫히면
S-GB37을 다른 지역 장기 panel보다 먼저 route lock해야 한다.**

다음 agent는 특히 (1) 경상북도 parent와 23개 시군의 모집단 일치, (2) 2020–2023 군위 등 경계
처리, (3) A3의 dash/suppression 의미, (4) U10/17 activity의 complete support, (5) potential
68 block 중 실제 eligible minimum을 반박해야 한다. 이 주장이 깨지면 사전 고정 순서대로 전남,
충북을 검토하며, 성능을 근거로 지역을 고르지 않는다.
