# 결론

현재 공개·로컬 증거만으로 포항 2024와 **동일 정의**인 `도시 내부 일반구 × KSIC 중분류 41 × 연간매출액` actual이 확인된 비교도시는 없다. 따라서 비교도시 독립 holdout은 지금 열 수 없으며 F41 data-availability gate는 비교도시 경로만 놓고 보면 `FAIL`이다. 포항은 2024 한 해만 exact actual이 있고 이미 discovery로 잠겼다.

다만 KOSIS 경제총조사 2015 표 `DT_1KI1510_10`은 시군구×KSIC 매출액을 제공하는 공식 **부분일치** 경로다. 일반구 코드가 실제 조회 가능한지, 2015 경제총조사 매출 정의·모집단이 포항 2024 사업체조사와 동등한지, KSIC 9차→10/11차 F41 crosswalk가 무손실인지가 아직 확인되지 않았다. 이 세 조건을 통과할 때에만 수원을 discovery, 고양을 1차 holdout, 용인을 예비 holdout으로 사용하도록 결과값을 보지 않고 역할을 사전 고정했다.

# 확인한 증거

## outcome 정의와 포항 가용성

- 로컬 파서 `scripts/collect_phase42_pohang_sources.py`는 포항 2024 압축파일의 통계표 10-2·10-3에서 남구·북구별 `사업체수, 종사자수, 매출액`을 읽으며 중분류 41을 포함한다. 생성물 `data/processed/partial_stats_phase42_pohang_gu_industry_actual.csv`에는 2024 한 해만 있다.
- 같은 파서는 포항 2023 공개파일에서 읍면동×중분류 `사업체수, 종사자수`만 읽고 매출액을 읽지 못한다. 즉 2023은 같은 outcome의 추가 평가연도가 아니다.
- 포항 공식 게시판은 2023·2024 결과를 별도 압축파일로 공표한다: https://bis.pohang.go.kr/portal/board/post/list.do?bcIdx=581&mid=0403010000
- 국가데이터처는 전국사업체조사의 조사항목에 연간매출액이 포함된다고 설명하지만, 2024 잠정결과의 공표 중심은 사업체수·종사자수다. “조사됨”과 “구×중분류 매출이 공개됨”은 동일하지 않다: https://www.kostat.go.kr/board.es?act=view&bid=233&list_no=429460&mid=a10301010000

## 비교도시 공개표 스크린

- 수원 공식 e-book은 2021·2022·2023 기준 보고서를 연속 공개한다. 2023 보고서 목차의 통계표 1~9는 사업체수·종사자수 표이며 구×중분류 매출표가 없다. 보고서가 장안·권선·팔달·영통 4개 구를 구분한다는 점은 확인됐지만 exact actual은 0년이다: https://news.suwon.go.kr/ebook/home/list.php?code=1511
- 고양 공식 페이지의 2024 기준 자료와 사전정보공표 파일은 덕양·일산동·일산서 3개 구의 사업체수·종사자수를 공개하나 매출액은 표시하지 않는다: https://www.goyang.go.kr/www/www03/www03_4/www03_4_3/www03_4_3_tab8.jsp 및 https://www.goyang.go.kr/www/publict/ntt/BD_selectPublictNtt.do?publictNttSn=285576&q_publictJobSn=
- 용인 KOSIS 기관별 트리의 2017~2024 사업체조사 표 제목은 산업소/중분류×구·동별 사업체수·종사자수이며 매출표가 확인되지 않는다: https://stat.kosis.kr/nsieu/view/tree.do?hOrg=629&id=629_629_62904%2AMT_OTITLE&task=branchView
- 청주 공식 통계시스템에는 2021 기준 산업 세세분류 자료가 있으나 검색 가능한 설명만으로는 상당·서원·흥덕·청원 4개 구×중분류 매출 actual을 확인할 수 없다: https://www.cheongju.go.kr/stat/contents.do?key=23409
- 창원 빅데이터 경제동향은 구별 산업 매출을 표시하지만 자료출처가 민간 KoDATA다. 공식 사업체조사와 모집단·비포착업체·매출 정의가 다르므로 동등한 official actual로 인정하지 않았다: https://bigdata.changwon.go.kr/economystat/home/content.do?menu=20&page=1
- 전국 건축인허가 표준데이터는 공통 후보도시에서 같은 source family를 쓸 수 있는 출발점이다. 다만 실제 파일별 역사기간·수행지 주소 완전성·취소/변경 중복률은 도시별로 다시 산출해야 한다: https://www.data.go.kr/data/15029176/standard.do
- 로컬 `scripts/run_phase108_collected_10_sigungu_generalization.py`는 KOSIS 2015 경제총조사 `DT_1KI1510_10`을 `시군구×KSIC 중분류×매출`로 사용한 이력이 있다. 이것은 비교도시 경로의 재개 단서지만 포항 2024 사업체조사와의 정의 동일성을 증명하지는 않는다: https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1KI1510_10

## outcome-blind 점수와 역할

점수는 actual 값을 전혀 보지 않고 다음 100점 규칙으로 산출했다: exact actual 연도·정의 35, KSIC 동일성 15, BuildingHUB 역사 coverage 15, 수행지 귀속 10, 경계안정성 10, 기계접근성 10, 하위지역 2개 이상 5. 상세치는 `data/research/comparison_city_feasibility.csv`에 있다.

- 포항: `discovery_locked`; 2024 actual은 추가 선택이나 평가에 재사용 금지.
- 수원: source gate가 통과하면 `provisional_discovery`; 보고서 공개연속성과 4구 경계 장기안정성을 우선했다.
- 고양: source gate가 통과하면 `provisional_holdout_primary`; 3구와 공식 사업체표 접근성을 근거로 정했다.
- 용인: source gate가 통과하면 `provisional_holdout_backup`; 3구와 KOSIS 표 연속성을 근거로 정했다.
- 청주: exact actual과 2014 통합 이후 경계 crosswalk가 확인될 때까지 제외.
- 창원: KoDATA 정의 불일치와 2021년 전후 구 경계변경 위험 때문에 제외.

이 역할은 F41 actual 값을 열기 전에 고정한 것이다. source gate 실패 시 성능을 이유로 다른 도시로 바꾸지 않고 비교도시 경로 전체를 중단해야 한다.

## 반드시 답할 질문

1. **포항과 동일 정의 actual을 가진 도시는?** 현재 확인된 도시는 없다. 수원·고양·용인의 공개 사업체표는 구별 사업체수·종사자수까지만 확인됐다. KOSIS 2015 경제총조사는 부분일치 가능성일 뿐 exact match가 아니다.
2. **최소 두 도시를 discovery/holdout으로 분리 가능한가?** 현재는 불가능하다. KOSIS 2015 일반구별 매출 조회와 정의동등성 검토가 모두 통과하면 수원 discovery / 고양 holdout / 용인 backup의 사전배정으로 가능성이 생긴다.
3. **도시선택 누수 차단은?** 위 점수표·역할·제외사유를 해시와 시각을 남겨 먼저 동결하고, source gate 담당자는 F41 actual 값을 읽지 않는다. holdout 도시의 actual은 후보 window·가중치·중복처리 규칙과 discovery 선택이 확정된 뒤 단 한 번 연다. 실패 후 도시 교체는 금지한다.
4. **share 변환이 수준 차이를 충분히 제거하는가?** 아니다. share는 통화단위와 도시규모를 제거하지만, 본사/현장 매출 귀속, 대형공사 집중도, 주거·비주거 구성, 토목 누락, 원·하도급 구조, 구 수 차이를 제거하지 못한다. 도시 고정효과도 holdout 한 도시에는 식별되지 않는다. 따라서 도시별 절대오차와 최대악화를 별도로 보고해야 한다.
5. **독립 holdout 하나뿐일 때 판정 상한은?** 수치가 좋아도 `제한후보`가 상한이다. 운영채택 또는 일반화 주장은 금지하며 두 번째 독립연도/도시에서 방향 일관성을 재검증해야 한다.

# 실험을 계속할 조건

다음 조건을 모두 충족해야 한다.

1. KOSIS 또는 지방정부 원문에서 사전배정 도시의 모든 하위 일반구에 대해 같은 기준연도의 F41 매출액이 공개되고, 분자·분모가 같은 조사모집단임을 문서로 확인한다.
2. 포항 2024 사업체조사와 비교도시 자료의 사업체 단위, 사업장/본사 귀속, 매출액 정의, 결측·비밀보호 처리, 조사대상 제외업종이 동등하거나 사전 crosswalk 가능하다.
3. 2015 경제총조사를 쓸 경우 KSIC 9차 F41을 포항 기준 KSIC 10/11차 F41로 무손실 매핑할 수 있고, 차수 변경 전후 종합건설/전문공사 범위가 섞이지 않는다.
4. 후보도시별 BuildingHUB에서 t-1 허가·착공·사용승인일, 연면적, 수행지 주소, 고유 허가키를 확보하고 귀속률·결측률·중복률을 actual 개봉 전에 산출한다.
5. 수원 discovery / 고양 primary holdout / 용인 backup 역할을 유지하고 actual 성능을 이유로 순위를 바꾸지 않는다.

# 즉시 중단할 조건

- exact/동등 actual이 하나도 없거나, 2015 경제총조사와 2024 사업체조사의 매출·모집단 정의가 비동등함.
- 일반구별 수치가 아니라 도시 합계만 있거나, F41이 아닌 F41+F42/건설업 대분류만 있음.
- 수행지 대신 건설사 본점 소재지만 있는 건축자료, 또는 과거 event date를 현재 snapshot에서 복원했으나 삭제·취소 vintage를 검증할 수 없음.
- holdout F41 actual을 먼저 보거나, actual이 잘 맞는 도시·연도를 사후 선택함.
- 2015 이후 행정경계 변화에 대한 공식 crosswalk가 없고 재집계도 불가능함.

# 가장 큰 누수 위험

가장 큰 위험은 **comparison-city leakage**다. 도시별 F41 actual 또는 후보오차를 훑은 뒤 잘 맞는 도시만 holdout이라 부르면 독립검증이 아니다. 다음으로 큰 위험은 2015 경제총조사를 포항 2024 사업체조사와 “같은 actual”이라고 문서검증 없이 간주하는 definition leakage, 그리고 현재 BuildingHUB snapshot의 과거 event date를 당시 이용 가능했던 vintage로 오인하는 revision leakage다.

# 다른 agent에게 묻고 싶은 질문

- methodology_auditor: 2015 경제총조사와 2024 사업체조사 매출 정의가 부분일치일 때 독립 holdout으로 인정할 최소 문서조건과 판정 상한은 무엇인가?
- official_data_scout: `DT_1KI1510_10`에서 수원·고양·용인의 **모든 일반구 코드**와 F41 매출 셀이 실제 조회되는가? 비밀보호 `x` 셀 처리 후에도 구 share 분모가 보존되는가?
- construction_domain_reviewer: 2015 건축 event와 2015 경제총조사 매출의 합리적 lag가 무엇이며, 당시 일반구 경계에 수행지 주소를 재귀속할 수 있는가?
- codebase_mapper: Phase52 BuildingHUB 수집기가 후보도시로 일반화 가능한가, 현재 snapshot을 과거 vintage로 오인하지 않도록 어떤 manifest test가 필요한가?

# 추천 다음 행동 3개

1. actual 값을 반환하지 않는 schema-only 쿼리로 KOSIS 2015의 수원 4구·고양 3구·용인 3구에 `T30 sales × F41`이 존재하는지, 비밀보호·지역코드·단위를 먼저 감사한다.
2. 통계정보보고서와 경제총조사/전국사업체조사 조사표·결과표 정의를 나란히 비교해 모집단, 사업장 귀속, 매출항목, KSIC 차수를 문서화하고 exact/partial/mismatch를 확정한다.
3. gate가 통과할 때만 수원 discovery의 actual을 열어 후보 하나를 선택하고 규칙을 동결한 뒤 고양 holdout을 단 한 번 평가한다. gate가 실패하면 F41 비교도시 모델링 없이 F37 fallback 판단으로 넘긴다.

# 불확실성

- KOSIS 2015 경제총조사 표가 비자치 일반구를 모두 선택지로 제공하는지는 이번 독립 스크린에서 API 결과값을 열지 않아 `unknown`이다. 재개조건은 후보도시의 일반구 코드 전체와 F41 `T30` 셀 존재를 schema-only로 확인하는 것이다.
- 포항 2024 표의 KSIC 차수와 2015 경제총조사 F41의 세부 포괄범위 동등성은 `unknown`이다. 재개조건은 두 조사 메타데이터의 산업분류 차수·적용일과 F41 하위코드 crosswalk를 확보하는 것이다.
- 후보도시 BuildingHUB의 역사기간과 수행지 귀속률은 전국 표준데이터가 있다는 이유만으로 동일하다고 볼 수 없다. 재개조건은 도시별 원자료 행수·event-year·주소결측·중복·취소비율을 actual 개봉 전에 산출하는 것이다.
- 청주 2014 통합과 창원 2021 전후 경계조정의 셀 재집계 가능성은 `unknown`이다. 공식 경계 이력과 주소/좌표 기반 재귀속이 없으면 두 도시는 계속 제외한다.
