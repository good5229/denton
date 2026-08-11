# 역할

Phase288 Round 0 `goal_state_and_lineage_auditor`로서 Phase278·279·285·286·287의 계보, 동결 기준선, Phase287 보호집합과 Git index, 독립 actual 영구 부재 계약, 이전 actual-contact 경로의 폐기 상태를 target 값 비열람 상태에서 독립 감사한다. 이 메모는 다른 Phase288 agent memo를 읽지 않고 작성했으며, 구현·성능평가·큐브 변경을 승인하지 않는다.

감사 시각의 저장소는 `/Users/bellhundred/git-repo/denton`, branch는 `codex/pohang-phase288-no-actual-proxy-evidence`, HEAD는 `08854dd76287310c44e81388860a8d69a549fff3`이다. GitHub Issue와 Phase288 backlog 항목은 확인되지 않았다. 상위 운영계약이 지시한 `docs/index.md`, `docs/rules/workflow.md`, `docs/dev-wiki/contract.md`는 저장소에 없고, 실제 확인 가능한 기록 페이지는 `docs/dev-wiki/log.md`뿐이다. 따라서 이 파일 자체를 변경 기록으로 남기되 누락된 instruction-chain 문서를 존재한다고 가정하지 않는다.

## 현재 사실

1. Phase288 Goal SHA-256은 `1f0c954a417690c9744677c37b144e09e7036b454785ef971d4440c3903086c3`, 상위 `AGENTS.md` SHA-256은 `931d70c2a1962d3e8eb1699961fa7e489aa31e5c356c861ed6ff28a758d8a6b0`이다.
2. target은 `일반구 소재지 × KSIC 중분류 × 연간 매출비중`이고 independent actual은 영구적으로 `0개`다. 공개·제한접근·서면 문의를 통한 제공, confirmatory test, 새 성능 metric, target actual 대용 pseudo-actual, final cube 수치 변경은 모두 금지다.
3. 동결 기준선은 다음과 같다.

| 축 | 동결값 | 허용 역할 |
| --- | ---: | --- |
| 시 산업 중분류 구조 | Phase44/45 MAE `8.4941%p` | 운영 앵커 |
| 읍면동×중분류 공간구조 | Phase278 MAE `2.8744%p` | 운영 공간비중 |
| 남구·북구 중분류 매출구조 | Phase279 MAE `8.8019%p` | `historical_discovery_and_failure_analysis_only` |
| 다해상도 회계 최대오차 | `4.657e-10` 이하 | 회계 무결성 상한, 정확도 증거 아님 |

4. Phase279의 2024 actual은 새 후보의 독립 성능평가, weight/threshold 선택, confirmatory evidence, final-cube 연결 근거로 사용할 수 없다.
5. 계보 판정은 다음과 같다.

| Phase | 동결 판정 | Phase288에서의 의미 |
| --- | --- | --- |
| 278 | `2.8744%p` 공간비중 유지 | 운영 공간축이며 이번 proxy 연구가 수정하지 않음 |
| 279 | `8.8019%p` 구 매출축 유지 | 과거 discovery·실패분석 전용, 새 accuracy 비교 금지 |
| 285 | 대안은 adoption gate 미달; F41 `7.169%p`는 사후 discovery | Phase287 완전 재수집 결과로 성능 증거에서 폐기 |
| 286 | F37 service fraction `14/14 FAIL`; holdout/prediction/numeric metric `0` | 공식 공간귀속 없이는 주소·인구·면적 shortcut 금지 |
| 287 | BuildingHUB `23,276 → 73,008`, `LIMITED_PK_SEMANTICS`, `LIMITED_EFFECTIVE_DATE`; final state `data_quality_fix_only` | performance `NOT_ESTIMABLE / blocked_by_missing_outcome`, final cube 불변 |

6. 현재 Phase287 verifier 재실행 결과는 BuildingHUB `PASS`와 독립검증 `PASS`다. 후자는 `status=NOT_ESTIMABLE`, holdout `0`, prediction `0`, numeric metric `0`, final cube `false`를 확인하는 fail-closed PASS이며 성능 PASS가 아니다.
7. current branch의 index는 기존 전국 Phase267/268 관련 11개만 staged한다. `git diff --cached --binary` SHA-256은 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`이며 Phase287 manifest의 pre/post 값과 같다. Phase288 작업은 이 11개를 stage·unstage·commit하면 안 된다.

## 확인된 증거

### 계보 영수증

| 경로 | SHA-256 |
| --- | --- |
| `reports/partial_statistics_estimation_phase278_pohang_spatial_full_nested_cv.md` | `48e8bcfe04cdc9f0ecded05a6a71a3e88a0e0837c085661cb413c02cecec0b30` |
| `data/processed/phase278_pohang_spatial_full_nested_cv/execution_manifest.json` | `77df4a8c3a14a2e835e3bb8077c638a40dc8d797d8e75b97fc1824926973d242` |
| `reports/partial_statistics_estimation_phase279_pohang_gu_sales_full_nested_cv.md` | `dba54987d4bb197b92fbf856e2c51ba70a31fdf883c1370dcb508df89574d0b5` |
| `data/processed/phase279_pohang_gu_sales_full_nested_cv/execution_manifest.json` | `7f1cc6aca9de5a04206c3aa3e376691139f4c18d89a6aea778bcf4bbe170df64` |
| `reports/partial_statistics_estimation_phase285_pohang_historical_backtest_source_and_family_gate.md` | `42befc19e9f5f678bbf3e525ac64ecfbb26f6bfc919fe742a2e367d840dab3ad` |
| `data/processed/phase285_pohang_historical_backtest_source_and_family_gate/execution_manifest.json` | `ef3de4466293c526be7dd5128cff98afa8534871eec617905e9b459f8fab31e9` |
| `reports/partial_statistics_estimation_phase286_pohang_f37_independent_validation.md` | `5a856852423ee17365dcb049a8dcf0c28654ff09e28c9f40fe4342bff07e94e1` |
| `data/processed/phase286_pohang_f37/execution_manifest.json` | `c0039f3243b64b238eac98b62d5ece37ef49075fd15e42ff140e9e9c464fa620` |
| `reports/partial_statistics_estimation_phase287_pohang_independent_validation.md` | `fb47077e03e9c88b9816fcfa20e04762a85b582a08b6d4701dd559e98693fb13` |
| `data/processed/phase287_buildinghub/execution_manifest.json` | `9778e6b14a89f76c2aafb4048107d1f3819e417e51f39af21f3728fc5b3f88be` |
| `data/processed/phase287_independent_validation_manifest.json` | `4c3248fd0dec4762b236797b669569166fc0cb745fc06bd5dbcdb4c7f600ea8c` |

Phase287 검증에 사용한 정확한 read-only 명령과 결과는 다음과 같다.

```bash
.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py
# PASS: terminal_status=LIMITED_PK_SEMANTICS, semantic_raw_rows=73008,
# global_unique_pks=73008, cross_partition_duplicate_pks=0,
# area_positive/zero/missing=64950/8058/0, protected_paths=26,
# staged_11_unchanged=true

.venv/bin/python scripts/verify_phase287_pohang_independent_validation.py
# PASS: status=NOT_ESTIMABLE, holdouts=0, prediction_rows=0,
# numeric_metrics=0, final_cube=false
```

Phase287 재현성 감사가 기록한 기존 회귀·회계 명령은 아래와 같다. 이번 독립 메모에서는 target 값 비열람 계약 때문에 성능 verifier와 Phase283 write-producing runner를 재실행하지 않고 해당 감사 영수증만 확인했다.

```bash
.venv/bin/python scripts/verify_pohang_performance_pipeline.py
.venv/bin/python scripts/verify_pohang_submission_metrics.py
.venv/bin/python scripts/run_phase283_pohang_multiresolution_accounting_audit.py
.venv/bin/python scripts/verify_pohang_poster.py
git diff --check
```

해당 Phase287 감사의 고정 결과는 기존 파이프라인 PASS, Phase283 `27/27`, 최대오차 `4.657e-10`, protected `26/26 unchanged`, staged `11 unchanged`다. 이는 회귀·회계·보호경계 증거일 뿐 Phase288 proxy accuracy 증거가 아니다.

이 메모 작성 후 scoped whitespace 검사를 완료했다. `git diff --check -- reports/agents/phase288_A_goal_state_and_lineage.md`와 `git diff --cached --check -- reports/agents/phase288_A_goal_state_and_lineage.md`는 각각 exit `0`이었다. 새 untracked 파일도 실제로 검사하기 위해 `git diff --no-index --check -- /dev/null reports/agents/phase288_A_goal_state_and_lineage.md`를 실행했으며 whitespace 진단은 없고, exit `1`은 `/dev/null`과 새 파일이 다르다는 `--no-index`의 정상 상태다. 검사 뒤 cached path 수는 계속 `11`, cached patch SHA-256은 계속 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`다.

### 보호 26경로의 현재 SHA-256

디렉터리 hash는 Phase287 runner 계약대로 각 파일의 `relative_path + NUL + file_sha256`을 경로순으로 이어 SHA-256한 값이다. 현재 26/26이 `data/processed/phase287_buildinghub/execution_manifest.json`의 post snapshot과 정확히 일치한다.

| 보호 경로 | 파일수 | SHA-256 |
| --- | ---: | --- |
| `scripts/run_partial_statistics_phase45_gva.py` | 1 | `43ffb118aa47b0d4e4ca665ef22e5a914017c97fb04f9ee7f190567110e87a71` |
| `scripts/verify_partial_statistics_phase45_gva.py` | 1 | `cde0b55e9d1becd0e0d31470b72ed7b541e8b2fafb9f62c88667cb0ea0df09fc` |
| `scripts/run_phase277_pohang_operational_candidate_registry.py` | 1 | `99406c67c391e33210ba6bc808ac2ad1d53e283556ce1067ce8cca15b522350e` |
| `scripts/run_phase282_pohang_operational_release_bundle.py` | 1 | `d7b846b81acf3d3fe28e9ad67ab395d48b32c5f44ed622ef306acdc434f019d2` |
| `data/processed/partial_stats_phase45_pohang_final_multiresolution_cube.parquet` | 1 | `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63` |
| `data/processed/partial_stats_phase45_pohang_final_accounting.csv` | 1 | `1311e76235b19e01c18d67b0aa8879efdf3783609687a7be79927fadb7edf5af` |
| `data/processed/partial_stats_phase45_pohang_status.json` | 1 | `6aa2c1a7b0a458884173d416c7a970151f439f5d83fe9eb31d384161e2e412fd` |
| `data/processed/phase277_pohang_operational_candidate_registry/execution_manifest.json` | 1 | `a3b5cd00356898305355bce55df46762e594c7bf1330f39dac516c54c649982f` |
| `data/processed/phase277_pohang_operational_candidate_registry/phase277_operational_candidate_registry.csv` | 1 | `3f461f586eee54711126cfb0ddd3ba603ab08fab9bea74cd90f5f33e16602bc3` |
| `data/processed/phase282_pohang_operational_release_bundle/execution_manifest.json` | 1 | `3101b8bd52c48276371a3a4e8ce21cbba8452c3676c392641601805b05d386e0` |
| `data/processed/phase282_pohang_operational_release_bundle/phase282_accuracy_claim_matrix.csv` | 1 | `1a3632164ea0864f3189c2930214a2e6944fb5da77d2e10ae2178c8c7427affa` |
| `scripts/run_partial_statistics_phase52_building_permit_events.py` | 1 | `f545ebe2cf1fa217873de1ef4f5ec6b97eff649b9e3c8fca5eb2fbf335b81ce3` |
| `scripts/verify_partial_statistics_phase52_building_permit_events.py` | 1 | `1d75225bbd50ff2b81d6dbe923f308b6ceaec9db2731d0530f50dd0c2eec7023` |
| `reports/partial_statistics_estimation_phase52_building_permit_events.md` | 1 | `d9e5ab5671454d74c00e599f7e3baaef0f61480c23925b6b6fea9073014c8361` |
| `data/raw/phase52_building_permit_events` | 380 | `d752ff3af7ba14cdac08bee19fa14dfaf2953791547baa81939c106689a77998` |
| `data/processed/partial_stats_phase52_building_permit_events_goyang_pohang.csv` | 1 | `dd726060fad6572cf871f8958aefebd782fb39638cf987ece49b9c42fd2ddf00` |
| `data/processed/partial_stats_phase52_building_permit_legal_dong_monthly.csv` | 1 | `32d29bb8cff6d8cef0a1c8d2c3ca34f6e059541836ecbbfe6f5653db511908e9` |
| `data/processed/partial_stats_phase52_building_permit_collection_manifest.csv` | 1 | `7147b6d69ede256b66c8fe1d3bf6d058e56eecaa8f80d170598c92eceff15c46` |
| `data/processed/partial_stats_phase52_status.json` | 1 | `b19ee15700d095d1a9c2d93f4cbfb46fd3d2a2550babc443abda8691dd3589ef` |
| `scripts/run_phase279_pohang_gu_sales_full_nested_cv.py` | 1 | `98a6ade2da3b24a87c33ad930a63df916cb2a346a27d5b5efd8e024b5b69e828` |
| `reports/partial_statistics_estimation_phase279_pohang_gu_sales_full_nested_cv.md` | 1 | `dba54987d4bb197b92fbf856e2c51ba70a31fdf883c1370dcb508df89574d0b5` |
| `data/processed/phase279_pohang_gu_sales_full_nested_cv` | 3 | `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3` |
| `scripts/run_phase285_pohang_historical_backtest_source_and_family_gate.py` | 1 | `594a635f518de45d5c0320fcc17973923f24436f14de3417edfbb5bfff4855e6` |
| `scripts/verify_phase285_pohang_historical_backtest_source_and_family_gate.py` | 1 | `cea573349185becf6bf6772c55a1fe58c831666bda980486a28d4b84dd501915` |
| `reports/partial_statistics_estimation_phase285_pohang_historical_backtest_source_and_family_gate.md` | 1 | `42befc19e9f5f678bbf3e525ac64ecfbb26f6bfc919fe742a2e367d840dab3ad` |
| `data/processed/phase285_pohang_historical_backtest_source_and_family_gate` | 9 | `6aa348978e62bfd1a613eb21ed00f4af2613a154c21c87dc28c44ff0dc5e000b` |

### 기존 staged 11

| staged 경로 | 현재 worktree SHA-256 |
| --- | --- |
| `nationwide/active_goal_2015_2025_collection_and_validation_status.md` | `495a6eeb0dcb9c5c6bcb0cc9437cc3870bf5107e98b347feb2a744ee64674a31` |
| `nationwide/active_goal_requirement_audit_2015_2025.md` | `89034ec939ac35091551c1195115fac1facf701b03958ed2212487c473eb46f9` |
| `nationwide/collect_phase267_mof_port_cargo_nationwide.py` | `5ae51c4465063de1d84f8bb42efdf6a33597816f62d3399789be15961f63129b` |
| `nationwide/data_sources_and_release_cycles.md` | `856d3becad86dcbdfc0c96cb3f94cd368e6ac8ce8803fa5b84966cd1a9e9a89c` |
| `nationwide/run_active_goal_requirement_audit_2015_2025.py` | `4496dc17033902baad1b97e7c17d5313c5429ee044257d16c107833ef81a7d77` |
| `nationwide/run_phase268_port_cargo_transport_gate.py` | `56042f73c1cee958c5d17ed37e05d714e45729916671ca1868e7552b7e0d4779` |
| `nationwide/run_source_coverage_audit_2015_2025.py` | `7f3e16822651194485bf601b59bae582d895c8a10a95df2f8723a4b40f13655f` |
| `nationwide/source_coverage_audit_2015_2025.md` | `30fa61b1c6858d1d59c732f105de3d1694d48a5d741576a4e886b33b4271721a` |
| `reports/partial_statistics_estimation_phase257_pps_api_smoke.md` | `6062e1e05fe661ecf236a35f9d505ab5904bdf795af4ac2a5739426c9b818898` |
| `reports/partial_statistics_estimation_phase267_mof_port_cargo_nationwide.md` | `2780358031fbba18a322344b7e7f19635542cb7a8f9bca5b817c8166909e8135` |
| `reports/partial_statistics_estimation_phase268_port_cargo_transport_gate.md` | `9555c51be411ea3e82f5c6392b0c63899674110ad9f8b4265b1619167b001230` |

### 이전 actual-contact 문서와 claim-contract 위반

파일명 검색에서 `codex_goal_pohang_phase288_outcome_contract_and_blind_validation.md` 또는 다른 Phase288 actual-contact 문서는 저장소와 현재 Goal attachment 디렉터리에서 발견되지 않았다. 새 Goal 본문만 그 선행 문서를 대체한다고 선언하므로, 발견되지 않은 파일에 metadata를 직접 붙일 수는 없다.

그러나 아래 tracked Phase287 문서들은 아직 현행 actionable 경로처럼 연결되어 있다. 역사적으로는 당시 계약에 맞았지만, 영구 부재 확정 이후에도 superseded 표지가 없으면 현재 claim contract 위반이다.

| 경로·줄 | 현재 충돌 | 필요한 metadata |
| --- | --- | --- |
| `reports/phase287_official_data_request_spec.md:7,15,37,217,248` | `DRAFT_NOT_SENT`, 회신 요청, 향후 정식 이용신청·출력심사, 발송 log를 지시 | `status: superseded`; `reason: independent actual permanently unavailable`; `replacement: current Phase288 no-actual Goal`; `archive_state: archived_not_actionable_due_to_permanent_unavailability`; `send_status: DO_NOT_SEND` |
| `reports/pohang_next_experiment_handoff_phase287.md:85,129,147,185,189,194,254` | 문의 발송·서면 회신·availability count를 재개 gate와 다음 단일 아이디어로 유지 | 동일 superseded/archive metadata와 “성능 연구 재개조건이 아님” 경고 |
| `reports/pohang_phase287_goal_status.md:36,41,65` | 다음 외부 행동을 MDIS/RDC 문의 승인·발송으로 지정 | status/history는 보존하되 next action을 폐기했다는 metadata |
| `docs/dev-wiki/log.md:25` | restart contract와 next single idea를 `DRAFT_NOT_SENT` 문의로 기록 | append-only 후속 항목에서 permanent-unavailability에 의해 폐기됐음을 연결 |

위 문서 SHA-256은 각각 `4d07c26796c26a1c6967387960fae401359639e274e637e2f0fc8f531f7a7ffd`, `1459bee0e4a81089844aa4bca6c1597e58751cfb1b9d227520a2e8abe20653ea`, `b390960b26099945cd2b78cfd39e5fa8d735be1f96bc37ccda36014b568ee9d7`이다. 삭제하면 계보가 끊기므로 삭제가 아니라 명시적 supersession이 맞다.

그 밖의 즉시 차단할 claim-contract 위반은 다음과 같다.

- Phase279 2024 actual로 Phase288 source·weight·threshold·scenario를 선택하거나 새 성능표를 만드는 행위.
- independent holdout, confirmatory test, MAE/WAPE 개선 또는 `validated_and_adoptable`을 생성하는 행위.
- proxy 일치, accounting PASS, placebo/control 차이를 남구·북구 매출 accuracy 증거로 부르는 행위.
- BuildingHUB current snapshot을 historical vintage로 승격하거나 공사 수행지를 사업체 소재지 매출과 동일시하는 행위.
- F37 시설주소·시설용량·임의 인구/면적 가중을 공식 service fraction처럼 쓰는 행위.
- confidence grade를 accuracy grade로 표현하거나 F41/F37 proxy를 공식 매출통계 대체물로 연결하는 행위.
- Phase279, Phase45/277/282 또는 final cube 숫자·경로를 수정하는 행위.
- `git add .`, `git add -A`, `git reset --hard`, broad commit로 기존 staged 11 또는 unrelated 변경을 혼합하는 행위.

## 불확실한 가정

1. Goal이 언급한 선행 `codex_goal_pohang_phase288_outcome_contract_and_blind_validation.md`가 저장소 밖 다른 attachment·문서시스템에 존재할 수 있다. 현재 접근 범위에서는 파일을 발견하지 못했으므로 부재를 전역 부재로 일반화하지 않는다.
2. Phase287 보호 26경로는 manifest 기준으로 불변이지만 일부는 HEAD 대비 이미 unstaged modified 또는 untracked인 사용자 소유 상태다. 따라서 “hash 불변”은 “clean worktree” 또는 “HEAD tracked”를 뜻하지 않는다.
3. 상위 `AGENTS.md`가 가리킨 `docs/index.md`와 workflow/contract 문서가 누락된 이유는 확인하지 못했다. 이 메모는 누락을 보완하거나 다른 저장소 문서를 대신 권위로 삼지 않는다.
4. 동시 작업으로 생성 중인 Phase288 비-agent 산출물의 내용·정합성은 Round 0 독립성 때문에 이 메모의 증거로 사용하지 않았다.

## 치명적 위험

1. **폐기되지 않은 문의 체인:** request spec→handoff→goal status→dev-wiki가 계속 “문의·회신 후 actual 성능연구”를 현재 next action으로 보이면 permanent no-actual 계약이 UI·후속 agent·자동화에 의해 되돌려질 수 있다.
2. **보호의 기준 혼동:** 현재 HEAD 대비 dirty/untracked라는 이유로 보호 경로를 정리·재생성·삭제하면 Phase287 manifest와 26경로 hash가 깨진다.
3. **역사 actual 재사용:** Phase279를 frozen baseline이라 부르면서 후보선택이나 confirmatory comparison에 사용하면 discovery leakage가 발생한다.
4. **가짜 성능 주장:** proxy convergence, 상위축 방향 일치, synthetic recovery, accounting sum-to-one는 target accuracy가 아니다. 이를 MAE/WAPE·유의성·독립검증으로 바꾸는 순간 bounded Goal을 위반한다.
5. **공간 construct 붕괴:** 수행지, 시설 서비스권역, 시설주소, 사업체 소재지는 서로 다른 geometry다. 공식 귀속 없는 F37 또는 current-snapshot F41을 target과 동일시하면 route는 즉시 veto돼야 한다.
6. **Git index 오염:** 기존 staged 11은 Phase267/268 작업이다. Phase288 파일과 broad stage/commit하면 별도 lineage가 혼합된다.

## 추천 경로

1. Phase288의 단일 권위 계약을 `independent_actual_rows=0`, `accuracy_metric_rows=0`, `final_cube_modified=false`, `phase279_role=historical_discovery_and_failure_analysis_only`로 machine-readable하게 고정한다.
2. 위 네 개의 기존 문의 연결점에는 내용 삭제 없이 정확한 superseded/archive metadata를 붙이고, 어떤 자동화·사람도 발송하거나 회신을 기다리지 않도록 `DO_NOT_SEND`를 명시한다. 저장소 밖 선행 Goal이 발견되면 같은 metadata를 적용한다.
3. Sol이 hard gate를 판정하기 전에는 구현하지 않는다. Route A는 current-snapshot limitation을 유지한 shadow evidence만, Route B는 공식 service fraction/polygon/발생지 귀속표가 없으면 즉시 FAIL, 둘 다 실패하면 Route C로 종료한다.
4. Phase279·final cube·보호 26경로는 byte-level hash lock을 유지한다. Phase288 verifier는 위 26경로와 staged 11 cached patch SHA를 재확인해야 한다.
5. Git은 Phase288 명시적 pathspec만 사용한다. 최소 안전 확인 순서는 다음과 같다.

```bash
git branch --show-current
git diff --cached --name-only
git diff --cached --binary | shasum -a 256
.venv/bin/python scripts/verify_phase287_buildinghub_complete_reingestion.py
.venv/bin/python scripts/verify_phase287_pohang_independent_validation.py
git diff --check -- <Phase288 exact paths>
git diff --cached --check -- <Phase288 exact paths>
```

6. 이 lineage 판정 자체는 Route A/B의 증거 적격성을 승인하지 않는다. 현시점 합리적 시작 상태는 baseline 유지이며, 공간귀속·vintage hard gate 결과에 따라 `baseline_only_with_uncertainty_metadata`, `blocked_by_missing_spatial_attribution`, `blocked_by_missing_historical_vintage`, 또는 `data_collection_feasibility_only` 중 하나로 닫는다.

## 필요한 신규 데이터

정확도 연구를 위한 target actual은 “신규 확보 목록”에 넣지 않는다. 영구 부재 계약상 문의·대기 대상이 아니다. Proxy evidence 연구에 필요한 신규 직접자료만 다음과 같다.

- F41: 공사 수행지 기준 당해연도 기성액, 건축/토목, 민간/공공, 계약·변경·기성·준공 연결키, reference/release/revision date와 historical vintage 영수증.
- F37: 시설별 공식 처리구역 polygon 또는 시설×남·북구 공식 service fraction 또는 관로·유량계 발생지 귀속표, 처리인구·하수발생량·역외유입·처리구역 변경·시설 통폐합 crosswalk.
- 공통: 공식 경계 version과 효력기간, source 원문, 라이선스, retrieval date, immutable SHA-256, 공간 미귀속·다중귀속률.
- Git/계보: 저장소 밖 선행 Phase288 Goal의 실제 위치가 있다면 그 URI/path와 현재 status metadata 영수증.

## 즉시 중단 조건

- target actual 값, Phase279 numeric target/output, suppression pattern을 후보 선택 목적으로 열려는 경우.
- actual 문의 발송, availability count 반복 확인, 회신 대기, MDIS/RDC 제공 가능성 재질의를 제안하거나 실행하는 경우.
- prediction accuracy, MAE/WAPE 개선, 독립검증, 통계적 유의성 또는 final-cube adoption을 주장·계산하는 경우.
- 보호 26경로 중 하나라도 Phase287 post hash와 불일치하거나 staged 목록이 정확한 11개가 아니거나 cached patch SHA가 `be602f7e...be9b4`와 달라지는 경우.
- Phase279·Phase45/277/282·final cube 경로가 Phase288 diff에 포함되는 경우.
- F37 공식 공간귀속 없이 시설주소·용량·임의가중을 쓰거나, BuildingHUB를 historical as-of vintage라고 부르는 경우.
- 다른 업종으로 pivot하거나 2024 actual로 source·weight·threshold·scenario를 사후 선택하는 경우.
- superseded되어야 할 request/handoff를 현재 actionable contract로 인용하는 경우.

## 참고문헌·공식자료

- `Codex Goal — 포항 산업활력 Phase288 개정판`, `/Users/bellhundred/.codex/attachments/b0927d37-f5ab-468a-b5fe-edb5adcf6a47/pasted-text-1.txt`, SHA-256 `1f0c954a417690c9744677c37b144e09e7036b454785ef971d4440c3903086c3`.
- `/Users/bellhundred/git-repo/AGENTS.md`, SHA-256 `931d70c2a1962d3e8eb1699961fa7e489aa31e5c356c861ed6ff28a758d8a6b0`.
- `reports/reproducibility_git_audit_287.md`, SHA-256 `4c863e7ef87ead1e633fcaa212ba95e503fce80c2442aaf7f2d03145db13b673`.
- `reports/phase287_buildinghub_complete_reingestion.md`, SHA-256 `3ecbd7e2be27426e2c72c3a3115c384c60c548d0402dd493ff7e3638bbdcdba3`.
- `reports/partial_statistics_estimation_phase287_pohang_independent_validation.md`, SHA-256 `fb47077e03e9c88b9816fcfa20e04762a85b582a08b6d4701dd559e98693fb13`.
- `reports/phase287_official_data_request_spec.md`, SHA-256 `4d07c26796c26a1c6967387960fae401359639e274e637e2f0fc8f531f7a7ffd`.
- `reports/pohang_next_experiment_handoff_phase287.md`, SHA-256 `1459bee0e4a81089844aa4bca6c1597e58751cfb1b9d227520a2e8abe20653ea`.
- `reports/pohang_phase287_goal_status.md`, SHA-256 `b390960b26099945cd2b78cfd39e5fa8d735be1f96bc37ccda36014b568ee9d7`.
- IMF, *Quarterly National Accounts Manual*, Chapter 6, DOI `10.5089/9781475589870.069` — 합계제약·benchmarking과 정확도 증거의 분리.
- Eurostat, *Manual on regional accounts methods*, DOI `10.2785/33649` — 지역귀속과 top-down/pseudo-bottom-up 구분.
