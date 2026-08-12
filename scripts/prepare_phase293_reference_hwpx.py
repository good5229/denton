#!/usr/bin/env python3
"""Create a text/style-only HWPX working copy for kordoc analysis.

The source report contains hundreds of megabytes of embedded raster/vector
figures.  Kordoc correctly rejects that archive at its ZIP-bomb safety limit.
This utility preserves every non-BinData member byte-for-byte and omits only
embedded image payloads.  The original is never modified; the reduced copy is
used solely for structure, text, and style extraction.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    kept: list[str] = []
    omitted: list[dict[str, int | str]] = []

    with zipfile.ZipFile(args.source, "r") as source_zip:
        with zipfile.ZipFile(args.output, "w") as output_zip:
            for info in source_zip.infolist():
                if info.filename.startswith("BinData/"):
                    omitted.append(
                        {"path": info.filename, "uncompressed_bytes": info.file_size}
                    )
                    continue
                data = source_zip.read(info.filename)
                clone = zipfile.ZipInfo(info.filename, date_time=info.date_time)
                clone.compress_type = info.compress_type
                clone.external_attr = info.external_attr
                clone.comment = info.comment
                clone.extra = info.extra
                output_zip.writestr(clone, data)
                kept.append(info.filename)

    receipt = {
        "purpose": "kordoc_text_and_style_analysis_only",
        "source_path": str(args.source),
        "source_sha256": sha256(args.source),
        "working_copy_path": str(args.output),
        "working_copy_sha256": sha256(args.output),
        "kept_member_count": len(kept),
        "omitted_bindata_count": len(omitted),
        "omitted_uncompressed_bytes": sum(
            int(item["uncompressed_bytes"]) for item in omitted
        ),
        "omitted_members": omitted,
        "source_modified": False,
    }
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
