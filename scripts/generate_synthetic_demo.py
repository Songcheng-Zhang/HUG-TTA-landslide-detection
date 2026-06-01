"""Generate the public synthetic demo scene.

The generated RGB image, alpha footprint, and binary mask are artificial and
safe to distribute. They are intended only to verify repository plumbing.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hug_tta.synthetic import save_synthetic_demo


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate synthetic HUG-TTA demo data.")
    parser.add_argument("--output", type=Path, default=ROOT / "examples" / "demo_synthetic")
    parser.add_argument("--size", type=int, default=512)
    parser.add_argument("--seed", type=int, default=42)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    save_synthetic_demo(args.output, size=args.size, seed=args.seed)
    print(f"[INFO] Synthetic demo saved to {args.output}")


if __name__ == "__main__":
    main()
