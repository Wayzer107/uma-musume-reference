"""Create a page-bounded, reproducible inventory of PDF headings and links."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import fitz


def build_inventory(pdf_path: Path, start_page: int, end_page: int) -> dict:
    """Return outline headings and URI annotations in the inclusive page range."""
    with fitz.open(pdf_path) as document:
        if start_page < 1 or end_page < start_page or end_page > document.page_count:
            raise ValueError(f"invalid inclusive page range {start_page}-{end_page}")

        headings = [
            {"title": title, "page": page, "level": level}
            for level, title, page in document.get_toc(simple=True)
            if start_page <= page <= end_page and title.strip()
        ]
        urls = []
        for page_number in range(start_page, end_page + 1):
            for link in document[page_number - 1].get_links():
                if link["kind"] == fitz.LINK_URI and link.get("uri"):
                    urls.append({"page": page_number, "url": link["uri"]})

    return {
        "source_pdf": pdf_path.name,
        "start_page": start_page,
        "end_page": end_page,
        "headings": headings,
        "urls": urls,
    }


def _apply_overrides(inventory: dict, overrides_path: Path) -> dict:
    overrides = json.loads(overrides_path.read_text(encoding="utf-8"))
    additions = overrides.get("additional_headings", [])
    inventory["headings"].extend(additions)
    inventory["headings"].sort(key=lambda item: item["page"])
    return inventory


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--start-page", type=int, required=True)
    parser.add_argument("--end-page", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--overrides", type=Path)
    args = parser.parse_args()
    inventory = build_inventory(args.pdf, args.start_page, args.end_page)
    if args.overrides:
        inventory = _apply_overrides(inventory, args.overrides)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
