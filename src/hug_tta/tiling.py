"""Window tiling and stitching helpers for whole-scene inference."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Window:
    row: int
    col: int
    height: int
    width: int


def sliding_windows(height: int, width: int, tile_size: int = 512, stride: int = 512) -> list[Window]:
    """Generate windows that cover an image, including trailing edges."""

    if tile_size <= 0 or stride <= 0:
        raise ValueError("tile_size and stride must be positive")

    def positions(length: int) -> list[int]:
        if length <= tile_size:
            return [0]
        values = list(range(0, length - tile_size + 1, stride))
        tail = length - tile_size
        if values[-1] != tail:
            values.append(tail)
        return values

    windows: list[Window] = []
    for row in positions(height):
        for col in positions(width):
            windows.append(Window(row, col, min(tile_size, height - row), min(tile_size, width - col)))
    return windows


def crop(array: np.ndarray, window: Window) -> np.ndarray:
    return array[window.row : window.row + window.height, window.col : window.col + window.width, ...]


def stitch_probability(shape: tuple[int, int], windows: list[Window], predictions: list[np.ndarray]) -> np.ndarray:
    """Average overlapping prediction windows into a whole-scene probability map."""

    acc = np.zeros(shape, dtype=np.float32)
    count = np.zeros(shape, dtype=np.float32)
    for window, pred in zip(windows, predictions):
        pred = pred.astype(np.float32)
        acc[window.row : window.row + window.height, window.col : window.col + window.width] += pred
        count[window.row : window.row + window.height, window.col : window.col + window.width] += 1.0
    return acc / np.maximum(count, 1.0)
