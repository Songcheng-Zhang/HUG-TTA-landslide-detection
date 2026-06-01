"""Synthetic landslide-like data for public demos."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image


def generate_synthetic_scene(size: int = 512, seed: int = 42) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Generate an RGB scene, alpha footprint, and binary landslide mask."""

    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:size, 0:size]
    base = np.zeros((size, size, 3), dtype=np.float32)
    base[..., 1] = 95 + 45 * np.sin(xx / 37.0) + rng.normal(0, 10, (size, size))
    base[..., 0] = 55 + 30 * np.sin(yy / 29.0) + rng.normal(0, 8, (size, size))
    base[..., 2] = 45 + 25 * np.cos((xx + yy) / 47.0) + rng.normal(0, 8, (size, size))

    mask = np.zeros((size, size), dtype=bool)
    centers = [(245, 210, 52, 115, -0.42), (310, 300, 36, 74, 0.25), (205, 350, 28, 62, -0.15)]
    for cy, cx, rx, ry, angle in centers:
        ca, sa = np.cos(angle), np.sin(angle)
        x = xx - cx
        y = yy - cy
        xr = ca * x + sa * y
        yr = -sa * x + ca * y
        mask |= (xr / rx) ** 2 + (yr / ry) ** 2 <= 1

    base[mask, 0] += 105
    base[mask, 1] += 45
    base[mask, 2] += 15
    rgb = np.clip(base, 0, 255).astype(np.uint8)

    alpha = np.ones((size, size), dtype=np.uint8) * 255
    alpha[:18, :] = 0
    alpha[:, :14] = 0
    return rgb, alpha, mask.astype(np.uint8) * 255


def save_synthetic_demo(directory: Path, size: int = 512, seed: int = 42) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    rgb, alpha, mask = generate_synthetic_scene(size=size, seed=seed)
    Image.fromarray(rgb).save(directory / "rgb.png")
    Image.fromarray(alpha).save(directory / "alpha.png")
    Image.fromarray(mask).save(directory / "mask.png")
