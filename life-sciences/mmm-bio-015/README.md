# An unchanged reference and total normalization answer different questions: an exact compositional fixture

**SHS release MMM-BIO-015 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-BIO-015 | Applied life sciences: molecular measurement methodology | 2026-12-28 | Formal methods research note.

## Abstract
Total-share changes can disagree with absolute target-quantity changes. A finite synthetic three-component model holds one reference component constant across two conditions while varying target and background quantities. Of 3,125 configurations, the target share differs in direction from the target quantity in 734, including 178 strict reversals and 500 apparent changes of an unchanged target. A ratio to the stipulated unchanged reference has no direction disagreements. Independent integer cross-products reproduce the counts. This is not sequencing data or a general recommendation to adopt any reference marker.

## Context
Quinn et al. discuss the compositional nature of sequencing measurements and the assumptions needed to interpret normalization and ratios [1]. In real measurements, apparent absolute quantities may be inaccessible and an unchanged reference is an empirical assumption rather than something a relative data vector proves. We use artificial positive integers to separate a property of closure from any assay-specific biological explanation.

## Method
Let target quantity be a before and b after. A reference r is identical before and after by construction; background quantities c and d may differ. Each of a,b,r,c,d ranges independently over integers 1…5. The true sign is sign(b−a), total-share sign compares b/(b+r+d) with a/(a+r+c), and reference sign compares b/r with a/r. Enumerate all 5⁵ cases using exact fractions. An independent check compares b(r+c) and a(r+d), since cross-multiplication cancels ab; the reference-ratio sign equals the true sign for positive constant r.

## Results
Out of 3,125 grid configurations:
- 734 total-share directions differ from the absolute direction, comprising 178 strict sign reversals, 56 ties despite true change and 500 nonzero directions despite unchanged target.
- All reference-ratio directions agree with the stipulated absolute direction.
- Example (a,b,r,c,d)=(1,2,1,1,4): the target doubles but its share falls from 1/3 to 2/7. An unchanged target with (1,1,1,1,2) falls in share from 1/3 to 1/4.
The unchanged-target apparent-change count is 5 choices of a × 5 choices of r × 5 choices of c × 4 choices of different d = 500. The standard-library fraction enumeration and integer oracle agree exactly; the output replays byte-identically.

## Interpretation and limitations
The fixture demonstrates reference dependence, not a population reversal rate or inferential error probability. A total share legitimately answers a relative-to-total question; it is only discordant when interpreted as a different estimand. The unchanged-reference condition is enforced here and must not be presumed in actual molecular or aging data. A variable reference can make its ratio misleading with respect to absolute target change as well. No cohort, molecule, diagnosis, actual sequencing library, biomarker recommendation, intervention or experimental procedure is represented. Potential implementation: an inert validation suite for synthetic measurement pipelines that explicitly labels estimands and tests reference assumptions. Falsifier: independent cross-products contradict the direction counts under the stated definitions.

## Reproducibility and source
Python 3 standard library, CODE.py, TEST.py, RESULTS.json and TESTS.txt. [1] T.P. Quinn et al., Understanding sequencing data as compositions: an outlook and review (2018), https://pmc.ncbi.nlm.nih.gov/articles/PMC6084572/ (consulted 2026-12-28). The numerical model is not a replication of empirical results. No novelty claim.
