"""HUG-TTA landslide detection framework."""

from .adaptation import entropy_map, uncertainty_gate
from .losses import MorphologyAwareLoss
from .metrics import binary_metrics
from .scale import align_to_target_scale, area_px_to_m2, restore_from_target_scale

__all__ = [
    "MorphologyAwareLoss",
    "align_to_target_scale",
    "area_px_to_m2",
    "binary_metrics",
    "entropy_map",
    "restore_from_target_scale",
    "uncertainty_gate",
]
