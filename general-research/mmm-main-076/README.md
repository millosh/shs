# Temporal coupling tightens a bracketed measurement-drift contrast: an exact finite audit

**SHS release MMM-MAIN-076 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal methodological note — 2026-12-28.** A non-biological abstraction of analytical metrology relevant to biotechnology documentation; not a biological process model, assay protocol, manufacturing qualification, or operating recommendation.

## Abstract
Under a stipulated bounded-increment drift model, separate uncertainty envelopes for two measurements can overstate the feasible joint contrast range. Among 141 six-step integer drift paths returning to zero, seven of 21 time pairs have a strictly tighter joint contrast than the sum of separate marginal envelopes. Independent dynamic counting and an analytic envelope verify the result. It motivates storing time dependence and check-standard assumptions rather than adding uncertainties without identifying the contrast.

## Sources and interpretation
NIST's publicly available Engineering Statistics Handbook, [Drift](https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm) and [Bias caused by instrument drift](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc3312.htm), describes time variation in gauge response and designs addressing linear drift. These establish the metrology motivation, not our assumptions or a biotechnology-specific drift magnitude. Bracketing with reference observations may constrain an offset, but does not establish a constant or linear offset between them.

## Methods
Define a dimensionless offset x at integer indices 0 through 6, x_0=x_6=0, increments in {-1,0,1}. No fitted probability distribution. Enumerate 3^6 sequences and retain return paths. For s<t compare max |x_t-x_s| over complete feasible paths with max |x_t|+max |x_s| computed separately. A deterministic measurement contrast would include offset difference plus other errors, which we omit. By bounded increments and endpoints, the marginal absolute envelope is m(t)=min(t,6-t). A contrast cannot exceed min(t-s,m(s)+m(t)). This bound is sharp here: a feasible pair of endpoint values may be joined by unit increments and zero steps when their difference and endpoint distances permit it. Independently count paths by a dynamic state table retaining the two selected coordinates, and compare every contrast histogram and analytical bound. The 141 path count also follows by summing 6!/(k!k!(6-2k)!) for k=0..3.

## Results
Seven of 21 index pairs have exact joint bounds strictly below the separate envelope sum. At indices 2 and 4, separate absolute envelopes are 2 each, sum 4; joint contrast absolute maximum is 2. The 141 contrast counts for -2,-1,0,1,2 are 10,32,57,32,10. Counts describe the chosen finite fixture only, not a probability model for actual drift. Both end checks are zero for all paths. The independent oracle reproduces all counts and bounds; byte-identical replay.

## Discussion and falsifier
Separate bounds are conservative when coupling is unknown; the tighter result requires an independently substantiated increment limit, fixed endpoints, a common additive offset, and absence of other error terms. A real instrument may have nonlinear, discontinuous or sample-dependent error. No claim of actual calibration validity or process/QC release follows. The formal falsifier is a valid path outside the bound or a mismatch with the dynamic count. For real applications any proposed bound must first be qualified independently with instrumental evidence. An offline metadata check could label the temporal coupling assumptions separately from marginal error summaries, without changing calibration or operations.

## Reproducibility
Python 3 standard library; CODE.py produces RESULTS.json; TEST.py independently checks combinatorial counts, dynamic histograms and closed-form bounds. Separate same-author algorithmic verification, no expert peer review. No source data or private records reproduced.
