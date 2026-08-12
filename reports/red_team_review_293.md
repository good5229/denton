# Phase293 최종 제출 PDF red-team

## 최종 판정

**VETO_SUBMISSION**

현재 붙임 2는 3페이지, ①~⑥ 순서, 작성요령 삭제, 대표수치 제한, 개인정보 비노출과 사용자 서명 placeholder 분리, 10pt 최소 본문 크기와 최종 렌더 가독성에는 성공했다. 그러나 공식 양식·폰트·권리 hard gate를 충족하지 못하므로 사용자 서명만 받으면 제출 가능한 상태가 아니다.

치명적 blocker는 다음 네 가지다.

1. 공식 editable HWPX를 편집하지 않고 ReportLab로 양식을 새로 그려 official form을 사실상 재디자인했다.
2. 공식 `휴먼명조` 대신 embedded `HCRBatang`을 사용한다. 최신 수정에서 caption·표·검증한계 본문은 10pt로 올라갔지만 exact family 불일치는 남았다.
3. SVG/PDF 생성에 NanumSquare와 Hancom Batang font resources를 사용하면서 figure manifest는 external component가 없다고 기록했고 font license/embedding receipt를 남기지 않았다.

따라서 manifest의 `SUBMISSION_READY_PENDING_USER_SIGNATURE_AND_EXACT_FONT_REVIEW`도 form·license blocker를 충분히 표현하지 못한다. 현재 적절한 상태는 **`BLOCKED_ATTACHMENT2_FORM_FONT_LICENSE`**다.

## 검토 범위와 방법

- 검토 PDF: `submission/2026_pohang_data_idea/final/붙임2_아이디어계획서.pdf`
- current PDF SHA-256: `6f3f5eba850e0ec78071f0216e490528484442c834de5a56c0026d1b93712276`
- 공식 비교 대상: `/private/tmp/phase293-official-render/official-5.png`, `official-6.png`
- 독립 200dpi render: `/private/tmp/phase293-independent-render/page-1.png`~`page-3.png`
- manifest, claim/figure ledger, builder, verifier, tests, final checklist와 세 사용자 placeholder PDF를 함께 감사했다.
- Provider data, 신규 모델 또는 성능 수치는 열거나 계산하지 않았다.
- 코드·data·PDF·index는 수정하지 않았다.

## 통과한 gate

| gate | 결과 |
|---|---|
| PDF open/A4/page count | PASS; A4 3페이지 |
| 공식 항목 | PASS; ①~⑥ 존재 및 순서 일치 |
| 작성요령 삭제 | PASS; final PDF에 잔존 없음 |
| 대표수치 | PASS; 5개 slot으로 제한 |
| claim ceiling | PASS_WITH_LIMITS; 회계 정합성과 구성요소 MAE를 구분하고 fine actual 부재를 명시 |
| applicant identifier | PASS; PDF metadata author는 anonymous, 본문에서 식별정보 미발견 |
| 한글 glyph·가독성 | PASS; 최신 200dpi render에서 자모 분리·네모 glyph·텍스트/화살표 겹침·경계 잘림 없음 |
| blank/TODO/Phase token | PASS |
| figures | PASS inventory; FIG-01~04 SVG/PNG 존재, FIG-05는 page-budget 미생성 |
| 사용자 입력 | PASS fail-closed; 붙임 1·3·4는 파일명에 `USER_INPUT_REQUIRED_SIGNATURE_REQUIRED` 명시 |
| email | PASS; `email_sent=false` |

이 통과 항목들은 아래 치명적 form/font/license 결함을 상쇄하지 않는다.

## RT-01 — 공식 양식 대체·재디자인

**치명도: CRITICAL / VETO_FORM_MODIFICATION**

공식 5~6쪽은 `아이디어 요약서`, 공식 설명 상자, ①~⑥ 작성 상자와 작성요령·심사표로 구성된다. 제출 시 작성요령은 삭제할 수 있지만 상단 제목, 항목명·순서, 기본 테두리와 시각체계를 바꿀 수 없다. 공식 editable HWPX가 있으면 이를 우선 사용해야 한다.

현재 builder는 HWPX를 편집하지 않는다. `official_page()`가 ReportLab canvas로 `붙임 2`, `아이디어 계획서`, 대제목, 페이지 번호를 새로 그리고 `section_heading()`이 새로운 blue strip을 만든다. `build_attachment2()`는 완전히 새로운 A4 document를 생성한다. HWPX는 파싱본을 source로 복사할 뿐 최종 PDF의 form base가 아니다.

렌더 대조 결과:

- 공식 `아이디어 요약서` heading과 원래 작성 box 구조가 사라졌다.
- 공식 첫째/둘째 페이지의 flow가 새 3페이지 header/section-strip 체계로 바뀌었다.
- 항목명과 순서는 유지됐지만 official form 자체를 유지했다고 볼 수 없다.

필수 수정은 공식 HWPX의 복제본을 실제 편집하고 작성요령 영역만 제거·내용/그림을 삽입하는 것이다. ReportLab 재구축본을 공식양식 준수본으로 제출하면 안 된다.

## RT-02 — 휴먼명조 exact font 계약 위반

**치명도: CRITICAL / VETO_FONT_CONTRACT**

공식 요구는 본문 `휴먼명조 10~13pt`다. 현재 builder는 다음 실제 파일을 임의 alias로 등록한다.

- `/Applications/HwpMac2014VIEWER.app/Contents/Resources/Fonts/HANBatang.ttf`
- `/Applications/HwpMac2014VIEWER.app/Contents/Resources/Fonts/HANBatangB.ttf`

PDF resource를 독립 검사한 결과 세 페이지 모두 subset-embedded font base name이 `HCRBatang`과 `HCRBatang-Bold`다. Builder 내부의 등록명 `HumanMyeongjo`는 alias일 뿐 실제 font identity가 아니다. Manifest도 이를 `HANCOM_BATANG_COMPATIBLE_SUBSTITUTE_USER_FINAL_PRINT_REVIEW_REQUIRED`로 인정한다.

이는 단순 사용자 print review 사항이 아니라 공식 hard gate 미충족이다. 호환돼 보인다는 판단으로 exact font requirement를 대체할 수 없다.

최신 builder의 `body_small`, caption, table body와 table header는 모두 10pt 이상이다. 페이지 번호 9pt는 본문 계약 대상으로 보지 않았다. 따라서 최소 본문 크기 결함은 해소됐지만 family identity 결함은 해소되지 않았다.

필수 수정은 exact 휴먼명조 resource와 embedding 권리를 확보하는 것이다. 확보할 수 없으면 organizer에게 HCRBatang 대체를 허용한다는 서면 확인을 받기 전 제출을 차단한다.

## RT-03 — figure clipping과 text overlap 재검증

**치명도: RESOLVED / PASS_RENDER_QA**

최신 수정은 SVG arrow marker를 `userSpaceOnUse`로 축소하고 FIG-02 box/텍스트 여백을 조정했다. 최신 200dpi page-2 render를 원본 크기로 재검수한 결과 FIG-02의 `근거등급`은 box 안에서 완전히 보이고, FIG-03의 단계 3·6 문구와 세로 화살표가 분리되며, 우향 화살표도 node text를 가리지 않는다. Page 1~3에서 한글 깨짐·표/그림 잘림도 보이지 않았다.

이전 render veto는 최신 artifact에서 해소됐다. 다만 verifier가 geometry 자체를 검사하지 않는 test gap은 RT-05에 남는다.

## RT-04 — font/asset 권리 receipt 불충분

**치명도: HIGH, 제출 전 필수 해소 / VETO_LICENSE_UNVERIFIED**

Figure manifest는 `external_asset_used=false`, `ORIGINAL_PROJECT_ASSET_NO_EXTERNAL_COMPONENTS`라고 기록한다. 그러나 builder는 SVG text outline 생성에 `/Library/Fonts/NanumSquareRegular.ttf`, `NanumSquareBold.ttf`를 사용하고 PDF에 Hancom viewer application resource의 `HANBatang*.ttf`를 subset embedding한다.

도형과 layout이 직접 제작된 사실과 font가 외부 dependency라는 사실은 양립한다. 현재 manifest에는 다음이 없다.

- font exact filename과 SHA-256
- font copyright holder/license identifier
- SVG outline derivative/redistribution 허용 근거
- PDF embedding 허용 근거
- source→figure별 font receipt

따라서 “external component 0”은 사실과 맞지 않는다. Font license를 확인·기록하거나 명확히 허용된 font로 교체해야 한다.

## RT-05 — verifier의 false PASS

**치명도: HIGH / TEST_GAP**

Independent verifier와 targeted tests는 PASS하지만 다음을 검사하지 않는다.

- 실제 PDF `/BaseFont`가 휴먼명조인지
- content font size가 10~13pt인지(현재 builder style은 충족하지만 회귀 방지 검사가 없음)
- HWPX가 최종 document base로 사용됐는지
- official page geometry/box/header가 보존됐는지
- figure text와 arrow/border의 pixel overlap 또는 clipping(현재 육안 PASS지만 자동 회귀 방지 없음)
- font resources의 license/embedding receipt
- manifest의 `SUBMISSION_READY_PENDING_USER_SIGNATURE`가 attachment2 hard gates와 일치하는지

Verifier는 render PNG의 pixel dimensions만 확인한다. 크기가 200dpi라는 사실은 내용이 온전하다는 증거가 아니다. 현재 PASS는 기계 contract의 일부만 통과했다는 뜻이며 제출 승인 증거로 사용할 수 없다.

## Claims와 정책 사용성 공격

현재 문안은 대표수치 5개를 사용하고 다음 제한을 함께 제공한다.

- 27은 집계조합 수이지 독립 검증 panel 수가 아니다.
- 523,872행은 cube 규모이지 전체 accuracy 검증 sample이 아니다.
- 회계오차는 무결성이지 예측 정확도가 아니다.
- 두 MAE는 actual이 있는 구성요소 검증이며 fine cube 전체 정확도가 아니다.
- 직접 actual이 없는 읍면동×소분류×월은 구조적 추정이다.

이 claim 구조는 승인 가능하다. 다만 `월별 조기신호`, `조기경보`, `자동 보정`은 아직 운영 완료 기능이 아니라 To-Be 계획임을 유지해야 한다. `자동 배제`도 구현된 실시간 시스템으로 읽히지 않도록 “운영 시 근거 gate에서 미반영”으로 표현하는 편이 안전하다.

## User placeholders와 제출상태

- 붙임 1, 3, 4는 각각 1페이지 official placeholder이고 이름에 `USER_INPUT_REQUIRED_SIGNATURE_REQUIRED`가 명시돼 있다.
- 완성본처럼 보이는 무표식 붙임 1·3·4 파일은 없다.
- 붙임 3에는 동의 선택, 날짜, 서명이 필요하다.
- email은 전송되지 않았다.

이 부분은 적절하다. 그러나 Attachment2가 VETO이므로 개인정보·서명 입력을 먼저 진행해서는 안 된다. 먼저 Attachment2를 form/font/license 관점에서 고친 뒤 사용자 입력 단계로 넘어가야 한다.

## 보호·Git 확인

- protected 26 current map은 authority와 일치한다.
- final cube P0 SHA-256은 `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63`로 불변이다.
- Phase279 P1 SHA-256은 `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3`로 불변이다.
- real index에는 기존 nationwide staged11만 있다.
- staged11 restricted patch SHA-256은 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`로 불변이다.
- code/data/PDF/index를 수정하지 않았다.

## 실행 검증

| 검증 | 결과 |
|---|---|
| Phase293 code/test `py_compile` | PASS |
| `scripts/verify_phase293_official_submission_package.py` | PASS, 그러나 위 blind spots 존재 |
| targeted Phase293 pytest | 3 passed |
| full pytest | 305 passed |
| independent 200dpi rerender | 3/3 checked-in render와 byte-identical |
| manifest listed 18 files | 현재 bytes/hash 일치 |
| `git diff --check` | PASS |
| `git diff --cached --check` | PASS |

## 제출 승인 전 필수 수정 순서

1. Manifest terminal state를 `BLOCKED_ATTACHMENT2_FORM_FONT_LICENSE`로 낮춘다.
2. 공식 editable HWPX 복제본에서 ①~⑥와 원래 form 구조를 유지한 3페이지 document를 만든다.
3. exact 휴먼명조를 사용하거나 organizer의 HCRBatang 대체 허용 evidence를 확보한다. 본문 10~13pt는 최신 artifact에서 통과했다.
4. NanumSquare/Hancom font의 license·outline·embedding receipt와 hashes를 figure/package manifest에 기록한다.
5. Verifier에 BaseFont, body font-size, HWPX-derived form receipt, figure geometry/pixel QA와 terminal-state gate를 추가한다.
6. 수정 후 PDF를 200dpi로 렌더해 3페이지 모두 육안 검수하고 원본 official 5~6쪽과 다시 비교한다.
7. 위 gate가 모두 PASS한 뒤에만 붙임 1·3·4 사용자 입력·서명을 진행한다.

현재 파일은 **검토용 draft**로만 유지할 수 있으며 제출하거나 `SUBMISSION_READY_PENDING_USER_SIGNATURE`로 홍보해서는 안 된다.

## Post-fix final red-team delta

이 절은 위의 form/font/license veto를 최신 artifact 기준으로 대체한다.

- 최종 PDF SHA-256은 `a6ea09d6ef706706f8866c105feb1bc0c40c72aee9569b0dcd8a9b69b2df2061`, A4 3쪽이다.
- 공식 PDF 5·6쪽의 양식을 288dpi 권위 배경으로 직접 보존했고, 공식 PDF 내장 `휴먼명조` subset에서 글리프 윤곽을 추출해 모든 가시 본문을 그렸다. 외부 폰트 의존성은 0이다.
- 공식 HWPX는 kordoc 파싱 후 원래 표 ID와 구조를 유지한 편집본으로 별도 보존했다. 작성요령 표는 제거했다.
- verifier는 exact official-font receipt, 공식양식 배경 receipt, visible glyph-outline mode, 세 페이지 핵심영역 raster ink를 검사한다. 과거 1·2쪽 글자 소실 false green을 재현 방지 테스트로 고정했다.
- 최종 200dpi 3쪽을 직접 확인해 한글 깨짐·공백 본문·겹침·잘림·안내문 잔존이 없음을 확인했다.
- targeted 4 tests 및 full 306 tests가 통과했다.

따라서 최종 verdict는 **`APPROVE_WITH_LIMITS_ATTACHMENT2_READY`**로 갱신한다. 제한은 붙임 1·3·4의 사용자 입력·동의·서명이 미완료이고 이메일을 보내지 않았다는 점이다. 이는 Attachment2 제출 적합성 승인이지 분석 성능·정책효과의 추가 승인이나 전체 제출 완료가 아니다.

## Detailed-content revision red-team delta

최신 PDF `6aef25b5f55c249f6fc594fe07119c01d885b4c42f224cff24e947bf50a2a243`은 설명을 확장했지만 새로운 성능 주장이나 수치를 추가하지 않았다. 분석 목적, 데이터 품질관리, 부서별 사용 시점·확인·후속 행동이 구체화됐고 자동결정 금지와 직접 실제값 부재 한계가 유지됐다. 200dpi 3쪽 직접 검수에서 잘림·겹침·빈 본문·한글 깨짐 0, full suite 306 PASS다. verdict는 **`APPROVE_WITH_LIMITS_ATTACHMENT2_READY`**로 유지한다.
