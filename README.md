# Measurement-triggered channel memories for irregularly sampled clinical and wearable time series

Code for the paper "Measurement-Triggered Channel Memories for Irregularly Sampled Clinical and Wearable Time Series"
(2026). It reproduces the five-split results on P19, P12 and PAM, the paired P19 study and the P12 diagnostics.

## Results

Five official Raindrop splits, test, mean ± SD (n − 1) over splits, %:

| dataset | task | result | parameters | script |
|---|---|---|---:|---|
| P19 | sepsis | AUROC 91.6 ± 2.2, AUPRC 63.9 ± 3.9 | 62,681 | `entries/p19` |
| P12 | in-hospital mortality | AUROC 87.1 ± 1.1, AUPRC 58.5 ± 2.5 | 65,001 | `entries/p12` |
| PAM | activity recognition | accuracy 97.8 ± 0.7, F1 98.0 ± 0.8 | 46,316 | `entries/pam` |

Per-split values are in `RESULTS.md` and `entries/<dataset>/results.json`.

## The model

Each record is processed as a sequence of measurement events. Every channel owns a slot that is written only when that
channel is measured; it keeps exact running statistics of the channel, a value vector that decays with the time since
the measurement that wrote it, and the time of its last measurement. Each measurement is compared with learned
thresholds in its own channel's units before any cross-channel mixing, and a shared temporal state of decaying and
rotating modes is carried over the actual elapsed time between measurements. A channel that was never measured in a
record has an age of 48 time units.

## Data

The processed releases of Raindrop (Zhang et al., ICLR 2022) on figshare, CC BY 4.0:
P19 (doi:10.6084/m9.figshare.19514338), P12 (doi:10.6084/m9.figshare.19514341) and PAM
(doi:10.6084/m9.figshare.19514347). Put the archives at `src/data/raindrop/P19/P19data.zip`,
`src/data/raindrop/P12/P12data.zip` and `src/data/raindrop/PAM/PAMdata.zip`, then run `sh entries/build_cache.sh`.
The arrays are pickled NumPy objects; `safe_load.py` reads them straight from the archives with an allow-list
unpickler.

## Running

- `sh entries/p19/run_five_splits.sh`, `sh entries/p12/run_five_splits.sh` and `sh entries/pam/run_five_splits.sh` run
  the five splits with the exact settings of the reported runs and write `src/experiments/results/irts/<tag>.json`.
- `sh entries/p19_paired/run_five_splits.sh` runs the paired study (after `entries/p19`).
- `sh entries/p12_diagnostics/run.sh` computes the P12 split-1 diagnostics (after `entries/p12`).

Each run uses one CPU thread. A P19 split takes 10–13 minutes, a P12 split 18–23 minutes and a PAM split 3–5 hours.
Reproductions agree with the recorded scores within run-to-run noise; bit-for-bit equality across machines is not
guaranteed.

## Environment

Python 3.14.4, PyTorch 2.15.0, NumPy 2.5.4 and scikit-learn 1.9.1 (`requirements.txt`), CPU only.

## Research use only

These are research benchmark results on public retrospective data. The software is not a medical device and must not
be used for diagnosis, treatment, monitoring of patients or any clinical decision.

## Licence

PolyForm Noncommercial License 1.0.0 (`LICENSE`), with the required notice in `NOTICE`: free for research, evaluation,
education and other noncommercial purposes. The rights holder is Pataluha Ventures S.L.; for a commercial licence,
contact Hypersleep (https://hypersleep.ai).
