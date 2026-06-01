"""Run Stage-I recall-oriented screening.

For public reproducibility this entry point runs a dependency-light heuristic
demo on synthetic imagery. Manuscript experiments replace this public heuristic
with the trained ResUNet-ASPP + HUG-TTA weights, which are not distributed with
the repository because the source UAV imagery and operational weights are
restricted.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hug_tta.demo_inference import run_demo_inference
from hug_tta.scale import area_px_to_m2


def _parse_scalar(value: str):
    value = value.strip().strip("\"'")
    if value.lower() in {"true", "false"}:
        return value.lower() == "true"
    try:
        if "." in value or "e" in value.lower():
            return float(value)
        return int(value)
    except ValueError:
        return value


def read_flat_config(path: Path) -> dict[str, object]:
    """Read the simple key-value YAML subset used by the public configs."""

    config: dict[str, object] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if key and value:
            config[key] = _parse_scalar(value)
    return config


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Stage-I HUG-TTA screening demo.")
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "demo_synthetic.yaml")
    parser.add_argument("--image", type=Path)
    parser.add_argument("--alpha", type=Path)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--threshold", type=float)
    parser.add_argument("--min-area", type=int)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    config = read_flat_config(args.config) if args.config.exists() else {}
    image_path = args.image or ROOT / str(config.get("image", "examples/demo_synthetic/rgb.png"))
    alpha_path = args.alpha or ROOT / str(config.get("alpha", "examples/demo_synthetic/alpha.png"))
    output_dir = args.output_dir or ROOT / str(config.get("output_dir", "examples/demo_synthetic"))
    threshold = args.threshold if args.threshold is not None else float(config.get("threshold", 0.62))
    min_area = args.min_area if args.min_area is not None else int(config.get("area_filter_px", 120))
    gsd = float(config.get("gsd_m", 0.12))

    print("[INFO] Loading UAV orthomosaic proxy and valid alpha mask...")
    print(f"[INFO] Applying physical scale alignment target={config.get('target_scale', 384)} px")
    print(f"[INFO] Uncertainty gate T_unc={config.get('t_unc', 0.08)}")
    print(f"[INFO] Area filter={min_area} px ({area_px_to_m2(min_area, gsd):.2f} m^2)")
    outputs = run_demo_inference(image_path, alpha_path, output_dir, threshold=threshold, min_area=min_area)
    print(f"[INFO] Probability map: {outputs['probability']}")
    print(f"[INFO] Prediction mask: {outputs['mask']}")
    print("[INFO] Stage-I demo completed.")


if __name__ == "__main__":
    main()
