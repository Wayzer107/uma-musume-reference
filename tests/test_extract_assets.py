from pathlib import Path
import json

import fitz
import pytest


def make_image_pdf(path: Path) -> None:
    image = fitz.Pixmap(fitz.csRGB, fitz.IRect(0, 0, 7, 5), 0)
    image.clear_with(0x7F00FF)
    image_bytes = image.tobytes("png")
    document = fitz.open()
    for _ in range(2):
        page = document.new_page()
        page.insert_image(fitz.Rect(20, 20, 90, 70), stream=image_bytes)
    document.save(path)


def test_extract_page_images_deduplicates_bytes_and_retains_placements(tmp_path: Path) -> None:
    from scripts.extract_assets import extract_page_images

    pdf_path = tmp_path / "images.pdf"
    output_dir = tmp_path / "assets"
    make_image_pdf(pdf_path)

    extracted = extract_page_images(pdf_path, [1, 2], output_dir)

    assert len(extracted) == 1
    image = fitz.Pixmap(extracted[0])
    assert (image.width, image.height) == (7, 5)
    manifest = json.loads((output_dir / "manifest.json").read_text(encoding="utf-8"))
    assert len(manifest["assets"]) == 1
    assert len(manifest["assets"][0]["placements"]) == 2
    assert [item["page"] for item in manifest["assets"][0]["placements"]] == [1, 2]
    assert len(manifest["assets"][0]["sha256"]) == 64


@pytest.mark.parametrize("page_numbers", [[0], [3]])
def test_extract_page_images_rejects_out_of_range_pages(tmp_path: Path, page_numbers: list[int]) -> None:
    from scripts.extract_assets import extract_page_images

    pdf_path = tmp_path / "images.pdf"
    make_image_pdf(pdf_path)

    with pytest.raises(ValueError):
        extract_page_images(pdf_path, page_numbers, tmp_path / "assets")
