"""Loss functions for morphology-aware test-time adaptation."""

from __future__ import annotations

import torch
from torch import nn


class MorphologyAwareLoss(nn.Module):
    """Entropy loss with total-variation smoothing for landslide masks."""

    def __init__(self, alpha: float = 0.8, tv_weight: float = 0.1, eps: float = 1e-6) -> None:
        super().__init__()
        self.alpha = alpha
        self.tv_weight = tv_weight
        self.eps = eps

    def forward(self, probabilities: torch.Tensor) -> torch.Tensor:
        p = probabilities.clamp(self.eps, 1.0 - self.eps)
        entropy_fg = -p * torch.log(p)
        entropy_bg = -(1.0 - p) * torch.log(1.0 - p)
        entropy = (self.alpha * entropy_fg + (1.0 - self.alpha) * entropy_bg).mean()
        tv_h = torch.abs(p[:, :, 1:, :] - p[:, :, :-1, :]).mean()
        tv_w = torch.abs(p[:, :, :, 1:] - p[:, :, :, :-1]).mean()
        return entropy + self.tv_weight * (tv_h + tv_w)
