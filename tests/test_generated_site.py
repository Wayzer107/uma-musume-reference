from __future__ import annotations

from pathlib import Path
import re

import yaml

from scripts.audit_migration import audit


ROOT = Path(__file__).resolve().parents[1]


def test_reviews_and_breeding_are_separate_in_navigation_order() -> None:
    index = (ROOT / "docs" / "index.md").read_text(encoding="utf-8")
    assert index.index("reviews/index") < index.index("breeding/index")

    reviews = (ROOT / "docs" / "reviews" / "index.md").read_text(encoding="utf-8")
    breeding = (ROOT / "docs" / "breeding" / "index.md").read_text(encoding="utf-8")
    assert "## 1* Umas" in reviews
    assert "## Beginning Breeding Strategy" in breeding
    assert "Beginning Breeding Strategy" not in reviews


def test_consolidated_destinations_have_one_page_h1_and_nested_source_sections() -> None:
    entries = yaml.safe_load((ROOT / "data" / "source-map.yml").read_text(encoding="utf-8"))
    for relative_path in {entry["destination"] for entry in entries}:
        text = (ROOT / "docs" / relative_path).read_text(encoding="utf-8")
        assert len(re.findall(r"^# ", text, re.MULTILINE)) == 1, relative_path

    expected_sections = {
        "reviews/index.md": "## Uma Musume Reviews",
        "breeding/index.md": "## Beginning Breeding Strategy",
        "competitive/index.md": "## PvP - Stadium",
        "mechanics/index.md": "## Skills",
    }
    for relative_path, expected_section in expected_sections.items():
        text = (ROOT / "docs" / relative_path).read_text(encoding="utf-8")
        assert expected_section in text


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


def test_task_six_mappings_are_complete_unique_and_reference_existing_local_images() -> None:
    entries = yaml.safe_load((ROOT / "data" / "source-map.yml").read_text(encoding="utf-8"))
    destinations = {
        "progression/index.md",
        "support-cards/index.md",
        "training/index.md",
        "community/index.md",
    }
    task_entries = [entry for entry in entries if entry["destination"] in destinations]

    assert task_entries
    assert len({(entry["source_heading"], entry["source_page"], entry.get("source_occurrence", 1)) for entry in task_entries}) == len(task_entries)
    for entry in task_entries:
        assert (ROOT / "docs" / entry["destination"]).is_file()
        assert entry["migrated"] is True
        assert entry["reviewed"] is True

    for destination in destinations:
        document = (ROOT / "docs" / destination).read_text(encoding="utf-8")
        for target in re.findall(r"!\[[^]]*\]\(([^)]+)\)", document):
            if "://" not in target and not target.startswith("#"):
                asset = target.split("#", 1)[0]
                assert (ROOT / "docs" / destination).parent.joinpath(asset).resolve().is_file()


def test_task_six_review_corrections_preserve_link_lists_chart_and_emote_asset() -> None:
    support_cards = (ROOT / "docs" / "support-cards" / "index.md").read_text(encoding="utf-8")
    training = (ROOT / "docs" / "training" / "index.md").read_text(encoding="utf-8")
    community = (ROOT / "docs" / "community" / "index.md").read_text(encoding="utf-8")

    for url in [
        "https://pbs.twimg.com/media/Fu4DJgeaYAIVuWH?format=jpg&name=large",
        "https://media.discordapp.net/attachments/814322761253912587/1101883073211142278/image.png?width=450&height=426",
        "https://gametora.com/umamusume/supports/20012-agnes-tachyon",
        "https://gametora.com/umamusume/supports/30017-smart-falcon",
        "https://gametora.com/umamusume/supports/30121-mihono-bourbon",
        "https://gametora.com/umamusume/supports/30076-silence-suzuka",
        "https://gametora.com/umamusume/supports",
        "https://www.youtube.com/watch?v=GUpJqL3qItU",
        "https://www.youtube.com/watch?v=iavtVTpUmxk",
    ]:
        assert url in support_cards

    assert training.count("https://www.youtube.com/watch?v=") >= 11
    assert "| Runner | Leader | Betweener | Chaser |" in training
    assert "![Japanese in-game emote translation reference]" in community
    assert (ROOT / "docs" / "_static" / "images" / "community" / "emote-translations.png").is_file()


def test_attribution_and_cc_by_nc_license_are_complete() -> None:
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    normalized_license = re.sub(r"\s+", " ", license_text)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    credits = (ROOT / "docs" / "credits-license.md").read_text(encoding="utf-8")

    assert "Creative Commons Attribution-NonCommercial 4.0 International Public License" in license_text
    assert "Section 1 -- Definitions" in license_text
    for required in (
        "Adapter's License",
        "Section 2 -- Scope",
        "Every recipient of the Licensed Material automatically receives an offer",
        "Section 3 -- License Conditions",
        "Section 4 -- Sui Generis Database Rights",
        "Section 5 -- Disclaimer of Warranties and Limitation of Liability",
        "Section 6 -- Term and Termination",
        "Section 7 -- Other Terms and Conditions",
        "Section 8 -- Interpretation",
        "Creative Commons is not a party to its public licenses",
    ):
        assert required in normalized_license
    for text in (readme, credits):
        for required in ("Erzzy", "celery", "KuromiAK", "Ko-fi", "CC BY-NC 4.0"):
            assert required in text
        assert "https://ko-fi.com/erzzy" in text
        assert "https://creativecommons.org/licenses/by-nc/4.0/" in text


def test_layout_footer_is_configured_for_every_rendered_page() -> None:
    layout = (ROOT / "docs" / "_templates" / "layout.html").read_text(encoding="utf-8")
    conf = (ROOT / "docs" / "conf.py").read_text(encoding="utf-8")
    css = (ROOT / "docs" / "_static" / "custom.css").read_text(encoding="utf-8")

    assert '{% extends "!layout.html" %}' in layout
    assert "site-attribution-footer" in layout
    assert "Erzzy" in layout
    assert "templates_path" in conf
    assert ".site-attribution-footer" in css


def test_training_formula_links_and_tables_are_mobile_safe() -> None:
    training = (ROOT / "docs" / "training" / "index.md").read_text(encoding="utf-8")
    css = (ROOT / "docs" / "_static" / "custom.css").read_text(encoding="utf-8")
    formula_urls = re.findall(r"https://www\.wolframalpha\.com/input/\?i=\S+", training)

    assert formula_urls
    assert all(f"<{url.strip('<>')}>" in training for url in formula_urls)
    table_rule = re.search(r"table\s*\{(?P<body>.*?)\}", css, re.DOTALL)
    assert table_rule
    declarations = table_rule.group("body")
    assert re.search(r"\bwidth:\s*100%\s*;", declarations)
    assert re.search(r"\bbox-sizing:\s*border-box\s*;", declarations)
    assert re.search(r"\boverflow-x:\s*auto\s*;", declarations)


def test_strict_audit_is_complete_and_preserves_each_source_url() -> None:
    inventory_path = ROOT / "data" / "source-inventory.json"
    assert audit(inventory_path, ROOT / "data" / "source-map.yml", ROOT / "docs") == []

    inventory = __import__("json").loads(inventory_path.read_text(encoding="utf-8"))
    source = "\n".join(path.read_text(encoding="utf-8") for path in ROOT.joinpath("docs").rglob("*.md"))
    assert all(item["url"] in source for item in inventory["urls"])


def test_all_local_images_and_internal_fragments_resolve() -> None:
    documents = list(ROOT.joinpath("docs").rglob("*.md"))
    anchors: dict[Path, set[str]] = {}
    for document in documents:
        content = document.read_text(encoding="utf-8")
        anchors[document.resolve()] = set(re.findall(r'<a id="([^"]+)"></a>', content))

    for document in documents:
        content = document.read_text(encoding="utf-8")
        for match in re.finditer(
            r"^```\{image\}\s+(\S+)\s*$\n(?P<options>(?:(?::[^\n]*\n)|(?:\s*\n))*)```",
            content,
            re.MULTILINE,
        ):
            target = match.group(1)
            options = match.group("options")
            alt = re.search(r"^:alt:\s*(.+?)\s*$", options, re.MULTILINE)
            assert alt and alt.group(1).strip(), f"missing image alt text for {target} in {document}"
            assert (document.parent / target).resolve().is_file(), f"missing local image {target} in {document}"
        for target in re.findall(r"!?\[[^]]*\]\(([^)]+)\)", content):
            target = target.strip("<>").split(maxsplit=1)[0]
            if "://" in target or target.startswith("mailto:"):
                continue
            path_text, separator, fragment = target.partition("#")
            target_path = (document.parent / path_text).resolve() if path_text else document.resolve()
            if path_text:
                assert target_path.is_file(), f"missing local target {target} in {document}"
            if separator:
                assert fragment in anchors.get(target_path, set()), f"missing fragment {target} in {document}"


def test_pages_workflow_builds_and_deploys_the_verified_static_site() -> None:
    workflow_path = ROOT / ".github" / "workflows" / "pages.yml"
    assert workflow_path.is_file()

    workflow = yaml.safe_load(workflow_path.read_text(encoding="utf-8"))
    assert workflow[True] == {"push": {"branches": ["main"]}, "workflow_dispatch": {}}
    assert workflow["permissions"] == {"contents": "read", "pages": "write", "id-token": "write"}

    build = workflow["jobs"]["build"]
    assert build["permissions"] == {"contents": "read"}
    build_steps = build["steps"]
    assert {step.get("uses") for step in build_steps if "uses" in step} >= {
        "actions/checkout@v6",
        "actions/setup-python@v6",
        "actions/configure-pages@v5",
        "actions/upload-pages-artifact@v4",
    }
    assert any(step.get("with", {}).get("python-version") == "3.13" for step in build_steps)
    commands = "\n".join(step.get("run", "") for step in build_steps)
    assert "python -m pip install -r requirements.txt -r requirements-dev.txt" in commands
    assert "python -m pytest -q" in commands
    assert "python -m scripts.audit_migration --inventory data/source-inventory.json --map data/source-map.yml --docs docs" in commands
    assert "python -m sphinx -W --keep-going -b html docs docs/_build/html" in commands
    assert "python -m scripts.prepare_pages docs/_build/html" in commands
    assert "touch " not in commands
    assert any(step.get("with", {}).get("path") == "docs/_build/html" for step in build_steps)

    deploy = workflow["jobs"]["deploy"]
    assert deploy["needs"] == "build"
    assert deploy["permissions"] == {"pages": "write", "id-token": "write"}
    assert deploy["environment"] == {"name": "github-pages", "url": "${{ steps.deployment.outputs.page_url }}"}
    assert any(step.get("uses") == "actions/deploy-pages@v4" for step in deploy["steps"])
