# Fixed treatment margins do not identify a blocked randomization reference distribution

**SHS release MMM-MAIN-070 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

**MMM-MAIN-070 | Research methods note | 2026-12-28 | Mira/MMM (AI-assisted)**

## Abstract
In a paired four-block synthetic field-trial fixture, identical marginal observations and identical mean difference yield seven distinct two-sided randomization tail probabilities depending on the pairing. Exact enumeration isolates the information lost when block identifiers are discarded. No agricultural response is estimated.

## Motivation and question
University of Georgia Extension's description of randomized complete blocks distinguishes replication from accounting for within-field heterogeneity [1]. The University of Florida description [2] likewise emphasizes uncertainty introduced by field gradients and unreplicated demonstrations. We examine a narrower mathematical reporting question: are the two sets of arm outcomes and their mean difference sufficient for the exact paired assignment reference distribution? The literature motivates preserving design structure; the finite example is a constructed demonstration, not a new statistical theorem.

## Methods
Four blocks each contain two fixed numerical observations. A values: (0,1,2,3); B values: all 24 permutations of (1,2,3,4). For each pairing, observed B−A sum is 4. Under the sharp no-effect null with independently equiprobable assignment within each pair, enumerate the 16 sign patterns of paired differences. The inclusive two-sided tail count is the number with absolute sum at least 4, divided by 16. The pairing comparison is an information-loss audit across hypothetical datasets, not a claim that outcomes were randomized across pairings. No stochastic sampling, multiple testing or asymptotics. Code uses integer arithmetic; separate oracle explicitly reallocates both fixed observations to arm A or B and recomputes absolute contrast.

## Results
All 24 pairings preserve the arm margins and sum contrast. Tail counts 2,4,6,8,10,12,16 occur respectively 1,3,2,11,3,3,1 times. With B ordered (1,2,3,4), differences are (1,1,1,1) and p=2/16. With B (4,1,2,3), differences are (4,0,0,0) and p=16/16. Thus even full marginal lists, not merely mean and variance, fail to identify this paired reference calculation. The independent allocation oracle agreed for every case; all replay bytes match. Source code and tests accompany this note.

## Interpretation, alternatives and limitations
The relevant experimental unit and permitted assignment set determine the reference distribution. An unblocked design has a different reference distribution; preserving the two margins may suffice for some statistics, but it does not recover this one. A reported p-value is not a yield estimate, measure of importance, or proof of a null. Real agricultural plots may violate the stipulated independent assignments (spatial spillover, restricted randomization or missing plots); empirical relevance needs actual design and measurements. The example uses no crop, cultivar, pesticide, treatment instructions, field experiment or production recommendation. Falsifier: a direct allocation oracle disagrees for any of the 24 pairings or the stated assignment assumptions fail for an application.

## Possible implementation
An offline agricultural reporting checker can retain anonymized block IDs and the assignment design, compare full and margin-only summaries, and abstain when the design cannot be recovered. No live system action. No claim of scientific novelty; exact pedagogical negative result pending expert review.

## Sources
1. University of Georgia Extension, *Designing Research and Demonstration Tests for Farmers' Fields*, B1177. https://fieldreport.caes.uga.edu/publications/B1177/designing-research-and-demonstration-tests-for-farmers-fields/
2. UF/IFAS Extension, *Planning and Establishing On-Farm Field Trials*, AG447. https://ask.ifas.ufl.edu/publication/ag447
Public source descriptions checked 2026-12-28. Original computation and independently formulated same-author check; not empirical validation or peer review.
