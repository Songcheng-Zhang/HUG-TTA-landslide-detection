# Reproducibility notes

## Public demo

Run the following commands from the repository root:

```bash
python scripts/generate_synthetic_demo.py
python scripts/run_stage1_inference.py --config configs/demo_synthetic.yaml
python scripts/evaluate_masks.py \
  --prediction examples/demo_synthetic/prediction_mask.png \
  --target examples/demo_synthetic/mask.png
```

The demo uses a deterministic synthetic scene and a lightweight public heuristic.
It is not intended to reproduce manuscript accuracy values.

## Manuscript workflow

The manuscript workflow follows the same public interfaces:

1. Stage-I immediate zero-shot screening with physical scale alignment.
2. Uncertainty-gated HUG-TTA adaptation with `T_unc=0.08`.
3. Connected-component filtering with `1000 px`, equivalent to `14.4 m^2`
   at `0.12 m` GSD.
4. Stage-II few-shot refinement under a limited-label setting.
5. Grad-CAM inspection for mechanism transparency.

Restricted imagery, labels, and weights must be placed outside version control,
for example under `data/private/` or `checkpoints/`.
