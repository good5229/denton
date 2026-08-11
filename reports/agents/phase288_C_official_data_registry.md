# 역할

Phase288 Round 0 `official_data_and_web_evidence_scout`로서 F41 종합건설과 F37 하수처리 경로의 공식 자료만 우선 탐색하고, reference period·release/revision·retrieval·vintage·공간귀속·산업범위·라이선스·local raw·SHA-256을 고정했다. 독립 actual은 영구 부재로 동결했으며 MDIS/RDC 재문의, 외부 문의 발송, actual 열람, 성능수치 계산, Phase279/final cube 변경을 하지 않았다.

## 현재 사실

- 브랜치: `codex/pohang-phase288-no-actual-proxy-evidence`.
- GitHub Issue·backlog entry: 이 agent에게 제공되지 않음. 상위 `AGENTS.md`가 가리키는 `docs/index.md`는 이 저장소에 없어 Goal attachment 전체 2,060행을 authoritative task page로 사용했다.
- 다른 Phase288 memo는 열지 않았다. 기존 worktree의 관련 없는 staged/unstaged 변경도 수정하거나 stage하지 않았다.
- 검색·열람일: 2026-08-11 KST. 핵심 raw는 `data/raw/phase288_official_data_registry_20260811/`에 새로 보존했으며 Phase287 raw를 덮어쓰지 않았다.
- Source ledger: `data/processed/phase288_source_ledger.csv` 8개 source, Goal §7.1의 17개 필수 필드가 모두 존재한다.
- 독립 actual 행 0, accuracy metric 0, prediction 0이다.

## 확인된 증거

| route | 공식 source | 확인된 직접 필드·의미 | 공간·시점 판정 | 사용 판정 |
| --- | --- | --- | --- | --- |
| F41 | 국토교통부 BuildingHUB 건축인허가 API | `mgmPmsrgstPk`, `archGbCdNm`, `totArea`, `archPmsDay`, `realStcnsDay`, `useAprDay`, `crtnDay`, `platPlc`, 법정동 코드. 세움터에서 생성된 허가 행정정보이며 기존 시스템에서 BuildingHUB로 전환하면서 PK가 바뀌었다고 공식 명시한다. | 수행지 대지 귀속은 가능하지만 API는 월간 갱신 current snapshot이다. 포털 시간범위는 공란이고 historical as-of release/revision archive는 확인되지 않았다. | `current_snapshot_retrospective_reconstruction`; 허가·착공·사용승인 건수/연면적 shadow에만 제한 사용. |
| F41 | 조달청 나라장터 계약정보 API | 공사 총계약금액·금차계약금액·계약일·계약기간, 변경이력, 삭제이력. | 공공조달 계약 register다. 발주/계약기관·업체는 수행지가 아니며, 캡처된 operation에 구조화 수행지 geometry/주소가 없다. | 계약금액 source는 존재하나 구 귀속 hard gate FAIL. 기성·준공 actual로 해석 금지. |
| F41 | 포항시 계약정보공개 공사대금지급 | 관서명, 계약명, 업체명, 지급구분, 지급액, 지급일. 2026-08-11 live page는 19,489건을 표시했고 준공금·노무비 등 지급유형을 노출했다. | 포항시가 발주한 공사만 포함한다. 계약명에 장소가 포함될 수 있지만 구조화 공식 수행지 필드는 아니며 historical release/revision lineage도 없다. | 수행지 연결키가 추가될 때까지 discovery-only. 민간공사·다른 공공발주기관을 포괄하지 않는다. |
| F41 | 국가데이터처 국내건설수주동향조사 방법론 | 전국 공공/민간 및 토목/건축 수주액 공표 구조. | 전국 상위축이며 구 단위 수행지 자료가 아니다. 수주는 기성·준공이 아니다. | 정의·상위축 benchmark 후보만 허용. |
| F37 | 한국환경공단 공공하수처리시설 연파일 | 2015~2024 시설용량, 실제 유입하수량, 방류량, 처리단계별 유량, 운영 속성. 연간 갱신. | 시설 소재지는 처리시설 위치일 뿐 하수 발생지/서비스권역이 아니다. | 유량 activity history로 보존하되 service mapping 전 share 산출 금지. |
| F37 | 국가하수도정보시스템 GIS | 2026-08 현재 549개 처리구역 서비스, `egis:SWL_AODP_AS` 처리구역 layer와 `V_OM_MS_VW` 시설 view. browser에서 포항 시설 current detail로 처리용량 232,000 t/일, 처리인구 461,845명을 확인했다. | 공식 페이지는 일부 지역만 제공하며 정비계획상 계획구역이 실제와 다를 수 있고 법적효력이 없다고 경고한다. 공개·재현 가능한 포항 polygon package, vintage, license, 남/북구 service fraction은 확보하지 못했다. | Route B hard gate FAIL. current interactive map을 historical polygon 또는 service fraction으로 승격하지 않는다. |
| F37 | 포항시 하수처리장 현황 | 단계별 처리용량·공사기간·사업비·수혜인구. 페이지 합계 287.6천 t/일, 수혜인구 514.2천명. | 페이지 기준일·revision이 없고 시설 위치/프로젝트 현황이지 서비스-origin mapping이 아니다. | 시설 계보 discovery에만 사용. |
| F37 | 하수도통계 방법론 | 하수처리인구는 공공하수도(마을하수도 포함) 처리구역 내 거주인구라는 정의. | 시설주소 인구가 아니다. | 정의용 only. |

F41 coverage 결론은 다음과 같다.

- 계약금액: 조달청 공식 API에서 확보 가능.
- 기성·준공 지급액: 포항시 발주 공사에 한해 live register에서 지급유형별로 확인 가능.
- 공공/민간 및 건축/토목 분할: 공식 전국 통계 공표 구조는 존재하지만 Pohang 일반구 수행지 미시자료와 결합되지 않는다.
- 하나의 공식 source에서 `공사 수행지 × 연도 × 계약/기성/준공 × 공공/민간 × 건축/토목 × F41/F42`를 동시에 충족하는 경로는 확보하지 못했다.

F37 coverage 결론은 다음과 같다.

- 시설별 유입·방류 annual history는 존재한다.
- 처리인구 정의와 current facility value는 존재한다.
- 공식 남구·북구 service fraction, legally/reproducibly downloadable service polygon, origin-flow meter table, 역외유입, 시설 통폐합/처리구역 변경 crosswalk는 확보하지 못했다.

라이선스는 공공데이터포털의 BuildingHUB·나라장터·한국환경공단 파일에 대해 `이용허락범위 제한 없음`을 확인했다. 국가하수도 GIS와 포항시 live pages의 geometry/재배포 조건은 캡처 화면에서 확인하지 못했으므로 원문 보존과 내부 evidence registry 외 재배포를 승인하지 않는다.

## 불확실한 가정

- BuildingHUB의 `crtnDay`가 event의 원시 발생일이나 revision effective date라는 가정은 근거가 없다. 이는 레코드 생성일 필드일 뿐이며 historical vintage를 만들지 않는다.
- 계약명 텍스트에 포함된 지명을 공사 수행지로 간주하는 것은 아직 공식 구조화 attribution rule이 아니다.
- 포항시 공사대금지급 register의 19,489건이 특정 기간의 완전한 모집단이라는 completeness statement는 확인되지 않았다.
- 국가하수도 GIS의 current polygon이 2015~2024 각 연도의 처리구역과 동일하다는 가정은 금지한다.
- 포항 시설 현재 처리인구 461,845명과 포항시 undated 수혜인구 514.2천명의 차이는 reference date·정의·시설범위 차이일 수 있으나 이번 evidence로 설명할 수 없다.
- K-eco 초기 연도의 `처리량`과 이후 `방류량`이 동일 의미라는 가정은 허용하지 않는다.

## 치명적 위험

- 수행지, 발주기관 주소, 계약상대자 주소, 시설주소, 서비스권역을 혼동하면 남구·북구 귀속이 구조적으로 잘못된다.
- 공공 계약·지급액은 민간 건설을 누락하며, 건축/토목 및 F41/F42의 구조화 분리가 없으면 F41 전체 activity로 과대해석된다.
- 계약금액은 stock/commitment이고 기성·준공 지급액은 flow지만 선금·노무비·변경계약·다년도 공사와 연결하지 않으면 중복 또는 시점 오류가 생긴다.
- BuildingHUB PK 변경과 current monthly revision 때문에 현재 snapshot을 historical as-of predictor로 부르면 revision leakage 위험이 있다.
- 국가하수도 GIS는 공식 사이트 자체가 부분 coverage·계획구역·비법적효력을 경고한다. current point-in-polygon 결과만으로 공식 service fraction을 생성할 수 없다.
- raw QA에서 포항 계약정보의 print-PDF는 161 KiB이지만 PDF page tree가 0 pages로 판정됐다. 동일 내용의 valid HTML을 별도로 보존해 ledger에는 HTML SHA만 사용했다. KDI 접근 공고 URL은 117-byte 차단 안내만 반환해 substantive evidence로 사용하지 않았다.

## 추천 경로

- Route A: `GO_WITH_LIMITATION_FOR_SOURCE_COLLECTION`, 아직 일반구 shadow allocation hard gate는 미충족. BuildingHUB 대지 기반 건축 event는 별도 current-snapshot scenario로 유지할 수 있다. 조달청 계약과 포항시 지급 register는 공식 수행지 키를 확보하기 전 구 배분에 사용하지 않는다.
- Route B: `FAIL / blocked_by_missing_spatial_attribution`. current GIS가 존재하더라도 official downloadable Pohang service polygon 또는 공식 남·북구 fraction과 historical vintage가 없으므로 share 계산을 시작하지 않는다.
- Council 선택에는 Route C 또는 Route A의 BuildingHUB-only 제한 shadow가 가장 방어적이다. 어떤 경우에도 baseline/final cube 숫자는 유지한다.
- source ledger의 `use_decision`을 hash-lock 대상 source-selection input으로 사용하고, `EXCLUDE_FROM_GU_ALLOCATION` 또는 `FAIL_ROUTE_B_HARD_GATE` source를 구현자가 임의 승격하지 않도록 한다.

## 필요한 신규 데이터

F41 재개조건:

- 공사 수행지의 구조화 주소/geometry와 계약·변경·기성·준공 공통 연결키.
- 지급일 기준 당해연도 기성액·준공액과 선금·노무비·취소/환수 구분.
- 민간/공공, 건축/토목, 원도급/하도급, F41/F42 공식 분류.
- historical release/revision/effective timestamp와 동일 release 재현 archive.

F37 재개조건:

- 포항 시설별 공식 처리구역 polygon 원본과 기준연도·고시/정비계획 버전·이용조건.
- 시설×남구·북구 공식 service fraction 또는 관로/유량계 기반 발생지 귀속표.
- 처리인구·하수발생량·역외유입/유출, 시설 통폐합, 처리구역 변경의 연도별 crosswalk.
- polygon completeness, unassigned/multiassigned 처리, 경계 유효기간을 검증할 공식 metadata.

## 즉시 중단 조건

- 시설주소·시설용량·인구/면적 임의가중으로 F37 share를 만들려는 경우.
- 발주기관·계약상대자 주소 또는 계약명 텍스트만으로 F41 수행지를 확정하려는 경우.
- BuildingHUB current snapshot 또는 국가하수도 current polygon을 historical vintage로 부르는 경우.
- 공공 계약금액을 민간 포함 F41 매출 또는 기성으로 해석하는 경우.
- actual 확보 재문의, inquiry 발송, actual 기반 metric/threshold/weight 선택, final cube 수정이 제안되는 경우.

## 참고문헌·공식자료

1. 국토교통부, [건축HUB 건축인허가정보 서비스](https://www.data.go.kr/data/15136267/openapi.do), retrieved 2026-08-11.
2. 조달청, [나라장터 계약정보서비스](https://www.data.go.kr/data/15129427/openapi.do), retrieved 2026-08-11.
3. 포항시, [계약정보공개시스템 공사대금지급](https://contract.pohang.go.kr/contract/payment/construction), retrieved 2026-08-11.
4. 국가데이터처, [국내건설수주동향조사 통계정보보고서](https://kostat.go.kr/boardDownload.es?bid=12030&list_no=351197&seq=4), retrieved 2026-08-11.
5. 한국환경공단, [공공하수처리시설 현황](https://www.data.go.kr/data/3073222/fileData.do), retrieved 2026-08-11.
6. 한국환경공단 하수도정보시스템, [우리 동네 하수도](https://www.hasudoinfo.or.kr/egis/public/myTownHasudo.do), retrieved 2026-08-11.
7. 포항시, [하수처리장 현황](https://pohang.go.kr/dept/contents.do?mid=0201020000), retrieved 2026-08-11.
8. 국가데이터처, [하수도통계 통계정보보고서](https://mods.go.kr/boardDownload.es?bid=12030&list_no=351166&seq=4), retrieved 2026-08-11.
