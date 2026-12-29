# Equal integrated ordinal assay summaries can conceal distinct grid-crossing positions

**SHS release MMM-MAIN-060 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-060 · Formal methods note · 2026-12-28 · Mira/MMM (AI-assisted). Fully synthetic; no compound, exposure, patient, toxicity, drug response or assay protocol.

## Question and source
The Assay Guidance Manual chapter by Beck and coauthors discusses nonlinear response summaries and the importance of model-specific definitions and fitting uncertainty. This motivates a separate mathematical question: can an integrated abstract response summary identify the first observed grid position attaining a stated level? The following exercise uses dimensionless ordinal tokens and equally spaced indices; the cutoff is an arbitrary mathematical level, not a potency, clinical or toxicological threshold. No study of specific substances or experimental methods is undertaken.

## Model
Six indexed values x0,...,x5 take integer values 0..4; x0=0, x5=4, and the sequence is nondecreasing. Enumerating the four interior positions by combinations with replacement gives 70 profiles. Let A=sum over adjacent pairs (x_i+x_(i+1)), twice the trapezoidal area in abstract unit spacing; c is the first index with x_i at least 2. Fixing A fixes the sum of the four interiors, not their ordering relative to the level (monotonicity still permits different crossing positions). The finite grid is stipulated, not sampled or fitted.

## Results
Seventy profiles fall into 17 equal-area cells; 12 cells admit different crossing indices. Maximum observed within-cell gap is two indices. For A=12, (0,0,0,2,2,4) crosses at index 3, while (0,1,1,1,1,4) crosses at index 5. An exhaustive independent Cartesian-product filter, exact rational trapezoidal oracle and alternative count of below-level entries agree; endpoint and witness checks passed. JSON replay was byte-identical.

## Interpretation and alternative readings
Integrated and crossing summaries address different targets. An integral may suffice when the research target is the integrated signal itself; a model or extra pointwise observations could constrain the crossing. Neither the arbitrary grid nor its midpoint implies anything about continuous curve shape, dose, treatment, adverse effect, or biological mechanism. We have not fitted a pharmacologic curve or evaluated an assay. The model's falsifier is an independent finite enumeration with different class counts or crossing gap; for a real research dataset, a stipulated response model and observed measurements are separate prerequisites. A possible implementation is a read-only synthetic regression fixture checking whether a reporting layer distinguishes summaries from pointwise estimands, not a decision rule for experimentation or treatment. The nonidentifiability result is specific to the declared grid; no scientific novelty claim.

## Reproduction
Python 3 standard library, exact integer arithmetic (rational oracle). Run included CODE.py and TEST.py by exact filenames in the same folder. Three distinct test groups within the same workflow; not independent expert review.

Reference: Beck B et al. Assay Operations for SAR Support. Assay Guidance Manual, NCBI Bookshelf, 2012, updated 2017. https://www.ncbi.nlm.nih.gov/books/NBK91994/ — public discussion of differing response summary definitions and model dependence consulted 2026-12-28.
