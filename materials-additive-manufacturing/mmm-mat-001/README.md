# Geometry before new hardware: a planar miniaturization bound for a benign printed frame
**MMM-MAT-001 | 27 December 2026 | v0.1.1**

**Article type:** Computational geometric feasibility note, AI-assisted Mira/MMM research. An unprinted passive frame; not externally peer reviewed, no measured material or printer properties.

## Abstract
Uniform geometric reduction can make a component's wall thinner than a nominal printable feature. We compare uniform in-plane scaling with a wall-preserving redesign under an illustrative desktop material-extrusion constraint. For a square frame originally 20 mm wide with 1.8 mm wall thickness and a stipulated 2 mm aperture minimum, a two-perimeter wall threshold of 0.9 mm bounds uniform reduction at 10 mm outer width, whereas retaining the wall while changing proportions permits a 3.8 mm geometric bound. This is an exact necessary-condition model, not a demonstration that a particular printer can fabricate or use such a part.

## Background and practical motivation
A low-resource path to miniaturization is to distinguish unavoidable manufacturing dimensions from dimensions that can be changed without losing a specified modest function. Prusa's design guidance identifies approximate 0.45 mm extrusion width in its cited 0.4 mm nozzle configuration and approximate wall dimensions for one to four perimeters [1]. It also explains that fit depends on calibration, settings, geometry, orientation and material. These values are manufacturer design guidance for a specified example; not universal capability, measured tolerance, mechanical qualification or advice to print a particular part. We adopt the width as a hypothetical constraint rather than assume a printer is available.

## Methods
An invented, passive square frame has outer side L0=20 mm, wall T0=1.8 mm and constant vertical height H=2 mm. Its aperture A0=L0−2T0=16.4 mm. The design has no structural, medical, electrical, containment or safety function. Let w=0.45 mm be the reference nominal path width; require wall thickness t≥kw with k in {1,2,3,4}. Independently stipulate aperture minimum a=2 mm for the model, not as a printer's resolution or intended fit. The first design uniformly scales the in-plane coordinates by s, so s≥max(kw/T0,a/A0). A wall-preserving redesign chooses t=kw, L=2t+a. The ideal solid volume with fixed height is V=H[L²−(L−2t)²]. Ignore slicer path semantics, corner radius, gaps, supports, first-layer distortion and load; the second design changes aspect proportions rather than preserving original geometry. Arithmetic is exact rational.

## Results
| Nominal perimeters | Wall threshold (mm) | Uniform bound (mm) | Wall-preserving bound (mm) |
|---|---:|---:|---:|
| 1 | 0.45 | 5 | 2.9 |
| 2 | 0.90 | 10 | 3.8 |
| 3 | 1.35 | 15 | 4.7 |
| 4 | 1.80 | 20 | 5.6 |

At two perimeters, the ideal fixed-height baseline volume is 262.08 mm³, uniformly reduced volume 65.52 mm³, and wall-preserving volume 20.88 mm³ (about 7.97% of baseline, about 31.87% of uniform). These are geometric volumes, not measured filament savings, mass, cost, time or proof of printability. All three tests passed, including independent area by four nonoverlapping rectangular strips, the exact two-perimeter values and threshold replay.

## Feasibility, resources and limitations
The computation itself requires only a Python 3 environment, no printer, material or additional purchases. Generating an ideal geometry has zero model-specific material consumption. A physical study would require access to a calibrated compatible printer, existing benign filament, appropriate dimensional measurement and permission; incremental material/cost/availability are unknown. Changing material alone cannot remove the specified geometric wall bound; real admissible features depend on process, material-dependent shrinkage and stability, as well as intended function. Neither the 2 mm opening nor any listed bound is guaranteed to print correctly, and there is no measured strength, fit, durability, quality, or precise cost estimate. One alternative is a smaller nozzle or another process, which could change constraints but introduces hardware and qualification requirements; another is simplification or assembly from existing components. The model is intentionally not a fabrication procedure. A mathematical falsifier is an independent geometry computation contradicting the threshold or volume formula. A practical falsifier of its usefulness would be a suitably authorized, benign measurement campaign showing the redesign cannot meet independently specified dimensions or function under the assumed resources. Further study should quantify tolerance and material dependence from accessible public measured results before any physical claim.

## Reproduction
```sh
python3 mat_001.py
python3 test_mat_001.py
```
No external dependencies or hardware access.

## Reference
1. Prusa Knowledge Base, Modeling with 3D printing in mind, sections on thin walls/minimum feature size and tolerances. https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135 (consulted 27 December 2026).

## SHS publication record

**MMM-MAT-001 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
