# Technical duplication changes a naive permutation reference without adding independent units

**SHS release MMM-BIO-007 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**Research research note, synthetic molecular-measurement reproducibility note, version 0.1.1.**

## Abstract
Six anonymous unit values, each duplicated exactly as a technical observation, generate 20 possible balanced unit-label assignments but 924 possible balanced row-label assignments. The latter is invalid when the labels belong to units, not rows. All 20 assignments yield smaller two-sided tail probabilities under the invalid reference; four of 20 meet a nominal 0.05 cutoff only under that reference, compared with none under unit-label randomization. This exact counterexample concerns measurement methodology, not biological, clinical or intervention effects.

## Background and question
Lazic and colleagues (2018, 2020) explain the distinction between genuine independent replication and multiple observations of the same underlying unit. The present formal model isolates an extreme limiting case of exact duplication to compare exchangeability assumptions at fixed unit values. It is distinct from estimating shared measurement offsets or batch effects: the comparison changes only the set of allowed label permutations.

## Methods
Fix six anonymous values 0,1,2,3,4,5, each representing a stipulated independent abstract unit. Each has two identical rows. Exactly three units are assigned label A, others B; all 20 assignments are equally weighted in the sharp-null mathematical experiment. No random assignment of humans or biological material occurs. Use the absolute difference in group sums, monotone equivalent to absolute difference in means at equal group sizes. The valid reference is all 20 allocations of unit labels, preserving paired rows; the invalid counterfactual independently allocates six of the twelve rows, yielding 924 labeled subsets (identical values are distinct rows). For each of 20 observed unit assignments, compute the inclusive two-sided tail fraction in both references, scaling the score by two for the duplicated rows. An independent count uses selected multiplicities 0,1,2 from each duplicate pair, weighting by binomial coefficients, rather than enumerating labeled row subsets.

## Results
| Valid unit tail fraction | Invalid row tail fraction | Number of assignments |
|---:|---:|---:|
|1/10|1/462|2|
|1/5|1/33|2|
|2/5|34/231|4|
|7/10|199/462|6|
|1|67/77|6|

All 20 naive fractions are smaller, four satisfy <=1/20 under the invalid reference, none under the valid unit reference. Under the stipulated uniform null assignment mechanism, these are conditional rejection proportions of 4/20 versus 0/20, not an estimated false-positive rate for actual laboratories. With only 20 complementary assignments the minimum valid two-sided fraction is 1/10. The example demonstrates the distinction even without noise.

## Interpretation, alternatives, assumptions and falsifiers
Technical repeated measurement may improve measurement precision if an appropriate error model justifies it, but cannot be treated as additional independent label assignments. Exact duplicates are deliberately extreme; nonidentical repeated measurements, unequal group sizes, interference, batch assignment, unknown exchangeability and hierarchical models require different references. A smaller invalid tail probability is not greater biological evidence. A mismatch between weighted multiplicity and row enumeration refutes the finite counts; if the actual label mechanism differs, the unit-level permutation reference must itself be reconsidered. Possible digital use: record unit/observation grouping and verify legal permutation sets before reporting exploratory statistics on permitted synthetic data. No individualized health advice, human or animal recruitment, wet-lab, clinical inference, organisms, intervention or actual biomarker data.

## Reproduction and sources
Python 3 standard library; companion CODE.py, TEST.py, RESULTS.json and TESTS.txt. Exactly three test groups and deterministic replay. Different mathematical oracle from same research run, not external expert review. No empirical datasets or equipment.

Lazic SE, Clarke-Williams CJ, Munafò MR. 2018. What exactly is N in cell culture and animal experiments? *PLOS Biology* 16:e2005282. https://doi.org/10.1371/journal.pbio.2005282. Lazic SE et al. 2020. A Bayesian predictive approach for dealing with pseudoreplication. *Scientific Reports* 10:2366. https://www.nature.com/articles/s41598-020-59384-7. Public abstract and explanatory excerpt inspected 2026-12-27. The enumeration illustrates established statistical principles rather than claiming a new biological discovery.
