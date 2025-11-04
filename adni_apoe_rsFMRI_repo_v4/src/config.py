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
from dataclasses import dataclass

@dataclass
class Paths:
    root: str = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    raw_dir: str = os.path.join(root, "data", "raw")         # zipped inputs (optional)
    unzip_dir: str = os.path.join(root, "data", "dicom")     # DICOM after unzip
    nifti_dir: str = os.path.join(root, "data", "nifti")     # NIfTI
    preproc_dir: str = os.path.join(root, "data", "preproc") # Preprocessed in MNI152
    meta_csv: str = os.path.join(root, "data", "metadata.csv")
    connectomes_dir: str = os.path.join(root, "data", "connectomes")
    atlas_dir: str = os.path.join(root, "data", "atlas")
    outputs_dir: str = os.path.join(root, "outputs")

    # External tool paths (override via environment or absolute paths if needed)
    dcm2niix: str = "dcm2niix"
    afni_3dTshift: str = "3dTshift"
    afni_3dvolreg: str = "3dvolreg"
    fsl_bet: str = "bet"
    ants_antsRegistrationSyN: str = "antsRegistrationSyNQuick.sh"

paths = Paths()

# Analysis parameters (strictly per manuscript)
PRIMARY_T = 2.63
N_PERM = 10000
FDR_Q = 0.05
RANDOM_SEED = 42
