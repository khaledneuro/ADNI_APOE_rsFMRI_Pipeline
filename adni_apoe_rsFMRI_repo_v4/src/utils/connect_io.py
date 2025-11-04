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

import os
import numpy as np
import pandas as pd
from src import config

def load_metadata(meta_csv=None):
    meta_csv = meta_csv or config.paths.meta_csv
    df = pd.read_csv(meta_csv)
    # expected columns
    needed = {"subject_id","apoe_e4_positive","age","sex","meanFD","diagnosis"}
    missing = needed - set(df.columns)
    if missing:
        raise ValueError(f"metadata.csv missing columns: {missing}")
    return df

def save_connectome(subject_id, mat):
    os.makedirs(config.paths.connectomes_dir, exist_ok=True)
    np.save(os.path.join(config.paths.connectomes_dir, f"{subject_id}.npy"), mat)

def load_connectome(subject_id):
    f = os.path.join(config.paths.connectomes_dir, f"{subject_id}.npy")
    return np.load(f)

def stack_connectomes(subject_ids):
    mats = [load_connectome(s) for s in subject_ids]
    return np.stack(mats, axis=0)
