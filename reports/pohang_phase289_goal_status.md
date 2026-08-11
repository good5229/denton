# 포항 Phase289 상위 Actual 유사검증 Goal 상태

- goal_id: `pohang_phase289_upper_actual_analog_validation`
- phase_number: `289`
- objective: 읍면동×KSIC 소분류×월간 GVA/매출 actual이 없는 조건에서 지역·산업·시간 배분 연산자를 공식 상위 해상도 actual로 동형 검증하고, 가능한 검증범위의 평균 오차를 5% 이내로 낮춘다.
- fine_target_actual_available: `false`
- fine_accuracy_claim_allowed: `false`
- target_average_error_threshold: `5% on eligible upper-resolution official-actual tasks only`
- current_checkpoint: `Bounded state finalized / scoped Git release`
- progress_pct: `100%`
- branch: `codex/pohang-phase289-upper-actual-analog-validation`
- baseline_head: `89e42f376c400ae3fe586978beef1f0f71d8411f`
- final_cube_modified: `false`

## 현재 권위 기준선

| 축 | 기준선 | 역할 |
| --- | ---: | --- |
| 시 산업 중분류 | Phase44/45 MAE `8.4941%p` | 상위 산업구조 앵커 |
| 읍면동×중분류 공간 | Phase278 MAE `2.8744%p` | 현행 공간배분 기준 |
| 남·북구 중분류 매출 | Phase279 MAE `8.8019%p` | discovery·진단축 |
| 소분류 구조 fallback | MAE `4.9754%p` | 제한적 과거 구조근거 |
| 다해상도 회계 | 최대오차 `4.657e-10` | 무결성 상한 |

## 현재 확인된 actual·analog 후보

| 축 | 확인 자료 | 기간·규모 | 현재 상태 |
| --- | --- | --- | --- |
| 공간 | KOSIS 광업제조업조사 시도→시군구 출하액 | 2020~2022, KSIC 10차 | `GO_FOR_PREREGISTRATION_ONLY`; actual 값 미개봉, 억제·코드·분모 gate 대기 |
| 공간 | 전국 시군구×산업 연간 GVA | 2019~2023, 222 지역명·56 산업코드 raw universe | prior-exposed current-revised backup |
| 공간 | 포항 29 EMD×74 중분류 사업체·종사자 | 2023 1개년 | actual이나 GVA/매출과 construct 차이 |
| 산업 | 포항 제조업 중분류 GVA·종사자 | 2020~2024, 16개 완전패널 | 직접 GVA이나 prior exposure로 strict clean outer block 0; replay만 `LIMITED` |
| 시간 | 공식 시도×광역산업 분기 실질 GRDP | 2015Q1~2026Q1 | official criterion이나 과거 수준·feature vintage 및 clean outer 부재; latest-revised replay만 `LIMITED` |
| 결합 | 시군구×산업×연간과 시도×산업×분기 | pairwise source 존재 | 동일 3축 actual은 미확인 |

## Checkpoint 0 재현 영수증

- Phase287 BuildingHUB verifier: PASS, 73,008 raw/observed PK.
- Phase287 independent validation: PASS, holdout·prediction·metric 0.
- Phase288 Route C verifier: PASS, numeric output 0, final cube false.
- 기존 performance/submission verifier: PASS.
- Phase283 accounting: `27/27 PASS`, max error `4.657e-10`.
- poster verifier: PASS.
- 기존 전국 staged 11 cached patch SHA: `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`.

## 동결된 주장 경계

1. 평균 5% 목표는 공식 upper-resolution actual이 있는 등록 task의 사전등록 primary metric에만 적용한다.
2. 상위 task PASS를 읍면동×소분류×월 정확도로 표현하지 않는다.
3. reconciliation 또는 annual-total closure를 성능 개선으로 계산하지 않는다.
4. 2024 남·북구 discovery actual을 confirmatory candidate 선택에 쓰지 않는다.
5. Sol route lock 전에는 모델을 학습하거나 outer actual 성능을 계산하지 않는다.
6. PASS gate 미달이면 기존 Phase278·Phase44/45·Denton baseline을 유지한다.

## Agent Round 0 결론

- A~I와 L 독립 memo를 완료했다. 전원은 fine-resolution 5% 주장과 Sol 이전 numeric outer 평가를 금지했다.
- 공간 `S-MMS`만 신규 actual을 열지 않은 preregistration 후보로 남았다. 출하액·10인 이상 사업체라는 construct 제한 때문에 제조업 공간 연산자 이상의 전이는 금지한다.
- 시간과 산업 패널은 공식 actual이지만 과거 개발에 이미 노출됐고 historical as-of feature/archive가 부족하다. 현재 최대 지위는 `LIMITED_VALIDATION_ONLY`다.
- 5%는 축별 pooled WMAPE와 macro parent-block WMAPE가 모두 5% 이하이고, 상대개선·fold 승리·하방·bootstrap gate를 함께 통과할 때만 상위 analog에 한해 사용할 수 있다.
- 기존 temporal 후보 중 일부는 서로 다른 모델명이 동일 prediction을 재라벨링한 것으로 확인돼 model-identity gate가 필요하다.

## Sol 최종 결정과 E1 결과

- Sol Round 2 최초 결정은 `COLLECT_ONE_ADDITIONAL_EVIDENCE_BATCH`였고, S-MMS 한 source에 한정한 E1을 한 번 실행했다.
- Provider archive 3개는 값 파싱 없이 봉인했다. raw SHA 3/3, access log 26행, target value read·parser·decompress 0건이다.
- E1 PASS 기준 1·9는 통과했지만, prior exposure·exact schema·official parent·suppression·boundary·vintage·feature cutoff·clean outer support 기준 2~8은 실패했다.
- Exact source의 과거 접근은 `UNKNOWN`이고 successor 2020~2022 panel은 value·candidate·metric·selection에 이미 노출됐다. clean independent outer cluster는 0이다.
- Sol 최종 결정은 `BLOCKED_BY_MISSING_UPPER_ACTUAL`, bounded state는 `blocked_by_missing_upper_actual`이다. 모든 축·joint route는 `NONE`이다.
- Preregistration·model·prediction·metric·bootstrap·5% 계산은 승인되지 않았다. 기존 Phase278·Phase44/45·비례형 Denton baseline과 final cube를 유지한다.

## Fail-closed 구현 결과

- 통합 runner·독립 verifier·축별 wrapper·26개 합성 테스트가 PASS했다.
- 전체 테스트 스위트도 `249/249 PASS`했고 red-team은 `approve_with_limits`, 재현성 감사는 blocked closure 범위에서 `PASS_PRE_COMMIT`으로 판정했다.
- 공간·산업·시간·결합 prediction, policy, transferability, negative-control CSV 7개는 계약 header-only 0행이다.
- Actual·prediction·numeric metric 행은 0이고 execution manifest의 semantic contract SHA는 `be9b89d995c09ed0a074eadb593caad2263b4067d861a4d920947321ef7ad828`이다.
- Protected 26, final cube P0, Phase279 P1, 기존 nationwide staged 11 restricted patch는 불변이다.
- 평균 5% 목표는 달성 여부를 계산할 적격 actual이 없어 `NOT_ESTIMABLE`; 성능개선 주장은 만들지 않았다.

## 다음 단일 행동

완료된 blocked bounded state와 baseline 유지 결론을 다섯 개 path-scoped commit으로 분리했다. 기존 nationwide staged 11과 사용자 소유 변경을 제외한 상태로 최종 검증 후 branch를 push한다.

## 진행표

| checkpoint | 누적 진척률 | 상태 |
| --- | ---: | --- |
| 저장소·기준선 재현 | 8% | 완료 |
| Agent Round 0 | 16% | 완료 |
| Cross-review | 23% | 완료 |
| Upper actual registry | 32% | 완료 |
| Sol route lock | 38% | 완료 — `BLOCKED_BY_MISSING_UPPER_ACTUAL` |
| Preregistration hash-lock | 45% | 차단 완료 — 미생성 |
| 공간 실험 | 58% | 차단 완료 — route `NONE`, 0행 |
| 산업 실험 | 70% | 차단 완료 — route `NONE`, 0행 |
| 시간 실험 | 82% | 차단 완료 — route `NONE`, 0행 |
| 결합 실험 | 90% | 차단 완료 — route `NONE`, 0행 |
| Red-team·회계감사 | 97% | 완료 — `approve_with_limits` / `PASS_PRE_COMMIT` |
| Handoff·scoped Git | 100% | 완료 — bounded state·5개 exact path group 확정 |
