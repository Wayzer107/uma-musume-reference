import json
from pathlib import Path

import yaml


def write_fixture(tmp_path: Path, entries: list[dict], document: str = "# Destination\n\n<!-- source: pages 42; headings: O\u2019Brian -->\n\n<a id=\"obrien\"></a>\n\nhttps://example.com/source\n", headings: list[dict] | None = None) -> tuple[Path, Path, Path]:
    inventory = tmp_path / "inventory.json"
    source_map = tmp_path / "map.yml"
    docs = tmp_path / "docs"
    docs.mkdir()
    inventory.write_text(json.dumps({"start_page": 42, "end_page": 237, "headings": headings or [{"title": "O\u2019Brian", "page": 42, "level": 1}], "urls": [{"page": 42, "url": "https://example.com/source"}]}), encoding="utf-8")
    source_map.write_text(yaml.safe_dump(entries, allow_unicode=True, sort_keys=False), encoding="utf-8")
    (docs / "destination.md").write_text(document, encoding="utf-8")
    return inventory, source_map, docs


def complete_entry(**changes: object) -> dict:
    entry = {"source_heading": "O'Brian", "source_page": 42, "destination": "destination.md", "anchor": "obrien", "migration_kind": "internal", "migrated": True, "reviewed": True}
    entry.update(changes)
    return entry


def test_audit_passes_strictly_with_typographic_apostrophe_identifier(tmp_path: Path) -> None:
    from scripts.audit_migration import audit

    inventory, source_map, docs = write_fixture(tmp_path, [complete_entry()])

    assert audit(inventory, source_map, docs) == []


def test_audit_reports_unmapped_duplicate_and_invalid_mapping_fields(tmp_path: Path) -> None:
    from scripts.audit_migration import audit

    entries = [
        complete_entry(destination="missing.md", anchor="", migrated=False, reviewed=False),
        complete_entry(source_page=41),
        complete_entry(),
        {"source_heading": "Unknown", "source_page": 42, "destination": "destination.md", "anchor": "obrien", "migration_kind": "internal", "migrated": True, "reviewed": True},
    ]
    inventory, source_map, docs = write_fixture(tmp_path, entries, "# Destination\n")

    diagnostics = audit(inventory, source_map, docs)

    assert diagnostics == sorted(diagnostics)
    assert any("duplicate mapping: O\u2019Brian" in item for item in diagnostics)
    assert any("unmapped heading: O\u2019Brian" in item for item in diagnostics)
    assert any("unknown heading: Unknown" in item for item in diagnostics)
    assert any("pre-scope source page: O'Brian (41)" in item for item in diagnostics)
    assert any("missing destination: missing.md" in item for item in diagnostics)
    assert any("missing anchor: O'Brian" in item for item in diagnostics)
    assert any("missing provenance: O'Brian" in item for item in diagnostics)
    assert any("missing URL: https://example.com/source" in item for item in diagnostics)
    assert any("migrated without destination content: O'Brian" in item for item in diagnostics)
    assert any("reviewed without destination content: O'Brian" in item for item in diagnostics)


def test_progress_mode_allows_only_incomplete_flags(tmp_path: Path) -> None:
    from scripts.audit_migration import audit

    inventory, source_map, docs = write_fixture(tmp_path, [complete_entry(migrated=False, reviewed=False)])

    assert any("incomplete mapping" in item for item in audit(inventory, source_map, docs))
    assert audit(inventory, source_map, docs, allow_incomplete=True) == []


def test_audit_requires_a_distinct_correct_page_mapping_for_repeated_titles(tmp_path: Path) -> None:
    from scripts.audit_migration import audit

    repeated = [{"title": "Repeated", "page": 42, "level": 1}, {"title": "Repeated", "page": 43, "level": 1}]
    entries = [complete_entry(source_heading="Repeated", source_page=42), complete_entry(source_heading="Repeated", source_page=42)]
    inventory, source_map, docs = write_fixture(tmp_path, entries, headings=repeated)

    diagnostics = audit(inventory, source_map, docs, allow_incomplete=True)

    assert "duplicate mapping: Repeated (page 42)" in diagnostics
    assert "unmapped heading: Repeated (page 43)" in diagnostics


def test_audit_rejects_provenance_bound_to_an_unrelated_anchor(tmp_path: Path) -> None:
    from scripts.audit_migration import audit

    document = """# Destination

<!-- source: pages 42; headings: O’Brian -->
<a id="unrelated"></a>

<!-- source: pages 42; headings: Other -->
<a id="obrien"></a>

https://example.com/source
"""
    inventory, source_map, docs = write_fixture(tmp_path, [complete_entry()], document)

    diagnostics = audit(inventory, source_map, docs)

    assert "missing provenance: O'Brian" in diagnostics
    assert "migrated without destination content: O'Brian" in diagnostics
    assert "reviewed without destination content: O'Brian" in diagnostics


def test_audit_rejects_same_page_provenance_for_the_wrong_heading(tmp_path: Path) -> None:
    from scripts.audit_migration import audit

    document = """# Destination

<!-- source: pages 42; headings: Other -->
<a id="obrien"></a>

O’Brian
https://example.com/source
"""
    inventory, source_map, docs = write_fixture(tmp_path, [complete_entry()], document)

    assert "missing provenance: O'Brian" in audit(inventory, source_map, docs)


def test_audit_rejects_blank_inventory_and_map_titles(tmp_path: Path) -> None:
    from scripts.audit_migration import audit

    blank = complete_entry(source_heading=" ", anchor="blank")
    document = """# Destination

<!-- source: pages 42; headings: -->
<a id="blank"></a>

https://example.com/source
"""
    inventory, source_map, docs = write_fixture(
        tmp_path,
        [blank],
        document,
        headings=[{"title": " ", "page": 42, "level": 1}],
    )

    diagnostics = audit(inventory, source_map, docs)

    assert "blank inventory heading: page 42" in diagnostics
    assert "blank mapped heading: page 42" in diagnostics
