#!/bin/sh
# PAM: the five splits of the reported runs. Run from anywhere; results are written to src/experiments/results/irts/<tag>.json.
set -e
cd "$(dirname "$0")/../../src"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1

python experiments/irts/race_irts_v7.py --tag final_pam_v7ema_split0 --dataset PAM --split 0 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 64 --epochs 120 --patience 25 --score-test --ema 0.999 --crop 0.8 --jitter 0.1
python experiments/irts/race_irts_v7.py --tag final_pam_v7ema_split1 --dataset PAM --split 1 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 64 --epochs 120 --patience 25 --score-test --ema 0.999 --crop 0.8 --jitter 0.1
python experiments/irts/race_irts_v7.py --tag final_pam_v7ema_split2 --dataset PAM --split 2 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 64 --epochs 120 --patience 25 --score-test --ema 0.999 --crop 0.8 --jitter 0.1
python experiments/irts/race_irts_v7.py --tag final_pam_v7ema_split3 --dataset PAM --split 3 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 64 --epochs 120 --patience 25 --score-test --ema 0.999 --crop 0.8 --jitter 0.1
python experiments/irts/race_irts_v7.py --tag final_pam_v7ema_split4 --dataset PAM --split 4 --seed 0 --d 32 --modes 16 --layers 2 --J 4 --dv 4 --dropout 0.2 --lr 0.002 --wd 0.0001 --batch 64 --epochs 120 --patience 25 --score-test --ema 0.999 --crop 0.8 --jitter 0.1
