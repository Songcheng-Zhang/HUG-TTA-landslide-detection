"""Physical scale alignment utilities."""

from __future__ import annotations

import numpy as np
from PIL import Image


def _resize_array(array: np.ndarray, size: tuple[int, int], resample: int = Image.BILINEAR) -> np.ndarray:
    image = Image.fromarray(array)
    return np.asarray(image.resize(size, resample=resample))


def align_to_target_scale(patch: np.ndarray, target_scale: int = 384) -> np.ndarray:
    """Resize a UAV patch to the target physical scale used for inference."""

    if patch.ndim not in (2, 3):
        raise ValueError(f"Expected 2-D or 3-D patch, got shape {patch.shape}")
    height, width = patch.shape[:2]
    if height == target_scale and width == target_scale:
        return patch.copy()
    return _resize_array(patch, (target_scale, target_scale))


def restore_from_target_scale(patch: np.ndarray, output_shape: tuple[int, int]) -> np.ndarray:
    """Resize an aligned prediction back to the original UAV grid."""

    height, width = output_shape
    return _resize_array(patch, (width, height))


def area_px_to_m2(area_px: int, gsd_m: float = 0.12) -> float:
    """Convert pixel area to physical area."""

    return float(area_px) * float(gsd_m) ** 2
