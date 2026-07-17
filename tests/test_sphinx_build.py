from __future__ import annotations

import subprocess
import sys
from pathlib import Path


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
