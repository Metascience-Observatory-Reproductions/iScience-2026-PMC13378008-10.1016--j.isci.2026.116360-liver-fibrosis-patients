"""Seed search for the mild-fibrosis rows P17-P21 of table 2, with the Table S1 mild viral
mean and SD fixed: value = mean + SD * draw, rounded as printed (age to whole years).

For each seed and generator, every run of 5 consecutive normal draws in the first 60 is
compared with each column; a run is reported when at least 4 of the 5 cells reproduce.
Generators: NumPy legacy RandomState (np.random.seed + normal), seeds 0-399,999; NumPy
default_rng, Python random.gauss and random.normalvariate, and legacy NumPy after one
uniform draw, seeds 0-29,999.

Usage (from the repository root): python screen/seed_search.py > screen/seed_search_output.txt
Takes about an hour on one core.
"""

import csv
import random
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / 'table2_patients.csv', encoding='utf-8')))
mild = rows[16:21]
S1 = {'Age': (47.8, 12.28, 1.0), 'Serum TB (umol/L)': (13.4, 4.81, 0.01),
      'Serum ALT (U/L)': (24.6, 19.14, 0.01), 'Serum AST (U/L)': (21.4, 7.8, 0.01),
      'Serum ALB (g/L)': (41.24, 7.22, 0.01), 'Emean (kPa)': (5.51, 0.22, 0.01)}
T = [(c, m, s, step, np.array([float(r[c]) for r in mild])) for c, (m, s, step) in S1.items()]
N = 60


def check(tag, seed, z):
    for c, m, s, step, v in T:
        g = m + s * z
        for off in range(N - 5 + 1):
            ok = np.abs(g[off:off + 5] - v) <= step / 2 + 1e-9
            if ok.sum() >= 4:
                print(f'{tag} seed {seed} {c} draws {off}-{off + 4}: '
                      f'{int(ok.sum())} of 5 {ok.astype(int).tolist()}', flush=True)


for seed in range(400_000):
    check('numpy_legacy', seed, np.random.RandomState(seed).standard_normal(N))
    if seed < 30_000:
        check('numpy_default_rng', seed, np.random.default_rng(seed).standard_normal(N))
        r = random.Random(seed)
        check('python_gauss', seed, np.array([r.gauss(0, 1) for _ in range(N)]))
        r = random.Random(seed)
        check('python_normalvariate', seed, np.array([r.normalvariate(0, 1) for _ in range(N)]))
        rs = np.random.RandomState(seed)
        rs.random_sample()
        check('numpy_legacy_after_one_uniform', seed, rs.standard_normal(N))
print('done')
