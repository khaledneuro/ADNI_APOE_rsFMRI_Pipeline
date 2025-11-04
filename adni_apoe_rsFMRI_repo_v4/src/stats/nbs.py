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

import numpy as np

def threshold_matrix(tvals, iu, N, thresh):
    mat = np.zeros((N, N), float); mat[iu] = tvals
    np.fill_diagonal(mat, 0.0)
    A = (np.abs(mat) > thresh).astype(int)
    return A, mat

def connected_components(A):
    N = A.shape[0]; seen = np.zeros(N, bool); comps = []
    for i in range(N):
        if not seen[i]:
            stack=[i]; seen[i]=True; group=[i]
            while stack:
                u=stack.pop()
                for v in np.nonzero(A[u])[0]:
                    if not seen[v]:
                        seen[v]=True; stack.append(v); group.append(v)
            comps.append(group)
    return comps

def component_size_edges(A, comp):
    sub = A[np.ix_(comp, comp)]
    return int(sub.sum()//2)

def nbs_permutation(connectomes, X, target_idx, iu, thresh=2.63, n_perm=10000, seed=42):
    rng = np.random.default_rng(seed)
    Nsub, N, _ = connectomes.shape
    y = connectomes[:, iu[0], iu[1]]
    def tvals_given(Xloc):
        XtX_inv = np.linalg.pinv(Xloc.T @ Xloc)
        betas = XtX_inv @ Xloc.T @ y
        resid = y - Xloc @ betas
        dof = Xloc.shape[0] - Xloc.shape[1]
        mse = (resid**2).sum(axis=0) / max(dof, 1)
        se = np.sqrt(np.diag(XtX_inv)[:, None] * mse)
        return betas[target_idx, :] / (se[target_idx, :] + 1e-12)

    # observed
    t_obs = tvals_given(X)
    A_obs, _ = threshold_matrix(t_obs, iu, N, thresh)
    comps = connected_components(A_obs)
    sizes_obs = [component_size_edges(A_obs, c) for c in comps if component_size_edges(A_obs, c) > 0]
    max_obs = max(sizes_obs) if sizes_obs else 0

    # permutations (shuffle target regressor only)
    max_null = np.zeros(n_perm, int)
    for p in range(n_perm):
        perm = rng.permutation(X.shape[0])
        Xp = X.copy(); Xp[:, target_idx] = Xp[perm, target_idx]
        t_perm = tvals_given(Xp)
        A_p, _ = threshold_matrix(t_perm, iu, N, thresh)
        comps_p = connected_components(A_p)
        sizes_p = [component_size_edges(A_p, c) for c in comps_p if component_size_edges(A_p, c) > 0]
        max_null[p] = max(sizes_p) if sizes_p else 0

    fwe_p = (np.sum(max_null >= max_obs) + 1) / (n_perm + 1)
    return dict(max_component_size_obs=int(max_obs), fwe_p=float(fwe_p))
