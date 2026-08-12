#!/usr/bin/env python3
"""Fill Attachment 2 in the official HWPX without rebuilding the form."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


HP = "http://www.hancom.co.kr/hwpml/2011/paragraph"
NS = {"hp": HP}
ET.register_namespace("hp", HP)

TABLE_CONTENT = {
    "1136378811": [
        "포항시 지역·산업·시점별 변화를 월별로 비교해 지원사업 편성, 현장점검, 시정현안 검토의 확인 순서를 제시한다. 공식통계·공개 활동자료·구조적 추정을 근거등급으로 구분하고 상위 총량을 지킨다.",
    ],
    "1136378812": ["포항시 행정동·업종별 월간 산업활력 정책지도"],
    "1136378813": [
        "공식통계는 시 전체·연간 중심이어서 지원사업 편성·현장점검 시점에 어느 행정동과 산업을 먼저 확인할지 판단하기 어렵다.",
        "월별 신호로 확인 후보를 좁히고 담당자가 행정자료·기업간담회·현장에서 원인을 재확인하도록 돕는다. 정책결정을 자동화하지 않으며 실제값이 없는 세부 항목은 구조적 추정으로 표시한다.",
    ],
    "1136378814": [
        "지역(시·구·행정동) × 산업(대·중·소분류) × 시점(연·분기·월)의 3×3×3 구조로 산업활력 신호를 만든다. 지도·추세·비교표에서 변화 방향, 기여 산업, 근거등급, 기준시점과 수정이력을 함께 확인한다.",
        "523,872행과 27개 집계 조합을 제공하고, 상위 총량과 하위 합계의 회계 정합성 및 실제값이 있는 구성요소의 오차를 따로 공개한다.",
        "개선 근거가 약한 후보는 운영에 반영하지 않고 검증된 비례형 Denton 기준선으로 복귀한다.",
        "[그림 1] 공식통계 → 정보 공백 → 다해상도 조기진단 → 행정 행동",
    ],
    "1136378815": [
        "1. 공식 경제통계와 공개·행정 활동자료의 출처·기준시점·공표일·수정일·파일 해시를 기록한다.",
        "2. 지역경계·행정코드·산업분류·금액단위·결측·비공개·개정 여부를 점검한다.",
        "3. 설명 가능한 사업체·종사자·인구 구조로 상위 총량을 산업·공간에 배분한다.",
        "4. 연간 총량을 지키며 비례형 Denton으로 분기·월 흐름을 만든다.",
        "5. 모든 해상도에서 세부 합계와 공식 상위 총계의 일치를 검증한다.",
        "6. 실제값이 있는 구성요소에서 기준선과 후보를 같은 조건으로 비교한다.",
        "7. 근거가 부족하거나 기준선보다 나쁜 후보는 배제하고 안전 복귀하며 결과와 근거등급을 기록한다.",
        "[그림 2] 자료 관계와 3×3×3 구조  [그림 3] 수집·검증·배분·안전복귀 절차",
    ],
    "1136378816": [
        "○ 기준통계: 지역내총생산·부가가치, 사업체·종사자·인구. 공식 총량·구성비·검증값의 역할을 구분",
        "○ 월간 활동자료: 산업생산·전력·항만·인허가. 월 흐름의 보조지표로 사용하고 공식 경제총량으로 해석하지 않음",
        "○ 정책 연계: 시 내부 지원사업·산업단지의 대상·집행·성과를 개인정보가 아닌 지역·산업별 집계값으로 결합",
        "○ 갱신·품질관리: 공표시점·개정 이력·코드·결측·단위·합계를 검사하고 공식통계 발표 후 차이와 수정 이유를 기록",
        "○ 향후 보강: 세부지역 매출·생산·고용의 합법적 집계자료를 확보해 직접 검증 범위를 확대",
    ],
    "1136378817": [
        "현재는 공식통계 발표 뒤 시 전체 평균을 확인하는 사후 대응이 중심이다. 제안 시스템은 월별 신호로 확인 후보를 좁히고 담당자가 행정자료·현장·기업간담회에서 원인을 재확인하도록 돕는다.",
        "1. 지역경제 담당: 월간 회의 3일 전 변화가 큰 행정동·산업과 기여 항목을 확인해 현장점검 후보와 확인 질문을 작성",
        "2. 기업·고용지원 담당: 사업 편성·집행 점검 때 산업단지·상권·고용 변화와 지원대상을 비교해 추가 확인·현장상담 순서를 결정",
        "3. 기획·평가 담당: 공약·시정현안의 월별 변화, 부서 조치, 잠정·확정 통계의 수정 이력과 미확인 위험을 추적",
        "도입은 데이터·코드 진단 → 월간 시범운영 → 부서 기준 고정 → 공식통계 사후평가 순으로 추진한다. 자동 결정·기업평가·지원배제에는 사용하지 않는다.",
        "[그림 4] 사후 확인 중심(현재) → 월별 신호·현장 확인·공식통계 사후 보정(개선)",
        "다해상도 최대 회계오차는 4.657e-10 이하이다. 실제값이 있는 구성요소에서 시 산업 중분류 구조 MAE 8.4941%p, 행정동×중분류 공간구조 MAE 2.8744%p를 따로 검증했다.",
        "회계 정합성은 예측 정확도가 아니며, 직접 실제값이 없는 행정동×소분류×월 항목은 구조적 추정으로 표시한다.",
    ],
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def table_text(table: ET.Element) -> str:
    return "".join(node.text or "" for node in table.iter() if local(node.tag) == "t")


def fill_table(table: ET.Element, paragraphs: list[str]) -> None:
    sub_list = next(node for node in table.iter() if local(node.tag) == "subList")
    old_paragraphs = [node for node in list(sub_list) if local(node.tag) == "p"]
    if not old_paragraphs:
        raise ValueError(f"table {table.attrib.get('id')} has no paragraph template")
    template = old_paragraphs[0]
    for node in old_paragraphs:
        sub_list.remove(node)
    insert_at = len(sub_list)
    for text in paragraphs:
        p = copy.deepcopy(template)
        for child in list(p):
            p.remove(child)
        run = ET.SubElement(p, f"{{{HP}}}run", {"charPrIDRef": "83"})
        t = ET.SubElement(run, f"{{{HP}}}t")
        t.text = text
        sub_list.insert(insert_at, p)
        insert_at += 1


def remove_table(root: ET.Element, table_id: str) -> None:
    parents = {child: parent for parent in root.iter() for child in parent}
    target = next((t for t in root.iter() if local(t.tag) == "tbl" and t.attrib.get("id") == table_id), None)
    if target is None:
        raise ValueError(f"table {table_id} not found")
    parents[target].remove(target)


def build(source: Path, output: Path, receipt: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(source) as zin:
        section = ET.fromstring(zin.read("Contents/section0.xml"))
        tables = {t.attrib.get("id"): t for t in section.iter() if local(t.tag) == "tbl"}
        before = {tid: table_text(tables[tid]) for tid in TABLE_CONTENT}
        for tid, paragraphs in TABLE_CONTENT.items():
            fill_table(tables[tid], paragraphs)
        remove_table(section, "1136378818")
        section_bytes = ET.tostring(section, encoding="utf-8", xml_declaration=True)
        with zipfile.ZipFile(output, "w") as zout:
            for info in zin.infolist():
                data = section_bytes if info.filename == "Contents/section0.xml" else zin.read(info.filename)
                zout.writestr(info, data)

    with zipfile.ZipFile(output) as check:
        check.testzip()
        rendered = ET.fromstring(check.read("Contents/section0.xml"))
        after_tables = {t.attrib.get("id"): t for t in rendered.iter() if local(t.tag) == "tbl"}
        assert "1136378818" not in after_tables
        for tid, paragraphs in TABLE_CONTENT.items():
            assert table_text(after_tables[tid]) == "".join(paragraphs)
        header = ET.fromstring(check.read("Contents/header.xml"))
        font_names = {node.attrib.get("face") for node in header.iter() if local(node.tag) == "font"}
        assert "휴먼명조" in font_names

    payload = {
        "source_path": str(source),
        "source_sha256": sha256(source),
        "output_path": str(output),
        "output_sha256": sha256(output),
        "section_tables_filled": sorted(TABLE_CONTENT),
        "writing_guide_table_removed": "1136378818",
        "char_pr_id_ref": "83",
        "font_face_contract": "휴먼명조",
        "official_form_xml_preserved": True,
        "original_instruction_text_sha256": hashlib.sha256(json.dumps(before, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
    }
    receipt.parent.mkdir(parents=True, exist_ok=True)
    receipt.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--receipt", required=True, type=Path)
    args = parser.parse_args()
    build(args.source, args.output, args.receipt)
    print(f"official HWPX built: {args.output}")


if __name__ == "__main__":
    main()
