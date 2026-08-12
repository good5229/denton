# Phase293 최종 재현성·Git 감사

## Verdict

**NOT_PASS_PRE_COMMIT**

Tests, manifest-listed hashes, protected cube와 staged11은 재현되고 최신 200dpi render와 10pt 최소 본문 크기도 통과한다. 그러나 official form/font/license hard gate가 실패하고 verifier가 이를 놓친다. Package manifest와 build dependency receipts도 완전하지 않다. 따라서 현재 Phase293 package를 final submission closure로 commit하면 안 된다.

이 판정은 submission package의 최종화 범위에 대한 것이다. Existing baseline, final cube와 prior performance artifacts에는 회귀가 없다.

## Current artifact receipts

| artifact | SHA-256 |
|---|---|
| `submission/2026_pohang_data_idea/final/붙임2_아이디어계획서.pdf` | `6f3f5eba850e0ec78071f0216e490528484442c834de5a56c0026d1b93712276` |
| `submission/2026_pohang_data_idea/final/submission_manifest.json` | `9e772987579d2e01eca98759e5be0abd38c9c585d75e6b6b5aee28515ca578bf` |
| `submission/2026_pohang_data_idea/source/figure_manifest.csv` | `04d8cac2f57c9eab5f966575c2fa4823470fa22a5d6209da4aa74c678fb5838c` |
| `submission/2026_pohang_data_idea/source/claim_ledger.csv` | `b4e60959ec95f04cea7ee2a7b586eb32474593df196734dedec34dfc1d2f7321` |
| `submission/2026_pohang_data_idea/source/official_requirement_manifest.json` | `7d09992a4e50105e02f13d5ede025bdb831829fa2a885c87a987b108b2462b32` |
| `submission/2026_pohang_data_idea/final/final_checklist.md` | `c4ab8cb608dcad0f7fb1a14da05d951e05a1633e5ee12a86b3360b6f84dcd8de` |
| builder | `256dab7498e30f877b5924eeb3b8d763cd0cca03044c88f69e238d176512de27` |
| verifier | `0b38c1da4a520f09579b1a5e078ed076f430a2634925aa8d7a4eea442d8616e8` |
| targeted test | `2ea41412c9efb4fb508450631ab847a26a161080218d8fa46035a37bc6ca69f4` |

Official comparison render hashes:

- official page 5: `b3700949a5ee0c9de5fb9e95df4ed6b7c19ab5aace363283a946a702e621c061`
- official page 6: `faa8fc7ce6201eee02ff2de70c67e344661f5f40c34f45f7fdd85f95fa921147`

Current 200dpi attachment2 render hashes:

- page 1: `3f664389e2bf8e7f6b96489b4ba5100d65e86d2efdc699d4255ce5e566e5a904`
- page 2: `3184f7bdcb82617adfbcb941f611989025fd2a59567985bf4787c8055b0074b2`
- page 3: `25b315856e93c52d938da31bfe489014fa88256788abae26c31bee73d1ef8ca6`

## Verification matrix

| check | result | audit interpretation |
|---|---|---|
| `py_compile` builder/verifier/test | PASS | Syntax only |
| Phase293 verifier | PASS | Contract incomplete; false PASS on final readiness |
| targeted Phase293 pytest | 3 passed | Tests call the same incomplete verifier |
| full pytest | 305 passed | No existing regression, not proof of PDF compliance |
| PDF open/page geometry | PASS | A4, 3 pages |
| independent 200dpi render | PASS reproducibility | Reproduces the same visible defects |
| manifest-listed 18 files | PASS bytes/hash | Manifest coverage incomplete |
| exact headings/order/guidance | PASS | ①~⑥ ordered, authoring guidance removed |
| official form preservation | FAIL | ReportLab recreation, not HWPX-derived form |
| exact font identity | FAIL | HCRBatang substitute, not Human Myeongjo |
| body font size | PASS | body/caption/table/evidence styles 10pt 이상 |
| render clipping/overlap | PASS | 최신 200dpi 3페이지 육안 QA에서 결함 없음 |
| font license receipts | FAIL | external fonts used but unreceipted |
| protected26/P0/P1 | PASS | unchanged |
| staged11 | PASS | exact restricted patch unchanged |
| diff checks | PASS | working diff syntax clean |

## PDF font and form audit

The PDF embeds subset `HCRBatang` and `HCRBatang-Bold` on every page. The builder registers those physical resources under logical names `HumanMyeongjo` and `HumanMyeongjo-Bold`; a logical ReportLab alias does not change the embedded font identity.

The official requirement manifest treats font mismatch as `VETO_FONT_CONTRACT`, not a user preference. The current manifest instead allows a compatible substitute subject to print review while retaining `SUBMISSION_READY_PENDING_USER_SIGNATURE_AND_EXACT_FONT_REVIEW`. The caveat is transparent, but the terminal state still weakens an immutable official hard gate and must be corrected or supported by organizer approval.

The builder also creates a new `BaseDocTemplate` and draws the form chrome itself. It does not clone/edit the official HWPX. Therefore the official source receipts prove what was consulted, not that the official form was preserved in the output.

## Render reproducibility and defects

Latest checked-in 200dpi renders were visually inspected at original resolution. FIG-02's final label remains inside its box, FIG-03 arrows no longer cover steps 3 or 6, and all three pages show no Korean glyph breakage or table/figure clipping. The prior render defects are resolved.

The verifier only checks that each PNG is at least 1600×2300. It does not compare pixels, detect text bounding boxes against arrows/borders, or require human QA receipt. Hence current legibility relies on this direct visual witness and lacks automated regression protection.

## Build determinism

During the audit, package artifacts were rebuilt concurrently: the PDF and manifest hashes changed while the visual 200dpi renders remained identical. ReportLab writes creation/modification timestamps and the builder regenerates PDFs, so byte hashes are not deterministic across identical semantic builds.

For reproducible final packaging, the builder must do one of the following:

- set deterministic PDF metadata/timestamps and stable object ordering, or
- define and verify a semantic/render hash in addition to the current byte hash, while preserving a single immutable signed final byte artifact.

Until then, rebuilding a visually identical package changes manifest receipts and invalidates prior reviews.

## Manifest coverage gaps

`submission_manifest.json` receipts 18 selected files, but final verification depends on additional unreceipted artifacts, including:

- `source/claim_ledger.csv`
- `source/official_requirement_manifest.json`
- `final/final_checklist.md`
- three checked-in 200dpi page renders
- builder, independent verifier and tests
- Phase293 compliance/claim/visual architecture and final red-team/repro reports

The verifier reads `claim_ledger.csv` but does not require it to appear in `manifest["files"]`. A changed claim ledger can therefore affect verification without manifest authority. The final manifest must include every source, dependency, QA artifact and code/test hash needed to reproduce or validate the package.

## External dependency and license reproducibility

Builder reproduction depends on machine-specific absolute resources:

- official PDF/HWPX under `/Users/bellhundred/Desktop/...`
- HCR/Hancom Batang under `/Applications/HwpMac2014VIEWER.app/...`
- NanumSquare under `/Library/Fonts/...`

Official source byte hashes are recorded, but the font files are neither hashed nor licensed in the manifest. A clean checkout on another machine cannot reproduce the figures/PDF without manually recreating this environment, and may render different glyph metrics.

Required repair:

1. Record exact font family, filename, SHA-256, version and license/embedding rights.
2. Use exact Human Myeongjo or a documented organizer-approved substitute.
3. Fail closed when those resources are unavailable or differ.
4. Record renderer/library versions and official source acquisition instructions without committing private user paths as the only locator.

## Manifest and terminal-state consistency

The package manifest says `SUBMISSION_READY_PENDING_USER_SIGNATURE_AND_EXACT_FONT_REVIEW`, and its `font_contract.status` transparently says substitute font and user review are required. Nevertheless, the current PDF still has form/font/license failures. Terminal status must be lowered before any commit intended to represent final submission readiness unless organizer approval closes the exact-font/form interpretation.

Recommended terminal states:

- now: `BLOCKED_ATTACHMENT2_FORM_FONT_LICENSE`
- after attachment2 fixes but before personal input: `ATTACHMENT2_READY_PENDING_USER_INPUT_SIGNATURE`
- only after all four PDFs and signatures: `SUBMISSION_READY`

## Privacy and user placeholders

The fail-closed handling of attachments 1, 3 and 4 is correct.

- Three PDFs are explicitly suffixed `USER_INPUT_REQUIRED_SIGNATURE_REQUIRED`.
- Unsuffixed false-ready versions do not exist.
- Each placeholder is listed in the manifest and its bytes/hash match.
- Attachment2 metadata author is anonymous.
- `email_sent=false`.

These placeholders must remain excluded from a real submission until the user supplies and confirms personal fields, consent choices, dates and signatures.

## Protection and real-index audit

| receipt | value | result |
|---|---|---|
| protected path count | 26 | PASS |
| protected map SHA-256 | `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7` | PASS |
| final cube P0 | `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63` | PASS |
| Phase279 P1 | `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3` | PASS |
| staged path count | 11 | PASS; nationwide11 only |
| staged11 restricted patch | `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4` | PASS |
| real index SHA-256 | `90259f2ddaab7c6a293711fe129e620b90836fba672583a9d230d2dec10a7f53` | unchanged by this audit |

No stage, unstage, commit or push was performed. Existing unrelated dirty files were not modified.

## Required verifier/test additions

Before re-audit, add tests that fail on the current package:

1. Enumerate PDF `/BaseFont` and require exact approved font identity.
2. Inspect text operations and reject content body/table/caption below 10pt; current output should pass this new regression gate.
3. Require a reproducible receipt proving final document derives from the official editable form, not merely that official files were consulted.
4. Add figure geometry checks ensuring arrows do not intersect text bounding boxes and text stays inside boxes.
5. Require a signed human-render QA receipt for all 3 pages after automated checks.
6. Require font license/hash/embedding receipts and reject false `external_asset_used=false` claims.
7. Require manifest coverage for every verifier input and final artifact.
8. Reject `SUBMISSION_READY_PENDING_USER_SIGNATURE` whenever any attachment2 hard gate is unresolved.

## Pre-commit gate

Do not stage or commit the current package as a final submission closure. A corrective implementation may be committed only after:

- official HWPX form preservation is demonstrated;
- exact/approved font and 10~13pt content are verified (10pt minimum is already satisfied);
- FIG-02/03 render fix remains clean under automated and direct QA;
- license receipts and complete manifest are regenerated;
- targeted/full tests and independent verifier catch the prior failures and then pass;
- new 200dpi renders receive direct visual QA;
- protected26/P0/P1/staged11 and diff checks remain unchanged.

Final result: **NOT_PASS_PRE_COMMIT**. The repository baseline remains protected, but the Phase293 submission package is not yet compliant or reproducibly final.

## Post-fix reproducibility delta

앞선 `NOT_PASS_PRE_COMMIT`은 과거 HCRBatang/ReportLab 재작성본에 대한 판정이다. 최신 artifact에서 해당 blocker는 다음과 같이 닫혔다.

- final PDF SHA-256: `a6ea09d6ef706706f8866c105feb1bc0c40c72aee9569b0dcd8a9b69b2df2061`.
- submission manifest SHA-256: `9a1d98eaeed421d6ae9a8a5c5cd6ae341120f3f9330fdcfef0cbc69518dfb252`.
- official editable HWPX SHA-256: `b8fc5dea5c825ac10ea236ce3a431c91ed4be61acf266476b801fca956c980f5`.
- 공식양식은 authority PDF 5·6쪽 raster 288dpi로 보존했고, 가시 텍스트는 해당 PDF에서 추출한 휴먼명조 glyph outlines다. 외부 font file/license dependency는 없다.
- verifier가 실제 raster 핵심영역의 visible ink를 확인하므로 semantic text만 남고 가시글자가 사라지는 회귀를 실패 처리한다.
- targeted Phase293 `4 passed`, full suite `306 passed`; builder/verifier py_compile, package verifier, 200dpi 3쪽 육안 QA가 통과했다.
- protected26/P0/P1 및 기존 nationwide staged11 restricted patch `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`는 변경하지 않았다.

최종 재현성 판정은 **`PASS_PRE_COMMIT_ATTACHMENT2_READY_PENDING_USER_SIGNATURES`**다. 이 판정은 붙임 2 및 fail-closed placeholder package의 보존 commit을 허용하며, 개인정보·동의·서명이 없는 붙임 1·3·4의 실제 제출이나 이메일 발송을 승인하지 않는다.

## Detailed-content revision reproducibility delta

- final PDF: `6aef25b5f55c249f6fc594fe07119c01d885b4c42f224cff24e947bf50a2a243`.
- official editable HWPX: `d6dbc37a766a7f1879775c099e7184fcd703e5614a7753997595de00b11759da`.
- submission manifest: `8beab4e0210bec15fe31a4ee84867b4d2c87ba5f008087656e129d086986f289`.
- package verifier PASS, targeted Phase293 4 PASS, full suite 306 PASS.
- 200dpi 3쪽을 직접 확인했으며 10pt 하한, 공식양식·휴먼명조, 3쪽과 대표수치 5개 계약을 유지했다.

상세화는 원고·HWPX·PDF 생성 코드에 함께 반영되어 재생성 가능하다. 판정은 **`PASS_PRE_COMMIT_ATTACHMENT2_READY_PENDING_USER_SIGNATURES`**로 유지한다.
