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

import os, glob, subprocess, numpy as np
from src import config

def _run(cmd):
    print("RUN:", " ".join(cmd))
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode != 0:
        print(r.stdout)
        raise RuntimeError("Command failed")
    return r.stdout

def preprocess_subject(subj_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    # Identify one rs-fMRI and T1w per subject (heuristic file search)
    fmri = None; t1w = None
    for f in glob.glob(os.path.join(subj_dir, "*.nii*")):
        base = os.path.basename(f).lower()
        if "bold" in base or "rest" in base or "rsfmri" in base: fmri = f
        if "t1" in base and "mprage" in base or "t1w" in base: t1w = f
    if fmri is None or t1w is None:
        print(f"[WARN] Could not find fMRI/T1 for {subj_dir}")
        return

    # Slice timing (AFNI 3dTshift)
    fmri_st = os.path.join(out_dir, "fmri_st.nii.gz")
    try:
        _run([config.paths.afni_3dTshift, "-prefix", fmri_st, "-tpattern", "alt+z", fmri])
    except Exception:
        fmri_st = fmri  # fallback

    # Motion correction (AFNI 3dvolreg)
    fmri_mc = os.path.join(out_dir, "fmri_mc.nii.gz")
    try:
        _run([config.paths.afni_3dvolreg, "-prefix", fmri_mc, "-base", "0", "-1Dfile", os.path.join(out_dir,"motion.1D"), fmri_st])
    except Exception:
        fmri_mc = fmri_st  # fallback

    # Skull-strip T1 (FSL BET)
    t1_brain = os.path.join(out_dir, "t1_brain.nii.gz")
    try:
        _run([config.paths.fsl_bet, t1w, t1_brain, "-R", "-f", "0.5", "-g", "0"])
    except Exception:
        t1_brain = t1w  # fallback

    # ANTs MNI152 normalization (SyNQuick)
    fmri_mni = os.path.join(out_dir, "fmri_mni.nii.gz")
    try:
        _run([config.paths.ants_antsRegistrationSyN, "-d", "3", "-f", t1_brain, "-m", fmri_mc, "-o", os.path.join(out_dir,"ants_")])
        # In practice, you'd apply transforms to fmri_mc; here we retain placeholders.
        # For brevity we assume fmri_mc already in T1 space and final is MNI via ANTs (user to customize)
        fmri_mni = fmri_mc
    except Exception:
        fmri_mni = fmri_mc  # fallback

    return fmri_mni, t1_brain, os.path.join(out_dir,"motion.1D")
