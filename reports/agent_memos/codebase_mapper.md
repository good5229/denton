# 결론

F41 독립검증은 기존 최종 큐브 코드를 수정하지 않고 별도 evaluation phase로 구현할 수 있다. 현 저장소에서 시간순 다음 번호는 **Phase286**이다. Phase271이 비어 있지만 Phase272~285가 이미 권위 계보로 사용되므로 과거 공백을 재사용하지 말고, “현재 최대 번호 285보다 큰 최소 미사용 번호”인 286을 사전등록 직전에 다시 확인해 예약하는 것이 안전하다.

권위 기준선은 `scripts/run_phase279_pohang_gu_sales_full_nested_cv.py`의 `predict()`와 48개 사양을 사용하는 outer/inner leave-industry-out loop다. 그러나 이 로직은 `main()` 안에 인라인돼 있어 비교도시 재사용 API가 없다. 최소 변경안은 Phase279 산출물을 수정하지 않은 채, 순수 helper로 spec 목록·단일 outer 예측을 추출하고 기존 포항 70개 산업 결과가 bit-for-bit 또는 엄격한 tolerance로 동일함을 golden regression test로 보장하는 것이다.

최종 큐브 연결과 구 매출 검증은 이미 분리돼 있다. `run_partial_statistics_phase45_gva.py`는 Phase278 예측비중만 `build_cube()`에 전달하고, Phase279는 `final_diagnostics()` 및 status의 검증 수치에만 읽는다. Phase277에서도 Phase279는 `validation_adopted`, `wired_to_final_cube=N`이다. 따라서 Phase286은 normalized source, mapping audit, predictions, metrics, decision만 생성하고 Phase45·Phase277·Phase282를 호출하거나 수정하지 않아야 한다. F41이 채택되더라도 우선 `gu_validation` route로만 등록해야 하며, 이를 EMD 공간배분이나 최종 큐브에 반영하는 일은 별도 방법론·회계실험이다.

# 확인한 증거

## Phase278 실행경로

- 실행: `.venv/bin/python scripts/run_phase278_pohang_spatial_full_nested_cv.py`
- 입력: `data/processed/partial_stats_phase43_pohang_spatial_cv_detail.csv` 한 파일.
- split: 각 `outer division`을 제외하고 남은 73개 산업을 training으로 둔다. 각 inner 산업에서도 outer와 inner를 모두 제외한 centroid를 만들고, centroid/special/population 3개 비중의 0.05 격자 231개를 내부평가한다 (`scripts/run_phase278_pohang_spatial_full_nested_cv.py:66-96`).
- metric: inner 산업별 29개 EMD share absolute error 평균을 산업 간 동일가중 평균한다. 최종 `phase278_abs_error_pp`는 EMD별 `100*abs(pred-actual)`이고 전체 MAE는 모든 74×29 셀의 단순평균이다.
- 산출물: `phase278_spatial_cv_detail.csv`, `phase278_weight_selection.csv`, `phase278_division_comparison.csv`, `phase278_section_comparison.csv`, `execution_manifest.json`.
- manifest: 성능·격자·채택 결과는 있으나 입력 path/hash, 코드 hash, output hash/schema는 없다.
- cube 연결: `run_partial_statistics_phase45_gva.py:92-119`의 `validated_spatial_shares()`가 `phase278_spatial_cv_detail.csv`의 `phase278_predicted_share`를 읽어 2021-01~2023-12로 복제하고, `main():149-150`에서 `build_cube(controls, shares, space)`에 직접 전달한다. Phase278은 실제 cube input이다.

## Phase279 실행경로와 정확한 baseline 재현 답변

- 실행: `.venv/bin/python scripts/run_phase279_pohang_gu_sales_full_nested_cv.py`
- 입력: `data/processed/partial_stats_phase43_pohang_gu_sales_cv_detail.csv`; 현재 2024 포항 남구 share 기준 70개 산업 행이다.
- 예측함수: `predict(spec, train, target)` (`scripts/run_phase279_pohang_gu_sales_full_nested_cv.py:31-44`). `share_blend` 또는 logit ridge를 계산한다.
- 후보목록: `main():63-65`의 share blend alpha 21개와 3개 logit family×ridge 9개, 총 48개다.
- split/선택: `main():69-95`. outer target 산업을 제외하고, 남은 산업에서 다시 inner leave-one-industry-out하여 평균 absolute share error가 최소인 spec을 고른 뒤 outer target을 한 번 예측한다.
- metric: 남구 sales share absolute error(%p). 현재 권위 결과는 전체 70개 산업 MAE 8.8019455368%p, F41 예측 share 0.356927 대 actual 0.129805, 오차 22.712204%p다.
- 산출물: `phase279_gu_sales_cv_detail.csv`, `phase279_inner_model_screen.csv`, `execution_manifest.json`.
- manifest: baseline과 MAE·채택 결과는 있으나 입력·코드·출력 hash와 split identity가 없다.
- exact reproduction 경로: 먼저 기존 스크립트를 그대로 실행하고 manifest의 `phase279_full_nested_mae_pp==8.801945536796046`, 70행, target별 고유성, F41 수치를 golden 값으로 검증해야 한다. 비교도시용 helper를 만든 뒤 같은 입력으로 이 결과와 일치해야 한다.
- cube 연결: `run_partial_statistics_phase45_gva.py:137-140`은 Phase279를 `final_diagnostics()`에만 병합하고 `:153-158`은 manifest 수치를 status에 기록한다. `build_cube()`에는 Phase279 값이 전달되지 않는다. 즉 Phase279는 validation axis이며 final cube allocator가 아니다.

## Phase285 실행경로

- 실행/검증: `run_phase285_pohang_historical_backtest_source_and_family_gate.py`, `verify_phase285_pohang_historical_backtest_source_and_family_gate.py`.
- 주요 함수: `spatial_family_gate()`, `gu_direct_proxy_gate()`, `construction_gu_diagnostic()`, `historical_evidence()`, `actual_panel_audit()`.
- split: 공간·구 직접proxy 경로는 target 산업을 제외하지만, `construction_gu_diagnostic():275-320`은 split이 없는 2024 retrospective screen이다. 날짜 3개×window 3개×metric 2개×F41/F42로 36행을 만든다.
- manifest: Phase43 공간입력과 Phase279 상세 두 파일만 hash한다. 실제 construction 입력 `partial_stats_phase52_building_permit_events_goyang_pohang.csv`, 제조업 registry 입력, EMD/구 actual, 코드와 outputs는 hash하지 않는다.
- verifier: 행수·share 합·미채택 판정은 확인하지만 input hash 재계산, holdout 분리, release cutoff, 주소→구, output 결정성을 확인하지 않는다.
- cube/registry 연결: Phase285 스크립트는 Phase45, Phase277, Phase282를 수정하거나 읽어 연결하지 않는다. 산출물은 evaluation-only이며 최종 결정도 `keep_phase278_and_phase279`다.

## candidate registry와 release 경계

- `scripts/run_phase277_pohang_operational_candidate_registry.py:38-149`는 registry 행을 코드에 하드코딩한다. Phase278은 `wired_to_final_cube=Y`, Phase279는 `validation_adopted/N`, 제한후보는 모두 `N`이다.
- `:151-159`는 제한후보 미연결과 Phase45에 Phase273/275 문자열이 없음을 assert한다. 새 F41 route는 아직 없다.
- `scripts/run_phase282_pohang_operational_release_bundle.py`는 최종 cube, Phase277 registry, shadow, 회계감사를 해시하고 replay 명령을 하드코딩한다. Phase286 evaluation은 판정 전 이 release bundle에 넣지 않는 것이 격리를 유지한다.
- `scripts/run_phase283_pohang_multiresolution_accounting_audit.py`는 Phase45 base/multiresolution cube만 독립 재집계한다. Phase286이 evaluation-only이면 Phase283 결과가 변하지 않아야 한다.

## phase 번호와 Git 상태

- 파일명 검색 기준 최대 사용 번호는 Phase285이고 Phase286·287은 없다. Phase284는 실제 script와 processed manifest가 존재한다. 다음 시간순 번호는 Phase286이다.
- 감사시점 branch는 `main`, HEAD는 `c49329b4ac904f1c182aa911654bebbcc2782d3a`이며 `.git/index.lock`은 없다.
- staged 11개는 전국 Phase267/268 및 그 감사·문서 파일이다: `nationwide/*` 8개, `reports/partial_statistics_estimation_phase257_pps_api_smoke.md`, `reports/partial_statistics_estimation_phase267_mof_port_cargo_nationwide.md`, `reports/partial_statistics_estimation_phase268_port_cargo_transport_gate.md`. 손대거나 unstage/commit하면 안 된다.
- unstaged tracked 포항 관련 파일은 Phase45 보고서·실행기와 포스터 생성/검증 파일 6개다.
- untracked에는 포항 Phase269~285 보고서·스크립트·검증기, `reports/agent_memos/`, `reports/pohang_*`, `docs/dev-wiki/`가 섞여 있다. 특히 Phase278/279/285 자체가 현재 HEAD에 없는 untracked 파일이므로 Phase286만 단독 commit하면 재현 의존성이 Git에 남지 않는다.

# 실험을 계속할 조건

1. **Phase286 예약 재확인**: council 결정 직전 `rg --files | rg phase286`을 다시 확인하고 하나의 write-agent만 Phase286 경로를 소유한다.
2. **baseline helper 회귀고정**: `predict()`와 nested selection을 재사용 가능한 순수함수로 만들거나 Phase286에 최소 복제하되, 현재 Phase279 70행 전체 prediction·family·hyperparameter와 MAE가 tolerance 내 동일한 test를 먼저 통과한다. baseline 정의를 바꾸는 refactor를 실험 개선으로 섞지 않는다.
3. **evaluation-only 파일경계**: 권장 경로는 `scripts/run_phase286_pohang_f41_data_ingestion.py`, `verify_..._data_ingestion.py`, `run_..._independent_validation.py`, `verify_..._independent_validation.py`, `data/processed/phase286_pohang_f41_independent_validation/`, 별도 report/preregistration이다. Phase45·Phase277·Phase282는 판정 전 수정하지 않는다.
4. **source registry schema**: Goal의 `data/research/pohang_source_registry.csv` 열을 그대로 사용한다: `source_id,candidate_lane,agency,dataset_name,url,source_type,actual_or_proxy,reference_period,available_years,spatial_grain,industry_grain,time_grain,release_date,release_lag,revision_or_vintage,location_basis,join_keys,ksic_mapping,coverage,missingness,access_method,credential_required,license,retrieved_at,local_path,sha256,verified_status,limitations,recommended_use`. actual과 proxy를 같은 열 값으로 섞지 않는다.
5. **manifest schema**: 기존 Phase278/279의 성능 manifest보다 Goal 10.2의 provenance schema를 상위계약으로 삼는다. 최소 `phase,created_at,git_head,preregistration_path+sha256,source_url,agency,retrieved_at,reference_period,release_date,revision_date,vintage_status,license,spatial_grain,industry_grain,known_limitations`와 모든 input/output의 `path,sha256,row_count,columns`, discovery/holdout identity, parameters, metric definitions, decision, `wired_to_final_cube:false`를 기록한다. 중앙 schema 구현은 현재 확인되지 않았으므로 verifier가 required keys와 hash를 강제해야 한다.
6. **registry 승격 분리**: 결과가 limited/rejected이면 Phase286 `decision.json`에만 먼저 남긴다. council/red-team 판정 후에만 Phase277에 F41 행을 추가한다. 채택돼도 현재 구조에서는 `axis=gu_validation`, `wired_to_final_cube=N`이다. cube 반영은 별도 phase·별도 commit이어야 한다.
7. **Git 의존성 정리**: Phase286 commit 전에 Phase278/279/285와 Phase45 변경을 포함한 포항 기준선 파일이 커밋돼 있거나, 최소한 동일 scoped commit에 명시적으로 포함돼야 한다. 전국 staged 목록의 전후 diff가 byte-for-byte 동일해야 한다.

# 즉시 중단할 조건

- Phase286 또는 동일 이름 경로가 다른 write-agent에 의해 생성됐으면 번호·파일 소유권을 재조정할 때까지 쓰기를 중단한다.
- Phase279 helper 회귀에서 현재 70개 예측, F41 값 또는 전체 MAE가 달라지면 독립실험 전에 baseline refactor 원인을 분리한다.
- Phase286 실행기가 `run_partial_statistics_phase45_gva.py`를 import/호출하거나 final parquet/status를 쓰면 evaluation 격리가 깨지므로 중단한다.
- `decision.json`이 red-team 전 `wired_to_final_cube=true`이거나 Phase277/Phase282를 자동갱신하면 중단한다.
- construction actual/proxy/preregistration/mapping 중 하나라도 manifest hash에서 빠지거나, holdout split·release cutoff 검증이 없으면 결과 판정을 중단한다.
- staged 전국 11개 중 하나가 수정·unstage되거나 포항 commit 대상에 포함되면 Git 단계를 중단한다.
- `.git/index.lock`이 생기면 활성 Git 프로세스를 확인하고, 확인 없이 삭제하거나 commit을 재시도하지 않는다.

# 가장 큰 누수 위험

코드상 가장 큰 위험은 **검증산출물과 운영 연결을 한 실행기에 함께 넣는 것**이다. Phase45는 Phase278을 실제 cube input으로 사용하지만 Phase279는 diagnostics일 뿐이다. F41 후보가 Phase279보다 좋아 보인다는 이유로 Phase45의 `validated_spatial_shares()` 또는 EMD share를 직접 교체하면, 구 매출 validation 신호를 서로 다른 2023 EMD 고용구조·2021~2023 GVA cube에 암묵적으로 주입하는 새 모델이 된다. 이는 현재 독립검증 범위를 벗어나며 별도 nested validation과 회계설계가 필요하다.

두 번째 위험은 Phase285처럼 여러 실제 입력 중 일부만 manifest에 hash해 “재현 가능”으로 오판하는 것이다. 세 번째는 Phase279의 target-industry-out을 비교도시 코드에 복제하면서 holdout 도시 다른 산업 actual 사용 여부를 manifest에 남기지 않아 strict external과 pseudo-holdout을 같은 결과로 저장하는 것이다.

# 다른 agent에게 묻고 싶은 질문

- `official_data_scout`: source registry의 `local_path/sha256/release_date/revision_or_vintage/location_basis`를 실제 파일 단위로 채울 수 있는가? HTML 존재만 확인된 source는 어느 것인가?
- `comparison_city_scout`: holdout 도시에서 Phase279 baseline을 discovery 도시로 완전 동결할지, holdout의 non-F41 산업으로 재학습할지 어느 평가 lane을 1차로 사전등록해야 하는가?
- `data_mapping_engineer`: 동일 허가의 변경·취소·중복을 보존하는 stable source key와 주소→구 mapping version을 제공할 수 있는가?
- `experiment_worker`: Phase279 helper를 공통 모듈로 추출할 경우 기존 Phase279를 재실행해 전체 상세 CSV가 동일함을 보장할 수 있는가?
- `reproducibility_git_guard`: 이미 staged된 전국 11개를 보존하면서 untracked 포항 기준선과 Phase286을 어떤 commit 경계로 나눌지 승인할 수 있는가?

# 추천 다음 행동 3개

1. **Phase286 skeleton과 preregistration만 예약한다.** write-agent 한 명이 evaluation-only 디렉터리·run/verify 경로와 풍부한 manifest contract를 만들고, Phase45/277/282에는 손대지 않는다.
2. **Phase279 golden regression을 먼저 추가한다.** 현재 70개 prediction과 MAE 8.8019455368%p를 고정한 뒤 같은 helper로 discovery/holdout 도시 baseline을 계산한다. strict external과 target-industry pseudo-holdout은 출력 열·decision에서 명시적으로 분리한다.
3. **필수 테스트를 gate로 묶는다.** unit: hash, release cutoff, discovery/holdout disjoint, 주소→구·중복·취소·F41/F42 mapping, 2구 share 합·AE 산식, gate 판정. integration: source/manifest schema, 동일 seed·동일 output hash, Phase279 golden regression, Phase45/Phase277/Phase282 미변경 및 final cube pre/post SHA 동일, Phase283 27조합 회계 PASS. 그 후에만 scoped Git 후보목록을 만든다.

# 불확실성

- 현재 Phase278/279/285와 다수 포항 파일이 untracked이므로, 어느 선행 변경이 최종 commit 대상으로 승인됐는지는 **unknown**이다. root agent와 Git guard가 commit dependency를 확정해야 한다.
- 비교도시용 Phase279가 “동일 모집단”을 어떤 방식으로 재현할지, 즉 discovery-frozen 계수인지 holdout non-F41 재학습인지 사전등록 결정이 아직 **unknown**이다.
- 중앙 공용 manifest JSON Schema 또는 source registry verifier는 검색에서 확인되지 않았다. 다른 경로에 존재할 가능성은 있으나 현재 권위 Phase278/279/285에서는 사용하지 않는다.
- F41 validation이 채택된 뒤 최종 cube에 실제로 반영해야 하는지, 아니면 계속 진단축으로만 둘지는 Goal 문구와 현재 아키텍처 사이에 차이가 있다. 현재 코드 근거로는 validation-only가 안전하며 cube 연결 방식은 **미정**이다.
- Phase286 번호는 감사시점의 파일상태 기준이다. 병렬 작업 중 번호가 선점될 수 있으므로 실제 생성 직전 재검사가 필요하다.
