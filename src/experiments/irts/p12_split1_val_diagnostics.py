#!/usr/bin/env python3
"""The two P12 split-1 validation diagnostics the paper quotes, saved as result files; no model is trained.

1. Terciles: validation AUROC of the P12 protocol model (race_irts_v3, seed 0, Raindrop split 1 = cache split0,
   checkpoint experiments/results/irts/final_p12_v3_split0.pt from entries/p12) by tercile of the number of
   measurements per record. The boundaries are the 1/3 and 2/3 quantiles of the counts (numpy linear interpolation);
   a record on a boundary joins the lower tercile. The script first checks that the checkpoint reproduces the
   validation AUROC and AUPRC recorded in final_p12_v3_split0.json.
2. Trees: scikit-learn HistGradientBoostingClassifier with its default settings (learning rate 0.1, 100 rounds) on
   summary_tree_diagnostic.features, fitted on the split-1 training part and scored on split-1 validation. The
   procedure of the paired study (learning rate 0.05; 100, 200, 400, 700 and 1,000 rounds) is recorded too.
Output (never overwritten): experiments/results/irts/<host>_p12_split1_val_{terciles,summary_tree}.json
"""
import hashlib
import json
import socket
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import sklearn
import torch
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, roc_auc_score

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/irts'))
sys.path.insert(0, str(ROOT / 'experiments/tpp'))
from race_irts_v3 import RaceIRTS
from summary_tree_diagnostic import features

OUT = ROOT / 'experiments/results/irts'
CKPT = OUT / 'final_p12_v3_split0.pt'
PROTO = OUT / 'final_p12_v3_split0.json'


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def protocol_inputs(D, tr):
    """The input normalisation of race_irts_v3.main, fitted on TRAIN observations only."""
    vals, mask = D['vals'], D['mask']
    C = vals.shape[2]
    obs, v = mask[tr], vals[tr]
    nonneg = np.array([(v[..., c][obs[..., c]] >= 0).all() for c in range(C)])
    tv = np.where(nonneg, np.log1p(np.clip(vals, 0, None)), vals)
    mu = np.array([tv[tr][..., c][obs[..., c]].mean() if obs[..., c].any() else 0 for c in range(C)])
    sd = np.array([tv[tr][..., c][obs[..., c]].std() + 1e-6 if obs[..., c].any() else 1 for c in range(C)])
    z = np.clip((tv - mu) / sd, -6, 6) * mask
    st = D['static']
    smu, ssd = st[tr].mean(0), st[tr].std(0) + 1e-6
    return z.astype(np.float32), ((st - smu) / ssd).astype(np.float32)


def terciles(D, tr, va):
    z, stz = protocol_inputs(D, tr)
    t, Z, M = torch.from_numpy(D['times']), torch.from_numpy(z), torch.from_numpy(D['mask'])
    L, S, y = torch.from_numpy(D['lens']), torch.from_numpy(stz), D['y']
    proto = json.loads(PROTO.read_text())
    a = proto['args']
    net = RaceIRTS(Z.shape[2], S.shape[1], a['d'], a['modes'], a['layers'], a['J'], a['dv'], a['dropout'], 1)
    net.load_state_dict(torch.load(CKPT, map_location='cpu'))
    net.eval()
    outs = []
    with torch.no_grad():
        for i in range(0, len(va), 256):
            b = torch.from_numpy(va[i:i + 256])
            T = int(L[b].max())
            outs.append(net(t[b, :T], Z[b, :T], M[b, :T], L[b], S[b]))
    p = torch.sigmoid(torch.cat(outs)[:, 0]).numpy()
    yv = y[va]
    check = dict(auroc=float(roc_auc_score(yv, p)), auprc=float(average_precision_score(yv, p)), recorded=proto['val'])
    if abs(check['auroc'] - proto['val']['auroc']) > 1e-4 or abs(check['auprc'] - proto['val']['auprc']) > 1e-4:
        raise SystemExit(f'checkpoint does not reproduce the recorded validation scores: {check}')
    n = D['mask'][va].sum((1, 2))
    q = np.quantile(n, [1 / 3, 2 / 3])
    g = np.digitize(n, q, right=True)
    rows = [dict(tercile=k + 1, records=int((g == k).sum()), positives=int(yv[g == k].sum()),
                 measurements_min=int(n[g == k].min()), measurements_max=int(n[g == k].max()),
                 auroc=float(roc_auc_score(yv[g == k], p[g == k]))) for k in range(3)]
    return check, [float(x) for x in q], rows, a


def trees(D, tr, va):
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', RuntimeWarning)
        X = features(D['times'], D['vals'], D['mask'], D['lens'], D['static'])
    y = D['y']

    def fit(lr, rounds):
        clf = HistGradientBoostingClassifier(learning_rate=lr, max_iter=rounds, early_stopping=False, random_state=0)
        p = clf.fit(X[tr], y[tr]).predict_proba(X[va])[:, 1]
        return dict(learning_rate=lr, rounds=rounds, val_auroc=float(roc_auc_score(y[va], p)),
                    val_auprc=float(average_precision_score(y[va], p)))

    return int(X.shape[1]), fit(0.1, 100), [fit(0.05, r) for r in (100, 200, 400, 700, 1000)]


def main():
    start = time.time()
    torch.set_num_threads(1)
    host = socket.gethostname()
    paths = {kind: OUT / f'{host}_p12_split1_val_{kind}.json' for kind in ('terciles', 'summary_tree')}
    for p in paths.values():
        if p.exists():
            raise SystemExit(f'{p} exists; result files are never overwritten')
    D = np.load(ROOT / 'data/raindrop/cache/P12.npz')
    tr, va = D['split0_train'], D['split0_val']
    src = {str(p.relative_to(ROOT)): sha256(p) for p in (Path(__file__).resolve(), ROOT / 'experiments/irts/race_irts_v3.py',
                                                         ROOT / 'experiments/tpp/race_tpp_v8.py',
                                                         ROOT / 'experiments/irts/summary_tree_diagnostic.py')}
    common = dict(status='completed', benchmark='IMTS', dataset='P12', part='validation', records=int(len(va)),
                  split=dict(paper=1, cache_index=0, raindrop_file='P12data/splits/phy12_split1.npy'),
                  host=host, versions=dict(numpy=np.__version__, sklearn=sklearn.__version__, torch=torch.__version__),
                  source_sha256=src, used_in='report/papers/clinical_events/paper.tex')

    t0 = time.time()
    check, q, rows, args = terciles(D, tr, va)
    res = dict(tag=paths['terciles'].stem, kind='validation AUROC by tercile of the number of measurements per record',
               model=dict(driver='experiments/irts/race_irts_v3.py', args=args, checkpoint=str(CKPT.relative_to(ROOT)),
                          checkpoint_sha256=sha256(CKPT), protocol_result=str(PROTO.relative_to(ROOT))),
               reproduction=check,
               tercile_rule='boundaries at the 1/3 and 2/3 quantiles of the per-record measurement count (numpy linear '
                            'interpolation); a record on a boundary joins the lower tercile',
               boundaries=q, terciles=rows, wall_s=time.time() - t0, **common)
    paths['terciles'].write_text(json.dumps(res, indent=1) + '\n')

    t0 = time.time()
    n_features, default, grid = trees(D, tr, va)
    res = dict(tag=paths['summary_tree'].stem,
               kind='gradient-boosted trees on per-channel summaries and static covariates (no neural training)',
               features='summary_tree_diagnostic.features: per-channel count, mean, min, max, first, last, last - first, '
                        'time of last measurement; plus static covariates', n_features=n_features,
               scikit_learn_defaults=default,
               appendix_d_procedure=grid,
               note='paper Table 7 quotes scikit_learn_defaults (fixed settings, no selection on validation)',
               wall_s=time.time() - t0, **common)
    paths['summary_tree'].write_text(json.dumps(res, indent=1) + '\n')
    print(json.dumps(dict(terciles=[round(r['auroc'], 4) for r in rows], reproduction=check,
                          trees_default=default, trees_grid=grid, wall_s=round(time.time() - start, 1)), indent=1))


if __name__ == '__main__':
    main()
