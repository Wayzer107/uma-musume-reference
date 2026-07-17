from __future__ import annotations

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def test_prepare_pages_module_creates_nojekyll_marker(tmp_path: Path) -> None:
    html_directory = tmp_path / "html"
    html_directory.mkdir()

    result = subprocess.run(
        [sys.executable, "-m", "scripts.prepare_pages", str(html_directory)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert html_directory.joinpath(".nojekyll").is_file()
