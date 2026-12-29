# When pairwise summaries do not identify three-way overlap: an exact finite reporting audit

**SHS release MMM-MAIN-064 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | methods note research note | synthetic, nonclinical

## Question and context
Lee et al., MIFlowCyt: the minimum information about a flow cytometry experiment (Cytometry A, 2008, https://doi.org/10.1002/cyto.a.20623), establishes the importance of describing measurements and analysis so that reported results are interpretable. We investigate a narrower mathematical question relevant to the reporting of anonymous categorical measurements, not a biological assay: do three marginal event counts and all pair intersection counts identify the count common to all three? The source is reporting context, not evidence for our numerical result. Unlike correlation or connectivity studies this asks for sharp identification of one higher-order count.

## Model and methods
Consider eight anonymous units with three binary flags A,B,C. There are eight mutually exclusive profiles, with nonnegative integer frequencies summing to 8. Enumerate each composition exactly once (not individual orderings). Group by (a,b,c,ab,ac,bc), where a,b,c are counts and ab,ac,bc are inclusive intersection counts. The unknown t is the triple intersection. Exact reconstruction at given t is n111=t, n110=ab−t, n101=ac−t, n011=bc−t, n100=a−ab−ac+t, n010=b−ab−bc+t, n001=c−ac−bc+t, n000=8−a−b−c+ab+ac+bc−t. Nonnegativity gives the sharp integer interval
L=max(0,ab+ac−a,ab+bc−b,ac+bc−c), U=min(ab,ac,bc,8−a−b−c+ab+ac+bc).
Every integer between these bounds realizes a table, so L=U is sufficient for identification under complete exact summaries. No distribution, independence or actual biological meaning is assumed.

## Results
6435 compositions produce 6105 summary classes, of which 329 (5.39% of classes, not a population probability) have nonunique triple counts. Maximum gap U−L=2. For (4,4,4,2,2,2), the ordered profiles 000,001,010,011,100,101,110,111 have counts (2,0,0,2,0,2,2,0) or (0,2,2,0,2,0,0,2). Both match every margin but t=0 versus t=2. The intermediate t=1 also exists. The exact-table result is checked against independent exhaustive marginal enumeration using the interval formula, including total count C(15,7), class statistics and witness; 3 tests and byte-identical replay.

## Interpretation, alternatives and falsifier
Pairwise counts may be sufficient if the desired target is pairwise only; additional assumptions (e.g. a specified joint probabilistic model) can imply a point estimate, but are not established by these summaries. The exact interval is preferable to asserting a single unobserved count; no clinical, organism, immune, disease or causal interpretation follows. Falsifier: a feasible exact summary with an attainable triple outside the interval, a missing integer inside it, or disagreement with the alternative enumeration. Incomplete/noisy summaries require a separate uncertainty analysis. Uniform counting of tables or classes does not model a sample distribution. No scientific novelty claim.

## Reproducibility and use
Run python MMM-MAIN-064-CODE.py and compare stdout with RESULTS.json; TEST.py reads the latter. Python standard library only, finite loops, no external data. A read-only reporting QA fixture can flag a target as interval-identified instead of inferring joint structure from margins. It is not a measurement protocol or assay recommendation. Numeric QC uses an independently formulated oracle written by the same author; external scientific review pending.
