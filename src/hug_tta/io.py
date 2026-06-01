"""I/O helpers with optional geospatial dependencies."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image


def read_rgb(path: Path) -> np.ndarray:
    """Read an RGB image using Pillow."""

    return np.asarray(Image.open(path).convert("RGB"))


def read_alpha(path: Path) -> np.ndarray:
    """Read an alpha/valid-footprint image using Pillow."""

    return np.asarray(Image.open(path).convert("L"))


def write_mask(path: Path, mask: np.ndarray) -> None:
    """Write a binary or probability mask as an 8-bit PNG."""

    arr = mask.astype(np.float32)
    if arr.max() <= 1.0:
        arr = arr * 255.0
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(path)
