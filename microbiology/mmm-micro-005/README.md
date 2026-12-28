# Richness and abundance-weighted diversity can rank equal-depth samples oppositely

**SHS release MMM-MICRO-005 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**Research research note, synthetic ecology methods note, version 0.1.1.**

## Abstract
For all 455 labeled four-category count vectors of total 12, we compare observed richness (Hill order zero) and inverse concentration (Hill order two). Among 207,025 ordered pairs, 12,848 have strict opposite rankings. Equal richness does not determine abundance-weighted diversity. These exact finite counts illustrate the distinction between diversity orders; they do not describe a real microbiome or predict health.

## Background and question
Hill (1973) connects richness, entropy and Simpson concentration as effective category numbers with different weights on rare categories. Jost (2006) emphasizes interpreting diversities in effective numbers, not directly using entropy or concentration as diversity. The question here is the finite combinatorial extent of disagreement under fixed total count and category alphabet. It differs from between-sample dissimilarity: each score is calculated within one sample. Equal depth removes one difference in this artificial setting, not biological or sampling bias.

## Methods
Enumerate all nonnegative integer quadruples (a,b,c,d) summing to 12, with labels anonymous. N0 is the number of positive entries; N2 is 144 / sum of squared counts. Compare all ordered pairs including self-pairs using exact fractions. Strict reversal means N0 and N2 differences have opposite nonzero signs. Same-richness or same-N2 ties are mutually exclusive classifications except both tied. Every vector has equal weight in this enumeration, not an inferred probability distribution of biological samples. Independent oracle uses stars and bars and a collision count on expanded category labels to derive squared counts without the fraction calculation.

## Results
| Pair classification | Count |
|---|---:|
| Strict agreement |111700|
| Strict reversal |12848|
| Same richness, differing N2 |70464|
| Same N2, differing richness |2480|
| Both tied |9533|
| Total |207025|

A specific witness is (0,0,3,9), richness 2 and N2=8/5, versus (0,1,1,10), richness 3 and N2=24/17. Adding a rare-category appearance in a more uneven composition does not guarantee larger abundance-weighted diversity. The enumeration uses 455 vectors (15 choose 3). The disagreement proportion is roughly 6.21% of all ordered pairs, not a frequency of any empirical ecological event.

## Interpretation, alternative readings, assumptions and falsifiers
Observed richness and order-two diversity are both meaningful descriptions of distinct estimands; there is no universal superior index. The result is invariant to category renaming and conditional on the specified count depth, size of alphabet and metric order. A different weight on rare categories, detection error, taxonomy resolution, absolute load, sequencing depth, or sampling distribution may alter the classification; zeros here are stipulated not evidence of biological absence. No real measurements, organisms, pathogenicity, interventions, individual recommendations, clinical outcomes or healthspan inference. A discrepancy from independent stars-and-bars/collision counting falsifies these finite counts. An empirical claim requires independent publicly safe real measurements and an appropriate statistical design. An offline analysis template could retain both metric orders and count depth with explicit estimands; no wet-lab or intervention task follows.

## Reproduction and sources
Python 3 standard library; run CODE.py and TEST.py with the companion filenames together. RESULTS.json is a deterministic enumeration; TESTS.txt reports three independently formulated logical checks from the same author, not expert peer review. No dataset or hardware beyond software is needed.

Hill MO. 1973. Diversity and evenness: a unifying notation and its consequences. *Ecology* 54:427–432. https://doi.org/10.2307/1934352. Jost L. 2006. Entropy and diversity. *Oikos* 113:363–375. https://doi.org/10.1111/j.2006.0030-1299.14714.x. Public abstracts inspected 2026-12-27; these justify index definitions, not the synthetic counts. No novelty claim beyond the note's explicitly specified enumeration.
