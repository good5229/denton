# Phase293 Sol submission decision

## 최종 판정

**`SUBMISSION_READY_PENDING_USER_SIGNATURE_AND_EXACT_FONT_REVIEW`**

Phase293 자동 작성 범위는 붙임 2 원고, 직접 제작한 FIG-01~04, 공식양식 기반 3페이지 PDF, source/figure/claim manifest와 제출 checklist까지 완결됐다. 신규 데이터·실험·모델·성능 재계산은 없고 final cube도 불변이다.

제출 전 남은 hard gate는 두 종류다.

1. 붙임 1·3·4의 개인정보, 동의 선택, 날짜와 서명.
2. 붙임 2 PDF가 공식 요구의 exact `휴먼명조`인지 최종 확인. 현재 PDF resource에는 embedded `HCRBatang`/`HCRBatang-Bold`가 확인되며 임의로 `휴먼명조`와 동일하다고 승인하지 않는다.

이메일은 보내지 않았다: **`EMAIL_NOT_SENT_USER_ACTION_REQUIRED`**.

## 동결한 제목

**포항시 읍면동·업종별 월간 산업활력 정책지도**

현재 MD와 final PDF에 실제 반영된 제목을 단일 권위로 선택한다. 기술명이나 AI를 제목에 넣지 않고, 정책 대상·해상도·활용 형태가 즉시 드러난다.

## 동결한 핵심 메시지

> 공식통계가 제공하지 못하는 포항의 지역·산업·월별 정책정보를 검증된 상위통계와 회계적으로 일관된 배분구조로 조기에 제공하고, 근거가 부족한 개선안은 자동 배제하여 현장조사·지원 검토·공약점검의 순서를 돕는 신뢰형 행정 의사결정 지원체계다.

“조기”는 공식값보다 먼저 확정하는 정확한 예측이 아니라 담당자가 확인할 후보를 먼저 좁힌다는 뜻이다. 결과는 자동 행정결정이 아닌 보조지표다.

## 동결한 3페이지 구성

| 페이지 | 공식 항목 | 동결 시각 | 심사 메시지 |
|---:|---|---|---|
| 1 | ① 아이디어 명칭, ② 분석 목적, ③ 핵심 내용 | FIG-01 문제→해결→행정행동 | 필요성·시급성: 시 전체·연간 통계와 세부 정책수요의 공백을 줄인다. |
| 2 | ④ 분석 방법, ⑤ 필요 데이터 | FIG-02 관계도·cube + FIG-03 구축 프로세스 | 적절성: 표준화, 단계별 배분, 상위합 검사와 안전 복귀를 한 흐름으로 설명한다. |
| 3 | ⑥ 활용방안(계획) | FIG-04 As-Is→To-Be + 3개 활용사례 + 검증·한계 box | 활용성: 사람이 확인·검토하는 행동과 공식통계 발표 후 보정을 구체화한다. |

FIG-05는 `NOT_CREATED_PAGE_BUDGET`으로 고정한다. 네 필수 그림은 외부 asset 없이 직접 제작된 SVG/PNG이고 final PDF에 모두 삽입됐다.

## 동결한 활용사례

1. **읍면동 산업활력 조기경보**: 월별 변화 후보를 보고 현장조사·기업간담회 대상을 정한다. 위기 확정이나 자동 경보가 아니다.
2. **산업·지역별 지원사업 검토**: 산단·항만·상권·고용 관련 후보를 부서 회의의 우선 검토목록으로 활용한다. 지원 여부를 자동 결정하지 않는다.
3. **공약·시정현안 모니터링**: 분기·월 변화와 연간 총량을 함께 보고 점검 필요 사업을 선별한다. 공식 KPI를 대체하지 않는다.

세 사례는 `신호 → 담당자 확인 → 정책 검토 → 공식 발표 후 보정`의 동일 흐름을 사용한다.

## 동결한 대표수치 5개

| 수치 | 허용 해석 | 금지 확장 |
|---|---|---|
| `523,872행` | 다해상도 분석 cube 규모 | 전체 행 직접 정확도 검증 |
| `27개 집계 조합` | 지역·산업·시점 3단계 조합 | 27개 독립 model·validation panel |
| `최대 회계오차 4.657e-10 이하` | 상·하위 합계 무결성 | 예측 정확도가 사실상 100% |
| `공간구조 MAE 2.8744%p` | actual이 있는 읍면동×중분류 구성요소 검증 | 읍면동×소분류×월 fine accuracy |
| `산업구조 MAE 8.4941%p` | actual이 있는 시 산업 중분류 구성요소 검증 | 전체 cube 또는 production accuracy |

이 다섯 개 외의 성능·규모 수치는 final 붙임 2에 추가하지 않는다. `%`와 `%p`, 회계오차와 예측오차를 혼용하지 않는다.

## Claim ceiling

### 허용

- `A_COMPONENT_VALIDATED`: actual이 존재하는 산업·공간 구성요소 범위의 직접 검증.
- `B_ACCOUNTING_COHERENT`: 공식 상위 총량과 세부 합계의 회계 정합성.
- `C_STRUCTURAL_ESTIMATE`: 직접 actual이 없는 fine cell을 구조적 추정으로 명시.
- `D_POLICY_PROPOSAL`: 내부자료 연계, 조기확인, 지원 검토와 공식발표 후 보정의 도입 계획.
- `EXISTING_BASELINE_ONLY`: 근거 부족 후보를 미반영하고 비례형 Denton baseline 유지.

### 금지

- 읍면동×소분류×월 actual accuracy, 전체 cube 평균 accuracy.
- 회계 closure를 예측 정확도로 해석.
- AI가 Denton·공식통계보다 우수하다는 주장.
- Phase291/292 성능 개선, independent external validation, pseudo-real-time 또는 2025 검증 주장.
- 현재 운영 중인 production system, 자동 위기판정 또는 자동 지원대상 선정 주장.
- Industry route와 numeric negative controls를 실행·통과한 것으로 표현.

## Final PDF read-only QA

- PDF SHA-256: `5ca0a789f342da8d34b8a056d01eff81b50235290fefef99ce44b3db990cdf72`.
- A4, 3 pages, unencrypted, applicant-identifying author metadata 없음.
- ①~⑥ 각 1회, 순서 유지.
- 작성요령, TODO, placeholder occurrence 0.
- Rendered page 1~3 육안 확인: 한글 깨짐, 빈 페이지, 표·그림 잘림과 명백한 겹침 0.
- Figure manifest: FIG-01~04 embedded, external asset 0, FIG-05 미생성.
- Font resources: embedded `HCRBatang` 계열. Exact `휴먼명조` 동일성은 자동 PASS하지 않고 사용자/공식 편집환경 review가 필요하다.

## 자동 완결 경계

Exact-font review와 사용자 입력·서명을 제외한 자동 작성 범위는 완결됐다. 붙임 2 PDF를 포함한 package inventory, hashes, claim ceiling, 3페이지, ①~⑥ 구조, 작성요령 삭제, figure ownership과 이메일 미전송 상태가 기록됐다.

다만 붙임 1·3·4의 placeholder PDF 존재는 제출 완료가 아니다. 개인정보·동의·서명 후 네 개별 PDF를 다시 열고 파일명·hash·첨부를 확인해야 한다. Exact font가 공식 요구와 다르면 사용자가 공식 HWPX/휴먼명조 환경에서 붙임 2를 재출력하고 같은 3페이지 render QA를 반복해야 한다.

## Sol 동결

Title, 핵심 메시지, 3페이지 layout, 활용사례 3개, 대표수치 5개와 claim ceiling을 위와 같이 동결한다. 남은 review에서 이를 바꾸는 새 문안·수치·그림·실험을 추가하지 않는다. 허용 수정은 개인정보·동의·서명, exact-font 교정, 그리고 그로 인한 기계적 render/hash/checklist 갱신뿐이다.

## Post-Sol delta — 최신 PDF 권위 갱신

이 절은 앞선 `Final PDF read-only QA`의 PDF hash와 layout 관찰을 append-only로 대체하는 최신 권위다. 붙임 2 PDF의 현재 SHA-256은 `6f3f5eba850e0ec78071f0216e490528484442c834de5a56c0026d1b93712276`이다. 이전 SHA `5ca0a789f342da8d34b8a056d01eff81b50235290fefef99ce44b3db990cdf72`는 과거 검토본 receipt로만 남긴다.

- 화살표 겹침은 수정됐다.
- caption과 table의 최소 글자 크기는 `10pt`로 보정됐다.
- 긴급성 문안은 강화됐으나, 성능·운영·자동판단에 관한 claim ceiling은 변경하지 않는다.
- 동결 title, 핵심 메시지, 3페이지 ①~⑥ layout, 활용사례 3개와 대표수치 5개는 변경하지 않는다.
- exact `휴먼명조`/공식 양식 review와 사용자 입력·서명은 여전히 필수다.
- 상태는 계속 `SUBMISSION_READY_PENDING_USER_SIGNATURE_AND_EXACT_FONT_REVIEW`이며 이메일은 `EMAIL_NOT_SENT_USER_ACTION_REQUIRED`다.

## Post-Sol official-form/font closure

최신 붙임 2 SHA-256은 `a6ea09d6ef706706f8866c105feb1bc0c40c72aee9569b0dcd8a9b69b2df2061`이다. 공식 PDF 양식 배경과 그 PDF에 내장된 휴먼명조 subset 글리프를 사용해 exact-font/form review를 기계·시각적으로 닫았다. 별도 공식 HWPX 편집본과 kordoc receipt도 보존한다. 따라서 terminal state는 `SUBMISSION_READY_PENDING_USER_SIGNATURES`로 갱신한다. 대표수치 5개, 3페이지 구조, 활용사례, claim ceiling과 82점 판정은 변경하지 않는다. 이메일은 여전히 `EMAIL_NOT_SENT_USER_ACTION_REQUIRED`다.

## Detailed-content revision decision

최신 PDF SHA-256 `6aef25b5f55c249f6fc594fe07119c01d885b4c42f224cff24e947bf50a2a243`을 권위본으로 갱신한다. 사용자 요청에 따라 목적·방법·데이터 관리·부서별 활용 절차를 상세화했으나 새로운 데이터·실험·성능 수치·후보 선택은 추가하지 않았다. 3쪽과 10pt 하한, 대표수치 5개, claim ceiling 및 `SUBMISSION_READY_PENDING_USER_SIGNATURES` 상태를 유지한다.
