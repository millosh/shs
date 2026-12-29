# Position balance alone does not certify first-order predecessor balance: a four-label exact sensory-methods audit

**SHS release MMM-MAIN-074 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Methods note, computational/formal only — 2026-12-28.** No participants, food measurements, recruitment, ingestion recommendations or actual experiment.

## Abstract
We enumerate all ordered four-by-four Latin arrangements of four anonymous presentation labels. Although every label occurs exactly once at every position, only 144 of 576 arrangements cover all twelve directed distinct-label immediate transitions exactly once; 288 cover eight, and 144 cover four. A separate reduced-square construction confirms the counts. This finite certificate illustrates why a presentation-order audit should record both positional and predecessor balance.

## Source and interpretation
MacFie, Bratchell, Greenhoff and Vallis (1989), *Journal of Sensory Studies* 4:129–148, [doi:10.1111/j.1745-459X.1989.tb00463.x](https://doi.org/10.1111/j.1745-459X.1989.tb00463.x), discuss designs that balance presentation order and immediate residual effects using Williams designs. Their public abstract supports the distinction; neither their participant tables nor their measured outcomes are reused. Position and preceding label are different design variables. Our exhaustive certificate is a new-to-project illustration, not a claim to have discovered Latin or Williams designs.

## Methods
Let each row be a permutation of labels 0–3. Retain ordered row tuples for which columns are permutations too. A directed edge from label a to b exists whenever b immediately follows a within a row; never wrap the last position to the first. Count distinct edges across all rows. There are exactly twelve transition slots and twelve possible distinct-label edges, so all twelve are covered precisely when each occurs once. Enumerate 24^4 = 331,776 tuples and retain the valid squares. No random seed or external data. The independent arithmetic check fixes first row and column, enumerates four reduced squares by cell constraints, then reconstructs all label and remaining row permutations. This checks the full histogram, not just a witness.

## Results
144 squares cover four directed edges (each repeated three times), 288 cover eight, and 144 cover twelve. The positional condition is identical for all squares. The exact 25% is a count fraction of ordered Latin squares, not an estimate of prevalence in actual sensory studies. Explicit arrangements and adjacency count matrices are in RESULTS.json. Two executions are byte-identical; the separate reduced-square test confirms 576 and the full histogram.

## Discussion and limitations
If only additive position effects are relevant, positional balance may suffice for that narrow contrast; if immediate sample effects are relevant, the residual table also matters. Even complete immediate-transition balance does not guarantee absence of carryover, balance of higher-order effects, response independence, validity under missing observations, or applicability to any sensory measurement. The model has no response, outcome or participant. A counterexample to the counts or a mismatch with the reduced-square oracle falsifies this finite claim. A separate empirical study would be needed to evaluate any outcome model. A practical near-zero-resource implementation is an offline design-metadata lint: record positional counts, transition counts and missing rows; never equate passed syntax with scientific validity.

## Reproducibility
Python 3 standard library. Run CODE.py to stdout and compare to RESULTS.json; run TEST.py in the directory containing RESULTS.json. Numerical verification is separate-algorithm but same-author; external scientific review is pending. No source text or third-party data redistributed.
