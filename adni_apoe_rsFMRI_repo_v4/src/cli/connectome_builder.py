# MIT License
# Copyright (c) 2025 khaled_gad
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to do so, subject to the
# following conditions: The above copyright notice and this permission notice
# shall be included in all copies or substantial portions of the Software.
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.

import os, numpy as np, pandas as pd, nibabel as nib
from src import config
from src.preprocessing.atlas import prepare_schaefer200
from src.preprocessing.parcel_ts import extract_parcel_timeseries
from src.utils.connect_io import save_connectome

def main():
    atlas = prepare_schaefer200()
    for subj in sorted(os.listdir(config.paths.preproc_dir)):
        subj_dir = os.path.join(config.paths.preproc_dir, subj)
        fmri_clean = os.path.join(subj_dir, "fmri_clean.nii.gz")
        if not os.path.exists(fmri_clean): 
            print(f"[WARN] missing cleaned fMRI for {subj}"); continue
        ts = extract_parcel_timeseries(fmri_clean, atlas, tr=3.0)   # (T, 200)
        # Pearson r → Fisher z
        C = np.corrcoef(ts, rowvar=False); np.fill_diagonal(C, 0.0)
        Z = np.arctanh(np.clip(C, -0.999999, 0.999999))
        save_connectome(subj, Z)
        print(f"[OK] connectome saved for {subj}")
