# Reproducing data in "AI dependency and academic motivation in higher education: the mediating role of learned helplessness and the moderating role of AI literacy" with a random number generator

**Summary**

- All **45 of 45** standardized factor loadings in Supplementary File 1 (Appendix A) are
  reproduced to the printed 3 decimals by NumPy's legacy generator with `np.random.seed(42)`.
- The recipe is five consecutive `np.random.normal(mean, sd, n)` calls, one per table, in the
  appendix's order: AI Dependency factor 1 (9 items), factor 2 (6), Learned Helplessness (14),
  AI Literacy (12) and Intrinsic Motivation (4). Together they use draws 0–44 of the stream, with
  no gaps.
- The paper presents the values as the result of a confirmatory factor analysis in AMOS on 457
  surveyed students. No statement that they were generated was found.
- The ranges and means that section 5.4 reports agree with the appendix, but the composite
  reliability and AVE recomputed from the appendix loadings do not match Table 5 (for example
  Learned Helplessness: CR 0.944 and AVE 0.545 from the loadings, against 0.908 and 0.568 in
  Table 5).

**Paper.** Cui Xiaohui and Tahir Jalal Khan. "AI dependency and academic motivation in higher
education: the mediating role of learned helplessness and the moderating role of AI literacy."
*Frontiers in Psychology* 2026; 17: 1896371.
[doi:10.3389/fpsyg.2026.1896371](https://doi.org/10.3389/fpsyg.2026.1896371) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13462467).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article
   ([doi:10.3389/fpsyg.2026.1896371](https://doi.org/10.3389/fpsyg.2026.1896371)) and download
   `Supplementary File 1` (`Supplementary_File_1.docx`, "Appendix A. Standardized Factor Loadings
   for All Items") from its
   [Supplementary Material](https://www.frontiersin.org/articles/10.3389/fpsyg.2026.1896371/full#supplementary-material)
   section; it is also attached to the article on
   [Europe PMC](https://europepmc.org/article/PMC/PMC13462467). The document has five tables,
   one per construct, each with columns `Item`, `Sample content / description` and `Loading`.
   The values are the `Loading` column of all five tables: items AID_F1_1–AID_F1_9,
   AID_F2_1–AID_F2_6, LH_1–LH_14, AIL_1–AIL_12 and IM_1–IM_4 (45 rows). `appendix_a_loadings.csv`
   in this repository is a transcription of those five tables, with the loading as printed.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychology-2026-PMC13462467-10.3389--fpsyg.2026.1896371-cfa-factor-loadings.git
   cd Frontiers-in-Psychology-2026-PMC13462467-10.3389--fpsyg.2026.1896371-cfa-factor-loadings
   ```
3. **Install.** Python 3 and NumPy:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed
   between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   AID_F1  draws 0-8  normal(0.775, 0.04):  9 of 9 loadings reproduced
   AID_F2  draws 9-14  normal(0.755, 0.04):  6 of 6 loadings reproduced
   LH      draws 15-28  normal(0.755, 0.045):  14 of 14 loadings reproduced
   AIL     draws 29-40  normal(0.745, 0.045):  12 of 12 loadings reproduced
   IM      draws 41-44  normal(0.775, 0.03):  4 of 4 loadings reproduced
   largest |published - generated| before rounding: 0.000497 (half a printed unit is 0.0005)

   45 of 45 Appendix A loadings reproduced to the printed 3 decimals.
   ```
   Success is the last line `45 of 45 ...` and exit status 0. The script also writes
   `compare.csv`, with the published value, the exact generated value and their difference for
   every item.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   print(np.round(np.random.normal(0.775, 0.04, 9), 3))   # AI Dependency, factor 1
   print(np.round(np.random.normal(0.755, 0.04, 6), 3))   # AI Dependency, factor 2
   print(np.round(np.random.normal(0.755, 0.045, 14), 3)) # Learned Helplessness
   ```
   prints
   ```
   [0.795 0.769 0.801 0.836 0.766 0.766 0.838 0.806 0.756]
   [0.777 0.736 0.736 0.765 0.678 0.686]
   [0.73  0.709 0.769 0.714 0.691 0.821 0.745 0.758 0.691 0.731 0.76  0.703
    0.772 0.728]
   ```
   These are the `Loading` cells of Appendix A: the first line is AID_F1_1 (0.795), AID_F1_2
   (0.769), AID_F1_3 (0.801) through AID_F1_9 (0.756); the second is AID_F2_1 (0.777) through
   AID_F2_6 (0.686); the third is LH_1 (0.730) through LH_14 (0.728).

## The table

Supplementary File 1 is headed "Appendix A. Standardized Factor Loadings for All Items" and
begins: "Confirmatory factor analysis yielded standardized loadings for all 45 items as follows.
All loadings exceed 0.50 and are statistically significant at p < 0.001. Sample content is
provided for illustration; the complete item wording follows the original validated scales cited
in Section 4.2." The "illustration" sentence refers to the item wording in the second column.

The article describes the analysis behind these loadings:

- Section 4.1, Research design and data collection: "The online questionnaire was then administered to 800 university students
  spread out across different institutions. A total of 457 questionnaires were returned,
  representing a response rate of 57.1%."
- Section 5.4, Measurement model: "Confirmatory factor analysis was conducted in AMOS to examine
  the measurement model. ... Factor loadings varied between 0.678 and 0.838 for AI Dependency
  (M = 0.769), 0.691 and 0.821 for Learned Helplessness (M = 0.737), 0.657 and 0.828 for AI
  Literacy (M = 0.735), and 0.731 and 0.780 for Intrinsic Motivation (M = 0.762). ... The list of
  standardized loadings at the item level is shown in Appendix A."
- Data availability statement: "The raw data supporting the conclusions of this article will be
  made available by the authors, without undue reservation."
- Generative AI statement: "Generative AI was used to draw the moderation graph (Figure 3)."

A search of the article and the supplement for `simulat`, `random`, `synthetic`, `seed`,
`hypothetical`, `illustrat` and `example` found no statement that the loadings were simulated.

## Finding

```python
import numpy as np

np.random.seed(42)   # one seed; the five tables are drawn in the order of Appendix A

# AI Dependency - Cognitive Integration & Habit (Factor 1): AID_F1_1 to AID_F1_9, draws 0-8
aid_f1 = np.round(np.random.normal(0.775, 0.040, 9), 3)

# AI Dependency - Autonomy Erosion (Factor 2): AID_F2_1 to AID_F2_6, draws 9-14
aid_f2 = np.round(np.random.normal(0.755, 0.040, 6), 3)

# Learned Helplessness (Chinese LHS): LH_1 to LH_14, draws 15-28
lh = np.round(np.random.normal(0.755, 0.045, 14), 3)

# AI Literacy (Wang et al., 2022): AIL_1 to AIL_12, draws 29-40
ail = np.round(np.random.normal(0.745, 0.045, 12), 3)

# Academic Intrinsic Motivation (AMS): IM_1 to IM_4, draws 41-44
im = np.round(np.random.normal(0.775, 0.030, 4), 3)

print("AID_F1", aid_f1.tolist())
print("AID_F2", aid_f2.tolist())
print("LH", lh.tolist())
print("AIL", ail.tolist())
print("IM", im.tolist())
```

- **Distributions.** Each table is a normal sample with a round mean and SD: 0.775 ± 0.040,
  0.755 ± 0.040, 0.755 ± 0.045, 0.745 ± 0.045 and 0.775 ± 0.030, rounded to 3 decimals. These
  are the roundest constants that reproduce every value; the screen's own least-squares fits
  are within 0.001 of them.
- **Stream positions.** The five blocks are consecutive: draws 0–8, 9–14, 15–28, 29–40, 41–44 of
  one seed-42 normal stream. Each table starts where the previous one ends, in the order the
  appendix prints them, and within each table the items are in row order.
- **Derived values.** None in the appendix. The article's per-construct ranges and means are
  computed from these values (observation 1); its CR and AVE are not (observation 2).
- The paper does not say the loadings were simulated.
- The screen flagged only the Learned Helplessness table (draws 15–28); the other four tables
  were found by extending the stream in both directions.
- To run and check it, see "How to reproduce".

## Published vs generated values

Built from `compare.csv`. "draw" is the position in the seed-42 normal stream.

| Item | draw | published | generated (3 dp) | generated (exact) |
|---|---|---|---|---|
| AID_F1_1 | 0 | 0.795 | 0.795 | 0.794869 |
| AID_F1_2 | 1 | 0.769 | 0.769 | 0.769469 |
| AID_F1_3 | 2 | 0.801 | 0.801 | 0.800908 |
| AID_F1_4 | 3 | 0.836 | 0.836 | 0.835921 |
| AID_F1_5 | 4 | 0.766 | 0.766 | 0.765634 |
| AID_F1_6 | 5 | 0.766 | 0.766 | 0.765635 |
| AID_F1_7 | 6 | 0.838 | 0.838 | 0.838169 |
| AID_F1_8 | 7 | 0.806 | 0.806 | 0.805697 |
| AID_F1_9 | 8 | 0.756 | 0.756 | 0.756221 |
| AID_F2_1 | 9 | 0.777 | 0.777 | 0.776702 |
| AID_F2_2 | 10 | 0.736 | 0.736 | 0.736463 |
| AID_F2_3 | 11 | 0.736 | 0.736 | 0.736371 |
| AID_F2_4 | 12 | 0.765 | 0.765 | 0.764678 |
| AID_F2_5 | 13 | 0.678 | 0.678 | 0.678469 |
| AID_F2_6 | 14 | 0.686 | 0.686 | 0.686003 |
| LH_1 | 15 | 0.730 | 0.730 | 0.729697 |
| LH_2 | 16 | 0.709 | 0.709 | 0.709423 |
| LH_3 | 17 | 0.769 | 0.769 | 0.769141 |
| LH_4 | 18 | 0.714 | 0.714 | 0.714139 |
| LH_5 | 19 | 0.691 | 0.691 | 0.691446 |
| LH_6 | 20 | 0.821 | 0.821 | 0.820954 |
| LH_7 | 21 | 0.745 | 0.745 | 0.744840 |
| LH_8 | 22 | 0.758 | 0.758 | 0.758039 |
| LH_9 | 23 | 0.691 | 0.691 | 0.690886 |
| LH_10 | 24 | 0.731 | 0.731 | 0.730503 |
| LH_11 | 25 | 0.760 | 0.760 | 0.759992 |
| LH_12 | 26 | 0.703 | 0.703 | 0.703205 |
| LH_13 | 27 | 0.772 | 0.772 | 0.771906 |
| LH_14 | 28 | 0.728 | 0.728 | 0.727971 |
| AIL_1 | 29 | 0.732 | 0.732 | 0.731874 |
| AIL_2 | 30 | 0.718 | 0.718 | 0.717923 |
| AIL_3 | 31 | 0.828 | 0.828 | 0.828353 |
| AIL_4 | 32 | 0.744 | 0.744 | 0.744393 |
| AIL_5 | 33 | 0.697 | 0.697 | 0.697403 |
| AIL_6 | 34 | 0.782 | 0.782 | 0.782015 |
| AIL_7 | 35 | 0.690 | 0.690 | 0.690062 |
| AIL_8 | 36 | 0.754 | 0.754 | 0.754399 |
| AIL_9 | 37 | 0.657 | 0.657 | 0.656815 |
| AIL_10 | 38 | 0.685 | 0.685 | 0.685232 |
| AIL_11 | 39 | 0.754 | 0.754 | 0.753859 |
| AIL_12 | 40 | 0.778 | 0.778 | 0.778231 |
| IM_1 | 41 | 0.780 | 0.780 | 0.780141 |
| IM_2 | 42 | 0.772 | 0.772 | 0.771531 |
| IM_3 | 43 | 0.766 | 0.766 | 0.765967 |
| IM_4 | 44 | 0.731 | 0.731 | 0.730644 |

The loadings are not plotted in any figure of the article (Figure 2 is the structural path
diagram), so there is no figure comparison.

## Supporting observations (`python checks.py`)

1. **The ranges and means in section 5.4 agree with the appendix.** Learned Helplessness
   0.691–0.821 (M = 0.7373), AI Literacy 0.657–0.828 (M = 0.7349) and Intrinsic Motivation
   0.731–0.780 (M = 0.7622) match the text. AI Dependency's range 0.678–0.838 matches; its mean
   over the 15 appendix loadings is 0.7674, against M = 0.769 in the text.
2. **Composite reliability and AVE recomputed from the appendix do not match Table 5.**
   Using the standard formulas (CR = (Σλ)² / ((Σλ)² + Σ(1 − λ²)), AVE = mean λ²):

   | construct | CR from loadings | CR Table 5 | AVE from loadings | AVE Table 5 |
   |---|---|---|---|---|
   | AI Dependency (15 items) | 0.956 | 0.912 | 0.591 | 0.574 |
   | Learned Helplessness | 0.944 | 0.908 | 0.545 | 0.568 |
   | AI Literacy | 0.934 | 0.896 | 0.542 | 0.551 |
   | Intrinsic Motivation | 0.847 | 0.864 | 0.581 | 0.614 |

   Table 5's √AVE column is consistent with its own AVE column (0.758, 0.754, 0.742, 0.784).
3. **Section 5.4 gives a second, narrower loading range.** After Table 5 the text says "CR values
   ranged from 0.864 to 0.912 and factor loadings from 0.71 to 0.83". The appendix loadings run
   from 0.657 to 0.838, and 12 of the 45 lie outside 0.71–0.83.
4. **The model's degrees of freedom do not fit 45 items.** Table 4 reports χ²(318) = 624.31 and
   χ²/df = 1.963 (624.31 / 318 = 1.963). A CFA of 45 items on four correlated factors has
   1,035 sample moments and 96 free parameters, so df = 939 (935 with AI Dependency as two
   factors). df = 318 is the count for a 27-item model on four correlated factors.

## Not explained

- Where Table 5's CR and AVE values, the "0.71 to 0.83" loading range and χ²(318) come from: they
  do not follow from the 45 appendix loadings (observations 2–4).
- The AI Dependency mean in section 5.4 (0.769) differs from the mean of the 15 appendix loadings
  (0.7674).
- The main-text tables (Tables 1–7) were screened against the same generator index with no match
  (3 numeric sequences tested). Their relation to the appendix values, if any, is not known.

## Open checks

- Whether the authors' raw survey data, which the data availability statement says "will be made
  available by the authors", reproduce the appendix loadings in a CFA.
- No earlier version (preprint, thesis or conference paper) of this work was looked for online;
  none is cited in the article.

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

## Technical notes

- `np.random.normal(loc, scale, n)` in the legacy generator returns `loc + scale * z` for the
  same standard-normal draws `z` as `standard_normal()`; `replay.py` asserts this for all 45
  values. The draws are the polar (Box–Muller) normals of `RandomState`, starting from the first
  pair after seeding (no draws consumed before).
- AID_F1_5 and AID_F1_6 are both 0.766 because draws 4 and 5 of the seed-42 stream are nearly
  equal (0.765634 and 0.765635 after scaling).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Supplementary_File_1.docx [table 3], column Loading (Learned Helplessness) | `np.random.seed(42)`, then `np.random.normal(0.755, 0.045, 29)` | — | 15–28 | 14 of 14 |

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
| `README.md` | this file |
| `appendix_a_loadings.csv` | the five tables of Supplementary File 1, transcribed (table, Item, Sample content / description, Loading as printed) |
| `replay.py` | regenerates the 45 loadings with NumPy and compares each one; writes `compare.csv` |
| `compare.csv` | table, item, stream position, published, generated (exact), diff |
| `checks.py` | ranges, means, CR, AVE and degrees of freedom recomputed against the article |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declared that financial support was not received for this work and/or its publication."
