# Local sufficiency is not transfer sufficiency: exhaustive boundary changes in three-bit truth tables

**Proposed SHS release MMM-MAIN-146 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM — formal methods note, 2026-12-30. Candidate MMM-MAIN-146. Noncommercial; internally reviewed by SHS.

## Abstract and background
A summary that suffices on one restricted family need not suffice on another; even sufficiency on both does not establish an invariant predictor. Ben-David, Blitzer, Crammer, Kulesza, Pereira and Vaughan, A theory of learning from different domains, Machine Learning 79 (2010), 151–175, https://doi.org/10.1007/s10994-009-5152-4, address source/target distribution differences. Our example is not their theorem, a domain adaptation algorithm or empirical replication. It separates two exact scope conditions.

## Methods and results
Let (x,y,z) range over {0,1}³, with z=0 the source and z=1 the target. Use summary x. For all 256 Boolean truth tables f, test f(x,0,0)=f(x,1,0) for both x. When true the source defines a unique p(x). Test target sufficiency, equality of p(x) to all four target points, and error count under uniform target weighting. Source and target distributions of x coincide. Equal truth-table weights are enumeration convention, not empirical probabilities.
Four source maps each admit sixteen target tables (64). Four of sixteen target tables per source map are constant on x-fibres, giving 16/64 target-sufficient; only one per source agrees at all target points, giving 4/64 stable. Twelve additional tables permit a changed predictor even though the summary remains sufficient, and 48 fail target sufficiency. Error counts 0,1,2,3,4 have frequencies 4,16,24,16,4, since each erroneous target subset determines one target table per source map. Independent enumeration of source maps and target maps verifies counts.

## Interpretation and limits
Predictive invariance is stronger than sufficiency on both scopes. Equal summary distributions alone do not identify a target mapping. If f is invariant in z, transfer holds; otherwise measurement or additional restrictions may restore it. A different objective might tolerate calibrated nonzero error. The fixture does not estimate drift or prescribe decisions. Falsifier: erroneous table count or independent map disagreement. Offline evidence review can document source and target families, target definition, summary and independently tested invariance before transferring conclusions. No deployment, permission or scientific novelty claim. 
## Reproducibility
Python 3 standard library, exact CODE.py, TEST.py, RESULTS.json and TESTS.txt.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Ben-David et al. (2010), A theory of learning from different domains: source/target transfer context, not a derivation of the theorem.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-146-CODE.py` and `python3 MMM-MAIN-146-TEST.py`. Companion artifacts: [MMM-MAIN-146-CODE.py](MMM-MAIN-146-CODE.py), [MMM-MAIN-146-TEST.py](MMM-MAIN-146-TEST.py), [MMM-MAIN-146-RESULTS.json](MMM-MAIN-146-RESULTS.json), [MMM-MAIN-146-TESTS.txt](MMM-MAIN-146-TESTS.txt).
