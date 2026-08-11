# 포항 Phase286 F37 독립검증 최종 보고서

## 1. 실험 질문과 사전 가설

공식 공공하수처리시설의 유입·방류 activity를 공식 서비스권역으로 남구·북구에 배분할 수 있을 때만 F37 공간 proxy 후보를 평가한다는 질문이었다. 현재 공식 서비스 fraction과 독립 매출 actual이 모두 없으므로 성능 가설은 평가하지 않았다.

## 2. Subagent 구성과 합의·반대의견

방법론, 공식데이터, 건설·공간귀속, 비교도시, 코드계보 관점의 독립 자문과 교차검토를 거쳤다. 합의점은 proxy history를 outcome history로 세지 않고, 시설 소재지를 서비스권역으로 대체하지 않으며, 독립 actual이 없으면 성능 수치를 만들지 않는다는 것이다. red-team은 audit-only fail-closed 산출물만 승인하고 독립검증·후보계산·큐브연결은 기각했다.

## 3. 데이터 계보

한국환경공단의 공식 공공하수처리시설 연파일은 2015~2024의 10개 원파일이며 ingestion 단계에서 원본 SHA와 포털 식별자를 보존했다. 포항 필터 후 124 facility-year와 14개 canonical facility가 정규화됐다. 이 자료는 시설 activity actual이지만 F37 매출 outcome에 대해서는 proxy다.

## 4. 공표시점·vintage·누수 감사

연파일마다 기준연도·등록일·retrieval date가 manifest에 분리돼 있다. 여러 해의 proxy가 존재한다는 사실은 여러 해의 매출 holdout을 뜻하지 않는다. 2024 매출 actual은 이미 discovery에서 노출돼 있어 이번 runner가 성능 입력으로 파싱·사용하거나 재평가하지 않았다. current public files를 과거 예측시점 snapshot으로 표현하지 않는다.

## 5. discovery와 holdout 정의

알려진 discovery sales-actual 연도는 2024 한 해지만 이번 산출물에는 값이나 성능을 기록하지 않았다. 독립 holdout ID는 비어 있고 독립 holdout 수는 0이다. 2015~2024 activity 10개년과 124 facility-year를 성능 표본으로 세지 않았다.

## 6. Phase279 기준선 재현

Phase279 baseline artifact는 ingestion manifest에 고정된 SHA와 일치하는지만 확인했다. 파일 내용을 읽어 F37 기준선 수치나 discovery 오차를 다시 계산하지 않았다. 후보가 없고 paired holdout이 없으므로 기준선 성능 비교도 수행하지 않았다.

## 7. 후보 정의와 사전등록

사전등록에는 P1 유입량 기반 후보와 P2 방류량 기반 민감도가 정의돼 있다. 두 후보 모두 공식 시설별 남·북구 service fraction이 존재할 때만 계산할 수 있다. mapping gate가 FAIL이므로 P1·P2, blend, 시설용량 fallback, 시설소재지 shortcut을 전부 실행하지 않았다.

## 8. 전체 결과

결과 상태는 `not_estimable`이다. predictions는 header-only 0행이고 metrics는 숫자 값이 비어 있는 상태행 1개다. 후보 share, actual share, baseline share, AE, WAPE, delta, 개선폭, 순위, bootstrap 값은 생성하지 않았다.

## 9. 도시·연도·셀별 결과

평가 가능한 독립 city-year-sector 셀이 0개이므로 셀별 결과표는 비어 있다. 시설연도 행은 source audit record이며 예측 셀이나 holdout 셀이 아니다.

## 10. 최대악화·신규 고오차 셀

paired prediction과 actual이 없어 최대악화와 신규 고오차 셀은 정의되지 않는다. 0으로 대체하지 않고 `not_estimable`로 유지했다.

## 11. F42 또는 대체 negative control

F37 candidate 자체가 계산되지 않았으므로 F42나 다른 업종에 신호를 적용하지 않았다. 시간·공간 permutation과 다른 negative control도 성능 수치를 만들지 않기 위해 실행하지 않았다. 후보가 재개될 때에도 negative control은 선택용이 아니라 과잉적용·누수 경고용으로만 사전등록해야 한다.

## 12. 수행지 귀속률·결측률·매핑감사

14개 시설 모두 `mapping_gate=FAIL`이며 service_fraction_south, service_fraction_north, fraction_sum은 공란이다. 시설 소재지는 audit field일 뿐 서비스권역이 아니므로 shortcut을 적용하지 않았다. 공식 공개·로컬 경로에서 시설별 남·북구 service fraction을 확보하지 못했다는 범위까지만 주장하며, 어느 기관에도 자료가 존재하지 않는다고 단정하지 않는다.

## 13. 회계·재현성 검증

runner는 preregistration, council, red-team, baseline artifact, ingestion manifest와 ingestion output의 SHA를 확인한 뒤 fail-closed 출력을 생성했다. 보호된 Phase45·277·282 코드·큐브·registry·release artifact의 실행 전후 SHA가 모두 동일하다. 성능 회계는 계산 대상이 없으며 Phase283 총량정합성을 후보 정확도 근거로 사용하지 않는다.

## 14. Red-team 지적과 반영

red-team의 승인범위를 그대로 반영했다. predictions 0행, metrics 숫자 0개, candidate rows 0개, mapping FAIL, holdout 0, facility-location shortcut false, final cube false를 decision과 verifier가 강제한다. 2024 discovery 성능, P1·P2 값, 개선폭, bootstrap은 계산하지 않았다.

## 15. 채택 / 제한후보 / 기각 / 검증불가 판정

최종 판정은 후보 성능의 채택·제한후보·기각이 아니라 `data_unavailable_for_candidate_mapping`이다. 보조 판정은 `data_unavailable_for_independent_validation`이다. F37 후보가 좋거나 나쁘다는 결론이 아니라 현재 평가가 정의되지 않는다는 결론이다.

## 16. 최종 큐브 연결 여부

`wired_to_final_cube=false`다. Phase45 큐브, Phase277 registry, Phase282 release bundle은 수정하지 않았으며 후보 output을 운영축에 연결하지 않았다.

## 17. 정확도 주장 가능 범위

주장 가능한 것은 공식 시설자료 10개년을 보존·정규화했고, 공개·로컬 감사 범위에서 서비스 fraction을 확보하지 못했으며, 독립 F37 매출 holdout이 0이라는 사실뿐이다. 후보 정확도, Phase279 대비 개선·악화, 연도 일반화, 통계적 유의성은 주장할 수 없다.

## 18. 남은 제약과 재개 조건

재개에는 다음이 모두 필요하다.

1. 시설×연도별 공식 남·북구 service fraction 또는 이를 계산할 공식 처리구역·처리인구·하수발생량.
2. 시설 신설·통폐합·관로변경·공동처리·역외유입 crosswalk.
3. 유입·방류 단위와 2015·2016 discharge semantics의 공식 정의.
4. 2024 discovery와 분리된 동일 정의 구×F37 매출 actual 최소 1개.
5. 실제 수치를 열기 전에 새로 동결·해시한 mapping/validation preregistration.

독립 actual이 하나만 생기면 판정 상한은 제한후보이고, 운영 채택 검토에는 최소 2개 독립 평가단위와 모든 안전 gate가 필요하다.

## 19. 생성 파일과 재실행 명령

생성 파일은 `predictions.csv`, `metrics.csv`, `decision.json`, 이 보고서와 Phase286 validation run/verify 스크립트다.

```bash
.venv/bin/python scripts/run_phase286_pohang_f37_independent_validation.py
.venv/bin/python scripts/verify_phase286_pohang_f37_independent_validation.py
```
