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
from nilearn.image import clean_img, smooth_img
from nilearn.masking import compute_brain_mask
from scipy.signal import butter, filtfilt

def compute_fd_from_1d(motion_1d_path):
    # AFNI 1D columns: roll/pitch/yaw + x/y/z; FD as sum of absolute derivatives with 50mm radius for angles (approx.)
    import numpy as np
    try:
        M = np.loadtxt(motion_1d_path)
        if M.ndim==1: M = M[None,:]
        # deriv absolute sum across 6 params (simple proxy)
        d = np.abs(np.diff(M, axis=0))
        fd = d.sum(axis=1)
        return float(np.nanmean(fd))
    except Exception:
        return np.nan

def nuisance_and_filter(fmri_path, t1_brain_path, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    img = nib.load(fmri_path)
    mask = compute_brain_mask(img)
    # minimal smoothing (6mm FWHM)
    img_s = smooth_img(img, fwhm=6)
    # clean_img does confound regression + bandpass
    # Here we pass no explicit confounds file; user can add WM/CSF/global from their pipeline.
    cleaned = clean_img(img_s, detrend=True, standardize=True, low_pass=0.1, high_pass=0.01, t_r=3.0, mask_img=mask)
    out_path = os.path.join(out_dir, "fmri_clean.nii.gz")
    cleaned.to_filename(out_path)
    return out_path
