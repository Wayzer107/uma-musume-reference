from __future__ import annotations

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = ROOT / "docs" / "scenarios"


def test_substantive_scenario_pages_contain_their_assigned_guides() -> None:
    expected = {
        "ura.md": ["Advanced Training Strategy (URA)"],
        "aoharu.md": ["Advanced Training Strategy (Aoharu)", "Detailed Scenario Info", "Recorded Example Runs"],
        "make-a-new-track.md": ["Advanced Training Strategy (MANT)", "Schedules", "Racing vs Training", "Item Values"],
        "grand-live.md": ["Advanced Training Strategy (Grand Live)", "Tokens", "Lessons and Songs", "Song Unlocks & Tier List", "Ideal Song Pattern"],
        "grandmasters.md": ["Advanced Training Strategy (Grandmasters)"],
        "project-larc.md": ["Advanced Training Strategy (L’Arc)"],
    }
    for filename, headings in expected.items():
        text = (SCENARIOS / filename).read_text(encoding="utf-8")
        for heading in headings:
            assert f"# {heading}" in text or f"## {heading}" in text


def test_other_scenarios_is_exactly_the_five_outbound_links() -> None:
    text = (SCENARIOS / "other-scenarios.md").read_text(encoding="utf-8")
    assert [line for line in text.splitlines() if line.startswith("- [")] == [
        "- [U.A.F.](https://docs.google.com/document/d/1s4fKD7aLnZ0Y7toxAjmsuIjfYr0RAhmKF0ndYsCXebM)",
        "- [Great Food Festival](https://docs.google.com/document/d/1hBjeQ6J9SQVIOm5sfysy_G2L4ZNRC_ng_-aPZxFLlXg/edit)",
        "- [Run! Mecha Umamusume](https://docs.google.com/document/d/1kmCbUtdQap3YtXnnGRrdk-_Di3pXaATnJBrPACPQcAc/edit?tab=t.0#heading=h.z64zq6esp2wx)",
        "- [Twinkle Legends](https://docs.google.com/document/d/1pOYzeqdeFJsDJT_HmXtfB7_S-I6D7AY_GYidXUNZsTI/edit?tab=t.0#heading=h.z64zq6esp2wx)",
        "- [Design Your Island](https://docs.google.com/document/d/1v9w4Tr48Xh5mXWHSLGGUU_XEYY148t7wqPd9120QjBU/edit?tab=t.0#heading=h.z64zq6esp2wx)",
    ]
    for external_only in ["uaf", "great-food-festival", "run-mecha-umamusume", "twinkle-legends", "design-your-island"]:
        assert not (SCENARIOS / f"{external_only}.md").exists()


def test_inherited_uniques_is_standalone_and_scenario_entries_are_complete() -> None:
    uniques = (ROOT / "docs" / "uniques" / "index.md").read_text(encoding="utf-8")
    assert uniques.count("# What Uniques to Inherit") == 1
    assert "## PvP - Stadium" not in uniques

    entries = yaml.safe_load((ROOT / "data" / "source-map.yml").read_text(encoding="utf-8"))
    destinations = {"scenarios/ura.md", "scenarios/aoharu.md", "scenarios/make-a-new-track.md", "scenarios/grand-live.md", "scenarios/grandmasters.md", "scenarios/project-larc.md", "scenarios/other-scenarios.md", "uniques/index.md"}
    for entry in entries:
        if entry["destination"] in destinations:
            assert entry["migrated"] is True
            assert entry["reviewed"] is True


def test_support_build_diagrams_and_source_links_are_preserved() -> None:
    expected_images = {
        "project-larc.md": ["project-larc-short-mid-build.png", "project-larc-long-build.png"],
        "grandmasters.md": ["grandmasters-flexible-build.png"],
        "grand-live.md": ["grand-live-short-mile-build.png", "grand-live-mid-long-build.png"],
        "make-a-new-track.md": [
            "mant-short-mile-dirt-starter-build.png", "mant-short-mile-dirt-wisdom-build.png",
            "mant-short-mile-dirt-guts-build.png", "mant-mid-long-starter-build.png",
            "mant-mid-long-sr-build.png", "mant-mid-long-power-build.png", "mant-mid-long-guts-build.png",
            "mant-training-items.png", "mant-short-mile-schedule.png", "mant-mid-long-schedule.png",
        ],
    }
    for page, images in expected_images.items():
        text = (SCENARIOS / page).read_text(encoding="utf-8")
        for image in images:
            assert image in text
            assert (ROOT / "docs" / "_static" / "images" / "scenarios" / image).is_file()

    grand_live = (SCENARIOS / "grand-live.md").read_text(encoding="utf-8")
    for url in [
        "https://pbs.twimg.com/media/Fu4DJgeaYAIVuWH?format=jpg&name=large",
        "https://media.discordapp.net/attachments/814322761253912587/1101883073211142278/image.png?width=450&height=426",
        "https://gametora.com/umamusume/supports/20012-agnes-tachyon",
        "https://gametora.com/umamusume/supports/30017-smart-falcon",
        "https://gametora.com/umamusume/supports/30121-mihono-bourbon",
        "https://gametora.com/umamusume/supports/30076-silence-suzuka",
        "https://gametora.com/umamusume/supports/30028-kitasan-black",
    ]:
        assert url in grand_live
    mant = (SCENARIOS / "make-a-new-track.md").read_text(encoding="utf-8")
    assert "https://twitter.com/hosinoujisama/status/1499311510450888707?s=19" in mant
    assert "https://gametora.com/umamusume/nicknames" in mant
    assert "https://gametora.com/umamusume/races" in mant
    assert "https://twitter.com/zekkyosensei/status/1629038850021654529" in (SCENARIOS / "grandmasters.md").read_text(encoding="utf-8")
