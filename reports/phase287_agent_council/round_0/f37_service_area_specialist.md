# 역할

F37에서 **처리시설 소재지**와 **하수 발생·처리 서비스권역**을 분리해, 포항시 시설×연도×남구/북구 service fraction을 공식적으로 또는 제3자가 같은 원자료로 재현 가능하게 만들 수 있는지를 outcome-blind로 감사한다. 이 memo는 후보 share나 target outcome 값을 계산·열람·보고하지 않는다.

## 확인한 사실

- **[사실·한국환경공단 원파일/포털]** 공공데이터포털의 한국환경공단 「공공하수처리시설 현황」은 전국 공공처리시설의 명칭·소재지·용량·실제 유입하수량·방류량 등 시설 단위 현황을 연간으로 제공한다. 2024 포털 메타데이터는 시간범위를 2015–2024년, 갱신주기를 연간으로, 제공근거를 하수도법으로 표시한다. 포털에는 공란이 다수 있을 수 있다는 주의도 있다. [공공데이터포털](https://www.data.go.kr/data/3073222/fileData.do)
- **[사실·로컬 공식 원파일 감사]** `data/raw/keco/public_sewer_facilities/2026-08-11/`의 공식 원파일 10개는 기준일 2015-12-31부터 2024-12-31까지이며, `source_audit.csv`에 파일별 data.go.kr 식별자, 등록일, retrieval date, SHA-256, 인코딩, 행수와 헤더가 보존되어 있다. Phase286 정규화는 포항시 124 facility-year와 canonical facility 14개를 기록했지만, 이는 시설 activity 계보이지 구별 서비스권역 증명은 아니다.
- **[사실·정의/단위]** 2015·2016 파일에는 `유입량`, `처리량`이 있으나 `방류량`이라는 명시 열이 없다. 2017년부터 `유입하수량`, `방류량`이 별도 열로 나타난다. 2018년 파일은 `시설용량(톤/일)`, `유입하수량(톤/일)`, `방류량(톤/일)`처럼 일 단위를 명시하지만, 다른 연도 raw header는 같은 단위를 일관되게 명시하지 않는다. 따라서 2015·2016의 `처리량`을 후년의 `방류량`으로 동치 처리하거나, 헤더에 없는 단위를 사후 가정할 수 없다.
- **[사실·release/revision]** 로컬 source ledger의 파일별 등록일은 2015=2019-09-16, 2016=2020-12-07, 2017=2021-04-01, 2018=2021-07-01, 2019=2021-09-27, 2020=2022-04-07, 2021=2023-03-29, 2022=2024-09-11, 2023=2025-04-22, 2024=2025-09-04이다. 현재 포털 2024 metadata는 수정일 2026-03-18도 표시한다. 그러므로 로컬 hash-고정 파일은 재현 입력일 뿐, 최신 정정본이나 과거 당시-가용 vintage라고 단정할 수 없다.
- **[사실·포항시]** 포항시 공식 하수처리장 페이지는 주요 시설별 처리용량과 수혜인구를 시설 단위로 제시한다. 같은 페이지에서 확인한 텍스트에는 처리구역 경계, 시설별 남구/북구 수혜인구, 관로/차집관로의 유입방향 또는 시설별 연도별 외부유입량 표가 없다. [포항시 하수처리장](https://pohang.go.kr/dept/contents.do?mid=0201020000)
- **[사실·계획/통폐합 관련 공개성]** KDI PIMAC에 공개된 포항 공공하수처리시설 개선사업 공고는 2012·2020년 하수도정비기본계획 변경 자료를 기본 열람자료로 열거하고, 정해진 기간의 현장 열람을 안내한다. 또한 포항 시설의 개량 및 분뇨·음폐수·재이용시설 역세척수/RO 농축수 연계처리를 명시한다. 이는 시설 연계·외부성 가능성을 보여주지만, 공개 웹 본문만으로 구별 발생량 fraction을 산출할 수는 없다. [KDI PIMAC 공고](https://pimac.kdi.re.kr/notice/accept_view.jsp?pageNo=7&seq_no=21980&showListSize=10)
- **[사실·기존 fail-closed 구현]** Phase286 verifier는 14개 canonical facility 모두에 official Nam-gu/Buk-gu fraction이 없다고 기록하고, 소재지 shortcut=false, candidate share computed=false, mapping gate=FAIL을 강제한다. 이 감사 범위는 “자료가 전 기관에 존재하지 않는다”가 아니라 “검사한 공개·로컬 공식 증거로는 fraction을 확보하지 못했다”는 한정된 결론이다.
- **[추론]** 처리인구는 서비스 범위의 보조 증거가 될 수 있으나, 그 자체만으로 산업 하수·외부 반입수·누수/침입수 및 시간 변화까지 포함한 실제 유입량의 구별 fraction을 식별하지 않는다. 관로, 중계펌프, 유입계와 통폐합/우회 시점이 함께 필요하다.

## 확인하지 못한 사실

- 시설×연도×남구/북구의 공식 처리구역 polygon, polygon의 시설 ID와 계획 효력기간, 그리고 해당 polygon이 어느 시설로 유입되는지의 연결표.
- 시설×연도×구별 처리인구 또는 하수발생량(생활·산업·외부반입을 구분)과 분모가 되는 시설 총량.
- 관로/차집관로·중계펌프·유량계의 공간 geometry, flow direction, 유량계 ID, 측정기간·단위, 시설 연결 및 구 경계 교차 정보.
- 연계처리·역외유입·분뇨/음폐수/침출수·재이용 역세척수의 발생지, 반입량, 시설별 귀속 및 연도별 기록.
- 시설 신설·증설·장량 단계 변화·통폐합·우회/관로 전환의 effective date와 전후 service-area crosswalk.
- 위 자료가 공개 다운로드 가능한지, 정보공개청구/계획도서 열람으로만 가능한지, 그리고 2015–2024의 historical revision/vintage가 보존됐는지.

## 현재 실험설계의 가장 큰 위험 3개

1. **공간귀속 오류:** 시설 주소는 처리 위치일 뿐 발생지 권역이 아니다. 소재지 100% 귀속은 금지하며, 주소를 polygon·처리인구·계측 자료의 대체물로 쓸 수 없다.
2. **유량 의미·단위 오류:** 2015–2016 `처리량`과 후년 `방류량`을 동일 시계열로 합치거나, 일 단위가 명시되지 않은 연도의 raw 값을 단위검증 없이 비교하면 후보 정의가 바뀐다. capacity-only fraction도 실제 발생량/유입량 fraction이 아니므로 금지한다.
3. **동태 네트워크 누락:** 시설 증설·통폐합, 관로 전환, 외부반입/연계처리를 고정된 시설명·정적 권역으로 처리하면 year-specific fraction이 틀릴 수 있다. 특히 외부반입은 구 주민·사업체에서 발생한 하수와 같은 공간 단위가 아닐 수 있다.

## 제안 route 최대 2개

### Route 1 — 계획 GIS + 공식 처리인구/발생량 기반 재현 mapping (conditional)

하수도정비기본계획의 연도별 처리구역 도형과 시설별 연결표를 공식 원본으로 확보하고, 구 경계와 overlay한다. 한 시설 권역이 두 구에 걸치면 면적비가 아니라 같은 기준연도의 시설×세부공간 단위 공식 처리인구 또는 하수발생량으로 fraction을 산출한다. 외부반입/연계처리는 별도 행으로 분리하거나 공식적으로 시설 유입총량에 포함되는지 명시한다. 이후에만 `유입하수량` 후보를 산출할 수 있다.

### Route 2 — 관로/유량계 원장 기반 발생지→시설 flow mapping (conditional, Route 1보다 우선)

시설 유입 전 차집관로·중계펌프·유량계의 구별/집수구별 계측 원장을 사용해, 연도별 발생지 flow를 시설로 연결한다. 시설 총 유입량과 계측 component 합의 회계오차를 검증하고, 외부반입·우회·통폐합을 별도 component로 남긴다. 이는 처리인구 가중보다 실제 유입량에 가까운 mapping이지만, 계측 coverage가 불완전하면 계산하지 않는다.

## 각 route의 hard gate

| Route | 계산 전 모두 PASS해야 하는 hard gate | FAIL 시 조치 |
| --- | --- | --- |
| 1 | (a) 시설 ID·계획 효력시작/종료일이 붙은 공식 처리구역 polygon, (b) 같은 기준연도의 공식 남·북구 경계, (c) 시설×세부공간×연도 처리인구 또는 하수발생량과 단위·분모 정의, (d) fraction 합=1·음수/공란=0 검증, (e) 외부반입·연계처리와 시설 신설/통폐합/관로변경 crosswalk, (f) 2015–2016은 유입량만 사용하고 `처리량`을 방류량으로 바꾸지 않음 | mapping FAIL; share 미산출 |
| 2 | (a) 유량계/관로/중계시설 ID와 geometry·방향·시설 연결, (b) 시설×집수구×측정기간 유입량 및 단위, (c) 집수구→남/북구 crosswalk, (d) 시설 총 유입량과 component 합의 사전정한 허용오차 내 reconciliation, (e) 외부반입·우회·결측/추정값 flag, (f) 신설·통폐합 effective-date crosswalk | mapping FAIL; share 미산출 |

두 route 공통 금지: 시설 소재지로 fraction=1을 주는 것, 시설용량만으로 fraction을 만드는 것, outcome을 본 뒤 인구·면적·용량 가중치를 혼합하는 것. 별도로 동일 정의의 독립 구×F37 매출 actual이 사전분리된 최소 2개 city-year 없으면, mapping이 PASS해도 운영 채택 평가는 go가 아니다.

## 필요한 공식 데이터와 정확한 열

| source_id / 공식 보유·요청처 | 필요한 파일·기준일 | 정확한 최소 열 | 목적·제약 |
| --- | --- | --- | --- |
| KEC_PSF_2015_2024 / 한국환경공단·data.go.kr | 연도별 `공공하수처리시설 현황`; reference date, release/revision date, original-file SHA | `시도`, `구군`/`지역(시·군·구)`, `시설명`, `소재지`, `시설용량`, `유입량` 또는 `유입하수량`, 2017+ `방류량`, 2015–16 `처리량`, `가동개시일`, `연계처리량_*`, `운영주체`, `위탁업체명` | 시설 activity와 crosswalk. `처리량`은 방류량 대체 불가; header 단위·공란을 파일별 audit. |
| POHANG_PLAN_GIS / 포항시 맑은물사업본부 | 각 계획 변경본의 승인/고시일, 적용 시작·종료일, vector 처리구역 및 시설 연결 원본 | `plan_version`, `effective_from`, `effective_to`, `treatment_area_id`, `facility_id`, `geometry`, `coordinate_reference_system`, `source_scale`, `revision_flag` | Route 1의 geometry gate. 단순 PDF 그림/주소 목록은 불충분. |
| POHANG_SERVICE_BASIS / 포항시 또는 계획 산정 부속표 | 시설×읍면동/법정동/집수구×연도 처리인구 또는 하수발생량 | `year`, `facility_id`, `source_area_id`, `source_area_type`, `treated_population`, `domestic_wastewater_volume`, `industrial_wastewater_volume`, `unit`, `reference_period`, `inclusion_rule` | polygon 경계교차 시 fraction의 분자/분모. 인구만 있으면 actual-flow proxy임을 표시. |
| POHANG_NETWORK_FLOW / 포항시 운영대장·하수도통계 | 관로·중계펌프·유량계 GIS와 기간별 계측 원장 | `asset_id`, `asset_type`, `geometry`, `from_node`, `to_node`, `facility_id`, `meter_id`, `start_datetime`, `end_datetime`, `volume`, `unit`, `quality_flag`, `estimated_flag` | Route 2. 방향·계측기간·결측 flag 없으면 불충분. |
| POHANG_EXTERNAL_AND_CHANGELOG / 포항시·운영기관 | 외부반입/연계처리·통폐합·우회/증설 변경대장 | `year`, `facility_id_before`, `facility_id_after`, `change_type`, `effective_date`, `origin_area_id`, `origin_area_type`, `volume`, `unit`, `included_in_facility_inflow`, `evidence_id` | 외부유입 분리와 year-specific crosswalk. |
| GU_BOUNDARY_VERSION / 국가공간정보 또는 포항시 공식 경계 | 같은 기준일의 남구·북구 polygon | `boundary_id`, `gu_code`, `valid_from`, `valid_to`, `geometry`, `CRS`, `release_date`, `revision_date` | overlay 재현성. |

**source ledger 필수 메타데이터:** 위 모든 source에는 `source_id, agent, source_type, title, institution_or_authors, year, url_or_doi, accessed_at, reference_period, release_date, revision_date, historical_vintage_available, geography, industry_definition, claim_supported, limitations, local_file, sha256`를 붙인다. 현 로컬 KEC ledger는 상당 부분을 충족하지만 service-area source 자체가 없다.

## 적용 가능한 학술·공식 레퍼런스

- [한국환경공단 공공하수처리시설 현황](https://www.data.go.kr/data/3073222/fileData.do) — 시설 단위 fields·연간 주기·수정일 확인에만 사용한다. 서비스권역/구별 발생량을 제공한다고 해석하지 않는다.
- [포항시 하수처리장](https://pohang.go.kr/dept/contents.do?mid=0201020000) — 시설 단위 처리용량·수혜인구의 존재 확인에만 사용한다. 수혜인구를 구별 fraction으로 분해하는 근거는 아니다.
- [KDI PIMAC 포항 공공하수처리시설 개선사업 공고](https://pimac.kdi.re.kr/notice/accept_view.jsp?pageNo=7&seq_no=21980&showListSize=10) — 2012·2020 기본계획 변경자료와 연계처리·개량의 존재를 확인한다. 도형/계측 원장 공개를 뜻하지 않는다.
- [Eurostat, *Manual on regional accounts methods* (DOI: 10.2785/33649)](https://doi.org/10.2785/33649) — 공간귀속 근거와 대상 개념을 명시·재현해야 한다는 방법론적 참고다. 이 문헌은 하수 유입량을 사업체 소재지 F37 매출의 direct actual로 만들어 주지 않는다.

## 반증 가능한 가설

1. **H1 (Route 1):** 공식 계획 GIS와 시설×세부공간×연도 처리인구/발생량을 확보하면, 모든 active facility-year의 남구+북구 fraction은 1이고 각 분자는 시설·연도·출처까지 역추적 가능하다. **반증:** 한 active facility-year라도 도형·시설 연결·가중치·effective date 중 하나가 없거나 fraction 회계가 불일치하면 H1 기각 및 Route 1 no-go.
2. **H2 (Route 2):** 공식 유량계 원장은 구/집수구별 component와 시설 총 유입량을 사전정한 오차 안에서 reconcile하고, 외부반입/우회량을 식별한다. **반증:** 측정기간·단위·방향이 없거나 component 합이 총유입량과 reconcile되지 않으면 H2 기각 및 Route 2 no-go.
3. **H3 (time consistency):** 시설 신설·증설·통폐합·관로전환의 모든 시점이 year-specific mapping에 기록되어, 2015–2024에 동일 시설명만으로 권역을 고정하지 않는다. **반증:** 변경대장 또는 effective-date crosswalk가 없으면 해당 연도와 그 연도를 포함한 후보는 산출 불가다.

## 권고: go / conditional / no-go

**no-go for immediate F37 share computation; conditional only for evidence recovery.** 현재의 공식 공개 시설 파일과 확인한 포항시/KDI 공식 자료만으로는 facility×year×남/북 service fraction을 공식·재현 가능하게 계산할 수 없다. 따라서 후보 share, 성능값, 또는 facility-address/capacity allocation은 만들지 않는다. 다음 단일 재개조건은 포항시 보유 계획 GIS+시설연결+연도별 처리인구/발생량(또는 유량계 원장)+외부유입·통폐합 대장을 source ledger와 hash로 확보하여 Route 1 또는 Route 2의 모든 hard gate를 통과시키는 것이다. 그 후에도 독립 outcome gate는 별도로 PASS해야 한다.
