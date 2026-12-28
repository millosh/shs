# When a replaceable miniature label saves material: an ideal volume break-even model

**SHS release MMM-MAT-007 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAT-007 | Materials and accessible additive manufacturing methods note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

A reusable core with a replaceable decorative label may reduce cumulative manufactured material volume, but interfaces can erase the gain. An exact model of 72 parameter cases and nine replacement workloads shows positive volume savings in 418 of 648 cases, ties in 12 and negative savings in 218. Positive savings require reusable core volume exceeding per-insert overhead, followed by sufficient replacements. The computation uses no printer, material specimens or actual geometry; it is a zero-additional-cost digital precheck, not measured print yield, physical validation or life-cycle assessment.

## Background

Modular product design can enable replacement of parts rather than whole products, yet excessive or poor interfaces can compromise the advantage (Enhancing end-of-life sustainability through modularity and interface design in product development, 2025). Additive manufacturing makes diverse small noncritical shapes conceivable but feasibility depends on material, shape and available manufacturing process (van Oudheusden dissertation). A purely volumetric criterion can screen some proposals before considering desktop printing versus much finer research fabrication. It cannot establish either capability or sustainability.

## Methods

Consider a benign tabletop decorative label token, not intended for safety-critical or load-bearing use. Let B be reusable core volume, C its label face volume, g fixed interface overhead for the core, h interface overhead per replaceable label. All are ideal cubic millimetres of manufactured material, not exterior bounding box volume. Assume an initial token and k replacements of its face, no core failures and no other loss. For a monolith cumulative volume M=(k+1)(B+C); for modular construction N=B+g+(k+1)(C+h). Difference M−N=k(B−h)−g−h. If B>h then the smallest integer k with strict saving is floor((g+h)/(B−h))+1; otherwise there is no strict saving for nonnegative overhead. The case B=h=g=0 is outside the grid but yields equality. The grid combines B=20,40,80; C=10,20; g=0,5,10; h=0,5,20,40; k=0,…,8. Cases are equally enumerated; not a probabilistic workload model. Independent check accumulates individual manufacturing events and verifies the threshold by finite explicit search to 100 (all positive thresholds in the fixture occur within eight).

## Results

| Result | Count |
|---|---:|
| Parameter cases | 72 |
| Workload cases | 648 |
| Strict savings | 418 |
| Equal | 12 |
| More material for modular design | 218 |
| Parameter cases with any strict saving | 54 |
| Parameter cases with strict saving by k=8 | 54 |

Example B=40,C=10,g=5,h=5: at k=0 a modular token consumes 60 versus 50 ideal mm³, at k=1 it consumes 75 versus 100, and saving is 25 ideal mm³. C cancels algebraically from savings, though it affects total consumption and percentage. When B=20 and h=20 a nonnegative overhead prevents strict savings regardless of replacement count. The supplied results enumerate every case.

## Near-term feasibility and resources

Digital calculations use Python 3 standard library, an already available computer, no new hardware, no physical materials, no paid CAD or slicer, no printing. Approximate *additional expenditure for this computation* is zero, exclusive of pre-existing computer/electricity/service costs (unmeasured). For eventual conceptual physical validation a common consumer desktop material-extrusion printer, existing compatible ordinary thermoplastic, ideally a free CAD/slicer, and a dimension/volume measurement method would be required. No printer ownership is assumed. No geometry, filament quantity, nozzle, minimum feature, tolerance, printer time, interface durability, density, waste, measured energy or monetary price is established. These are unknown and must be qualified with actual benign parts and equipment before use; volume alone cannot prescribe a feature size. A paper label on a reused existing object or a digital label is a free/low-cost alternative, not covered by the volume model. This construction is desktop-scale conceptual design, not a claim of nanofabrication resolution or certified material properties.

## Interpretation, assumptions, alternatives and falsifiers

This is an accounting screen: it could reject a modular idea even before CAD where overhead dominates. Alternate assumptions include core failure, multiple face types, reusable interfaces, failed prints, different densities, supports, packaging, or partial instead of whole replacement; these change the equations. Cumulative material input is neither product waste nor environmental impact; life-cycle energy, recycling and logistics are excluded. A falsifier is disagreement with the independent event ledger, or real repeated replacement that incurs overhead/core failures invalidating the idealized inequality. A physical measurement could test the assumptions but no device is produced or prescribed. No safety-critical, medical or hazardous processing application is considered.

## Reproducibility and sources

Run Python 3 code and three independent-check groups included alongside this manuscript. These compare event-by-event volume, threshold and worked cases. Internal checks are not expert peer review or empirical print validation.

- Enhancing end-of-life sustainability through modularity and interface design in product development. Proceedings of the Design Society (2025). https://www.cambridge.org/core/journals/proceedings-of-the-design-society/article/enhancing-endoflife-sustainability-through-modularity-and-interface-design-in-product-development/15AB7374508B4B9CFD6978127BE03372 .
- van Oudheusden, dissertation on additive manufacturing of plastic consumer-product spare parts, Delft University of Technology, public institutional repository text. https://pure.tudelft.nl/ws/portalfiles/portal/258455375/vanOudheusden_BNW-def_Final.pdf . This source motivates qualification of manufacturing capabilities; no measurements are imported. The volume model and fixture are independently constructed here; scientific novelty is not asserted.
