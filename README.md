# Reproducing data in "ZDHHC17-mediated IKKβ palmitoylation suppresses NF-κB signaling to mitigate the progression of liver fibrosis" with a random number generator

**Summary**

- 169 of the 180 age, serum bilirubin (TB), ALT, AST, albumin (ALB) and liver stiffness (Emean)
  cells that the recipe below covers in Document S1, "table 2 Detailed information of enrolled
  patients", equal the output of NumPy's legacy normal generator, to the printed precision. They
  are in all 16 healthy-control rows (P01–P16), 5 mild-fibrosis rows (P17–P21) and all 15
  advanced-fibrosis rows (P23–P37).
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
   Detailed information of enrolled patients" is on printed pages 26–27 (PDF pages 27–28): rows
   P01–P37, columns Age, Serum TB (umol/L), Serum ALT (U/L), Serum AST (U/L), Serum ALB (g/L) and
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
     Age                   31 of  31 cells reproduced
     Serum TB (umol/L)     26 of  26 cells reproduced
     Serum ALT (U/L)       29 of  29 cells reproduced
     Serum AST (U/L)       34 of  34 cells reproduced
     Serum ALB (g/L)       34 of  34 cells reproduced
     Emean (kPa)           15 of  15 cells reproduced
   Cells the recipe covers that are printed differently (11):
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

   169 of 169 claimed cells reproduced exactly at the printed precision.
   ```
   Success is the last line `169 of 169 claimed cells reproduced exactly at the printed
   precision.` and exit status 0. The 11 cells listed in the middle are covered by the recipe but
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
enrolled patients" lists 37 people, P01–P37, with Age, Stage, Disease, Serum TB (umol/L), Serum
ALT (U/L), Serum AST (U/L), Serum ALB (g/L), Emean (kPa) and "Relative expression of ZDHHC17".
P01–P16 are "Normal histology", P17–P22 "Mild fibrosis (F0-1)" (P22 NAFLD, the rest "Viral
hepatic fibrosis") and P23–P37 "Advanced fibrosis (F2-3)", all viral.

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

# --- Advanced fibrosis (F2-3), viral hepatic fibrosis, 15 rows (P23-P37) ---
np.random.seed(42)
adv_age = np.random.normal(53.63, 10.63, 15)    # Age (years)
np.random.seed(999)
adv_tb = np.random.normal(35.09, 67.27, 15)     # Serum TB (umol/L)
np.random.seed(1234)
adv_alt = np.random.normal(47, 51.09, 15)       # Serum ALT (U/L)
np.random.seed(42)
adv_ast = np.random.normal(68.75, 117.64, 15)   # Serum AST (U/L)
np.random.seed(42)
adv_alb = np.random.normal(41.16, 6.99, 15)     # Serum ALB (g/L)
np.random.seed(42)
adv_emean = np.random.normal(8.31, 1.68, 15)    # Emean (kPa)

# A negative draw is printed as 0.01
adv_tb[adv_tb < 0] = 0.01
adv_alt[adv_alt < 0] = 0.01
adv_ast[adv_ast < 0] = 0.01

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
for k in range(15):
    print(f'P{23 + k:02d}  {adv_age[k]:5.0f} {adv_tb[k]:6.2f} {adv_alt[k]:6.2f} '
          f'{adv_ast[k]:6.2f} {adv_alb[k]:6.2f} {adv_emean[k]:5.2f}')
```

- **Healthy controls, P01–P16: 74 of 80 cells.** Age and ALB are reproduced in all 16 rows, TB,
  ALT and AST in 14 rows each. Every column restarts seed 42 and uses the Table S1 "Normal
  histology" mean ± SD (age 50.19 ± 13.75, TB 11.23 ± 4.1, ALT 22 ± 10.22, AST 20.75 ± 4.91, ALB
  39.86 ± 5.87). The rows take draws 0–4 and 6–15 in order; draw 5 is the last row, P16 (draws 4
  and 5 differ only in the fifth decimal, so P05 and P16 could equally be swapped; compare their
  generated values in `compare.csv`).
- **Advanced fibrosis, P23–P37: 86 of 90 cells.** Age, AST, ALB and Emean restart seed 42, ALT
  uses seed 1234 and TB seed 999, all with draws 0–14 in row order and the Table S1 "Advanced
  fibrosis (F2-3), Viral hepatic fibrosis" mean ± SD (e.g. AST 68.75 ± 117.64). Seven reproduced
  cells are negative draws printed as 0.01 (ALT of P24, P32, P36; AST of P36, P37; TB of P26,
  P36).
- **Mild fibrosis, P17–P21: 9 of 10 cells.** AST uses seed 999 and ALB seed 1234, draws 0–4 with
  the Table S1 mild viral mean ± SD; they are the same draws as the first five advanced-group TB
  and ALT values. The mild group's Age, TB, ALT and Emean, and the NAFLD row P22, are not
  reproduced (see "Not explained").
- No column is derived from another. The paper does not say that any of these values were
  simulated.

To run the program and check it against the table, follow "How to reproduce".

## Published vs generated values

Built from `compare.csv`. "gen." is the generated value rounded as printed (0.01 for a negative
draw); bold cells differ; "–" means the recipe does not cover the cell. Emean (15 of 15 advanced
rows reproduced) is in `compare.csv`.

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
</table>

## Blocks by seed

One generator, NumPy's legacy `normal`, with three seeds, each restarted for every column
(block). Built by `replay.py` (`blocks_by_seed.md`).

| seed | generator | blocks | cells reproduced | draws used | where |
|---|---|---|---|---|---|
| 42 | NumPy legacy `normal` | 9 | 133 | 0-15 | Normal histology P01-P16: Age, TB, ALT, AST, ALB; Advanced viral P23-P37: Age, AST, ALB, Emean |
| 999 | NumPy legacy `normal` | 2 | 17 | 0-14 | Mild viral P17-P21: AST; Advanced viral P23-P37: TB |
| 1234 | NumPy legacy `normal` | 2 | 19 | 0-14 | Mild viral P17-P21: ALB; Advanced viral P23-P37: ALT |
| total | | 13 | 169 | | |

Seed 42 is restarted for nine columns in two patient groups, so the control and advanced-fibrosis
columns share the same draws 0–14; seeds 999 and 1234 are each used once in the mild group and
once in the advanced group, again sharing draws 0–4.

## Supporting observations

`python checks.py` (no generator needed):

1. **Group sizes.** Table S1's group sizes add up to 49, as in the Methods, but table 2 has 37
   rows: 15 advanced viral patients against 17 in Table S1, and none of the 2 advanced NAFLD or 8
   F4 patients.
2. **Table S1 against table 2.** The table 2 rows do not reproduce the Table S1 summaries exactly
   (control age 49.88 ± 13.42 against 50.19 ± 13.75; advanced AST 89.33 ± 85.68 against 68.75 ±
   117.64). This is what a sample drawn from normal(mean, SD) gives.
3. **P22** (the one mild NAFLD patient) equals the Table S1 mild NAFLD column (n = 1) in all 7
   columns.
4. **Columns in step.** In the controls, age has Pearson r = 0.9998 with TB, ALT, AST and ALB; in
   the advanced group, r = 0.9996 with ALB and Emean. Standardised with the Table S1 mean and SD,
   the four serum values of a control row agree to within 0.003 in 14 of the 16 rows (not P12 and
   P15).
5. **Near-identical rows.** P05/P16 (age 47; TB 10.27/10.28, ALT 19.61/19.62, AST 19.60/19.61,
   ALB 38.49/38.49), P10/P11 (age 44, serum values within 0.02) and P27/P28 (age 51; AST, ALB and
   Emean within 0.01).
6. **Cells printed as 0.01–0.03.** Nine cells, all in the advanced group; P36 has 0.01 for TB, ALT
   and AST.
7. **Methods summary.** "60.9% (20/33)" – 20/33 is 60.6%. The mean age of the 21 patient rows is
   51.90 and the n-weighted mean of Table S1's patient groups is 52.76, against "52.4 years" in
   the Methods.
8. **ZDHHC17 in controls** averages 1.0012 (range 0.85–1.40), matching Table S1's "1".

## Figures

The reproduced values (age and serum chemistry) are not plotted in any figure of the article.
Figure 1B shows ZDHHC17 expression by stage, and that column is not reproduced, so no figure
comparison was made.

## Not explained

- **Eleven cells that the recipe covers are printed differently** (`replay.py` lists them):
  - P16 TB, ALT and AST are 0.01 above the generated values (10.28, 19.62, 19.61 against 10.27,
    19.61, 19.60), and P28 ALB is 0.01 above (39.53 against 39.52). P16 and P28 are the rows
    whose draws nearly equal another row's (P05, P27).
  - P12 TB 12.33 (generated 12.22), P15 ALT 16.35 (16.25), P15 AST 18.00 (17.99), P18 ALB 31.64
    (32.64): one digit differs.
  - TB of P28, P30 and P35 is printed as 0.03, 0.02 and 12.3, where the draws are negative
    (−8.56, −105.60, −39.58); the other negative draws are printed as 0.01.
- **Mild group, P17–P21, Age, TB, ALT and Emean (20 cells), and all 37 ZDHHC17 values** are not
  reproduced. `screen/seed_search.py` fixes the Table S1 mild-group mean and SD and compares
  every run of 5 consecutive draws among the first 60 with each mild column: NumPy legacy seeds
  0–399,999, and NumPy `default_rng`, Python `random.gauss` / `normalvariate` and legacy NumPy
  after one uniform draw, seeds 0–29,999. Its output (`screen/seed_search_output.txt`) has no
  hit at all for TB or ALT, and only 4-of-5 hits for the integer Age and the 2-decimal Emean,
  scattered over unrelated seeds; the only 5-of-5 hit is seed 999 for AST, and the only other
  serum hit is seed 1234 for ALB (4 of 5, the P18 digit). `rngdetect screen`
  (CPU, 34,246 streams from 1,105 seeds, any mean and scale) finds nothing in the ZDHHC17 column
  (all 37 rows, controls, patients) or in the mild rows' Age, TB, ALT, Emean and ZDHHC17 stacked
  into one column (`screen/out/`).
- **P22** equals the Table S1 single-patient NAFLD column and is not a draw.
- The values of the 12 participants of Table S1 who have no row in table 2.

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
| `table2_patients.csv` | Document S1 table 2, all 37 rows and 10 columns, transcribed |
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
