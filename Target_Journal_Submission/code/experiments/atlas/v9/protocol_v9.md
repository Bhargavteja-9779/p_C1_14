# Plan v9 (pre-specified; committed before any MHI-A value is computed): audit of a third released index trained on
# independent data, MHI-A

## Why
The two indices audited so far (GMWI2, GMHI) share 83% of their healthy training samples. MHI-A (Blount et al., Front
Microbiol 2022, doi:10.3389/fmicb.2021.781275, CC BY) was built on a US clinical trial (recurrent C. difficile, PUNCH CD2)
and validated on HMP, Scandinavian PopCol adults and FMT donors: no overlap with GMWI2/GMHI and no East Asian data. It
tests whether the population dependence appears in an index with fully independent training data.
Caveat stated in advance: MHI-A was designed for post-antibiotic dysbiosis, and its developers used a proprietary
16S/shotgun pipeline, not MetaPhlAn3.

## Index (from the paper's text, read 2026-11-28)
MHI-A = (Bacteroidia + Clostridia) / (Gammaproteobacteria + Bacilli), class-level relative abundances; "healthy-like"
above 7.2. Here: MetaPhlAn3 class rows c__Bacteroidia, c__Clostridia, c__Gammaproteobacteria, c__Bacilli from
curatedMetagenomicData (all 61 cached studies). A person is flagged (non-healthy) if MHI-A <= 7.2. A zero denominator
with a positive numerator counts as healthy-like; 0/0 counts as flagged; both are counted and reported.

## Reference rate
The developers report 98% (HMP) and 94% (PopCol, shotgun) of healthy adults above 7.2. We pre-specify alpha_MHI = 0.06
(PopCol, the shotgun reference) and the band 0.03-0.09 (half to one and a half times alpha, as for GMWI2).

## Data
The same strict set as the atlas (healthy adults, strict_person, STRICT_DROP_STUDIES excluded, one sample per person,
de-duplicated, populations with >= 20 people) and the full set as a check. No population is excluded for having been
used by the developers (none of the cMD studies is in MHI-A's training data).

## Gate
Q1: the four class rows are present (possibly zero) for every sample; else stop and report.

## Hypotheses (Holm over H1-H3 where a P value exists)
- H1 heterogeneity: DerSimonian-Laird I2 >= 0.5 for logit share flagged across strict populations (supported/falsified).
- H2 band: share of strict populations outside 0.03-0.09 exceeds that expected from binomial sampling noise at
  alpha = 0.06 (one-sided exact Poisson-binomial test, as GMWI2 G2).
- H3 geography: East Asian strict populations (China, Japan, South Korea; Mongolia counted as other) have a higher share
  flagged than the others (one-sided Mann-Whitney). Inconclusive if fewer than 3 East Asian populations.
- Secondary (no test): populations labelled non-westernised vs westernised; full set; ties at the cut-off; Spearman rho
  between population shares flagged by MHI-A and by GMWI2 (populations scored by both).
If H1 is falsified, the paper will say that the population dependence did not appear in an index trained on
independent data.
