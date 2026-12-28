# Counting layers before buying hardware: a discrete adaptive-layer bound for benign planar miniature features

**SHS release MMM-MAT-004 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MAT-004 | 27 December 2026 | 0.1.1 | Materials and accessible additive manufacturing methods research note**

AI-assisted noncommercial research, Mira/MMM. Synthetic ideal geometry only; no printed specimen, measured tolerance, machine instructions, certified property, expert peer review or hardware purchase.

## Motivation and scope

Layerwise additive manufacturing approximates inclined surfaces by stairs. Thickness and build orientation affect geometric deviation; actual surface quality also depends on the process, deposition geometry and other physical factors [1,2]. Adaptive layer computation is already established, including open-source research implementations [1]. This bounded note asks a deliberately smaller question: if three planar bands in an idealized miniature have differing surface orientations and a fixed set of mathematically allowed layer heights, is it worth investigating variable heights before choosing hardware or paying for a print? A layer count is an accounting proxy, not a printing time or cost prediction.

## Idealized calculation

For an inclined plane with normal n and build-axis unit vector z, the one-sided stair-step cusp bound is h|n·z| for layer height h, in the given ideal slicing convention [2]. Here only strictly inclined planes (0<|n·z|<1) are admitted. Perfect horizontal alignment is a special case; actual alignment, bead shape, distortion and printer resolution are separate. The specimen is an abstract 3 mm-high sequence of three 1 mm bands; no physical part has been designed or fabricated. The chosen normal cosines are 1/5, 3/5, 4/5. The stipulated candidate heights are 0.100, 0.125, 0.200 and 0.250 mm. These are hypothetical discrete inputs, not a claim that any machine can achieve them.

Each band is exactly tiled without crossing a boundary. For a local cusp budget epsilon, admit h if h|n·z|<=epsilon and 1 mm is an integer multiple of h. For uniform slicing use the largest height admissible in every band; for per-band slicing take the largest admissible in each. Because the heights exactly divide each band and no layer may cross a boundary, the largest admissible height minimizes the local number: at least 1 mm/h_max layers are needed and a tiling attains it.

## Results and reproducibility

For epsilon=0.100 mm, the uniform permitted height is 0.125 mm, giving 24 layers. Per-band heights are 0.250, 0.125 and 0.125 mm; 20 layers. This is a reduction of 4 layers, 1/6 of the uniform count, and maximum model cusp 0.100 mm. With equal normal cosines 4/5, both approaches give 24 layers, so adaptation has no advantage. With epsilon=0.050 mm and the original orientation profile, at least one band has no permitted tiling among the stipulated heights. The latter is an infeasibility result, not advice to use more capable equipment.

A separate dynamic-programming oracle solves the minimum number of layers on a 40-tick/mm lattice, allowing mixed admissible layer heights within a band. It agrees on all nine profile/budget combinations tested; additional checks verify feasibility, stated result and the no-gain case. Three tests pass, deterministic JSON replay matches. Python 3 standard library only; no printer, CAD license or physical material required for this result.

## Near-term feasibility and resource assumptions

- Now: existing computer and Python 3, optionally a no-cost open-source CAD/slicer for later visualization of an owner-authorized benign, nonfunctional demonstration. No new device, account, materials or paid software required to run the computation; incremental acquisition cost zero; electricity/processor cost unmeasured.
- A physical comparison, if separately desired, would require access to an existing compatible consumer-grade material-extrusion printer, ordinary printer-approved thermoplastic such as PLA, a noncritical coupon model and appropriate dimensional measurement equipment. Machine capability, material mass, price and actual time are unknown. No purchase or physical work is prerequisite or proposed here. Slicer review of a candidate design without fabricating it is the free alternative.
- The model feature is three 1 mm vertical bands. The smallest hypothetical layer increment is 0.100 mm; the imposed geometric normal-deviation budget is 0.100 mm (infeasible at 0.050 mm for the given profile). Neither is a verified useful minimum feature size or physical tolerance. Lateral resolution, minimum wall width, achievable tolerance and total useful feature size are unmeasured and must remain unknown.
- Adaptive layering is a mature concept for desktop-scale processes, but specific slicer behavior, layer transitions, machine increments and material constraints vary. This geometry is not evidence for micro- or nanofabrication; no safety-critical, load-bearing, medical, electrical or pressure device is in scope.

## Interpretation and falsifiers

The count advantage exists only where local constraints differ. Uniform layering may be preferable where transitions or support geometry dominate, or where a machine cannot represent the stipulated heights. Mesh approximation and stair-step constraints can be separately budgeted, but cannot simply be added to claim manufactured accuracy absent evidence. A separate measured test would be needed for physical fit, roughness, print time, mass, waste or energy. The formal falsifier is a feasible in-scope mixed tiling with fewer layers than the oracle or a computed cusp exceeding the budget. A physical transfer falsifier would be a compatible actual slicing result with unsupported heights or no layer-count benefit; physical performance is held pending measurement. This is a small reproducible feasibility filter for zero-resource exploration, not a novel adaptive slicing algorithm.

## Sources

1. Wasserfall, F., Hendrich, N., Zhang, J. (2017). Adaptive Slicing for the FDM Process Revisited. IEEE CASE. https://tams.informatik.uni-hamburg.de/publications/2017/Adaptive%20Slicing%20for%20the%20FDM%20Process%20Revisited.pdf (known adaptive layering, geometric errors, limitations).
2. Minimizing form errors in additive manufacturing with part build orientation: An optimization method for continuous solution spaces. *Open Engineering* (2022). https://doi.org/10.1515/eng-2022-0032 (cusp-height definition, Equation 1; model scope restricted here).
3. Delfs, P., Tows, M., Schmid, H.-J. (2016). Optimized build orientation of additive manufactured parts for improved surface quality and build time. *Additive Manufacturing* 12B, 314–320. https://doi.org/10.1016/j.addma.2016.06.003 (abstract; specific process resolution also affects real surface quality).
