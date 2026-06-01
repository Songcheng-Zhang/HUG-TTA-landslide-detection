"""Compose Figure 10 using the bundled C&G figure script."""

from __future__ import annotations

import runpy
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIGURE_SCRIPT = ROOT / "figures" / "make_figure10_software_implementation.py"


def main() -> None:
    if not FIGURE_SCRIPT.exists():
        raise FileNotFoundError(f"Figure script not found: {FIGURE_SCRIPT}")
    runpy.run_path(str(FIGURE_SCRIPT), run_name="__main__")


if __name__ == "__main__":
    main()
