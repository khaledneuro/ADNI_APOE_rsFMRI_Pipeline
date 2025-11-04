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
from nilearn.maskers import NiftiLabelsMasker

def extract_parcel_timeseries(fmri_img, atlas_img, tr=3.0):
    masker = NiftiLabelsMasker(labels_img=atlas_img, standardize=True, detrend=True, t_r=tr)
    ts = masker.fit_transform(fmri_img)  # shape (T, N_labels)
    return ts  # numpy array
