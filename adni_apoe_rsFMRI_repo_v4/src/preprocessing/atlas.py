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
from nilearn.image import resample_to_img
from src import config

def prepare_schaefer200(atlas_dir=None, target_img=None):
    atlas_dir = atlas_dir or config.paths.atlas_dir
    os.makedirs(atlas_dir, exist_ok=True)
    # NOTE: For licensing, user should download Schaefer2018 200Parc 7Networks atlas into atlas_dir:
    # - atlas volume NIfTI (MNI152 space): Schaefer2018_200Parcels_7Networks_order_FSLMNI152_2mm.nii.gz
    # - a CSV with columns: label,index,x,y,z,network
    vol_path = os.path.join(atlas_dir, "Schaefer2018_200Parcels_7Networks_order_FSLMNI152_2mm.nii.gz")
    if not os.path.exists(vol_path):
        raise FileNotFoundError("Missing Schaefer-200 atlas NIfTI. Please place it under data/atlas/")
    if target_img is not None:
        atlas_img = nib.load(vol_path)
        tgt_img = nib.load(target_img)
        atlas_res = resample_to_img(atlas_img, tgt_img, interpolation="nearest")
        res_path = os.path.join(atlas_dir, "Schaefer200_resampled.nii.gz")
        atlas_res.to_filename(res_path)
        return res_path
    return vol_path
