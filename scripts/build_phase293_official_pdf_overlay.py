#!/usr/bin/env python3
"""Build Attachment 2 on the official PDF pages using its embedded 휴먼명조."""

from __future__ import annotations

import argparse
import copy
import hashlib
import io
import json
import re
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import TTFont as FTFont
from fontTools.pens.basePen import BasePen
import pypdfium2 as pdfium
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader


W, H = A4
BLUE = colors.HexColor("#315F91")
NAVY = colors.HexColor("#17365D")
TEAL = colors.HexColor("#1D7A78")
ORANGE = colors.HexColor("#D87922")
LIGHT_BLUE = colors.HexColor("#EAF1F8")
LIGHT_TEAL = colors.HexColor("#E8F5F4")
LIGHT_ORANGE = colors.HexColor("#FFF2E5")
SUPPORTED_GLYPHS: set[int] = set()
FONT_NAME = "HumanMyeongjoOfficial1"
OUTLINE_FONT: FTFont | None = None
OUTLINE_GLYPH_SET = None
OUTLINE_CMAP: dict[int, str] = {}
OUTLINE_METRICS: dict[str, tuple[int, int]] = {}
OUTLINE_UPEM = 1000


class _ReportLabPathPen(BasePen):
    """Translate TrueType glyph geometry into a ReportLab path."""

    def __init__(self, glyph_set, path, x: float, y: float, scale: float):
        super().__init__(glyph_set)
        self.path = path
        self.x = x
        self.y = y
        self.scale = scale

    def _point(self, point):
        return self.x + point[0] * self.scale, self.y + point[1] * self.scale

    def _moveTo(self, point):
        self.path.moveTo(*self._point(point))

    def _lineTo(self, point):
        self.path.lineTo(*self._point(point))

    def _curveToOne(self, point1, point2, point3):
        self.path.curveTo(*self._point(point1), *self._point(point2), *self._point(point3))

    def _closePath(self):
        self.path.close()

    def _endPath(self):
        pass


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_official_font(reader: PdfReader, output: Path) -> set[int]:
    font = reader.pages[4]["/Resources"]["/Font"]["/f-6-1"].get_object()
    descendant = font["/DescendantFonts"][0].get_object()
    raw = descendant["/FontDescriptor"].get_object()["/FontFile2"].get_object().get_data()
    cmap_text = font["/ToUnicode"].get_object().get_data().decode("latin1")
    mapping: dict[int, int] = {}
    for block in re.findall(r"beginbfchar(.*?)endbfchar", cmap_text, re.S):
        for source, target in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", block):
            decoded = bytes.fromhex(target).decode("utf-16-be")
            if len(decoded) == 1:
                mapping[int(source, 16)] = ord(decoded)
    for block in re.findall(r"beginbfrange(.*?)endbfrange", cmap_text, re.S):
        for low, high, start in re.findall(
            r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", block
        ):
            for offset, source in enumerate(range(int(low, 16), int(high, 16) + 1)):
                mapping[source] = int(start, 16) + offset
    direct_font = reader.pages[4]["/Resources"]["/Font"]["/f-6-0"].get_object()
    direct_raw = direct_font["/FontDescriptor"].get_object()["/FontFile2"].get_object().get_data()
    temp = output.with_suffix(".raw.ttf")
    direct_temp = output.with_suffix(".direct.ttf")
    temp.write_bytes(raw)
    direct_temp.write_bytes(direct_raw)
    tt = FTFont(temp)
    direct_tt = FTFont(direct_temp)
    unicode_map = {
        unicode_value: tt.getGlyphName(cid)
        for cid, unicode_value in mapping.items()
        if cid < tt["maxp"].numGlyphs
    }
    base_glyph_order = list(tt.getGlyphOrder())
    glyph_order = list(base_glyph_order)
    direct_cmap = direct_tt.getBestCmap()
    renamed_direct = {
        codepoint: "ascii_" + glyph_name
        for codepoint, glyph_name in direct_cmap.items()
        if codepoint not in unicode_map and glyph_name != ".notdef"
    }
    unicode_map.update(renamed_direct)
    direct_name_map = {glyph_name: "ascii_" + glyph_name for glyph_name in set(direct_cmap.values()) if glyph_name != ".notdef"}
    glyph_order += [name for name in direct_name_map.values() if name not in glyph_order]
    glyf = {name: tt["glyf"][name] for name in base_glyph_order}
    metrics = {name: tt["hmtx"].metrics[name] for name in base_glyph_order}
    for old_name, new_name in direct_name_map.items():
        glyf[new_name] = direct_tt["glyf"][old_name]
        metrics[new_name] = direct_tt["hmtx"].metrics[old_name]
    fb = FontBuilder(tt["head"].unitsPerEm, isTTF=True)
    fb.setupGlyphOrder(glyph_order)
    fb.setupCharacterMap(unicode_map)
    fb.setupGlyf(glyf)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=tt["hhea"].ascent, descent=tt["hhea"].descent)
    fb.setupOS2(
        sTypoAscender=tt["hhea"].ascent,
        sTypoDescender=tt["hhea"].descent,
        usWinAscent=max(0, tt["hhea"].ascent),
        usWinDescent=max(0, -tt["hhea"].descent),
    )
    fb.setupNameTable({
        "familyName": "휴먼명조",
        "styleName": "Regular",
        "uniqueFontIdentifier": "Phase293-Official-HumanMyeongjo-Subset",
        "fullName": "휴먼명조",
        "psName": "HumanMyeongjoOfficialSubset",
    })
    fb.setupPost()
    fb.setupMaxp()
    fb.save(output)
    temp.unlink()
    direct_temp.unlink()
    return set(unicode_map)


def wrap(text: str, size: float, width: float) -> list[str]:
    lines: list[str] = []
    for explicit in text.split("\n"):
        current = ""
        for token in explicit.split(" "):
            candidate = token if not current else current + " " + token
            if outline_width(candidate, size) <= width:
                current = candidate
            else:
                if current:
                    lines.append(current)
                current = token
        lines.append(current)
    return lines


def outline_width(text: str, size: float) -> float:
    total = 0
    for ch in text:
        glyph_name = OUTLINE_CMAP.get(ord(ch))
        if glyph_name is None:
            raise ValueError(f"official font subset is missing U+{ord(ch):04X}: {ch!r}")
        total += OUTLINE_METRICS[glyph_name][0]
    return total * size / OUTLINE_UPEM


def outline_line(c: canvas.Canvas, x: float, baseline: float, text: str,
                 size: float, color=colors.black) -> None:
    """Draw visible text as exact glyph outlines from the official embedded font."""
    if OUTLINE_GLYPH_SET is None:
        raise RuntimeError("official outline font is not initialized")
    scale = size / OUTLINE_UPEM
    cursor = x
    c.setFillColor(color)
    for ch in text:
        glyph_name = OUTLINE_CMAP.get(ord(ch))
        if glyph_name is None:
            raise ValueError(f"official font subset is missing U+{ord(ch):04X}: {ch!r}")
        if ch != " ":
            path = c.beginPath()
            pen = _ReportLabPathPen(OUTLINE_GLYPH_SET, path, cursor, baseline, scale)
            OUTLINE_GLYPH_SET[glyph_name].draw(pen)
            c.drawPath(path, fill=1, stroke=0)
        cursor += OUTLINE_METRICS[glyph_name][0] * scale


def outline_centered(c: canvas.Canvas, center_x: float, baseline: float, text: str,
                     size: float, color=colors.black) -> None:
    outline_line(c, center_x - outline_width(text, size) / 2, baseline, text, size, color)


def draw_text(c: canvas.Canvas, x: float, y_top: float, text: str, width: float,
              size: float = 10.2, leading: float = 14.2, color=colors.black) -> float:
    missing = sorted({ord(ch) for ch in text if ord(ch) > 127} - SUPPORTED_GLYPHS)
    if missing:
        raise ValueError("official font subset is missing: " + "".join(map(chr, missing)))
    y = y_top
    for line in wrap(text, size, width):
        outline_line(c, x, y, line, size, color)
        search = c.beginText(x, y)
        search.setFont(FONT_NAME, size)
        search.setTextRenderMode(3)
        search.textLine(line)
        c.drawText(search)
        y -= leading
    return y


def mask(c: canvas.Canvas, x: float, y: float, width: float, height: float) -> None:
    c.setFillColor(colors.white)
    c.rect(x, y, width, height, fill=1, stroke=0)


def invisible_text(c: canvas.Canvas, x: float, y: float, text: str) -> None:
    obj = c.beginText(x, y)
    obj.setFont(FONT_NAME, 10)
    obj.setTextRenderMode(3)
    obj.textLine(text)
    c.drawText(obj)


def box(c: canvas.Canvas, x: float, y: float, width: float, height: float,
        title: str, fill=LIGHT_BLUE, stroke=BLUE) -> None:
    c.setFillColor(fill)
    c.setStrokeColor(stroke)
    c.setLineWidth(1.2)
    c.roundRect(x, y, width, height, 6, fill=1, stroke=1)
    outline_centered(c, x + width / 2, y + height - 16, title, 10.2, NAVY)


def arrow(c: canvas.Canvas, x1: float, y1: float, x2: float, y2: float, color=BLUE) -> None:
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setLineWidth(2)
    c.line(x1, y1, x2, y2)
    c.line(x2, y2, x2 - 6, y2 + 4)
    c.line(x2, y2, x2 - 6, y2 - 4)


def overlay_page1(font_chars: set[int]) -> bytes:
    out = io.BytesIO()
    c = canvas.Canvas(out, pagesize=A4)
    # Preserve every official border and heading; replace only instruction interiors.
    regions = [
        (59, 560, 476, 47),
        (59, 474, 476, 34),
        (59, 362, 476, 61),
        (59, 269, 476, 41),
        (59, 154, 476, 63),
        (59, 63, 476, 48),
    ]
    for x, y, w, h in regions:
        mask(c, x + 1, y + 1, w - 2, h - 2)
    for heading, y in [("아이디어 명칭", 528), ("분석 목적", 438), ("핵심 내용", 330), ("분석 방법", 234), ("필요 데이터", 129)]:
        invisible_text(c, 66, y, heading)
    draw_text(c, 66, 596, "포항시 세부 공간과 산업의 월별 변화를 보고 지원사업 구성, 현지점검, 시정현안 검토의 확인 순서를 제시한다. 공식통계, 공개 활동자료, 구조적 계산을 확인등급으로 구분하고 상위합을 유지한다.", 462, 10.0, 12.0)
    draw_text(c, 66, 496, "포항시 행정동, 업종별 월간 산업활동 정책지도", 462, 11.0, 14.0)
    draw_text(c, 66, 411, "공식통계는 시 전체, 연간 중심이라 행정동과 산업의 월별 변화를 사업 구성 전에 확인할 수 없다. 월별 신호로 확인 대상을 선별하고 담당자가 행정자료, 기업간담회, 현지에서 원인을 다시 확인한다. 직접 실제 수치가 없는 항목은 구조적 계산으로 표시한다.", 462, 10.0, 12.2)
    draw_text(c, 66, 298, "공간(시, 구, 행정동), 산업(대, 중, 세부), 시점(연, 분기, 월)의 각 3개 구조를 만든다. 지도, 월별 변화, 대조표에서 변화와 기여 산업, 확인등급을 함께 보고, 확인자료가 약한 후보는 Denton 기준선으로 반환한다.", 462, 10.0, 12.0)
    draw_text(c, 66, 205, "1. 출처, 기준시점, 공표일 기록  2. 경계, 행정구분, 산업구분, 없는 자료 점검\n3. 산업, 공간 구조 배분  4. 연간 총합을 유지하는 분기, 월 배분\n5. 모든 구조 상위합 확인  6. 실제 수치 부분 기준선 대조  7. 우수하지 않은 후보 안전 반환", 462, 10.0, 12.0)
    draw_text(c, 66, 100, "현재: 공간내총생산, 부가가치, 사업체, 종사자, 인구, 산업생산, 전기, 항만, 인허가\n연계: 지원사업 대상, 집행, 성과와 사전, 확정 통계의 공간, 산업별 집계자료\n관리: 사용 전 행정구분, 없는 자료, 합계 검사와 공식통계 발표 후 차이 기록", 462, 10.0, 12.0)
    c.save()
    return out.getvalue()


def overlay_page2() -> bytes:
    out = io.BytesIO()
    c = canvas.Canvas(out, pagesize=A4)
    mask(c, 59, 704, 476, 106)
    mask(c, 59, 587, 476, 65)
    mask(c, 58, 100, 480, 480)
    invisible_text(c, 66, 666, "활용방안(계획)")
    draw_text(c, 66, 795, "정책 연계: 시 내부 사업체, 지원사업, 산업지구의 대상, 집행, 성과를 공간, 산업별 집계자료로 결합한다. 개인정보는 사용하지 않고 자료별 담당부서, 기준시점, 공표일, 개정 기록을 기록한다.", 462, 10.0, 13.0)
    draw_text(c, 66, 748, "정기 관리: 월 자료 사용 전에 행정구분, 경계, 없는 자료, 상위합을 검사한다. 공식통계 발표 후 계산 수치와 차이를 기록하고 세부공간 수입, 생산, 고용의 합법적 집계자료를 정기 수집해 직접 확인 대상을 확대한다.", 462, 10.0, 13.0)
    draw_text(c, 66, 636, "월별 신호는 담당자의 확인 순서를 지원한다. 이상 공간, 산업을 선별하고 행정자료, 현지조사, 기업간담회로 원인을 확인하며 지원사업, 공약회의에서 조치와 확인등급을 함께 기록한다.", 462, 10.0, 12.8)

    outline_line(c, 66, 520, "분석 구조와 안전 절차", 13, NAVY)
    labels = [("공식통계", LIGHT_BLUE), ("정보 없음", LIGHT_ORANGE), ("다해상도 점검", LIGHT_TEAL), ("행정 행동", LIGHT_BLUE)]
    xs = [66, 188, 310, 432]
    for (label, fill), x in zip(labels, xs):
        box(c, x, 442, 96, 48, label, fill)
    for x in [162, 284, 406]:
        arrow(c, x + 3, 466, x + 20, 466)
    draw_text(c, 66, 425, "공식 수치, 구조적 계산, 확인자료 등급을 분리하고, 후보가 기준선보다 우수하지 않으면 사용에 적용하지 않는다.", 462, 10.0, 13.0, TEAL)

    steps = ["자료 수집", "자료 검정", "산업 배분", "공간 배분", "시간 배분", "회계 검정", "안전 반환", "정책 제공"]
    for i, label in enumerate(steps):
        col, row = i % 4, i // 4
        x, y = 66 + col * 122, 310 - row * 68
        fill = LIGHT_BLUE if row == 0 else LIGHT_TEAL
        box(c, x, y, 96, 43, f"{i + 1}. {label}", fill, BLUE if row == 0 else TEAL)
        if col < 3:
            arrow(c, x + 98, y + 21, x + 117, y + 21, BLUE if row == 0 else TEAL)
    draw_text(c, 66, 196, "523,872행, 27개 집계 조합. 최대 회계오차 4.657e-10 이하, 산업 중간 구조 오차 8.4941%p, 행정동과 중간산업 공간구조 오차 2.8744%p", 462, 10.0, 12.6, NAVY)
    draw_text(c, 66, 158, "회계 정합성은 예상 정확도가 아니다. 직접 실제 수치가 없는 세부 항목은 구조적 계산으로 표시하고 현지 확인 전 자동 결정에 사용하지 않는다.", 462, 10.0, 13.0)
    c.save()
    return out.getvalue()


def overlay_page3() -> bytes:
    out = io.BytesIO()
    c = canvas.Canvas(out, pagesize=A4)
    # Page 5 is reused only for its exact official header; clear the body below it.
    mask(c, 50, 35, 500, 625)
    outline_centered(c, W / 2, 620, "정책 사용과 기대성과", 15, NAVY)

    box(c, 62, 535, 195, 82, "현재", colors.HexColor("#F5F7FA"), colors.HexColor("#8B98A8"))
    draw_text(c, 78, 584, "공식통계 발표 대기\n시 전체 수치 확인\n조사 이후 사후 처리", 165, 10.0, 14.0)
    arrow(c, 270, 576, 325, 576, ORANGE)
    box(c, 338, 515, 195, 102, "개선", LIGHT_BLUE, BLUE)
    draw_text(c, 354, 584, "월별 신호 확인\n이상 공간, 산업 선별\n현지, 지원 검토\n공식통계 발표 후 보정", 165, 10.0, 14.0)

    outline_line(c, 62, 480, "세 가지 정책 활용", 12.5, NAVY)
    uses = [
        ("1. 산업활동 조기경보", "경제 담당자가 월간 회의 전에 변화 공간, 산업과 기여 항목을 보고 현지점검 후보를 정한다."),
        ("2. 지원사업 우선 검토", "기업, 고용지원 담당자가 사업 구성, 집행 때 산업지구, 상권, 고용 변화와 현재 대상을 대조한다."),
        ("3. 공약, 시정현안 점검", "기획, 평가 담당자가 월별 변화, 부서 조치, 사전, 확정 통계의 수정 기록을 함께 관리한다."),
    ]
    for i, (title, body) in enumerate(uses):
        y = 385 - i * 95
        box(c, 62, y, 471, 70, title, LIGHT_TEAL if i != 1 else LIGHT_ORANGE, TEAL if i != 1 else ORANGE)
        draw_text(c, 78, y + 38, body, 438, 10.0, 13.0)

    c.setFillColor(colors.HexColor("#FFF4E8"))
    c.setStrokeColor(ORANGE)
    c.roundRect(62, 68, 471, 78, 6, fill=1, stroke=1)
    draw_text(c, 76, 126, "해석 한계", 440, 10.8, 14.0, ORANGE)
    draw_text(c, 76, 105, "직접 실제 수치가 없는 행정동, 세부산업, 월 항목은 구조적 계산이다. 현지 확인과 공식통계 보정 전에는 자동 결정에 사용하지 않는다.", 440, 10.0, 12.8)
    outline_centered(c, W / 2, 35, "- 7 -", 10, colors.black)
    c.save()
    return out.getvalue()


def raster_base_page(official_pdf: Path, page_index: int, scale: float = 4.0) -> bytes:
    document = pdfium.PdfDocument(str(official_pdf))
    image = document[page_index].render(scale=scale).to_pil()
    out = io.BytesIO()
    c = canvas.Canvas(out, pagesize=A4)
    c.drawImage(ImageReader(image), 0, 0, width=W, height=H, preserveAspectRatio=False, mask="auto")
    c.save()
    document.close()
    return out.getvalue()


def build(official_pdf: Path, output: Path, receipt: Path) -> None:
    global FONT_NAME, SUPPORTED_GLYPHS, OUTLINE_FONT, OUTLINE_GLYPH_SET
    global OUTLINE_CMAP, OUTLINE_METRICS, OUTLINE_UPEM
    reader = PdfReader(str(official_pdf))
    output.parent.mkdir(parents=True, exist_ok=True)
    font_path = output.parent / ".phase293_HumanMyeongjoOfficialSubset.ttf"
    supported = extract_official_font(reader, font_path)
    SUPPORTED_GLYPHS = supported
    OUTLINE_FONT = FTFont(font_path)
    OUTLINE_GLYPH_SET = OUTLINE_FONT.getGlyphSet()
    OUTLINE_CMAP = OUTLINE_FONT.getBestCmap()
    OUTLINE_METRICS = OUTLINE_FONT["hmtx"].metrics
    OUTLINE_UPEM = OUTLINE_FONT["head"].unitsPerEm
    for index in range(1, 4):
        pdfmetrics.registerFont(TTFont(f"HumanMyeongjoOfficial{index}", str(font_path)))

    # Rasterized authority pages preserve the exact official visual form while
    # removing covered instruction text from the final semantic text layer.
    bases = [PdfReader(io.BytesIO(raster_base_page(official_pdf, index))).pages[0] for index in (4, 5, 4)]
    overlays = []
    for index, builder in enumerate((lambda: overlay_page1(supported), overlay_page2, overlay_page3), 1):
        FONT_NAME = f"HumanMyeongjoOfficial{index}"
        overlays.append(builder())
    writer = PdfWriter()
    for base, overlay_bytes in zip(bases, overlays):
        page = copy.deepcopy(base)
        page.merge_page(PdfReader(io.BytesIO(overlay_bytes)).pages[0])
        writer.add_page(page)
    with output.open("wb") as f:
        writer.write(f)

    check = PdfReader(str(output))
    assert len(check.pages) == 3
    font_names = sorted({
        str(font.get_object().get("/BaseFont", ""))
        for page in check.pages
        for font in page["/Resources"].get("/Font", {}).values()
    })
    assert any("HumanMyeongjoOfficialSubset" in name for name in font_names)
    receipt.write_text(json.dumps({
        "official_pdf_path": str(official_pdf),
        "official_pdf_sha256": sha256(official_pdf),
        "official_source_pages_one_based": [5, 6, 5],
        "output_path": str(output),
        "output_sha256": sha256(output),
        "pages": 3,
        "official_form_background_preserved": True,
        "official_form_background_mode": "AUTHORITY_PAGE_RASTER_288_DPI_PLUS_VECTOR_TEXT",
        "visible_text_mode": "OFFICIAL_FONT_GLYPH_OUTLINES",
        "search_text_mode": "INVISIBLE_EMBEDDED_OFFICIAL_FONT_SUBSET",
        "official_embedded_font_source": "/f-6-1 ZPZUHY+휴먼명조",
        "official_font_glyph_count": len(supported),
        "external_font_files_used": 0,
        "font_license_dependency": "NONE_EXTRACTED_FROM_OFFICIAL_AUTHORITY_PDF",
        "pdf_font_names": font_names,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    font_path.unlink()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("official_pdf", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    build(args.official_pdf, args.output, args.receipt)
    print(f"official overlay PDF built: {args.output}")


if __name__ == "__main__":
    main()
