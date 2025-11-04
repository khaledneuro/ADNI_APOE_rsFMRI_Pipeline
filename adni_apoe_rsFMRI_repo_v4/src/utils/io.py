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

import os, glob, subprocess, shutil, zipfile
from typing import List
from src import config

def ensure_dir(d):
    os.makedirs(d, exist_ok=True)

def unzip_all(raw_dir=None, out_dir=None):
    raw_dir = raw_dir or config.paths.raw_dir
    out_dir = out_dir or config.paths.unzip_dir
    ensure_dir(out_dir)
    for z in glob.glob(os.path.join(raw_dir, "*.zip")):
        name = os.path.splitext(os.path.basename(z))[0]
        dest = os.path.join(out_dir, name)
        ensure_dir(dest)
        with zipfile.ZipFile(z, "r") as Z:
            Z.extractall(dest)
        print(f"Unzipped {z} -> {dest}")

def run_cmd(cmd: List[str]):
    print("RUN:", " ".join(cmd))
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode != 0:
        print(r.stdout)
        raise RuntimeError(f"Command failed: {' '.join(cmd)}")
    return r.stdout

def dcm2niix_convert(dicom_root=None, out_dir=None):
    dicom_root = dicom_root or config.paths.unzip_dir
    out_dir = out_dir or config.paths.nifti_dir
    ensure_dir(out_dir)
    # Recursively convert all subject folders
    for subj in sorted(os.listdir(dicom_root)):
        subj_dir = os.path.join(dicom_root, subj)
        if not os.path.isdir(subj_dir): continue
        out_subj = os.path.join(out_dir, subj)
        ensure_dir(out_subj)
        cmd = [config.paths.dcm2niix, "-ba", "y", "-z", "y", "-o", out_subj, subj_dir]
        try:
            run_cmd(cmd)
        except Exception as e:
            print(f"[WARN] dcm2niix conversion failed for {subj}: {e}")
