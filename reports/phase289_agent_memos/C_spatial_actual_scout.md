# 역할

`C spatial_actual_scout` Round 0 독립 memo다. 공식 1차 출처의 availability·schema·provenance만 확인했고, 후보 actual 값과 모델 결과는 열지 않았다. 다른 Phase289 memo는 읽지 않았다.

- 작업 branch: `codex/pohang-phase289-upper-actual-analog-validation`
- 기준 HEAD: `89e42f376c400ae3fe586978beef1f0f71d8411f`
- instruction chain: `/Users/bellhundred/git-repo/AGENTS.md`; `docs/index.md`는 저장소에 없음
- 변경 범위: 이 memo 한 파일만 추가; 기존 staged 11개와 기타 dirty/untracked 파일은 변경하지 않음
- 후보 축소 결과: 2개. 수치 실행 우선순위는 `S-MMS`가 1위, `S-GRDP`가 2위다.

## 확인한 사실

1. 공간 축에서 직접 검증해야 하는 것은 부모 총량 합계가 아니라, 동일 연도·업종 정의의 child 지역 actual share다. Reconciliation 후 합계 일치는 accuracy 증거가 아니다.
2. KOSIS `101/DT_1FS1001_S`는 광업제조업조사의 `시도(시군구)/산업분류별 주요지표(10인 이상)` 표다. 공식 대량통계 목록에 2020·2021·2022 연도별 CSV가 존재하고, 각 파일의 생성일은 2020·2021년분 `2023-02-01`, 2022년분 `2024-01-31`로 표시된다. 정확히 3개 outer year를 구성할 수 있다.
3. 광업제조업조사는 광업·제조업 중 종사자 10인 이상 사업체를 사업체 소재지 기준으로 매년 조사하며, 시군구 범위로 공표한다. 조사 항목에는 사업체수·종사자수·급여액·출하액·주요생산비·부가가치·유형자산이 포함된다. 출하액과 조사 부가가치는 각각 그 estimand의 공식 direct survey actual이지만, 전 사업체 매출 또는 국민계정 GVA는 아니다.
4. 로컬 KOSIS current metadata `data/raw/kosis_101_DT_1FS1101_metadata.json`에서 후속 11차 표의 schema는 지역 283, 산업 807, 항목 7, 2020~2024, `downloadable=true`, renewal `2026-04-10`으로 확인된다. 이는 schema·현재 snapshot 수령증이며 10차 표의 actual 값을 대신하지 않는다. 해당 metadata SHA-256은 `403b695c2140b8f56667d5038c508966efac388e80095ca806e835a083a97c76`이다.
5. 2020~2022 `S-MMS`는 하나의 국가데이터처 표 안에서 시도 parent와 시군구 child, 동일 KSIC 10차 산업, 동일 연도, 동일 조사항목을 공유한다. 따라서 부모와 child의 construct 동형성은 후보 중 가장 강하다.
6. 시군구 GRDP는 광역시도별로 작성·공표된다. KOSIS의 2020년 기준 각 시도 표는 부모 시도와 child 시군구, 17개 공통 경제활동 구조, 명목·실질 산출/GVA 항목을 함께 제공한다. 로컬 공식 metadata가 있는 14개 2020년 기준 표의 교집합은 2020~2022 최소 3년을 모두 포함한다. 실행 universe는 이 14개를 상한으로 두고, 원문 전수·공통 schema 확인 후 다시 폐쇄해야 한다.
7. 경상북도 표 `216/DT_GRDP202037_02`의 schema는 경상북도 parent + 23개 child 시군, 17개 경제활동, 9개 항목, 2020~2023이다. primary criterion으로 고정 가능한 항목은 `지역내총부가가치(명목)`이다. 현재 metadata renewal은 `2026-07-03`, SHA-256은 `e69ee30ffbad343be46bc8b12f915cca2148816f7aaa0d2ed0ed3e372f7a6a93`이다.
8. 경상북도 공식 게시판은 2020년 기준 결과를 2022-12-29에, 2021년 기준 결과를 2023-12-28에 게시했고 2021년분 첨부파일에 `수정_2402221`을 명시했다. 따라서 current KOSIS 값을 first-release vintage로 보면 안 된다.
9. KOSIS 공식 답변은 시군구 GRDP가 독립 지방자치단체 기준이며 특별시·광역시의 법정구는 포함하지만 도 소속 시의 행정구는 제외한다고 확인한다. 따라서 포항시→남·북구와 같은 `시군구→일반구` GRDP actual은 이 source로 구성할 수 없다.
10. 행정안전부는 시행일이 붙은 행정동·법정동 변경 이력과 말소코드 포함 주소코드를 제공한다. 다만 MOIS 주소코드와 KOSIS 표 내부 region code를 같은 코드라고 가정하면 안 되며, `reference year × KOSIS label/code × MOIS/KOSTAT official code`를 명시적으로 대조해야 한다.

## 사용 가능한 데이터

### 후보 1 — `S-MMS` (최우선)

| 항목 | 판정 |
| --- | --- |
| 공식 source | KOSIS `101/DT_1FS1001_S`, 광업제조업조사 |
| analog | 시도→시군구, KSIC 10차 광업·제조업, 2020~2022 연간 |
| primary actual | 연간 출하액; direct survey actual for shipment estimand |
| secondary actual | 조사 부가가치; 국민계정 GVA와 산식이 다르므로 별도 secondary |
| 동일 정의 | 하나의 표에서 parent/child·산업·연도·항목 공유: PASS |
| outer block | 시도×연도; 3 outer year 또는 leave-one-province-out 조합 가능 |
| coverage | B·C, 종사자 10인 이상 사업체; 전수조사 범위 |
| KSIC | 제10차; 후속 11차 표와 결과를 섞지 않음 |
| raw 확보 | KOSIS 연도별 bulk CSV 원문 즉시 다운로드 가능; Phase289 전용 raw path/SHA는 아직 없음 |
| vintage | 연도별 archive file과 생성일은 있지만 first-release/revision history는 입증되지 않음 |
| 결정 | `GO_FOR_PREREGISTRATION_ONLY`; lineage·code·suppression 게이트 후 수치 실행 |

### 후보 2 — `S-GRDP` (보조)

| 항목 | 판정 |
| --- | --- |
| 공식 source | KOSIS 2020년 기준 시도별 경제활동별 시군구 GVA table family |
| analog | 시도→시군구/자치구, 17개 공통 경제활동, 2020~2022 공통 연간 |
| primary actual | `지역내총부가가치(명목)`; direct official estimate for that GVA estimand |
| 동일 정의 | 각 시도 표 내 parent/child는 PASS; 시도 간 작성·개정 일정은 다므로 family 전체는 LIMITED |
| outer block | 최소 14개 시도 × 2020~2022; 각 parent에 child 2개 이상인 블록만 사용 |
| industry | KSIC code 그 자체가 아닌 regional-account 17-activity aggregation; 사전 교집 label 완전성 검사 필수 |
| raw 확보 | 14개 KOSIS metadata/HTML은 로컬에 존재; 실행용 연도별 원문·SHA는 새 폐쇄 inventory로 수집 가능 |
| vintage | current revised snapshot. 경북 2021년분은 공식 수정 흔적이 있어 first-release 재현 불가 |
| 결정 | `LIMITED_BACKUP`; `S-MMS`보다 시간·지역·산업 harmonization 위험이 큼 |

### 제안 registry 행 1

```text
axis=spatial
source_id=S_KOSIS_MMS_KSIC10_2020_2022
institution=국가데이터처
dataset_name=광업제조업조사 시도(시군구)/산업분류별 주요지표(10인 이상), 101/DT_1FS1001_S
target_variable=연간 출하액(primary); 조사 부가가치(secondary, separate claim)
actual_or_proxy=OFFICIAL_DIRECT_SURVEY_ACTUAL_FOR_ITS_OWN_ESTIMAND__ANALOG_NOT_FINE_TARGET_ACTUAL
geography_parent=시도
geography_child=시군구(자치구 포함 여부는 codebook freeze 후 확정)
industry_parent=SAME_KSIC10_INDUSTRY_FIXED_FOR_SPATIAL_AXIS
industry_child=SAME_KSIC10_INDUSTRY_FIXED_FOR_SPATIAL_AXIS
period_parent=annual
period_child=annual
reference_start=2020
reference_end=2022
release_date=NOT_PROVEN_AS_FIRST_RELEASE;provider_bulk_file_generation=2023-02-01(2020/2021),2024-01-31(2022)
revision_date=UNKNOWN_NO_PROVIDER_REVISION_LEDGER_CAPTURED
historical_vintage=PARTIAL_ARCHIVED_YEAR_FILE_NOT_FIRST_RELEASE_PROVEN
ksic_revision=KSIC_10
coverage=B_C_ESTABLISHMENTS_WITH_10_OR_MORE_PERSONS
suppression_rule=UNKNOWN_PROVIDER_CONFIDENTIALITY_RULE__MUST_BE_CAPTURED_AND_NEVER_ZERO_FILLED
available_at_prediction_time=OUTCOME_ONLY_FALSE_AS_FEATURE_UNTIL_RELEASE;held_out_child_actual_sealed
raw_path=data/raw/phase289_upper_actual/S_KOSIS_MMS_KSIC10_2020_2022/<provider_original>
sha256=TO_BE_CAPTURED_BEFORE_VALUE_PARSE
use_decision=GO_FOR_PREREGISTRATION_ONLY
limitation=manufacturing_only;10plus_scope;shipment_not_sales;survey_VA_not_national_accounts_GVA;prior-development-exposure-audit-required
```

### 제안 registry 행 2

```text
axis=spatial
source_id=S_KOSIS_PROVINCIAL_SIGUNGU_GRDP_2020BASIS_2020_2022
institution=각 시도(공표)·KOSIS(제공)
dataset_name=2020년 기준 시도별 경제활동별 시군구 지역내총부가가치 table family
target_variable=지역내총부가가치(명목)
actual_or_proxy=OFFICIAL_DIRECT_COMPILED_ACTUAL_FOR_SIGUNGU_GVA_ESTIMAND__ANALOG_NOT_FINE_TARGET_ACTUAL
geography_parent=시도
geography_child=시군구_OR_METROPOLITAN_AUTONOMOUS_GU;ordinary_general_gu_excluded_from_GRDP
industry_parent=SAME_17_ACTIVITY_FIXED_FOR_SPATIAL_AXIS
industry_child=SAME_17_ACTIVITY_FIXED_FOR_SPATIAL_AXIS
period_parent=annual
period_child=annual
reference_start=2020
reference_end=2022
release_date=TABLE_AND_YEAR_SPECIFIC__CAPTURE_FROM_PROVINCIAL_POST_AND_KOSIS
revision_date=TABLE_SPECIFIC__GYEONGBUK_2021_HAS_OFFICIAL_2024-02-22_CORRECTION_TRACE
historical_vintage=CURRENT_REVISED_SNAPSHOT;FIRST_RELEASE_NOT_AVAILABLE_AS_COMPLETE_FAMILY
ksic_revision=REGIONAL_ACCOUNTS_17_ACTIVITY_2020_BASIS_NOT_DIRECT_KSIC_DIVISION_CODES
coverage=province-parent-and-child-sigungu;common-activity-intersection-only
suppression_rule=TABLE_SPECIFIC__MUST_BE_CAPTURED_BEFORE_RUN
available_at_prediction_time=OUTCOME_ONLY_FALSE_AS_FEATURE_UNTIL_RELEASE;held_out_child_actual_sealed
raw_path=data/raw/phase289_upper_actual/S_KOSIS_PROVINCIAL_SIGUNGU_GRDP_2020BASIS_2020_2022/<table>/<year>
sha256=TO_BE_CAPTURED_BEFORE_VALUE_PARSE
use_decision=LIMITED_BACKUP
limitation=decentralized-compilation;current-revised-vintage;17-broad-activities;cross-table-harmonization;no-do-level-general-gu
```

## 사용 불가능한 데이터

- 포항시→남·북구 경제활동별 GRDP: 도 소속 일반구는 시군구 GRDP 작성 대상이 아니므로 `NO-GO`.
- 공식 부모 시군구→일반구 연간 매출/GVA panel: 이번 schema-only 검색에서 같은 estimand의 복수 연도 panel을 확인하지 못했다.
- 전국사업체조사의 사업체수·종사자수: 공식 actual이지만 GVA/매출 공간 criterion이 아니므로 feature/baseline 역할만 가능.
- 공장등록·산업단지·전력·시설 소재지: feature/proxy이며 child 출하액/GVA actual이 아니다.
- KOSIS current metadata의 `renewalDate`: first release date나 historical as-of 값이 아니므로 과거 예측시점 vintage로 쓰지 않는다.
- 수정 후 GRDP current 값을 최초 공표치로 소급하는 것: 불가.
- 표 안의 동시점 사업체수·종사자수를 같은 표의 출하액/GVA 예측 feature로 사용: 해당 outer cutoff 당시 미공표였다면 누수이므로 불가.

## 권장 실험

1. Sol에는 `S-MMS`만 primary spatial route로 제출하고 `S-GRDP`는 fallback/construct triangulation으로 유지한다. 두 actual을 결과를 본 뒤 교체하지 않는다.
2. `S-MMS` primary criterion은 KSIC 10차 division × 연간 출하액 child share로 고정한다. 조사 부가가치는 사전등록된 secondary로만 분리하고 더 잘 나오는 항목을 사후 선택하지 않는다.
3. 기본 outer split은 `leave-one-province-year-out`이며, 최소 세 연도 2020·2021·2022를 각각 outer로 적어도 한 번씩 둔다. 추가 검사는 leave-one-province-out, leave-one-industry-out이다. 같은 parent의 child share 합은 1이므로 child row를 독립 표본으로 세지 않는다.
4. parent/child universe는 평가 actual을 열기 전에 고정한다. `parent→child` 계층이 공식 codebook에서 확인되고, child가 두 개 이상이며, 동일 연도 행정구역 crosswalk가 완전하고, 비밀보호 최소 coverage를 통과한 parent-industry-year만 사용한다.
5. KOSIS bulk CSV는 target column을 parse하기 전 별도 raw directory에 원문 그대로 저장하고 path·byte size·retrieval UTC·SHA-256·provider file date를 lock한다. schema/code/suppression audit와 outcome unseal를 별도 단계로 둔다.
6. `S-GRDP`를 실행하려면 현재 schema를 확인한 14개 시도 표의 2020~2022 교집에서 동일 `명목 GVA`·17 경제활동·지역 계층을 전수 대조하고, 시도별 최초공표·수정 상태를 별도 컬럼으로 동결한다.
7. 기존 Phase278에서 사용 가능한 feature family만 parent 내 share/rank/z-score로 집계한다. outer child actual, 같은 공표파일의 동시점 보조항목, 수정 후 child-derived weight는 feature에서 제외한다.

## 반증 가능한 가설

- `H-S1`: 사전동결한 spatial candidate는 `S-MMS` 출하액 child share에서 Phase278형 indicator baseline보다 overall WMAPE를 상대 1% 이상 줄이고, outer parent block 과반에서 승리하며, macro-province WMAPE를 악화시키지 않는다.
- `H-S1-falsifier`: 최적 shrinkage가 0이거나, outer block 승리가 과반 미만이거나, worst parent-group 악화가 2%p를 초과하거나, 새 20% APE 초과 cell이 1개라도 생기면 가설을 기각한다.
- `H-S2`: 같은 candidate가 `S-GRDP` 명목 GVA child share에서도 방향·macro 게이트를 통과한다.
- `H-transfer-falsifier`: `S-MMS`에서만 PASS하고 `S-GRDP`의 비제조 activity 또는 small-region macro metric에서 악화하면 결론은 `manufacturing-only upper analog`로 제한하고 세부 전산업 공간 연산자로 전이하지 않는다.
- `H-code-falsifier`: 연도별 지역 code/label/crosswalk의 parent coverage가 100%가 아니거나 parent-child 중복이 있으면 해당 source를 numeric 실험에서 전체 BLOCKED 처리한다.

## Hard gate

| gate | `S-MMS` | `S-GRDP` | 실행 조건 |
| --- | --- | --- | --- |
| 공식 parent·child actual | PASS | PASS | provider original의 동일 표/estimand |
| 동일 산업·연도 | PASS | PASS within table; LIMITED across tables | 교집 industry label/year 전수 일치 |
| 최소 3 outer block | PASS | PASS | 최소 2020·2021·2022 + 복수 parent |
| 행정구역 crosswalk | CONDITIONAL | CONDITIONAL | 연도별 KOSIS↔공식 코드 100%, 중복 0 |
| KSIC/revision | PASS if KSIC10-only | LIMITED, 17 activity | 10·11차 표 혼합 금지; GRDP mapping 사전동결 |
| actual/proxy 구분 | PASS for own estimand | PASS for own estimand | fine actual 주장 금지 |
| suppression coverage | CONDITIONAL | CONDITIONAL | 공식 symbol/rule·denominator 완전성 동결 |
| historical vintage | LIMITED | FAIL for first-release family | current revised가 필요한 후행 유사검증으로만 제한 |
| 기존 결과 노출 | CONDITIONAL | CONDITIONAL | A lineage guard가 최소 3 unexposed/equivalent block 확인; 불가 시 developmental only |
| target 미열람 lock | NOT YET LOCKED | NOT YET LOCKED | raw SHA·universe·split·metric prereg 후만 unseal |

별도 `시군구→일반구` route는 같은 estimand의 3-block actual을 확인하지 못했으므로 `NO-GO`다. 광역시→자치구를 포항시→일반구와 같은 제도적 단위라고 표현하지 않는다.

## 누수·개념 위험

- 광업제조업조사 출하액은 출하 construct이며 전 사업체 회계상 매출이 아니다. 종사자 10인 미만 사업체가 빠진다.
- 광업제조업조사 부가가치는 `생산액-주요중간투입비`로, 국민계정/지역계정 GVA와 동일하지 않다.
- 사업체 소재지는 공사 수행지, 시설 service area, 법인 본사 소재지와 다르다. `S-MMS`는 사업체/local-unit 소재지 spatial analog로만 사용한다.
- GRDP는 각 시도가 작성하므로 표 간 공표시점·수정·추계 차이가 있다. current table의 2020년 기준 값을 과거 first release로 사용하면 vintage 누수다.
- 부모 총량과 child actual이 같은 표에 있는 것은 동형성의 장점이지만, 평가 child actual에서 만든 동시점 weight를 feature로 쓰는 것은 누수다.
- 이전 phase가 광업제조업조사·GRDP 값을 이미 열었을 가능성이 높다. 로컬 값 파일은 자동으로 confirmatory가 아니며, A agent의 exposure manifest가 해당 block을 `unexposed` 또는 동등 holdout으로 입증해야 한다.
- KOSIS 공식 표의 parent total이 child 합과 다르면 자동 scaling으로 숨기지 않고 `source accounting gap`으로 보고한다. Reconciliation 전 오차와 후 오차를 분리한다.
- 비밀보호 cell을 0으로 대체하거나 parent 잔차로 역산하면 pseudo-actual이다. 해당 parent-industry-year block을 제외하고 coverage를 보고한다.
- 광역시 자치구와 도 소속 시의 일반구는 자치·통계작성 단위가 다르다. 자치구 PASS를 포항 남·북구 direct validation으로 표현하지 않는다.

## 참고한 공식자료·논문

공식 1차 출처만 사용했다. 논문은 이 availability/schema scout의 근거로 사용하지 않았다.

- 국가데이터처 KOSIS, 광업제조업조사 `101/DT_1FS1001_S` 연도별 대량 CSV 목록: https://kosis.kr/statisticsList/mass/mass_list.jsp?org_id=101&process=statHtml&tbl_id=DT_1FS1001_S&vw_cd=MT_ZTITLE
- 국가데이터처 KOSIS, 후속 11차 표 `101/DT_1FS1101`: https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1FS1101&conn_path=I3
- 국가데이터처, `광업제조업조사 2024년 정기통계품질진단`: https://sri.kostat.go.kr/boardDownload.es?bid=67&list_no=434313&seq=1
- 국가데이터처, 제10차 KSIC 개정·고시(시행 2017-07-01): https://www.kostat.go.kr/boardDownload.es?bid=246&list_no=358710&seq=4
- KOSIS 경상북도 `216/DT_GRDP202037_02`: https://kosis.kr/statHtml/statHtml.do?orgId=216&tblId=DT_GRDP202037_02&conn_path=I2
- KOSIS 경기도 `210/DT_GRDP008_2020`: https://kosis.kr/statHtml/statHtml.do?orgId=210&tblId=DT_GRDP008_2020&conn_path=I2
- KOSIS 공식 답변, 시군구 GRDP 작성기관·대상 지역: https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=25789
- KOSIS 공식 답변, 시군구 GRDP 기준년·작성/공표 차이: https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=18557
- 경상북도, `2023년 기준 시군단위 지역내총생산 추계 결과`(게시 2026-06-18): https://www.gb.go.kr/Sub/open_contents/section/datastat/page.do?BD_CODE=stat_grdp&B_LEVEL=0&B_NUM=260618201&B_STEP=260618200&Start=0&V_NUM=21&bdName=&cmd=2&dept_code=&dept_name=&key=0&mnu_uid=7879&p1=0&p2=0&tbbscode1=stat_grdp&word=
- 경상북도, `2021년 기준 시군단위 지역내총생산 추계 결과` 및 수정 첨부: https://www.gb.go.kr/Sub/open_contents/section/datastat/page.do?BD_CODE=stat_grdp&B_LEVEL=0&B_NUM=260309701&B_STEP=260309700&Start=0&V_NUM=19&bdName=&cmd=2&dept_code=&dept_name=&key=0&mnu_uid=7879&p1=0&p2=0&tbbscode1=stat_grdp&word=
- 행정안전부, 행정동·법정동 변경이력: https://jumin.mois.go.kr/admdLgdnChngPopup.do
- 행정안전부, 2020년 시행 주소코드·말소코드 예시: https://mois.go.kr/frt/bbs/type001/commonSelectBoardArticle.do?bbsId=BBSMSTR_000000000052&nttId=75252

## GO / LIMITED / NO-GO

**종합: `LIMITED`**

- `S-MMS`: **`GO_FOR_PREREGISTRATION_ONLY`**. 공식 direct survey actual, 동일 parent/child·KSIC·year 정의, 3개 outer year, 원문 확보 가능성을 충족한다. 다만 평가 값 미열람 lock, prior exposure, 연도별 코드, suppression rule, first-release 한계를 사전에 닫아야 수치 실행할 수 있다.
- `S-GRDP`: **`LIMITED_BACKUP`**. GVA construct와 전산업 coverage는 더 가깝지만, 시도별 분산 작성, current revised vintage, 17개 광의 activity, 행정구역/공표일 harmonization 한계로 `S-MMS`보다 후순위다.
- `시군구→일반구`: **`NO-GO`**. 포항 남·북구와 같은 도 소속 일반구의 동일 estimand 3-block official actual을 확인하지 못했다.
- 최대 허용 주장: `upper-resolution spatial analog candidate for a manufacturing establishment-location task`. 최종 읍면동×소분류×월 GVA/매출 accuracy, 포항 남·북구 direct validation, 또는 평균 5% 이내 달성 주장은 아니다.
