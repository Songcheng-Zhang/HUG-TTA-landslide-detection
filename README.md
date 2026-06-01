# HUG-TTA Landslide Detection Framework

This repository contains the public research-code package for the manuscript:

**Physical scale alignment for satellite-to-UAV landslide detection: A HUG-TTA computational framework for recall-oriented screening and few-shot refinement**

The code is organized as a clean, reusable implementation of the HUG-TTA workflow used in the Computers & Geosciences submission. It intentionally excludes restricted UAV orthomosaics, field photographs, full shapefiles, large model weights, and manuscript files.

## What Is Included

- Physical scale alignment utilities for satellite-to-UAV transfer.
- HUG-TTA loss, uncertainty gating, tiling, stitching, and metric utilities.
- A compact PyTorch model implementation for reproducible experiments.
- Stage-I and Stage-II command-line entry points.
- Grad-CAM utilities for mechanism visualization.
- A synthetic demo that runs without restricted data.
- The Figure 10 GUI and figure-composition scripts used in the manuscript.

## Installation

Create an environment:

```bash
conda env create -f environment.yml
conda activate hug-tta
```

or install with pip:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

The synthetic demo only needs `numpy`, `Pillow`, and `matplotlib`. Full geospatial inference requires `rasterio` and `geopandas`.

## Synthetic Demo Quick Start

```bash
python scripts/generate_synthetic_demo.py
python scripts/run_stage1_inference.py --config configs/demo_synthetic.yaml
python scripts/evaluate_masks.py --prediction examples/demo_synthetic/prediction_mask.png --target examples/demo_synthetic/mask.png
```

Expected outputs are written to `examples/demo_synthetic/` and are safe to publish.

## Stage-I Workflow

Stage I performs immediate zero-shot screening:

1. Read RGB and alpha/valid-footprint inputs.
2. Tile the image into local windows.
3. Apply physical scale alignment.
4. Estimate landslide probabilities.
5. Apply uncertainty-gated HUG-TTA and connected-component filtering.
6. Stitch outputs back to a whole-scene screening map.

Default manuscript parameters:

- `target_scale: 384`
- `tile_size: 512`
- `stride: 384`
- `T_unc: 0.08`
- `min_area_px: 1000`
- `min_area_m2: 14.4`
- `gsd_m: 0.12`
- `batch_size: 8`
- `learning_rate: 1e-6`
- `alpha_weight: 0.8`
- `lambda_tv: 0.1`

## Stage-II Workflow

Stage II refines the screening product under a limited-label setting. The public script provides the training scaffold and configuration interface; restricted training imagery and model weights are not included in this repository.

## Data Restrictions

Full UAV orthomosaics, field photographs, complete labels, and large trained weights are excluded because they may be subject to survey ownership, privacy, or post-disaster data restrictions. See `docs/data_availability.md`.

## License

This software is released under the MIT License.

## Code Availability Statement

The HUG-TTA inference scripts, parameter files, evaluation utilities, rerun-log templates, and Python research-prototype GUI are available in this repository under the MIT License. Replace `TBD_PUBLIC_REPOSITORY_URL` in the manuscript and the placeholder repository URL in `CITATION.cff` after creating the final GitHub repository.
