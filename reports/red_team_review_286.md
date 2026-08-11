# Phase286 F37 최종 red-team 검토

- 검토일: 2026-08-11
- 검토 대상: Phase286 F37 독립검증 보고서, validation runner/verifier, `predictions.csv`, `metrics.csv`, `decision.json`, ingestion manifest와 mapping audit, 위원회 결정·사전등록·사전등록 red-team
- 최종 verdict: **blocked_by_missing_evidence**

## 1. 판정

Phase286은 F37 후보의 성능평가를 완료한 실험이 아니다. 공식 시설별 남구·북구 service fraction이 14개 시설 모두 비어 있고, 2024 discovery와 분리된 동일 정의 F37 매출 actual이 0개이므로 후보값과 정확도는 정의되지 않는다. 따라서 채택, 제한후보, 성능기각 중 어느 쪽도 증거가 없다.

반면 **현재 감사 범위에서 `data_unavailable`로 fail-closed 종료했다는 증거는 충분하다.** `predictions.csv`는 header-only 0행, `metrics.csv`는 숫자값이 없는 `not_estimable` 상태행 1개이고, `decision.json`은 mapping FAIL, holdout 0, 후보계산 false, 수치 metric 0, 소재지 shortcut false, final cube false를 함께 봉인한다. 원본 verifier와 격리 복제본의 runner/verifier도 모두 같은 종료상태로 PASS했다.

이 PASS는 후보 정확도나 매핑 성공이 아니라 **데이터부재 종료 계약의 재현 성공**만 뜻한다. 최종 판정 `blocked_by_missing_evidence`는 이 제한을 표현한다.

## 2. 직접 확인한 산출물

| 항목 | 확인 결과 | red-team 해석 |
| --- | --- | --- |
| `predictions.csv` | 데이터행 0 | 후보·actual·baseline·비교값을 만들지 않음 |
| `metrics.csv` | 상태행 1, `numeric_value` 공란, 평가행 0, holdout 0 | 정확도는 `not_estimable`; 0점이나 개선 없음으로 대체하지 않음 |
| `decision.json` | `data_unavailable_for_candidate_mapping`; 보조판정 `data_unavailable_for_independent_validation` | 성능판정이 아닌 missing-evidence 판정 |
| 후보 상태 | P1·P2 이름만 보존, `candidate_share_computed=false`, 결과 0개 | 사전 후보명 존재를 후보 가용성으로 오인하지 않음 |
| mapping audit | 14/14 `mapping_gate=FAIL`, south/north fraction 공란 | 시설 소재지로 공란을 메우지 않음 |
| 독립 actual | `holdout_ids=[]`, `independent_holdout_count=0` | 2015~2024 activity를 매출 holdout으로 세지 않음 |
| cube | `wired_to_final_cube=false` | 후보가 운영 산출물로 승격되지 않음 |
| 보호 산출물 | Phase45·277·282 지정 hash가 pre/post/current 동일 | 지정된 운영경로가 validation 실행으로 바뀌지 않음 |

원본 verifier 재실행 결과는 다음과 같았다.

```text
phase286 F37 independent-validation verification: PASS status=not_estimable mapping=FAIL holdouts=0 prediction_rows=0 numeric_metrics=0 location_shortcut=false guarded_hashes=unchanged final_cube=false
```

워크스페이스의 실행시각 metadata를 덮어쓰지 않도록 필요한 입력과 보호 산출물을 `/tmp` 격리 트리에 복제해 runner와 verifier도 연속 재실행했다.

```text
phase286 F37 independent validation: NOT_ESTIMABLE mapping=FAIL holdouts=0 prediction_rows=0 numeric_metrics=0 location_shortcut=false final_cube=false
phase286 F37 independent-validation verification: PASS status=not_estimable mapping=FAIL holdouts=0 prediction_rows=0 numeric_metrics=0 location_shortcut=false guarded_hashes=unchanged final_cube=false
```

## 3. Goal 13의 10개 질문

### 1. Holdout을 보기 전에 도시·변수·window·가중치가 동결됐는가?

**독립 성능실험 기준으로는 아니오.** 포항 2024 F37 actual, Phase279 예측, 오차는 사전등록 전에 이미 노출됐다. 사전등록은 그 뒤 도시=포항, 업종=F37, P1 유입·P2 방류 후보, 공식 service fraction만 허용한다는 규칙을 동결했지만 이는 discovery 이후의 감사 규칙이다. 독립 holdout 자체가 0이므로 confirmatory freeze의 효력은 없다. 다만 fail-closed 종료 규칙은 결과 산출 전에 동결됐고 이번 실행은 그 규칙만 따랐다.

### 2. 현재 snapshot을 과거 vintage로 소급사용했는가?

**성능 계산에는 사용하지 않았으므로 소급 성능누수는 발생하지 않았다.** 2015~2024 파일은 각각 reference date와 portal registration date를 기록하지만 실제 retrieval은 모두 2026-08-11이다. 별도의 revision date·당시 공개파일 snapshot 계보가 없으므로 이를 과거 예측시점에 이용 가능했던 frozen vintage라고 부를 수 없다. 보고서는 current public file을 historical forecast snapshot으로 표현하지 않으며, runner는 activity 값을 읽지 않는다. 재개 시에는 reference/release/revision/retrieval을 분리한 snapshot 증거가 필요하다.

### 3. actual 정의와 후보의 공간·산업·시점 단위가 일치하는가?

**아니오. 이것이 계산 중단의 핵심 이유다.** outcome은 구×F37 사업체소재지 매출비중이고, 원자료는 시설×연도 하수 유입·방류 activity다. activity는 F37 매출 actual이 아니라 proxy이며, 발생 서비스권역 fraction도 없고 2024 외 동일 정의 매출 actual도 없다. 2015·2016은 명시적 방류량 대신 처리량만 있고, 대부분 연도의 유량 단위도 raw header에 명시되지 않는다. 단위 불일치가 해소되지 않아 P1/P2를 계산하지 않은 것은 타당하다.

### 4. 업체 소재지를 수행지로 오인했는가?

**아니오.** 이 사례의 위험은 처리시설 소재지를 하수 발생 서비스권역으로 오인하는 것이다. mapping 14행 모두 `facility_location_only_not_service_area=true`, fraction 공란, shortcut false, 후보계산 false다. 소재지·운영주체 주소·시설명·방류수역 어느 것도 남·북구 service fraction 대체로 쓰이지 않았다.

### 5. 좋은 셀만 사후 선택했는가?

**아니오. 선택할 결과 셀 자체를 만들지 않았다.** prediction 0행, holdout 0개, 후보 순위와 bootstrap이 없다. 2024 actual은 이미 알려졌기 때문에 향후 같은 셀에서 P1/P2·가중치·연도를 고르는 행위는 사후선택이지만, 이번 실행에는 그 선택이 없다.

### 6. 후보 개수와 탐색 budget이 과도한가?

**현재 실행에서는 아니다.** 사전등록 후보는 P1 primary와 P2 sensitivity 두 개뿐이고 blend·용량·수질·에너지·위탁비용 fallback은 금지됐다. 두 후보 모두 미계산이므로 실제 탐색 횟수는 0이다. 단, 2024 actual이 이미 노출된 상태에서 이후 service fraction이나 후보군을 늘리면 모든 새 선택은 discovery로만 취급해야 한다.

### 7. proxy 방향 일치를 GVA·매출 정확도로 표현했는가?

**아니오.** 공식 하수시설 자료는 activity actual이지만 F37 매출에는 proxy라고 보고서·manifest가 구분한다. 후보 방향, 매출 AE, 개선폭, GVA 정확도, 일반화 주장을 생성하지 않았다. F42 등 다른 업종에도 적용하지 않았다.

### 8. 총량보존을 정확도 향상으로 표현했는가?

**아니오.** Phase283 회계감사와 Phase45·277·282 hash 불변은 운영산출물을 훼손하지 않았다는 무결성 증거일 뿐이다. 보고서는 총량정합성을 후보 정확도 근거로 쓰지 않는다고 명시하며, 수치 metric도 0개다. 회계 PASS를 성능 PASS로 바꾸어 읽어서는 안 된다.

### 9. 결측·비밀보호·경계변경이 결과를 뒤집을 수 있는가?

**후보 성능은 완전히 뒤집힐 수 있다.** service fraction은 14/14 시설에서 결측이고, 공동처리·역외유입·관로변경·신설·통폐합의 시설×연도 crosswalk와 공식 구별 발생가중치가 없다. 독립 구×F37 매출 actual도 공개·로컬 감사 범위에서 0개다. 비밀보호가 actual 부재의 원인인지는 현재 증거로 확정할 수 없고, 행정경계보다 중요한 처리구역·관로 경계의 시점변경도 미확인이다. 따라서 결측을 임의값으로 메우면 결과 방향까지 바뀔 수 있다. 다만 이 불확실성은 현재의 `not_estimable` 판정을 약화시키는 것이 아니라 그 판정의 이유다.

### 10. 최종 큐브 연결 근거가 실제로 충분한가?

**아니오. 연결할 근거는 전혀 없다.** 현재 증거는 반대로 미연결을 확인하기에는 충분하다. 후보 prediction 0행, metric 숫자 0개, mapping FAIL, holdout 0이고 `wired_to_final_cube=false`이며 지정된 Phase45·277·282 산출물 hash가 실행 전후 동일하다. 이 상태에서 registry·release·cube 연결은 금지된다. guarded 목록 밖의 모든 downstream을 포괄적으로 부존재 증명한 것은 아니므로, 현재 결론은 “지정 운영경로 미변경”으로 한정한다.

## 4. 누수 공격 결과

### Target leakage

2024 F37 actual은 사전등록 전에 이미 공개된 discovery다. 새 predictions·metrics·decision·최종보고서에는 알려진 actual·baseline·AE 숫자가 들어가지 않았고 verifier가 세 숫자의 부재를 검사한다. 후보나 metric이 없으므로 target이 성능결정에 유입되지는 않았다.

다만 최종보고서의 “이번 runner가 2024 actual을 읽지 않았다”는 문장은 문자 그대로는 과장이다. runner는 승인 토큰을 확인하려고 `red_team_prereg_review_286.md` 전체 텍스트를 읽고, 그 파일에는 2024 actual·baseline·AE가 적혀 있다. runner가 숫자를 파싱하거나 분기·출력에 사용하지는 않아 결과누수는 아니지만, 더 정확한 표현은 **“성능 입력으로 파싱·사용하지 않았다”**이다. 재실행 코드는 red-team 파일 전체를 읽는 대신 동결 hash와 별도 machine-readable 승인상태만 확인하는 편이 안전하다.

### Source·proxy leakage

10개 activity 연도와 124 facility-year를 10개 매출 holdout 또는 124개 성능표본으로 세지 않았다. 유입·방류량은 source audit로만 보존되고 validation runner는 normalized activity 파일명을 참조하지 않는다. actual/proxy 혼동은 출력에서 차단됐다.

### Revision leakage

각 파일의 기준연도·등록일·회수일은 분리돼 있으나 과거 revision snapshot은 없다. 2026년에 회수한 current attachment를 당시 예측시점 파일로 소급할 수 없다. 이번에는 성능 계산이 없어 revision leakage가 수치에 영향을 주지 않았지만, 향후 backtest 입력으로 쓰려면 당시 배포 hash 또는 revision 이력이 필요하다.

### Comparison leakage

독립 비교도시·비교연도 actual이 0이고 비교선택도 수행하지 않았다. P1/P2 중 2024에 유리한 후보, 연도, service mapping을 고르지 않았다. 향후 새 actual이나 mapping이 생겨도 2024를 본 뒤 만든 사양은 독립 확인용이 될 수 없다.

## 5. 매핑·결측·경계 및 증거 한계

1. mapping audit는 14개 시설 전부 fraction 공란과 FAIL을 일관되게 기록한다.
2. 공식 포항시 시설 페이지와 기본계획 관련 공고 URL은 있으나, 해당 페이지 snapshot/hash와 재현 가능한 전체 검색로그는 mapping audit에 없다.
3. 따라서 증거가 지지하는 문장은 “감사한 공식 공개·로컬 경로에서 service fraction을 확보하지 못했다”까지다. “공식 자료가 어느 기관에도 존재하지 않는다”는 주장은 금지한다.
4. 시설별 처리인구가 있더라도 남·북구 기여분, 공동처리, 역외유입, 관로경계의 연도별 변화가 없으면 service fraction이 되지 않는다.
5. 2015·2016 discharge semantics와 대부분 연도의 유량 단위가 미확정이므로, mapping이 생겨도 즉시 P2·연도비교를 시작할 수 없다.

## 6. 회계와 정확도, final cube

보호 hash의 pre/post/current 동일성과 총량 회계 불변은 “이번 audit-only 실행이 기존 운영산출물을 바꾸지 않았다”는 증거다. 이는 F37 후보가 정확하거나 기존 baseline보다 낫다는 증거가 아니다. 현재 보고서와 verifier는 둘을 구분하고 있어 회계=정확도 오인은 발생하지 않았다.

final cube 연결은 계속 금지한다. `decision.json`의 false 플래그만이 아니라 candidate output 0, numeric metric 0, mapping FAIL, holdout 0이 함께 확인되므로 연결의 실질 근거가 없다. 향후 연결은 별도 사전등록·독립 actual·mapping PASS·성능 gate·별도 red-team 없이는 허용할 수 없다.

## 7. 즉시 veto 조건

다음 중 하나라도 발생하면 Phase286 산출물의 fail-closed 적합성도 무효다.

- 2024 discovery actual·baseline·AE를 validation metric이나 holdout 결과로 기록
- 2015~2024 activity 연도 또는 124 facility-year를 매출 성능표본으로 계산
- 공식 service fraction 없이 P1·P2·blend·용량·인구·면적 기반 share를 계산
- 시설 소재지·시설명·운영주체 주소·방류수역으로 service fraction을 대체
- `predictions.csv`에 후보·actual·baseline 숫자행을 추가하거나 `metrics.csv`에 수치 성능값을 추가
- P1/P2·연도·window·mapping 중 2024 actual에 유리한 사양을 사후 선택
- proxy 방향성이나 총량보존·회계 PASS를 매출/GVA 정확도 향상으로 표현
- 현재 공개파일을 당시 예측시점의 unrevised historical snapshot으로 표현
- mapping FAIL 또는 holdout 0을 유지하면서 성능 채택·제한후보·성능기각 결론을 부여
- Phase45·277·282 registry·release·final cube를 수정하거나 `wired_to_final_cube=true`로 변경

## 8. 판정의 비가역성 및 재개 조건

Main agent는 이 red-team 판정을 성능 채택, 제한후보, 성능기각 또는 cube 연결로 override할 수 없다. 문구 변경, 회계 PASS, 해시 일치, proxy 10개년 존재만으로도 override할 수 없다. 다른 결론이 필요하면 아래 증거를 새로 확보하고, 실제 수치를 열기 전에 새 phase와 새 사전등록으로 독립검증을 시작해야 한다.

1. 시설×연도별 공식 남·북구 service fraction 또는 공식 처리구역·처리인구·하수발생량으로 이를 계산할 고정 규칙과 source hash
2. 공동처리·역외유입·관로변경·시설 신설·통폐합을 반영한 time-varying crosswalk
3. 유입·방류 단위와 2015·2016 처리량/discharge 정의
4. 2024 discovery와 분리된 동일 공간·산업·시점 정의의 F37 구별 매출 actual
5. target을 보기 전에 동결한 후보·window·가중치·경계·결측 처리와 탐색 budget

현재 허용되는 최종 주장은 하나다. **Phase286은 후보 성능을 평가하지 않았으며, 감사한 증거 범위에서 mapping과 독립 actual이 없어 `data_unavailable`로 안전하게 종료됐다.**
