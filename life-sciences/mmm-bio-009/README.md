# Nonlinear averaging in synthetic saturating-response measurements

**SHS release MMM-BIO-009 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-BIO-009 | computational methods note | 28 December 2026 | AI-assisted Mira/MMM | SHS-reviewed research note**

## Abstract
A response computed at a pooled mean input can differ from the weighted mean of responses to heterogeneous inputs. For a dimensionless Michaelis–Menten-shaped function under fixed parameters, we derive the exact two-input discrepancy and enumerate 189 artificial fixtures. The estimated response at the mean exceeds the aggregate response in 135 and equals it in 54; 225 of 5,859 within-parameter fixture-pair comparisons show strict reversal of input-mean versus average-response ordering. This is a mathematical measurement caution, not evidence about particular enzymes, aging, physiology or clinical outcomes.

## Background and methods
IUPAC defines Michaelis–Menten kinetics as an initial-rate saturation relation at fixed relevant conditions [1]. A review of general enzyme principles also introduces the limiting rate and characteristic substrate concentration [2]. Here assume normalized constant limiting response 1, positive dimensionless k, x at least zero, and abstract response f(x)=x/(k+x). No enzyme, biological material, patient, phenotype, pathway or experimental condition is assigned. For equal or unequal input classes l,h and weight p on l, m=p*l+(1-p)*h; compare f(m) with A=p*f(l)+(1-p)*f(h). Algebra gives
```
f(m)-A = k*p*(1-p)*(h-l)^2 / ((k+l)*(k+h)*(k+m)).
```
The gap is nonnegative, strictly positive for unequal inputs and weights strictly between zero and one. The chord from x=0 to x=5 yields A >= m/(k+5) for inputs in that interval. The upper bound is f(m). These are properties of concavity, not a new general inequality.

Enumerate k in {1,2,4}, all integer pairs 0<=l<=h<=5, p in {1/4,1/2,3/4}; 189 labeled fixtures including repeated representations of equal inputs. Compare unordered fixture pairs only within each k. Exact rational arithmetic prevents rounding errors. The independent-form tests use the algebraic identity and chord bounds rather than duplicating the direct averaging expression.

## Results
135 strict positive gaps, 54 zero gaps; largest absolute gap in the grid 25/72 (k=1, l=0,h=5,p=3/4,m=5/4,A=5/24). Among 5,859 labeled comparisons, 210 have equal input mean and unequal average response; 225 strictly reverse mean versus mean-response ordering. For example, at k=1, (l,h,p)=(0,1,1/4) yields mean 3/4 and A=3/8, while (0,2,1/2) yields mean 1 and A=1/3. Three test groups pass. The counts characterize this arbitrarily chosen grid, not prevalence, sampling uncertainty or biological effect sizes.

## Interpretation, alternatives, falsifier
Separate the response of a pooled mean from an average under heterogeneity. Linear response would commute with averaging; cooperative or mixed-parameter responses can have different curvature and invalidate the bound. Dynamic feedback, differences in enzyme amounts, substrate depletion and non-comparable populations are outside the model. Perturbing assumptions or finding an exact contrary case falsifies the stated bound. Scientific application would require validated non-sensitive aggregate measurements and a justified kinetic and weighting model; this paper supplies neither protocols nor actionable health conclusions. The possible research use in molecular-aging methods is a caution about averaging and aggregation, not evidence for any aging mechanism, longevity intervention or biomarker.

## Reproduction
Run `python MMM-BIO-009-CODE.py` and `python MMM-BIO-009-TEST.py` from the artifact directory. Python standard library only. Separate logic in tests, no independent laboratory or human validation. Original-to-MMM synthetic comparison; no claim of scientific novelty.

## References
1. IUPAC Gold Book, Michaelis–Menten kinetics, https://goldbook.iupac.org/terms/view/M03892
2. Robinson PK (2015), Enzymes: principles and biotechnological applications, *Essays in Biochemistry*, https://pmc.ncbi.nlm.nih.gov/articles/PMC4692135/
