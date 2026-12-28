# Individual digital feature visibility does not guarantee joint visibility on a fixed grid

**SHS release MMM-MAT-014 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — digital miniaturization methods note, 2026-12-28. research note; not peer reviewed.

## Scientific context
The public review [Review of heterogeneous material objects modeling in additive manufacturing](https://doi.org/10.1186/s42492-020-0041-6) discusses voxel-based discretization of continuous geometry. [Moylan et al., An Additive Manufacturing Test Artifact](https://doi.org/10.6028/jres.119.017) motivates separate process characterization by actual measurement. Neither source supplies the synthetic grid parameters. We ask whether individually sampleable adjacent gap/web/gap intervals on a one-dimensional cross-section of a benign decorative label can all be represented at one common digital phase. This is a numerical representation diagnostic, not a manufacturing plan.

## Model and computation
Uniform sample pitch 8 artificial units; integer sample phase 0–7. Three adjacent half-open intervals [0,a), [a,a+b), [a+b,a+b+c), interpreted as void, solid, void respectively. Widths a,b,c each independently 1–8 artificial units. A feature is digitally represented if its interval contains at least one sample. All 512 triples and 4,096 phase cases. Exact integer enumeration counts complete joint visibility, including whether zero, some or all phases succeed. Independently construct residue sets modulo 8 for each interval; joint success set is their intersection. Every interval of positive integer width in this ensemble has at least one individually valid phase. The joint set can be empty because phases must be shared.

## Results
330 of 4,096 phase cases have all three represented, and 3,766 do not. 120 width triples have at least one successful phase, including only one with all eight; 392 have no joint phase. Example widths (1,1,1): each interval has its own phase (0,1,2 respectively), with no common phase. Widths (8,8,8) give one sample per feature in all phases. These counts assume integer boundary placement, half-open membership and point sampling; they are not measured error rates. A different continuous phase model, anti-aliasing/area sampling, adaptive mesh, finer grid or shifted feature boundaries would change the result.

## Feasibility and limits
Near-term demonstration uses an existing ordinary computer and free Python 3 standard library; no printer, hardware, consumables, reservations or purchases. Incremental material expense zero conditional on existing computer; electricity and operator time unmeasured, physical print costs unknown. The only numerical feature rule is digital under this model: a full pitch width ensures representation at every modeled phase; a narrower feature may appear or disappear. Actual minimum usable feature size, tolerance, material behavior, print orientation and equipment capability are unknown and require separately measured evidence. Desktop additive manufacturing is not research-grade nanofabrication. Free alternatives include inspecting multiple phase grids, a finer digital representation or manual residue checks. Proposed read-only pre-screen reports joint feature visibility rather than guaranteeing physical functionality. No physical instructions, critical structural applications or certified properties. Falsifier: residue-set oracle disagrees, or a full-pitch case loses a sample. No scientific novelty claim.

## Reproducibility
Run python3 MMM-MAT-014-CODE.py and python3 MMM-MAT-014-TEST.py. Three deterministic tests pass; no actual prints or expert peer review.
