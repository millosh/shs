# Common versus independent center errors change the geometric separation budget of miniature decorative cutouts

**SHS release MMM-MAT-020 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Digital geometry methods note · version 0.1.1 · no fabricated specimen

## Question and model
For two equal circular decorative cutouts in a noncritical flat label, nominal inter-center distance d and radius r give edge separation g=d−2r. NIST's Additive Manufacturing Test Artifact (https://www.nist.gov/el/intelligent-systems-division-73500/production-systems-group/nist-additive-manufacturing-test) distinguishes nominal geometry and as-built deviation; we do not assume a printer reproduces a nominal tolerance. Consider two alternative artificial error models: shared translation of both centers, or separate Euclidean center displacements each bounded by e=0.10 mm. Radius increases bounded by b=0.05 mm independently. These bounds are illustrative inputs, not measured resolution. Under common translation the separation lower bound is g−2b; under independent shifts triangle inequality gives g−2b−2e, attained toward the other center along the line when d>2e. Negative algebraic gap denotes overlap possible, not negative physical distance or mechanical failure.

## Results
Start with d=4 mm, r=1.5 mm. Scale both dimensions by 1, 1/2, 1/4, 1/8 while keeping assumed errors fixed. Nominal gaps 1, 0.5, 0.25, 0.125 mm; shared lower bounds 0.9, 0.4, 0.15, 0.025 mm; independent lower bounds 0.7, 0.2, −0.05, −0.175 mm. Independent geometry guarantees strictly positive separation only in the first two cases. Independent axis endpoint enumeration verifies the exact extrema; Euclidean triangle inequality supplies the bound. Minimum nominal gap required for strictly positive separation in this stipulated model is >0.30 mm (independent) or >0.10 mm (common); no actual printer capability follows.

## Feasibility and resources
Free offline Python 3 or CAD on existing computer; no material, hardware, slicer, machine time, purchase or reservation required. Incremental cash cost zero if existing compute available; power cost unknown. Future benign empirical comparison would need ordinary thermoplastic stock, documented desktop manufacturing process and dimensional metrology; availability, time, prices and achievable tolerance are unknown, no physical procedure prescribed. Free alternatives include increasing spacing or reducing nominal cutout radii; shared-error assumption must not be silently adopted. This is geometric pre-screening, not actual fabrication, strength, resolution, safety or nanofabrication qualification.

## Alternatives, limitations and falsifier
Actual errors may include anisotropy, radius shrinkage, common distortion or correlated differential errors, not just translation. External boundary of label, process viability and material integrity are outside the model. A geometric falsifier is an admissible center/radius configuration violating the proof; as-built observations outside stipulated inputs falsify use of the bounds for that process. Distinct from serial fit models and prior fixed-radius corner-area model. Possible read-only implementation: CAD diagram and tolerance-budget checker for noncritical decorations, no machine control. Three independent-form tests and exact rational computation included.
