"""Launch the C&G Figure 10 research-prototype GUI."""

from __future__ import annotations

import runpy
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GUI_SCRIPT = ROOT / "gui" / "hug_tta_research_prototype.py"


def main() -> None:
    if not GUI_SCRIPT.exists():
        raise FileNotFoundError(f"GUI script not found: {GUI_SCRIPT}")
    runpy.run_path(str(GUI_SCRIPT), run_name="__main__")


if __name__ == "__main__":
    main()
