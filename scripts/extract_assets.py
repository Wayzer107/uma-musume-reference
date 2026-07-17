"""Extract embedded PDF images with byte-level deduplication."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import fitz


def extract_page_images(pdf_path: Path, page_numbers: list[int], output_dir: Path) -> list[Path]:
    """Extract unique embedded images and record every requested-page placement."""
    output_dir.mkdir(parents=True, exist_ok=True)
    assets: dict[str, dict] = {}
    with fitz.open(pdf_path) as document:
        for page_number in page_numbers:
            if page_number < 1 or page_number > document.page_count:
                raise ValueError(f"page {page_number} is outside the document")
            page = document[page_number - 1]
            for image_info in page.get_images(full=True):
                xref = image_info[0]
                extracted = document.extract_image(xref)
                image_bytes = extracted["image"]
                digest = hashlib.sha256(image_bytes).hexdigest()
                extension = extracted["ext"]
                asset = assets.get(digest)
                if asset is None:
                    filename = f"{digest}.{extension}"
                    path = output_dir / filename
                    path.write_bytes(image_bytes)
                    asset = {"sha256": digest, "file": filename, "placements": []}
                    assets[digest] = asset
                for rect in page.get_image_rects(xref):
                    asset["placements"].append(
                        {"page": page_number, "xref": xref, "rect": [rect.x0, rect.y0, rect.x1, rect.y1]}
                    )
    manifest = {"assets": [assets[digest] for digest in sorted(assets)]}
    (output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return [output_dir / item["file"] for item in manifest["assets"]]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--pages", type=int, nargs="+", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    extract_page_images(args.pdf, args.pages, args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
