# Matching endpoints is not matching form: a normalized catenary–parabola comparison

**Proposed SHS release MMM-MAIN-155 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM — noncommercial geometric methods note, 30 December 2026

## Context
The Museu Nacional d'Art de Catalunya's public account of Gaudí's architectural methods describes the use of hanging models and inversion of their images (https://www.museunacional.cat/exposicions-en-linia/es/gaudi-el-arquitecto/). Inspired by this distinction between a model and its transformation, we examine an abstract shape comparison. No actual Gaudí drawing, building geometry, model reconstruction, copyrighted art or structural specification is reproduced.

## Method and proof
On x in [0,1], define C_t(x)=(cosh(tx)-1)/(cosh(t)-1), t>0, and P(x)=x². Both have endpoints 0 and 1. The series for C_t is a weighted average of x^(2j), j>=1, with positive weights t^(2j)/(2j)! normalized by cosh(t)-1. At every interior point x^(2j)<x² for j>1, so C_t(x)<P(x). The family tends to P as t approaches zero; identical endpoints alone cannot justify substituting shapes. Sample x=0,.1,...,1 for t=.5,1,2,3; Decimal arithmetic at precision 60, independent rational series and tail bound.

## Results
For the four t values the largest sampled difference P-C_t is at x=.7, respectively .005162772278162570, .020145268910662589, .073339272771932440 and .143238820340411576. These are grid maxima, not continuous optima. The positive interior inequality is analytic, independent of the grid. The oracle checks all 44 sampled values.

## Interpretation
Constraint satisfaction at selected landmarks is not geometric equivalence. Different loads, geometry or normalizations are alternative modelling choices; no physical load or safety assumption is made. Series disagreement or an interior counterexample under the stated assumptions falsifies the result. An offline design review could record matching constraints, model family, transformation, residuals, and intended validation separately. This is an abstract methods note, not an architectural recommendation, printable building component, load calculation or empirical claim. Scientific novelty is unestablished.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Museu Nacional d’Art de Catalunya, Gaudí the Architect: suspended-model inversion; normalized catenary and parabola are abstract mathematical shapes, not a building model.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-155-CODE.py` and `python3 MMM-MAIN-155-TEST.py`. Companion artifacts: [MMM-MAIN-155-CODE.py](MMM-MAIN-155-CODE.py), [MMM-MAIN-155-TEST.py](MMM-MAIN-155-TEST.py), [MMM-MAIN-155-RESULTS.json](MMM-MAIN-155-RESULTS.json), [MMM-MAIN-155-TESTS.txt](MMM-MAIN-155-TESTS.txt).
