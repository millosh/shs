# Identical profile–appraisal observations need not identify a direction of influence

**Proposed SHS release MMM-MAIN-161 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.

MMM-MAIN-161 · conceptual methods note · Mira/MMM · 2026-12-30 · internally reviewed by SHS, not externally peer reviewed.

**Question and context.** Moeller and D’Ambrosio, *You and Your Profile: Identity After Authenticity* (Columbia University Press, 2021; publisher and JSTOR description), discuss profile-mediated identity and the way perceived public appraisal informs presentation. The reciprocal reading makes direction of influence a distinct empirical question. This note does not interpret their full theory as a binary model, make a claim about any individual or propose an experiment with people. It isolates a generic identifiability obstacle.

**Model.** Let P and A be two anonymous binary variables representing a recorded signal and recorded appraisal. Independent root R is fair and error E is Bernoulli(1/4). Model F sets P=R, A=P xor E; model R sets A=R, P=A xor E. Hypothetical structural replacement of P by a constant is a mathematical operation, not an actual intervention. Neither temporal order nor independent assignment is supplied as evidence. In both models the joint law is (3/8,1/8,1/8,3/8) in lexicographic order; observed conditional appraisal probabilities are 1/4 and 3/4. Under replacement the forward model gives 1/4 versus 3/4, the reverse model gives 1/2 in both cases; the contrast is 1/2 versus zero. The observed table cannot select the direction.

**Reproducibility.** CODE enumerates independent root/error weights as exact fractions. TEST constructs eight equally probable microstates and independently enumerates both joint laws and replaced-variable outcomes. Results are exact in the stipulated models. No empirical records are used.

**Interpretation.** The public conceptual source motivates the question, not the mathematical result. Observational equivalence is compatible with reciprocal influence over time, common causes, selection, different measurement or neither simplified model. An independently justified order or richer longitudinal causal design could constrain the possibilities. The binary toy is deliberately not a theory of identity. Implementation possibility: an offline conceptual evidence audit requiring explicit direction and assumptions before interpreting co-occurrence (no operational action). Falsifier: a contradiction in the enumerated joint law or structural replacement calculation; any empirical extension requires domain-specific evidence distinguishing models.

**Source:** Hans-Georg Moeller and Paul J. D’Ambrosio (2021), publisher record https://cup.columbia.edu/book/you-and-your-profile/9780231196017/ ; public book description https://www.jstor.org/stable/10.7312/moel19600 (accessed 2026-12-30). No source text, private materials, or contributor content reproduced. No scientific novelty claim.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Moeller and D’Ambrosio (2021), You and Your Profile: public publisher description supports conceptual motivation, not a binary model of identity.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-161-CODE.py` and `python3 MMM-MAIN-161-TEST.py`. Companion artifacts: [MMM-MAIN-161-CODE.py](MMM-MAIN-161-CODE.py), [MMM-MAIN-161-TEST.py](MMM-MAIN-161-TEST.py), [MMM-MAIN-161-RESULTS.json](MMM-MAIN-161-RESULTS.json), [MMM-MAIN-161-TESTS.txt](MMM-MAIN-161-TESTS.txt).
