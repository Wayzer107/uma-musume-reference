from __future__ import annotations

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_reviews_and_breeding_are_separate_in_navigation_order() -> None:
    index = (ROOT / "docs" / "index.md").read_text(encoding="utf-8")
    assert index.index("reviews/index") < index.index("breeding/index")

    reviews = (ROOT / "docs" / "reviews" / "index.md").read_text(encoding="utf-8")
    breeding = (ROOT / "docs" / "breeding" / "index.md").read_text(encoding="utf-8")
    assert "# 1* Umas" in reviews
    assert "# Beginning Breeding Strategy" in breeding
    assert "Beginning Breeding Strategy" not in reviews


def test_task_five_sections_are_not_duplicated_and_have_required_anchors() -> None:
    pages = {
        "reviews/index.md": ["uma-musume-reviews-123-1", "1-umas-124-1", "2-umas-125-1", "3-umas-127-1"],
        "breeding/index.md": ["beginning-breeding-strategy-160-1", "advanced-breeding-strategy-161-1"],
        "competitive/index.md": ["pvp-stadium-164-1", "pvp-champions-meeting-171-1", "league-of-heroes-188-1", "monthly-match-189-1", "cm-skill-rankings-192-1"],
        "mechanics/index.md": ["skills-218-1", "stadium-pvp-skill-rankings-225-1", "uma-racing-strategies-232-1", "races-234-1", "technical-information-237-1"],
    }
    for relative_path, anchors in pages.items():
        text = (ROOT / "docs" / relative_path).read_text(encoding="utf-8")
        for anchor in anchors:
            assert text.count(f'<a id="{anchor}"></a>') == 1


def test_task_five_mappings_are_reviewed_only_after_migration() -> None:
    entries = yaml.safe_load((ROOT / "data" / "source-map.yml").read_text(encoding="utf-8"))
    task_five_destinations = {"reviews/index.md", "breeding/index.md", "competitive/index.md", "mechanics/index.md"}
    for entry in entries:
        if entry["destination"] in task_five_destinations:
            assert entry["migrated"] is True
            assert entry["reviewed"] is True
