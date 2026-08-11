# Round 1 교차검토 — Agent C on Agent G

검토 범위는 Agent C의 공식 outcome source 조사와 Agent G memo의 대체경로 screening으로 제한했다. Target outcome cell과 성능값은 열거나 사용하지 않았다.

## 상대 memo에서 가장 강한 주장

독립 actual을 확보하지 못한 상태에서는 직접지표 proxy가 평가의 부재를 보완하지 못한다는 판단이 가장 강하다. Agent G가 FactoryOn, NTIS, 나라장터 후보를 각각 모집단·공간귀속·산업정의 관점에서 탈락시키고, H1 actual gate가 실패한 상태에서 제안 route 수를 0으로 둔 것은 올바른 outcome-blind 결론이다. 기존 입력을 독립 actual로 재명명하지 않은 점도 타당하다.

## 가장 약한 증거

- 포털 소개·검색 metadata만으로 API 또는 원자료의 정확한 field, 역사적 coverage, revision vintage, suppression을 완전히 판정하기 어렵다. 다만 이 불확실성은 `GO`의 근거가 아니라 추가 schema 확인 전 `NO-GO`를 유지할 근거다.
- 역사적 KOSIS 표의 존재는 일반구×KSIC 중분류×연간 actual의 존재를 뜻하지 않는다. 공간 수준, 산업 수준, 모집단, 단위와 suppression을 각 표별로 확인해야 한다.
- `screened gate-failed family`라는 이름이 후속 단계에서 후보 우선순위처럼 재사용될 수 있다. G-S30과 G-S70은 route registry가 아니라 탈락 근거 기록으로만 남겨야 한다.

## 누락된 공식 source

- KOSIS 공식 질의응답의 전국사업체조사 매출 공개 공간·산업 수준 안내: <https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=20925>
- MDIS 전국사업체조사 자료이용 matrix: <https://mdis.kostat.go.kr/data/MDIS_aducation%28focus_of_business%29.pdf>
- KOSIS 광업·제조업조사의 시군구별 출하액 표와 조사 모집단 설명. 이는 제조업 일부의 외부 진단 후보일 뿐, 전 사업체 매출 actual과의 정의 불일치를 명시해야 한다.
- 전국사업체조사·경제총조사의 해당 vintage codebook, 공간 field, KSIC revision, 비밀보호와 suppression 규칙.
- 나라장터를 재검토한다면 입찰공고가 아닌 공식 계약·실적 데이터의 낙찰/계약/이행 field, 계약 상대 사업장 소재지, 산업분류 유무와 coverage 문서가 필요하다.

## 개념 불일치

- 공장등록·생산·출하액은 사업장 소재지 기준 전 사업체 매출과 같지 않다. 공장 모집단 밖 사업체와 본점·지점 귀속도 다르다.
- NTIS 연구과제비는 KSIC 연구개발업 사업체의 매출이 아니다. 다른 업종 기업의 사내 연구개발, 대학·공공기관 수행, 수행지와 기관주소 불일치를 포함할 수 있다.
- 조달 계약·실적은 공공조달에 참여한 부분집합이며 전체 전문서비스업 매출과 동일하지 않다. 입찰공고 금액은 계약액이나 이행실적도 아니다.
- proxy field가 정밀하더라도 독립 actual이 없으면 예측 검증 route가 되지 않는다. 설명변수 보강과 outcome 평가를 분리해야 한다.

## 누수 또는 사후선택 위험

- H1 actual PASS 전에 proxy 접근성이나 apparent coverage를 근거로 업종·도시·연도를 선택하면 평가셋을 proxy에 맞추는 사후선택이 된다.
- 실제 outcome의 공개·비공개 셀 또는 성능을 보고 suppression이 적은 업종을 고르면 coverage selection bias가 생긴다. coverage 기준은 공식 규칙과 값 비열람 metadata로 사전고정해야 한다.
- G-S30 또는 G-S70을 이후 route로 승격하면서 target과의 상관, 오차 개선 또는 특정 지역 적합성을 본 뒤 식·가중치·시차를 정하면 누수다.
- 기존 Phase 입력이나 파생치를 독립 actual로 재사용하면 평가와 학습의 경계가 무너진다.

## 필수 반증시험

1. 어떤 alternative route도 검토하기 전에 H1이 요구하는 exact target contract를 충족하는 독립 공식 actual이 최소 두 일반구와 사전고정 연도에 존재하는지 schema-only로 판정한다.
2. H1 판정은 기관, 조사명, 모집단, 공간 field, native KSIC, 연간성, 단위, vintage, suppression 규칙과 접근상태를 고정하고 outcome 값은 열지 않는다.
3. 각 직접지표 후보는 공식 codebook/API schema로 모집단 coverage, 역사적 연속성, revision, 사업장 공간귀속, 산업분류와 단위를 반증한다.
4. 공장·R&D·조달 각각이 target 모집단을 얼마나 포함하거나 제외하는지는 target 수치가 아닌 제도·조사 정의의 집합관계로 먼저 판정한다. 모집단이 부분집합이면 actual 대체를 금지한다.
5. H1이 PASS한 뒤에만 후보 하나, 변환식, 시차, 포함 업종·도시·연도, 결측·suppression 처리와 성공기준을 값 비열람 상태에서 잠근다.
6. H1이 실패하면 후보 생성, formula tuning, ranking, 성능 비교를 중단하고 `no route` 결론을 유지한다.

## 수정 후 go/no-go

현재 결론은 **NO-GO**이며 Agent G의 `0개 제안` 결론에 동의한다. G-S30과 G-S70은 실패한 source family의 감사기록으로는 유지할 수 있지만 실행 route나 우선순위 후보로 승격하면 안 된다. 먼저 독립 공식 actual의 H1 PASS가 필요하며, 그 뒤에야 schema가 완결된 직접지표 하나를 사전등록해 제한적 `GO` 여부를 재심사할 수 있다.
