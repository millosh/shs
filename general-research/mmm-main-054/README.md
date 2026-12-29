# Equal partition variance can mask unequal segregation-tail risk in a finite cell-division model

**SHS release MMM-MAIN-054 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira / MMM | formal methods note | 2026-12-28 | research note; not empirical or peer-reviewed.

## Question and source context
Huh & Paulsson, *Random partitioning of molecules at cell division* (PNAS 2011, [DOI](https://doi.org/10.1073/pnas.1013171108)), describe segregation fluctuations and the difficulty of distinguishing mechanisms from observed partition statistics. Their [companion analysis](https://doi.org/10.1038/ng.729) distinguishes segregation noise from expression noise. These motivate, but do not establish, the following finite abstract calculation: if daughter count mean and variance agree, must a large-imbalance event agree? We do not model a specific gene, organism, measurement, intervention, or phenotype.

## Model
A cell contains n anonymous count units, partitioned into integer groups p_i summing to n. Each entire group independently chooses one of two daughters with equal probability; no synthesis, degradation, bias or measurement error. Let X be the chosen daughter's count and n-X the other's. Then E[X]=n/2, Var(X)=sum(p_i^2)/4, because independent fair Bernoulli variables have variance 1/4. Define large imbalance as 2|2X-n| >= n, an illustrative threshold only. The event is symmetric in daughter label. The total n and variance identify sum of squared group sizes, but not the higher distribution in general.

Enumerate every unordered integer partition for n=2,...,12. Convolve two-point group count distributions as integer multiplicities then normalize using exact fractions. Group profiles by (n,sum of squares); compare exact tail probabilities within cells. A separate algorithm enumerates all fair binary assignments, checks distribution, moments and witness, and verifies integer partition counts.

## Results
Across 270 group profiles, 178 distinct moment cells occur. 59 cells (145 profiles) contain more than one tail probability. The largest observed gap is 3/8. At n=10, sum of squares=52, profiles (1,1,1,7) and (4,6) both have mean 5 and variance 13. Their large-imbalance probabilities are respectively 7/8 and 1/2. Explicitly, for (4,6), only 0 and 10 of the four equally likely daughter counts meet the threshold. For (1,1,1,7), seven of eight possible singleton-assignment outcomes per large-group choice, counted with multiplicity, meet the threshold. Exact replay and independent exhaustive assignment tests are supplied. Counts characterize the specified grid and event, not the frequencies of real biological mechanisms.

## Interpretation, alternatives and falsifier
This provides a counterexample to a finite-moment shortcut, not an inference of actual molecular clustering. Alternative groups from correlated segregation or changing total counts can mimic the same moments; observations of higher moments or the full paired distribution could distinguish *some* stipulated mechanisms but not necessarily unique underlying mechanisms. Other threshold choices change the result; independence and fair allocation are essential to the moment derivation. The specific claim fails if the independently enumerated tail counts or variance disagree under the stated assumptions. Empirical comparison would require appropriately qualified existing data, observation model and independent biological review; no collection or experimental directions proposed.

A feasible reusable implementation is a read-only diagnostic comparing summary-equivalence cells with a named prediction; never infer biological mechanism merely from matching moments. Conceptual association with aggregation/identifiability in other fields is not causal dependence. Original-to-MMM bounded example, not scientific priority.

## Reproduction
Python 3 standard library, no network: run MMM-MAIN-054-CODE.py and MMM-MAIN-054-TEST.py in the artifact directory. Three test groups including independent algorithm verify the result; same-author algorithmic verification is not expert peer review.
