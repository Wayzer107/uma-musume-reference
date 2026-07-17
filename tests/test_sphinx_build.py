from __future__ import annotations

import subprocess
import sys
import json
from pathlib import Path

import yaml


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def test_html_build_writes_the_expected_home_page(tmp_path: Path) -> None:
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "scripts.site_tasks",
            "html",
            "--output",
            str(tmp_path),
        ],
        cwd=REPOSITORY_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr

    page = (tmp_path / "index.html").read_text(encoding="utf-8")
    assert "Uma Musume Reference" in page
    assert "sphinx_rtd_theme" in page


def test_navigation_and_source_map_skeleton_are_auditable() -> None:
    index = (REPOSITORY_ROOT / "docs" / "index.md").read_text(encoding="utf-8")
    expected_order = [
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
    positions = [index.index(item) for item in expected_order]
    assert positions == sorted(positions)

    scenarios = (REPOSITORY_ROOT / "docs" / "scenarios" / "index.md").read_text(encoding="utf-8")
    assert scenarios.count("other-scenarios") == 1
    other_scenarios = (REPOSITORY_ROOT / "docs" / "scenarios" / "other-scenarios.md").read_text(encoding="utf-8")
    assert [line for line in other_scenarios.splitlines() if line.startswith("- [")] == [
        "- [U.A.F.](https://docs.google.com/document/d/1s4fKD7aLnZ0Y7toxAjmsuIjfYr0RAhmKF0ndYsCXebM)",
        "- [Great Food Festival](https://docs.google.com/document/d/1hBjeQ6J9SQVIOm5sfysy_G2L4ZNRC_ng_-aPZxFLlXg/edit)",
        "- [Run! Mecha Umamusume](https://docs.google.com/document/d/1kmCbUtdQap3YtXnnGRrdk-_Di3pXaATnJBrPACPQcAc/edit?tab=t.0#heading=h.z64zq6esp2wx)",
        "- [Twinkle Legends](https://docs.google.com/document/d/1pOYzeqdeFJsDJT_HmXtfB7_S-I6D7AY_GYidXUNZsTI/edit?tab=t.0#heading=h.z64zq6esp2wx)",
        "- [Design Your Island](https://docs.google.com/document/d/1v9w4Tr48Xh5mXWHSLGGUU_XEYY148t7wqPd9120QjBU/edit?tab=t.0#heading=h.z64zq6esp2wx)",
    ]
    for external_only in ["uaf", "great-food-festival", "run-mecha-umamusume", "twinkle-legends", "design-your-island"]:
        assert not (REPOSITORY_ROOT / "docs" / "scenarios" / f"{external_only}.md").exists()

    inventory = json.loads((REPOSITORY_ROOT / "data" / "source-inventory.json").read_text(encoding="utf-8"))
    entries = yaml.safe_load((REPOSITORY_ROOT / "data" / "source-map.yml").read_text(encoding="utf-8"))
    assert len(entries) == len(inventory["headings"])
    for entry in entries:
        assert {"source_heading", "source_page", "destination", "anchor", "migration_kind", "migrated", "reviewed"} <= entry.keys()
        destination = REPOSITORY_ROOT / "docs" / entry["destination"]
        text = destination.read_text(encoding="utf-8")
        assert f"<!-- source: pages {entry['source_page']}; headings: {entry['source_heading']} -->" in text
