# Reproducing data in "ZDHHC17-mediated IKKβ palmitoylation suppresses NF-κB signaling to mitigate the progression of liver fibrosis" with a random number generator

**Summary**

- 230 of the 246 age, serum bilirubin (TB), ALT, AST, albumin (ALB) and liver stiffness (Emean)
  cells that the recipe below covers in Document S1, "table 2 Detailed information of enrolled
  patients", equal the output of NumPy's legacy normal generator, to the printed precision. They
  are in all 16 healthy-control rows (P01–P16), 5 mild-fibrosis rows (P17–P21), all 17 viral
  advanced-fibrosis rows (P23–P39), both NAFLD advanced-fibrosis rows (P40–P41) and all 7 viral
  F4 rows (P42–P48).
- Each reproduced column is `np.random.seed(s); np.random.normal(mean, SD, n)` with seed 42, 999
  or 1234, where `mean` and `SD` are the "mean ± SD" that Table S1 prints for that patient group
  and variable. Values are rounded to 2 decimals (age to whole years); a negative draw is printed
  as 0.01.
- The paper presents the table as the clinical data of the enrolled patients; the Methods describe
  a cohort of 49 participants and say nothing about simulated values.
- Because one seed is restarted for each column, the columns move in step: in the controls, age
  and the four serum values have Pearson r = 0.9998 with each other, and two rows (P05, P16) are
  near-identical.

**Paper.** Bin Fan, Meng Yi, Xiaolong Zhong, Shilin Li, Chunhui Yang, Peng Zhang, Daping Song,
Qing Xiao, Yujia Li, Xiaoqiong Duan and Limin Chen. "ZDHHC17-mediated IKKβ palmitoylation
suppresses NF-κB signaling to mitigate the progression of liver fibrosis." *iScience* 2026;
29(7): 116360. [doi:10.1016/j.isci.2026.116360](https://doi.org/10.1016/j.isci.2026.116360) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13378008).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   <https://doi.org/10.1016/j.isci.2026.116360> and download "Document S1. Figures S1–S19, Tables
   S1 and S2, and Data S1" from its Supplemental information (file `mmc1.pdf`; also listed under
   Supplementary files at <https://europepmc.org/article/PMC/PMC13378008>). The table "table 2
   Detailed information of enrolled patients" is on printed pages 26–28 (PDF pages 27–29): rows
   P01–P49, columns Age, Serum TB (umol/L), Serum ALT (U/L), Serum AST (U/L), Serum ALB (g/L) and
   Emean (kPa). The means and SDs used by the generator are in "table 1 Baseline characteristics of
   included patients" (Table S1) on printed page 25. `table2_patients.csv` in this repository is a
   transcription of every row and column of table 2.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/iScience-2026-PMC13378008-10.1016--j.isci.2026.116360-liver-fibrosis-patients.git
   cd iScience-2026-PMC13378008-10.1016--j.isci.2026.116360-liver-fibrosis-patients
   ```
3. **Install.** Python 3 with NumPy. The replay uses NumPy's legacy `RandomState` (what
   `np.random.seed` and `np.random.normal` use), whose stream has not changed between NumPy
   versions.
   ```
   pip install -r requirements.txt
   ```
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Document S1, table 2: published vs np.random.normal(Table S1 mean, Table S1 SD), rounded as printed, negatives printed as 0.01
     Age                   42 of  42 cells reproduced
     Serum TB (umol/L)     37 of  37 cells reproduced
     Serum ALT (U/L)       40 of  40 cells reproduced
     Serum AST (U/L)       44 of  44 cells reproduced
     Serum ALB (g/L)       43 of  43 cells reproduced
     Emean (kPa)           24 of  24 cells reproduced
   Cells the recipe covers that are printed differently (16):
     P12 TB    published   12.33  generated   12.2220
     P15 ALT   published   16.35  generated   16.2534
     P15 AST   published   18.00  generated   17.9892
     P16 TB    published   10.28  generated   10.2700
     P16 ALT   published   19.62  generated   19.6071
     P16 AST   published   19.61  generated   19.6004
     P18 ALB   published   31.64  generated   32.6412
     P28 TB    published    0.03  generated   -8.5616
     P28 ALB   published   39.53  generated   39.5234
     P30 TB    published    0.02  generated -105.5965
     P35 TB    published    12.3  generated  -39.5838
     P47 AST   published   37.56  generated   37.5761
     P47 ALB   published   37.10  generated   37.0943
     P47 Emean published   12.95  generated   12.9388
     P48 ALB   published   49.29  generated   49.2981
     P48 Emean published   16.50  generated   16.5110

   230 of 230 claimed cells reproduced exactly at the printed precision.
   ```
   Success is the last line `230 of 230 claimed cells reproduced exactly at the printed
   precision.` and exit status 0. The 16 cells listed in the middle are covered by the recipe but
   printed differently (see "Not explained"); they are not counted. The script writes
   `compare.csv`, with the published value, the generated value and their difference for every
   cell.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   print(np.round(np.random.normal(39.86, 5.87, 4), 2))    # controls, Serum ALB
   np.random.seed(1234)
   print(np.round(np.random.normal(47, 51.09, 4), 2))      # advanced, Serum ALT
   ```
   prints
   ```
   [42.78 39.05 43.66 48.8 ]
   [ 71.09 -13.85 120.2   31.03]
   ```
   | printed value | table 2 cell |
   |---|---|
   | 42.78, 39.05, 43.66, 48.8 | Serum ALB (g/L) of P01, P02, P03, P04: 42.78, 39.05, 43.66, 48.80 |
   | 71.09, 120.2, 31.03 | Serum ALT (U/L) of P23, P25, P26: 71.09, 120.20, 31.03 |
   | −13.85 | Serum ALT (U/L) of P24, printed as 0.01 |

## Table

Document S1 is the article's only supplementary document. Its "table 2 Detailed information of
enrolled patients" lists 49 people, P01–P49, with Age, Stage, Disease, Serum TB (umol/L), Serum
ALT (U/L), Serum AST (U/L), Serum ALB (g/L), Emean (kPa) and "Relative expression of ZDHHC17".
P01–P16 are "Normal histology", P17–P22 "Mild fibrosis (F0-1)" (P22 NAFLD, the rest "Viral
hepatic fibrosis"), P23–P41 "Advanced fibrosis (F2-3)" (P40–P41 NAFLD, the rest viral) and
P42–P49 "Liver fibrosis (F4)" (P49 NAFLD, the rest viral). The P42 Emean is printed "14，38" with
a full-width comma; `table2_patients.csv` has 14.38.

What the paper says:

- STAR Methods, Experimental model and study participant details: "This study enrolled a total
  of 49 participants, comprising 33 patients with liver fibrosis (LF) at various stages (F0-F4,
  according to the METAVIR scoring system) and 16 healthy controls." and "The mean age of the
  healthy control group was 50.19 ± 13.75 years ( Table S1 )."
- Method details: "Detailed demographic and clinical characteristics (e.g., age, sex, fibrosis
  stage, relevant serological markers) for all tissue and PBMC donors are summarized in Table
  S1 ."
- Results: "we collected PBMCs from 16 healthy individuals and 33 patients with various stages
  of LF, and qPCR was used to detect ZDHHC17 expression. The patient demographics are listed in
  Tables S1 and S2".
- Data and code availability: "Original western blot and microscopy images reported in this
  paper will be shared by the lead contact upon request. This paper does not report original
  code."

The article's only simulations are molecular docking and a "100ns simulation" of IKKβ and TAK1
structures. We found no statement that any patient value was simulated, generated or imputed.

## Finding

```python
import numpy as np

# Each column: np.random.seed(seed), then np.random.normal(mean, SD, n) with the
# mean and SD that Table S1 prints for that group and variable.

# --- Normal histology (healthy controls), 16 rows, seed 42 for every column ---
np.random.seed(42)
ctrl_age = np.random.normal(50.19, 13.75, 16)   # Age (years)
np.random.seed(42)
ctrl_tb = np.random.normal(11.23, 4.1, 16)      # Serum TB (umol/L)
np.random.seed(42)
ctrl_alt = np.random.normal(22, 10.22, 16)      # Serum ALT (U/L)
np.random.seed(42)
ctrl_ast = np.random.normal(20.75, 4.91, 16)    # Serum AST (U/L)
np.random.seed(42)
ctrl_alb = np.random.normal(39.86, 5.87, 16)    # Serum ALB (g/L)

# --- Mild fibrosis (F0-1), viral hepatic fibrosis, 5 rows (P17-P21) ---
np.random.seed(999)
mild_ast = np.random.normal(21.4, 7.8, 5)       # Serum AST (U/L)
np.random.seed(1234)
mild_alb = np.random.normal(41.24, 7.22, 5)     # Serum ALB (g/L)

# --- Advanced fibrosis (F2-3), viral hepatic fibrosis, 17 rows (P23-P39) ---
np.random.seed(42)
adv_age = np.random.normal(53.63, 10.63, 17)    # Age (years)
np.random.seed(999)
adv_tb = np.random.normal(35.09, 67.27, 17)     # Serum TB (umol/L)
np.random.seed(1234)
adv_alt = np.random.normal(47, 51.09, 17)       # Serum ALT (U/L)
np.random.seed(42)
adv_ast = np.random.normal(68.75, 117.64, 17)   # Serum AST (U/L)
np.random.seed(42)
adv_alb = np.random.normal(41.16, 6.99, 17)     # Serum ALB (g/L)
np.random.seed(42)
adv_emean = np.random.normal(8.31, 1.68, 17)    # Emean (kPa)

# A negative draw is printed as 0.01
adv_tb[adv_tb < 0] = 0.01
adv_alt[adv_alt < 0] = 0.01
adv_ast[adv_ast < 0] = 0.01

# --- Advanced fibrosis (F2-3), NAFLD, 2 rows (P40-P41), and liver fibrosis (F4), viral,
# 7 rows (P42-P48): seed 42 for every column (Age, TB, ALT, AST, ALB, Emean) ---
advn_cols, f4_cols = [], []
for m, s in [(68.5, 14.85), (30.8, 14.99), (68, 69.3), (63, 59.4), (46, 2.12), (8.4, 1.81)]:
    np.random.seed(42)
    advn_cols.append(np.random.normal(m, s, 2))
for m, s in [(51.5, 15.4), (22.78, 12.73), (47.33, 22.76), (42.5, 21.03), (38.67, 6.73), (13.4, 1.97)]:
    np.random.seed(42)
    f4_cols.append(np.random.normal(m, s, 7))

# Controls are printed in draw order 0-4, 6-15, with draw 5 as the last row (P16)
order = [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 5]
print('Number  Age     TB    ALT    AST    ALB')
for row, k in enumerate(order):
    print(f'P{row + 1:02d}  {ctrl_age[k]:5.0f} {ctrl_tb[k]:6.2f} {ctrl_alt[k]:6.2f} '
          f'{ctrl_ast[k]:6.2f} {ctrl_alb[k]:6.2f}')
print('Number    AST    ALB')
for k in range(5):
    print(f'P{17 + k:02d}  {mild_ast[k]:6.2f} {mild_alb[k]:6.2f}')
print('Number  Age     TB    ALT    AST    ALB  Emean')
for k in range(17):
    print(f'P{23 + k:02d}  {adv_age[k]:5.0f} {adv_tb[k]:6.2f} {adv_alt[k]:6.2f} '
          f'{adv_ast[k]:6.2f} {adv_alb[k]:6.2f} {adv_emean[k]:5.2f}')
for first, cols in [(40, advn_cols), (42, f4_cols)]:
    for k in range(len(cols[0])):
        print(f'P{first + k:02d}  {cols[0][k]:5.0f} '
              + ' '.join(f'{c[k]:6.2f}' for c in cols[1:5]) + f' {cols[5][k]:5.2f}')
```

- **Healthy controls, P01–P16: 74 of 80 cells.** Age and ALB are reproduced in all 16 rows, TB,
  ALT and AST in 14 rows each. Every column restarts seed 42 and uses the Table S1 "Normal
  histology" mean ± SD (age 50.19 ± 13.75, TB 11.23 ± 4.1, ALT 22 ± 10.22, AST 20.75 ± 4.91, ALB
  39.86 ± 5.87). The rows take draws 0–4 and 6–15 in order; draw 5 is the last row, P16 (draws 4
  and 5 differ only in the fifth decimal, so P05 and P16 could equally be swapped; compare their
  generated values in `compare.csv`).
- **Advanced fibrosis, viral, P23–P39: 98 of 102 cells.** Age, AST, ALB and Emean restart seed
  42, ALT uses seed 1234 and TB seed 999, all with draws 0–16 in row order and the Table S1 "Advanced
  fibrosis (F2-3), Viral hepatic fibrosis" mean ± SD (e.g. AST 68.75 ± 117.64). Eight reproduced
  cells are negative draws printed as 0.01 (ALT of P24, P32, P36; AST of P36, P37, P39; TB of P26,
  P36).
- **Advanced fibrosis, NAFLD, P40–P41: 12 of 12 cells.** Every column restarts seed 42 and takes
  draws 0–1 with the Table S1 "Advanced fibrosis (F2-3), NAFLD" mean ± SD (n = 2).
- **Liver fibrosis (F4), viral, P42–P48: 37 of 42 cells.** Every column restarts seed 42 and takes
  draws 0–6 in row order with the Table S1 "Liver fibrosis (F4), Viral hepatic fibrosis" mean ±
  SD. Age, TB and ALT are reproduced in all 7 rows, AST in 6, ALB and Emean in 5; the five other
  cells are in P47 and P48 (see "Not explained").
- **Mild fibrosis, P17–P21: 9 of 10 cells.** AST uses seed 999 and ALB seed 1234, draws 0–4 with
  the Table S1 mild viral mean ± SD; they are the same draws as the first five advanced-group TB
  and ALT values. The mild group's Age, TB, ALT and Emean, and the single-patient NAFLD rows P22
  and P49, are not reproduced (see "Not explained").
- No column is derived from another. The paper does not say that any of these values were
  simulated.

To run the program and check it against the table, follow "How to reproduce".

## Published vs generated values

Built from `compare.csv`. "gen." is the generated value rounded as printed (0.01 for a negative
draw); bold cells differ; "–" means the recipe does not cover the cell. Emean (24 of the 26
generated cells reproduced) is in `compare.csv`.

<table>
<tr><th rowspan="2">Number</th><th colspan="2">Age</th><th colspan="2">Serum TB (umol/L)</th><th colspan="2">Serum ALT (U/L)</th><th colspan="2">Serum AST (U/L)</th><th colspan="2">Serum ALB (g/L)</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>P01</td><td>57</td><td>57</td><td>13.27</td><td>13.27</td><td>27.08</td><td>27.08</td><td>23.19</td><td>23.19</td><td>42.78</td><td>42.78</td></tr>
<tr><td>P02</td><td>48</td><td>48</td><td>10.66</td><td>10.66</td><td>20.59</td><td>20.59</td><td>20.07</td><td>20.07</td><td>39.05</td><td>39.05</td></tr>
<tr><td>P03</td><td>59</td><td>59</td><td>13.89</td><td>13.89</td><td>28.62</td><td>28.62</td><td>23.93</td><td>23.93</td><td>43.66</td><td>43.66</td></tr>
<tr><td>P04</td><td>71</td><td>71</td><td>17.47</td><td>17.47</td><td>37.57</td><td>37.57</td><td>28.23</td><td>28.23</td><td>48.80</td><td>48.80</td></tr>
<tr><td>P05</td><td>47</td><td>47</td><td>10.27</td><td>10.27</td><td>19.61</td><td>19.61</td><td>19.60</td><td>19.60</td><td>38.49</td><td>38.49</td></tr>
<tr><td>P06</td><td>72</td><td>72</td><td>17.70</td><td>17.70</td><td>38.14</td><td>38.14</td><td>28.50</td><td>28.50</td><td>49.13</td><td>49.13</td></tr>
<tr><td>P07</td><td>61</td><td>61</td><td>14.38</td><td>14.38</td><td>29.84</td><td>29.84</td><td>24.52</td><td>24.52</td><td>44.36</td><td>44.36</td></tr>
<tr><td>P08</td><td>44</td><td>44</td><td>9.31</td><td>9.31</td><td>17.20</td><td>17.20</td><td>18.44</td><td>18.44</td><td>37.10</td><td>37.10</td></tr>
<tr><td>P09</td><td>58</td><td>58</td><td>13.45</td><td>13.45</td><td>27.54</td><td>27.54</td><td>23.41</td><td>23.41</td><td>43.04</td><td>43.04</td></tr>
<tr><td>P10</td><td>44</td><td>44</td><td>9.33</td><td>9.33</td><td>17.26</td><td>17.26</td><td>18.47</td><td>18.47</td><td>37.14</td><td>37.14</td></tr>
<tr><td>P11</td><td>44</td><td>44</td><td>9.32</td><td>9.32</td><td>17.24</td><td>17.24</td><td>18.46</td><td>18.46</td><td>37.13</td><td>37.13</td></tr>
<tr><td>P12</td><td>54</td><td>54</td><td><b>12.33</b></td><td><b>12.22</b></td><td>24.47</td><td>24.47</td><td>21.94</td><td>21.94</td><td>41.28</td><td>41.28</td></tr>
<tr><td>P13</td><td>24</td><td>24</td><td>3.39</td><td>3.39</td><td>2.45</td><td>2.45</td><td>11.36</td><td>11.36</td><td>28.63</td><td>28.63</td></tr>
<tr><td>P14</td><td>26</td><td>26</td><td>4.16</td><td>4.16</td><td>4.37</td><td>4.37</td><td>12.28</td><td>12.28</td><td>29.73</td><td>29.73</td></tr>
<tr><td>P15</td><td>42</td><td>42</td><td>8.92</td><td>8.92</td><td><b>16.35</b></td><td><b>16.25</b></td><td><b>18.00</b></td><td><b>17.99</b></td><td>36.56</td><td>36.56</td></tr>
<tr><td>P16</td><td>47</td><td>47</td><td><b>10.28</b></td><td><b>10.27</b></td><td><b>19.62</b></td><td><b>19.61</b></td><td><b>19.61</b></td><td><b>19.60</b></td><td>38.49</td><td>38.49</td></tr>
<tr><td>P17</td><td>42</td><td>–</td><td>12.80</td><td>–</td><td>30.26</td><td>–</td><td>22.39</td><td>22.39</td><td>44.64</td><td>44.64</td></tr>
<tr><td>P18</td><td>54</td><td>–</td><td>11.71</td><td>–</td><td>17.18</td><td>–</td><td>32.33</td><td>32.33</td><td><b>31.64</b></td><td><b>32.64</b></td></tr>
<tr><td>P19</td><td>47</td><td>–</td><td>16.96</td><td>–</td><td>47.15</td><td>–</td><td>23.86</td><td>23.86</td><td>51.58</td><td>51.58</td></tr>
<tr><td>P20</td><td>63</td><td>–</td><td>16.71</td><td>–</td><td>39.41</td><td>–</td><td>14.70</td><td>14.70</td><td>38.98</td><td>38.98</td></tr>
<tr><td>P21</td><td>31</td><td>–</td><td>10.09</td><td>–</td><td>9.01</td><td>–</td><td>19.32</td><td>19.32</td><td>36.04</td><td>36.04</td></tr>
<tr><td>P22</td><td>47</td><td>–</td><td>13.10</td><td>–</td><td>30.00</td><td>–</td><td>20.00</td><td>–</td><td>38.50</td><td>–</td></tr>
<tr><td>P23</td><td>59</td><td>59</td><td>43.64</td><td>43.64</td><td>71.09</td><td>71.09</td><td>127.18</td><td>127.18</td><td>44.63</td><td>44.63</td></tr>
<tr><td>P24</td><td>52</td><td>52</td><td>129.40</td><td>129.40</td><td>0.01</td><td>0.01</td><td>52.48</td><td>52.48</td><td>40.19</td><td>40.19</td></tr>
<tr><td>P25</td><td>61</td><td>61</td><td>56.27</td><td>56.27</td><td>120.20</td><td>120.20</td><td>144.94</td><td>144.94</td><td>45.69</td><td>45.69</td></tr>
<tr><td>P26</td><td>70</td><td>70</td><td>0.01</td><td>0.01</td><td>31.03</td><td>31.03</td><td>247.92</td><td>247.92</td><td>51.81</td><td>51.81</td></tr>
<tr><td>P27</td><td>51</td><td>51</td><td>17.19</td><td>17.19</td><td>10.19</td><td>10.19</td><td>41.20</td><td>41.20</td><td>39.52</td><td>39.52</td></tr>
<tr><td>P28</td><td>51</td><td>51</td><td><b>0.03</b></td><td><b>0.01</b></td><td>92.33</td><td>92.33</td><td>41.21</td><td>41.21</td><td><b>39.53</b></td><td><b>39.52</b></td></tr>
<tr><td>P29</td><td>70</td><td>70</td><td>140.45</td><td>140.45</td><td>90.92</td><td>90.92</td><td>254.53</td><td>254.53</td><td>52.20</td><td>52.20</td></tr>
<tr><td>P30</td><td>62</td><td>62</td><td><b>0.02</b></td><td><b>0.01</b></td><td>14.48</td><td>14.48</td><td>159.03</td><td>159.03</td><td>46.52</td><td>46.52</td></tr>
<tr><td>P31</td><td>49</td><td>49</td><td>133.06</td><td>133.06</td><td>47.80</td><td>47.80</td><td>13.52</td><td>13.52</td><td>37.88</td><td>37.88</td></tr>
<tr><td>P32</td><td>59</td><td>59</td><td>98.68</td><td>98.68</td><td>0.01</td><td>0.01</td><td>132.58</td><td>132.58</td><td>44.95</td><td>44.95</td></tr>
<tr><td>P33</td><td>49</td><td>49</td><td>8.17</td><td>8.17</td><td>105.76</td><td>105.76</td><td>14.23</td><td>14.23</td><td>37.92</td><td>37.92</td></tr>
<tr><td>P34</td><td>49</td><td>49</td><td>56.30</td><td>56.30</td><td>97.68</td><td>97.68</td><td>13.96</td><td>13.96</td><td>37.90</td><td>37.90</td></tr>
<tr><td>P35</td><td>56</td><td>56</td><td><b>12.3</b></td><td><b>0.01</b></td><td>95.71</td><td>95.71</td><td>97.21</td><td>97.21</td><td>42.85</td><td>42.85</td></tr>
<tr><td>P36</td><td>33</td><td>33</td><td>0.01</td><td>0.01</td><td>0.01</td><td>0.01</td><td>0.01</td><td>0.01</td><td>27.79</td><td>27.79</td></tr>
<tr><td>P37</td><td>35</td><td>35</td><td>22.42</td><td>22.42</td><td>29.93</td><td>29.93</td><td>0.01</td><td>0.01</td><td>29.10</td><td>29.10</td></tr>
<tr><td>P38</td><td>48</td><td>48</td><td>89.78</td><td>89.78</td><td>47.11</td><td>47.11</td><td>2.60</td><td>2.60</td><td>37.23</td><td>37.23</td></tr>
<tr><td>P39</td><td>43</td><td>43</td><td>24.24</td><td>24.24</td><td>67.71</td><td>67.71</td><td>0.01</td><td>0.01</td><td>34.08</td><td>34.08</td></tr>
<tr><td>P40</td><td>76</td><td>76</td><td>38.25</td><td>38.25</td><td>102.42</td><td>102.42</td><td>92.50</td><td>92.50</td><td>47.05</td><td>47.05</td></tr>
<tr><td>P41</td><td>66</td><td>66</td><td>28.73</td><td>28.73</td><td>58.42</td><td>58.42</td><td>54.79</td><td>54.79</td><td>45.71</td><td>45.71</td></tr>
<tr><td>P42</td><td>59</td><td>59</td><td>29.10</td><td>29.10</td><td>58.64</td><td>58.64</td><td>52.95</td><td>52.95</td><td>42.01</td><td>42.01</td></tr>
<tr><td>P43</td><td>49</td><td>49</td><td>21.02</td><td>21.02</td><td>44.18</td><td>44.18</td><td>39.59</td><td>39.59</td><td>37.74</td><td>37.74</td></tr>
<tr><td>P44</td><td>61</td><td>61</td><td>31.03</td><td>31.03</td><td>62.07</td><td>62.07</td><td>56.12</td><td>56.12</td><td>43.03</td><td>43.03</td></tr>
<tr><td>P45</td><td>75</td><td>75</td><td>42.17</td><td>42.17</td><td>81.99</td><td>81.99</td><td>74.53</td><td>74.53</td><td>48.92</td><td>48.92</td></tr>
<tr><td>P46</td><td>48</td><td>48</td><td>19.80</td><td>19.80</td><td>42.00</td><td>42.00</td><td>37.58</td><td>37.58</td><td>37.09</td><td>37.09</td></tr>
<tr><td>P47</td><td>48</td><td>48</td><td>19.80</td><td>19.80</td><td>42.00</td><td>42.00</td><td><b>37.56</b></td><td><b>37.58</b></td><td><b>37.10</b></td><td><b>37.09</b></td></tr>
<tr><td>P48</td><td>76</td><td>76</td><td>42.88</td><td>42.88</td><td>83.27</td><td>83.27</td><td>75.71</td><td>75.71</td><td><b>49.29</b></td><td><b>49.30</b></td></tr>
<tr><td>P49</td><td>46</td><td>–</td><td>227.1</td><td>–</td><td>89.00</td><td>–</td><td>143.00</td><td>–</td><td>22.70</td><td>–</td></tr>
</table>

## Blocks by seed

One generator, NumPy's legacy `normal`, with three seeds, each restarted for every column
(block). Built by `replay.py` (`blocks_by_seed.md`).

| seed | generator | blocks | cells reproduced | draws used | where |
|---|---|---|---|---|---|
| 42 | NumPy legacy `normal` | 21 | 190 | 0-16 | Normal histology P01-P16: Age, TB, ALT, AST, ALB; Advanced viral P23-P39: Age, AST, ALB, Emean; Advanced NAFLD P40-P41: Age, TB, ALT, AST, ALB, Emean; F4 viral P42-P48: Age, TB, ALT, AST, ALB, Emean |
| 999 | NumPy legacy `normal` | 2 | 19 | 0-16 | Mild viral P17-P21: AST; Advanced viral P23-P39: TB |
| 1234 | NumPy legacy `normal` | 2 | 21 | 0-16 | Mild viral P17-P21: ALB; Advanced viral P23-P39: ALT |
| total | | 25 | 230 | | |

Seed 42 is restarted for 21 columns in four patient groups, so the control, advanced-fibrosis
and F4 columns share the same draws (0–1 in the advanced NAFLD rows, 0–6 in the F4 rows, 0–15
in the controls, 0–16 in the viral advanced rows); seeds 999 and 1234 are each used once in the
mild group and once in the advanced group, again sharing draws 0–4.

## Supporting observations

`python checks.py` (no generator needed):

1. **Group sizes.** Table S1's group sizes add up to 49, as in the Methods, and table 2 has 49
   rows, one per participant, with the same number of rows in each group as Table S1.
2. **Table S1 against table 2.** The table 2 rows do not reproduce the Table S1 summaries exactly
   (control age 49.88 ± 13.42 against 50.19 ± 13.75; advanced AST 89.33 ± 85.68 against 68.75 ±
   117.64). This is what a sample drawn from normal(mean, SD) gives.
3. **P22 and P49** (the one mild and the one F4 NAFLD patient) each equal their Table S1 NAFLD
   column (n = 1) in all 7 columns.
4. **Columns in step.** In the controls, age has Pearson r = 0.9998 with TB, ALT, AST and ALB; in
   the viral advanced group, r = 0.9996 with ALB and Emean; in the viral F4 group, r = 0.9998 with
   all five. Standardised with the Table S1 mean and SD,
   the four serum values of a control row agree to within 0.003 in 14 of the 16 rows (not P12 and
   P15).
5. **Near-identical rows.** P05/P16 (age 47; TB 10.27/10.28, ALT 19.61/19.62, AST 19.60/19.61,
   ALB 38.49/38.49), P10/P11 (age 44, serum values within 0.02), P27/P28 (age 51; AST, ALB and
   Emean within 0.01) and P46/P47 (age 48; TB and ALT equal, AST, ALB and Emean within 0.02).
6. **Cells printed as 0.01–0.03.** Ten cells, all in the viral advanced group; P36 has 0.01 for TB, ALT
   and AST.
7. **Methods summary.** "60.9% (20/33)" – 20/33 is 60.6%. The mean age of the 21 patient rows is
   54.09 and the n-weighted mean of Table S1's patient groups is 52.76, against "52.4 years" in
   the Methods.
8. **ZDHHC17 in controls** averages 1.0012 (range 0.85–1.40), matching Table S1's "1".

## Figures

The reproduced values (age and serum chemistry) are not plotted in any figure of the article.
Figure 1B shows ZDHHC17 expression by stage, and that column is not reproduced, so no figure
comparison was made.

## Not explained

- **Sixteen cells that the recipe covers are printed differently** (`replay.py` lists them):
  - P16 TB, ALT and AST are 0.01 above the generated values (10.28, 19.62, 19.61 against 10.27,
    19.61, 19.60), and P28 ALB is 0.01 above (39.53 against 39.52). P16 and P28 are the rows
    whose draws nearly equal another row's (P05, P27).
  - P12 TB 12.33 (generated 12.22), P15 ALT 16.35 (16.25), P15 AST 18.00 (17.99), P18 ALB 31.64
    (32.64): one digit differs.
  - TB of P28, P30 and P35 is printed as 0.03, 0.02 and 12.3, where the draws are negative
    (−8.56, −105.60, −39.58); the other negative draws are printed as 0.01.
  - In the F4 rows, P47 AST 37.56 (generated 37.58), P47 ALB 37.10 (37.09), P47 Emean 12.95
    (12.94), P48 ALB 49.29 (49.30) and P48 Emean 16.50 (16.51). P47 is the row whose draw nearly
    equals P46's.
- **Mild group, P17–P21, Age, TB, ALT and Emean (20 cells), and all 49 ZDHHC17 values** are not
  reproduced. `screen/seed_search.py` fixes the Table S1 mild-group mean and SD and compares
  every run of 5 consecutive draws among the first 60 with each mild column: NumPy legacy seeds
  0–399,999, and NumPy `default_rng`, Python `random.gauss` / `normalvariate` and legacy NumPy
  after one uniform draw, seeds 0–29,999. Its output (`screen/seed_search_output.txt`) has no
  hit at all for TB or ALT, and only 4-of-5 hits for the integer Age and the 2-decimal Emean,
  scattered over unrelated seeds; the only 5-of-5 hit is seed 999 for AST, and the only other
  serum hit is seed 1234 for ALB (4 of 5, the P18 digit). `rngdetect screen`
  (CPU, 34,246 streams from 1,105 seeds, any mean and scale) finds nothing in the ZDHHC17 column
  of P01–P37 (all 37 rows, controls, patients; P38–P49 were not screened) or in the mild rows'
  Age, TB, ALT, Emean and ZDHHC17 stacked into one column (`screen/out/`).
- **P22 and P49** equal the Table S1 single-patient NAFLD columns and are not draws.

## Open checks

- Whether an earlier version of the work (preprint, thesis) has a version of the table: not
  searched.
- Table S1 itself is an image; we did not check its summaries against data other than table 2.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Document S1 (mmc1.pdf) [page 27], column 'p27 col@x394  | `np.random.seed(42)`, then `np.random.normal(39.86, 5.87, 16)` | — | 5–15 | 11 of 11 |
| F1B2 | Document S1 (mmc1.pdf) [page 27], column 'p27 col@x305  | `np.random.seed(42)`, then `np.random.normal(22, 10.22, 15)` | — | 5–14 | 10 of 10 |
| F2B1 | Document S1 (mmc1.pdf) [page 28], column 'p28 col@x305  | `np.random.seed(1234)`, then `np.random.normal(47, 51.09, 15)` | — | 0–14 | 12 of 12 |
| F3B1 | Document S1 (mmc1.pdf) [page 28], column 'p28 col@x351  | `np.random.seed(42)`, then `np.random.normal(68.75, 117.64, 14)` | — | 0–13 | 13 of 13 |
| F3B2 | Document S1 (mmc1.pdf) [page 28], column 'p28 col@x394  | `np.random.seed(42)`, then `np.random.normal(41.16, 6.99, 15)` | — | 6–14 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table2_patients.csv` | Document S1 table 2, all 49 rows and 10 columns, transcribed |
| `replay.py` | regenerates the values with NumPy and compares every cell; writes `compare.csv` and `blocks_by_seed.md` |
| `compare.csv` | published, generated and diff for Age, TB, ALT, AST, ALB and Emean of every row |
| `blocks_by_seed.md` | the "Blocks by seed" table |
| `checks.py` | checks against Table S1 and the Methods that need no generator |
| `screen/seed_search.py`, `screen/seed_search_output.txt` | seed search for the mild-group columns with the Table S1 mean and SD, and its output |
| `screen/col_*.csv`, `screen/out/` | the uncovered columns as CSV files and the `rngdetect screen` output for them |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgments). "This study was funded by National Natural Science Foundation of China (82400737 to Y.L.), CAMS Innovation Fund for Medical Sciences (2025-I2M-TS-12 to X.D.), Science & Technology Department of Sichuan Province (2024NSFSC1764 to Y.L.)."
