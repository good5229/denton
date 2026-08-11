# Phase287 공식 outcome 가용성 최종 감사

## 감사 결론

```text
audit_scope=SCHEMA_AND_ACCESS_ONLY
target_actual_opened=false
performance_output_opened=false
numerical_performance_evaluation_run=false
fixed_city_universe_count=5
H1_independent_outcome_PASS_count=0
PASS_PUBLIC_count=0
PASS_RESTRICTED_ACCESS_count=0
performance_route=NO_ROUTE
final_disposition=NO_GO_PENDING_WRITTEN_SCHEMA_AND_ACCESS_CONFIRMATION
```

현재 공식 증거만으로는 `일반구 × KSIC 중분류 × 기준연도 연간 매출액` actual을 독립 검증에 사용할 수 없다. 공개 KOSIS의 부재와 MDIS/RDC 제한접근 가능성은 서로 다른 상태지만, 어느 쪽도 현재 H1 PASS가 아니다. 따라서 outcome을 열지 않았고 성능 route도 개시하지 않았다.

## 감사 대상 outcome contract

필요한 관측단위는 고정된 도시의 동일 기준연도·동일 KSIC 중분류에서 정확히 두 일반구가 각각 하나의 사업체 소재지 매출 행을 갖는 구조다. 다음 조건이 동시에 성립해야 한다.

- 두 일반구가 해당 연도 공식 통계 지역 dimension의 독립 객체다.
- 두 구가 동일 조사, 동일 모집단, 동일 사업체 단위와 소재지·매출 귀속 규칙을 사용한다.
- 동일 native KSIC revision이거나 사전에 고정한 손실 없는 공통집계가 가능하다.
- 두 구 모두 같은 중분류에 대해 공개 가능 상태이며 suppression, missing, aggregate-only를 0으로 대체하지 않는다.
- reference year, release date, revision date와 provisional/final 상태가 확인되어 동일 vintage로 잠글 수 있다.
- 최소 두 개의 독립 city-year를 값 비열람 상태에서 discovery와 holdout으로 분리할 수 있다.

위 항목 중 하나라도 불명확하면 confirmatory outcome은 FAIL이다.

## 상태 enum

이 감사는 source registry의 다음 enum만 사용한다.

- `PASS_PUBLIC`: 공개 경로에서 exact contract와 사용 가능한 disclosure 상태가 확인됨
- `PASS_RESTRICTED_ACCESS`: 제한접근 경로에서 exact contract와 반출 가능성이 서면 확인됨
- `LIMITED_SUPPRESSION`: 필요한 schema 가능성은 있으나 비밀보호 때문에 완전한 양 구 pair를 보장하지 못함
- `LIMITED_DEFINITION`: 지표·모집단·단위가 target actual과 다름
- `FAIL_NOT_PUBLISHED`: 수집될 수 있으나 요구 교차표가 공표되지 않음
- `FAIL_NOT_COLLECTED`: 필요한 항목 자체를 조사하지 않음
- `FAIL_GEOGRAPHY`: 요구 일반구 공간 수준이 제공되지 않음
- `FAIL_INDUSTRY`: 요구 KSIC 중분류 수준이 제공되지 않음
- `UNKNOWN_REQUIRES_CONTACT`: 공식 문의·승인 전 exact schema 또는 반출 여부를 판정할 수 없음

`UNKNOWN_REQUIRES_CONTACT`와 모든 `LIMITED_*`는 PASS가 아니다.

## 공식 source별 마감

| source family | registry 근거 | 최종 상태 | 마감 근거 |
| --- | --- | --- | --- |
| 공개 KOSIS 전국사업체조사 매출 표 | `OCS-001` | `FAIL_GEOGRAPHY` | 전국은 KSIC 중분류, 시도는 산업 대분류 수준의 매출 공표가 안내되어 일반구 교차가 없다. |
| 공개 KOSIS 시군구별 사업체 구조 표 | `OCS-002` | `LIMITED_DEFINITION` | 일반구 수준의 사업체수·종사자수 표는 target 매출 actual이 아니다. |
| MDIS 전국사업체조사 표준 제공 matrix | `OCS-003` | `FAIL_GEOGRAPHY` | 표준 공개·인가 제공수준은 일반구×중분류 매출의 결합을 확정하지 않는다. |
| 공개 KOSIS 서비스업조사 | `OCS-004` | `FAIL_GEOGRAPHY` | 공개 매출은 시도 수준이며 일부 target 산업 모집단도 완전하지 않다. |
| 공개 KOSIS 광업·제조업조사 | `OCS-005` | `LIMITED_DEFINITION` | 시군구 출하액은 제조업 일부 모집단의 지표이며 전 사업체 소재지 매출과 다르다. |
| 경제총조사 | `OCS-006` | `LIMITED_SUPPRESSION` | 가장 유력한 저빈도 actual 후보지만 일반구·중분류·매출 joint field, pairwise non-suppression, 중복·모집단 처리와 vintage 동등성이 확인되지 않았다. |
| MDIS 이용센터/RDC custom access | `OCS-007` | `UNKNOWN_REQUIRES_CONTACT` | 제한접근 제도는 존재하지만 exact general-gu tabulation과 privacy-reviewed export 승인 여부는 서면 확인 전 알 수 없다. |
| 기업활동조사 | `OCS-008` | `FAIL_GEOGRAPHY` | 기업 단위·시도 코드가 일반구 사업체 소재지 매출 배분을 제공하지 않는다. |
| 포항시 통계연보 archive | `OCS-009` | `UNKNOWN_REQUIRES_CONTACT` | archive 존재만으로 exact 표, 모집단, suppression과 historical vintage를 확정할 수 없다. |
| 전주시 통계조사 안내 | `OCS-010` | `UNKNOWN_REQUIRES_CONTACT` | 매출 수집 설명은 있으나 일반구×중분류 공표·반출 schema가 확인되지 않았다. |
| 안산시 통계 portal metadata | `OCS-011` | `UNKNOWN_REQUIRES_CONTACT` | 두 일반구 구조는 확인되지만 outcome 표의 schema·suppression은 확인되지 않았다. |

포항시의 기준연도 사업체조사 로컬 파일은 시 전체와 두 일반구 workbook 및 KSIC 중분류·사업체수·종사자수·매출·단위가 있는 표 schema가 확인되었다. 그러나 이는 비교도시의 동일표 존재, 조사·귀속 정의, 공식 suppression codebook, historical vintage 또는 독립 holdout을 입증하지 않는다. 따라서 이 schema evidence를 독립 H1 PASS로 승격하지 않는다.

## 공개 부재와 제한접근의 구분

- **공개 부재:** 공개 KOSIS 전국사업체조사 및 MDIS 표준 제공 matrix에서는 요구한 일반구×KSIC 중분류 매출 결합이 확인되지 않았다. 사업체수, 종사자수, 출하액 또는 시도 매출은 대체 actual이 아니다.
- **제한접근 가능성:** MDIS/RDC는 신청·연구계획 심사·이용승인·출력 검토 절차가 있는 공식 경로다. 다만 접근제도의 존재는 exact field 이용이나 집계 반출의 승인과 다르다.
- **현재 판정:** 공개 source는 `PASS_PUBLIC`이 아니고 RDC도 `PASS_RESTRICTED_ACCESS`가 아니다. RDC는 정확한 schema, 대상 연도, 일반구 식별자, KSIC 수준과 disclosure rule을 서면 확인할 때까지 `UNKNOWN_REQUIRES_CONTACT`다.

공개 부재를 곧바로 `FAIL_NOT_COLLECTED`로 해석하지 않는다. 반대로 restricted access 가능성을 actual 가용성 PASS로 해석하지도 않는다.

## 고정 5개 도시 universe

2025Q2 공식 행정구역 metadata를 기준으로 정확히 두 개의 `자치구가 아닌 구`를 가진 ordinary city의 고정 universe는 다음과 같다.

| city | general gu 1 | general gu 2 | 현재 역할 | outcome 상태 |
| --- | --- | --- | --- | --- |
| 포항시 | 남구 | 북구 | target metadata anchor | 독립 H1 PASS 아님 |
| 안양시 | 만안구 | 동안구 | comparison candidate | 동일표 미확인 |
| 안산시 | 상록구 | 단원구 | comparison candidate | 동일표 미확인 |
| 천안시 | 동남구 | 서북구 | comparison candidate | 동일표 미확인 |
| 전주시 | 완산구 | 덕진구 | comparison candidate | 동일표 미확인 |

이 universe는 outcome 값이나 기존 성능이 아니라 동일 vintage의 행정구조 metadata로 고정했다. 현재 exactly-two-general-gu 조건은 공간 후보 gate만 통과한 것이다. 기준연도별 경계, 통계표 안의 두 일반구 object, 동일 모집단과 동일표는 별도 확인 대상이다. 다섯 도시 중 표가 쉽게 보이는 도시만 사후 선택하거나 universe를 확장·축소하지 않는다.

## H1을 막는 결합 gate

1. **Geography:** 부모 시 행이 아닌 두 일반구 코드가 동일 표의 독립 지역행이어야 한다.
2. **Population:** 조사대상, 사업체 단위, 본점·지점 처리, 소재지 및 매출 귀속 규칙이 같아야 한다.
3. **KSIC:** 같은 native revision을 우선하며, one-to-many·many-to-one·scope change를 임의 가중 분할하지 않는다.
4. **Suppression:** 같은 중분류의 두 구가 모두 `published`여야 한다. 한쪽이 suppressed, missing 또는 aggregate-only이면 share를 생성하지 않는다.
5. **Vintage:** reference period, release, revision, provisional/final과 역사 경계 효력일을 함께 잠가야 한다.
6. **Independence:** 값 비열람 상태에서 최소 두 city-year를 고정하고 discovery와 holdout을 분리해야 한다.

현재 이 결합 gate를 모두 통과한 source가 없으므로 `H1_independent_outcome_PASS_count=0`이다.

## Outcome blindness와 성능 route

- 이 감사에서는 공식 target cell, 기존 baseline·candidate output, 오차 또는 성능값을 열거나 기록하지 않았다.
- 열람 범위는 문서, schema, 공식 metadata, 접근정책, 행정구조, KSIC와 suppression 규칙 및 registry 상태다.
- availability count도 아직 기관으로부터 받지 않았으며 actual을 요청하거나 다운로드하지 않았다.
- H1 PASS가 없으므로 candidate 생성, split 선택, metric 계산, route pivot, final cube 연결은 허용되지 않는다.
- Phase287 최종 상태는 `no-performance-route`이며 BuildingHUB 보완은 별도의 data-quality fix일 뿐 outcome 가용성을 바꾸지 않는다.

## 재개 조건

다음 한 단계만 허용한다: 국가 통계기관/MDIS-RDC에 schema-only 서면 문의를 보내 exact contract와 value-blind availability count, disclosure rule을 확인한다. 아래가 모두 서면 확인될 때만 새 hard-gate review를 연다.

- 고정 5개 도시 universe에 같은 질의가 적용됨
- 기준연도별 두 일반구 식별자와 역사 경계가 제공됨
- 동일 모집단의 KSIC 중분류 연간 매출 field와 단위가 존재함
- suppression·missing·aggregate 상태가 명시되고 잔차복원 없이 양 구 pair를 판단할 수 있음
- release/revision/provisional-final metadata와 파일 provenance를 고정할 수 있음
- 최소 두 독립 city-year가 privacy review 후 이용·반출 가능함

하나라도 충족하지 않거나 답변이 불명확하면 H1은 계속 FAIL이며 numerical evaluation은 중단 상태를 유지한다.

## 근거 snapshot

| evidence | SHA-256 |
| --- | --- |
| `reports/phase287_agent_council/final_route_decision.md` | `bc123997a402f9bae255a6a27cf7af2f1a3c8cace65a80f2fb826266d35b2429` |
| `reports/phase287_agent_council/round_0/official_outcome_scout.md` | `972f8c097f6be77055405f446913a8d346f99e0c6ca4dc7a124b33ee421c85d6` |
| `reports/phase287_agent_council/round_0/spatial_ksic_crosswalk_auditor.md` | `849fb7c7768426647f068e84ca88d963a0fb8b0e6994171817d2bcf4f20799e3` |
| `reports/phase287_agent_council/cross_reviews/official_outcome_scout__on__spatial_ksic_crosswalk_auditor.md` | `273034dcfb4e48984b6358b2a6413b37c9b8caa77ec1d8939a8edcc32ba7970b` |
| `reports/phase287_agent_council/cross_reviews/spatial_ksic_crosswalk_auditor__on__official_outcome_scout.md` | `1baaf1cc4c1cbf0c5131c2d2398374ea36d8b0c9ff9aa6bcccae554b328b02e0` |
| `data/processed/phase287_outcome_source_registry.csv` | `2d91366d10d9afc6d8a1a062319fd6c70ebad4b7fa347f7cff01f8866bd39fc7` |
| `data/processed/phase287_city_eligibility_registry.csv` | `93760dc804f9231dabc1c1a57ad6dfcc4e23680e2506ac96c5c44547f135bb69` |
| `data/processed/phase287_source_ledger.csv` | `34fea4e64bf1a7916365d182d79c73d7f0a77351cd4240391d60d422c8d977cd` |
| `reports/phase287_preregistration.md` | `166d004c3adc1450f67c3b800848e5d947fd6032ccb35dd7d49cce5c0dcb8299` |

이 hash는 본 감사가 참조한 local byte snapshot을 식별할 뿐, 공식기관의 향후 회신이나 미확인 source를 인증하지 않는다.
