"""Validate that PDF inventory entries have complete, traceable site mappings."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml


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


def _has_bound_provenance(text: str, page: int, title: str, anchor: str) -> bool:
    """Return whether an exact source marker is immediately bound to its anchor."""
    marker_and_anchor = re.compile(
        r"<!--\s*source:\s*pages\s+(?P<page>\d+);\s*headings:\s*(?P<title>[^\r\n]*?)\s*-->"
        r"\s*<a\s+id=[\"'](?P<anchor>[^\"']+)[\"']\s*></a>",
        re.DOTALL,
    )
    expected_title = _normalize_identifier(title).strip()
    return any(
        int(match.group("page")) == page
        and _normalize_identifier(match.group("title")).strip() == expected_title
        and match.group("anchor") == anchor
        for match in marker_and_anchor.finditer(text)
    )


def _heading_identities(headings: list[dict]) -> tuple[dict[tuple[str, int, int], dict], dict[str, int], dict[tuple[str, int], int]]:
    identities: dict[tuple[str, int, int], dict] = {}
    title_counts: dict[str, int] = {}
    occurrences: dict[tuple[str, int], int] = {}
    for heading in headings:
        title = _normalize_identifier(heading["title"])
        page = heading["page"]
        base = (title, page)
        occurrence = occurrences.get(base, 0) + 1
        occurrences[base] = occurrence
        identities[(title, page, occurrence)] = heading
        title_counts[title] = title_counts.get(title, 0) + 1
    return identities, title_counts, occurrences


def _heading_label(heading: dict, occurrence: int, title_counts: dict[str, int], page_occurrences: dict[tuple[str, int], int]) -> str:
    title = heading["title"]
    if title_counts[_normalize_identifier(title)] == 1:
        return title
    label = f"{title} (page {heading['page']})"
    return f"{label}, occurrence {occurrence}" if page_occurrences[(_normalize_identifier(title), heading["page"])] > 1 else label


def audit(inventory_path: Path, map_path: Path, docs_path: Path, allow_incomplete: bool = False) -> list[str]:
    """Return sorted diagnostics for an inventory/map/docs consistency check."""
    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    entries = _entries(map_path)
    headings = inventory.get("headings", [])
    start_page, end_page = inventory["start_page"], inventory["end_page"]
    expected, title_counts, page_occurrences = _heading_identities(headings)
    diagnostics: list[str] = []
    grouped: dict[tuple[str, int, int], list[dict]] = {}
    for heading in headings:
        if not str(heading.get("title", "")).strip():
            diagnostics.append(f"blank inventory heading: page {heading.get('page')}")
    for entry in entries:
        title = str(entry.get("source_heading", ""))
        page = entry.get("source_page")
        if not title.strip():
            diagnostics.append(f"blank mapped heading: page {page}")
        if not isinstance(page, int) or page < start_page or page > end_page:
            diagnostics.append(f"pre-scope source page: {title} ({page})")
        occurrence = entry.get("source_occurrence", 1)
        key = (_normalize_identifier(title), page, occurrence)
        grouped.setdefault(key, []).append(entry)
        if _normalize_identifier(title) not in title_counts:
            diagnostics.append(f"unknown heading: {title}")
        elif key not in expected:
            diagnostics.append(f"incorrect source identity: {title} (page {page}, occurrence {occurrence})")
    for key, item in expected.items():
        matches = grouped.get(key, [])
        if len(matches) != 1:
            label = _heading_label(item, key[2], title_counts, page_occurrences)
            if len(matches) > 1:
                diagnostics.append(f"duplicate mapping: {label}")
            diagnostics.append(f"unmapped heading: {label}")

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
        bound_provenance = bool(
            text
            and isinstance(page, int)
            and anchor
            and title.strip()
            and _has_bound_provenance(text, page, title, str(anchor))
        )
        if not bound_provenance:
            diagnostics.append(f"missing provenance: {title}")
        if not allow_incomplete and (not entry.get("migrated") or not entry.get("reviewed")):
            diagnostics.append(f"incomplete mapping: {title}")
        content_present = bool(text and anchor and _has_anchor(text, str(anchor)) and bound_provenance)
        if entry.get("migrated") and not content_present:
            diagnostics.append(f"migrated without destination content: {title}")
        if entry.get("reviewed") and not content_present:
            diagnostics.append(f"reviewed without destination content: {title}")
    for url in inventory.get("urls", []):
        if url["url"] not in all_docs:
            diagnostics.append(f"missing URL: {url['url']}")
    return sorted(set(diagnostics))


def _normalize_identifier(value: str) -> str:
    """Normalize apostrophe variants without depending on console encoding."""
    mojibake_right = chr(0x00E2) + chr(0x20AC) + chr(0x2122)
    mojibake_left = chr(0x00E2) + chr(0x20AC) + chr(0x02DC)
    return (
        value.replace(chr(0x2019), "'")
        .replace(chr(0x2018), "'")
        .replace(mojibake_right, "'")
        .replace(mojibake_left, "'")
    )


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
