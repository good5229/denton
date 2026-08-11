# Cross-review

검토 쌍은 I `compositional_data_specialist`와 G `proxy_triangulation_validation_methodologist`다. 두 메모는 target actual 없이 구조·계보·파이프라인만 검증한다는 계약에는 일치하지만, zero replacement, tie 처리, permutation 단위에서 구현 전에 해소해야 할 차이가 있다. 이 검토는 수치 결과나 정확도 판정이 아니라 분석 계약의 정합성 검토다.

## 사실과 추론이 섞인 부분

- 남구·북구 share는 합이 1인 2-part composition이고 자유도는 1이라는 I의 판정은 산술적 사실이다. 분석행 하나에서 남구와 북구를 독립 관측 두 개로 세거나 양쪽 gap을 별도 evidence로 세면 안 된다.
- interior composition에서 `z=log(s_nam/s_buk)`, `ilr=z/sqrt(2)`, 두 composition 간 Aitchison distance가 `abs(z_a-z_b)/sqrt(2)`라는 I의 식은 G의 검증 metric과 정합한다. 다만 이 값은 source 구조 차이이며 target 오차가 아니다.
- G가 `z=log((s+epsilon)/(1-s+epsilon))`를 사전 고정 multiplicative replacement라고 부른 부분은 사실과 방법 선택이 섞였다. 이 식은 share 양쪽에 상수를 더하는 표현이고 source의 측정단위와 연결되지 않는다. zero 원인과 최소 보고단위가 확인되지 않은 현재 상태에서 finite log-ratio를 만드는 것은 정당화되지 않는다.
- G가 V3 방향 일치에서 양쪽 변화가 모두 0인 경우를 agreement로 세는 규칙은 I의 non-tie 전이만 분모로 쓰는 규칙과 충돌한다. 공동 정지는 변화방향 수렴의 양의 증거가 아니므로 joint tie와 one-sided tie를 별도 집계하고 모두 primary agreement 분모에서 제외하는 I 규칙이 더 보수적이다.
- G가 BuildingHUB 법정동 trajectory permutation을 현재 실행 가능하다고 한 것은 코드 경로의 가능성과 evidence 적격성을 섞었다. 현행 코드가 label을 재배정할 수 있어도 historical boundary, exchangeability strata, stable project lineage와 독립 criterion이 없으면 공간귀속의 우위를 입증하는 검증으로 승격할 수 없다.
- 허가·실착공·사용승인 series의 일치는 같은 raw family·면적·공간코드·revision 과정을 공유한 `within_source_method_convergence`다. 이를 독립 proxy 수렴으로 세지 않는다는 두 메모의 공통 판정은 유지해야 한다.

## 누락된 공식자료

- source별 최소 보고단위, 검출한계, 반올림·suppression 규칙, zero reason code가 없다. 따라서 `sampling_or_rounded` zero임을 공식 metadata로 확인하거나 활동량 단위의 `q_m`을 정할 수 없다.
- 변경·취소를 관통하는 stable project/permit lineage ID와 version/effective date가 없다. 관측 PK의 값 유일성은 project 계보의 유일성이나 revision 완전성을 뜻하지 않는다.
- 2015~2024 법정동·일반구 경계의 효력기간과 historical geometry가 없다. current code/crosswalk를 모든 과거연도의 truth로 취급할 수 없다.
- 독립 공사 수행지 계약·기성 source, F41/F42 공식 구분 series, 비건설 control, proxy 관측 전에 동결한 공식 event registry 및 독립 상위축 criterion이 없다. 이 상태에서는 V3 cross-source, V4 산업 control, V5, V6, V8을 evidence PASS로 만들 수 없다.
- 각 raw numerator의 현실 coverage, release/revision history와 historical vintage가 없다. API universe 내 수신 완전성과 실제 경제활동 coverage를 분리해야 한다.

## 공간·시점·산업 정의 오류

- permutation에는 두 계층을 동시에 보존해야 한다. 같은 project/permit lineage의 모든 연도·event·파생변수는 절대 분리하지 않고, spatial-label falsification에서는 같은 법정동의 all-period trajectory도 하나의 spatial block으로 이동해야 한다. stable project lineage나 historical legal-dong block을 만들 수 없으면 실제자료 V7은 `NOT_EXECUTABLE`이다.
- 최종 남·북 label 전체 swap은 `abs(z)`와 Aitchison distance를 보존하므로 유효한 spatial falsification이 아니다. raw atomic/block mapping부터 재집계·closure·log-ratio까지 pipeline 전체를 다시 실행해야 한다.
- 2015~2024 연도행은 source family 내부 자기상관과 공통 revision을 공유한다. 개별 연도 shuffle, row bootstrap, 남·북 cell t-test 또는 73,008 raw row를 독립 검증 표본으로 쓰면 pseudo-replication이다.
- BuildingHUB의 허가·착공·사용승인은 수행지의 건축활동이며 F41 사업체 소재지 매출, 토목, F42, 원·하도급 및 당해연도 기성의 산업·공간·시점 정의와 다르다. 용도코드는 계약상대자 KSIC나 비건설 negative control의 대체물이 아니다.
- `crtnDay` 또는 현재 snapshot의 과거 event date를 historical as-of vintage로 해석할 수 없다. t+1 dominance가 없더라도 current snapshot label은 유지돼야 한다.

## 실행 불가능한 제안

- source resolution과 zero 유형이 없는 상태에서 임의 epsilon을 적용한 finite Aitchison distance·rank·direction 비교는 실행하지 않는다. `(0,0)`은 composition `NA`, structural/unknown boundary zero는 share만 보존하고 finite metric에서 제외한다.
- 현재 독립 source family가 하나이므로 V3은 same-family 진단만 가능하고 `independent proxy >= 2` gate를 통과할 수 없다. source-removal도 독립-source robustness로 해석할 수 없다.
- F42·비건설 공식 series가 없어 V4 산업 discriminant PASS를 만들 수 없고, 독립 event·상위축 criterion이 없어 V5·V6·V8을 evidence 검증으로 실행할 수 없다.
- historical geometry, 계약상대자 주소, 시설 서비스권역 도형이 없어 boundary perturbation, 수행지-계약상대자 swap, 시설주소 shortcut 대비를 정상 spatial validation으로 실행할 수 없다.
- 유효 composition이 5개 미만이거나 같은 lineage 파생열뿐이면 rank agreement를 산출하지 않는다. 두 구 행을 늘려 최소 표본수를 충족한 것처럼 보이게 할 수 없다.
- 가능한 고유 restricted permutation이 999개 미만이면 전수열거하고, 그 이상일 때만 manifest에 고정한 seed로 9,999회를 실행한다. exchangeability strata를 사전에 만들 수 없으면 횟수와 무관하게 실제자료 판정은 중단한다.

## 과대주장 가능성

- sum-to-one, 남·북의 완전 음의 상관, 시 합계 재구성, Denton 회계합은 closure 또는 additivity 검사이며 construct evidence가 아니다.
- 같은 BuildingHUB raw에서 파생한 event series의 agreement는 common-method agreement다. 독립 source count, cross-source replication 또는 confidence 상향 근거로 세면 안 된다.
- spatial permutation percentile, circular-shift null, event localization은 구조적 diagnostic이다. `p-value`, 통계적 유의성, 독립검증 또는 target 정확도 표현을 붙이지 않는다.
- synthetic recovery는 mapping·lag·cancellation·missingness·composition 코드의 exact test일 뿐 실제 포항 성능이나 coverage 증거가 아니다.
- scenario median·min·max·IQR은 최대 다섯 개의 사전등록 가정에 대한 deterministic envelope다. confidence interval, prediction interval, target coverage probability 또는 best scenario로 부르지 않는다.
- 한쪽 zero를 epsilon으로 유한화한 뒤 agreement가 좋아지는 replacement나 결과를 본 후 lag·cap·source를 선택하는 행위는 evidence inflation이다.

## 수정된 권고안

1. 분석 key를 `sector × year × method_family × scenario`로 고정하고 각 key를 composition 한 행으로만 저장한다. `activity_nam`, `activity_buk`, `total`, `share_nam`, `share_buk`, `log_ratio_nam_buk`, `ilr_nam_buk`, zero provenance를 포함하되 region-long view는 표시 전용으로 둔다.
2. zero 계약은 I안을 채택한다. 양쪽 0은 `NA`, structural/unknown one-sided zero는 boundary flag와 무한 raw log-ratio만 남기고 finite 분석에서 제외한다. 공식 `q_m`이 있는 rounded zero에만 활동량 scale에서 `lambda in {q_m/4,q_m/2,q_m}`를 적용하며 primary는 `q_m/2`다.
3. primary 방향 일치에는 양쪽 non-tie 전이만 사용하고 joint tie·one-sided tie·유효 composition 수·독립 method-family 수를 별도 보고한다. rank는 `z` 한 좌표와 최소 5개의 유효 composition에서만 산출한다.
4. 실제자료 permutation은 stable project lineage를 분리하지 않는 동시에 legal-dong all-period trajectory를 spatial block으로 보존한다. 이 이중 계보 또는 사전 strata를 재현할 수 없으면 V7은 pipeline fixture만 실행하고 evidence는 `NOT_EXECUTABLE`로 둔다.
5. 현 자료에서 확정적으로 실행할 범위는 V1 exact completeness와 V9 hand-calculated synthetic recovery다. V2는 근거문이 붙은 construct audit, V3은 `within_source_method_convergence`, V7은 제한된 pipeline diagnostic으로만 표기하고, V4·V5·V6·V8은 필요한 독립 자료가 없으면 PASS를 만들지 않는다.
6. scenario는 S0~S4 최대 5개로 사전 동결하고 같은 BuildingHUB family의 변형임을 명시한다. 어느 scenario도 target actual, Phase279 결과, placebo 또는 사후 agreement로 선택하지 않는다.
7. 모든 결과에는 `n_compositions`, `n_independent_method_families`, common years, zero 제외 수, permutation unit·seed·valid assignments를 함께 기록한다. closure·same-source agreement·null percentile을 evidence count나 accuracy로 변환하지 않는다.
