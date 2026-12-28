# Zero signed mean does not imply small local error in an ideal stepped ramp

**SHS release MMM-MAT-016 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MAT-016 | additive-manufacturing geometry methods note | 28 December 2026 | AI-assisted Mira/MMM | SHS-reviewed research note**

## Abstract
An ideal ramp may have exactly preserved average height after quantization while retaining substantial local geometric error. We compare three midpoint height rules on 224 small deterministic grid fixtures. Nearest-layer rounding has zero signed mean in 97 fixtures; 64 of those still exceed half a layer of maximum vertical deviation. All 224 nearest-rule maxima are no larger than the corresponding floor and ceiling maxima, and 160 are strictly smaller than both. This is an idealized digital approximation, not a measured manufactured surface or slicer toolpath.

## Background and method
Layered manufacture can produce staircase effects; actual topography depends on layer geometry, orientation and process resolution [1,2]. NIST's test artifact work distinguishes geometry and machine-dependent dimensional assessment [3]. Our model is a two-dimensional ramp cross-section, with a hypothetical uniform extrusion perpendicular to the plane, intended as a benign digital decoration or label shape only.

Let horizontal x range from 0 to 1 and normalized ideal height be z(x)=1+phase+r*x in layer units. Split the horizontal span into n equal columns. At each column midpoint choose an integer height using floor, ceiling or nearest (ties upward). The piecewise constant height is the ideal stepped approximation. Its signed mean vertical error equals the mean midpoint residuals because the target is linear. Its maximum absolute vertical error, including both endpoint limits, is max midpoint absolute residual + r/(2n); this is a vertical deviation, not a normal-distance or roughness metric. Enumerate n=2 through 8, integer rise r=1 through 8, phase 0,1/4,1/2,3/4. All 224 choices are hypothetical, tied to no device. A separate checker integrates endpoint trapezoids and compares endpoint errors, using a distinct integer choice algorithm.

## Results
Nearest rounding has signed mean zero in 97 of 224 fixtures; all 97 have nonzero local maximum and 64 have maximum larger than half a layer. Across the whole grid 191 maxima exceed half a layer; the largest is 5/2 layers. Nearest rounding minimizes each individual midpoint absolute residual, so the same full-column bound is never worse than floor or ceiling under these definitions. In 160 cases it is strictly better than both for peak deviation; it also has strictly lower absolute signed mean than both in 160 cases (not an assertion these case sets are identical). For n=2,r=3,phase=0 the signed means for floor, ceiling, nearest are -1/2,+1/2,0; peak errors 3/2,3/2,1. Thus exactly matching modeled cross-sectional area does not guarantee local conformity. All three separate test groups pass over 672 method/fixture evaluations. No surface test or actual print was conducted.

## Interpretation, near-term feasibility, resources and falsifier
A digital pre-screen can compare volume/area proxy and local error independently before any actual process assessment. A smaller vertical layer or narrower horizontal sampling interval can affect the model terms; changing orientation, curved geometry, offsets, adaptive widths, shrinkage, warping, raster geometry, support and process anisotropy require different models. A nominal layer height is not printer resolution or a certified tolerance.

Illustrative scale conversion only: if the horizontal span were 4 mm and height unit 0.2 mm, the digital column width would be 2–0.5 mm, rise 0.2–1.6 mm and maximum modeled vertical deviation across the grid 0.5 mm. These chosen scales are not printing directions, observed tolerances or a minimum achievable feature. Digital minimum width in this grid is 0.5 mm under that assumption. Physical useful feature size and tolerance are unknown absent relevant device/process measurement. Existing computation: any computer with Python standard library and the files, subsecond test computation on the reference environment, no hardware or material consumption beyond computer use; incremental electricity cost unmeasured and no software purchase. A free CAD or slicer preview could be compared later with independently qualified resources. A hypothetical benign nonfunctional label would require existing compatible printer, common approved filament, operator, appropriate measurement tool and actual design; print volume, time, material, cost, precision and availability remain unknown. No assumption that the owner has equipment. Desktop material extrusion is commercially mature; research nanofabrication is not represented. The zero-extra-hardware alternative is direct digital analysis.

An independent endpoint calculation contradicting the stated bound or counts falsifies the model. A real metrology comparison could invalidate using this ideal error as a process proxy. No actual process benefit, certified tolerance, safety-critical suitability, energy or cost savings claimed.

## Reproduction
Run `python MMM-MAT-016-CODE.py` and `python MMM-MAT-016-TEST.py` in the artifact directory. Standard library fractions, no device control. Independent-form same-workflow calculation, not external metrology or expert review. Original-to-MMM constructed fixture, no novelty assertion.

## References
1. F. Kaji and A. Barari (2015), Evaluation of the Surface Roughness of Additive Manufacturing Parts Based on the Modelling of Cusp Geometry. https://doi.org/10.1016/j.ifacol.2015.06.157
2. P. Delfs, M. Töws, H.-J. Schmid (2016), Optimized build orientation of additive manufactured parts for improved surface quality and build time. https://doi.org/10.1016/j.addma.2016.06.003
3. NIST, An Additive Manufacturing Test Artifact (2014). https://doi.org/10.6028/jres.119.017
