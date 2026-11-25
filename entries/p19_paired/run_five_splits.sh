#!/bin/sh
# P19 paired study (run entries/p19 first). Run from anywhere; results are written to src/experiments/results/irts/<tag>.json.
set -e
cd "$(dirname "$0")/../../src"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1

python experiments/irts/p19_complementarity.py --split 0 --tag p19_paired_split0
python experiments/irts/p19_complementarity.py --split 1 --tag p19_paired_split1
python experiments/irts/p19_complementarity.py --split 2 --tag p19_paired_split2
python experiments/irts/p19_complementarity.py --split 3 --tag p19_paired_split3
python experiments/irts/p19_complementarity.py --split 4 --tag p19_paired_split4
