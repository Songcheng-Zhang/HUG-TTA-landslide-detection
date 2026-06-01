from __future__ import annotations

import numpy as np

from hug_tta.tiling import sliding_windows, stitch_probability


def test_sliding_windows_cover_trailing_edges() -> None:
    windows = sliding_windows(100, 100, tile_size=64, stride=50)
    assert windows[0].row == 0
    assert windows[0].col == 0
    assert any(window.row == 36 for window in windows)
    assert any(window.col == 36 for window in windows)


def test_stitch_probability_shape() -> None:
    windows = sliding_windows(80, 80, tile_size=40, stride=40)
    predictions = [np.ones((window.height, window.width), dtype=np.float32) for window in windows]
    stitched = stitch_probability((80, 80), windows, predictions)
    assert stitched.shape == (80, 80)
    assert float(stitched.min()) == 1.0
