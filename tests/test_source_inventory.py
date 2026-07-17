from pathlib import Path

import fitz
import pytest


def make_pdf(path: Path) -> None:
    document = fitz.open()
    first = document.new_page()
    first.insert_text((72, 72), "First heading")
    link = first.insert_link({"kind": fitz.LINK_URI, "from": fitz.Rect(72, 80, 180, 96), "uri": "https://example.com/a?x=1&y=2"})
    assert link is None
    document.new_page().insert_text((72, 72), "Second heading")
    document.set_toc([[1, "First heading", 1], [2, "Second heading", 2]])
    document.save(path)


def test_build_inventory_ignores_whitespace_only_outline_titles(tmp_path: Path) -> None:
    from scripts.source_inventory import build_inventory

    pdf_path = tmp_path / "fixture.pdf"
    document = fitz.open()
    document.new_page()
    document.set_toc([[1, "Real heading", 1], [2, " \t", 1]])
    document.save(pdf_path)

    inventory = build_inventory(pdf_path, 1, 1)

    assert inventory["headings"] == [{"title": "Real heading", "page": 1, "level": 1}]


def test_build_inventory_uses_one_based_pages_and_preserves_uri(tmp_path: Path) -> None:
    from scripts.source_inventory import build_inventory

    pdf_path = tmp_path / "fixture.pdf"
    make_pdf(pdf_path)

    inventory = build_inventory(pdf_path, 1, 2)

    assert inventory["start_page"] == 1
    assert inventory["end_page"] == 2
    assert inventory["headings"] == [
        {"title": "First heading", "page": 1, "level": 1},
        {"title": "Second heading", "page": 2, "level": 2},
    ]
    assert inventory["urls"] == [{"page": 1, "url": "https://example.com/a?x=1&y=2"}]


@pytest.mark.parametrize("start_page,end_page", [(0, 1), (2, 1), (1, 3)])
def test_build_inventory_rejects_invalid_page_bounds(tmp_path: Path, start_page: int, end_page: int) -> None:
    from scripts.source_inventory import build_inventory

    pdf_path = tmp_path / "fixture.pdf"
    make_pdf(pdf_path)

    with pytest.raises(ValueError):
        build_inventory(pdf_path, start_page, end_page)
