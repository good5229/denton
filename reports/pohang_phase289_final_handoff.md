# 포항 Phase289 최종 Handoff

## 1. 최종 결론

- `phase`: `289`
- `bounded_end_state`: `blocked_by_missing_upper_actual`
- `sol_final_decision`: `BLOCKED_BY_MISSING_UPPER_ACTUAL`
- `red_team_verdict`: `approve_with_limits`
- `reproducibility_verdict`: `PASS_PRE_COMMIT`
- `hard_gate_eligible_routes`: `0`
- `clean_independent_clusters`: `0`
- `selected_spatial_route`: `NONE`
- `selected_industry_route`: `NONE`
- `selected_temporal_route`: `NONE`
- `selected_joint_route`: `NONE`
- `fine_actual_available`: `false`
- `fine_accuracy_metric_created`: `false`
- `upper_accuracy_metric_created`: `false`
- `five_percent_claim_created`: `false`
- `shadow_cube_created`: `false`
- `final_cube_modified`: `false`

Phase289는 평균 5% 이내 성능을 달성하지 못한 모델 실험이 아니다. 공식 metric을
계산할 자격이 있는 prior-unexposed·vintage-locked·schema-resolved upper actual이
없어 모델 실험을 시작하지 않은 **증거 차단 종료**다. 따라서 5%는 `FAIL`이나
`PASS`가 아니라 **`NOT_ESTIMABLE`**이다. 0행 산출물은 오차 0%를 뜻하지 않는다.

기존 Phase278 공간배분, Phase44/45 산업 anchor·소분류 fallback, 비례형
Denton/indicator 시간배분과 기존 final cube를 유지한다.

## 2. 실험 목적

직접 actual이 없는 `읍면동 × KSIC 소분류 × 월간 GVA/매출` 세부 큐브를 임의의
pseudo-actual로 평가하지 않고, 지역·산업·시간 배분 연산자를 공식 상위 해상도
actual이 있는 동형 유사과제에서 검증하려 했다. 검증 가능할 경우에만 pooled WMAPE와
macro parent-block WMAPE를 각각 5% 이하로 낮추는 절대 co-gate를 적용하고, 상대개선·
fold 승리·하방위험·bootstrap·negative control을 함께 통과시키는 것이 목표였다.

상위 analog PASS도 fine accuracy가 아니라 `upper-resolution validated transfer
candidate`로만 표현하도록 처음부터 주장 범위를 제한했다.

## 3. 수행 경과

1. Phase44/45·278·279·285·287·288 계보와 기존 기준선을 재현했다.
2. A~I·L 독립 Round 0 memo와 고정 pair 양방향 교차검토 10건을 완료했다.
3. 10행×25열 upper-actual registry, 13행×39열 resolution mapping, 12행×49열
   prior-exposure ledger를 만들었다.
4. Sol은 hard-gate eligible route 0건을 확인하고 S-MMS 한 source에 대해서만
   `COLLECT_ONE_ADDITIONAL_EVIDENCE_BATCH`를 승인했다.
5. E1은 KOSIS `101/DT_1FS1001_S` 2020~2022 provider archive 3개를 값 파싱 없이
   봉인하고 schema·계보·접근기록을 감사했다.
6. E1 PASS 기준 1(raw integrity)과 9(reproducibility/protection)는 PASS했지만,
   기준 2~8은 FAIL했다.
7. Sol은 no-pivot 규칙을 적용해 모든 축·joint route를 `NONE`으로 닫고 최종 상태를
   `blocked_by_missing_upper_actual`로 확정했다.
8. 구현 담당자는 모델 대신 7개 header-only 0행 CSV, blocked 보고서 5개, execution
   manifest, 통합 runner·verifier·wrapper·tests를 만들었다.
9. Red-team 수정 후 Phase289 26개 테스트와 전체 249개 테스트, 회계·보호·Git 검사를
   통과했다.

## 4. Actual·proxy·vintage 판정

| source/축 | 자기 estimand actual | clean confirmatory | historical as-of | 최종 용도 |
| --- | --- | --- | --- | --- |
| S-MMS survey VA 2020~2022 | 예 | 아니오 | first release 미입증 | E1 metadata/provenance audit만 |
| 시군구 GRVA 2019~2023 | 공식 compiled actual | 아니오, prior-exposed | current revised | backup도 no-pivot로 종료 |
| 포항 제조업 VA 2020~2024 | 예 | 아니오, prior-exposed | current revised | retrospective evidence만 |
| 시도 분기 실질 GRDP | 공식 compiled actual | 아니오, whole workbook exposed | single latest vintage | retrospective evidence만 |
| 포항 EMD 사업체·종사자 2023 | 자기 변수 actual, GVA proxy | 아니오 | historical release chain 미완료 | Phase278 baseline 유지 |
| 포항 일반구 매출 2024 | 매출 actual | 아니오, Phase279/285 discovery | release chain 미완료 | confirmatory 재사용 금지 |
| 공간×산업×시간 3축 | 없음 | 없음 | 없음 | joint route `NONE` |

S-MMS raw 3개는 provider filename 그대로 보존했고 byte SHA-256이 receipt와 3/3
일치한다. Access log 26행의 `target_value_read_success`, `value_parser_ran`,
`schema_parser_ran`, `archive_decompressed` 합은 모두 0이다. 그러나 이는 현재 E1
batch만 증명한다. Exact source의 과거 접근은 `UNKNOWN`이고 successor
`DT_1FS1101`의 중첩 2020~2022 block은 value·candidate·metric·selection에 이미
노출됐다.

## 5. E1이 실패한 이유

1. Exact `DT_1FS1001_S`의 모든 과거 value-access 부재를 증명하지 못했다.
2. Successor 조사계열의 같은 기간·지역·산업·부가가치 범위가 이미 개발·평가에
   노출됐다.
3. Exact item code·unit과 table-specific parent/child universe가 미확정이다.
4. 동일 source·unit·coverage·period의 explicit official parent가 확인되지 않았다.
5. Confidentiality symbol·threshold·other/unclassified·whole-block suppression 규칙이
   완결되지 않았다.
6. 2020~2022 KOSIS↔official region/boundary mapping이 complete·unique하지 않다.
7. First-release/revision ledger와 fold-cutoff predictor historical byte가 없다.
8. Clean independent `province×year` outer cluster가 3개 이상이 아니라 0개다.

Raw byte seal 성공은 자료 무결성 증거이지 confirmatory eligibility나 성능 증거가
아니다.

## 6. 기준선과 성능 판정

| 축 | 기존 권위 기준선 | Phase289 성능 판정 | 처분 |
| --- | ---: | --- | --- |
| 시 산업 중분류 | Phase44/45 share MAE `8.4941%p` | `NOT_ESTIMABLE` | 유지 |
| 읍면동×중분류 공간 | Phase278 share MAE `2.8744%p` | `NOT_ESTIMABLE` | 유지 |
| 남·북구 중분류 매출 | Phase279 share MAE `8.8019%p` | discovery-only | 유지·confirmatory 재사용 금지 |
| 소분류 fallback | share MAE `4.9754%p` | `NOT_ESTIMABLE` | 유지 |
| 시간축 | 비례형 Denton/indicator | `NOT_ESTIMABLE` | 유지 |
| 다해상도 회계 | max error `4.657e-10` | Phase283 27/27 PASS | integrity만 유지 |

기존 MAE `%p`와 Phase289의 미생성 WMAPE를 섞어 평균 5%를 만들지 않았다. 합계보존·
raw hash·0행을 성능개선으로 세지 않았다.

## 7. 이번 단계에서 실제로 개선된 점

예측 성능은 개선되지 않았다. 대신 다음 연구·운영 통제가 개선됐다.

- Actual/proxy/current-revised/historical-as-of/prior-exposure를 기계판독 registry와
  ledger로 분리했다.
- 5%를 pooled+macro 절대 co-gate로 정의하고 최소 독립 cluster·상대개선·하방·
  bootstrap을 함께 요구했다.
- Reconciliation accounting과 predictive accuracy, actual-parent allocation-only와
  end-to-end 성능을 분리했다.
- 기존 temporal 방법 일부가 서로 다른 모델명이지만 동일 prediction을 재라벨링한
  alias임을 확인하고 model-identity·fit-budget gate를 추가했다.
- S-MMS provider bytes와 HTTP/access provenance를 값 비열람 상태로 봉인했다.
- 과거 source-family 노출을 찾아 clean confirmatory라는 잘못된 승격을 차단했다.
- Hard gate 실패 시 actual을 열지 않고 header-only 0행으로 종료하는 runner/verifier를
  구현했다.
- Mixed Git index에서 기존 staged 11의 restricted patch/blob을 유지하면서 Phase289
  allowlist만 추가할 수 있도록 검사를 강화했다.

## 8. 구현·검증 결과

- Header-only CSV: 7개, 각 data row 0
- Actual/prediction/numeric metric row: 0
- Preregistration/model/shadow artifact: 미생성
- Phase289 targeted tests: `26 passed`
- Full pytest: `249 passed`
- Phase283: `27/27 PASS`, duplicate/nonfinite/negative 0, max `4.657e-10`
- Raw provider hash: `3/3` 일치
- Protected paths: `26/26` 불변
- Final cube P0: `372abf8a…9f63` 불변
- Phase279 P1: `b4650034…21c3` 불변
- Existing staged 11 restricted patch: `be602f7e…e9b4` 불변
- Execution semantic contract: `be9b89d9…828`

Red-team의 `approve_with_limits`와 재현성 감사의 `PASS_PRE_COMMIT`은 이 blocked
closure에만 적용한다.

## 9. Goal 최종 질문 답변

| 질문 | 답변 |
| --- | --- |
| 각 연산자는 어떤 상위 actual로 검증됐는가? | 없음. 후보 metadata/provenance만 감사했고 eligible route 0이라 성능값을 열지 않았다. |
| 상위 검증과 fine 적용은 동형적인가? | 판정 불가. Parent·suppression·boundary·vintage·feature cutoff가 닫히지 않았다. |
| 공간 연산자는 baseline보다 개선됐는가? | `NOT_ESTIMABLE`; Phase278 유지. |
| 시간 연산자는 Denton보다 개선됐는가? | `NOT_ESTIMABLE`; 기존 Denton/indicator 유지. |
| 산업 연산자는 직전구조·종사자 share보다 개선됐는가? | `NOT_ESTIMABLE`; Phase44/45·fallback 유지. |
| 축별 개선이 결합에서도 유지됐는가? | 축별 PASS 0, joint route 0이라 평가하지 않았다. |
| 개선이 대규모 셀에 집중되는가? | 개선·셀 오차를 계산하지 않아 알 수 없다. |
| Macro·small-cell 성능은? | 모두 미계산이다. |
| Reconciliation 전후 차이는? | 미계산이다. Phase283은 accounting integrity일 뿐이다. |
| Parent와 allocation 중 병목은? | 수치 병목 전 단계이며 현재 병목은 eligible actual·계보·vintage·schema다. |
| Negative control·future placebo는 통과했는가? | 실행하지 않았다. Hard gate 이전 차단이며 PASS도 FAIL도 아니다. |
| Historical vintage·공표 누수가 없는가? | 증명되지 않아 route를 차단했다. |
| 상위 결과를 fine 정확도로 과장했는가? | 아니다. Fine accuracy metric은 0건이다. |
| Fine shadow 근거가 있는가? | 없다. Grade A/B가 없고 shadow는 미생성이다. |
| 기존 final cube를 유지해야 하는가? | 그렇다. |
| 다음 직접 source 우선순위는? | 축보다 먼저 아래 eligibility bundle 전체를 확보해야 한다. |

## 10. 제약·한계

- Fine actual이 없어 세부 정확도를 직접 검증할 수 없다.
- 기존 포항·전국 upper panel은 이미 후보·metric·selection에 노출됐다.
- Current/latest revised 자료를 historical as-of predictor로 쓸 수 없다.
- 사업체 소재지, 수행지, 시설 소재지, 서비스 발생지의 geography는 서로 다르다.
- Survey VA, 국민계정 GVA, 매출, 출하, 고용, 시설 activity는 동일 estimand가 아니다.
- Suppression을 0으로 두거나 parent residual로 복원할 수 없다.
- Header-only 0행은 오차 0이나 비악화를 뜻하지 않는다.
- Access log는 현재 batch만 증명하며 과거 전체 미열람을 보증하지 않는다.
- Phase289 내부 no-pivot 규칙 때문에 기존 latest-revised panel로 우회하지 않는다.

## 11. 다음 신규 실험의 최소 재개 조건

별도 Goal에서 다음을 한 묶음으로 확보해야 한다.

1. 기존 Phase에서 값·후보·metric·selection에 노출되지 않은 직접 upper actual
2. Provider original bytes, HTTP receipt, exact SHA와 완전한 access log
3. 동일 universe의 explicit official parent와 complete child universe
4. Exact item/unit/construct, suppression·other/unclassified 규칙
5. 기준연도 geography와 lossless KSIC mapping
6. First-release/revision archive와 fold-cutoff feature historical bytes
7. 최소 3개 clean independent outer cluster; 5% 지원 문구에는 최소 5개
8. Independent custodian 또는 OS 수준 value-path deny
9. Outer actual 개봉 전 candidate·feature·split·metric·stop rule hash-lock

이 bundle이 없으면 source 이름만 바꾸는 재탐색, latest-revised replay 또는 tuning 확대를
하지 않는다.

## 12. 다음 실험용 복사 프롬프트

```text
Codex Goal — Phase290 신규 prior-unexposed upper actual eligibility 확보

목표:
포항 읍면동×소분류×월 추정의 지역·산업·시간 연산자를 검증할 수 있는
genuinely new prior-unexposed direct upper actual을 확보한다.

권위 입력:
- reports/pohang_phase289_final_handoff.md
- reports/pohang_phase289_sol_council_decision.md
- reports/pohang_phase289_s_mms_evidence_delta.md
- reports/red_team_review_289.md
- reports/reproducibility_git_audit_289.md

금지:
- Phase289에서 닫힌 S-MMS shipment/다른 연도·table, S-GRDP, latest-revised temporal,
  기존 industry replay 또는 joint view로 pivot하지 않는다.
- Pseudo-actual, suppression residual 복원, current snapshot의 historical 승격,
  fine accuracy·5% 주장을 만들지 않는다.
- Actual 값을 열기 전에 route·feature·split·metric을 선택하지 않는다.

첫 checkpoint:
1. 후보 source의 provider bytes·HTTP receipt·SHA를 독립 custodian이 봉인한다.
2. exact source×region×industry×period prior-exposure collision이 0인지 증명한다.
3. same-universe official parent/child, construct, suppression, geography, KSIC를 확정한다.
4. first-release/revision과 predictor available_from을 fold별로 확정한다.
5. clean independent outer cluster가 최소 3개인지 값 비열람 상태에서 판정한다.

위 다섯 gate 중 하나라도 실패하면 값·모델·metric을 만들지 않고 종료한다.
모두 PASS할 때만 Sol이 축별 최대 한 route를 선택하고 preregistration을 hash-lock한다.
5%는 upper analog의 pooled WMAPE와 macro parent-block WMAPE가 모두 5% 이하이고
상대개선·fold·downside·bootstrap·negative-control gate를 동시에 통과할 때만 말한다.
Fine accuracy와 final cube 교체는 별도 Goal에서도 직접 actual 없이는 금지한다.
```

## 13. Git handoff

Phase289는 Goal이 지정한 다섯 path-scoped commit으로 분리한다.

1. goal·contracts·agent council·resolution mapping
2. upper registry·provenance·raw·Sol·E1
3. axis code/tests/reports/header-only axis CSV
4. joint·negative-control·execution manifest
5. red-team·reproducibility·status·final handoff

기존 nationwide staged 11은 어느 commit에도 포함하지 않는다. Ignored `data/`는 exact
Phase289 path만 force-add한다. Commit 후 real index에 기존 staged 11만 남는지,
Phase287/288 verifier가 직접 PASS하는지 확인한 뒤 branch를 push한다. 최종 commit·push
SHA는 terminal receipt와 사용자 응답에서 전달한다.
