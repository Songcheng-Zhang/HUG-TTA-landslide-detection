"""Grad-CAM scaffold for model interpretation."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Grad-CAM for a trained HUG-TTA model.")
    parser.add_argument("--checkpoint", type=Path, help="Restricted model checkpoint, not included.")
    parser.add_argument("--image", type=Path, default=Path("examples/demo_synthetic/rgb.png"))
    parser.add_argument("--target-layer", default="decoder")
    parser.add_argument("--output", type=Path, default=Path("outputs/gradcam_overlay.png"))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    print("[INFO] Grad-CAM entry point")
    print(f"[INFO] Image: {args.image}")
    print(f"[INFO] Target layer: {args.target_layer}")
    print(f"[INFO] Output: {args.output}")
    if args.checkpoint is None:
        print("[WARN] No checkpoint supplied. The public repository excludes restricted weights.")
        print("[WARN] Use src/hug_tta/gradcam.py with your trained model to reproduce manuscript panels.")
    else:
        print(f"[INFO] Checkpoint: {args.checkpoint}")


if __name__ == "__main__":
    main()
