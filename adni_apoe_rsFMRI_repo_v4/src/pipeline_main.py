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

import os, numpy as np, pandas as pd
from src import config
from src.utils.connect_io import load_metadata, stack_connectomes
from src.stats.glm import design_matrix, edgewise_glm
from src.stats.nbs import nbs_permutation
from src.viz.node_strength_bars import node_strength_bars
from src.viz.lollipop_edges import lollipop_edges
# from src.viz.glass import plot_node_strength_glass

def compute_node_strengths(connectomes):
    mean_mat = np.nanmean(connectomes, axis=0); np.fill_diagonal(mean_mat, 0.0)
    strengths = np.sum(np.abs(mean_mat), axis=1); return strengths, mean_mat

def run():
    os.makedirs(config.paths.outputs_dir, exist_ok=True)
    meta = load_metadata(); subjects = meta["subject_id"].tolist()
    mats = stack_connectomes(subjects)
    X = design_matrix(meta)
    res = edgewise_glm(mats, X, target_col="APOE")
    iu = res["iu"]; cols = res["columns"]; N = mats.shape[1]
    edge_df = pd.DataFrame({"i": iu[0], "j": iu[1],
                            "t_APOE": res["tvals"],
                            "beta_APOE": res["betas"][cols.index("APOE"), :]})
    edge_df.to_csv(os.path.join(config.paths.outputs_dir,"glm_edge_stats.csv"), index=False)

    nbs = nbs_permutation(mats, X.values, cols.index("APOE"), iu, thresh=config.PRIMARY_T, n_perm=config.N_PERM, seed=config.RANDOM_SEED)
    pd.DataFrame([nbs]).to_csv(os.path.join(config.paths.outputs_dir,"nbs_components.csv"), index=False)

    strengths, _ = compute_node_strengths(mats); labels = [f"Node {k}" for k in range(N)]
    node_strength_bars(labels, strengths, top_k=30, out_png=os.path.join(config.paths.outputs_dir,"fig_node_strength_bars.png"))
    edge_labels = [f"{i}-{j}" for i,j in zip(iu[0], iu[1])]
    lollipop_edges(edge_labels, res["betas"][cols.index("APOE"), :], top_k=30, out_png=os.path.join(config.paths.outputs_dir,"fig_lollipop_edges.png"))
