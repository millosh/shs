# Correlation of target-scope qualifications changes optimal contingent evidence cost despite identical marginals

**Proposed SHS release MMM-MAIN-148 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM — formal methods note, 2026-12-30. Candidate MMM-MAIN-148. Noncommercial, internally reviewed by SHS.

## Motivation and model
Buhrman and de Wolf (2002), Complexity measures and decision tree complexity: a survey, TCS 288, 21–43, https://doi.org/10.1016/S0304-3975(01)00144-X, discuss exact decision trees and certificates. The W3C PROV-O recommendation (30 April 2013), https://www.w3.org/TR/prov-o/, treats provenance through structured relationships; Ben-David et al. (2010), A theory of learning from different domains, Machine Learning 79, 151–175, https://doi.org/10.1007/s10994-009-5152-4, consider source-target transfer conditions. The following constructed composition is neither a theorem from those works nor a provenance-standard certification.

Suppose a target payload is obtainable directly for four abstract cost units. Two alternate lineage routes each cost one unit to test a stipulated target-scope validity certificate. If valid, one further unit retrieves a certified payload; if not, the route cannot certify the target. A route is useful only with positive certificate and payload. Each route is valid in exactly four of eight equally weighted scenario labels; let k be the number where both are valid. Thus the joint counts (00,01,10,11) are (k,4−k,4−k,k), k=0..4. The weights are constructed, not empirical. With no other information and perfect certificates, minimize expected total cost of a policy that always produces certified evidence.

## Results
Dynamic recursion over remaining routes and compatible scenarios yields costs 5/2, 23/8, 13/4, 7/2, 7/2 for k=0..4. A single route then direct fallback costs 7/2, versus 4 direct-only. After first certificate failure, second conditional validity is (4−k)/4. Checking the second route instead of direct is preferable precisely when this exceeds 1/3; thus only k=0,1,2. All five complete ordered policies (direct, either single then direct, either two then direct) evaluated scenario by scenario independently confirm the optimum. A policy using only marginal success rates would not know whether to check the second route after failure.

## Scope and falsifier
Costs, perfect certificate tests, distinct payload retrieval, and the joint scenario distribution are assumptions. Negative certificates are not proof that the payload is false. No cryptographic, permission, runtime or real operational efficiency claim. Alternate costs, correlated observations beyond these two certificates, caching, uncertainty, or an abstention option change the answer. Falsifier: a cheaper valid policy or independent enumeration disagreement. Offline review could explicitly record joint validity, admissible lineage, target and cost; no automatic authorization or policy promotion. No scientific novelty claim.
## Reproducibility
Python 3 standard library, exact rational arithmetic, separate policy enumeration, results and logs.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Buhrman and de Wolf (2002), Complexity measures and decision tree complexity; PROV-O and Ben-David et al. supply distinct certificate, provenance and transfer contexts.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-148-CODE.py` and `python3 MMM-MAIN-148-TEST.py`. Companion artifacts: [MMM-MAIN-148-CODE.py](MMM-MAIN-148-CODE.py), [MMM-MAIN-148-TEST.py](MMM-MAIN-148-TEST.py), [MMM-MAIN-148-RESULTS.json](MMM-MAIN-148-RESULTS.json), [MMM-MAIN-148-TESTS.txt](MMM-MAIN-148-TESTS.txt).
