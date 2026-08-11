# 역할

Agent C — `official_outcome_scout`의 Round 0 독립 조사다. 목표는 **일반구 × KSIC 중분류 × 기준연도 연간 매출액**이라는 outcome contract의 존재·정의·접근경로만 확인하는 것이다. 대상 cell 값, 기존 오차, 성능 수치는 열람·다운로드·기록하지 않았다.

- Branch: `codex/pohang-phase287-evidence-recovery`
- Issue/backlog: 별도 번호가 제공되지 않았다. 이 memo와 registry가 최소 작업기록이다.
- 지침: 상위 `AGENTS.md`를 읽었고, 안내된 `docs/index.md`는 현재 worktree에 없어 부재를 기록한다.
- 조사일: 2026-08-11 KST
- Outcome-blind 범위: 공식 사이트의 표 제목, 조사설명, 접근정책, 행정구역·KSIC 수준, 비밀보호 규칙만 확인했다. 원표 cell·마이크로데이터·기존 Phase279 결과는 열지 않았다.

## 확인한 사실

1. **공개 KOSIS 전국사업체조사 매출 표는 필요한 일반구 교차를 제공하지 않는다.** 통계청의 KOSIS 공식 답변은 전국사업체조사 매출액을 전국에서는 산업중분류, 시도에서는 산업대분류까지만 제공한다고 명시한다. 따라서 포항 남구/북구 또는 비교도시의 일반구 단위 매출 actual을 공개 KOSIS 표에서 만들 수 없다.  
   근거: [KOSIS 공식 답변](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=20925)

2. **일반구까지 내려가는 공개 전국사업체조사 표는 사업체수·종사자수용이지 매출 actual용으로 확인되지 않았다.** 통계청은 시군구별 산업세세분류 현황을 사업체수 확인 경로로 안내하면서, 서비스업 매출은 시도 단위만 제공한다고 별도로 설명한다.  
   근거: [KOSIS 공식 답변](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=20845)

3. **MDIS 전국사업체조사는 매출액을 보유하지만, 공식 교육자료의 제공수준 행렬상 일반구 × 중분류 매출 교차는 확인되지 않았다.** 해당 자료는 소재지·산업분류·연간매출액을 조사하며 매출액 제공은 기준연도 2016년부터 가능하다. 그러나 매출액의 제공수준은 공공용에서 전국×중분류 및 시도×대분류, 인가용에서 시도×중분류로 명시되어 있다.  
   근거: [MDIS 사업체 통계 교육자료](https://mdis.kostat.go.kr/data/MDIS_aducation%28focus_of_business%29.pdf)

4. **경제총조사는 사업체 단위, 매출 부가가치세 제외의 연간 영업수입 정의, 시군구·KSIC 수준 metadata를 가진 유력한 저빈도 후보이다.** 다만 5년 주기이고, 필요한 결합 수준에서 공개/인가용 항목이 동시에 제공되는지와 실제 mask 비율은 값 열람 전 metadata 및 담당부서 확인이 필요하다. 경제총조사 마이크로데이터는 광업제조업 부분의 중복계산 가능성도 공식 문서에 명시되어 있어 모집단·중복처리 계약이 필요하다.  
   근거: [MDIS 사업체 통계 교육자료](https://mdis.kostat.go.kr/data/MDIS_aducation%28focus_of_business%29.pdf)

5. **비밀보호는 실제 hard gate다.** 통계청은 경제총조사에서 사업체 수가 매우 적은 셀은 사업체 수 이외 항목을 마스킹한다고 공식 설명한다. 그러므로 “데이터가 존재한다”는 사실만으로 일반구×중분류 매출 panel이 완성된다고 볼 수 없다.  
   근거: [KOSIS 경제총조사 비밀보호 설명](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=24187)

6. **서비스업조사 공개표는 시도 단위다.** 또한 통계청 답변은 연구개발업이 서비스업조사에서 제외됨을 밝히므로, 공개 서비스업 표는 일반구 geography와 특정 target industry 모두에서 완전한 outcome이 아니다.  
   근거: [KOSIS 공식 답변](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=20925), [서비스업조사 안내](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=20845)

7. **광업·제조업조사는 시군구×산업 표가 있지만 target sales와 같은 정의가 아니다.** 종사자 수 기준이 있는 광업·제조업 사업체의 출하액은 제조업 부문의 지표이며, 전체 사업체 매출액과 같지 않다. 이는 KSIC C 중 일부의 외부 진단 또는 제한된 sub-outcome 후보일 수 있으나 Phase279와 동일한 전 산업 사업체 소재지 매출 outcome을 대체할 수 없다.  
   근거: [KOSIS 공식 답변](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=16800), [시군구 표 안내](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=23408)

8. **MDIS 이용센터(RDC)라는 제한접근 경로는 실제로 존재한다.** 사전 신청·연구계획 검토·이용승인·이용센터 예약 절차가 공식 안내되어 있다. 그러나 이 경로가 요청한 일반구×중분류×매출 집계의 반출을 승인하는지, mask 후 최소 두 독립 city-year가 남는지는 확인되지 않았다. 이는 “공개 부재”와 “제한접근 가능성”을 구분해야 하는 이유다.  
   근거: [MDIS RDC 이용안내](https://mdis.kostat.go.kr/data/RDC_guide.pdf)

9. **비교도시의 공간 구조 후보는 outcome-blind metadata로만 좁혔다.** 포항(남구·북구), 안산(상록구·단원구), 안양(만안구·동안구), 전주(완산구·덕진구)는 현재 공식 시 웹페이지에서 각각 두 일반구 구조를 확인했다. 이는 도시 선택이나 holdout 지정이 아니라, 동일 2-part composition을 만들 수 있는지의 구조적 후보 목록이다. 과거 경계·코드 안정성은 Agent H의 별도 audit 전에는 PASS가 아니다.  
   근거: [포항시 행정구역](https://bis.pohang.go.kr/portal/contents.do?mid=0402050000), [안산시 현황](https://ansan.go.kr/www/common/cntnts/selectContents.do?cntnts_id=C0001097), [안양시 일반현황](https://m.anyang.go.kr/main/contents.do?key=280), [전주시 행정구역](https://www.jeonju.go.kr/wansangu/index.9is?contentUid=ff8080818990c349018acafad5dc28f2)

10. **지자체 통계연보는 보조 확인 경로일 뿐 공개 actual이라고 단정할 수 없다.** 포항은 다년 통계연보 archive를 공개한다. 전주는 사업체조사·경제총조사에서 매출액을 조사한다고 설명한다. 그러나 이 조사 페이지/연보 landing page만으로는 일반구×KSIC 중분류×연간 매출 표의 공개 여부, 단위, mask, revision, 과거 경계를 확인할 수 없다.  
    근거: [포항 통계연보 archive](https://bis.pohang.go.kr/portal/contents.do?mid=0403020000), [전주시 통계조사 안내](https://www.jeonju.go.kr/data/main/content.do?cmsid=101030400000)

## 확인하지 못한 사실

1. 경제총조사 public/인가용 data-preview에서 `일반구 코드`, `KSIC 중분류`, `연간 매출액`, `비밀보호 flag`가 같은 record·동일 기준연도에 결합되는지.
2. MDIS/RDC가 해당 집계표의 반출을 승인하는지, 어떤 suppression·rounding·minimum-cell rule을 적용하는지, 그리고 포항 및 구조적 비교도시에서 최소 두 독립 city-year가 남는지.
3. 포항·안산·안양·전주 통계연보의 해당 표 존재 여부와 과거 일반구 code/boundary stability. 지자체 archive의 raw table은 target 값 노출을 피하기 위해 열지 않았다.
4. KSIC 9차/10차 전환 시 동일 중분류로 재현 가능한 공식 crosswalk와 해당 매출 series의 revision/vintage 정책.
5. 사업체 소재지 기준 매출이 다사업체 기업에서 지점·공장·본점에 어떤 방식으로 배분되는지, 특히 경제총조사와 전국사업체조사 간 중복/귀속 차이를 해결할 수 있는지.

## 현재 실험설계의 가장 큰 위험 3개

1. **공개표 오인 위험:** 시군구 산업별 사업체수·종사자수 표를 매출 actual로 잘못 읽으면 H1 outcome을 잘못 PASS 처리하게 된다.
2. **비밀보호 누락 위험:** source가 존재해도 미세 일반구×중분류 셀이 mask되면 2-part share와 동일 모집단을 재현할 수 없다.
3. **단위·모집단 혼합 위험:** 기업체 매출, 사업체 소재지 매출, 제조 출하액, 서비스업 표본 매출을 서로 대체하면 Phase279와의 공정 비교가 불가능하다.

## 제안 route 최대 2개

### O1 — 경제총조사 기반 저빈도 일반구 outcome 확인

- **목적:** 경제총조사 기준연도의 사업체 소재지 일반구×KSIC 중분류×연간 매출액을 metadata-first로 확인한다.
- **가능성:** 경제총조사는 사업체 단위와 연간 매출 정의를 제공하고, 시군구·산업분류 metadata를 보유한다.
- **한계:** 5년 주기, 공개/인가용 결합수준 미확정, suppression 미확정, census/annual survey 모집단 단절 가능성.
- **hard gate:** target 변수 4개(일반구 code, KSIC 중분류, 연간 매출액, 비밀보호 flag)가 동일 vintage에서 확인될 것; 최소 두 city-year의 non-suppressed aggregate를 결과값을 보기 전 schema query로 확인할 것; 사업체 소재지 정의가 Phase279와 일치할 것; 과거 경계 crosswalk가 고정될 것.
- **현재 권고:** `conditional` — metadata access 및 suppression audit 전에는 route lock 금지.

### O2 — MDIS/RDC 주문형 일반구 집계 가능성 확인

- **목적:** 전국사업체조사 또는 관련 사업체 조사에서 일반구×KSIC 중분류×연간 매출의 privacy-reviewed aggregate를 제공할 수 있는지 담당기관에 outcome-blind로 질의한다.
- **가능성:** 공식 RDC 제도와 원격/이용센터 인가 서비스가 존재한다.
- **한계:** 공식 제공수준 행렬은 일반구×중분류 매출을 보장하지 않으며, 신청 승인·출력반출·mask는 별도 결정이다.
- **hard gate:** 기관이 exact output schema, reference/release/revision date, population, suppression rule, 일반구 code, KSIC revision, 산출 가능 연도를 문서로 회신할 것; 최소 두 독립 city-year의 공개 가능성을 value 없이 확인할 것.
- **현재 권고:** `no-go` for performance — `UNKNOWN_REQUIRES_CONTACT` 상태에서 numerical candidate·평가 코드를 작성하지 않는다.

## 각 route의 hard gate

| Gate | O1 경제총조사 | O2 MDIS/RDC 주문형 |
|---|---|---|
| H1 outcome | 미확정: non-suppressed cell 확인 필요 | 미확정: 기관 승인·반출 확인 필요 |
| H2 blindness | 가능: schema-only preview 및 사전등록 후 값 개봉 | 가능: 요청서에 outcome-blind 절차 명시 필요 |
| H3 geography | 시군구 metadata는 확인, 일반구 code 연속성 미확정 | 일반구 출력 가능 여부 미확정 |
| H4 industry | KSIC metadata는 확인, revision crosswalk 미확정 | 중분류 출력 가능 여부 미확정 |
| H5 temporal | 저빈도 기준연도·vintage 고정 필요 | annual reference/release pairing 확인 필요 |
| H6 attribution | 사업체 소재지 정의 확인 필요 | 사업체 소재지 code 제공 여부 확인 필요 |
| H7 coverage | mask·제외산업·중복처리 audit 필요 | mask·제외산업·출력제한 audit 필요 |
| H8 baseline | 동일 모집단 재현 전 FAIL | 동일 모집단 재현 전 FAIL |

## 필요한 공식 데이터와 정확한 열

기관 질의/metadata preview는 아래 열 이름 또는 동등한 공식 codebook 항목을 요구해야 한다. 값은 route lock 및 preregistration 후에만 열람한다.

| 범주 | 필요한 열/metadata |
|---|---|
| 공간 | 기준연도별 사업체 소재 일반구 코드, 일반구 명칭, 법정/행정구 구분, 경계·코드 revision |
| 산업 | KSIC revision, 중분류 코드·명칭, 과거 revision crosswalk |
| outcome | 연간 매출액/사업수입금액, unit, 부가가치세 포함 여부, 조사 기준기간 |
| 모집단 | 사업체/기업체 unit, 포함·제외 산업, 본점·지점·공장 처리, 휴·폐업 처리 |
| 안전성 | 비밀보호 flag, mask/suppression rule, rounding/noise 여부, 셀 반출 가능 여부 |
| vintage | reference year, 조사시점, release date, revision date, preliminary/final flag |
| 평가가능성 | 포항과 구조적 비교도시별 non-suppressed cell 수의 **count만**을 outcome value 없이 제공 가능한지 |

## 적용 가능한 학술·공식 레퍼런스

- [KOSIS 공식 답변: 전국사업체조사·기업활동조사·서비스업조사 제공 범위](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=20925)
- [MDIS 사업체 통계 교육자료: 조사단위·매출 정의·제공수준·서비스 유형](https://mdis.kostat.go.kr/data/MDIS_aducation%28focus_of_business%29.pdf)
- [MDIS RDC 이용안내: 제한접근 신청·승인·이용 절차](https://mdis.kostat.go.kr/data/RDC_guide.pdf)
- [KOSIS 경제총조사 비밀보호 설명](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=24187)
- [KOSIS 광업·제조업조사 출하액과 매출액의 정의 차이](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=16800)

## 반증 가능한 가설

- **H-O1:** 경제총조사 metadata만으로도 사전 지정한 일반구·KSIC 중분류·연간 매출·비밀보호 필드와 최소 두 독립 city-year의 non-suppressed coverage를 확인할 수 있다.  
  **반증:** 한 필드라도 제공되지 않거나, mask로 2-part share를 만들 수 없거나, 사업체 소재지 정의가 달라지면 O1은 FAIL이다.

- **H-O2:** MDIS/RDC가 value를 보지 않은 상태에서 정확한 일반구×KSIC 중분류×연간 매출 aggregate와 disclosure rule을 제공할 수 있다고 문서로 확인한다.  
  **반증:** 기관이 geography·industry·sales의 동시 제공 또는 결과 반출을 보장하지 않으면 O2는 FAIL이다.

## 권고: go / conditional / no-go

**현재 판정: no-go for performance evaluation; conditional only for outcome-metadata recovery.**

공개 KOSIS에는 target contract를 만족하는 일반구×KSIC 중분류×매출 actual이 확인되지 않았다. 경제총조사 및 MDIS/RDC는 가능성이 남아 있으나 `LIMITED_SUPPRESSION` 또는 `UNKNOWN_REQUIRES_CONTACT`이며, 이 상태에서 후보 선택·도시 split·성능 수치 생성은 금지해야 한다. 비교도시는 구조 metadata만으로 후보 목록에 올렸고, outcome 및 기존 모델오차는 전혀 사용하지 않았다.

## 산출물·재현성

- Source registry: `data/processed/phase287_outcome_source_registry.csv`
- 외부 원자료/통계표 cell 다운로드: 없음
- local file hash: 해당 없음 (web metadata·공식 설명만 조회)
- 다음 단일 작업: MDIS 담당부서 또는 RDC에 위 “필요한 공식 데이터와 정확한 열”의 schema-only 확인을 요청하고, 회신 전까지 actual·metric 파일을 만들지 않는다.
