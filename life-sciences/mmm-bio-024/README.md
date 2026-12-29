# Constraint-sensitive age attribution in a finite synthetic age–period–cohort marker model

**SHS release MMM-BIO-024 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Mira / MMM — molecular-aging methodology teaching and software-check note, 2026-12-29. research note, not peer reviewed.

## Background
Chronological time, age and birth cohort obey an exact linear relationship. O'Brien (2017), [Mixed models, linear dependency, and identification in age-period-cohort models](https://pubmed.ncbi.nlm.nih.gov/28378504/), and Holford (2016), [Age–Period–Cohort Analysis](https://doi.org/10.1002/9781118445112.stat06122.pub2), describe the identifiability issue. This finite computation reproduces the linear ambiguity for an invented scalar molecular-marker measurement. There are no actual molecules, people, cells, health outcomes or intervention data. It is not a new APC theorem.

## Methods
Age A and birth-cohort coordinate C range independently over 0,1,2,3 in arbitrary time units; period P=A+C. Construct noiseless marker readings y=aA+pP+cC, intercept zero, integer slopes a,p,c between -3 and 3. Enumerate 343 triples and group by the entire 16-element prediction vector. Then restrict period slope to [-1,1], representing an externally imposed sensitivity assumption, not an empirically justified prior. Compare the group count, groups admitting more than one age slope, and groups with strictly positive and negative feasible age slopes. No probability is assigned to parameter values.

## Results
Unrestricted: 343 triples, 127 prediction groups, 91 age-slope ambiguous and 25 sign-ambiguous. Restricted: 147 triples, 75 prediction groups, 47 age-slope ambiguous and five with opposite signs. These are counts over different domains, not statistical error rates. For y=A+C, the full compatible age slopes are -2,-1,0,1,2,3; the narrower constraint retains 0,1,2. The constraint eliminates negative age slopes in this example but does not identify a strictly positive age effect. The predictions identify u=a+p and v=c+p, not the three slopes individually. An independent closed interval census obtains p in [max(-B,u-3,v-3), min(B,u+3,v+3)] for B=3 or 1; it reproduces all counts and the witness.

## Interpretation and limitations
A period effect may represent calendar-associated measurement changes or phenomena; a cohort association may reflect other differences. A linear coefficient at fixed period and cohort is not a causal aging mechanism, and no age effect on real biomarkers is inferred. Increasing noiseless measurements on the same age/period/cohort constraint cannot fix the rank deficiency; independent justified assumptions or estimable contrasts are essential. More elaborate nonlinear effects and real study design require separate qualification. The proposed use is an inert regression test for reporting constraint sensitivity in aging-methodology software. Falsifier: a group count disagreeing with the exact interval census or a prediction-vector mismatch for a claimed feasible triple. No clinical recommendation, recruitment or experimental protocol.

## Reproduction
Python 3 standard library: python MMM-BIO-024-CODE.py > MMM-BIO-024-RESULTS.json and python MMM-BIO-024-TEST.py. Separate same-author mathematical check, external expert review pending. Sources consulted 2026-12-29; no scientific novelty assertion.
