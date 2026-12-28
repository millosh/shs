# Thickness uncertainty and ideal elastic compliance in miniaturized decorative material strips

**SHS release MMM-MAT-008 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAT-008 | Benign materials modeling note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

A fixed absolute thickness uncertainty can yield a much larger relative uncertainty in ideal bending compliance as a feature is miniaturized. For nine hypothetical nominal-thickness/error pairs, only three bound the normalized compliance within ±20%; in three the worst-case compliance exceeds 1.5 times nominal. This is an exact analytical screen based on an ideal homogeneous rectangular cross-section, not measured properties, an engineered part, print instructions, or a qualification of a 3D-printing process.

## Background

Euler–Bernoulli ideal beam theory relates curvature response to elastic modulus E and area moment I. A public article on nondestructive analysis of 3D-printed materials discusses the theory and assumptions for printed specimens. Actual printed objects can be anisotropic, heterogeneous and dimensionally inaccurate, so a nominal geometry is insufficient to assign stiffness. Here we isolate a geometric uncertainty contribution for a notional decorative tabletop strip, with no use as a structural, electrical, human-contact, medical or safety-related mechanism. No actual material or device is modeled empirically.

## Methods

For a homogeneous unit-width rectangular section with thickness t, the second area moment about its centroid is I=t³/12 (from integrating z² over the section). When other variables (length, applied model load, boundary conditions, effective modulus, width) are held constant, linear small-deflection compliance is proportional to 1/I. Normalize to nominal compliance, giving r(t,δ)=[t/(t+δ)]³ for an unknown thickness error δ bounded by ±e, e<t. Monotonicity bounds the ratio between r(t,+e) and r(t,−e). We use nominal t=0.5,1,2 mm and hypothetical e=0.05,0.1,0.2 mm, nine independent pairs. These thicknesses and errors are chosen illustrative inputs, not printer settings or actual feature capabilities. No force, modulus, actual dimensioned design, printable file, stress limit or safe-use rating is supplied. We compute exact fractions; a separate oracle calculates the centroidal area moment by antiderivative and divides nominal by perturbed I.

## Results

| Nominal t (mm) | Assumed e (mm) | Compliance min | Compliance max |
|---|---:|---:|---:|
| 0.5 | 0.05 | 0.751 | 1.372 |
| 0.5 | 0.10 | 0.579 | 1.953 |
| 0.5 | 0.20 | 0.364 | 4.630 |
| 1 | 0.05 | 0.864 | 1.166 |
| 1 | 0.10 | 0.751 | 1.372 |
| 1 | 0.20 | 0.579 | 1.953 |
| 2 | 0.05 | 0.929 | 1.079 |
| 2 | 0.10 | 0.864 | 1.166 |
| 2 | 0.20 | 0.751 | 1.372 |

Three cases have bounds entirely in the arbitrary 0.8–1.2 comparison interval; three maximum bounds exceed 1.5. The relative error e/t alone determines the result; doubling both preserves it. The 0.5-mm, ±0.1-mm example gives upper ratio 125/64 ≈1.953, versus 8000/6859 ≈1.166 at 2 mm, equal absolute error. The ratios and thresholds are model indicators, not acceptance criteria for actual components.

## Assumptions, alternatives, falsifiers and feasibility

A constant homogeneous effective modulus, slender geometry, small deflection, ideal boundary conditions, thickness variation reduced to a single uniform perturbation, and positive section thickness are stipulated. Printed beads, local defects, orientation-dependent modulus, stress concentrations, temperature, creep, large deflection, surface geometry and load history can dominate the response. An alternative is an independently measured effective compliance or geometry distribution with a qualified numerical model; no such measurement is available. Falsifier: a disagreement with independently integrated area moments, or actual measured effective behavior demonstrating the model's assumptions insufficient. This normalized result cannot certify a real print, predict absolute deformation, or determine minimum safe thickness.

Digital near-term resource bill: existing computer and Python 3 standard library only; no purchase, physical printer, thermoplastic, live operation, or paid CAD needed. Incremental material expenditure for this computation is zero; computer/electricity and physical validation costs and time are unmeasured. Optional later noncritical conceptual assessment would require a common consumer material-extrusion printer, compatible ordinary material, measurement access and appropriately qualified supervision. No equipment availability assumed. Actual minimum useful feature, actual tolerance, printable shape, manufacturing time and cost are unknown; the chosen 0.5–2 mm values are not claimed realizable. Digital visualization or a nonprinted paper decoration is a free/low-cost alternative. Desktop AM cannot be inferred to achieve research-grade nanoscale features. No unsafe device or processing instructions.

## Reproducibility and evidence

Run the included Python 3 CODE.py and TEST.py by their full names in the same directory. All nine cases checked against an independent integral, plus exact scaling and example tests. This is internal mathematical QC of a modeled bound, not independently measured printed behavior or expert peer review.

Non-destructive Analysis of the Mechanical Properties of 3D-Printed Materials (2022), Euler–Bernoulli theory section, https://doi.org/10.1007/s10921-022-00854-5 ; freely accessible text https://pmc.ncbi.nlm.nih.gov/articles/PMC8854310/ . The established equation motivates this distinct fictional geometric sensitivity audit; no scientific novelty asserted.
