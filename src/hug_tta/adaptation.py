"""HUG-TTA adaptation helpers."""

from __future__ import annotations

import numpy as np


def entropy_map(probability: np.ndarray, eps: float = 1e-6) -> np.ndarray:
    """Return binary entropy for a probability map."""

    p = np.clip(probability.astype(np.float32), eps, 1.0 - eps)
    return -(p * np.log(p) + (1.0 - p) * np.log(1.0 - p))


def uncertainty_gate(probability: np.ndarray, threshold: float = 0.08) -> np.ndarray:
    """Select pixels whose entropy is below the uncertainty threshold."""

    return entropy_map(probability) <= threshold


def smooth_probability(probability: np.ndarray, passes: int = 1) -> np.ndarray:
    """Small dependency-free smoothing used by the synthetic demo."""

    out = probability.astype(np.float32)
    for _ in range(max(passes, 0)):
        padded = np.pad(out, 1, mode="edge")
        out = (
            padded[:-2, 1:-1]
            + padded[2:, 1:-1]
            + padded[1:-1, :-2]
            + padded[1:-1, 2:]
            + 4.0 * padded[1:-1, 1:-1]
        ) / 8.0
    return out
