## 상대 memo에서 가장 강한 주장

C memo의 가장 강한 주장은 **공개 부재와 제한접근 가능성을 분리하고, 어느 쪽도 현재 H1 PASS로 올리지 않은 것**이다. 공개 KOSIS 전국사업체조사 매출 표는 일반구×KSIC 중분류 교차를 제공하지 않고, 일반구까지 내려가는 공개표는 사업체수·종사자수 경로라는 공식 설명을 근거로 공개 outcome을 FAIL 처리했다. 동시에 경제총조사와 MDIS/RDC를 각각 저빈도 후보와 제한접근 후보로 남기되, joint schema·반출·비밀보호가 확인되기 전에는 performance evaluation을 금지했다. 이 구분은 G memo의 `independent actual availability PASS 전 route proposal 0개` 원칙과 일치한다.

두 일반구 구조의 포항·안산·안양·전주 shortlist를 outcome 값 없이 행정구조 metadata만으로 만든 점도 강하다. 다만 이는 **공간구조 후보 목록**일 뿐 discovery/holdout 지정이나 H1 증거가 아니라는 C의 제한문구가 유지되어야 한다.

## 가장 약한 증거

가장 약한 부분은 O1 경제총조사에 `conditional`을 부여할 근거다. C가 확인한 것은 사업체 단위·연간 영업수입 정의·시군구/KSIC metadata의 존재이지, `일반구 코드 + KSIC 중분류 + 연간 매출액 + suppression flag`가 동일 record·동일 vintage에서 결합되고 반출된다는 증거가 아니다. 요소별 metadata의 존재를 joint output availability로 해석하면 H1을 조기 PASS할 위험이 있다.

O2도 마찬가지다. RDC 이용제도의 존재는 access-path PASS일 뿐 data-contract PASS가 아니다. 신청 승인, exact aggregate 생성, 출력 반출, mask 이후의 두 일반구 쌍 보존 중 어느 것도 기관 회신으로 확인되지 않았다. 따라서 `UNKNOWN_REQUIRES_CONTACT`는 H1에서 `UNVERIFIED`가 아니라 실행판정상 **FAIL-equivalent**로 취급해야 한다.

또한 “최소 두 independent city-year”는 현재 구체성이 부족하다. 동일 census year의 서로 다른 두 도시인지, 한 도시의 서로 다른 두 연도인지, discovery와 holdout을 어떻게 분리하는지 결과값 열람 전에 고정되어 있지 않다. 이 상태에서 suppression 결과를 보고 도시를 고르면 availability-driven selection이 된다.

## 누락된 공식 source

성능 source가 아니라 H1을 결정할 다음 공식 증거가 누락됐다.

1. 경제총조사 public/인가용 **exact data-preview 또는 codebook**: 동일 제공등급에서 `reference_year`, `establishment_location_general_gu_code`, `ksic_revision`, `ksic_division_code`, `annual_sales`, `sales_unit`, `suppression_flag`, `release_date`, `revision_date`가 함께 나오는지를 보여야 한다.
2. MDIS/RDC 담당부서의 서면 회신: 위 joint aggregate의 생성 가능 여부, 이용 가능한 기준연도, 인가유형, 최소셀·반올림·노이즈·mask 규칙, 반출 가능 열, 결과검토 절차를 값 없이 확인해야 한다.
3. 경제총조사/전국사업체조사 공식 조사표·작성지침: 사업체 대 기업체, 본점·지점·공장 매출 귀속, 부가가치세, 휴폐업, 제외산업, 광업·제조업 중복처리를 Phase279 모집단과 항목별로 대조해야 한다.
4. 일반구 경계·코드의 기준연도별 공식 이력: 포항·안산·안양·전주의 두-part composition이 해당 outcome 기준연도에 동일했는지 확인해야 한다.
5. G memo가 기록한 KOSIS 경제총조사 table `DT_1KI1510_10`의 schema-only audit: 이 table lead가 C가 인용한 공개 제한과 충돌하는지, 또는 시군구 aggregate일 뿐 일반구×중분류 매출이 아닌지를 target cell 값 없이 해소해야 한다.

지자체 통계연보 landing page는 이 누락을 채우지 않는다. exact table schema, 모집단, suppression, vintage가 없으면 official source라는 이유만으로 H1 근거가 될 수 없다.

## 개념 불일치

C가 지적한 세 가지 정의 불일치는 alternative route 허용 전에 모두 해소되어야 한다.

- **공간:** 일반구는 단순 시군구 label이 아니다. 사업체 소재 일반구와 본사 소재지, 공장 소재지, 연구 수행지, 계약 발주지·수행지는 서로 다르다. Outcome이 사업체 소재지 매출이면 indicator도 자기 route의 공식 귀속 근거를 별도로 가져야 한다.
- **산업:** 경제총조사/전국사업체조사의 KSIC revision과 G의 허용 sector 70·14·30·61·71이 무손실로 연결돼야 한다. 제조업 출하액은 C30의 제한된 보조 outcome일 수 있어도 전 산업 사업체 매출 outcome의 대체물이 아니다. 서비스업조사는 연구개발업 제외 및 시도 geography 때문에 M70 actual이 될 수 없다.
- **시점·모집단:** 5년 주기 census와 연간 사업체조사를 같은 holdout panel로 연결하려면 조사단위, reference period, release/revision vintage, 부가세, 지점배분, 중복·제외산업이 동일하거나 사전 명세된 공식 bridge가 있어야 한다. 단지 모두 `매출`이라는 명칭을 쓴다는 이유로 결합하면 H8 baseline 비교가 성립하지 않는다.

따라서 C의 O1/O2가 나중에 H1을 통과해도 G-S30·G-S70·나라장터 family가 자동으로 허용되지는 않는다. 각 indicator는 H3–H7과 H10을 독립적으로 PASS해야 한다.

## 누수 또는 사후선택 위험

가장 큰 위험은 suppression·접근승인 결과를 본 뒤 도시, sector, 연도 또는 discovery/holdout 역할을 바꾸는 것이다. cell value를 보지 않아도 “어느 도시·sector가 non-suppressed인가”를 반복 탐색해 가장 편한 조합을 선택하면 evaluation population이 사후 결정된다.

이를 막으려면 포항·안산·안양·전주의 순서, 기준연도 집합, sector 우선순위, discovery/holdout 역할, 허용 최소 표본 수를 **첫 schema query 전에** hash-lock해야 한다. suppression audit은 값이 아니라 `available / suppressed / restricted / definition_mismatch`와 count만 반환해야 하며, 한 일반구가 mask됐을 때 도시 합계에서 차감해 숨은 cell을 복원하거나 임의 보간해서는 안 된다. 두 일반구 중 하나라도 비공개면 해당 city-year-sector composition 전체를 unusable로 처리해야 한다.

또한 O1 실패 뒤 O2 결과를 보고 route·sector를 바꾸거나, H1 PASS sector만 골라 indicator 후보를 새로 발굴하는 순차 pivot도 사후선택이다. outcome availability 조사 순서와 “최초 H1 PASS 하나만 다음 gate로 보낸다”는 stop rule을 사전등록해야 한다. H1 PASS 전에는 G의 alternative route proposal 수를 계속 **0개**로 유지한다.

## 필수 반증시험

1. **Joint-schema test:** 값 없이 동일 product/vintage에서 일반구 코드, KSIC 중분류, 연간 매출, suppression flag, unit, reference/release/revision date가 함께 제공되는지 확인한다. 하나라도 없으면 H1 FAIL이다.
2. **Two-general-gu completeness test:** 사전고정 city-year-sector마다 두 일반구 cell이 모두 `available`이고 합계 모집단이 동일한지 count/status만 확인한다. 한쪽 mask, residual derivation 필요, 경계 불일치면 그 단위는 FAIL이다.
3. **Independent holdout test:** outcome 값 개봉 전에 최소 두 독립 city-year와 discovery/holdout 역할을 고정한다. 그 수가 남지 않으면 O1/O2 모두 FAIL이며 도시를 추가 검색하지 않는다.
4. **Definition-equivalence test:** 사업체/기업체 단위, 본점·지점·공장 귀속, VAT, 조사 기준기간, 포함·제외 산업, 휴폐업, 중복처리, KSIC revision을 Phase279 contract와 field-by-field 대조한다. 공식 bridge가 없거나 모집단이 다르면 H8 FAIL이다.
5. **Suppression-policy test:** 담당기관 문서로 minimum-cell, dominance, rounding/noise, 반출심사 규칙을 확인하고, 임의 보간·합계차감 없이 share를 만들 수 있는지 판정한다. 불가능하면 H1/H7 FAIL이다.
6. **Boundary stability test:** 각 기준연도의 두 일반구 코드·경계를 공식 이력으로 검증한다. 통폐합·경계변경을 official crosswalk로 재현할 수 없으면 H3 FAIL이다.
7. **Alternative-indicator separation test:** H1이 PASS한 뒤에만 단 하나의 sector를 다음 단계로 보내고, C30 생산/출하, M70 실제 수행지 연구비 또는 M71 실제 수행지 검수액이 각각 KSIC·공간·연도·coverage·immutable vintage를 독립 PASS하는지 검사한다. outcome availability만 PASS하고 indicator가 FAIL이면 route proposal은 여전히 0개다.

## 수정 후 go/no-go

**수정 후 판정: no-go for every alternative performance route; conditional only for one bounded outcome-metadata recovery action.** C의 public KOSIS 결론은 H1 FAIL을 지지하고, 경제총조사 O1과 MDIS/RDC O2는 아직 `access lead`일 뿐 independent actual availability PASS가 아니다. 따라서 G의 route registry에는 proposal을 추가하지 않는다.

다음 단일 작업은 값 없는 joint-schema·suppression·반출 가능성 질의다. O1 또는 O2가 위 반증시험을 모두 통과해 사전고정된 최소 두 independent city-year를 보존하고, 정의·경계·vintage까지 PASS한 경우에만 H1을 재판정할 수 있다. 그 뒤에도 direct indicator의 H3–H7/H10, outcome-before-lock 방지, Sol 단일선택이 모두 PASS하기 전에는 numerical candidate·formula·metric·final-cube 연결은 **NO-GO**다.
