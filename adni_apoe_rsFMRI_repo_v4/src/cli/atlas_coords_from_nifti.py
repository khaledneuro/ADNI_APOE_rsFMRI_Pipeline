import os, numpy as np, pandas as pd, nibabel as nib
from scipy import ndimage
from src import config

def label_centroids(img):
    data = img.get_fdata()
    labels = np.unique(data)
    labels = labels[labels>0]
    aff = img.affine
    rows = []
    for lab in labels:
        mask = (data==lab)
        if mask.sum() == 0:
            continue
        com = ndimage.center_of_mass(mask.astype(float))
        xyz = nib.affines.apply_affine(aff, com)
        rows.append(dict(index=int(lab), x=float(xyz[0]), y=float(xyz[1]), z=float(xyz[2]), label=f"Node {int(lab)}", network="NA"))
    return pd.DataFrame(rows)

def main():
    atlas_nii = os.path.join(config.paths.atlas_dir, "Schaefer2018_200Parcels_7Networks_order_FSLMNI152_2mm.nii.gz")
    if not os.path.exists(atlas_nii):
        raise FileNotFoundError("Place the Schaefer-200 NIfTI under data/atlas/ before running.")
    img = nib.load(atlas_nii)
    df = label_centroids(img)
    out_csv = os.path.join(config.paths.atlas_dir, "atlas_coords.csv")
    os.makedirs(config.paths.atlas_dir, exist_ok=True)
    df.to_csv(out_csv, index=False)
    print("Wrote", out_csv)

if __name__ == "__main__":
    main()
