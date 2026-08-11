# Round 1 교차검토 — Agent C on Agent H

검토 범위는 Agent C의 공식 outcome source 조사와 Agent H memo의 schema·공간·KSIC 주장으로 제한했다. Target outcome cell과 성능값은 열거나 사용하지 않았다.

## 상대 memo에서 가장 강한 주장

Agent H가 `일반구가 정확히 2개`라는 조건을 독립 outcome 가용성의 충분조건이 아니라 공간 후보를 거르는 하나의 관문으로 둔 점이 가장 강하다. 동일한 공식 표, 동일한 조사 모집단과 사업체 귀속 규칙, 비교 가능한 KSIC, source-specific suppression을 별도로 통과해야 한다는 구분도 타당하다. 특히 주소 또는 행정구 경계의 존재만으로 경제활동이 해당 일반구에 귀속된다고 보지 않은 판단은 outcome 정의 오염을 막는다.

## 가장 약한 증거

- 비교도시에 포항과 동일한 조사·표·모집단·단위의 일반구별 자료가 실제로 존재한다는 공식 metadata 증거가 아직 없다. 현재의 `정확히 2개 일반구` 구조는 후보 생성 근거일 뿐 동일표 증거가 아니다.
- 현재 행정구 metadata만으로 과거 연도의 경계와 일반구 구성이 안정적이었다고 볼 수 없다. 연도별 경계 효력일과 조사시점의 공간코드가 필요하다.
- SGIS의 소지역 `N/A` 규칙은 해당 서비스의 공개 규칙이다. 이를 포항시 사업체조사 파일이나 다른 지방자치단체 표의 suppression 규칙으로 전이할 수 없다.
- 포항시 ZIP의 schema를 보았다는 진술만으로 outcome blindness가 재현되지는 않는다. header/metadata-only 추출 절차, 원본 hash, 읽은 범위와 cell 비열람 로그가 필요하다.

## 누락된 공식 source

- KOSIS 공식 질의응답의 전국사업체조사 매출 공개 공간·산업 수준 안내: <https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=20925>
- MDIS 전국사업체조사 자료이용 matrix와 이용경로 안내: <https://mdis.kostat.go.kr/data/MDIS_aducation%28focus_of_business%29.pdf>
- KOSIS의 사업체조사 비밀보호·마스킹 관련 공식 답변: <https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=24187>
- 포항 및 모든 비교도시가 배포한 해당 연도 표의 조사개요, 모집단, 사업체 귀속 기준, 단위, 잠정·확정 여부, revision vintage, suppression 각주와 원자료 hash가 빠져 있다.

## 개념 불일치

- 표 번호나 표 제목이 같아도 조사 모집단, 사업체 단위, 본점·지점 처리, 사업장 소재지 귀속, 매출 정의, 부가가치세 포함 여부, 단위, 잠정·확정 상태가 다르면 동일 outcome이 아니다.
- 일반구 행정경계와 KOSIS의 상위 시 단위 공표는 동일하지 않다. 상위 시에 귀속된 표를 두 일반구의 actual로 간주할 수 없다.
- KSIC 개정 간 one-to-many 또는 many-to-one 관계를 임의 배분하면 중분류 actual을 재구성한 것이 아니다. 비교는 같은 native KSIC이거나 사전 고정된 손실 없는 공통 상위집계여야 한다.
- 포항 내부 시점 holdout은 기존 프로젝트에서 해당 outcome이 이미 노출된 적이 있다면 독립 확인셋이 아니라 discovery/impact audit이다.

## 누수 또는 사후선택 위험

- ZIP을 수동으로 열어 실제 수치, 마스킹 패턴 또는 빈 셀 분포를 확인한 뒤 도시·연도·업종을 고르면 outcome-guided selection이 된다.
- `정확히 2개 일반구` 후보 중 수치가 잘 보이거나 오차가 좋아지는 도시만 남기는 것은 사후선택이다. 후보 포함·제외 기준은 값 비열람 상태에서 고정해야 한다.
- suppression이 적은 업종이나 연도만 outcome cell을 보고 고르면 coverage selection bias가 생긴다. 공개 가능성은 source의 공식 규칙과 count-only metadata로만 판정해야 한다.
- H2를 독립 confirmatory test로 부르려면 해당 연도의 actual과 파생 성능이 누구에게도 노출되지 않았다는 증거가 필요하다. 그렇지 않으면 confirmatory 지위를 부여하면 안 된다.

## 필수 반증시험

1. 각 후보도시에 대해 공식 원본 URL, 배포기관, 파일 hash, 조사명, 표명, 연도, 일반구 field, native KSIC field, 단위, 모집단, suppression 각주만 추출한 schema manifest를 만든다.
2. 두 일반구가 같은 파일·같은 표·같은 vintage에 명시적으로 존재하는지 row label의 존재 여부만 확인한다. 실제 outcome cell은 읽지 않는다.
3. 포항과 후보도시의 조사단위, 사업체 소재지 귀속, 매출 정의, 단위, 잠정·확정 여부가 모두 같은지 항목별로 대조한다. 하나라도 불명확하면 H1을 실패 처리한다.
4. source-specific suppression 규칙을 공식 각주나 codebook에서 확인하고, 실제 값이 아닌 공개/비공개 상태의 count-only audit만 수행한다. 마스킹값 대체나 추정은 금지한다.
5. 비교 연도별 일반구 경계 효력일과 공간코드 변경을 공식 행정구역 metadata로 검증한다.
6. KSIC은 동일 native revision만 허용하거나, 값 비열람 상태에서 고정한 결정론적 공통집계가 정보 손실 없이 가능한지 반증한다. 임의 가중 분할은 금지한다.
7. H2는 outcome 노출 이력과 파일 접근 로그를 감사해 완전 미노출 연도임이 입증될 때만 confirmatory로 승격한다.

## 수정 후 go/no-go

현재는 **NO-GO for performance comparison**이다. 포항과 비교도시의 `정확히 2개 일반구` metadata는 후보군 유지에는 충분하지만, 동일표·동일모집단·동일단위·동일 KSIC·source-specific suppression이 입증되지 않았다. 위 schema-only 반증시험을 모두 통과하면 H1을 제한적으로 `GO`로 재심사할 수 있다. H2는 미노출 증거가 없으면 계속 discovery/impact audit으로만 사용해야 한다.
