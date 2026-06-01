"""Post-processing helpers."""

from __future__ import annotations

from collections import deque

import numpy as np


def remove_small_components(mask: np.ndarray, min_area: int = 1000) -> np.ndarray:
    """Remove connected components smaller than min_area using 4-connectivity."""

    binary = mask.astype(bool)
    visited = np.zeros(binary.shape, dtype=bool)
    output = np.zeros(binary.shape, dtype=bool)
    height, width = binary.shape
    for row in range(height):
        for col in range(width):
            if not binary[row, col] or visited[row, col]:
                continue
            pixels: list[tuple[int, int]] = []
            queue: deque[tuple[int, int]] = deque([(row, col)])
            visited[row, col] = True
            while queue:
                r, c = queue.popleft()
                pixels.append((r, c))
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < height and 0 <= nc < width and binary[nr, nc] and not visited[nr, nc]:
                        visited[nr, nc] = True
                        queue.append((nr, nc))
            if len(pixels) >= min_area:
                for r, c in pixels:
                    output[r, c] = True
    return output
