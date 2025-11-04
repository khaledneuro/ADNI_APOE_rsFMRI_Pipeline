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

import os, glob
from src import config
from src.preprocessing.preproc import preprocess_subject
from src.preprocessing.nilearn_clean import nuisance_and_filter, compute_fd_from_1d
from src.preprocessing.atlas import prepare_schaefer200
from src.preprocessing.parcel_ts import extract_parcel_timeseries

def main():
    # Loop subjects in NIfTI dir and preprocess
    for subj in sorted(os.listdir(config.paths.nifti_dir)):
        subj_dir = os.path.join(config.paths.nifti_dir, subj)
        if not os.path.isdir(subj_dir): continue
        out_dir = os.path.join(config.paths.preproc_dir, subj); os.makedirs(out_dir, exist_ok=True)
        fmri_mni, t1_brain, motion_1d = preprocess_subject(subj_dir, out_dir)
        cleaned = nuisance_and_filter(fmri_mni, t1_brain, out_dir)
        # compute FD
        fd = compute_fd_from_1d(motion_1d) if motion_1d and os.path.exists(motion_1d) else float("nan")
        # append/update meanFD in metadata if desired (user to re-run stats after saving)
        print(f"[{subj}] meanFD ~ {fd:.4f}")
    # Prepare atlas (resample to last subject image if needed)
    # Users should place the Schaefer-200 NIfTI under data/atlas prior to this step.
