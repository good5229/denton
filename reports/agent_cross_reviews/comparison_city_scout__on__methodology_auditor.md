# 교차검토 결론

`methodology_auditor`의 핵심 판정—Phase285는 discovery일 뿐이고, 후보·도시·연도·처리규칙을 actual 개봉 전에 고정해야 하며, holdout 하나면 제한후보가 상한이라는 판정—에는 동의한다. 그러나 현재 비교도시 source gate를 대입하면 제안한 confirmation은 **아직 실행 불가능**하다. 확인된 exact outcome은 포항 2024 한 해뿐이고, 수원·고양·용인 등 후보도시 공식 사업체표에서 구×중분류 매출액은 확인되지 않았다. KOSIS 2015 경제총조사는 부분일치 가능성일 뿐 일반구 셀, 매출·모집단 정의, KSIC crosswalk가 모두 `unknown`이다.

또한 방법론 메모는 포항의 2구 binary composition을 3~5개 구 비교도시에 그대로 적용할 수 있다고 암묵적으로 가정한다. 이 가정은 구현상 성립하지 않는다. 비교도시가 3구 이상이면 `south share AE = total-variation distance`라는 동치가 깨지고, `t-1 permit floor-area south share`와 Phase279의 binary 기준선도 정의되지 않는다. source gate가 통과하더라도 먼저 K-part composition으로 후보·baseline·metric을 재정의하거나, outcome과 무관한 사전 규칙으로 하위지역을 두 묶음으로 합쳐야 한다. 후자는 자의적 공간묶음으로 새로운 선택 누수를 만든다.

# 근거 없이 가정한 부분

## 1. 비교도시의 exact actual이 최소 2 city-year 존재할 수 있다는 가정

방법론 메모는 “동일 정의 actual 최소 2개”를 계속 조건으로 제시하지만, 그 조건이 현실적으로 충족된다는 증거는 없다. 독립 스크린에서 확인된 사실은 다음과 같다.

- 포항 2024: exact, 이미 discovery로 개봉됨.
- 수원 2023 공식 보고서: 구·동×산업별 사업체수·종사자수 표는 있으나 매출표 없음.
- 고양 공식 공표: 3구×산업별 사업체수·종사자수, 매출표 미확인.
- 용인 KOSIS 기관별 사업체조사 트리: 2017~2024 구·동×산업별 사업체수·종사자수 표, 매출표 미확인.
- KOSIS 2015 경제총조사 `DT_1KI1510_10`: 시군구×중분류 매출의 공식 부분일치 경로지만 후보도시의 모든 일반구 F41 셀, 비밀보호 처리, 포항 2024와의 정의 동등성이 미확인.

그러므로 메모의 설계는 “실행안”이 아니라 **source gate가 통과할 때만 활성화되는 조건부 설계**로 표현해야 한다. 현재 판정은 F41 비교도시 confirmation `FAIL/blocked`, 다음 행동은 모델링이 아니라 schema·definition audit이다.

## 2. Phase279 고정 함수가 타 도시로 이식 가능하다는 가정

“discovery 도시만으로 학습·동결한 Phase279 함수/계수를 holdout 도시에 적용”하려면 다음이 증명돼야 한다.

- 타 도시의 모든 하위 구에 Phase279 입력인 사업체수·종사자수가 같은 조사연도·모집단·KSIC로 존재함.
- Phase279의 feature 변환과 정규화가 포항의 남·북구 두 행에 종속되지 않고 K개 구에도 정의됨.
- 포항 산업 간 nested tuning으로 얻은 모수가 타 도시의 산업 분포를 보지 않고 그대로 적용됨.
- 비교도시 actual과 baseline 입력의 비밀보호 셀이 같은 분모를 보존함.

방법론 메모는 이 네 조건을 확인하지 않았다. 특히 exact sales가 공개되지 않는 도시에서는 “holdout 도시 다른 산업 매출로 재학습한 보조 baseline” 자체가 실제 접근 불가능할 가능성이 높다.

## 3. 2구 지표를 다구 도시에도 쓸 수 있다는 가정

포항에서는 남구 share 하나가 북구 share를 결정하므로 `|p-s|`와 total variation이 같다. 그러나 사전 후보인 수원 4구, 고양 3구, 용인 3구에서는 한 구 share 하나가 전체 composition을 결정하지 않는다. 따라서 다음 문구는 포항에만 맞고 비교도시에는 구현할 수 없다.

- `south share absolute error`를 모든 도시의 1차 지표로 사용
- 북구 행만 중복이므로 도시당 자유도 1
- `t-1 permit floor area south share`를 그대로 후보로 적용

비교도시 경로를 유지하려면 사전등록 전에 `candidate_vector_g = permit_area_g / Σ_g permit_area_g`, `baseline_vector_g`, `TV = 0.5·Σ_g|p_g-s_g|`로 일반화하고 city-year 전체를 하나의 평가단위로 해야 한다. 구별 셀을 독립 표본으로 세면 안 된다는 원칙은 유지된다. 두 구로 강제 집계하려면 남/북 또는 중심/외곽 묶음 규칙을 좌표·방위 등 outcome 비의존 규칙으로 미리 정하고, 그 집계가 경제적으로 포항 남·북구와 동등하지 않음을 제한사항으로 명시해야 한다.

# 실제 접근 불가능하거나 미확정인 자료

- 비교도시의 동일 정의 구×F41 매출 actual: 현재 0개 도시 확인. “조사표에 매출항목이 있음”은 “구×중분류 매출 결과표가 공개됨”을 뜻하지 않는다.
- KOSIS 2015 일반구 셀: 테이블 family는 확인됐지만 수원·고양·용인의 모든 일반구 코드에서 F41 `T30`이 공개되는지 미확정이다. `x` 또는 결측으로 한 구라도 가려지면 composition 분모가 복원되지 않을 수 있다.
- 2014 건축활동 history: 2015 경제총조사를 outcome으로 쓸 경우 t-1은 2014다. 전국 표준데이터가 존재한다는 사실만으로 후보도시 2014 허가연면적·수행지·취소이력이 완전하다고 볼 수 없다.
- period-correct boundaries: 수원·고양·용인은 비교적 안정적이지만 공식 2014/2015 경계와 현재 주소/좌표를 잇는 crosswalk를 아직 확보하지 않았다.
- Phase279 보조 baseline용 타산업 매출: 후보도시 보고서가 매출을 공개하지 않으면 F41뿐 아니라 다른 산업 매출도 재학습에 쓸 수 없다.

# holdout을 오염시키는 선택

## 1. “자료가 깨끗한 도시”의 사후 선택

방법론 메모도 이를 지적하지만 차단 규칙이 충분히 기계적이지 않다. F41 매출 셀의 비밀보호 여부, 남구/북구 균형도, 대형업체 집중은 outcome과 연관될 수 있다. actual 파일을 연 뒤 “결측이 적다”, “극단적이다”, “건설구조가 특이하다”는 이유로 도시를 제외하면 comparison-city leakage다.

차단 방법은 다음과 같아야 한다.

1. actual 값을 반환하지 않는 metadata/schema 조회로 도시 순위와 역할을 먼저 고정한다.
2. exact match·KSIC·모집단·공표연도·구 수·건축 schema만 점수에 사용한다.
3. 수원 discovery / 고양 primary holdout / 용인 backup 역할을 파일 hash와 함께 고정한다.
4. primary holdout 개봉 후 성능이나 share 크기를 이유로 backup으로 교체하지 않는다. backup 전환 사유는 다운로드 실패, 스키마 부재처럼 outcome 비의존 사유만 허용한다.
5. feasibility 확인 과정에서 F41 숫자를 본 도시는 discovery로 강등하고, 점수표에서 이를 숨기지 않는다.

## 2. 다구 도시의 이분할 사후 선택

3~5개 구를 “남쪽/북쪽”, “도심/외곽”, “건설활동이 큰/작은 구”로 묶는 방식은 결과에 따라 많은 조합을 만들 수 있다. 특히 F41 actual이나 permit share를 보고 잘 맞는 묶음을 고르면 후보변수 선택과 동일한 누수다. full K-vector가 가장 안전하며, 부득이한 이분할은 actual·permit 값을 보기 전에 행정구역 중심점의 위도 같은 단일 공간규칙으로 고정해야 한다.

## 3. actual 가용성 확인과 actual 개봉의 역할 혼합

일부 지방정부 파일은 스키마와 값이 같은 workbook에 있다. source scout가 셀 존재를 확인하는 순간 outcome을 보게 될 수 있다. 그러므로 source scout는 discovery 역할 도시만 직접 열거나, holdout 파일은 별도 보관자가 열어 `schema fingerprint, year count, suppression flag`만 반환해야 한다. 접근 로그·다운로드 hash·최초 개봉 시각을 남기지 않으면 outcome-blind 주장을 감사할 수 없다.

# 경제적 인과가 약한 proxy

방법론 메모는 토목 누락과 대형사업을 잘 지적했지만, 가장 근본적인 공간귀속 불일치를 gate로 승격하지 않았다.

- 건축허가 연면적은 **공사 수행지**에 귀속된다.
- 사업체조사 매출은 원칙적으로 **사업체 소재지**에 귀속된다.
- F41 종합건설사는 다른 구·도시의 현장에서 매출을 올릴 수 있고, 본사·지점의 매출 배분 방식도 조사 정의에 좌우된다.

따라서 수행지 귀속률 95%를 넘더라도 proxy와 outcome의 공간개념은 다를 수 있다. 높은 주소 match는 이 인과 문제를 해결하지 않는다. source gate에 “actual이 사업장 소재지 매출인지, 현장 매출인지”를 명시하고, 비교도시에서 시공사 본점 집중과 지역 외 공사 가능성을 제한사항으로 보고해야 한다. 이 불일치가 문서상 해소되지 않으면 성능이 좋아도 구조적 연관성 이상의 인과 주장을 금지해야 한다.

# 구현할 수 없는 설계

1. **현재 즉시 독립검증 실행**: exact comparison actual이 없으므로 불가능하다.
2. **모든 비교도시에 south-share AE 적용**: 3구 이상 도시에서 정의되지 않는다.
3. **holdout 도시 타산업 매출로 Phase279 재학습**: 공개 매출표가 없으면 불가능하다.
4. **도시-cluster bootstrap**: source gate 후 holdout이 1도시 또는 2도시뿐이면 통계적으로 무의미하다. 메모가 “1~2 city-year에는 CI를 제시하지 않는다”고 한 부분은 맞으며, 구현계획에서 bootstrap을 조건부로 내려야 한다.
5. **release-vintage prediction 주장**: 현재 snapshot만 있으면 불가능하다. 다만 최종 수정자료 간 구조연구라는 estimand로 낮추면 독립 outcome 평가 자체는 가능하다. “실시간 예측”과 “final-vintage retrospective association”을 분리해 판정해야 한다.

# 누락된 negative control

F42 업종 negative control은 적절하지만 충분하지 않다.

- **시간 누수 control**: `t+1 permit area vector`를 비선택 falsification으로 계산해 미래 신호가 t-1보다 과도하게 잘 맞는지 확인해야 한다. 잘 맞으면 current snapshot/revision 또는 공사기간 역방향 연결을 의심한다. 이 control은 후보선택에 쓰지 않는다.
- **공간 permutation control**: 도시 내 구 라벨을 고정된 seed로 순열한 permit vector가 유사 성능을 내는지 확인해 단순 concentration/구 수 효과를 점검한다. 표본이 작으므로 p-value가 아니라 경고용이다.
- **정의 mismatch control**: 같은 city-year에서 사업체수 또는 종사자수 share를 simple baseline으로 두고, frozen Phase279와 permit 후보가 동일 모집단에서 계산됐는지 확인한다. 이것은 대체 baseline이지 후보 탐색 대상이 아니다.
- **다구 composition control**: one-largest-project-out 후 각 구 share 합이 1이고, 특정 한 구 제거가 전체 우위를 만드는지 확인해야 한다.

# 보완 후 허용 가능한 설계

다음 순서라면 outcome-blind 도시선정은 구현 가능하다.

1. **source-only gate**: KOSIS 2015 또는 지방정부 원문에서 actual 값을 반환하지 않는 방식으로 수원 4구·고양 3구·용인 3구의 F41 sales cell 존재, 단위, suppression, 기준연도, KSIC를 확인한다.
2. **definition gate**: 포항 2024 사업체조사와 비교도시 actual의 조사단위·모집단·매출귀속·KSIC를 문서 대조한다. partial match면 `LIMITED`, mismatch면 `FAIL`이다.
3. **role freeze**: outcome 값 없이 수원 discovery / 고양 holdout / 용인 backup을 고정하고 manifest hash·시각·접근자를 기록한다.
4. **K-part preregistration**: 후보와 baseline을 구별 share vector로 일반화하고 TV distance, 최대 구 AE, 신규 20%p 초과 구 수를 고정한다. 임의 이분할은 금지한다.
5. **building gate**: actual 개봉 전에 t-1 도시별 건축 event coverage, 수행지 주소의 당시 구 귀속률, 중복·취소·면적결측·상위사업 집중을 측정한다.
6. **one-time opening**: discovery actual로 후보 규칙을 바꾸지 않고 기존 `t-1 permit floor area` 하나의 타당성만 확인한 뒤, primary holdout을 한 번 평가한다.
7. **판정 상한**: independent holdout 한 도시뿐이면 수치와 무관하게 제한후보가 상한이다. exact match가 없으면 F41 모델링 없이 Goal 규칙대로 F37 gate로 전환한다.

# 최종 권고

방법론 메모의 누수 통제 원칙은 채택하되, 현 상태에서 “다음 실험은 계속할 가치가 있다”는 문장은 “schema·definition audit은 계속할 가치가 있다”로 축소해야 한다. exact actual 확인 전 모델링·baseline 이식·bootstrap 설계는 실행하지 않는다. 실험위원회는 다음 세 조건을 F41 진행의 선행 veto로 두어야 한다.

1. 사전배정 비교도시에서 포항과 exact 또는 문서상 동등한 구×F41 매출 actual이 확인됨.
2. 3구 이상 도시를 위한 K-part 후보·baseline·metric이 사전등록되고 코드로 구현 가능함.
3. t-1 연도의 BuildingHUB 수행지 coverage와 period-correct boundary attribution이 actual 개봉 전에 정량검증됨.

하나라도 실패하면 비교도시를 바꾸거나 이분할을 조정하지 말고 F41을 중단해야 한다.
