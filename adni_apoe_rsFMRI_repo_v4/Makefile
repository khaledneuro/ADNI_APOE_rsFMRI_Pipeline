## MIT License
## Copyright (c) 2025 khaled_gad
## Permission is hereby granted, free of charge, to any person obtaining a copy
## of this software and associated documentation files (the "Software"), to deal
## in the Software without restriction, including without limitation the rights
## to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
## copies of the Software, and to permit persons to do so, subject to the
## following conditions: The above copyright notice and this permission notice
## shall be included in all copies or substantial portions of the Software.
## THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
## IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
## FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.

SHELL := /bin/bash

PY := python
VENV := .venv
ACT := source $(VENV)/bin/activate

all: stats

venv:
	python -m venv $(VENV)

install: venv
	$(ACT) && pip install -e .

unzip:
	$(ACT) && adni-unzip

dcm2niix:
	$(ACT) && adni-dcm2niix

preprocess:
	$(ACT) && adni-preprocess

connectomes:
	$(ACT) && adni-connectomes

stats:
	$(ACT) && adni-stats


atlas_coords:
	$(ACT) && python -m src.cli.atlas_coords_from_nifti


tables:
	$(ACT) && python -m src.cli.tables_runner
