"""Validate that PDF inventory entries have complete, traceable site mappings."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml


def _identifier(value: str) -> str:
    return value.replace("’", "'").replace("‘", "'")


def _entries(map_path: Path) -> list[dict]:
    loaded = yaml.safe_load(map_path.read_text(encoding="utf-8")) or []
    if isinstance(loaded, dict):
        loaded = loaded.get("mappings", [])
    if not isinstance(loaded, list):
        raise ValueError("source map must be a list or a mapping with a 'mappings' list")
    return loaded


def _has_anchor(text: str, anchor: str) -> bool:
    escaped = re.escape(anchor)
    return bool(re.search(rf"(?:id=[\"']{escaped}[\"']|\({escaped}\)=|^#{{1,6}}\s+.*\{{#{escaped}\}})", text, re.MULTILINE))


def audit(inventory_path: Path, map_path: Path, docs_path: Path, allow_incomplete: bool = False) -> list[str]:
    """Return sorted diagnostics for an inventory/map/docs consistency check."""
    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    entries = _entries(map_path)
    headings = inventory.get("headings", [])
    start_page, end_page = inventory["start_page"], inventory["end_page"]
    expected = {_identifier(item["title"]): item for item in headings}
    diagnostics: list[str] = []
    grouped: dict[str, list[dict]] = {}
    for entry in entries:
        title = str(entry.get("source_heading", ""))
        key = _identifier(title)
        grouped.setdefault(key, []).append(entry)
        if key not in expected:
            diagnostics.append(f"unknown heading: {title}")
        page = entry.get("source_page")
        if not isinstance(page, int) or page < start_page or page > end_page:
            diagnostics.append(f"pre-scope source page: {title} ({page})")
    for key, item in expected.items():
        matches = grouped.get(key, [])
        if len(matches) != 1:
            if len(matches) > 1:
                diagnostics.append(f"duplicate mapping: {item['title']}")
            diagnostics.append(f"unmapped heading: {item['title']}")

    all_docs = "\n".join(path.read_text(encoding="utf-8") for path in sorted(docs_path.rglob("*.md"))) if docs_path.exists() else ""
    for entry in entries:
        title = str(entry.get("source_heading", ""))
        destination = entry.get("destination")
        path = docs_path / str(destination) if destination else None
        text = path.read_text(encoding="utf-8") if path and path.is_file() else ""
        if not text:
            diagnostics.append(f"missing destination: {destination}")
        anchor = entry.get("anchor")
        if not anchor or not text or not _has_anchor(text, str(anchor)):
            diagnostics.append(f"missing anchor: {title}")
        page = entry.get("source_page")
        provenance = f"<!-- source: pages {page}; headings:"
        if not text or provenance not in text or _identifier(title) not in _identifier(text):
            diagnostics.append(f"missing provenance: {title}")
        if not allow_incomplete and (not entry.get("migrated") or not entry.get("reviewed")):
            diagnostics.append(f"incomplete mapping: {title}")
        content_present = bool(text and anchor and _has_anchor(text, str(anchor)) and provenance in text)
        if entry.get("migrated") and not content_present:
            diagnostics.append(f"migrated without destination content: {title}")
        if entry.get("reviewed") and not content_present:
            diagnostics.append(f"reviewed without destination content: {title}")
    for url in inventory.get("urls", []):
        if url["url"] not in all_docs:
            diagnostics.append(f"missing URL: {url['url']}")
    return sorted(set(diagnostics))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--map", dest="map_path", type=Path, required=True)
    parser.add_argument("--docs", type=Path, required=True)
    parser.add_argument("--allow-incomplete", action="store_true")
    args = parser.parse_args()
    diagnostics = audit(args.inventory, args.map_path, args.docs, args.allow_incomplete)
    print("\n".join(diagnostics))
    return 1 if diagnostics else 0


if __name__ == "__main__":
    raise SystemExit(main())
