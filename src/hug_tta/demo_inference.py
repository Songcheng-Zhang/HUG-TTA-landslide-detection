"""Dependency-light Stage-I inference used by the public synthetic demo."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from .adaptation import smooth_probability
from .postprocess import remove_small_components


def heuristic_landslide_probability(rgb: np.ndarray, alpha: np.ndarray | None = None) -> np.ndarray:
    """Estimate landslide-like probability from bare-soil color contrast.

    This is not the trained model used in the manuscript. It is a safe public
    demo that exercises the HUG-TTA I/O, thresholding, and post-processing
    interfaces without distributing restricted weights or imagery.
    """

    arr = rgb.astype(np.float32) / 255.0
    red, green, blue = arr[..., 0], arr[..., 1], arr[..., 2]
    bare_soil = 1.4 * red + 0.35 * green - 0.75 * blue
    bare_soil = (bare_soil - bare_soil.min()) / max(float(bare_soil.max() - bare_soil.min()), 1e-6)
    probability = smooth_probability(bare_soil, passes=3)
    if alpha is not None:
        probability = np.where(alpha > 0, probability, 0.0)
    return probability.astype(np.float32)


def run_demo_inference(
    image_path: Path,
    alpha_path: Path,
    output_dir: Path,
    threshold: float = 0.62,
    min_area: int = 120,
) -> dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    rgb = np.asarray(Image.open(image_path).convert("RGB"))
    alpha = np.asarray(Image.open(alpha_path).convert("L"))
    probability = heuristic_landslide_probability(rgb, alpha)
    mask = probability >= threshold
    mask = remove_small_components(mask, min_area=min_area)

    prob_img = np.clip(probability * 255, 0, 255).astype(np.uint8)
    mask_img = mask.astype(np.uint8) * 255
    probability_path = output_dir / "prediction_probability.png"
    mask_path = output_dir / "prediction_mask.png"
    Image.fromarray(prob_img).save(probability_path)
    Image.fromarray(mask_img).save(mask_path)
    return {"probability": probability_path, "mask": mask_path}
