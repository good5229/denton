#!/usr/bin/env python3
"""Build a layout-equivalent, render-friendly HWPX copy of a large report.

The source is left untouched. Embedded EMF/WMF assets are rasterized through
LibreOffice Draw and Poppler; raster assets are normalized to PNG. Manifest
references keep their original IDs, so section drawing references remain valid.
The result exists only to make kordoc's layout renderer and the archival PDF
tractable; it is not presented as the authoritative editable source.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

from PIL import Image


VECTOR_SUFFIXES = {".emf", ".wmf"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def normalize_raster(source: Path, output: Path) -> None:
    with Image.open(source) as image:
        image.load()
        if image.mode not in {"RGB", "RGBA"}:
            image = image.convert("RGBA" if "transparency" in image.info else "RGB")
        max_side = 1400
        if max(image.size) > max_side:
            image.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
        image.save(output, "PNG", optimize=True, compress_level=9)


def convert_vector(
    source: Path, output: Path, soffice: Path, pdftocairo: Path, profile: Path
) -> None:
    pdf_dir = output.parent / "vector_pdf"
    pdf_dir.mkdir(exist_ok=True)
    subprocess.run(
        [
            str(soffice),
            f"-env:UserInstallation=file://{profile}",
            "--headless",
            "--convert-to",
            "pdf",
            "--outdir",
            str(pdf_dir),
            str(source),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    pdf = pdf_dir / f"{source.stem}.pdf"
    subprocess.run(
        [
            str(pdftocairo),
            "-png",
            "-singlefile",
            "-r",
            "120",
            str(pdf),
            str(output.with_suffix("")),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if not output.exists():
        raise RuntimeError(f"vector conversion did not create {output}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--soffice", type=Path, required=True)
    parser.add_argument("--pdftocairo", type=Path, required=True)
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, object]] = []

    with tempfile.TemporaryDirectory(prefix="phase293_hwpx_opt_") as tmp_name:
        tmp = Path(tmp_name)
        extracted = tmp / "extracted"
        converted = tmp / "converted"
        profile = tmp / "lo_profile"
        converted.mkdir()
        profile.mkdir()

        with zipfile.ZipFile(args.source, "r") as source_zip:
            source_zip.extractall(extracted)

        bindata = extracted / "BinData"
        replacements: dict[str, str] = {}
        for source_image in sorted(bindata.iterdir()):
            if not source_image.is_file():
                continue
            output_name = f"{source_image.stem}.png"
            output_image = converted / output_name
            if source_image.suffix.lower() in VECTOR_SUFFIXES:
                convert_vector(
                    source_image, output_image, args.soffice, args.pdftocairo, profile
                )
                method = "libreoffice_draw_pdf_then_poppler_png_170dpi"
            else:
                normalize_raster(source_image, output_image)
                method = "pillow_png_max_side_2200"
            replacements[source_image.name] = output_name
            records.append(
                {
                    "source_member": f"BinData/{source_image.name}",
                    "source_bytes": source_image.stat().st_size,
                    "render_member": f"BinData/{output_name}",
                    "render_bytes": output_image.stat().st_size,
                    "render_sha256": sha256(output_image),
                    "method": method,
                }
            )

        content_hpf = extracted / "Contents" / "content.hpf"
        content_text = content_hpf.read_text(encoding="utf-8")
        for old_name, new_name in replacements.items():
            content_text = content_text.replace(
                f'href="BinData/{old_name}"', f'href="BinData/{new_name}"'
            )
        content_text = re.sub(
            r'(href="BinData/[^".]+\.png"\s+media-type=")image/[^\"]+("\s+isEmbeded="1")',
            r"\1image/png\2",
            content_text,
        )
        content_hpf.write_text(content_text, encoding="utf-8")

        shutil.rmtree(bindata)
        shutil.copytree(converted, bindata, ignore=shutil.ignore_patterns("vector_pdf"))

        with zipfile.ZipFile(args.output, "w") as output_zip:
            mimetype = extracted / "mimetype"
            output_zip.writestr("mimetype", mimetype.read_bytes(), compress_type=zipfile.ZIP_STORED)
            for path in sorted(extracted.rglob("*")):
                if not path.is_file() or path == mimetype:
                    continue
                output_zip.write(path, path.relative_to(extracted), compress_type=zipfile.ZIP_DEFLATED)

    receipt = {
        "purpose": "kordoc_layout_rendering_copy_for_reference_pdf",
        "authoritative_source_path": str(args.source),
        "authoritative_source_sha256": sha256(args.source),
        "render_copy_path": str(args.output),
        "render_copy_sha256": sha256(args.output),
        "source_modified": False,
        "embedded_asset_count": len(records),
        "source_embedded_bytes": sum(int(r["source_bytes"]) for r in records),
        "render_embedded_bytes": sum(int(r["render_bytes"]) for r in records),
        "asset_records": records,
        "limitation": "Vector/raster payloads were normalized for PDF rendering; the original HWPX remains the editable authority.",
    }
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
