# ADNI APOE rs-fMRI Pipeline (GLM + NBS)
**Author:** khaled_gad

This repository implements the full workflow described in the manuscript for 104 ADNI participants:
- Zip ingestion, unzipping, and DICOM→NIfTI conversion
- rs-fMRI preprocessing (slice timing, motion correction, skull-strip, coreg to T1, ANTs MNI152 normalization, mask, 6‑mm FWHM smoothing, nuisance regression incl. motion/WM/CSF/global, 0.01–0.1 Hz band-pass)
- Framewise displacement computation (mean FD) for covariate modeling
- Schaefer‑2018 200‑parcel parcellation with Yeo‑7 labels
- Subject connectome building (Pearson r → Fisher z)
- Edge-wise GLM with covariates (age, sex, meanFD, diagnosis) testing APOE ε4 carrier status
- NBS (10,000 perms; primary t=2.63; FWE component-level p<0.05)
- Figures: node‑strength bars, lollipop edges, optional glass‑brain nodes

> **ADNI credentialed download is required** and is not automated here. Place your downloaded archives under `data/raw/` or point to an existing DICOM/NIfTI tree in `src/config.py`.

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .

# 1) Put your ADNI zips under data/raw/ then:
make unzip            # unpack to data/dicom/
make dcm2niix         # convert DICOM→NIfTI into data/nifti/

# 2) Preprocess rs-fMRI (uses AFNI/FSL/ANTs if installed; falls back to Nilearn-only minimal path)
make preprocess

# 3) Build subject connectomes from Schaefer-200 (Yeo-7)
make connectomes

# 4) Run stats (GLM + NBS) and generate figures
make stats
```

### Expected inputs
- `data/metadata.csv` with columns:
  `subject_id, apoe_e4_positive (0/1), age, sex (0/1), meanFD, diagnosis (CN/MCI/AD)`
- `data/raw/` (optional) ADNI zip archives **or** an existing DICOM/NIfTI layout (see `src/config.py`).

### Outputs (in `outputs/`)
- `glm_edge_stats.csv` — APOE edge-level effects (covariate-adjusted)
- `nbs_components.csv` — NBS summary (max component size, FWE p; 10,000 perms; t=2.63)
- `fig_node_strength_bars.png`
- `fig_lollipop_edges.png`
- `fig_glass_brain_nodes_top50.png` *(optional if `atlas_coords.csv` provided)*

## Tools & Versions
- Python 3.10+, NumPy, SciPy, Pandas, Matplotlib, Nilearn, NiBabel, scikit-learn
- External (optional but recommended): **dcm2niix**, **AFNI**, **FSL**, **ANTs**
  - We call them via `subprocess` if present; otherwise we print actionable fallbacks.

## Reproducibility
- Random seeds are fixed where applicable.
- The analysis parameters (10,000 perms, t=2.63, FDR q<0.05) match the manuscript exactly.
- This repo is minimal and avoids redundant/failed cells. See `notebooks/Pilot_Pipeline.ipynb` if you prefer a notebook interface.

### Atlas coordinates
Place `Schaefer2018_200Parcels_7Networks_order_FSLMNI152_2mm.nii.gz` under `data/atlas/`, then:
```bash
make atlas_coords   # writes data/atlas/atlas_coords.csv
```

### Cohort tables
```bash
make tables   # writes outputs/table1_demographics.csv and outputs/table2_covariates_tests.csv
```

## How to cite
If you build upon this code, please credit the repository and author:

> ADNI APOE rs-fMRI Pipeline (GLM + NBS), maintained by **khaled_gad**. MIT Licensed.
