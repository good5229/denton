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
        "포항시 지역·산업·시점별 변화를 월별로 살피는 정책지도이다. 공식 상위 통계와 공개 활동자료를 결합하되 직접 관측과 구조적 추정을 구분하고, 근거가 약한 개선안은 기준선으로 되돌린다.",
    ],
    "1136378812": ["포항시 행정동·업종별 월간 산업활력 정책지도"],
    "1136378813": [
        "공식통계는 시 전체·연간 중심이어서 세부 지역과 산업의 월별 변화를 정책 시점에 알기 어렵다. 발표를 기다리는 동안 지원사업 편성·현장점검 시점을 놓칠 수 있다.",
        "산단·항만·상권·고용지원의 확인 대상을 월별 신호로 먼저 좁히고, 실제값이 없는 세부 항목은 구조적 추정으로 명확히 표시한다.",
    ],
    "1136378814": [
        "지역(시·구·행정동) × 산업(대·중·소분류) × 시점(연·분기·월)의 3×3×3 구조로 산업활력 신호를 만든다.",
        "523,872행과 27개 집계 조합을 제공하고, 상위 총량과 하위 합계의 회계 정합성 및 실제값이 있는 구성요소의 오차를 따로 공개한다.",
        "개선 근거가 약한 후보는 운영에 반영하지 않고 검증된 비례형 Denton 기준선으로 복귀한다.",
        "[그림 1] 공식통계 → 정보 공백 → 다해상도 조기진단 → 행정 행동",
    ],
    "1136378815": [
        "1. 공식 경제통계와 공개·행정 활동자료를 수집한다.",
        "2. 공표시점·지역코드·산업분류·결측을 점검한다.",
        "3. 상위 공식 총량을 산업·공간 구조로 배분한다.",
        "4. 연간 총량을 지키며 비례형 Denton으로 분기·월 흐름을 만든다.",
        "5. 세부 합계와 공식 상위 총계의 일치 여부를 검증한다.",
        "6. 실제값이 있는 부분에서 산업·공간 구성요소를 따로 검증한다.",
        "7. 근거가 부족한 개선안은 배제하고 정책용 구조를 제공한다.",
        "[그림 2] 자료 관계와 3×3×3 구조  [그림 3] 수집·검증·배분·안전복귀 절차",
    ],
    "1136378816": [
        "○ 현재 활용: 지역내총생산·부가가치, 사업체·종사자·인구, 산업생산·전력·항만·인허가, 행정구역·산업분류, 구축된 다해상도 자료",
        "○ 정책 도입 시 연계: 시 내부 사업체·지원사업·산업단지 자료, 부서별 대상·성과 자료, 잠정·확정 공식통계",
        "○ 향후 보강: 세부지역 매출·생산·고용의 합법적 집계자료와 공표·개정 이력이 있는 시계열을 정기 수집하고 공식통계 발표 후 보정",
    ],
    "1136378817": [
        "현재는 공식통계 발표 뒤 시 전체 평균을 확인하고 추가 조사하는 사후 대응이 중심이다. 제안 시스템은 월별 조기신호로 이상 지역·산업을 선별하고 현장조사·기업간담회·지원사업·공약회의 검토 순서를 정한다.",
        "1. 행정동 산업활력 조기경보  2. 산업·지역별 지원사업 우선 검토  3. 공약·시정현안 점검",
        "공식통계 발표 시 추정값과 성능 이력을 자동 보정한다. 자동 결정이 아니라 담당자의 확인 순서를 돕는 자료로만 사용한다.",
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
