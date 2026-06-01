from __future__ import annotations

import numpy as np

from hug_tta.metrics import binary_metrics


def test_binary_metrics_perfect_prediction() -> None:
    target = np.array([[1, 0], [0, 1]], dtype=bool)
    metrics = binary_metrics(target, target)
    assert metrics["iou"] == 1.0
    assert metrics["f1"] == 1.0
    assert metrics["precision"] == 1.0
    assert metrics["recall"] == 1.0
