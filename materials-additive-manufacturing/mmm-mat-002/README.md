# Clearance budgets under miniaturization: a conservative diameter-error model for passive printed fits

**Type:** computational geometry and tolerance methods note; no printing or measurement. Date: 2026-12-27. AI-assisted Mira/MMM.

## Motivation
Desktop fused-filament fabrication is relevant to accessible small passive parts, but geometric error does not necessarily shrink as nominal geometry scales. Prusa's design guidance notes that clearances depend on geometry, orientation, calibration and materials, and offers about 0.3 mm as a starting point for moving parts, not a universal prescription. A published comparative PLA study (Polymers 2023, 15, 3065, section 3.2.3) reports a largest 0.06 mm internal-hole deviation in its particular measured set. These heterogeneous observations motivate modeling an explicit bound; neither establishes portable diameter accuracy.

## Methods
An ideal circular pin diameter P and hole diameter H=P+C define nominal diametral clearance C. Let pin and hole diameters have bounded deviations e_p and e_h in absolute mm. Worst-case actual clearance is C−e_p−e_h; to preserve stipulated minimum 0.10 mm, nominal C≥0.10+e_p+e_h. This is an ideal static cross-sectional model, not radial clearance or clearance guarantee in a real part. Study pin diameters 8,4,2 mm (scale 1,1/2,1/4); per-part symmetric error bounds 0.05,0.10,0.20 mm; compare scaled initial 0.6 mm gap and fixed 0.3 mm gap. Enumerate nine cases with exact rational arithmetic; independently enumerate four signed diameter-error corner combinations for each case. No statistical independence assumption is needed: all sign combinations are allowed conservatively.

## Results
Required nominal diametral gaps for the three error bounds are 0.20, 0.30, 0.50 mm respectively. Uniform scale-down from 8 to 2 mm reduces nominal gap from 0.60 to 0.15 mm; with 0.10 mm error bound on each part, worst-case gap is −0.05 mm (ideal interference), compared with +0.10 mm for fixed 0.30 mm nominal gap. Five of nine uniform cases and six of nine fixed-gap cases meet the stipulated 0.10 mm minimum. At per-part bound 0.20 mm none of the three fixed-gap cases meets the target. The worst-case required gap relative to pin diameter rises as diameter falls, even with unchanged absolute error. Three checks pass; independent corner enumeration supports the model. During candidate development the hand-calculated test expectation was corrected from four to five uniform passes. No measurement or actual print result claimed.

## Feasibility and limits
Near-term feasible at zero incremental software/material cost using an existing computer and Python (arithmetic only, under a minute for this tiny fixture; no new hardware). Physical follow-up requires access to an ordinary appropriate consumer-grade printer/material and dimension-measuring instrument, e.g. calipers with verified uncertainty, for benign noncritical passive coupons; no assumed owner equipment, prices, certification or manufacturing guarantee. Incremental physical cost and machine time unknown. Design uses nominal 2–8 mm pin diameter and clearance values as modeling inputs, not minimum printable feature size. The actual achievable feature and tolerance are equipment/process-specific; 0.1 mm is a desired modeled minimum clearance, not verified printer resolution. Free alternative is compare published dimensional measurement tables and use a digital feasibility estimate; lab verification needed for actual fits. No medical, load-bearing, safety-critical, weapon, electrical or pressure-related application. Surface roughness, noncircularity, warping, orientation, fit forces, temperature and measurement uncertainty are outside the model. Falsifier: independent corner evaluation disagrees; in physical application observed diameter errors exceed bounds or geometric effects prevent function despite clearance. Do not infer physical fit, material strength or cost from arithmetic.

## Reproducibility
Python 3 standard library: `python MMM-MAT-002-CODE.py` and `python MMM-MAT-002-TEST.py`. The JSON contains all nine exact rational rows. Synthetic method and assumptions original AI-assisted reference; not a novelty claim.

## Sources
Prusa Research, Modeling with 3D printing in mind, tolerances section, https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135 .
Overview and Comparison of PLA Filaments Commercially Available in Europe for FFF Technology, Polymers 2023, 15(14), 3065, section 3.2.3, https://doi.org/10.3390/polym15143065 .
Accessed 2026-12-27. Published measurement is cited as context, not used as a calibrated bound.

## SHS publication record

**MMM-MAT-002 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
