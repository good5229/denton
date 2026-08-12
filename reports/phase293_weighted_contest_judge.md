# Phase293 Round3 가중 공모전 심사

## 최종 판정

- 공식 배점 합계: **82/100**
- 정량 gate: **PASS** (`82 >= 82`)
- 제출 판정: **NO-GO / REVISION_REQUIRED**
- 판정 이유: 배점은 82점 gate에 도달했으나, 점수와 별개로 `VETO_FONT_CONTRACT`, `VETO_REQUIRED_ATTACHMENTS_INCOMPLETE`가 열려 있다.
- 실험 정책: 기존 문서·PDF·manifest만 심사했다. 신규 데이터 수집, 모델 적합, 실험, 성능 재계산은 하지 않았다.

이 점수는 현재 `붙임2_아이디어계획서.pdf` 한 본의 공모전 경쟁력을 엄격하게 평가한 값이다. 치명적 veto가 하나라도 남으면 82점 이상이어도 제출 가능 판정으로 전환하지 않는다.

## 검토 근거와 독립성

다음 현재 artifact를 직접 대조했다.

- 최종 붙임 2: `submission/2026_pohang_data_idea/final/붙임2_아이디어계획서.pdf` — SHA-256 `6f3f5eba850e0ec78071f0216e490528484442c834de5a56c0026d1b93712276`, A4 3쪽
- 원고: `submission/2026_pohang_data_idea/source/attachment2_idea_plan_content.md`
- 그림 계약: `submission/2026_pohang_data_idea/source/figure_spec.md`, `submission/2026_pohang_data_idea/source/figure_manifest.csv`
- 공식 준수 계약: `reports/phase293_official_form_compliance.md`, `submission/2026_pohang_data_idea/source/official_requirement_manifest.json`
- 주장 계약: `reports/phase293_submission_claim_ledger.md`
- 제출 상태: `submission/2026_pohang_data_idea/final/submission_manifest.json`, `submission/2026_pohang_data_idea/final/final_checklist.md`
- 렌더: `submission/2026_pohang_data_idea/review/attachment2_rendered_pages/page-1.png`~`page-3.png`

공식 심사항목은 창의성 10, 필요성 20, 시급성 20, 적절성 25, 활용성 25다. 아래 평가는 원고의 주장 범위를 넘겨 fine-cell 정확도나 향후 정책효과를 사실로 간주하지 않았다.

## 공식 가중 채점표

| 심사항목 | 배점 | 점수 | 엄격 평가 |
| --- | ---: | ---: | --- |
| 창의성 | 10 | **8** | 지역·산업·시점 3×3×3을 하나의 정책지도와 fail-closed 안전장치로 묶은 구성은 차별적이다. 다만 비례형 Denton과 다해상도 배분 자체는 새로운 분석 알고리즘이 아니며, 화면·운영 프로토타입도 제시하지 않았다. |
| 필요성 | 20 | **17** | 시 전체·연간 공식통계와 읍면동·세부산업·월별 행정 수요 사이의 간극, 현장확인 대상 선별이라는 사용자를 명확히 제시했다. 다만 현재 업무의 소요시간·누락 사례·대상 부서 인터뷰 같은 직접 수요 근거가 없다. |
| 시급성 | 20 | **14** | 공표를 기다리는 동안 지원사업 편성·현장점검 시점을 놓칠 수 있다는 구체적 행정 위험과 산단·항만·상권·고용지원 대상을 명시해 ‘필요’와 구별되는 시급성이 생겼다. 다만 실제 지연기간, 최근 누락 사례, 예산·사업 일정과의 직접 대조는 없다. |
| 적절성 | 25 | **21** | 수집→코드·공표시점 점검→배분→Denton→합계 검증→부분 actual 검증→baseline 복귀가 구체적이며, 회계 정합성과 정확도를 분리했다. 반면 직접 actual이 없는 최세부 셀이 핵심 산출물이고, 보조자료의 갱신주기·가용범위·공표시점 통제 및 운영 전 검증 설계는 계획 수준이다. |
| 활용성 | 25 | **22** | As-Is/To-Be, 현장조사·기업간담회·지원사업·공약회의의 판단 시점과 안전장치를 연결해 현업 사용상이 선명하다. 다만 담당부서별 책임자, 도입 일정, 갱신 SLA, 사용자 검수 절차와 기대효과 KPI가 없어 즉시 실행계획으로는 한 단계 부족하다. |
| **합계** | **100** | **82** | **82점 gate 통과** |

## 강점과 감점의 핵심

가장 강한 장점은 ‘세부 예측이 정확하다’고 과장하지 않고 공식값, actual이 있는 구성요소 검증, 회계 정합성, 직접 actual이 없는 구조적 추정을 분리한 점이다. `523,872행`, `27개 집계 조합`, 최대 회계오차, 산업·공간 구성요소 MAE의 다섯 대표수치도 claim ceiling 안에서 한계 문구와 함께 쓰였다. 따라서 현재 문안에서는 회계오차를 예측 정확도로 오인시키거나 fine-cell 전체 정확도를 주장하는 치명적 claim 위반을 발견하지 않았다.

시급성은 수정본에서 지원사업 편성·현장점검 시점 상실 위험을 명시해 보강됐으나, 실제 지연기간이나 사례 근거가 없어 만점권은 아니다. 활용방안은 행동 흐름은 좋지만 누가 언제 어떤 기준으로 사용하고 어떤 성과를 측정할지가 빠져 있다. 적절성은 분석 흐름과 안전장치는 강하지만, 핵심 최세부 셀의 직접 actual 부재 때문에 정책 의사결정 근거로서의 ceiling이 명확하다.

## 치명적 veto 감사

| veto | 현재 판정 | 직접 근거 | 해제 조건 |
| --- | --- | --- | --- |
| `VETO_FONT_CONTRACT` | **TRIGGERED** | PDF에 실제 내장·사용된 BaseFont 이름은 subset prefix를 포함해 `AAAAAA+HCRBatang`, `AAAAAA+HCRBatang-Bold`, `AAAAAB+HCRBatang`이다. 공식 요구 명칭 `휴먼명조`가 아니다. 수정본의 페이지 번호를 제외한 본문·표·캡션 최소 크기는 10.0pt로, 크기 하한 위반은 해소됐다. | 실제 휴먼명조로 재작성한 뒤 최종 PDF의 실제 font name을 다시 검사한다. |
| `VETO_RENDER_QA` | NOT_TRIGGERED_AFTER_FIX | SHA `6f3f5e...` 수정본에서 2쪽 화살표를 축소해 3·6단계 문구 가림이 해소됐고, 3쪽을 포함한 표·캡션 본문은 10pt 이상이다. 3쪽 렌더에서 빈 페이지·한글 깨짐·잘림을 발견하지 않았다. | 현 렌더 상태를 유지하고 글꼴 교체 뒤 3쪽 전체를 다시 시각 검수한다. |
| `VETO_REQUIRED_ATTACHMENTS_INCOMPLETE` | **TRIGGERED** | final checklist와 submission manifest가 붙임 1 개인정보·날짜·서명, 붙임 3 동의 선택·날짜·서명, 붙임 4 개인정보·날짜·서명을 미완료로 기록한다. | 사용자가 직접 입력·동의·서명한 네 개 개별 PDF를 최종 대조한다. |
| `VETO_PAGE_LIMIT` | NOT_TRIGGERED | A4 3쪽으로 공식 최대 3쪽을 충족한다. | 현 상태 유지. |
| `VETO_STRUCTURE_OR_GUIDANCE` | NOT_TRIGGERED | ①~⑥의 명칭과 순서를 유지하고 최종 렌더에 ‘작성 요령’이 남지 않았다. | 현 상태 유지. |
| `VETO_BLINDING` | NOT_TRIGGERED | PDF metadata의 Author는 `(anonymous)`이고 붙임 2 본문·그림에서 신청자 식별정보를 발견하지 않았다. | 현 상태 유지. |
| `VETO_UNSUPPORTED_CLAIM` | NOT_TRIGGERED | 대표수치의 검증 범위와 fine-cell actual 부재를 같은 페이지에서 명시했다. | qualifier를 삭제하거나 ‘전체 정확도’로 확장하지 않는다. |
| `VETO_COPYRIGHT` | NOT_TRIGGERED, RECEIPT_FIX_REQUIRED | FIG-01~04는 외부 자산 없이 직접 생성한 SVG/PNG로 기록되고 파일 hash와 생성 명령이 있다. 다만 figure manifest에는 공식 준수 memo가 요구한 ‘사용 글꼴’ 전용 필드가 없다. | 각 그림의 실제 사용 글꼴과 폰트 이용조건을 manifest에 추가해 권리 receipt를 닫는다. |

## 글꼴 판정의 투명성

`submission_manifest.json`은 authoring resource를 한컴 `HANBatang.ttf`, embedded PDF font name을 `HCRBatang`, 상태를 `HANCOM_BATANG_COMPATIBLE_SUBSTITUTE_USER_FINAL_PRINT_REVIEW_REQUIRED`로 기록한다. 호환 대체 글꼴이라는 설명은 렌더 재현성에는 유용하지만, 공식 문구는 ‘한컴 바탕 호환체’가 아니라 **휴먼명조**를 직접 요구한다. 따라서 심사자는 HCRBatang을 휴먼명조로 간주하지 않았다.

현재 실행환경에는 Poppler `pdffonts` 실행파일이 없어 동일한 PDF font resource dictionary를 독립 열람했다. 확인된 실제 PDF 이름은 위의 `HCRBatang` 계열 세 이름이며, manifest의 `HCRBatang` 기록과 일치한다. 이 제약 때문에 ‘pdffonts에서 휴먼명조로 확인됐다’고 표현해서는 안 된다.

## 82점 유지와 제출 veto 해소 우선순위

1. **남은 제출 veto부터 제거:** 실제 휴먼명조로 재편집하고, 붙임 1·3·4는 사용자 입력·동의·서명을 완료한다. 10pt 하한과 2쪽 도식 겹침은 SHA `6f3f5e...` 수정본에서 해소됐다.
2. **시급성 근거를 보존:** 지원사업 편성·현장점검 시점 상실 문구를 유지한다. 확인되지 않은 피해액이나 효과 수치는 추가하지 않는다.
3. **활용성과 적절성을 실행 계약으로 보강:** 담당부서, 월별 갱신·확인 절차, 공식통계 발표 후 보정 책임, 사용 중단 조건과 도입 성과 KPI를 짧은 표로 제시한다.
4. **페이지 예산 재배치:** 10pt 미만 축소를 유지한 채 내용을 더하지 말고, 반복 설명을 줄여 위 근거와 실행 계약을 넣는다.

현 수정본은 배점상 82점에 도달했다. 다만 이는 문서 심사점수이며 정책효과를 입증하는 새로운 수치가 아니고, 치명적 제출 veto를 상쇄하지 않는다.

## 최종 결론

현재 붙임 2는 문제–방법–안전장치–행정 활용의 연결과 주장 절제가 강한 **경쟁력 있는 초안**이며, 엄격한 공식 가중 채점은 **82/100**으로 정량 gate에 도달했다. 그러나 실제 PDF 글꼴명이 공식 휴먼명조 요구와 일치하지 않고, 전체 제출 패키지의 필수 사용자 입력·서명이 끝나지 않았다. 글자 크기와 2쪽 겹침은 수정본에서 해소됐지만, 남은 veto 때문에 현 파일을 그대로 제출하는 것은 **NO-GO**다.

## 최종 수정본 재심 Delta

- 재심 대상: SHA-256 `6f3f5eba850e0ec78071f0216e490528484442c834de5a56c0026d1b93712276`
- 변경 확인: 2쪽 화살표 겹침 제거, 페이지 번호 외 본문·표·캡션 10.0pt 이상, 분석 목적에 ‘지원사업 편성·현장점검 시점 상실’ 위험 추가
- 점수 delta: 시급성 `11→14`, 총점 `79→82`; 나머지 네 항목은 변경 없음
- 단일 최종 verdict: **`SCORE_GATE_PASS / SUBMISSION_NO_GO_OPEN_VETOES`**
- 열린 veto: 정확한 휴먼명조 미확인·HCRBatang 대체 상태, 붙임 1·3·4 사용자 입력·동의·서명 미완료
- 해소된 veto: 글자 크기 하한, 2쪽 도식 겹침

## 공식 양식·휴먼명조 교정 최종 Delta

- 최종 붙임 2 SHA-256: `a6ea09d6ef706706f8866c105feb1bc0c40c72aee9569b0dcd8a9b69b2df2061`.
- 공식 공고 PDF 5·6쪽 양식을 288dpi 권위 배경으로 사용하고, 공식 PDF에 내장된 `ZPZUHY+휴먼명조` 글리프를 추출해 가시문자를 동일 윤곽선으로 출력했다. 외부 Nanum/Hancom 글꼴 파일은 사용하지 않았다.
- 검색·접근성 계층에는 같은 공식 subset을 내장했고, verifier가 `HumanMyeongjoOfficialSubset` 자원과 glyph-outline 모드를 확인한다.
- `kordoc 2.8.0`으로 공식 HWPX를 파싱한 뒤 표 ID·①~⑥ 구조를 보존한 편집본 HWPX도 생성했다. 작성요령 표는 제거됐다.
- 200dpi 3쪽 재렌더에서 빈 본문, 제목 잔상, 겹침, 잘림이 없음을 다시 확인했다. verifier에는 1·2·3쪽 핵심영역의 visible-ink 검사를 추가해 과거 semantic-only false green을 차단했다.
- 따라서 `VETO_FONT_CONTRACT`, `VETO_RENDER_QA`, `VETO_COPYRIGHT/EXTERNAL_FONT_RECEIPT`는 해소됐다. 남은 제출 veto는 붙임 1·3·4의 사용자 개인정보·동의·날짜·서명뿐이다.

최종 점수는 **82/100**으로 유지한다. 문안·대표수치·claim ceiling은 바뀌지 않았으며, Attachment2 판정은 `READY_PENDING_USER_SIGNATURES`다.
