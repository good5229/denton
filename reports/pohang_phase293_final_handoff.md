# Phase293 공식양식 제출 패키지 최종 handoff

## 최종 판정

**`SUBMISSION_READY_PENDING_USER_SIGNATURE_AND_EXACT_FONT_REVIEW`**

- submission policy: `EXISTING_BASELINE_ONLY`
- new data / experiment / model / performance recalculation: `0 / 0 / 0 / 0`
- final cube modified: `false`
- attachment 2: 3-page PDF generated and visually reviewed
- attachment 1·3·4: `USER_INPUT_REQUIRED_SIGNATURE_REQUIRED`
- exact font: `REVIEW_REQUIRED_HCRBATANG_EMBEDDED`
- email: **`EMAIL_NOT_SENT_USER_ACTION_REQUIRED`**

## 선택한 아이디어명과 한줄요약

**포항시 읍면동·업종별 월간 산업활력 정책지도**

공식 상위통계를 훼손하지 않는 지역·산업·시점별 구조적 추정으로 현장조사·지원검토·공약점검 대상을 먼저 좁히고, 근거가 부족한 개선안은 배제하는 행정 의사결정 보조체계다.

## 붙임 2 페이지 구성

1. Page 1: ① 명칭, ② 목적, ③ 핵심 내용, FIG-01 문제→행정행동.
2. Page 2: ④ 분석 방법, ⑤ 필요 데이터, FIG-02 데이터 관계/cube, FIG-03 분석·구축 과정.
3. Page 3: ⑥ 활용방안, FIG-04 As-Is/To-Be, 활용사례 3개와 검증·한계 box.

공식 항목은 각 1회, 순서대로 나타나며 작성요령은 제거됐다. FIG-05는 page budget 때문에 만들지 않았다.

## 동결한 활용사례

- 읍면동 산업활력 조기경보: 월별 변화 후보를 현장확인 대상으로 선별.
- 산업·지역별 지원사업 검토: 관련 후보를 부서 회의의 우선 검토목록으로 활용.
- 공약·시정현안 모니터링: 연·분기·월 연결 추이를 공식 KPI와 분리된 보조자료로 점검.

지원 여부·위기 여부를 자동 결정하지 않으며 공식통계 발표 뒤 추정값과 이력을 보정한다.

## 사용한 대표수치와 해석범위

1. `523,872행`: cube 규모.
2. `27개 집계 조합`: 지역·산업·시점의 제공 해상도.
3. `4.657e-10 이하`: 최대 회계오차, 정확도가 아닌 무결성.
4. `2.8744%p`: actual이 있는 공간구조 구성요소 MAE.
5. `8.4941%p`: actual이 있는 산업구조 구성요소 MAE.

Fine cell actual accuracy, 전체 cube accuracy와 Phase291/292 improvement는 주장하지 않는다.

## Claim ceiling

제출 가능한 최상위 주장은 **“actual이 있는 구성요소를 별도 검증하고 공식 총량과 회계적으로 일치시킨 구조적 추정을 활용하는 신뢰형 정책 보조체계”**다. Direct actual 검증, accounting coherence, structural estimate와 future policy proposal을 구분한다.

AI/Denton superiority, 독립 외부검증, pseudo-real-time, production readiness, 자동결정, 2025 validation, industry recovery, negative-control PASS와 fine accuracy는 금지한다.

## 생성·동결된 주요 파일

| 파일 | 상태 / SHA-256 |
|---|---|
| `submission/2026_pohang_data_idea/source/attachment2_idea_plan_content.md` | complete / `3da6b1782bd50db0db39e5709d436f9aabdeae3668a2ba14f9af2e342e2e0f1e` |
| `submission/2026_pohang_data_idea/source/claim_ledger.csv` | complete / `b4e60959ec95f04cea7ee2a7b586eb32474593df196734dedec34dfc1d2f7321` |
| `submission/2026_pohang_data_idea/source/figure_manifest.csv` | complete / `e7d6a1762b3b069172cbebd36afe1a23b1fe1ed201339e458da25e841b7d7888` |
| `submission/2026_pohang_data_idea/final/붙임2_아이디어계획서.pdf` | 3 pages / `5ca0a789f342da8d34b8a056d01eff81b50235290fefef99ce44b3db990cdf72` |
| `submission/2026_pohang_data_idea/final/submission_manifest.json` | inventory / `3ea061dc3d1100cdc47a8d42eebe86196fd3227386470d6a0aea9c322d406455` |
| `submission/2026_pohang_data_idea/final/final_checklist.md` | complete / `4188146efb47d9ea0b9538da2381e9f9432a0ff172c77abaa3b9176da067ac64` |

FIG-01~04의 SVG/PNG와 개별 hashes는 figure/submission manifest에 기록됐다. 검토용 통합본은 user review용이며 공식 제출은 붙임 1~4 개별 PDF를 우선한다.

## 공식 붙임 2 PDF QA

- Page size A4, page count 3, encryption 없음.
- ①~⑥ 각 1회, 작성요령/TODO/placeholder 0.
- Render page 1~3 육안 검토에서 빈 페이지, 한글 깨짐, 잘림, 명백한 겹침 0.
- External figure asset 0; FIG-01~04 embedded.
- PDF author metadata는 anonymous다.
- Embedded font는 `HCRBatang`/`HCRBatang-Bold` 계열이다. 공식 문구의 exact `휴먼명조` 충족 여부는 사용자가 공식 편집환경에서 확인해야 한다. 동일성이 확인되지 않으면 휴먼명조로 재출력 후 render QA와 hash를 갱신한다.

## 자동 완결 여부

사용자 입력·서명과 exact-font review를 제외한 자동 범위는 완결됐다. 공식 구조, 3페이지, 원고, 그림, claim guard, manifests, PDF inventory와 email non-send 상태가 갖춰졌다.

따라서 현재 상태는 `SUBMISSION_READY`가 아니라 `SUBMISSION_READY_PENDING_USER_SIGNATURE_AND_EXACT_FONT_REVIEW`다.

## 사용자가 직접 해야 할 일

1. 붙임 1의 개인정보·날짜·서명을 입력한다.
2. 붙임 3의 두 동의 체크, 날짜와 서명을 입력한다.
3. 붙임 4의 개인정보·날짜·서명을 입력한다. 접수번호는 수행사 작성란으로 남긴다.
4. 붙임 2를 공식 휴먼명조 환경에서 열어 exact font/embedding을 확인한다. 필요하면 휴먼명조로 재출력한 뒤 3페이지·잘림·①~⑥·작성요령 삭제를 다시 확인한다.
5. 붙임 1~4 PDF를 각각 열어 개인정보, 파일명과 page를 최종 확인한다.
6. 공식 마감과 접수 이메일을 발송 직전 공고에서 다시 확인한다.
7. 네 PDF를 개별 첨부해 사용자 본인이 발송하고 접수완료 회신을 보관한다.

## 이메일 전송 여부

**`EMAIL_NOT_SENT_USER_ACTION_REQUIRED`**

이 작업은 이메일을 작성·전송하지 않았다. 사용자 입력·서명, exact-font 확인과 최종 첨부 검토가 끝난 후 사용자 승인 아래 직접 발송해야 한다.

## Post-Sol delta — 최종 handoff 갱신

이 절은 위 표와 `공식 붙임 2 PDF QA`에 적힌 과거 PDF hash를 append-only로 대체하는 최신 handoff receipt다.

- 최신 붙임 2 PDF SHA-256: `6f3f5eba850e0ec78071f0216e490528484442c834de5a56c0026d1b93712276`.
- 이전 SHA `5ca0a789f342da8d34b8a056d01eff81b50235290fefef99ce44b3db990cdf72`는 이전 검토본 이력으로만 보존한다.
- 화살표 겹침 수정, caption/table 최소 `10pt`, 긴급성 문안 강화가 반영됐다.
- 이 delta는 대표수치 5개, 활용사례, claim ceiling, 성능 판정 또는 제출 상태를 바꾸지 않는다.
- 자동 작성 범위는 사용자 입력·서명과 exact-font/공식 양식 review를 제외하고 완결 상태다.
- Terminal state: **`SUBMISSION_READY_PENDING_USER_SIGNATURE_AND_EXACT_FONT_REVIEW`**.
- Email state: **`EMAIL_NOT_SENT_USER_ACTION_REQUIRED`**.

## Detailed-content revision

사용자 피드백에 따라 ①~⑥의 설명 밀도를 높였다. 최종 PDF SHA-256은 `6aef25b5f55c249f6fc594fe07119c01d885b4c42f224cff24e947bf50a2a243`, 공식 HWPX 편집본 SHA-256은 `d6dbc37a766a7f1879775c099e7184fcd703e5614a7753997595de00b11759da`다.

- 분석 목적에 정책 시점의 정보 공백, 월별 후보 선별, 행정자료·기업간담회·현지 재확인 절차를 구체화했다.
- 핵심 내용에 지도·월별 변화·대조표·기여 산업·확인등급의 사용자 화면을 명시했다.
- 분석 방법에 출처·기준시점·공표일, 경계·분류·결측, 상위합 검사, 동일 조건 기준선 대조와 안전 반환을 명시했다.
- 필요 데이터에 부서별 대상·집행·성과, 개인정보 배제, 정기 품질검사와 공식통계 발표 후 차이 기록을 추가했다.
- 활용방안은 경제, 기업·고용지원, 기획·평가 담당자별 사용 시점·신호·행동으로 구체화했다.

대표수치 5개, `EXISTING_BASELINE_ONLY`, 3쪽, 공식양식, 휴먼명조, 자동결정 금지와 사용자 서명 대기 상태는 변경하지 않았다.

## Final official-form/font closure

- 최신 붙임 2 PDF SHA-256: `a6ea09d6ef706706f8866c105feb1bc0c40c72aee9569b0dcd8a9b69b2df2061`.
- 공식 HWPX 편집본 SHA-256: `b8fc5dea5c825ac10ea236ce3a431c91ed4be61acf266476b801fca956c980f5`.
- 공식양식·휴먼명조·10pt 이상·3페이지·①~⑥·작성요령 삭제·렌더 QA를 모두 닫았다.
- Terminal state: **`SUBMISSION_READY_PENDING_USER_SIGNATURES`**.
- 사용자가 남긴 작업: 붙임 1·3·4 개인정보·동의·날짜·서명, 네 PDF 최종 대조와 이메일 발송.
- Email state: **`EMAIL_NOT_SENT_USER_ACTION_REQUIRED`**.
