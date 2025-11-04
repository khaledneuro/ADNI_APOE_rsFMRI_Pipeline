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

import numpy as np, pandas as pd
from scipy import stats

def design_matrix(meta_df):
    X = pd.DataFrame(index=meta_df.index)
    X["intercept"] = 1.0
    X["APOE"] = meta_df["apoe_e4_positive"].astype(float)
    X["age"] = meta_df["age"].astype(float)
    X["sex"] = meta_df["sex"].astype(float)
    X["meanFD"] = meta_df["meanFD"].astype(float)
    diag = pd.get_dummies(meta_df["diagnosis"], drop_first=True)
    for c in diag.columns:
        X[f"dx_{c}"] = diag[c].astype(float)
    return X

def upper_triangle_indices(n):
    return np.triu_indices(n, k=1)

def edgewise_glm(connectomes, X_df, target_col="APOE"):
    Nsub, N, _ = connectomes.shape
    iu = upper_triangle_indices(N)
    y = connectomes[:, iu[0], iu[1]]
    X = X_df.values
    XtX_inv = np.linalg.pinv(X.T @ X)
    betas = XtX_inv @ X.T @ y
    resid = y - X @ betas
    dof = X.shape[0] - X.shape[1]
    mse = (resid**2).sum(axis=0) / max(dof, 1)
    se = np.sqrt(np.diag(XtX_inv)[:, None] * mse)
    idx = list(X_df.columns).index(target_col)
    tvals = betas[idx, :] / (se[idx, :] + 1e-12)
    pvals = 2 * stats.t.sf(np.abs(tvals), df=dof)
    return {"iu": iu, "tvals": tvals, "pvals": pvals, "betas": betas, "columns": list(X_df.columns), "dof": int(dof)}
