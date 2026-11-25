#!/bin/sh
# Build the array caches from the three Raindrop archives. Run from anywhere; results are written to src/experiments/results/irts/<tag>.json.
set -e
cd "$(dirname "$0")/../src"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python experiments/irts/build_cache.py P19
python experiments/irts/build_cache.py P12
python experiments/irts/build_cache.py PAM
