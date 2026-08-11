# 검토 대상과 독립성

검토 대상은 Phase290 Sol Lock 1, 통합 runner, 독립 verifier로 표기된 verifier, 4개 axis wrapper, 단위시험, schema audit, preregistration/execution manifest와 status-only CSV다. actual numeric row·prediction·metric은 열지 않았다. Raw source는 parser로 읽지 않고 byte hash만 계산했다.

직접 재실행 결과는 다음과 같다.

- `.venv/bin/pytest -q tests/test_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`: **18 passed**.
- `python3 -m py_compile`로 runner·verifier·wrapper 4개·test: **PASS**.
- `.venv/bin/python scripts/run_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`: **PASS**, `numeric_authorized=false`, actual row/model fit/metric row 0.
- `.venv/bin/python scripts/verify_phase290_pohang_retrospective_multiresolution_operator_benchmark.py`: **PASS**.
- spatial/industry/temporal/transfer wrapper 4개: 모두 **PASS status-only**, 각각 schema/parent-feature/two-family blocker를 유지했다.
- system `python3 -m pytest`는 pytest 미설치로 실패했고 repository `.venv/bin/pytest`에서 통과했다. 따라서 재현 명령은 `.venv`를 명시해야 한다.

별도 read-only hash script로 runner를 import하지 않고 preregistration semantic hash, code/output hash, protected map, P0/P1, staged11 patch를 다시 계산했다. 단, 현재 verifier와 test 자체는 runner를 import하므로 완전한 구현 독립성은 없다.

## 동의

1. Sol Lock 1의 `GO_FOR_CONTRACT_SCHEMA_IMPLEMENTATION_AND_SYNTHETIC_TESTS_ONLY`가 runner의 stable contract와 일치하며 모든 numeric gate가 닫혀 있다.
2. 5개 status CSV는 각각 75, 30, 45, 22, 7행이고 manifest row count와 일치했다. 합계 179행은 schema/candidate/dependency status 행이며 target actual row가 아니다. 헤더에 `actual`, `prediction`, `wmape`, `mae`, `error`, `improvement` 결과 열은 0개였다.
3. 금지 numeric artifact 5개(metrics, outer predictions, model results, shadow cube, transfer results)는 모두 부재했다. execution manifest는 `actual_parser_runs=0`, `archive_decompression_runs=0`, `official_model_fit_count=0`, `outer_result_rows=0`, `metric_rows=0`, `legacy16_rows_used=0`을 유지한다.
4. safe schema path는 GRVA/MMS/temporal processed source에서 첫 CSV record인 header만 읽고, KOSIS metadata/codebook만 구조 자료로 읽는다. ZIP/XLSX/target JSON을 decompress/parse하는 호출은 실행 경로에 없다.
5. preregistration semantic SHA-256은 독립 계산값과 선언값 `a43272df27c07f291db755e09c8d4c439ae87da4631e076b8bedf6a83b9e9154`가 일치했다. 실행 manifest의 code hash 7개와 output hash에도 불일치가 없었다.
6. protected26 독립 재해시는 불일치 0건이고 canonical map은 `f2045e9c7b91362aed5ba630838eb2187c241edf3274d201dd3eb5606d8e15d7`다. P0는 `372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63`, P1은 3 files 및 `b46500343d8fd4a48fc09842c69a0acc16b20999c2cf72b04cda8b794bdd21c3`로 유지됐다.
7. index에는 frozen staged11만 존재했고 restricted cached patch SHA-256은 `be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4`, extra staged path는 0개였다.
8. wrapper는 성능 코드로 우회하지 않고 execution manifest의 closed gate만 읽어 status를 출력한다. 현재 구현 범위에는 적합한 fail-closed integration이다.

## 강한 반박

**1. Temporal physical path alias가 manifest family mapping을 깨뜨린다.**

Preregistration physical source는 `data/raw/sido_quarterly/2026Q1_real_GRDP_provisional.xlsx`를 선언하지만 이 경로는 현재 존재하지 않는다. Panel registry의 실제 path는 `data/raw/sido_quarterly/2026년_1분기_실질_지역내총생산(잠정).xlsx`이며 byte SHA-256은 선언값 `5b129a6b4fad128a48cb8a0a98ad27d6278573ca908405d5908fb32b41bc29c7`와 일치한다.

Runner는 panel raw path의 file hash를 검증하지만 physical family는 preregistration path와 registry path를 문자열로 비교해 찾는다. 따라서 동일 의도 source임에도 execution receipt가 `T_SIDO_GRDP_2015_2025.physical_family=UNMAPPED_PHYSICAL_FAMILY_BLOCKING`을 반환한다. 현재 numeric이 차단되므로 안전 실패지만, alias가 canonical provenance로 정정되기 전에는 temporal schema closure를 승인할 수 없다. 존재하지 않는 alias를 허용하거나 basename 번역으로 추론해서는 안 되며, exact canonical relative path 하나를 두 manifest가 공유해야 한다.

**2. MMS raw-directory 선언 digest는 실제로 processed CSV file digest다.**

`PF_KOSIS_MMS_SUCCESSOR`와 panel registry가 raw directory `data/raw/expanded_manufacturing_sigungu_by_code/`에 선언한 `f19c4920…`는 raw directory digest가 아니다. 독립 byte audit 결과는 다음과 같다.

- raw directory provider-level direct-file digest: `91d4f82ce3eb72f4350bcff4d5d7928ba7becba786acea83c81365de1b14ead4`, 933 files.
- raw directory recursive path+file digest: `9475c74e502f18c1968ac0de6758d04005ca8306ce9e7ef58be094af4c766feb`, 933 files.
- 선언된 `f19c4920d0b2b17f62e7e432a59aee24781bc506320b3965f1f863c6f2840d41`는 `data/processed/expanded_manufacturing_sigungu_ksic.csv` 단일 파일 SHA-256과 정확히 같다.

Runner가 이를 `DECLARED_DIRECTORY_DIGEST_NONCANONICAL_BLOCKING`으로 차단한 것은 옳다. 그러나 raw physical provenance와 processed derivative receipt가 하나의 digest로 혼입된 상태이므로 schema inventory가 완결되었다고 볼 수 없다. 비교를 위해 exact archive의 선언 `4d5f5050…`은 provider-level direct-file digest와 일치했고, recursive digest는 `dd7c7f76…`로 별도였다. 즉 directory hash algorithm ID와 traversal scope를 manifest field로 명시해야 한다.

**3. verifier는 runner와 code common-mode다.**

Verifier는 runner module을 import한 뒤 다음 권위를 그대로 재사용한다.

- `stable_contract`, `OUTPUT_CSV_SCHEMAS`, `CODE_PATHS`, registry schema 계산,
- preregistration hash validator, synthetic algorithms,
- protected26/P0/P1/staged11 repository receipt.

따라서 runner의 path canonicalization, digest algorithm, schema column, protection logic이 잘못되면 verifier도 같은 오류를 정상으로 판정할 수 있다. 실제로 verifier PASS는 위 temporal alias와 MMS raw/processed digest 혼입을 수정하라는 독립 실패를 만들지 않는다. Output row count 일부는 verifier에 고정돼 있지만 row identity·physical source map·digest authority는 독립 재구성하지 않는다. 현재 verifier는 regression verifier이지 K 역할의 독립 provenance verifier가 아니다.

**4. `target row 0`은 정적·선언적 증거로는 지지되지만 독립 access evidence는 아니다.**

코드 경로, header-only reader, 금지 output 부재와 manifest 0 receipt는 서로 일관된다. 그러나 `actual_parser_runs=0`은 실행 계측으로 누적된 access log가 아니라 `stable_contract()`의 상수이며, report의 `official_actual_rows_read=0`도 생성 문자열이다. Verifier 역시 같은 상수를 비교한다. 그러므로 현재 결론은 “검사한 코드 경로에서 target parser 호출이 없고 numeric artifact가 없다”까지다. OS-level file-open/read-range 또는 parser-entry access log 없이 “어떤 target byte도 읽히지 않았다”를 독립적으로 증명했다고 확대하면 안 된다. Raw bytes 전체를 hash한 것은 허용된 provenance read이며 target row parsing과 구분해야 한다.

**5. T0–T3 구현은 식별 가능한 algorithm이지만 genuine-test receipt가 과장됐다.**

T0 proportional Denton, T1 additive Denton, T2 AR(1) Chow–Lin, T3 random-walk Fernández의 수식 구조는 코드에 실제로 분리돼 있고 annual constraint smoke test는 통과했다. 그러나 numeric unlock용 genuine implementation 증거에는 다음 공백이 있다.

- T2/T3 recovery fixture의 truth가 design span에 정확히 있어 covariance choice와 무관하게 둘 다 같은 선형 truth를 회복한다. 이 시험은 Chow–Lin과 Fernández의 operator 차이를 식별하지 못한다.
- 독립 oracle/reference expected vector가 없고 verifier도 runner의 같은 함수를 다시 호출해 annual residual만 검사한다.
- T2 rho grid의 음수·0·경계 내부 값, rho별 결과 차이, 선택 tie/fallback을 검증하지 않는다.
- T2/T3의 rank deficiency, singular/near-singular covariance/design, pseudoinverse fallback receipt를 시험하지 않는다.
- T1은 이미 annual-constrained indicator의 identity recovery 중심이며 nontrivial additive correction의 독립 expected solution이 없다.
- Candidate receipt는 T0–T4 모두 같은 `synthetic_recovery_annual_constraint_alias_fallback` scope를 표기하지만 실제 fallback test는 Denton solve에 집중되어 있다.

따라서 현재 시험은 schema-only synthetic library smoke approval에는 충분하지만 `GENUINE_SYNTHETIC_IMPLEMENTATION_TESTED`를 numeric readiness로 해석하기에는 부족하다. T0–T3가 서로 구별되는 nontrivial fixture와 runner 비의존 oracle가 필요하다.

**6. execution manifest는 재실행 시 timestamp가 달라지고 self-integrity가 없다.**

Preregistration manifest에는 semantic self-hash가 있지만 execution manifest는 code/output receipts만 담고 자기 semantic hash 또는 run-command/environment lock을 권위 있게 서명하지 않는다. 현재 ignored output의 재현 검사는 field equality와 verifier 재실행으로 가능하지만 byte-identical reproduction은 `generated_at_utc` 때문에 기대할 수 없다. 이는 schema-only 실행을 막는 결함은 아니나, Delta numeric run에서는 deterministic semantic hash와 volatile field 분리, command/argv, dependency lock receipt가 필요하다.

## 필수 수정

1. **허용 가능한 Delta schema bugfix:** temporal physical source path를 실제 canonical relative path로 통일하고 registry/preregistration/manifest family mapping을 동일 key로 재서명한다. 이 수정은 numeric authorization을 열지 않아야 한다.
2. **허용 가능한 Delta provenance bugfix:** MMS raw directory에 대해 algorithm ID가 포함된 canonical digest를 새로 선언한다. `f19…`는 processed derivative SHA로 별도 `processed_path`, `processed_sha256`, `derived_from_raw_manifest_sha256` field에 이동한다.
3. `physical_sources`의 모든 path/hash를 preregistration validation 대상에 포함한다. 현재 validator는 authority/council/output artifact만 검증하고 physical source 목록을 직접 검증하지 않는다.
4. independent verifier는 runner import를 제거하고 Sol Lock의 frozen JSON/schema를 독립 parsing해야 한다. 최소한 physical path canonical map, file/directory digest, status-row identities, forbidden columns/artifacts, protected26/P0/P1/staged11를 별도 코드로 재계산한다.
5. T0–T3 각각에 독립 oracle expected vector, nontrivial correction, method-discriminating fixture, annual constraint, nonfinite/dimension/rank/solver/fallback test를 추가한다. T2는 rho grid와 rho-dependent identity를 별도로 검증한다.
6. target-row 0을 강하게 주장하려면 raw hash access와 parser access를 구분하는 append-only access log를 둔다. `path`, `operation={HASH_BYTES,READ_HEADER,READ_METADATA,PARSE_TARGET}`, byte range/row count, success, caller hash를 기록하고 independent verifier가 `PARSE_TARGET=0`을 확인한다.
7. execution manifest에 deterministic semantic hash, argv, interpreter path, dependency versions/lock hash, input/output receipt를 넣고 volatile timestamp를 semantic hash에서 제외한다.
8. Delta bugfix 후 runner/verifier/wrapper/test와 protected/staged receipt를 다시 실행하되 actual parser·model·metric은 계속 0으로 유지한다.

Numeric unlock에는 위 bugfix만으로 충분하지 않다. 별도 Sol Delta Lock이 panel별로 다음 최소 증거를 명시적으로 승인해야 한다.

- canonical physical raw source bytes와 processed lineage가 독립 verifier에서 모두 PASS,
- expanded official key/universe, same-construct parent 또는 fixed visible support, suppression/other, boundary/KSIC/time aggregation closure,
- exact target/feature vintage·release·available-from·lineage와 prior-exposure claim ceiling,
- 후보 공통 outer `≥3`, adaptive inner origin `≥2`, lag-descendant purge 및 zero-retune access receipt,
- T0–T3 independent genuine tests, candidate/grid/fit budget/alias hash lock,
- parser/schema hash와 허용 panel·field·row key·composition mode를 제한한 target access contract,
- full promotion/downside/control/bootstrap contract와 protected26/P0/P1/staged11 보존,
- axis별 제한 unlock; joint는 axis PASS 뒤 새 preregistration 전까지 계속 BLOCKED.

## 반증시험

1. **Path alias test:** preregistration과 panel registry의 physical path를 canonical relative path로 정규화하고 1:1 join한다. missing 또는 family unmapped가 1건이라도 있으면 numeric gate를 열지 않는다.
2. **Raw/processed digest swap test:** raw directory 선언에 processed file hash를 주입했을 때 independent verifier가 명시적 `RAW_DIGEST_EQUALS_PROCESSED_DERIVATIVE`로 실패해야 한다.
3. **Directory algorithm test:** provider-direct와 recursive path digest를 모두 계산하고 manifest algorithm ID와 선택값이 일치하는지 검사한다. 파일 추가·rename·nested file 변경 각각이 digest를 바꾸는지 synthetic directory로 확인한다.
4. **Verifier mutation test:** runner의 stable constant, schema column 또는 source map을 의도적으로 변경한 fixture에서 independent verifier가 runner와 독립적으로 실패해야 한다.
5. **Target access canary:** target parser entry를 monkeypatch/guard해 어떤 schema-only 호출도 성공하지 못하게 하고 access log의 `PARSE_TARGET`과 row count가 0인지 확인한다. Hash-only read는 별도 operation으로 허용한다.
6. **T2/T3 discrimination:** 같은 annual totals/design에 비회귀 residual을 넣어 Chow–Lin rho별 path와 Fernández path가 독립 oracle와 일치하고 서로 다른 raw hash를 만드는지 검증한다.
7. **T0/T1 nontrivial oracle:** 이미 constrained되지 않은 indicator에 대해 외부 reference solution과 constrained vector·objective·annual residual을 함께 비교한다.
8. **Protection mutation test:** protected26 한 byte, P0, P1 directory member, staged11 index blob 또는 restricted patch를 fixture에서 바꾸면 runner와 independent verifier가 모두 fail해야 한다.
9. **Fail-closed artifact test:** `numeric_authorized=true`, metric artifact 존재, status CSV에 forbidden result column 추가, target row count 양수 중 하나를 주입하면 네 wrapper 모두 실행 전에 실패해야 한다.

## 판정

**Schema implementation: `LIMITED_PASS_FAIL_CLOSED_SCHEMA_ONLY`. Performance/numeric: `NO-GO`.**

통합 runner, status-only outputs, wrapper, 현재 verifier와 18개 test는 Sol Lock 1의 “numeric을 열지 않는 schema 구현”을 재현하며 보호 상태도 유지한다. 발견된 path alias와 raw/processed digest 혼입은 현재 blocker로 표면화되므로 안전 실패다. 따라서 schema-only code와 synthetic helper를 보존·수정하는 범위는 승인할 수 있다.

그러나 physical provenance가 canonical하게 닫히지 않았고 verifier가 runner와 common-mode이며 T0–T3 시험이 method identity를 독립 검증하지 않는다. `target row 0`도 parser access 계측이 아닌 코드·상수·artifact 부재 증거다. 이 상태에서 Sol Lock의 boolean만 바꾸거나 current verifier PASS를 근거로 actual parsing, model fit, metric, outer result, transfer, joint를 실행하는 것은 승인할 수 없다.

## 다음 단계

1. 후보·grid·fold·threshold를 바꾸지 않는 schema bugfix Delta로 temporal canonical path와 MMS raw/processed digest lineage를 먼저 고친다.
2. runner 비의존 verifier와 target access log, T0–T3 method-discriminating oracle tests를 추가한다.
3. schema-only runner를 다시 실행해 10 panel 모두의 physical-family join, digest algorithm, status rows, numeric 0, protected/staged receipt를 재검증한다.
4. 그 후에도 각 axis의 parent/universe/suppression/mapping/vintage/common-fold evidence가 모두 닫힌 panel만 별도 Sol Delta Lock 후보로 올린다.
5. numeric unlock은 panel/axis 단위로 최소화하고 performance·transfer·joint는 각각 독립 gate를 유지한다.

본 교차검토의 Git-visible 작성 산출물은 이 보고서 하나뿐이다. 재현 명령이 gitignored schema-only output과 execution timestamp를 재생성했지만 numeric artifact는 만들지 않았다. actual numeric·prediction·metric은 열거나 계산하지 않았다.
