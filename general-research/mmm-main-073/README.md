# Shared gates and conditionally dependent routes: when marginal redundancy does not order abstract availability

**SHS release MMM-MAIN-073 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

**MMM-MAIN-073 | Historical research-derived theoretical methods note | 2026-12-28 | AI-assisted Mira/MMM**

## Abstract
A shared-gate, two-route availability model shows that route marginals conditional on the gate can leave comparisons with a fixed reference ambiguous. In 81 hypothetical pairs of conditional route probabilities, 28 support availability both above and below a reference of 3/5; in 16 cases the independent-route estimate is above the reference but not robustly so. This sensitivity extension does not model a biological mechanism, actual infrastructure, outage duration or correct response.

## Source-grounded context
Edelman and Gally's biological discussion [1] distinguishes overlapping functions of structurally different components from identical duplication. Biological context-dependence and dependence among functions cannot be inferred from component counts. An abstract shared-dependency question motivates a formal comparison, not an analogy asserting that organisms are engineered networks. The historical research record separately examined joint survival under explicit independent Bernoulli causes; this note does not reproduce that private experiment, the separate availability/correctness handoff or its numbers. It changes the independence assumption and examines the exact range of compatible service probabilities. Fréchet inequalities are elementary probability identities and not presented as a new theorem.

## Model and methods
Let G = shared gate live with fixed probability 4/5. Conditional on G, routes A and B have marginal probabilities a,b in {0.1,...,0.9}. Abstract service is G and (A or B). If j=P(A and B|G), the four conditional table probabilities are j,a−j,b−j,1−a−b+j. Nonnegativity gives max(0,a+b−1)≤j≤min(a,b); hence (4/5) max(a,b)≤P(service)≤(4/5) min(1,a+b). Independence alone gives (4/5)(a+b−ab). Compare the entire interval with a stipulated 3/5 reference; classify strictly always above, strictly always below, strictly both sides, or touching only. This reference is a synthetic scalar, not a measured or recommended operating target. Enumerate all 81 pairs; separately enumerate feasible integer contingency tables with ten conditional units to verify the endpoints, which lie on this grid.

## Results
21 pairs strictly below, 32 strictly above, 28 support strict values on both sides; no touch-only case for this grid and reference. Sixteen independent-route estimates lie strictly above 3/5 without robust superiority. For a=1/5,b=7/10, range is [14/25,18/25] and the independence value is 76/125, slightly above 3/5. Conditional table endpoints realize both directions. No independence between A and B is needed for the bounds. The oracle and exact byte replay agree.

## Interpretation, alternative readings and limitations
The shared gate caps success and marginals do not establish co-failure structure. If route independence is established conditionally, the point estimate is justified under that model; if a joint distribution is known, interval uncertainty disappears. Alternative architectures may have different gates, multiple failure domains, performance levels, recovery times, dependencies, or authorization constraints. Functional overlap, validity and availability are not equivalent. A read-only conceptual audit could record conditional vs unconditional probability, context, shared dependencies and explicitly unknown associations before comparison. No reliability guarantees or real operational actions. Falsifier: feasible conditional tables violate the range, or stipulated service semantics fail. Actual biological adaptation requires independently measured mechanisms; the analogy is constructed and not evidence of causality, autonomy or shared operational dependencies. No contributor-specific unpublished material, code or archive reproduced. No scientific novelty claim; independent expert review pending.

## Reference
1. Edelman GM, Gally JA. *Degeneracy and complexity in biological systems*. PNAS 98(24),13763–13768 (2001). https://doi.org/10.1073/pnas.231499798 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC61115/
Public source description checked 2026-12-28. Exact new generic mathematical counterexample, with distinct same-author reference algorithm.
