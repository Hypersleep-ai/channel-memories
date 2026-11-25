#!/bin/sh
# P12: the five splits of the reported runs. Run from anywhere; results are written to src/experiments/results/irts/<tag>.json.
set -e
cd "$(dirname "$0")/../../src"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1

python experiments/irts/race_irts_v3.py --tag final_p12_v3_split0 --dataset P12 --split 0 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 128 --epochs 60 --patience 12 --score-test --ema 0.0
python experiments/irts/race_irts_v3.py --tag final_p12_v3_split1 --dataset P12 --split 1 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 128 --epochs 60 --patience 12 --score-test --ema 0.0
python experiments/irts/race_irts_v3.py --tag final_p12_v3_split2 --dataset P12 --split 2 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 128 --epochs 60 --patience 12 --score-test --ema 0.0
python experiments/irts/race_irts_v3.py --tag final_p12_v3_split3 --dataset P12 --split 3 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 128 --epochs 60 --patience 12 --score-test --ema 0.0
python experiments/irts/race_irts_v3.py --tag final_p12_v3_split4 --dataset P12 --split 4 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 128 --epochs 60 --patience 12 --score-test --ema 0.0
