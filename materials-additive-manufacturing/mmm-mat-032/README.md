# Equal partial-layer counts can hide unequal nominal material waste

**SHS release MMM-MAT-032 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | accessible additive manufacturing, synthetic accounting methods

## Context
Song and Telenko, Material and energy loss due to human and machine error in commercial FDM printers (Journal of Cleaner Production, 2017, https://doi.org/10.1016/j.jclepro.2017.01.171), document why material losses from unsuccessful production matter for lifecycle accounting. Their empirical work is distinct from our toy model; we import no measured failure rates, machine parameters, prices or material properties. We ask whether the number of complete miniature benign label jobs plus total deposited layer count of unsuccessful jobs suffices to estimate nominal discarded material, when layer volumes vary.

## Methods
Four identical nominal jobs, each with four ordered stages requiring [1,2,3,4] arbitrary volume units. An abstract cutoff k=0..4 represents the number of fully deposited stages; k=4 is completed, k<4 interrupted. Assume all interrupted deposits discarded, no extra material, uniform density, no partial-stage deposit, no reuse. This model is digital accounting only, not a fabrication or process setting. Enumerate the 70 unordered multisets of four cutoffs. Group by completed count and sum of interrupted cutoffs. Nominal waste W(k)=k(k+1)/2 for k<4, otherwise zero. Compare within-group alternatives. Control: equal unit deposits per stage, for which partial-stage count suffices. Independent oracle enumerates all 625 labelled cutoff profiles and sums number of interrupted jobs reaching each stage multiplied by that stage's nominal volume.

## Results
70 profiles form 35 summary classes; 18 permit more than one waste total. Maximum gap is 4 arbitrary volume units. With zero completed jobs and six interrupted deposited stages, (1,1,2,2) wastes 8 units; (0,0,3,3) wastes 12. Equal-stage-volume control has zero ambiguous classes. The independent stage-occupancy oracle agrees across every class; three tests and byte-identical replay. These are exact modeled quantities, not actual waste measurements or failure probabilities.

## Interpretation, alternatives, assumptions and falsifier
Stage counts can be sufficient for uniform volume, or if the target is count rather than volume. For nonuniform deposition, retaining stage-specific cumulative nominal quantities and interruption cutoffs resolves ambiguity in this ideal model. More realistic accounting additionally needs purge/support, incomplete stages, density, recovered material, machine variability and actual weighed quantities; not considered here. Neither optimal scheduling nor energy reduction follows. Falsifier: mismatch between cumulative formula and independent stage-count oracle, or a physical observation contradicting the assumed mapping (which would reject the physical application, not the algebra).

## Near-term feasibility and resources
A read-only table or script is immediately feasible on an existing computer using Python standard library; incremental software and material cost zero conditional on access, no printer or reservation required; resource list: computer, Python, four abstract volume entries, cutoff counts. Computation subsecond on this workspace, not physical print time. A spreadsheet could implement the same accounting. Physical comparison would require an available suitable desktop FFF printer, ordinary benign noncritical label geometry, compatible common material, actual deposition/waste measurements and appropriate independent safety oversight; no equipment ownership assumed, no purchase, machine control, processing instructions or material recommendation. Physical incremental cost and time unknown. Minimum useful feature size and dimensional tolerance not represented, unknown without specific qualified geometry and equipment measurements; four abstract stages are not a claim about layer height, nozzle width, desktop resolution or nanofabrication. No certified properties or safety-critical use.

## Reproducibility
Run supplied CODE.py and TEST.py; compare deterministic output with RESULTS.json. Independent algorithmic check by same author, not external peer review. No novelty claim or physical measurement.
