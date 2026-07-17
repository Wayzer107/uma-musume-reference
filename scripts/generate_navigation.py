"""Generate the Task 3 navigation shells and complete, incomplete source map."""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

import yaml


ROOT_ORDER = [
    "scenarios/index",
    "uniques/index",
    "reviews/index",
    "breeding/index",
    "competitive/index",
    "mechanics/index",
    "progression/index",
    "support-cards/index",
    "training/index",
    "community/index",
    "credits-license",
]

PAGE_TITLES = {
    "scenarios/index.md": "Scenario Guides",
    "scenarios/ura.md": "URA",
    "scenarios/aoharu.md": "Aoharu",
    "scenarios/make-a-new-track.md": "Make a New Track",
    "scenarios/grand-live.md": "Grand Live",
    "scenarios/grandmasters.md": "Grandmasters",
    "scenarios/project-larc.md": "Project L'Arc",
    "scenarios/other-scenarios.md": "Other Scenarios",
    "uniques/index.md": "What Uniques to Inherit",
    "reviews/index.md": "Uma Musume Reviews",
    "breeding/index.md": "Breeding",
    "competitive/index.md": "Competitive Play",
    "mechanics/index.md": "Skills and Race Mechanics",
    "progression/index.md": "Gacha and Progression",
    "support-cards/index.md": "Support Cards",
    "training/index.md": "Training Fundamentals",
    "community/index.md": "Circles and In-Game Events",
    "credits-license.md": "Credits and Licence",
}

SCENARIO_CHILDREN = [
    "ura",
    "aoharu",
    "make-a-new-track",
    "grand-live",
    "grandmasters",
    "project-larc",
    "other-scenarios",
]

OTHER_SCENARIO_LINKS = [
    ("U.A.F.", "https://docs.google.com/document/d/1s4fKD7aLnZ0Y7toxAjmsuIjfYr0RAhmKF0ndYsCXebM"),
    ("Great Food Festival", "https://docs.google.com/document/d/1hBjeQ6J9SQVIOm5sfysy_G2L4ZNRC_ng_-aPZxFLlXg/edit"),
    ("Run! Mecha Umamusume", "https://docs.google.com/document/d/1kmCbUtdQap3YtXnnGRrdk-_Di3pXaATnJBrPACPQcAc/edit?tab=t.0#heading=h.z64zq6esp2wx"),
    ("Twinkle Legends", "https://docs.google.com/document/d/1pOYzeqdeFJsDJT_HmXtfB7_S-I6D7AY_GYidXUNZsTI/edit?tab=t.0#heading=h.z64zq6esp2wx"),
    ("Design Your Island", "https://docs.google.com/document/d/1v9w4Tr48Xh5mXWHSLGGUU_XEYY148t7wqPd9120QjBU/edit?tab=t.0#heading=h.z64zq6esp2wx"),
]


def slug(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", normalized).strip("-") or "source-heading"


def destination_for(heading: dict) -> str:
    title, page = heading["title"].strip(), heading["page"]
    lower = title.lower()
    if "what uniques to inherit" in lower:
        return "uniques/index.md"
    support_build_scenarios = {
        "Project L’Arc": "project-larc.md",
        "Grandmasters": "grandmasters.md",
        "Grand Live": "grand-live.md",
        "Aoharu": "aoharu.md",
        "Make A New Track": "make-a-new-track.md",
    }
    if title in support_build_scenarios and page <= 70:
        return f"scenarios/{support_build_scenarios[title]}"
    scenario_names = {
        "(ura)": "ura.md", "(aoharu)": "aoharu.md", "(mant)": "make-a-new-track.md",
        "(grand live)": "grand-live.md", "(grandmasters)": "grandmasters.md", "(l’arc)": "project-larc.md",
    }
    for key, filename in scenario_names.items():
        if key in lower:
            return f"scenarios/{filename}"
    if title in {"Run! Mecha Umamusume"} or any(key in lower for key in ["(u.a.f.)", "(gff)", "(ttl)", "(dyi)"]):
        return "scenarios/other-scenarios.md"
    if 91 <= page <= 97:
        return "scenarios/make-a-new-track.md"
    if 98 <= page <= 102:
        return "scenarios/grand-live.md"
    if 108 <= page <= 109:
        return "scenarios/aoharu.md"
    if 42 <= page <= 66:
        return "progression/index.md"
    if 67 <= page <= 74 or 214 <= page <= 217:
        return "support-cards/index.md"
    if 75 <= page <= 86 or 106 <= page <= 107 or 110 <= page <= 122 or page == 213:
        return "training/index.md"
    if 123 <= page <= 159:
        return "reviews/index.md"
    if 160 <= page <= 163:
        return "breeding/index.md"
    if 164 <= page <= 197:
        return "competitive/index.md"
    if 198 <= page <= 212:
        return "community/index.md"
    return "mechanics/index.md"


def write_pages(docs: Path, entries: list[dict]) -> None:
    by_destination: dict[str, list[dict]] = defaultdict(list)
    for entry in entries:
        by_destination[entry["destination"]].append(entry)
    for relative, title in PAGE_TITLES.items():
        path = docs / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        page_entries = by_destination.get(relative, [])
        lines = [f"# {title}", ""]
        if page_entries:
            first = page_entries[0]
            lines += [f"<!-- source: pages {first['source_page']}; headings: {first['source_heading']} -->", ""]
        if relative == "scenarios/index.md":
            lines += ["```{toctree}", ":maxdepth: 1", "", *SCENARIO_CHILDREN, "```", ""]
        if relative == "scenarios/other-scenarios.md":
            lines += [*[f"- [{name}]({url})" for name, url in OTHER_SCENARIO_LINKS], ""]
        for entry in page_entries:
            lines += [f"<!-- source: pages {entry['source_page']}; headings: {entry['source_heading']} -->", f"<a id=\"{entry['anchor']}\"></a>", ""]
        path.write_text("\n".join(lines), encoding="utf-8")


def generate(inventory_path: Path, map_path: Path, docs: Path) -> None:
    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    occurrences: dict[tuple[str, int], int] = defaultdict(int)
    entries: list[dict] = []
    for heading in inventory["headings"]:
        title, page = heading["title"], heading["page"]
        key = (slug(title), page)
        occurrences[key] += 1
        occurrence = occurrences[key]
        destination = destination_for(heading)
        entry = {
            "source_heading": title,
            "source_page": page,
            "source_occurrence": occurrence,
            "destination": destination,
            "anchor": f"{slug(title)}-{page}-{occurrence}",
            "migration_kind": "external" if destination == "scenarios/other-scenarios.md" else "internal",
            "migrated": False,
            "reviewed": False,
        }
        if heading.get("outline_missing"):
            entry["outline_missing"] = True
        entries.append(entry)
    map_path.write_text(yaml.safe_dump(entries, allow_unicode=True, sort_keys=False), encoding="utf-8")
    write_pages(docs, entries)
    index = docs / "index.md"
    index.write_text("# Uma Musume Reference\n\n<!-- Theme: sphinx_rtd_theme -->\n\n```{toctree}\n:maxdepth: 2\n\n" + "\n".join(ROOT_ORDER) + "\n```\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, default=Path("data/source-inventory.json"))
    parser.add_argument("--map", dest="map_path", type=Path, default=Path("data/source-map.yml"))
    parser.add_argument("--docs", type=Path, default=Path("docs"))
    args = parser.parse_args()
    generate(args.inventory, args.map_path, args.docs)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
