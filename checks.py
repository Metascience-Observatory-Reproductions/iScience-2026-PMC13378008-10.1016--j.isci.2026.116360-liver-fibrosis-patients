"""Consistency checks on Document S1 table 2 that need no random-number generator:
the table against Table S1 and the Methods, row patterns, and the cells printed as 0.01-0.03.
The Table S1 numbers below are transcribed from the image of Table S1 (Document S1, p. 25);
the Methods numbers are quoted in README.md.
"""

import csv
from pathlib import Path
from statistics import mean, stdev

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'table2_patients.csv', encoding='utf-8')))
by = {r['Number']: r for r in rows}
COLS = ['Age', 'Serum TB (umol/L)', 'Serum ALT (U/L)', 'Serum AST (U/L)', 'Serum ALB (g/L)',
        'Emean (kPa)', 'Relative expression of ZDHHC17']
SHORT = dict(zip(COLS, ['Age', 'TB', 'ALT', 'AST', 'ALB', 'Emean', 'ZDHHC17']))
GROUPS = {
    'Normal histology (P01-P16)': [f'P{i:02d}' for i in range(1, 17)],
    'Mild, viral (P17-P21)': [f'P{i:02d}' for i in range(17, 22)],
    'Mild, NAFLD (P22)': ['P22'],
    'Advanced, viral (P23-P39)': [f'P{i:02d}' for i in range(23, 40)],
    'Advanced, NAFLD (P40-P41)': ['P40', 'P41'],
    'F4, viral (P42-P48)': [f'P{i:02d}' for i in range(42, 49)],
    'F4, NAFLD (P49)': ['P49'],
}
# Table S1 (mean, SD, n) per group; SD None where Table S1 prints a single value
S1 = {
    'Normal histology (P01-P16)': dict(n=16, Age=(50.19, 13.75), TB=(11.23, 4.1), ALT=(22, 10.22),
                                       AST=(20.75, 4.91), ALB=(39.86, 5.87), ZDHHC17=(1, None)),
    'Mild, viral (P17-P21)': dict(n=5, Age=(47.8, 12.28), TB=(13.4, 4.81), ALT=(24.6, 19.14),
                                  AST=(21.4, 7.8), ALB=(41.24, 7.22), Emean=(5.51, 0.22),
                                  ZDHHC17=(0.89, 0.05)),
    'Mild, NAFLD (P22)': dict(n=1, Age=(47, None), TB=(13.1, None), ALT=(30, None), AST=(20, None),
                              ALB=(38.5, None), Emean=(4.88, None), ZDHHC17=(0.73, None)),
    'Advanced, viral (P23-P39)': dict(n=17, Age=(53.63, 10.63), TB=(35.09, 67.27), ALT=(47, 51.09),
                                      AST=(68.75, 117.64), ALB=(41.16, 6.99), Emean=(8.31, 1.68),
                                      ZDHHC17=(0.46, 0.16)),
    'Advanced, NAFLD (P40-P41)': dict(n=2, Age=(68.5, 14.85), TB=(30.8, 14.99), ALT=(68, 69.3),
                                      AST=(63, 59.4), ALB=(46, 2.12), Emean=(8.4, 1.81),
                                      ZDHHC17=(0.77, 0.43)),
    'F4, viral (P42-P48)': dict(n=7, Age=(51.5, 15.4), TB=(22.78, 12.73), ALT=(47.33, 22.76),
                                AST=(42.5, 21.03), ALB=(38.67, 6.73), Emean=(13.4, 1.97),
                                ZDHHC17=(0.44, 0.19)),
    'F4, NAFLD (P49)': dict(n=1, Age=(46, None), TB=(227.1, None), ALT=(89, None), AST=(143, None),
                            ALB=(22.7, None), Emean=(35.15, None), ZDHHC17=(0.52, None)),
}


def col(ps, c):
    return [float(by[p][c]) for p in ps]


def pearson(x, y):
    mx, my = mean(x), mean(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return sxy / (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5


k = 0


def obs(text):
    global k
    k += 1
    print(f'\n{k}. {text}')


obs('Group sizes. Methods: 49 participants, 33 with LF and 16 healthy controls.')
n_s1 = sum(v['n'] for v in S1.values())
print(f'   Table S1 group sizes add up to {n_s1}; table 2 has {len(rows)} rows.')
for g, ps in GROUPS.items():
    print(f'   {g:28s} table 2: {len(ps):2d} rows   Table S1 n = {S1[g]["n"]}')

obs('Table S1 mean +/- SD against the same statistics of the table 2 rows '
    '(the generated columns use the Table S1 numbers as the normal mean and SD).')
for g, ps in GROUPS.items():
    if len(ps) < 2:
        continue
    print(f'   {g}')
    for c in COLS:
        s = SHORT[c]
        if s not in S1[g]:
            continue
        v = col(ps, c)
        m, sd = S1[g][s]
        print(f'     {s:8s} Table S1 {m:g}' + (f' +/- {sd:g}' if sd else '')
              + f'   table 2 rows {mean(v):.2f} +/- {stdev(v):.2f}')

obs('P22 and P49, the single mild and F4 NAFLD patients, against their Table S1 columns (n = 1).')
for p, g in [('P22', 'Mild, NAFLD (P22)'), ('P49', 'F4, NAFLD (P49)')]:
    same = [SHORT[c] for c in COLS if float(by[p][c]) == S1[g][SHORT[c]][0]]
    print(f'   {p}: equal in {len(same)} of {len(COLS)} columns: {", ".join(same)}')

obs('Columns move in step within a group: Pearson r between age and each lab column.')
for g, cs in [('Normal histology (P01-P16)', COLS[1:5]),
              ('Advanced, viral (P23-P39)', COLS[1:6]),
              ('F4, viral (P42-P48)', COLS[1:6]),
              ('Mild, viral (P17-P21)', COLS[1:6])]:
    ps = GROUPS[g]
    print(f'   {g}: ' + ', '.join(f'{SHORT[c]} {pearson(col(ps, "Age"), col(ps, c)):.4f}' for c in cs))
ps = GROUPS['Normal histology (P01-P16)']
print('   Normal histology, (value - Table S1 mean) / Table S1 SD per row (TB, ALT, AST, ALB):')
tight = 0
for p in ps:
    zs = [(float(by[p][c]) - S1['Normal histology (P01-P16)'][SHORT[c]][0])
          / S1['Normal histology (P01-P16)'][SHORT[c]][1] for c in COLS[1:5]]
    spread = max(zs) - min(zs)
    tight += spread <= 0.003
    print(f'     {p}: ' + '  '.join(f'{z:+.3f}' for z in zs) + f'   spread {spread:.4f}')
print(f'   rows whose four values agree to within 0.003: {tight} of {len(ps)}')

obs('Pairs of rows with the same age whose seed-42 columns differ by at most 0.02.')
for a, b in [('P05', 'P16'), ('P10', 'P11'), ('P27', 'P28'), ('P46', 'P47')]:
    diffs = [f'{SHORT[c]} {by[a][c]}/{by[b][c]}' for c in COLS[:6] if by[a][c] or by[b][c]]
    print(f'   {a} / {b}: ' + '; '.join(diffs))

obs('Cells printed as 0.01, 0.02 or 0.03 (all in the advanced group).')
low = [(r['Number'], SHORT[c], r[c]) for r in rows for c in COLS[1:4] if float(r[c]) <= 0.03]
for p, s, v in low:
    print(f'   {p} {s} {v}')
print(f'   {len(low)} cells; patients with more than one: '
      + ', '.join(sorted({p for p, _, _ in low if sum(q == p for q, _, _ in low) > 1})))

obs('Methods: "The mean age of the patient group was 52.4 years, with 60.9% (20/33) being male."')
pat = [p for g, ps in GROUPS.items() if not g.startswith('Normal') for p in ps]
print(f'   20/33 = {100 * 20 / 33:.1f}%')
print(f'   mean age of the {len(pat)} patient rows of table 2: {mean(col(pat, "Age")):.2f}')
w = [(5, 47.8), (1, 47), (17, 53.63), (2, 68.5), (7, 51.5), (1, 46)]
print(f'   n-weighted mean of the Table S1 patient group ages (n = {sum(n for n, _ in w)}): '
      f'{sum(n * a for n, a in w) / sum(n for n, _ in w):.2f}')
ctrl = col(GROUPS['Normal histology (P01-P16)'], 'Age')
print(f'   Methods/Table S1 control age 50.19 +/- 13.75; table 2 controls {mean(ctrl):.2f} +/- {stdev(ctrl):.2f}')

obs('Relative expression of ZDHHC17 in the controls (Table S1 prints 1 for the control group).')
z = col(GROUPS['Normal histology (P01-P16)'], 'Relative expression of ZDHHC17')
print(f'   mean of P01-P16: {mean(z):.4f}; range {min(z):.2f}-{max(z):.2f}')
