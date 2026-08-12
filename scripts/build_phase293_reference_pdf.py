#!/usr/bin/env python3
"""Split kordoc's stacked SVG and build a paginated archival PDF."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

from lxml import etree
from PIL import Image, ImageDraw
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen.canvas import Canvas


SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"
NS = {"svg": SVG_NS}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def split_pages(stacked_svg: Path, output_dir: Path) -> list[Path]:
    tree = etree.parse(str(stacked_svg))
    root = tree.getroot()
    defs = root.find(f"{{{SVG_NS}}}defs")
    if defs is None:
        raise RuntimeError("kordoc SVG has no defs block")
    symbols = {
        child.get("id"): child
        for child in defs
        if child.tag == f"{{{SVG_NS}}}symbol" and child.get("id")
    }
    clip_paths = [
        child for child in defs if child.tag == f"{{{SVG_NS}}}clipPath"
    ]
    pages = root.xpath("./svg:g[@data-page]", namespaces=NS)
    output_dir.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    for index, page in enumerate(pages, start=1):
        page_root = etree.Element(
            f"{{{SVG_NS}}}svg",
            nsmap={None: SVG_NS, "xlink": XLINK_NS},
            viewBox="0 0 595.28 841.89",
            width="595.28pt",
            height="841.89pt",
            attrib={
                "font-family": root.get("font-family", "serif"),
                "{http://www.w3.org/XML/1998/namespace}space": "preserve",
            },
        )
        page_defs = etree.SubElement(page_root, f"{{{SVG_NS}}}defs")
        for clip in clip_paths:
            page_defs.append(copy.deepcopy(clip))
        referenced: set[str] = set()
        for use in page.xpath(".//svg:use", namespaces=NS):
            href = use.get("href") or use.get(f"{{{XLINK_NS}}}href") or ""
            if href.startswith("#"):
                referenced.add(href[1:])
        for symbol_id in sorted(referenced):
            symbol = symbols.get(symbol_id)
            if symbol is not None:
                page_defs.append(copy.deepcopy(symbol))
        page_copy = copy.deepcopy(page)
        page_copy.attrib.pop("transform", None)
        page_root.append(page_copy)
        page_path = output_dir / f"page-{index:03d}.svg"
        etree.ElementTree(page_root).write(
            str(page_path), encoding="utf-8", xml_declaration=True
        )
        paths.append(page_path)
    return paths


def render_svg_pages(svg_pages: list[Path], png_dir: Path, pixel_width: int) -> list[Path]:
    png_dir.mkdir(parents=True, exist_ok=True)
    output: list[Path] = []
    for svg_page in svg_pages:
        subprocess.run(
            [
                "qlmanage",
                "-t",
                "-s",
                str(pixel_width),
                "-o",
                str(png_dir),
                str(svg_page),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        rendered = png_dir / f"{svg_page.name}.png"
        if not rendered.exists():
            raise RuntimeError(f"Quick Look did not render {svg_page}")
        output.append(rendered)
    return output


def build_pdf(png_pages: list[Path], output_pdf: Path) -> None:
    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    canvas = Canvas(str(output_pdf), pagesize=A4, pageCompression=1)
    width, height = A4
    for page in png_pages:
        canvas.drawImage(str(page), 0, 0, width=width, height=height, mask="auto")
        canvas.showPage()
    canvas.save()


def build_contact_sheets(png_pages: list[Path], output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    sheets: list[Path] = []
    thumb_w, thumb_h = 320, 452
    cols, rows = 4, 3
    margin, label_h = 24, 30
    per_sheet = cols * rows
    for sheet_index in range(0, len(png_pages), per_sheet):
        selected = png_pages[sheet_index : sheet_index + per_sheet]
        sheet = Image.new(
            "RGB",
            (margin * 2 + cols * thumb_w, margin * 2 + rows * (thumb_h + label_h)),
            "#E8EDF3",
        )
        draw = ImageDraw.Draw(sheet)
        for offset, page in enumerate(selected):
            image = Image.open(page).convert("RGB")
            image.thumbnail((thumb_w - 12, thumb_h - 12), Image.Resampling.LANCZOS)
            col, row = offset % cols, offset // cols
            x = margin + col * thumb_w + (thumb_w - image.width) // 2
            y = margin + row * (thumb_h + label_h)
            sheet.paste(image, (x, y))
            page_number = sheet_index + offset + 1
            draw.text((margin + col * thumb_w + 8, y + thumb_h), f"PAGE {page_number}", fill="#13263A")
        sheet_path = output_dir / f"reference_report_contact_sheet_{len(sheets) + 1:02d}.png"
        sheet.save(sheet_path, "PNG", optimize=True)
        sheets.append(sheet_path)
    return sheets


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("stacked_svg", type=Path)
    parser.add_argument("output_pdf", type=Path)
    parser.add_argument("--review-dir", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--pixel-width", type=int, default=1654)
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="phase293_reference_pdf_") as tmp_name:
        tmp = Path(tmp_name)
        svg_pages = split_pages(args.stacked_svg, tmp / "svg")
        png_pages = render_svg_pages(svg_pages, tmp / "png", args.pixel_width)
        build_pdf(png_pages, args.output_pdf)
        contacts = build_contact_sheets(png_pages, args.review_dir)

    receipt = {
        "purpose": "usable_pdf_rendition_of_reference_hwpx",
        "renderer": "kordoc_4.7.2_layout_svg_plus_macos_quicklook_raster_pdf",
        "stacked_svg_sha256": sha256(args.stacked_svg),
        "page_count": len(svg_pages),
        "pixel_width": args.pixel_width,
        "output_pdf": str(args.output_pdf),
        "output_pdf_sha256": sha256(args.output_pdf),
        "contact_sheets": [
            {"path": str(path), "sha256": sha256(path)} for path in contacts
        ],
        "limitation": "PDF is a high-resolution kordoc layout rendition. The original HWPX remains the authoritative editable file.",
    }
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
