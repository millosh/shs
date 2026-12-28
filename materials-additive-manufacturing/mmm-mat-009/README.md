# Fixed wall thickness erodes ideal hollow-volume savings at miniature scale

**SHS release MMM-MAT-009 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAT-009 | Benign materials geometry note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

An open-top abstract decorative cuboid with fixed nominal wall and bottom thickness consumes an increasing fraction of a solid reference as the outer dimension shrinks. In 12 idealized geometry cases, eight have shell volume exceeding half the solid reference. At hypothetical wall 1 mm, an outer 4-mm cube retains 81.25% of solid volume, compared with 50.78% at 8 mm and 36.34% at 12 mm. Exact geometric and independent voxel checks quantify a preliminary material-accounting limit, not a tested print, manufacturable geometry, performance prediction or filament consumption estimate.

## Background and question

Design-for-additive-manufacturing literature discusses wall thickness and process constraints, which differ across processes and geometry. We ask what happens to relative ideal material saving under miniaturization when an assumed wall cannot shrink proportionally. An abstract open decorative notch/block is a simple volume-accounting model, not a pressure vessel, functional enclosure, load-bearing object, safety-related part or print design.

## Methods

Assume an exterior cube of side L, with an open rectangular void occupying (L−2t)×(L−2t)×(L−t), t representing equal ideal side wall and bottom thickness, 0<t<L/2. Reference solid volume V=L³; void volume U=(L−2t)²(L−t); shell fraction f=(V−U)/V=1−(1−2t/L)²(1−t/L). This is an ideal geometry with no features, tolerance, supporting material, path or process model. Compare four nominal values L=4,6,8,12 mm and three hypothetical wall values 0.5,1,1.5 mm. These are illustrative computational units, not recommendations or confirmed printer capabilities. Exact fractions are evaluated. A separate occupancy oracle counts cells in an exact aligned 0.5-mm mathematical grid with occupied base or border; this is not a printer resolution or toolpath.

## Results

| L (mm) | Wall 0.5 mm | Wall 1 mm | Wall 1.5 mm |
|---|---:|---:|---:|
| 4 | 50.78% | 81.25% | 96.09% |
| 6 | 36.34% | 62.96% | 81.25% |
| 8 | 28.22% | 50.78% | 68.26% |
| 12 | 19.47% | 36.34% | 50.78% |

Eight cases exceed 50% of fully solid reference volume. With 1-mm hypothetical wall, volumes for L=4 and 8 are respectively 52 versus 64 mm³ and 260 versus 512 mm³. Thus absolute volume declines but relative shell fraction increases as L shrinks at fixed t. If t scales proportionally with L, the fractional saving remains identical. This is exact for ideal cuboids; the threshold 50% is a descriptive comparison, not an acceptance criterion for a real object.

## Interpretation, alternatives, assumptions and falsifiers

The modeled void and shell volume do not establish printer-specific material consumption: infill, layer path, support, corners, bead width, shrinkage, adhesion, waste, warping, surface finish, and printing time are omitted. A thin shell may fail entirely, and an infilled solid reference is not a fully dense theoretical reference. Alternative geometries, nonuniform walls, flat decorative markings, or paper/digital representation may reduce resource use; no part is designed or prescribed. A preliminary digital comparison may screen proposals before physical validation; no real manufacturing decision. Falsifier: independent cell enumeration contradicts exact calculated volume, or actual measured production departs from ideal geometry. Any material property, minimum achievable wall, tolerance, actual feature size, real mass and cost require independent evidence.

Near-term resource bill: existing computer and Python standard library only; no physical materials, hardware, printer, reservations or purchase. Digital calculation has zero additional material cost; computer and service cost unmeasured. If an owner later separately qualifies a benign physical illustration, ordinary compatible thermoplastic and consumer desktop material-extrusion equipment, free design software and dimension/weight measurement capability would be required; these are assumptions only. Actual minimum feature and tolerance, printer time, price, energy, waste and physical feasibility remain unknown. Paper or digital decoration is a free/low-cost alternative. Desktop material extrusion is not nanoscale fabrication. No machine instructions, certified material properties, critical uses or safety claims.

## Reproduction and sources

Python 3 standard library; all 12 cases independently checked by counting occupied cells, plus scale/monotonicity and example tests. Internal exact computation is not expert peer review or measured material behavior.

- Olaf Diegel, Axel Nordin, Damien Motte (2019), A Practical Guide to Design for Additive Manufacturing. https://doi.org/10.1007/978-981-13-8281-9
- Public institutional-repository text, Design for AM, material-extrusion wall discussion, https://pureadmin.unileoben.ac.at/ws/portalfiles/portal/9588842/A_guide_to_additive_manufacturing.pdf#page=116 . Process-specific guidance motivates qualification; no guide specifications are adopted as real capability.
The geometric formula is elementary and the bounded fixture is constructed, not claimed scientifically novel.
