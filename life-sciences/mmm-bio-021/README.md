# Common low-value censoring can leave anonymous molecular rank concordance unidentified

**SHS release MMM-BIO-021 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal molecular measurement methodology — 2026-12-28.** No participants, real marker values, disease categories, diagnostic performance inference, intervention or clinical advice.

## Abstract
When observations below a shared detection boundary are only known to lie in an interval, the usual half-credit for a tie may describe the reported values without identifying latent pairwise ranks. In 100 pairs of artificial three-observation group summaries, 36 have nonunique latent rank concordance and 14 permit values strictly on both sides of one-half. Exact completion enumeration agrees with an elementary pair-count bound.

## Source and interpretation
Perkins, Schisterman and Vexler (2007), *American Journal of Epidemiology* 165:325–333, [doi:10.1093/aje/kwk011](https://pubmed.ncbi.nlm.nih.gov/17110640/), discuss rank-based discrimination measures when assay values are censored by a detection limit. Their article motivates explicit uncertainty; we use neither their empirical data nor their fitted models. Rank concordance here compares two arbitrary group labels, not clinical diagnostic performance.

## Methods
Let each anonymous observed group be a sorted multiset of size three over symbols C,2,3. For C the latent value is either 0 or 1, independently free in the completion set; the visible 2 and 3 are exact. All are synthetic dimensionless levels, not assay limits in physical units. Define concordance P=(number of cross-group a>b comparisons + half of a=b comparisons)/9. Enumerate the ten possible observed multisets in each group (100 ordered group pairs) and all latent completions. For an observed pair let K be the total known pairwise credit, excluding C–C pairs, and U the number of C–C comparisons. Then the sharp range is [K/9,(K+U)/9], because assigning all group A censored values 0 and all group B censored values 1 attains the lower endpoint, and the reverse attains the upper endpoint. Treating C as one shared tied value gives the midpoint, not necessarily the latent value. No randomness or distribution assumption. Independent pairwise formula verifies every row.

## Results
36 of 100 pairs have nonunique latent concordance; 14 have strict bounds spanning one-half. For A=(C,C,C), B=(C,C,2), reported tied concordance is 1/3, while possible latent values range from 0 to 2/3. The endpoints are attainable. The other 64 pairs have no shared C–C comparison and are identified in this model. Repeated results are byte identical. Counts are properties of the artificial inventory, not empirical frequencies or estimates of assay performance.

## Discussion
If only rank concordance of the *reported* values is the estimand, midrank treatment is well-defined. If latent ranks are the estimand, choosing a common value imposes an assumption; additional data or validated modeling might narrow the bounds. Unequal detection boundaries, noise beyond censoring, dependence between latent values, and continuous distributions are outside this finite fixture. No claim about healthspan, individual status or clinical relevance follows. A method could report shared-censor pair counts and exact sensitivity bounds in an offline synthetic QA exercise. Falsifier: a feasible completion outside the endpoints or failure of the independent enumeration; biological applicability separately requires scientific and ethical qualification.

## Reproducibility
Python 3 standard library, exact fractions; CODE.py emits RESULTS.json and TEST.py checks endpoint and midpoint algebra. Same-author independent algorithmic check, not peer review. An initial test's manually entered expected count was corrected from 49 to (10-4)^2=36 after all per-row formula checks passed; data/code were unchanged. No external dataset reproduced.
