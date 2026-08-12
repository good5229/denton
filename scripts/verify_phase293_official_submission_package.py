#!/usr/bin/env python3
"""Independent fail-closed checks for the Phase293 official submission package."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image
import pypdfium2 as pdfium
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "submission/2026_pohang_data_idea"
FINAL = SUB / "final"
SOURCE = SUB / "source"
RENDERED = SUB / "review/attachment2_rendered_pages"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def pdf_text(path: Path) -> str:
    return "\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)


def dark_pixels_in_pdf_rect(image: Image.Image, rect: tuple[float, float, float, float], scale: float) -> int:
    """Count dark pixels in a PDF-coordinate rectangle (origin bottom-left)."""
    x0, y0, x1, y1 = rect
    height = image.height
    crop = image.crop((int(x0 * scale), int(height - y1 * scale), int(x1 * scale), int(height - y0 * scale)))
    grayscale = crop.convert("L")
    values = grayscale.get_flattened_data() if hasattr(grayscale, "get_flattened_data") else grayscale.getdata()
    return sum(1 for value in values if value < 110)


def main() -> int:
    attachment2 = FINAL / "붙임2_아이디어계획서.pdf"
    manifest_path = FINAL / "submission_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    require(manifest["terminal_state"] == "SUBMISSION_READY_PENDING_USER_SIGNATURES", "terminal state")
    require(manifest["font_contract"]["official_requirement"] == "휴먼명조 10~13pt" and manifest["font_contract"]["status"] == "PASS_OFFICIAL_EMBEDDED_SUBSET_10_TO_13PT", "exact official font contract")
    require(manifest["official_form_background_preserved"] is True and manifest["external_font_license_dependency"] is False, "official form/font provenance")
    for field in ("new_experiments_run", "new_data_collection", "new_model_fit", "final_cube_modified", "phase279_modified", "new_shadow_cube_created", "email_sent"):
        require(manifest[field] is False, f"forbidden mutation: {field}")

    reader = PdfReader(str(attachment2))
    require(len(reader.pages) == 3, "Attachment2 must be exactly three pages")
    require(all(abs(float(page.mediabox.width) - 595.2756) < 1 and abs(float(page.mediabox.height) - 841.8898) < 1 for page in reader.pages), "A4 page contract")
    text = pdf_text(attachment2)
    headings = ["아이디어 명칭", "분석 목적", "핵심 내용", "분석 방법", "필요 데이터", "활용방안(계획)"]
    positions = [text.find(item) for item in headings]
    require(all(position >= 0 for position in positions) and positions == sorted(positions), "exact ordered headings")
    forbidden = ["작성 요령", "TODO", "PLACEHOLDER", "Phase293", "AI가 공식통계보다 정확", "독립 외부검증을 완료"]
    require(not any(token in text for token in forbidden), "forbidden final-PDF token")
    require("523,872" in text and "27개" in text and "4.657e-10" in text and "8.4941%p" in text and "2.8744%p" in text, "five representative slots")
    font_names = {
        str(font.get_object().get("/BaseFont", ""))
        for page in reader.pages
        for font in page["/Resources"].get("/Font", {}).values()
    }
    require(any("HumanMyeongjoOfficialSubset" in name for name in font_names), "embedded official 휴먼명조 subset")
    overlay_receipt = json.loads((SOURCE / "official_pdf_overlay_receipt.json").read_text(encoding="utf-8"))
    require(overlay_receipt["official_form_background_preserved"] is True and overlay_receipt["external_font_files_used"] == 0, "official overlay provenance")
    require(overlay_receipt["visible_text_mode"] == "OFFICIAL_FONT_GLYPH_OUTLINES", "visible official-font outline mode")
    require(overlay_receipt["output_sha256"] == sha256(attachment2), "official overlay output hash")

    # Semantic extraction alone previously produced a false green when visible
    # text vanished on pages 1–2. Rasterize known interior regions and require
    # substantial visible ink, excluding the official form borders.
    rendered_pdf = pdfium.PdfDocument(str(attachment2))
    scale = 2.0
    visual_receipts = [
        (0, (70, 566, 520, 603), 300, "page1 summary visible text"),
        (1, (60, 507, 330, 535), 180, "page2 diagram heading visible text"),
        (2, (190, 608, 405, 637), 180, "page3 title visible text"),
    ]
    for page_index, rect, minimum, label in visual_receipts:
        image = rendered_pdf[page_index].render(scale=scale).to_pil()
        require(dark_pixels_in_pdf_rect(image, rect, scale) >= minimum, label)
    rendered_pdf.close()

    listed = {item["path"]: item for item in manifest["files"]}
    for relative, item in listed.items():
        path = ROOT / relative
        require(path.is_file(), f"missing manifest file: {relative}")
        require(path.stat().st_size == item["bytes"] and sha256(path) == item["sha256"], f"manifest mismatch: {relative}")

    with (SOURCE / "figure_manifest.csv").open(encoding="utf-8", newline="") as handle:
        figures = list(csv.DictReader(handle))
    require(len(figures) == 5, "FIG-01..05 registry")
    embedded = [row for row in figures if row["embedded_in_final_pdf"] == "true"]
    require({row["figure_id"] for row in embedded} == {"FIG-01", "FIG-02", "FIG-03", "FIG-04"}, "four embedded figures")
    fig5 = next(row for row in figures if row["figure_id"] == "FIG-05")
    require(fig5["source_type"] == "NOT_CREATED_PAGE_BUDGET" and fig5["embedded_in_final_pdf"] == "false", "FIG-05 page-budget disposition")
    for row in embedded:
        png = SOURCE / "figures" / row["filename"]
        svg = SOURCE / "figures" / (Path(row["filename"]).stem + ".svg")
        require(png.is_file() and svg.is_file(), f"missing figure {row['figure_id']}")
        require(sha256(png) == row["sha256"], f"figure hash {row['figure_id']}")
        svg_rel = str(svg.relative_to(ROOT))
        require(svg_rel in listed and listed[svg_rel]["sha256"] == sha256(svg), f"SVG manifest hash {row['figure_id']}")
        with Image.open(png) as image:
            require(image.width >= 1600 and image.height >= 500, f"figure resolution {row['figure_id']}")
        svg_text = svg.read_text(encoding="utf-8")
        require("<image" not in svg_text and "xlink:href" not in svg_text and "<path" in svg_text, f"self-contained outlined SVG {row['figure_id']}")
        require(row["external_asset_used"] == "false", f"external asset {row['figure_id']}")

    claim_rows = list(csv.DictReader((SOURCE / "claim_ledger.csv").open(encoding="utf-8", newline="")))
    require(len(claim_rows) == 22 and len({row["claim_id"] for row in claim_rows}) == 22, "claim ledger identity")
    require(sorted(row["representative_numeric_slot"] for row in claim_rows if row["representative_numeric_slot"] != "NONE") == ["1", "2", "3", "4", "5"], "exactly five number slots")

    placeholders = sorted(FINAL.glob("붙임*_USER_INPUT_REQUIRED_SIGNATURE_REQUIRED.pdf"))
    require(len(placeholders) == 3, "three user-input placeholders")
    require(not (FINAL / "붙임1_참가신청서.pdf").exists() and not (FINAL / "붙임3_개인정보동의서.pdf").exists() and not (FINAL / "붙임4_참가서약서.pdf").exists(), "no false submission-ready placeholders")
    require(len(PdfReader(str(SUB / "review/제출서류_붙임1-4_검토용통합본.pdf")).pages) == 6, "review bundle page count")

    rendered = sorted(RENDERED.glob("page-*.png"))
    require(len(rendered) == 3, "three 200dpi renders")
    for page in rendered:
        with Image.open(page) as image:
            require(image.width >= 1600 and image.height >= 2300, f"200dpi render: {page.name}")

    # Protect the two highest-risk authoritative outputs.
    require(sha256(ROOT / "data/processed/partial_stats_phase45_pohang_final_multiresolution_cube.parquet") == "372abf8ac70386fdc6e17eaedf51ed1a2785c8191d58fbf957751461e5399f63", "final cube changed")
    cached = subprocess.run(["git", "diff", "--cached", "--binary", "--", "nationwide", "reports/partial_statistics_estimation_phase257_pps_api_smoke.md", "reports/partial_statistics_estimation_phase267_mof_port_cargo_nationwide.md", "reports/partial_statistics_estimation_phase268_port_cargo_transport_gate.md"], cwd=ROOT, check=True, capture_output=True).stdout
    require(hashlib.sha256(cached).hexdigest() == "be602f7ef2b3ee787e5063c8db02f4917f9177266bf5aab5d5174cb9af4be9b4", "pre-existing staged patch changed")

    print("Phase293 official submission package verification: PASS")
    print("pages=3 figures_embedded=4 representative_numbers=5 placeholders=3 email_sent=false")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"Phase293 verification: FAIL: {exc}", file=sys.stderr)
        raise
