import os, numpy as np, matplotlib.pyplot as plt, pandas as pd
from nilearn import plotting
from src import config

def plot_node_strength_glass_from_repo(strengths, top_k=50, out_png=None):
    coords_csv = os.path.join(config.paths.atlas_dir, "atlas_coords.csv")
    if not os.path.exists(coords_csv):
        raise FileNotFoundError("Missing data/atlas/atlas_coords.csv. Run `make atlas_coords` first.")
    df = pd.read_csv(coords_csv)
    coords = df[["x","y","z"]].values
    return plot_node_strength_glass(coords, strengths, top_k=top_k, out_png=out_png)

def plot_node_strength_glass(coords_xyz, strengths, top_k=50, out_png=None):
    strengths = np.asarray(strengths)
    idx = np.argsort(-np.abs(strengths))[:top_k]
    coords_top = np.asarray(coords_xyz)[idx]
    sizes = 30 + 70*(np.abs(strengths[idx]) / (np.max(np.abs(strengths[idx])) + 1e-12))
    display = plotting.plot_glass_brain(None, display_mode='lyrz', alpha=0.1)
    display.add_markers(coords_top, markersize=sizes)
    if out_png is None:
        out_png = os.path.join(config.paths.outputs_dir, "fig_glass_brain_nodes_top50.png")
    plt.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close()
    return out_png
