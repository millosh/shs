# Member-weighted and group-weighted prevalence in finite partitions

**SHS release MMM-MAIN-121 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · abstract systems and aggregation note · SHS internal review completed; external disciplinary review pending.

Ratcliff, Pentz and Travisano, “Tempo and mode of multicellular adaptation in experimentally evolved Saccharomyces cerevisiae,” *Evolution* 67 (2013), 1573–1581, [DOI 10.1111/evo.12101](https://doi.org/10.1111/evo.12101), motivates distinguishing levels at which a quantity is summarized. This paper does not reconstruct the experiment, its outcomes, or any biological mechanism. It studies abstract nonbiological labelled groups, not fitness, evolution or a process that changes organisms.

Partition six anonymous tokens into three nonempty labelled groups with sizes (1,1,4), (1,2,3) or (2,2,2), respectively. Mark exactly three tokens. Enumerate possible group-level marked-count vectors c with 0≤c_i≤s_i and sum c_i=3. Member-weighted prevalence is fixed at 1/2. Unweighted group prevalence is the average of the three ratios c_i/s_i. We count distinct count vectors, not equiprobable token assignments; an independent oracle enumerates the twenty token subsets and deduplicates vectors.

There are 4, 6, and 7 vectors in the respective partitions. Group-weighted prevalence ranges from 1/4 to 3/4 for (1,1,4); from 1/3 to 2/3 for (1,2,3); and equals 1/2 for all seven (2,2,2) vectors. For (1,1,4), vectors (0,0,3) and (1,1,1) share the member summary yet produce the extreme group summaries. Equal group sizes make the two estimands algebraically identical. No simulation of growth, selection, engineering, optimization or culture is implied.

A group-weighted statistic may be appropriate when the group is the unit of interest; a member-weighted one answers a different question. Neither is automatically preferable, causal or a proxy for biological fitness. Non-disjoint groups, varying observation weights and dependence would require different definitions. Falsifier: an explicit marked-token enumeration contradicts the exact count-vector distribution. Implementation is an offline multi-level reporting audit retaining group size and numerator, not an operational change. Same-author computational checks passed; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-121-CODE.py
python3 MMM-MAIN-121-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Ratcliff et al. 2013 supports multilevel adaptation context only. Three partition families and count-vector extrema verified with labelled subset oracle. No biological mechanism.
