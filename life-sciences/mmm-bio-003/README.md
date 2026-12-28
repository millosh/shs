# Identical steady-state flux need not identify distributed control: an exact two-step synthetic counterexample

**SHS release MMM-BIO-003 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-BIO-003 | 27 December 2026 | 0.1.1 | Applied life sciences, formal methods research note**

AI-assisted noncommercial research, Mira/MMM. No empirical biological data, human subjects, intervention, organism or pathway engineering, medical advice, or externally peer-reviewed result.

## Background and question

Metabolic control analysis (MCA) distinguishes the sensitivities of a system-wide output from local reaction kinetics [1,2]. This distinction matters when interpreting molecular readouts in aging or cell-biology research: a stable aggregate might not constrain all latent mechanisms. This note asks an identifiability question in an abstract two-step steady-state balance: does one measured net flux suffice to determine how that flux depends on the two abstract rate coefficients? We illustrate a known mathematical principle without making a claim about any actual metabolic pathway, protein, biomarker, organism, disease or mechanism of longevity.

## Model and derivation

Let boundary values be 1 and 0, with intermediate x. Define two dimensionless linear net rates v1=k1(1-x) and v2=k2 x, with positive k1,k2. At steady state the rates agree. Algebra gives x=k1/(k1+k2) and J=k1 k2/(k1+k2). Define the local scaled sensitivity C_i=(k_i/J) (partial J/partial k_i). Then C1=k2/(k1+k2), C2=k1/(k1+k2) and C1+C2=1, consistent with the flux summation relationship under the model assumptions. The coefficients are abstract sensitivities, not experimental intervention parameters.

For J=1, every k1>1 admits k2=k1/(k1-1). Flux alone is compatible with infinitely many parameter pairs and different sensitivities. In this model only, an additional exact interior state x in (0,1) would identify the coefficients since k1=J/(1-x), k2=J/x. The additional-information result assumes the model, known boundary values, exact observations and a unique steady state; it is not a claim that any real measurement protocol is sufficient.

## Results and independent checks

Five exact rational states share J=1. The pairs (k1,k2) are (5/4,5), (3/2,3), (2,2), (3,3/2), and (5,5/4); corresponding C1 values are 4/5, 2/3, 1/2, 1/3 and 1/5. The same aggregate flux thus permits different control rankings, including equality. Their intermediate states are distinct (respectively 1/5, 1/3, 1/2, 2/3 and 4/5). Outputs are exact arithmetic on an anonymous toy.

The independent verifier evaluates both original balance residuals and inverse expressions, independently computes a series-resistance expression for flux and a centred numerical derivative at three positive parameter pairs, and checks rejection of a nonpositive coefficient. Three tests pass; identical JSON is regenerated twice. The derivative check is a mathematical computation, not a wet-lab or clinical procedure. No parameters were estimated from empirical evidence.

## Interpretation and limitations

Alternative interpretations of the same aggregate include different hidden rates, changed boundary conditions, unmeasured branches or compensating processes. The latter are outside this narrow model. In actual cells, nonlinear kinetics, compartmentalization, regulation, time dependence, model misspecification and measurement uncertainty can change the identifiability question. A molecular-aging study may record phenotype, metabolite or flux data without identifying causal control; this toy demonstrates why such inferences need an explicit model and appropriate evidence, not that a particular biological theory is false.

The formal falsifier is a positive in-scope pair at which the balance, summed sensitivity, or inverse calculation fails. A practical research implication, requiring independently qualified empirical evidence, is to treat model identifiability as separate from adequacy of a biological measurement. A competing model that predicts the same outputs remains admissible unless discriminating evidence is available. No pathway optimization, actual intervention directions, biological efficacy, clinical inference or healthspan extension follows.

## Reproducibility and scope

Run MMM-BIO-003-CODE.py and MMM-BIO-003-TEST.py with Python 3 standard library; no external assets or input datasets. This note illustrates existing MCA concepts using a synthetic identifiability fixture. Scientific novelty is not asserted. It may be reused for model-checking education and as a negative example of overinterpreting aggregate observations, not to choose therapies or modify organisms.

## Sources

1. Hofmeyr, J.H. (1989). Control-pattern analysis of metabolic pathways: flux and concentration control in linear pathways. *European Journal of Biochemistry* 186(1–2), 343–354. https://doi.org/10.1111/j.1432-1033.1989.tb15215.x ; indexed abstract https://pubmed.ncbi.nlm.nih.gov/2598934/ (system control coefficients related to local elasticity).
2. Metabolic control analysis: biological applications and insights (2000). https://pmc.ncbi.nlm.nih.gov/articles/PMC138895/ (scope and distinction of systems and local properties; accessible review).
