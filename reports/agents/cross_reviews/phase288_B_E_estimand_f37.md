# Cross-review

이 검토는 B의 estimand·construct 논리와 E의 F37 서비스권역 감사를 상호 대조한다. 두 메모는 시설 소재지, 하수 발생지·서비스권역, 처리시설 활동, 운영 사업체 소재지와 청구 소재지를 구분하고, 현재 공식 일반구 service fraction이 없다는 점에서 합의한다. 현재 Route B의 numeric mapping은 공간귀속 hard gate 실패로 중단해야 한다. 또한 그 gate가 나중에 해소되더라도 발생지·처리 activity를 생산자 사업체 소재지의 F37 매출로 바꾸는 별도 생산단위·화폐 bridge가 필요하다.

## 사실과 추론이 섞인 부분

- E가 보고한 14개 시설의 mapping 실패와 service fraction 공란은 보존된 Phase286 감사 범위의 관측 사실이다. 이를 포항시 또는 다른 공식기관 어디에도 처리구역·fraction이 존재하지 않는다는 결론으로 확대할 수 없다. 정확한 표현은 `감사한 공개 원천에서 재현 가능한 공식 공간 package를 확보하지 못함`이다.
- E가 2015~2016 `처리량`과 이후 `방류량`을 구분한 것은 raw header에 근거한 보수적 판정이다. 두 변수가 물리적으로 반드시 다르다는 사실까지 확인한 것은 아니다. 공식 정의서가 없으므로 동일시도, 상이성 단정도 하지 않고 원열을 분리 보존해야 한다.
- K-eco의 유입·처리·방류 값은 해당 시설 물리 activity에 대한 공식 관측이다. 그러나 관측 시설 운영이 모두 KSIC F37 생산으로 분류되고, 관측량이 F37 산업 전체 output을 포괄한다는 판단은 별도 사업체·산업 mapping 없이는 추론이다.
- 포항시 수혜인구 표가 공식 수치라는 사실과 그것이 연도별 일반구 service fraction의 분모라는 판단은 다르다. 기준시점·중복제거·발생지 분해가 없으므로 현재 mapping weight로 쓸 수 없다.
- B가 service-area geography를 소비·발생 측 공간으로, target을 생산자 소재지로 구분한 논리는 공식 환경경제계정의 물리·화폐 흐름 구분과 일치한다. 다만 모든 시설 운영·청구 구조가 같은 방향으로 어긋난다고 수치화할 자료는 없다. mismatch의 방향과 크기는 식별되지 않았다.
- E가 시설명 출현·소멸을 lineage 변화의 신호로 본 것은 합리적 진단이지만 통폐합·승계 사실은 아니다. 공식 crosswalk 전에는 `lineage unknown`으로 유지해야 한다.

## 누락된 공식자료

- 연도별 또는 유효기간이 있는 시설 처리구역 polygon, 시설×남구·북구 공식 service fraction, 혹은 발생지 유량계→시설 귀속표 중 최소 하나가 필요하다.
- service polygon을 쓸 경우 시설 ID, 관로·펌프장·유량계 ID, 일반구 경계판, 중첩·경계횡단·미서비스 지역 처리규칙, 유효시작/종료일이 함께 필요하다.
- 유입·처리·방류의 연도별 공식 정의, 단위, 일평균/기간합계, 계측 위치, 결측·보정·정정 규칙이 필요하다. 2015~2016과 이후 열을 잇는 공식 semantic crosswalk도 없다.
- 시설 신설·증설·폐쇄·명칭변경·분기·통합, 처리구역 이전, 관로변경을 동일 ID 체계로 잇는 facility lineage가 필요하다.
- 역외유입, 침입수·우수, 분뇨·축산·침출수 등 연계처리, 시설간 이송·재처리의 발생지와 물량 ledger가 필요하다.
- 시설별 운영자 사업체/local unit ID, 유효시점 소재지·KSIC, 본부/시설/위탁운영 관계가 없어 facility activity를 F37 생산 사업체에 귀속할 수 없다.
- 물량을 서비스 생산·매출과 연결하려면 고객군별 부과량·요율, 정액/종량, 청구·수납, 보조금·위탁비, 회계기간 및 생산 사업체별 귀속 규칙이 필요하다.
- 목표 통계의 조사단위·소재지·매출 정의와 기업→사업체 배분 메타데이터가 없어 producer bridge를 평가할 최종 기준도 불완전하다.

## 공간·시점·산업 정의 오류

- **공간:** 시설 점 위치는 처리구역이나 하수 발생지와 같지 않다. 처리구역도 다시 운영 사업체 소재지와 같지 않다. 따라서 `시설주소→일반구`, `service area→producer establishment` 두 shortcut을 모두 차단해야 한다.
- **경계횡단:** 한 처리구역이 남·북구에 걸치거나 유량이 경계를 넘어 이동하면 polygon 면적만으로 fraction을 만들 수 없다. 공식 발생량·유량 weight 또는 공식 fraction, 다중귀속 처리규칙이 필요하다.
- **시점:** 연말 reference period, 포털 등록·수정일, 회수일, 실제 service period, 시설·관로 변경 유효일을 분리해야 한다. 2026년에 회수한 과거 기준연도 파일은 당시 공개된 as-of vintage가 아니다.
- **열 의미:** 2015~2016 `처리량`을 이후 `방류량`으로 rename하거나 하나의 연속열로 결합하면 raw semantics를 바꾼다. 2018에만 명시된 단위를 다른 연도에 소급하거나 일평균을 연간총량으로 간주해서도 안 된다.
- **산업:** 공공하수처리시설의 물리량이 곧 KSIC F37 사업체 매출 모집단은 아니다. 자체처리, 위탁운영, 본부/시설 분리, F36·F38 또는 부수활동, 비관거·민간 처리의 포함 여부를 판정해야 한다.
- **물질흐름:** 유입·처리·방류를 서로 다른 독립 생산량으로 더하면 같은 물질흐름을 중복 계산한다. 시설간 이송과 재처리도 lineage 없이 시설 합계를 변화량으로 해석할 수 없게 한다.
- **조성 단위:** 남·북구는 한 연도·한 산업의 2-part composition이다. 시설 행이나 두 구를 독립 반복표본으로 늘려 evidence를 과장할 수 없다.

## 실행 불가능한 제안

- 현재 service fraction, 재현 가능한 polygon overlay, 발생지 유량계 귀속표가 모두 없으므로 일반구별 유입·처리·방류 share를 계산할 수 없다. 시설주소, 용량, 수혜인구, 인구·면적 가중은 대체 mapping이 아니다.
- 공간 mapping이 없으므로 정상 mapping과 시설주소 shortcut, label permutation, 경계 perturbation을 비교하는 V7도 실제 포항 자료에서는 실행할 수 없다. shortcut만 계산해 placebo처럼 제시하는 것은 금지해야 한다.
- 시설·처리구역 lineage가 없으므로 장기 trend, event validation, t-2~t+1 비교에서 변화가 물리 activity인지 시스템 개편인지 식별할 수 없다.
- 연도별 열 정의·단위가 이어지지 않으므로 2015~2024 단일 flow series, source-pair convergence, scenario envelope를 만들 수 없다. 유입과 방류가 같은 시설계보에서 파생되므로 둘을 독립 source 둘로 세어서도 안 된다.
- 공식 공간 package가 확보되더라도 polygon 면적 overlay만으로는 발생량 fraction이 되지 않는다. 경계횡단 관로가 있는 경우 유량 weight 또는 공식 fraction이 없으면 numeric mapping을 재개할 수 없다.
- service-origin activity가 구성돼도 운영 사업체와 청구·매출 bridge가 없으면 producer-location F37 sales proxy나 final sidecar의 shadow 매출 범위로 만들 수 없다.
- E가 제안한 “한 개 versioned spatial package”가 polygon, 경계횡단 유량/fraction, lineage를 모두 포함해야 한다는 계약은 바람직한 최소 bundle이지만, 실제 공식 배포가 여러 package로 나뉠 수 있다. 파일 하나라는 형식보다 공통 stable ID·유효기간으로 재현 가능하게 결합되는지가 gate여야 한다.

## 과대주장 가능성

- `14/14 FAIL`은 현재 mapping audit의 결과이지 공식 공간자료의 영구 부재를 증명하는 수치가 아니다. 자료 존재 여부와 이번 공개 수집의 미확보를 구분해야 한다.
- K-eco 시설 activity의 completeness와 provenance가 좋아도 service-origin geography, F37 산업 coverage, 생산자 소재지, 화폐 bridge는 자동으로 개선되지 않는다.
- 처리구역 polygon이나 공식 fraction 확보를 Route B 전체 GO로 표현하면 안 된다. 그것은 service-area activity mapping gate만 해소하며 producer/billing construct gate는 남는다.
- 유입·방류·처리인구가 같은 방향을 보여도 공통 시설규모·관로·계측체계 때문에 생긴 method dependence일 수 있다. target sales convergence나 복수 independent proxy 확보로 해석할 수 없다.
- 시설 증설·폐쇄 event에 flow가 반응하는 것은 facility activity의 정합성 증거일 뿐 일반구 사업체 매출을 검증하지 않는다.
- evidence grade가 높아져도 그 등급은 source·mapping·vintage·construct 투명성에 관한 것이며 목표 매출의 성능 등급이 아니다.

## 수정된 권고안

- **현재 Route B hard-gate 판정:** 공식 service fraction, 유효기간·시설 ID가 있는 처리구역 mapping, 발생지 유량계 귀속 중 어느 것도 확보되지 않았다. numeric mapping과 validation battery를 실행하지 않고 `blocked_by_missing_spatial_attribution`으로 판정한다.
- 현 단계에서는 K-eco 연파일의 provenance, raw header 의미, facility lineage gap, spatial attribution 공란을 source/evidence registry에만 보존한다. 남·북구 scenario, shadow 범위, source blend를 만들지 않는다.
- 단일 bounded 재개 행동은 “파일 하나”를 고집하는 검색이 아니라, 공통 facility ID와 유효기간으로 결합 가능한 공식 versioned spatial bundle의 확보 가능성을 판정하는 것이다. bundle은 (1) service polygon과 발생지 유량 weight 또는 (2) 공식 시설×남·북구 fraction 중 하나, 그리고 시설·처리구역 lineage를 포함해야 한다. 외부 문의는 발송하지 않는다.
- 공간 gate가 통과하면 먼저 estimand를 `wastewater generation/service-area activity share`로 동결하고, 시설주소 shortcut·경계횡단·역외유입·lineage·단위 민감도를 검사한다. 이를 생산자 소재지 F37 매출로 호칭하지 않는다.
- 이후 별도의 운영 사업체/local unit와 청구·회계 bridge가 없으면 target-sales 경로는 `route_rejected_by_construct_mismatch`로 남긴다. 즉 공간 차단 상태의 해소가 곧 target bridge 해소는 아니다.
- 현재 baseline과 final cube 수치는 그대로 유지하며, Route B가 제공할 수 있는 것은 공간귀속 실패 이유, 원천 계보, 필요한 신규 변수와 명시적 재개조건뿐이다.
