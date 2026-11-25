# Per-split results

Test scores in %, read once per split at the selection checkpoint; split k is Raindrop's split k (cache index k - 1).

## P19 (sepsis), race_irts_v3.py: 62,681 parameters

| split | best epoch | validation auroc | validation auprc | test auroc | test auprc |
|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 91.9 | 62.6 | 94.2 | 70.3 |
| 2 | 2 | 90.1 | 58.6 | 92.3 | 64.5 |
| 3 | 4 | 90.9 | 63.0 | 88.3 | 60.2 |
| 4 | 6 | 90.1 | 56.7 | 92.6 | 62.9 |
| 5 | 5 | 91.3 | 67.3 | 90.7 | 61.5 |

Mean ± SD (n − 1) over splits: test auroc 91.6 ± 2.2; test auprc 63.9 ± 3.9.

## P12 (in-hospital mortality), race_irts_v3.py: 65,001 parameters

| split | best epoch | validation auroc | validation auprc | test auroc | test auprc |
|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 87.2 | 57.5 | 87.5 | 54.8 |
| 2 | 3 | 88.7 | 63.0 | 88.5 | 61.4 |
| 3 | 2 | 89.4 | 61.4 | 86.4 | 58.5 |
| 4 | 4 | 87.3 | 56.9 | 87.7 | 58.0 |
| 5 | 6 | 87.1 | 52.6 | 85.6 | 59.6 |

Mean ± SD (n − 1) over splits: test auroc 87.1 ± 1.1; test auprc 58.5 ± 2.5.

## PAM (activity), race_irts_v7.py: 46,316 parameters

| split | best epoch | validation acc | validation precision | validation recall | validation f1 | test acc | test precision | test recall | test f1 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 117 | 98.1 | 98.5 | 98.1 | 98.3 | 97.9 | 98.5 | 98.1 | 98.3 |
| 2 | 73 | 97.7 | 98.3 | 98.0 | 98.1 | 98.1 | 98.7 | 97.9 | 98.3 |
| 3 | 115 | 98.7 | 98.8 | 98.9 | 98.8 | 98.1 | 98.5 | 98.3 | 98.4 |
| 4 | 106 | 98.5 | 98.9 | 98.4 | 98.6 | 98.1 | 98.6 | 98.6 | 98.5 |
| 5 | 46 | 97.7 | 98.3 | 97.7 | 98.0 | 96.4 | 96.9 | 96.5 | 96.6 |

Mean ± SD (n − 1) over splits: test acc 97.8 ± 0.7; test f1 98.0 ± 0.8.

## P19 paired study (p19_complementarity.py)

FULL is an independent rerun of the P19 configuration; on split 4 it selected epoch 7 where the P19 run above selected epoch 6.

| split | full AUROC | full AUPRC | statistics-only AUROC | statistics-only AUPRC | trees AUROC | trees AUPRC | tree rounds |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 94.2 | 70.3 | 91.4 | 62.6 | 93.2 | 66.6 | 200 |
| 2 | 92.3 | 64.5 | 90.6 | 57.2 | 91.6 | 63.7 | 400 |
| 3 | 88.3 | 60.2 | 87.3 | 53.6 | 88.6 | 56.0 | 100 |
| 4 | 92.6 | 65.4 | 91.4 | 58.7 | 93.2 | 62.9 | 200 |
| 5 | 90.7 | 61.5 | 89.0 | 54.0 | 90.1 | 59.8 | 200 |
