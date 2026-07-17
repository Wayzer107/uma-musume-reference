from __future__ import annotations

import argparse
from pathlib import Path


def prepare_pages(html_directory: Path) -> None:
    html_directory.joinpath(".nojekyll").touch()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Prepare a generated HTML directory for GitHub Pages."
    )
    parser.add_argument("html_directory", type=Path)
    args = parser.parse_args()
    prepare_pages(args.html_directory)


if __name__ == "__main__":
    main()
