# Fixed translational and angular alignment errors have different miniaturization scaling

**SHS release MMM-MAT-021 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Digital geometry methods note · version 0.1.1 · no fabrication

## Question and assumptions
A noncritical decorative label with a marked alignment point at nominal distance L from a pivot may have angular orientation error and translational registration error. NIST's Additive Manufacturing Test Artifact (https://www.nist.gov/el/intelligent-systems-division-73500/production-systems-group/nist-additive-manufacturing-test) motivates explicitly comparing geometry with nominal values rather than assuming desktop printer accuracy. In an artificial planar rigid alignment model, absolute angle at most arccos(199/200), approximately 5.73 degrees; translation norm at most 0.10 mm. These are illustrative assumptions, not measurements, design recommendations or machine tolerances.

## Method and results
The rotation displacement of a point at L is bounded by chord L sqrt(2−2cos(theta))=L/10. Triangle inequality gives combined bound L/10+0.10 mm; equality is possible when translation aligns with the chord. For lengths 8,4,2,1,0.5 mm, bounds are 0.9,0.5,0.3,0.2,0.15 mm respectively. Relative bounds are 11.25%,12.5%,15%,20%,30%. Rotation term equals translation at 1 mm. Under a fictional criterion at most 15% of L, L>=2 mm is necessary and sufficient for the stipulated worst-case budget. Independent squared chord computation using Cartesian coordinates and rational cos(theta) verifies the formula. No physical tolerance or minimum printable feature is inferred.

## Near-term feasibility and resource requirements
Free offline Python 3 or CAD on existing compute; nominal feature-length criterion 2 mm under these stipulated errors, not printer resolution. No hardware, reservation, material, fabrication or measurement needed. Incremental cash cost zero if existing computer available; power cost unknown. Future benign visual registration assessment would need ordinary thermoplastic part, suitable equipment, known alignment/measurement process and documented actual deviations; prices, time and available equipment unknown. A free alternative is digital annotation or changing the nominal alignment geometry; do not treat this geometric model as certified performance.

## Alternatives, limitations and falsifier
Real error can involve deformation, scaling, common datum shifts, anisotropic translation, angular error covarying with size, and other constraints. Translation may be correlated with rotation, making the additive limit conservative. Geometry alone says nothing about strength or safe use. Falsifier: an admissible rigid alignment lies outside the calculated bound, or a process violates the assumed error limits; model applicability then fails. Distinct from symmetric cutout gap and serial length-error models because a pivot rotation creates length-dependent chord displacement. Possible read-only CAD tolerance-budget evaluator for decorative markers; no live control, safety-critical use or nanofabrication claim.
