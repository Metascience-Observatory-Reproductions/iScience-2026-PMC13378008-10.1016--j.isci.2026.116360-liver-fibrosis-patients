"""Regenerate Document S1 "table 2 Detailed information of enrolled patients" of
Fan et al., iScience 2026, with NumPy's legacy normal generator, and compare every cell.

Each generated column is np.random.normal(mean, SD, n) after np.random.seed(seed), with the
mean and SD that Table S1 ("table 1 Baseline characteristics of included patients") prints
for that group and variable. Values are rounded to 2 decimals (age to a whole year), and a
negative draw is printed as 0.01.

Writes compare.csv (published, generated and diff for every cell of the six numeric columns),
prints a summary, and exits non-zero unless every cell listed as reproduced equals its
published value. Cells known not to reproduce are listed in NOT_REPRODUCED and printed.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COLS = ['Age', 'Serum TB (umol/L)', 'Serum ALT (U/L)', 'Serum AST (U/L)',
        'Serum ALB (g/L)', 'Emean (kPa)']
SHORT = {'Age': 'Age', 'Serum TB (umol/L)': 'TB', 'Serum ALT (U/L)': 'ALT',
         'Serum AST (U/L)': 'AST', 'Serum ALB (g/L)': 'ALB', 'Emean (kPa)': 'Emean'}


def normal(seed, mean, sd, n):
    """np.random.seed(seed); np.random.normal(mean, sd, n), legacy RandomState."""
    return np.random.RandomState(seed).normal(mean, sd, n)


# (group rows, column) -> (seed, Table S1 mean, Table S1 SD)
RECIPES = {
    # Normal histology, P01-P16 (Table S1 column "Normal histology", n = 16)
    ('control', 'Age'): (42, 50.19, 13.75),
    ('control', 'Serum TB (umol/L)'): (42, 11.23, 4.1),
    ('control', 'Serum ALT (U/L)'): (42, 22, 10.22),
    ('control', 'Serum AST (U/L)'): (42, 20.75, 4.91),
    ('control', 'Serum ALB (g/L)'): (42, 39.86, 5.87),
    # Mild fibrosis (F0-1), viral hepatic fibrosis, P17-P21 (Table S1, n = 5)
    ('mild', 'Serum AST (U/L)'): (999, 21.4, 7.8),
    ('mild', 'Serum ALB (g/L)'): (1234, 41.24, 7.22),
    # Advanced fibrosis (F2-3), viral hepatic fibrosis, P23-P39 (Table S1, n = 17)
    ('advanced', 'Age'): (42, 53.63, 10.63),
    ('advanced', 'Serum TB (umol/L)'): (999, 35.09, 67.27),
    ('advanced', 'Serum ALT (U/L)'): (1234, 47, 51.09),
    ('advanced', 'Serum AST (U/L)'): (42, 68.75, 117.64),
    ('advanced', 'Serum ALB (g/L)'): (42, 41.16, 6.99),
    ('advanced', 'Emean (kPa)'): (42, 8.31, 1.68),
    # Advanced fibrosis (F2-3), NAFLD, P40-P41 (Table S1, n = 2)
    ('advanced NAFLD', 'Age'): (42, 68.5, 14.85),
    ('advanced NAFLD', 'Serum TB (umol/L)'): (42, 30.8, 14.99),
    ('advanced NAFLD', 'Serum ALT (U/L)'): (42, 68, 69.3),
    ('advanced NAFLD', 'Serum AST (U/L)'): (42, 63, 59.4),
    ('advanced NAFLD', 'Serum ALB (g/L)'): (42, 46, 2.12),
    ('advanced NAFLD', 'Emean (kPa)'): (42, 8.4, 1.81),
    # Liver fibrosis (F4), viral hepatic fibrosis, P42-P48 (Table S1, n = 7)
    ('F4', 'Age'): (42, 51.5, 15.4),
    ('F4', 'Serum TB (umol/L)'): (42, 22.78, 12.73),
    ('F4', 'Serum ALT (U/L)'): (42, 47.33, 22.76),
    ('F4', 'Serum AST (U/L)'): (42, 42.5, 21.03),
    ('F4', 'Serum ALB (g/L)'): (42, 38.67, 6.73),
    ('F4', 'Emean (kPa)'): (42, 13.4, 1.97),
}
GROUPS = {
    'control': [f'P{i:02d}' for i in range(1, 17)],
    'mild': [f'P{i:02d}' for i in range(17, 22)],
    'advanced': [f'P{i:02d}' for i in range(23, 40)],
    'advanced NAFLD': ['P40', 'P41'],
    'F4': [f'P{i:02d}' for i in range(42, 49)],
}
# Which draw each patient row takes. Controls: 16 draws; draw 5 is printed as the last
# row, P16 (draws 4 and 5 differ only in the 4th decimal of z, see checks.py).
DRAW = {p: k for k, p in enumerate(['P01', 'P02', 'P03', 'P04', 'P05', 'P16', 'P06', 'P07', 'P08',
                                    'P09', 'P10', 'P11', 'P12', 'P13', 'P14', 'P15'])}
DRAW.update({p: k for k, p in enumerate(GROUPS['mild'])})
DRAW.update({p: k for k, p in enumerate(GROUPS['advanced'])})
DRAW.update({p: k for k, p in enumerate(GROUPS['advanced NAFLD'])})
DRAW.update({p: k for k, p in enumerate(GROUPS['F4'])})

# Cells the recipe covers but that are printed differently (see README "Not explained").
NOT_REPRODUCED = {
    ('P12', 'Serum TB (umol/L)'), ('P15', 'Serum ALT (U/L)'), ('P15', 'Serum AST (U/L)'),
    ('P16', 'Serum TB (umol/L)'), ('P16', 'Serum ALT (U/L)'), ('P16', 'Serum AST (U/L)'),
    ('P18', 'Serum ALB (g/L)'),
    ('P28', 'Serum TB (umol/L)'), ('P28', 'Serum ALB (g/L)'), ('P30', 'Serum TB (umol/L)'), ('P35', 'Serum TB (umol/L)'),
    ('P47', 'Serum AST (U/L)'), ('P47', 'Serum ALB (g/L)'), ('P47', 'Emean (kPa)'),
    ('P48', 'Serum ALB (g/L)'), ('P48', 'Emean (kPa)'),
}

rows = list(csv.DictReader(open(HERE / 'table2_patients.csv', encoding='utf-8')))
group_of = {p: g for g, ps in GROUPS.items() for p in ps}
by_p = {r['Number']: r for r in rows}

generated = {}      # (patient, column) -> value before rounding (after the 0.01 floor)
raw = {}            # (patient, column) -> the draw itself
for (g, col), (seed, mean, sd) in RECIPES.items():
    x = normal(seed, mean, sd, len(GROUPS[g]))
    for p in GROUPS[g]:
        v = float(x[DRAW[p]])
        raw[(p, col)] = v
        generated[(p, col)] = v if v >= 0 else 0.01


def printed(col, v):
    return float(round(v)) if col == 'Age' else round(v, 2)


out, ok, n_claimed, bad, listed_misses = [], 0, 0, [], []
per_col = {c: [0, 0] for c in COLS}
for r in rows:
    p = r['Number']
    rec = {'Number': p, 'Group': group_of.get(p, {'P22': 'mild (NAFLD)', 'P49': 'F4 (NAFLD)'}.get(p))}
    for col in COLS:
        s = SHORT[col]
        pub = r[col]
        rec[f'{s}_published'] = pub
        g = generated.get((p, col))
        if g is None:
            rec[f'{s}_generated'] = ''
            rec[f'{s}_diff'] = ''
            continue
        d = float(pub) - g
        rec[f'{s}_generated'] = repr(g)
        rec[f'{s}_diff'] = '0' if d == 0 else f'{d:.2e}'
        match = float(pub) == printed(col, g)
        if (p, col) in NOT_REPRODUCED:
            listed_misses.append((p, col, pub, g, raw[(p, col)], match))
            continue
        n_claimed += 1
        per_col[col][1] += 1
        if match:
            ok += 1
            per_col[col][0] += 1
        else:
            bad.append((p, col, pub, g))
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

# blocks_by_seed.md: one row per seed, for the README's "Blocks by seed" table
GROUP_NAME = {'control': 'Normal histology P01-P16', 'mild': 'Mild viral P17-P21',
              'advanced': 'Advanced viral P23-P39', 'advanced NAFLD': 'Advanced NAFLD P40-P41',
              'F4': 'F4 viral P42-P48'}
lines = ['| seed | generator | blocks | cells reproduced | draws used | where |',
         '|---|---|---|---|---|---|']
tot_b = tot_c = 0
for seed in sorted({s for s, _, _ in RECIPES.values()}):
    keys = [(g, c) for (g, c), v in RECIPES.items() if v[0] == seed]
    cells = sum(1 for (g, c) in keys for p in GROUPS[g]
                if (p, c) not in NOT_REPRODUCED and float(by_p[p][c]) == printed(c, generated[(p, c)]))
    n_draw = max(len(GROUPS[g]) for g, _ in keys)
    where = '; '.join(f'{GROUP_NAME[g]}: ' + ', '.join(SHORT[c] for gg, c in keys if gg == g)
                      for g in GROUP_NAME if any(gg == g for gg, _ in keys))
    lines.append(f'| {seed} | NumPy legacy `normal` | {len(keys)} | {cells} | 0-{n_draw - 1} | {where} |')
    tot_b += len(keys)
    tot_c += cells
lines.append(f'| total | | {tot_b} | {tot_c} | | |')
(HERE / 'blocks_by_seed.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

print('Document S1, table 2: published vs np.random.normal(Table S1 mean, Table S1 SD), '
      'rounded as printed, negatives printed as 0.01')
for col in COLS:
    print(f'  {col:20s} {per_col[col][0]:3d} of {per_col[col][1]:3d} cells reproduced')
print(f'Cells the recipe covers that are printed differently ({len(listed_misses)}):')
for p, col, pub, g, x, match in listed_misses:
    print(f'  {p} {SHORT[col]:5s} published {pub:>7s}  generated {x:9.4f}'
          + ('  (now matches: remove from NOT_REPRODUCED)' if match else ''))
for p, col, pub, g in bad:
    print(f'MISMATCH {p} {col}: published {pub}, generated {g!r}')
print(f'\n{ok} of {n_claimed} claimed cells reproduced exactly at the printed precision.')
sys.exit(0 if ok == n_claimed and not bad and not any(m[5] for m in listed_misses) else 1)
