from __future__ import annotations

import argparse
import subprocess
import sys


DEFAULT_OUTPUTS = {
    "html": "docs/_build/html",
    "linkcheck": "docs/_build/linkcheck",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run site build tasks.")
    parser.add_argument("task", choices=("html", "linkcheck", "test"))
    parser.add_argument("--output")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.task == "test":
        return subprocess.run([sys.executable, "-m", "pytest", "-q"], check=False).returncode

    output = args.output or DEFAULT_OUTPUTS[args.task]
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "sphinx",
            "-W",
            "--keep-going",
            "-b",
            args.task,
            "docs",
            output,
        ],
        check=False,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
