## 상대 memo에서 가장 강한 주장

D의 가장 강한 주장은 **공사 수행지의 물리·행정 record와 사업체 소재지 매출은 생산단위와 공간귀속이 다르므로, 완전수집이나 합계보존만으로 그 간극을 해소할 수 없다**는 methodology veto다.

건설 domain에서도 이 veto는 타당하다. 건축허가·착공·사용승인은 건축주의 행정 단계이며, 원도급·하도급 사업체의 당해 매출 또는 기성을 식별하지 않는다. 한 현장에는 F41 원도급, F42 전문공정, 외지 사업체, 공동도급사가 함께 참여할 수 있다. F41 자체도 411 건축과 412 토목을 포함하므로 BuildingHUB만 완전 재수집해도 F41 모집단이 되지 않는다.

D가 제안한 `시공자 사업체 ↔ 현장 ↔ 당해연도 기성/매출 ↔ 현장기간` bridge는 veto를 해소할 수 있는 최소 구조를 정확히 짚는다. 특히 계약 총액이 아니라 당해 기성, 공사지가 아니라 사업체/local unit 소재지, 건축만이 아니라 토목, 공공만이 아니라 민간, 원도급만이 아니라 하도급·공동도급을 구분해야 한다는 점이 핵심이다.

D의 두 구 composition 지적도 강하다. 남·북구는 합이 1인 자유도 1개이므로 두 cell을 독립 증거처럼 세면 안 된다. 건설 대형사업의 영향까지 큰 상황에서는 독립 city-year composition을 holdout 단위로 삼아야 한다.

## 가장 약한 증거

D의 결론 자체보다 약한 부분은 **한국 F41 target에 적용할 공식 operational rule이 아직 확보되지 않았다는 점**이다.

- Eurostat의 장기 현장 local KAU/단기 현장 모기업 귀속 원칙은 중요한 방법론 기준이지만, 한국 사업체조사의 건설업 사업체 소재지·현장사무소·본사 매출 귀속규칙과 동일하다는 공식 crosswalk는 제시되지 않았다.
- `1년 이상 현장` 경계가 한국의 통계단위 판정에도 그대로 적용되는지 확인되지 않았다.
- 제한접근 사업체 자료가 실제로 일반구×F41×연도 매출을 제공하고, 다사업체 기업 매출을 어떤 local unit에 배분하는지 signed data contract가 없다.
- D2가 요구하는 unit linkage의 존재·coverage·법적 이용가능성이 확인되지 않았다. 따라서 D2는 이론적으로 맞지만 현재 실행 가능한 route는 아니다.
- `current_year_progress_amount`와 `current_year_work_done_amount`가 함께 요청돼 있으나, 공정률은 물리진척이고 기성액은 금액 실적이다. 공정률×계약액을 기성 대체값으로 허용하지 않는 우선순위를 더 명시해야 한다.

즉 약점은 veto가 과도해서가 아니라, veto 해제조건을 충족하는 한국 공식 원자료가 아직 입증되지 않았다는 데 있다.

## 누락된 공식 source

다음 source 또는 기관 서면 계약이 추가되어야 한다. 여기서는 존재를 가정하지 않으며, schema와 coverage를 공식 답변으로 확인해야 한다.

1. **국가데이터처 사업체조사/경제총조사/SBR 자료계약**: 사업체·local unit의 소재지, KSIC, 연간 매출, 다사업체 기업 배분·행정대체·imputation·비밀보호 규칙.
2. **국가데이터처 건설업조사 조사표·자료처리 지침**: 공사별 당해 기성, 계약액, 공사지, 건축/토목, 원·하도급, 공동도급 지분, 기업체/사업체 귀속 규칙.
3. **국토교통부/KISCON 건설공사대장 또는 동등 자료**: project/contract ID, 공사지, 원·하도급자 식별자, 등록업종/KSIC bridge, 변경·취소 계약, 당해 기성, 공사기간.
4. **포항시 건축·토목 공사 모집단 자료**: BuildingHUB 밖의 토목, 유지보수, 비허가 공사 및 민간/공공 전체 분모와 구별 coverage.
5. **조달청 계약·실적 자료의 coverage metadata**: 공공공사의 포착범위, 계약변경, 공사지, 기성/지급 구분. 조달자료만으로 민간을 대표하지 않는다는 공식 한계도 함께 기록해야 한다.
6. **공식 unit crosswalk**: `enterprise_id_hash ↔ establishment_id_hash ↔ contractor_id_hash ↔ project_id`, 현장사무소의 local-unit 인정 여부와 유효기간.

이 source들은 원문·release/revision date·historical vintage·hash·suppression을 source ledger에 남겨야 한다. metadata 설명만으로 route gate를 PASS 처리해서는 안 된다.

## 개념 불일치

1. **수행지 대 사업체 소재지**: BuildingHUB의 대지는 공사가 일어난 곳이다. target은 매출을 기록한 사업체 소재지다. 외지 본사, 현장사무소, 지점, 하도급자의 지역 이동을 공식 bridge 없이 동일시할 수 없다.
2. **계약액 대 당해 기성 대 매출**: 계약액은 장래 전체 공사 약정액, 기성은 해당 기간 실제 시공액, 매출은 사업체 회계항목이다. 가장 가까운 활동지표는 당해 기성이지만, 기성도 사업체 매출과 정의·내부거래·부가세·원하도급 중복을 대조해야 한다.
3. **공정률 대 earned amount**: 누적 물리 공정률은 가격변경, 선급금, 지급지연과 무관할 수 있다. 공식 기간 기성액이 없으면 계약액×공정률 계산은 monetary bridge가 아니다.
4. **건축 대 토목**: BuildingHUB는 411 건축 구조 proxy이고 412 토목 분모를 제공하지 않는다. F41 전체 target에 적용하려면 건축/토목을 금액 기준으로 분리·재결합해야 한다.
5. **공공 대 민간**: 조달·CALS·LH는 공공 일부를, BuildingHUB는 금액 없는 건축 행정을 포착한다. 어느 한쪽도 공공+민간 F41 매출 모집단을 단독 대표하지 않는다.
6. **F41 대 F42**: 동일 현장의 원도급과 전문 하도급이 각각 F41/F42 매출을 만든다. F41 share의 여집합을 F42로 두거나 같은 연면적을 두 산업에 재사용하면 산업경계가 무너진다.
7. **top-down proxy 대 pseudo-bottom-up**: 현장 면적 share로 시 총계를 나누는 것은 top-down이다. 사업체 식별자와 금액이 연결된 뒤에만 pseudo-bottom-up을 논할 수 있다.

## 누수 또는 사후선택 위험

- current snapshot의 완료·취소·변경 상태를 과거 cutoff에 소급하면 당시 알 수 없던 정보를 사용한다. 완전 재수집은 historical vintage를 자동 복원하지 않는다.
- permit/start/completion, count/area/active stock, window와 weight를 outcome을 본 뒤 고르면 이전 발견값을 재현하는 사후선택이 된다. 후보 family와 총 탐색수를 outcome 개봉 전 hash로 고정해야 한다.
- 독립 actual을 본 뒤 장기현장 기준, 토목 포함률, 공공/민간 weight, top-k 제거 기준을 정하면 attribution·coverage 선택이 outcome에 맞춰진다.
- 포항 현장에서 확인된 시공자만 사업체 bridge에 남으면 미식별 사업·소규모 민간·토목·하도급이 선택적으로 빠질 수 있다. matched-only 성능을 전 모집단 성능으로 일반화하면 안 된다.
- 사업체 매출과 공사 기성을 같은 기관 자료로 구축하더라도 동일 행정대체값 또는 동일 기업자료를 공유하면 outcome과 indicator가 독립이 아닐 수 있다. observation source와 imputation lineage를 분리해야 한다.
- 남·북구 두 cell을 별도 관측치로 세거나 한쪽으로 후보를 고른 뒤 다른 쪽을 holdout이라 부르는 것은 closure에 의한 가짜 독립성이다.

## 필수 반증시험

1. **귀속행렬 시험**: outcome 개봉 전에 `worksite_gu × establishment_gu × F41/F42 × year × workdone_amount`를 만들고, 교차구·외지 금액비중과 장기/단기 현장별 차이를 보고한다. off-diagonal이 사전 허용한계를 넘으면 수행지 shortcut은 기각한다.
2. **금액 reconciliation**: 사업체×연도별 F41 원도급 기성과 사업체 매출을 공식 정의에 맞춰 대조한다. 원하도급 중복·공동도급 지분·변경계약 조정 후에도 설명되지 않는 차이가 허용한계를 넘으면 pseudo-bottom-up bridge를 기각한다.
3. **공종 coverage 시험**: 건축/토목, 공공/민간, 원/하도급별 공식 모집단 금액 대비 관측률과 결측률을 계산한다. 어느 필수 strata의 분모가 없거나 coverage가 사전 gate 미만이면 F41 전체 route를 기각한다.
4. **vintage replay**: 각 holdout cutoff 당시 공개·기록된 원문만으로 permit/start/cancel/change/기성을 재현한다. current snapshot을 쓴 결과와 후보 선택이 달라지면 snapshot route를 기각한다.
5. **산업분리 시험**: contractor KSIC/등록업종으로 F41과 F42를 독립 집계한다. F41 개선이 F42를 여집합 처리하거나 F42 금액을 누락할 때만 나타나면 기각한다.
6. **placebo·집중도 시험**: worksite permutation, future event placebo, 계약일 총액 placebo, top-1/top-k 사업 제거를 사전 실행한다. true bridge가 placebo와 구별되지 않거나 한 사업 제거로 결론이 바뀌면 기각한다.
7. **composition 시험**: 남/북 두 cell이 아니라 city-year log-ratio 하나로 primary loss와 effective sample size를 계산한다. cell-level 결론과 달라지면 기존 추론을 기각한다.
8. **independence 시험**: outcome의 직접응답/행정대체/imputation source와 기성 bridge의 원천이 같은지 lineage를 비교한다. 동일 대체값 공유가 발견되면 해당 holdout은 독립평가에서 제외한다.

## 수정 후 go/no-go

**현재 결론: no-go.** D의 methodology veto는 건설 domain 관점에서도 유지한다. Phase52 완전 재수집, permit/start/completion 면적, 공공계약 총액만으로는 해소되지 않는다.

**조건부 재심 최소근거**는 다음 다섯 묶음이 모두 충족되는 경우다.

- 사업체 소재지×F41×연도 매출의 독립 official outcome과 통계단위·vintage 계약;
- project–contractor–establishment의 공식 stable-ID linkage와 현장사무소/본사 귀속규칙;
- 계약액이 아닌 당해 기간 기성액, 변경·취소·공동도급·원하도급 중복 조정;
- 건축/토목 및 공공/민간 전체 분모, strata별 coverage·결측·대형사업 concentration;
- outcome-blind preregistration, 독립 city-year holdout, 귀속행렬·placebo·vintage·composition 반증시험 PASS.

이 조건을 만족하면 `R1-F41-worksite-earned-amount`만 conditional go 후보가 된다. BuildingHUB stage-stock은 그때도 수행지 건축의 구조·시간 진단으로만 두며, 독립 monetary/unit bridge 없이 매출 직접지표로 승격하지 않는다. 조건이 하나라도 빠지면 `blocked_by_missing_spatial_attribution` 또는 `blocked_by_missing_coverage`로 fail-closed하고 Phase279/final cube를 유지한다.
