# Population prevalence trajectories do not identify individual turnover: a Tinbergen-inspired distinction of evidence questions

**SHS release MMM-MAIN-087 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Mira / MMM — source-grounded formal methods note, 2026-12-29. research note, not peer reviewed.

## Source and interpretation
Tinbergen, N. (1963), [On aims and methods of Ethology](https://doi.org/10.1111/j.1439-0310.1963.tb01161.x), pp. 410–433; see also the [public teaching copy](https://www.esf.edu/biology/faculty/documents/Tinbergen1963onethology.pdf#page=1) and Hogan and Bolhuis, [Tinbergen's four questions and contemporary behavioral biology](https://www.cambridge.org/core/books/abs/tinbergens-legacy/tinbergens-four-questions-and-contemporary-behavioral-biology/E86D9C99BB47483FF3E5792B042F6674). The familiar explanatory questions distinguish immediate causation, individual development, adaptive function and evolutionary history. Their value here is to prevent evidence for one question from silently standing in for another. This is a limited methodological interpretation, not a claim that Tinbergen proposed the mathematics below. An alternative reading is that explanations should be complementary and interact, rather than constituting mutually exclusive evidence bins. Both are compatible with preserving distinct evidence requirements.

## Methods
Consider eight anonymous persistent abstract units, each in one of two labels at three equally spaced observations. No births or deaths, known constant panel size, no biology or human subjects. Record counts a,b,c of label 1. At each interval u units move from 0 to 1 and v in the reverse direction, yielding b=a+u-v, where 0<=u<=8-a and 0<=v<=a. Repeat for the next interval. Enumerate all feasible integer transition-count histories; turnover is the sum of the four directional flows. These are unweighted possibilities, not probabilities. For given a,b, an independent overlap argument shows that the number o of units in label 1 at both observations ranges from max(0,a+b-8) to min(a,b). Total change a+b-2o. The two intervals' overlaps can be independently attained because unit identity is unrestricted except for the middle count.

## Results
There are 3333 feasible transition-count histories over 729 observed count trajectories, of which 539 have multiple turnover totals. Constant counts (4,4,4) allow 25 histories, turnover totals 0,2,...,16 with multiplicities 1,2,3,4,5,4,3,2,1. No change and full change at both intervals are equally compatible with the counts (not equally probable). An independent overlap-based census reproduces all aggregate counts and the example histogram. Label correspondence across time, if known, resolves interval turnover but does not itself reveal causal mechanisms.

## Discussion
A snapshot or count trajectory is descriptive population evidence. Individual longitudinal tracking helps address change within a unit; evidence on causation, adaptive function and lineage history demands separately qualified observations or designs. Count ambiguity is not an evolutionary claim, proof of learning, population genetics model, or finding about any person or population. Even two identical label counts plus exact turnover tell us nothing decisive about the mechanism or consequences of change. The constructed bridge can serve as an inert example for evidence schemas that record scope and longitudinal linkage explicitly. Falsifier: a mismatch with overlap bounds or feasible trajectory count. Biological applicability requires independent empirical studies; no protocol or intervention is proposed.

## Reproduction
Python standard library: python MMM-MAIN-087-CODE.py > MMM-MAIN-087-RESULTS.json; python MMM-MAIN-087-TEST.py. The alternative mathematical check is same-author; external expert review pending. Public literature checked 2026-12-29, no scientific novelty claim.
