# Legacy notebooks

The original exploratory notebooks were used during method development and are
not copied into this public repository. They contain local absolute paths,
restricted UAV imagery references, experimental outputs, and manuscript-specific
working notes.

Relevant ideas have been distilled into maintainable modules:

- `src/hug_tta/models.py` for the ResUNet-ASPP style architecture;
- `src/hug_tta/adaptation.py` and `src/hug_tta/losses.py` for HUG-TTA behavior;
- `src/hug_tta/tiling.py` and `src/hug_tta/postprocess.py` for whole-scene use;
- `src/hug_tta/gradcam.py` for interpretability utilities;
- `scripts/` for reproducible command-line entry points.
