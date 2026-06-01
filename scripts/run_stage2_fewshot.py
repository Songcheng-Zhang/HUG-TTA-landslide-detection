"""Stage-II few-shot refinement scaffold.

This script documents the public interface used by the manuscript workflow.
Restricted training imagery and labels are intentionally not included.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Stage-II few-shot refinement scaffold.")
    parser.add_argument("--config", type=Path, default=Path("configs/stage2_fewshot.yaml"))
    parser.add_argument("--screening-mask", type=Path, default=Path("examples/demo_synthetic/prediction_mask.png"))
    parser.add_argument("--fewshot-labels", type=Path, help="Directory with limited-label patches.")
    parser.add_argument("--output-dir", type=Path, default=Path("outputs/stage2_fewshot"))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    print("[INFO] Stage-II few-shot refinement entry point")
    print(f"[INFO] Config: {args.config}")
    print(f"[INFO] Screening mask: {args.screening_mask}")
    print(f"[INFO] Few-shot labels: {args.fewshot_labels or 'not supplied'}")
    print(f"[INFO] Output directory: {args.output_dir}")
    print("[INFO] Public package provides the interface and model components.")
    print("[INFO] Manuscript training data are restricted; see docs/data_availability.md.")


if __name__ == "__main__":
    main()
