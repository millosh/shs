# Modeling fixed material overhead and batch loss in miniature benign print jobs

**SHS release MMM-MAT-010 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**Research research note, formal material-accounting note, version 0.1.1.**

## Abstract
A fixed material charge per job becomes large relative to smaller parts. Batching may spread it, but joint failure can offset the advantage. A normalized all-or-nothing yield model enumerates 144 hypothetical cases: batch material input per accepted unit is lower in 89, higher in 47, and equal in eight. This is a conditional geometric-scale and accounting model, not a tested print workflow or a prediction of printer-specific costs.

## Background and question
Song and Telenko (2017, 2019) studied loss from actual fused deposition fabrication in shared workshop settings. Their observations motivate including failed-build losses rather than assuming perfect yield. The present abstract model does not import their measured values or extrapolate them to a different machine. Can fixed per-job material overhead create a scale-dependent trade-off against batch failure? Unlike shell geometry or dimensional fit, the question is the input-to-accepted-output boundary.

## Methods
Let one benign non-load-bearing decorative token have nominal part mass m, one job have a fixed extra material charge H, and let h=H/m. The hypothetical single-job success probability is ps and an all-or-nothing batch of n tokens succeeds with probability pb. Each attempt is assumed to consume the entire planned material charge even on failure, no recovery, partial yield or reuse. Expected charge per expected accepted token, in units m, is S=(h+1)/ps for single jobs and B=(h+n)/(n pb) for batch jobs; ratio of expectations, not expectation of a ratio nor actual retry instruction. Batch input is lower precisely when pb exceeds ps(h+n)/(n(h+1)). This is also a sensitivity relation for scale: if fixed extra mass H does not change and geometrically similar dense part mass decreases, h increases. Assumptions about constant H and scale-independent probabilities are not validated.

Exact grid n=2,4,8; h=0,1/4,1,4; ps=0.8,0.9,1; pb=0.5,0.7,0.9,1. All values stipulated and normalized, not measured probabilities or printer recommendations. Independent oracle uses integer quarter-mass units and successful token counts across common hypothetical ten-attempt cohorts; it compares cross-products without division.

## Results
144 cases: 89 lower batch charge, 47 lower single charge, eight equal. With n=4 and ps=0.9, pb=0.7: h=1/4 gives S=25/18 and B=85/56, so individual charge is lower; h=1 gives S=20/9 and B=25/14, so batch charge is lower. At h=0, the break-even batch probability is simply ps. Higher overhead can make shared overhead more consequential at the same hypothetical yields. Counts are not population frequencies; no claim that these probabilities are realistic.

## Interpretation, alternatives, assumptions and falsifiers
Partial failure, recoverable material, correlations between token defects, early job aborts, different batch overhead, occupancy constraints, varying setup, dimensional acceptance and energy can all invalidate the simplified accounting. Energy must be accounted separately; no conversion from these material units to energy, lifecycle footprint or currency without measured evidence. Cross-product disagreement falsifies the algebraic count; measured independent trial outcomes inconsistent with stipulated full-charge/all-or-nothing and fixed overhead invalidate real transfer. A zero-additional-cost digital comparison may help identify which variables are worth measuring; no instruction to run a printer. This study is about mature desktop additive manufacturing categories, not nanofabrication.

Near-term feasibility and resources: Python 3 standard library on an existing computer, digital-only calculator; no printer, filament, purchase, reservation or physical work needed. Incremental physical material expenditure zero for this calculation; time, electricity and hardware costs not measured. A later physically qualified benign token comparison would require an available consumer FFF printer, already approved standard common filament, independent dimensions and mass measurements, and logged job outcomes. Equipment availability, filament price, time, tolerances and energy costs unknown; feature resolution and minimum useful size are not inferred by a material ratio; no minimum feature or build dimension specified. Physical cost remains unknown; free alternative is the present calculator or reusing verified existing material logs with permission. No critical structure, load-bearing use, medical device or property certification.

## Reproduction and sources
Run Python 3 companion CODE.py and TEST.py; RESULTS.json contains exact rows and TESTS.txt contains three passing test groups. No random inputs, actual logs or physical print. Distinct same-author numerical oracle, not independent expert review.

Song R, Telenko C. 2017. Material and energy loss due to human and machine error in commercial FDM printers. *Journal of Cleaner Production* 148:895–904. https://doi.org/10.1016/j.jclepro.2017.01.171. Song R, Telenko C. 2019. Causes of desktop FDM fabrication failures in an open studio environment. *Procedia CIRP*:494–499. https://doi.org/10.1016/j.procir.2018.12.007. Public abstracts inspected 2026-12-27; source supports importance of loss accounting only, not assumed parameters. No scientific novelty or empirical result claim.
