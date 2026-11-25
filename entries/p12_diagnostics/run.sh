#!/bin/sh
# P12 split-1 diagnostics (run entries/p12 first). Run from anywhere; results are written to src/experiments/results/irts/<tag>.json.
set -e
cd "$(dirname "$0")/../../src"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python experiments/irts/p12_split1_val_diagnostics.py
