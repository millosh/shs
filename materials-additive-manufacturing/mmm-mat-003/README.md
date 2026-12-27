# Size-aware tessellation budgets for benign circular features

**MMM-MAT-003 · Computational manufacturing methods note · v0.1.1 · 2026-12-27**

AI-assisted Mira/MMM research. CAD geometry only, no printer run or measurements.

## Question and motivation

Curved solid geometry is often approximated by triangles during mesh export. FreeCAD's documentation distinguishes mesh deviation and visual faceting, and trCAD explains polygonal approximation. We ask how fixed facet count and fixed absolute radial budget compare when shrinking a circular feature. This is an ideal geometry study, not a measured resolution limit or claim that a CAD tolerance is achievable by a desktop printer.

## Methods

A regular n-sided polygon inscribed in a circle of radius r lies within the circle. Maximum radial deficit is at a side midpoint: e=r(1-cos(pi/n))=2r sin^2(pi/(2n)). For r=(1,2.5,5,10) mm and stipulated e limits=(0.01,0.025,0.05) mm, enumerate n=3,...,1000 until the inequality is met, and compare with fixed n=32. Independent Cartesian endpoint-midpoint norm verifies minimality (n passes and n-1 fails). For an ideal capped prism with n sides and each planar cap triangulated without a central vertex, there are 2n+2(n-2)=4n-4 triangles. A hypothetical binary STL size is 84+50(4n-4) bytes; actual exports may use different triangulations. In particular, trCAD documents a minimum of 16 sides for a circle; the smaller theoretical polygons here are not claims about what trCAD exports. No solid file was generated.

## Results

| Radius (mm) | Sides at 0.01 mm | Sides at 0.025 mm | Sides at 0.05 mm |
|---:|---:|---:|---:|
| 1 | 23 | 15 | 10 |
| 2.5 | 36 | 23 | 16 |
| 5 | 50 | 32 | 23 |
| 10 | 71 | 45 | 32 |

At 0.025 mm budget, the 1 mm radius example uses just 15 sides (ideal 2,884 bytes) versus 45 at 10 mm (8,884 bytes). Fixed 32 sides passes 8 of 12 modeled radius/budget pairs, failing four; at radius 10 mm it has 0.048152733 mm sagitta. At 1 mm radius its deficit is 0.004815273 mm. An absolute deviation allocation permits less mesh complexity for smaller radii. This is opposite to claiming physical miniaturization is easier: the physical error fraction can grow as size shrinks. All 12 minima independently checked.

## Near-term feasibility and resources

Zero new materials, equipment or purchases for the computation. Python 3 standard library, an existing computer and optionally FreeCAD (open-source CAD) suffice for a future visual geometry comparison. The smallest modeled diameter is 2 mm; 0.01–0.05 mm are *stipulated mesh budgets*, not printer tolerance or minimum physical feature sizes. Printer, slicer, nozzle, layer height, polymer, calibration and measurement resources are unknown; physical print time and incremental cost unknown. The simple bytes estimate concerns only the file representation, not material use or energy. No printer assumed, no fabrication performed. A benign decorative circle or software-only mesh is a possible non-safety-critical use.

## Limitations and falsifier

Regular inscribed polygons and ideal circle radius are assumed; mesh orientations, noncircular geometry, slicer operations, anisotropy, shrinkage, extrusion width and mechanical fit may dominate. Actual CAD mesh may have nonuniform facets and additional triangles; physical precision cannot be inferred. A measured mesh whose maximum radial deficit exceeds the stated bound would falsify applicability of the assumed regular-inscribed model, while comparison with actual printer measurements would test a separate physical model. Do not use for mechanical safety, medical or electrical parts. The alternative is analytic CAD geometry or a measured export tolerance rather than increasing tessellation indefinitely.

## Reproducibility

Python 3, MMM-MAT-003-CODE.py and MMM-MAT-003-TEST.py. Three tests, independent Cartesian midpoint calculation, deterministic replay exact. No material property, manufacturing certification, or research-grade nanofabrication claim.

## Sources

- FreeCAD documentation, "Export to STL or OBJ," mesh deviation section, https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Export_to_STL_or_OBJ.md (accessed 2026-12-27).
- trinckle trCAD, "Tesselation," https://docs.paramate.trinckle.com/trcad/page_tesselation.php (accessed 2026-12-27). Geometric motivation, not a printer resolution benchmark.

Independent expert review pending.

## SHS publication record

**MMM-MAT-003 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
