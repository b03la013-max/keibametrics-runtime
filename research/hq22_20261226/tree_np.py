"""LightGBM text model evaluated with numpy only (the Mac worker needs no extra install)."""
from __future__ import annotations

import re

import numpy as np


class Booster:
    def __init__(self, text):
        self.trees = []
        for blk in re.split(r'\n(?=Tree=\d+\n)', text)[1:]:
            d = dict(x.split('=', 1) for x in blk.split('\nend of trees')[0].split('\n') if '=' in x)
            a = lambda k, t: np.array(d[k].split(), dtype=t) if d.get(k) else np.array([], t)
            self.trees.append((a('split_feature', int), a('threshold', float), a('decision_type', int), a('left_child', int), a('right_child', int),
                               a('leaf_value', float), a('cat_boundaries', int), a('cat_threshold', np.int64)))
        if not self.trees:
            raise ValueError('no tree in the model text')

    def predict(self, X):
        X = np.asarray(X, float)
        out, rows = np.zeros(len(X)), np.arange(len(X))
        for sf, th, dt, lc, rc, leaf, cb, ct in self.trees:
            if not len(sf):
                out += leaf[0]
                continue
            node = np.zeros(len(X), int)
            while (live := node >= 0).any():
                i, n = rows[live], node[live]
                v, d = X[i, sf[n]], dt[n]
                nan, miss = np.isnan(v), (d >> 2) & 3
                left = np.where(nan & (miss == 2), (d & 2) > 0, np.where(nan, 0.0, v) <= th[n])
                for j in np.flatnonzero(d & 1):                   # categorical: listed category goes left, unknown right
                    c, k = -1 if nan[j] else int(v[j]), int(th[n[j]])
                    w = ct[cb[k]:cb[k + 1]]
                    left[j] = 0 <= c < 32 * len(w) and bool((int(w[c // 32]) >> (c % 32)) & 1)
                node[live] = np.where(left, lc[n], rc[n])
            out += leaf[~node]
        return out
