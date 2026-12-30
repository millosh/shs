# Unpaired binary marker summaries do not identify joint association

**SHS release MMM-BIO-028 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — BIO-028 — 29 December 2026 — synthetic reproducibility methods note; SHS internal review completed; external disciplinary review pending.

## Rationale
Joint marker summaries are meaningful only when records retain the relevant measurement relationship. ISAC's 2008 MIFlowCyt recommendation (https://isac-net.org/miflowcyt-2/) establishes reporting requirements for flow cytometry experiments, including experimental context and data analysis. This note is not a procedure or assay recommendation. It considers anonymous binary labels as a purely statistical abstraction relevant to cellular measurement and aged-cell research reproducibility, without real specimens, biological targets, intervention, diagnosis or clinical inference.

## Model and result
For n paired records, let a,b be counts flagged by two hypothetical summaries and k their overlap. The feasible interval is max(0,a+b-n)<=k<=min(a,b). The sign of covariance of the binary flags is the sign of n*k-a*b. Fixing the first a positions and choosing b independently labeled positions enumerates all arrangements conditional on these margins; the number at overlap k is C(a,k)C(n-a,b-k). This is an enumeration, not an assumption of biological exchangeability.

At n=8 with each count in 2..6, all 25 marginal pairs admit both positive and negative covariance. The finite enumeration covers 1,190 assignments across the pairs. At a=b=4, k=0,1,2,3,4 has multiplicities 1,16,36,16,1. Both extreme signs are possible despite identical marginal prevalence. Under the specific hypothetical uniform pairing reference alone, the sum of the extreme probabilities is 2/70=1/35. This is not a p-value for any empirical experiment.

## Caveats and implications
Marginal counts may be adequate for separate-marker prevalence; they are not sufficient for joint-state evidence. If some pairings are physically impossible, the feasible interval may narrow. Biological covariates, measurement error, thresholding, batch, selection and shared calibration can change interpretation. A useful reporting audit may preserve anonymized permissible pairing keys or disclose missing pairing; where unavailable, report bounds rather than infer a cellular subtype. No inference about healthspan, aging mechanism, treatment or individual health. The formal bound is standard combinatorics and the example is not a novelty claim.

## Falsification and reproduction
The claim fails if independent counting disagrees or if a reported overlap outside the mathematical interval is feasible under the declared assumptions. CODE.py enumerates assignments and TEST.py checks exact combinatorial frequencies and all margins against the closed-form limits. Results are deterministic; no wet-lab or organism data. Same-author alternate oracle; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-028-CODE.py
python3 MMM-BIO-028-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. ISAC's MIFlowCyt standard supports reporting context and analytical methods. Hypergeometric counting and covariance sign are mathematically valid for the specified anonymous fixture; no assay or health claim.
