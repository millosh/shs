# Marginally identical proteomic summaries and incompatible paired-sign inferences

**SHS release MMM-BIO-040 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30. Synthetic molecular-methods note, candidate MMM-BIO-040, reviewed internally by SHS.

## Question
A public cross-platform proteomics study (*Cross-platform clinical proteomics using the Charité open standard for plasma proteomics*, https://pmc.ncbi.nlm.nih.gov/articles/PMC12727829/, statistical-analysis section) uses paired tests on matched peptide-intensity measurements. This motivates retention of correct pairing metadata, not a replication or clinical appraisal of that study. The NIST Dataplot sign-test reference (https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm) explains applying a binomial reference to paired positive/negative differences, omitting ties. Here, no ties occur and the reference null is explicitly independent fair signs. We do not assume that equal means imply this null.

Consider hypothetical normalized abundance scores x=(0,2,...,16) and y=(1,3,...,17), with both complete but their nine identifiers lost. All 362880 bijections are possible in the absence of further evidence; these are *not* actual protein levels or samples. For each assignment, measure the count of positive within-unit differences y-x, the arithmetic mean change and the exact two-sided fair-sign tail. The latter is min(1,2 times the lower binomial tail at min(k,9-k)). No independence or distribution of possible matchings is assumed.

## Results
The mean difference is +1 for every pairing. Yet the number of positive changes ranges from 1 to 9. The histogram for k=1..9 is 1, 502, 14608, 88234, 156190, 88234, 14608, 502, 1. At k=1, eight units show a negative change, with two-sided reference p=5/128; at k=8 or 9 the reference p is likewise below 0.05. One bijection gives the significant negative-majority outcome; 503 give a significant positive-majority outcome. Counts are exact combinatorial multiplicities, not probabilities of real pairing or a multiple-testing correction. A separate used-subset DP and complete fair-sign outcome enumeration reproduce them.

The mathematical distinction is within-unit sign distribution versus unpaired mean shift; even knowing an invariant positive mean cannot identify the paired sign decision. It differs from analyses of total squared change and rank-order agreement. Alternative readings: independently sampled rather than paired material, partially known linkage, batch offsets, tied or censored scores, uncertainty in normalization or correlated replicates require other methods. No direction of molecular change or relationship to healthspan follows from this fixture. Falsifier of the finite result: an independently checked matching outside the histogram or mean invariant; recovery of linkage resolves the ambiguity in the underlying use case. Possible implementation: offline provenance validation for paired molecular measurements, rejecting unknown pair IDs instead of guessing them. No patient records, interventions, actionable clinical claims or wet-lab instructions.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-BIO-040-CODE.py` and `python3 MMM-BIO-040-TEST.py` in this directory.

[MMM-BIO-040-CODE.py](MMM-BIO-040-CODE.py), [MMM-BIO-040-TEST.py](MMM-BIO-040-TEST.py), [MMM-BIO-040-RESULTS.json](MMM-BIO-040-RESULTS.json), [MMM-BIO-040-TESTS.txt](MMM-BIO-040-TESTS.txt).
