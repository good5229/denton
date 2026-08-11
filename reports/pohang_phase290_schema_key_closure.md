# 포항 Phase290 schema key closure — batch 2

## 실행 계약

기존 processed CSV에서 key column과 `value` 문자열의 lexical class만 읽었다. `value`를
숫자로 변환·저장·집계하지 않았고 actual 합계, 비율, model fit, prediction, metric을 만들지
않았다. `numeric-like`는 정규식 분류 건수일 뿐 값 또는 성능 통계가 아니다. legacy16은
사용하지 않았고 모든 route의 `numeric_gate`는 `BLOCKED_SOL_DELTA_REQUIRED`이다.

## Spatial GRVA

- exact expanded key hash: `11c8e9bedbe090364201f2d6315ced50ed904894416ee1db29f4de03ca18e88a`
- source-region parent와 sigungu child key가 2019–2023에 함께 고정된 잠재 LOPO outer:
  `5`, 잠재 inner: `4`
- parent status: `EXPLICIT_PARENT_ALL_YEARS_FOR_5_REGIONS`
- `-` token: `237`; visible/numeric-like support:
  `17622`
- stable subset은 식별됐지만 full official universe나 실질 연쇄가격 가산성은 입증하지
  않았으므로 visible-subcomposition 입력에 한정한다.

## MMS spatial/industry

- spatial exact key hash: `f2b12e5b460312bec61514420282dbdf894c14919e716466cc30147b12364684`
- Pohang industry exact key hash: `6587956bd8110a44ba6d0518885daf041cac9a7188e15aba0d2c18a0771e8ecf`
- national industry exact key hash: `f2b12e5b460312bec61514420282dbdf894c14919e716466cc30147b12364684`
- official metadata L2 count와 processed T06/middle key는 29개로 일치하며 2020–2023 bridge와
  2024 L2 code/name은 identity이다. L2에서 many-to-one은 발견되지 않았다.
- explicit `C`/`T06` parent row: `MISSING_EXPLICIT_C_T06`
- `X`는 suppression token으로만 세었고 0으로 바꾸지 않았다. region-year별 지원 및 token
  class는 key manifest의 `REGION_YEAR_SUPPORT` 행에 기록했다.
- official L2 key universe와 2024 L2 identity는 Sol delta 입력으로 제출할 수 있으나,
  explicit same-universe parent 부재와 suppression 때문에 numeric unlock은 불가하다.

## Temporal

- exact expanded key hash: `83f81df56fe86c8ca3b79543f11f7cf43444e92fd9d512822f45654fcce7bd83`
- complete 4-quarter blocks: `2618`; incomplete blocks:
  `0`; duplicate keys: `0`
- annual=sum-quarter는 grouping key가 존재한다는 것만 확인했으며 equality 계산은 하지 않았다.
- 전국 및 경북의 same-activity quarter key가 대응하므로 national-excluding-target indicator의
  key 구조는 가능하지만 subtraction은 실행하지 않았다.
- physical source family label은 1개다. 잠재 prereg outer는
  `7`, 최소 inner origin은
  `2`이며 실제 fold나 성능 결과가 아니다.

## Sol delta 입력 status

`LIMITED / NUMERIC BLOCKED`. 이번 batch는 exact key hash, support, duplicate, suppression-token,
boundary/code mapping 및 potential fold-count receipt만 닫았다. parent-value identity,
suppression 처리, annual equality, 외부 indicator 수치 생성, 모든 model/metric은 후속 Sol lock이
명시적으로 허용할 때까지 금지한다.
