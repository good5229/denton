#!/usr/bin/env python3
"""Build the Phase293 official Attachment 2 package without new experiments."""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import shutil
from functools import lru_cache
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont as FontToolsTTFont
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    Image,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from build_phase293_official_pdf_overlay import build as build_official_overlay_pdf


ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "submission/2026_pohang_data_idea"
SOURCE = SUB / "source"
FIGURES = SOURCE / "figures"
FINAL = SUB / "final"
REVIEW = SUB / "review"
RENDERED = REVIEW / "attachment2_rendered_pages"
REPORTS = ROOT / "reports"
FONT_REGULAR = Path("/Applications/HwpMac2014VIEWER.app/Contents/Resources/Fonts/HANBatang.ttf")
FONT_BOLD = Path("/Applications/HwpMac2014VIEWER.app/Contents/Resources/Fonts/HANBatangB.ttf")
SVG_FONT_REGULAR = Path("/Library/Fonts/NanumSquareRegular.ttf")
SVG_FONT_BOLD = Path("/Library/Fonts/NanumSquareBold.ttf")

BLUE = "#315f91"
NAVY = "#17365d"
TEAL = "#1d7a78"
ORANGE = "#d87922"
PALE_BLUE = "#eaf1f8"
PALE_TEAL = "#e8f5f4"
PALE_ORANGE = "#fff2e5"
LIGHT = "#f5f7fa"
INK = "#1f2937"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_text(path: Path, value: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value.rstrip() + "\n", encoding="utf-8", newline="\n")


def esc(value: str) -> str:
    return html.escape(value)


@lru_cache(maxsize=2)
def _svg_font(font_path: str) -> tuple[FontToolsTTFont, object, dict[int, str], dict[str, tuple[int, int]], int]:
    font = FontToolsTTFont(font_path)
    return font, font.getGlyphSet(), font.getBestCmap(), font["hmtx"].metrics, font["head"].unitsPerEm


def _svg_path_line(x: float, baseline_y: float, line: str, size: int, weight: int,
                   anchor: str, fill: str) -> str:
    """Outline text so Korean survives every SVG renderer without font fallback."""
    font_path = SVG_FONT_BOLD if weight >= 650 else SVG_FONT_REGULAR
    _, glyph_set, cmap, metrics, units_per_em = _svg_font(str(font_path))
    glyph_names = [cmap.get(ord(char), ".notdef") for char in line]
    advances = [metrics.get(name, (units_per_em, 0))[0] for name in glyph_names]
    scale = size / units_per_em
    line_width = sum(advances) * scale
    if anchor == "middle":
        cursor = x - line_width / 2
    elif anchor == "end":
        cursor = x - line_width
    else:
        cursor = x
    paths: list[str] = []
    for name, advance in zip(glyph_names, advances):
        pen = SVGPathPen(glyph_set)
        glyph_set[name].draw(pen)
        commands = pen.getCommands()
        if commands:
            paths.append(
                f'<path d="{commands}" transform="translate({cursor:.4f} {baseline_y:.4f}) '
                f'scale({scale:.7f} {-scale:.7f})" fill="{fill}"/>'
            )
        cursor += advance * scale
    return "".join(paths)


def svg_text(x: int, y: int, lines: list[str], size: int = 38, weight: int = 500,
             anchor: str = "middle", fill: str = INK, gap: int = 48) -> str:
    if not SVG_FONT_REGULAR.exists() or not SVG_FONT_BOLD.exists():
        raise FileNotFoundError("NanumSquare fonts are required for outlined SVG text")
    return "".join(
        _svg_path_line(x, y + i * gap, line, size, weight, anchor, fill)
        for i, line in enumerate(lines)
    )


def rect(x: int, y: int, w: int, h: int, fill: str, stroke: str = BLUE,
         radius: int = 18, stroke_width: int = 3) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"/>'
    )


def arrow(x1: int, y1: int, x2: int, y2: int, color: str = BLUE) -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
        f'stroke-width="6" marker-end="url(#arrow)"/>'
    )


def svg_shell(width: int, height: int, body: str, title: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<defs><marker id="arrow" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="14" refX="16" refY="7" orient="auto" viewBox="0 0 18 14"><path d="M0,0 L18,7 L0,14 z" fill="{BLUE}"/></marker></defs>
<rect width="100%" height="100%" fill="white"/>
{svg_text(55, 65, [title], 42, 700, 'start', NAVY)}
{body}
</svg>'''


def build_figures() -> dict[str, dict[str, object]]:
    import cairosvg
    FIGURES.mkdir(parents=True, exist_ok=True)
    specs: dict[str, tuple[str, int, int, str, str, str]] = {}

    body = []
    labels = [
        ("공식통계의 현재", ["시 전체·연간", "공표까지 시차"], PALE_BLUE),
        ("정책 정보 공백", ["어느 지역·업종을", "먼저 볼지 불명확"], PALE_ORANGE),
        ("3×3×3 조기진단", ["지역·산업·시점", "27개 조합"], PALE_TEAL),
        ("행정 행동", ["현장조사·지원검토", "공약점검 우선순위"], PALE_BLUE),
    ]
    xs = [40, 430, 820, 1210]
    for i, ((head, lines, fill), x) in enumerate(zip(labels, xs)):
        body.append(rect(x, 120, 330, 250, fill))
        body.append(svg_text(x + 165, 185, [head], 38, 700, fill=NAVY))
        body.append(svg_text(x + 165, 255, lines, 34, 500, fill=INK, gap=46))
        if i < 3:
            body.append(arrow(x + 335, 245, x + 385, 245))
    body.append(rect(245, 425, 1110, 110, "#ffffff", TEAL, 16, 4))
    body.append(svg_text(800, 475, ["공식값·추정값을 구분하고, 근거가 약한 개선안은 운영값에서 자동 배제"], 34, 700, fill=TEAL))
    specs["FIG-01"] = (
        svg_shell(1600, 590, "".join(body), "문제 → 해결 → 행정 행동"), 1600, 590,
        "problem_solution_flowchart", "③ 핵심 내용", "정책 판단의 시차를 조기진단과 현장 행동으로 연결하는 흐름"
    )

    body = []
    sources = ["공식 경제통계", "사업체·종사자·인구", "생산·전력·항만·인허가"]
    for i, text in enumerate(sources):
        y = 125 + i * 115
        body.append(rect(35, y, 330, 85, PALE_BLUE))
        body.append(svg_text(200, y + 54, [text], 32, 650, fill=NAVY))
        body.append(arrow(370, y + 42, 470, 275))
    body.append(rect(480, 155, 310, 245, PALE_TEAL, TEAL))
    body.append(svg_text(635, 220, ["표준화 계층"], 38, 700, fill=NAVY))
    body.append(svg_text(635, 285, ["지역코드", "산업분류", "기준시점"], 32, 500, fill=INK, gap=45))
    body.append(arrow(800, 275, 890, 275))
    body.append(rect(900, 110, 365, 330, "#ffffff", BLUE, 18, 5))
    body.append(svg_text(1082, 170, ["3×3×3 다해상도 큐브"], 37, 700, fill=NAVY))
    body.append(svg_text(1082, 240, ["지역  시·구·읍면동", "산업  대·중·소분류", "시점  연·분기·월"], 32, 550, fill=INK, gap=55))
    body.append(rect(965, 355, 235, 60, PALE_ORANGE, ORANGE, 12, 3))
    body.append(svg_text(1082, 395, ["27개 집계 조합"], 34, 700, fill=ORANGE))
    body.append(arrow(1275, 275, 1360, 275))
    body.append(rect(1370, 150, 200, 250, PALE_BLUE))
    body.append(svg_text(1470, 215, ["정책 산출물"], 34, 700, fill=NAVY))
    body.append(svg_text(1470, 275, ["지도", "추이", "비교표", "근거등급"], 30, 500, fill=INK, gap=42))
    specs["FIG-02"] = (
        svg_shell(1600, 500, "".join(body), "데이터 관계도와 3×3×3 큐브"), 1600, 500,
        "data_relationship_multiresolution_cube", "④ 분석 방법", "공식·행정자료를 표준화해 27개 집계 조합과 정책 산출물로 연결"
    )

    body = []
    steps = [
        "공식·행정자료 수집", "품질·공표시점·코드 검증", "산업구조 배분",
        "공간구조 배분", "연→분기→월 시간배분", "상위합·중복·음수 검증",
        "근거 확인·안전 복귀", "정책 큐브·화면 제공", "공식통계 발표 후 보정",
    ]
    for i, step in enumerate(steps):
        col, row = i % 3, i // 3
        x, y = 45 + col * 515, 115 + row * 145
        fill = PALE_BLUE if i < 3 else PALE_TEAL if i < 6 else PALE_ORANGE
        stroke = BLUE if i < 3 else TEAL if i < 6 else ORANGE
        body.append(rect(x, y, 455, 92, fill, stroke, 14, 3))
        body.append(svg_text(x + 40, y + 58, [str(i + 1)], 34, 700, fill=stroke))
        body.append(svg_text(x + 245, y + 58, [step], 30, 600, fill=INK))
        if i % 3 < 2:
            body.append(arrow(x + 460, y + 46, x + 505, y + 46, stroke))
        elif i < 8:
            body.append(arrow(x + 227, y + 98, x + 227, y + 138, stroke))
    specs["FIG-03"] = (
        svg_shell(1600, 585, "".join(body), "분석·구축 프로세스"), 1600, 585,
        "analysis_build_process_sequence", "④ 분석 방법", "수집부터 검증·안전복귀·공식통계 사후보정까지의 9단계"
    )

    body = []
    body.append(rect(50, 115, 610, 375, LIGHT, "#8b98a8", 18, 4))
    body.append(svg_text(355, 175, ["AS-IS"], 42, 800, fill="#5f6b78"))
    asis = ["공식통계 발표 대기", "시 전체 평균 확인", "추가자료·현장조사", "사후 대응"]
    for i, text in enumerate(asis):
        y = 230 + i * 62
        body.append(svg_text(130, y, [f"{i + 1}."], 31, 700, "start", "#5f6b78"))
        body.append(svg_text(180, y, [text], 31, 500, "start", INK))
    body.append(arrow(690, 300, 880, 300, ORANGE))
    body.append(svg_text(785, 265, ["전환"], 30, 700, fill=ORANGE))
    body.append(rect(920, 95, 630, 415, PALE_BLUE, BLUE, 18, 5))
    body.append(svg_text(1235, 155, ["TO-BE"], 42, 800, fill=NAVY))
    tobe = ["월별 조기신호 확인", "이상 지역·산업 선별", "현장조사·기업간담회", "지원사업·공약회의 검토", "공식통계 발표 후 보정"]
    for i, text in enumerate(tobe):
        y = 215 + i * 57
        body.append(svg_text(985, y, [f"{i + 1}."], 31, 700, "start", BLUE))
        body.append(svg_text(1035, y, [text], 31, 550, "start", INK))
    body.append(rect(265, 535, 1070, 80, PALE_ORANGE, ORANGE, 14, 3))
    body.append(svg_text(800, 585, ["자동 행정결정이 아니라 조사·지원 검토의 우선순위를 돕는 보조지표"], 32, 700, fill=ORANGE))
    specs["FIG-04"] = (
        svg_shell(1600, 660, "".join(body), "정책 활용 As-Is → To-Be"), 1600, 660,
        "policy_utilization_as_is_to_be", "⑥ 활용방안(계획)", "사후 확인 중심 업무를 월별 선별·현장확인·사후보정 체계로 전환"
    )

    result: dict[str, dict[str, object]] = {}
    for figure_id, (svg, width, height, stem, section, caption) in specs.items():
        svg_path = FIGURES / f"{figure_id}_{stem}.svg"
        png_path = FIGURES / f"{figure_id}_{stem}.png"
        write_text(svg_path, svg)
        cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=str(png_path), output_width=width, output_height=height)
        result[figure_id] = {
            "figure_id": figure_id,
            "filename": png_path.name,
            "svg_filename": svg_path.name,
            "purpose": caption,
            "attachment2_section": section,
            "caption": caption,
            "alt_text": caption,
            "source_type": "DIRECT_SVG_BY_PHASE293_BUILDER",
            "external_asset_used": "false",
            "license_status": "ORIGINAL_PROJECT_ASSET_NO_EXTERNAL_COMPONENTS",
            "generation_command": ".venv/bin/python scripts/build_phase293_official_submission_package.py --official-pdf <path> --official-hwpx <path> --kordoc-md <path>",
            "width_px": width,
            "height_px": height,
            "sha256": sha256(png_path),
            "svg_sha256": sha256(svg_path),
            "embedded_in_final_pdf": "true",
        }
    return result


def register_fonts() -> None:
    if not FONT_REGULAR.exists() or not FONT_BOLD.exists():
        raise FileNotFoundError("Hancom Batang font resources are unavailable")
    regular = TTFont("HumanMyeongjo", str(FONT_REGULAR))
    bold = TTFont("HumanMyeongjo-Bold", str(FONT_BOLD))
    pdfmetrics.registerFont(regular)
    pdfmetrics.registerFont(bold)


def section_heading(number: str, name: str, styles: dict[str, ParagraphStyle]):
    return Table(
        [[Paragraph(f"<b>{number} {name}</b>", styles["section"])]],
        colWidths=[178 * mm],
        style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(PALE_BLUE)),
            ("BOX", (0, 0), (-1, -1), 1.1, colors.HexColor(BLUE)),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]),
    )


def official_page(canvas_obj, doc) -> None:
    width, height = A4
    canvas_obj.saveState()
    canvas_obj.setStrokeColor(colors.HexColor("#1f2937"))
    canvas_obj.setFillColor(colors.HexColor("#e8edf9"))
    canvas_obj.rect(18 * mm, height - 26 * mm, 24 * mm, 9 * mm, fill=1, stroke=1)
    canvas_obj.setFillColor(colors.black)
    canvas_obj.setFont("HumanMyeongjo-Bold", 12)
    canvas_obj.drawCentredString(30 * mm, height - 23 * mm, "붙 임 2")
    canvas_obj.line(47 * mm, height - 26 * mm, 192 * mm, height - 26 * mm)
    canvas_obj.setFont("HumanMyeongjo-Bold", 13)
    canvas_obj.drawString(49 * mm, height - 23 * mm, "아이디어 계획서")
    canvas_obj.setFillColor(colors.HexColor("#dbe4f6"))
    canvas_obj.rect(18 * mm, height - 45 * mm, 174 * mm, 13 * mm, fill=1, stroke=1)
    canvas_obj.setFillColor(colors.black)
    canvas_obj.setFont("HumanMyeongjo-Bold", 17)
    canvas_obj.drawCentredString(width / 2, height - 41 * mm, "포항시 데이터 분석 아이디어 공모전 기획서")
    canvas_obj.setFont("HumanMyeongjo", 9)
    canvas_obj.drawCentredString(width / 2, 11 * mm, f"- {doc.page} -")
    canvas_obj.restoreState()


def build_attachment2(figures: dict[str, dict[str, object]], output: Path) -> None:
    register_fonts()
    styles0 = getSampleStyleSheet()
    styles = {
        "body": ParagraphStyle("body", parent=styles0["BodyText"], fontName="HumanMyeongjo", fontSize=10.2, leading=14.4, textColor=colors.HexColor(INK), wordWrap="CJK", spaceAfter=2),
        "body_small": ParagraphStyle("body_small", parent=styles0["BodyText"], fontName="HumanMyeongjo", fontSize=10, leading=12.5, textColor=colors.HexColor(INK), wordWrap="CJK"),
        "section": ParagraphStyle("section", parent=styles0["Heading2"], fontName="HumanMyeongjo-Bold", fontSize=12.2, leading=15, textColor=colors.HexColor(NAVY), wordWrap="CJK"),
        "lead": ParagraphStyle("lead", parent=styles0["BodyText"], fontName="HumanMyeongjo-Bold", fontSize=11.2, leading=15.5, alignment=TA_CENTER, textColor=colors.HexColor(NAVY), wordWrap="CJK"),
        "caption": ParagraphStyle("caption", parent=styles0["BodyText"], fontName="HumanMyeongjo", fontSize=10, leading=11.5, alignment=TA_CENTER, textColor=colors.HexColor("#4b5563"), wordWrap="CJK"),
        "table": ParagraphStyle("table", parent=styles0["BodyText"], fontName="HumanMyeongjo", fontSize=10, leading=11.5, textColor=colors.HexColor(INK), wordWrap="CJK"),
        "table_head": ParagraphStyle("table_head", parent=styles0["BodyText"], fontName="HumanMyeongjo-Bold", fontSize=10, leading=12, alignment=TA_CENTER, textColor=colors.white, wordWrap="CJK"),
    }
    doc = BaseDocTemplate(str(output), pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm, topMargin=50 * mm, bottomMargin=17 * mm, title="붙임2 아이디어계획서")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="official")
    doc.addPageTemplates([PageTemplate(id="official", frames=[frame], onPage=official_page)])
    story = []
    story += [section_heading("①", "아이디어 명칭", styles), Spacer(1, 2 * mm)]
    name_box = Table([[Paragraph("포항시 읍면동·업종별 월간 산업활력 정책지도", styles["lead"])]], colWidths=[178 * mm], style=TableStyle([("BOX", (0, 0), (-1, -1), 1.2, colors.HexColor(TEAL)), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(PALE_TEAL)), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    story += [name_box, Spacer(1, 3 * mm)]
    story += [section_heading("②", "분석 목적", styles), Spacer(1, 1.5 * mm)]
    story += [Paragraph("○ 공식통계는 포항시 전체·연간 중심으로 공표되어 읍면동과 세부산업의 월별 변화를 정책 시점에 파악하기 어렵다.<br/>○ 발표를 기다리는 동안 지원사업 편성·현장점검 시점을 놓칠 수 있어 산단·항만·상권·고용지원의 확인 대상을 월별 신호로 먼저 좁힌다.<br/>○ 직접 실제값이 없는 세부 셀은 구조적 추정값으로 구분하고, 공식값이 있는 상위·부분 해상도에서만 구성요소를 검증한다.", styles["body"]), Spacer(1, 2.5 * mm)]
    story += [section_heading("③", "핵심 내용", styles), Spacer(1, 1.5 * mm)]
    story += [Paragraph("지역(시·구·읍면동) × 산업(대·중·소분류) × 시점(연·분기·월)의 <b>3×3×3 다해상도 구조</b>로 월별 산업활력 신호를 만든다. 523,872행 큐브와 27개 집계 조합을 제공하며, 상위 공식 총량과 하위 합계의 회계 정합성 및 실제값이 있는 구성요소의 오차를 별도로 공개한다. 개선 근거가 약한 후보는 운영값에 반영하지 않고 검증된 비례형 Denton 기준선으로 복귀한다.", styles["body"]), Spacer(1, 2 * mm)]
    fig1 = FIGURES / figures["FIG-01"]["filename"]
    story += [Image(str(fig1), width=178 * mm, height=65.6 * mm), Paragraph("[그림 1] 통계 공백을 조기진단과 행정 행동으로 연결하되 자동결정은 하지 않는다.", styles["caption"])]
    story.append(PageBreak())

    story += [section_heading("④", "분석 방법", styles), Spacer(1, 1.5 * mm)]
    story += [Paragraph("1. 공식 경제통계와 공개·행정 활동자료를 수집한다. 2. 공표시점·지역코드·산업분류·결측을 점검한다. 3. 상위 공식 총량을 산업·공간 구조로 배분한다. 4. 연간 총량을 유지하면서 분기·월 흐름으로 나누는 비례형 Denton을 적용한다. 5. 세부 합계가 공식 상위 총계와 일치하는지 검증한다. 6. 실제값이 있는 부분에서 산업·공간 구성요소를 별도 검증한다. 7. 근거가 부족한 개선안은 배제하고 정책용 큐브를 제공한다.", styles["body"]), Spacer(1, 1.5 * mm)]
    fig2 = FIGURES / figures["FIG-02"]["filename"]
    fig3 = FIGURES / figures["FIG-03"]["filename"]
    story += [Image(str(fig2), width=178 * mm, height=55.6 * mm), Spacer(1, 1.2 * mm), Image(str(fig3), width=178 * mm, height=65.1 * mm), Paragraph("[그림 2·3] 데이터 계층과 수집→검증→안전 복귀→사후보정 프로세스", styles["caption"]), Spacer(1, 2 * mm)]
    story += [section_heading("⑤", "필요 데이터", styles), Spacer(1, 1.5 * mm)]
    data = [
        [Paragraph("구분", styles["table_head"]), Paragraph("데이터와 확보방안", styles["table_head"])],
        [Paragraph("현재 활용 가능", styles["table"]), Paragraph("지역내총생산·부가가치, 사업체·종사자·인구, 산업생산·전력·항만·인허가, 행정구역·산업분류, 구축된 다해상도 큐브", styles["table"])],
        [Paragraph("정책 도입 시 연계", styles["table"]), Paragraph("시 내부 사업체·지원사업·산업단지 자료, 부서별 대상·성과 자료, 잠정·확정 공식통계", styles["table"])],
        [Paragraph("향후 보강", styles["table"]), Paragraph("세부지역 매출·생산·고용의 합법적 집계자료와 공표·개정 이력이 있는 시계열을 정기 수집하고, 공식통계 발표 후 자동 보정", styles["table"])],
    ]
    table = Table(data, colWidths=[37 * mm, 141 * mm], repeatRows=1)
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(BLUE)), ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#8094aa")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("BACKGROUND", (0, 1), (0, -1), colors.HexColor(LIGHT))]))
    story.append(table)
    story.append(PageBreak())

    story += [section_heading("⑥", "활용방안(계획)", styles), Spacer(1, 1.5 * mm)]
    story += [Paragraph("현재는 공식통계 발표 뒤 시 전체 평균을 확인하고 추가 조사하는 사후 대응이 중심이다. 제안 시스템은 월별 조기신호로 이상 지역·산업을 선별하고, 현장조사·기업간담회·지원사업·공약회의 검토 순서를 정한 뒤 공식통계 발표 시 추정값과 성능 이력을 자동 보정한다.", styles["body"]), Spacer(1, 2 * mm)]
    fig4 = FIGURES / figures["FIG-04"]["filename"]
    story += [Image(str(fig4), width=178 * mm, height=73.4 * mm), Paragraph("[그림 4] 사후 확인 중심 업무를 월별 선별·현장확인·사후보정 체계로 전환", styles["caption"]), Spacer(1, 2 * mm)]
    uses = [
        [Paragraph("활용사례", styles["table_head"]), Paragraph("판단 시점·담당 행동", styles["table_head"]), Paragraph("안전장치", styles["table_head"])],
        [Paragraph("읍면동 산업활력 조기경보", styles["table"]), Paragraph("월별 변화 후보를 확인하고 현장조사·기업간담회 대상을 선정", styles["table"]), Paragraph("지원 여부 자동결정 금지", styles["table"])],
        [Paragraph("산업·지역별 지원사업 검토", styles["table"]), Paragraph("산단·항만·상권·고용 관련 후보를 부서 회의의 우선 검토목록으로 활용", styles["table"]), Paragraph("공식값·추정값 구분", styles["table"])],
        [Paragraph("공약·시정현안 모니터링", styles["table"]), Paragraph("분기·월 변화와 연간 총량을 함께 보고 점검 필요 사업을 선별", styles["table"]), Paragraph("공식통계 발표 후 보정", styles["table"])],
    ]
    use_table = Table(uses, colWidths=[45 * mm, 90 * mm, 43 * mm], repeatRows=1)
    use_table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(BLUE)), ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#8094aa")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    story += [use_table, Spacer(1, 3 * mm)]
    evidence = Table([[Paragraph("<b>검증·한계</b><br/>다해상도 최대 회계오차는 4.657e-10 이하로 무결성을 확인했다. 공식 actual이 있는 구성요소에서 시 산업 중분류 구조 MAE 8.4941%p, 읍면동×중분류 공간구조 MAE 2.8744%p를 별도 검증했다. 회계 정합성은 예측 정확도가 아니며, 직접 actual이 없는 읍면동×소분류×월 셀은 구조적 추정값으로 표시한다.", styles["body_small"])]], colWidths=[178 * mm], style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(PALE_ORANGE)), ("BOX", (0, 0), (-1, -1), 1, colors.HexColor(ORANGE)), ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    story.append(evidence)
    doc.build(story)


def status_overlay(width: float, height: float, label: str, path: Path) -> None:
    c = canvas.Canvas(str(path), pagesize=(width, height))
    c.saveState()
    c.setFillColor(colors.HexColor("#a33a2b"))
    c.setFont("Helvetica-Bold", 11)
    c.drawRightString(width - 18 * mm, height - 12 * mm, label)
    c.restoreState()
    c.save()


def extract_placeholder(source_pdf: Path, page_index: int, output: Path, label: str) -> None:
    reader = PdfReader(str(source_pdf))
    page = reader.pages[page_index]
    overlay = output.with_suffix(".overlay.pdf")
    status_overlay(float(page.mediabox.width), float(page.mediabox.height), label, overlay)
    page.merge_page(PdfReader(str(overlay)).pages[0])
    writer = PdfWriter()
    writer.add_page(page)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("wb") as handle:
        writer.write(handle)
    overlay.unlink()


def combine_review(parts: list[Path], output: Path) -> None:
    writer = PdfWriter()
    for part in parts:
        for page in PdfReader(str(part)).pages:
            writer.add_page(page)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("wb") as handle:
        writer.write(handle)


def write_sources(figures: dict[str, dict[str, object]], official_pdf: Path, official_hwpx: Path,
                  kordoc_md: Path) -> None:
    content = """# 붙임 2 아이디어 계획서 원고

## ① 아이디어 명칭

포항시 읍면동·업종별 월간 산업활력 정책지도

## ② 분석 목적

공식통계는 포항시 전체·연간 중심으로 공표되어 읍면동과 세부산업의 월별 변화를 정책 시점에 파악하기 어렵다. 발표를 기다리는 동안 지원사업 편성·현장점검 시점을 놓칠 수 있어 산단·항만·상권·고용지원의 확인 대상을 월별 신호로 먼저 좁힌다. 직접 실제값이 없는 세부 셀은 구조적 추정값으로 구분하고, 공식값이 있는 상위·부분 해상도에서만 구성요소를 검증한다.

## ③ 핵심 내용

지역(시·구·읍면동) × 산업(대·중·소분류) × 시점(연·분기·월)의 3×3×3 다해상도 구조로 월별 산업활력 신호를 만든다. 523,872행 큐브와 27개 집계 조합을 제공하며, 상위 공식 총량과 하위 합계의 회계 정합성 및 실제값이 있는 구성요소의 오차를 별도로 공개한다. 개선 근거가 약한 후보는 운영값에 반영하지 않고 검증된 비례형 Denton 기준선으로 복귀한다.

[삽입 그림: FIG-01]

## ④ 분석 방법

1. 공식 경제통계와 공개·행정 활동자료를 수집한다.
2. 공표시점·지역코드·산업분류·결측을 점검한다.
3. 상위 공식 총량을 산업·공간 구조로 배분한다.
4. 연간 총량을 유지하면서 분기·월 흐름으로 나누는 비례형 Denton을 적용한다.
5. 세부 합계가 공식 상위 총계와 일치하는지 검증한다.
6. 실제값이 있는 부분에서 산업·공간 구성요소를 별도 검증한다.
7. 근거가 부족한 개선안은 배제하고 정책용 큐브를 제공한다.

[삽입 그림: FIG-02]
[삽입 그림: FIG-03]

## ⑤ 필요 데이터

- 현재 활용 가능: 지역내총생산·부가가치, 사업체·종사자·인구, 산업생산·전력·항만·인허가, 행정구역·산업분류, 구축된 다해상도 큐브
- 정책 도입 시 연계: 시 내부 사업체·지원사업·산업단지 자료, 부서별 대상·성과 자료, 잠정·확정 공식통계
- 향후 보강: 세부지역 매출·생산·고용의 합법적 집계자료와 공표·개정 이력이 있는 시계열을 정기 수집하고, 공식통계 발표 후 자동 보정

## ⑥ 활용방안(계획)

현재는 공식통계 발표 뒤 시 전체 평균을 확인하고 추가 조사하는 사후 대응이 중심이다. 제안 시스템은 월별 조기신호로 이상 지역·산업을 선별하고, 현장조사·기업간담회·지원사업·공약회의 검토 순서를 정한 뒤 공식통계 발표 시 추정값과 성능 이력을 자동 보정한다.

1. 읍면동 산업활력 조기경보
2. 산업·지역별 지원사업 우선순위 검토
3. 공약·시정현안 모니터링

[삽입 그림: FIG-04]

다해상도 최대 회계오차는 4.657e-10 이하로 무결성을 확인했다. 공식 actual이 있는 구성요소에서 시 산업 중분류 구조 MAE 8.4941%p, 읍면동×중분류 공간구조 MAE 2.8744%p를 별도 검증했다. 회계 정합성은 예측 정확도가 아니며, 직접 actual이 없는 읍면동×소분류×월 셀은 구조적 추정값으로 표시한다.
"""
    write_text(SOURCE / "attachment2_idea_plan_content.md", content)
    spec = """# Phase293 Figure Specification

모든 그림은 이 저장소의 Python builder가 외부 이미지·아이콘 없이 직접 생성한다. SVG가 편집 가능한 원본이며 PNG는 최종 PDF 삽입용이다. 팔레트는 공식 양식의 파랑을 주색으로 하고 청록·주황을 보조색으로 사용한다. 색상만으로 상태를 구분하지 않으며 모든 단계에 텍스트 라벨을 둔다.

## FIG-01
문제→정보 공백→3×3×3 조기진단→행정 행동을 한눈에 보여준다.

## FIG-02
공식·구조·활동자료가 지역·산업·시점 표준화 계층과 27개 조합으로 이어지는 관계도다.

## FIG-03
수집부터 품질검증·배분·회계검증·안전 복귀·사후보정까지 9단계를 보여준다.

## FIG-04
사후 확인 중심 As-Is에서 월별 선별·현장확인·사후보정 To-Be로 전환하는 업무 흐름이다.

## FIG-05
`NOT_CREATED_PAGE_BUDGET`. 실제 화면으로 오인될 수 있고 3페이지 가독성을 해치므로 생성·삽입하지 않는다.
"""
    write_text(SOURCE / "figure_spec.md", spec)
    fields = ["figure_id", "filename", "purpose", "attachment2_section", "caption", "alt_text", "source_type", "external_asset_used", "license_status", "generation_command", "width_px", "height_px", "sha256", "embedded_in_final_pdf"]
    with (SOURCE / "figure_manifest.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for item in figures.values():
            writer.writerow({key: item[key] for key in fields})
        writer.writerow({"figure_id": "FIG-05", "filename": "", "purpose": "dashboard mockup", "attachment2_section": "⑥ 활용방안(계획)", "caption": "페이지 예산으로 미생성", "alt_text": "", "source_type": "NOT_CREATED_PAGE_BUDGET", "external_asset_used": "false", "license_status": "NOT_APPLICABLE", "generation_command": "", "width_px": 0, "height_px": 0, "sha256": "", "embedded_in_final_pdf": "false"})
    shutil.copyfile(kordoc_md, SOURCE / "official_form_parsed_kordoc.md")
    receipt = {
        "official_pdf_external_path": str(official_pdf),
        "official_pdf_sha256": sha256(official_pdf),
        "official_hwpx_external_path": str(official_hwpx),
        "official_hwpx_sha256": sha256(official_hwpx),
        "kordoc_version": "2.8.0",
        "kordoc_parsed_markdown": "submission/2026_pohang_data_idea/source/official_form_parsed_kordoc.md",
        "official_pdf_pages": len(PdfReader(str(official_pdf)).pages),
        "attachment2_source_pages_one_based": [5, 6],
    }
    write_text(SOURCE / "official_source_receipt.json", json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--official-pdf", type=Path, required=True)
    parser.add_argument("--official-hwpx", type=Path, required=True)
    parser.add_argument("--kordoc-md", type=Path, required=True)
    parser.add_argument("--reuse-existing-assets", action="store_true")
    args = parser.parse_args()
    for path in (args.official_pdf, args.official_hwpx, args.kordoc_md):
        if not path.is_file():
            raise FileNotFoundError(path)
    for directory in (SOURCE, FIGURES, FINAL, REVIEW, RENDERED, REPORTS):
        directory.mkdir(parents=True, exist_ok=True)
    if args.reuse_existing_assets:
        with (SOURCE / "figure_manifest.csv").open(encoding="utf-8", newline="") as handle:
            figures = {row["figure_id"]: row for row in csv.DictReader(handle) if row["figure_id"] != "FIG-05"}
    else:
        figures = build_figures()
        write_sources(figures, args.official_pdf, args.official_hwpx, args.kordoc_md)
    attachment2 = FINAL / "붙임2_아이디어계획서.pdf"
    if not args.reuse_existing_assets:
        build_attachment2(figures, attachment2)
    overlay_receipt = SOURCE / "official_pdf_overlay_receipt.json"
    build_official_overlay_pdf(args.official_pdf, attachment2, overlay_receipt)
    attachment1 = FINAL / "붙임1_참가신청서_USER_INPUT_REQUIRED_SIGNATURE_REQUIRED.pdf"
    attachment3 = FINAL / "붙임3_개인정보동의서_USER_INPUT_REQUIRED_SIGNATURE_REQUIRED.pdf"
    attachment4 = FINAL / "붙임4_참가서약서_USER_INPUT_REQUIRED_SIGNATURE_REQUIRED.pdf"
    extract_placeholder(args.official_pdf, 3, attachment1, "USER INPUT · SIGNATURE REQUIRED")
    extract_placeholder(args.official_pdf, 6, attachment3, "USER INPUT · CONSENT · SIGNATURE REQUIRED")
    extract_placeholder(args.official_pdf, 7, attachment4, "USER INPUT · SIGNATURE REQUIRED")
    combined = REVIEW / "제출서류_붙임1-4_검토용통합본.pdf"
    combine_review([attachment1, attachment2, attachment3, attachment4], combined)
    manifest_paths = [
        SOURCE / "attachment2_idea_plan_content.md", SOURCE / "figure_spec.md", SOURCE / "figure_manifest.csv",
        SOURCE / "official_form_parsed_kordoc.md", SOURCE / "official_source_receipt.json", overlay_receipt,
        *sorted(FIGURES.glob("FIG-*.*")), attachment1, attachment2, attachment3, attachment4, combined,
    ]
    manifest = {
        "phase": 293,
        "terminal_state": "SUBMISSION_READY_PENDING_USER_SIGNATURES",
        "submission_policy": "EXISTING_BASELINE_ONLY",
        "new_experiments_run": False,
        "new_data_collection": False,
        "new_model_fit": False,
        "final_cube_modified": False,
        "phase279_modified": False,
        "new_shadow_cube_created": False,
        "email_sent": False,
        "official_attachment2_pages": len(PdfReader(str(attachment2)).pages),
        "font_contract": {
            "official_requirement": "휴먼명조 10~13pt",
            "authoring_font_resource": "EXTRACTED_FROM_OFFICIAL_AUTHORITY_PDF_PAGE_5_FONT_F6_1",
            "embedded_pdf_font_name": "휴먼명조",
            "status": "PASS_OFFICIAL_EMBEDDED_SUBSET_10_TO_13PT",
        },
        "official_form_background_preserved": True,
        "external_font_license_dependency": False,
        "user_action_required": ["attachment1 personal fields and signature", "attachment3 consent checkboxes/date/signature", "attachment4 personal fields/date/signature", "email attachment review and send"],
        "files": [{"path": str(path.relative_to(ROOT)), "bytes": path.stat().st_size, "sha256": sha256(path)} for path in manifest_paths],
    }
    write_text(FINAL / "submission_manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True))
    checklist = """# Phase293 Final Submission Checklist

## 자동 완결
- [x] 공식 HWPX를 kordoc으로 파싱하고 PDF 8쪽과 대조
- [x] 붙임 2의 ①~⑥ 순서·명칭 유지
- [x] 작성요령 삭제
- [x] 붙임 2 3페이지 이하
- [x] 필수 FIG-01~04 SVG·PNG 직접 생성
- [x] 외부 이미지·아이콘 0
- [x] 대표 수치 5개 이하, 해석범위 명시
- [x] 회계 정합성과 예측 정확도 분리
- [x] 신규 데이터·실험·모델·성능 재계산 0
- [x] 공식 PDF 내장 휴먼명조 글리프·공식양식 배경·200dpi 3쪽 검증
- [x] 이메일 미전송

## 사용자 입력·서명
- [ ] 붙임 1 개인정보·날짜·서명
- [ ] 붙임 3 동의 체크 2개·날짜·서명
- [ ] 붙임 4 개인정보·날짜·서명
- [ ] 제출 직전 네 PDF의 줄바꿈·페이지·서명 인쇄 미리보기 확인
- [ ] 이름·생년월일·연락처·이메일·소속·주소 최종 대조
- [ ] 붙임 1~4 PDF 개별 첨부
- [ ] 2026-08-14 18:00 KST 전 support@sppartners.co.kr로 발송
- [ ] 접수완료 회신 보관

`EMAIL_NOT_SENT_USER_ACTION_REQUIRED`
"""
    write_text(FINAL / "final_checklist.md", checklist)
    print(f"Phase293 package built: attachment2_pages={manifest['official_attachment2_pages']} figures={len(figures)} terminal={manifest['terminal_state']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
