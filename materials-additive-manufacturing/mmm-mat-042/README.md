# Corner-connected decorative masks can require additional material for edge connectivity

**SHS release MMM-MAT-042 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Digital additive-manufacturing preflight methods note — 2026-12-29.** Ideal square cells, no actual printed parts.

## Context
The University of Edinburgh HIPR2 [pixel connectivity reference](https://homepages.inf.ed.ac.uk/rbf/HIPR2/connect.htm) distinguishes edge and diagonal adjacency. The NIST-associated [design for additive manufacturing ontology](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925693) emphasizes process-dependent geometry/manufacturability constraints. Corner contact in an ideal planar grid has zero shared edge length; using diagonal adjacency can count shapes differently than requiring positive-length shared edges. This is only a digital design check, not a physical print or strength model.

## Methods
Enumerate all 4,368 unordered five-cell masks in a 4×4 grid. Retain masks connected under eight-neighbor adjacency, allowing corners. Count four-neighbor edge-connected components. Seek the minimum number of empty cells to add to achieve four-neighbor connectivity inside the same 4×4 box, keeping original cells. Enumerate additions by increasing size up to four. This suffices since an eight-connected spanning tree on five cells has four links; each diagonal link can be replaced by an orthogonal two-edge path using at most one additional cell inside the box. The independent bitmask flood oracle reverses the search: enumerate all four-connected supersets of sizes 5–9, update minimum sizes for eligible five-cell subsets, compare full histograms.

## Results
1,156 masks meet eight-connectivity, but only 244 of these meet four-connectivity without additions. Of 912 requiring additions, 600 need one, 300 need two and 12 need three. The number of edge-connected components does not alone determine added-cell count: three components may require one or two added cells, five components two or three. Each mask's grid area increase is 20%, 40% or 60% when one, two or three cells are added. These counts are exact for the stipulated family, not manufacturing yield or probabilities.

## Feasibility and scope
Existing computer and free Python suffice; no new equipment or material cost assumed for offline work, marginal electricity/time cost unknown. Each abstract square has side s and optional uniform symbolic thickness h; nominal added planar area is a s² and ideal added volume a s²h. Actual usable feature width, tolerance, bonding, layer thickness, extrusion width, material properties and cost depend on a separately qualified machine/material/design. Neither s nor h is a measured or recommended physical dimension. A free preflight can flag corner-only connectivity and show the modeled material increase needed to satisfy stronger graph adjacency. A later noncritical decorative validation would need accessible printer/slicer, ordinary filament and measurement equipment, none purchased, reserved or operated here. No medical, safety-critical or certified property claim; desktop additive manufacturing is not nanofabrication.

## Falsifier and reproduction
Independent reverse connected-superset census must match all histograms. The graph result does not establish printability: a continuous geometry or physical process can violate the simplified assumptions. Python 3 standard library. Same-author distinct mathematical oracles; independent scientific review pending.
