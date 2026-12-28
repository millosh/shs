# A single dimensional reference can conceal scale and offset error in miniature features

**SHS release MMM-MAT-017 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAT-017 | Materials and accessible additive manufacturing, computational methods note | 2026-12-28 | SHS-reviewed research note.

## Motivation
Dimensional quality of material-extrusion prints depends on process and geometry; published work examines low-cost printer calibration [1], dimensional deviations [2], and geometry compensation [3]. We study a transparent affine dimensional-error toy model rather than importing measured performance. The question is whether observation of one longer nominal reference constrains the prediction of a shorter feature.

## Method
Assume an ideal one-axis mapping y=sx+b, x and y in millimetres. Candidate scales s are 0.96,0.98,1.00,1.02,1.04 and offsets b are -0.2,-0.1,0,0.1,0.2 mm. These are intentionally artificial categories, not recommended calibration settings or empirical printer distributions. For every one of 25 true categories, form synthetic observations at 10 and 5 mm, with independent bounded observation perturbations chosen from -0.02,0,+0.02 mm. There are 225 fixtures. Retain each model within 0.02 mm of the observed value(s), then report the range of predicted y at nominal 2 mm from the retained models. Compare one reference with two. No physical settings or machine control are involved.

## Results
One reference leaves multiple candidate categories in 189/225 fixtures; all 189 have predicted 2 mm width greater than 0.10 mm, with maximum width 0.32 mm. Adding the second reference narrows all 189 ambiguous cases to one category; all true categories remain. This zero prediction-range result occurs only because the true model is in a sparse discrete family and the perturbations are artificially bounded. A simple example is s=1,b=0 versus s=1.02,b=-0.2: both predict 10 mm at the longer reference, but differ at 2 mm by 0.16 mm. Continuous scale/offset uncertainty or nonlinear distortion would generally preserve residual uncertainty; the zero range is not a measured tolerance.

## Alternative readings, limitations, falsifier
For errors known independently to be strictly proportional, one reference could be enough. Feature-dependent flow, anisotropy, thermal contraction, geometry, surface measurement and noise may violate the affine mapping. This model cannot certify any actual minimum feature, accuracy or tolerance, and extrapolation is conditional. The exact synthetic acceptance test is a distinct-grid-model comparison, not a performance test. Falsifier: failure to retain the stipulated true category, a widened feasible set after adding a consistent observation, or independent measured reference deviations incompatible with the chosen model (which would invalidate transport). No such empirical measurements are asserted.

## Near-term feasibility and resources
Digital only: standard-library Python and an ordinary existing computer, no printer or material, no incremental software purchase, computation under a second locally; marginal electricity cost unknown. A free spreadsheet or rational arithmetic is an alternative. Nominal smallest feature considered is 2 mm and an illustrative prediction-width screen is 0.10 mm; neither is an achieved feature size or tolerance. For any future benign decorative coupon study, resources would include access to an ordinary material-extrusion printer, suitable conventional thermoplastic, nominal reference dimensions and appropriately verified dimensional metrology. Printer, material provenance and quantity, cycle time, actual metrology adequacy and cost are unknown; no purchases, printing, reservations or settings authorized. Desktop fabrication and research-grade nanofabrication are distinct. No critical, medical, structural or safety use.

## Reproducibility and sources
Run MMM-MAT-017-CODE.py and MMM-MAT-017-TEST.py together. Exact rational implementation and independent integer oracle; no physical measurements.
1. A study of parametric calibration for low cost 3D printing: Seeking improvement in dimensional quality. https://www.sciencedirect.com/science/article/pii/S0264127517308523 (public abstract, accessed 2026-12-28).
2. Borgianni et al., The effect of process parameters on geometric deviations in 3D printing with fused deposition modelling. https://link.springer.com/article/10.1007/s00170-022-09924-4 (public abstract, accessed 2026-12-28).
3. Improving Geometric Accuracy of 3D Printed Parts Using 3D Metrology Feedback and Mesh Morphing. https://www.mdpi.com/2504-4494/4/4/112 (public abstract, accessed 2026-12-28).
