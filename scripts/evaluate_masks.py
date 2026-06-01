"""Evaluate a predicted binary mask against a reference mask."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hug_tta.metrics import binary_metrics


def read_mask(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("L")) > 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Evaluate binary landslide masks.")
    parser.add_argument("--prediction", type=Path, default=ROOT / "examples" / "demo_synthetic" / "prediction_mask.png")
    parser.add_argument("--target", type=Path, default=ROOT / "examples" / "demo_synthetic" / "mask.png")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    metrics = binary_metrics(read_mask(args.prediction), read_mask(args.target))
    for key in ("iou", "f1", "precision", "recall"):
        print(f"{key}: {metrics[key]:.4f}")
    print(f"tp: {metrics['tp']:.0f}, fp: {metrics['fp']:.0f}, fn: {metrics['fn']:.0f}")


if __name__ == "__main__":
    main()
