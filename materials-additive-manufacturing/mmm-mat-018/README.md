# Refining an orthogonal digital grid need not improve an edge-count length estimate

**SHS release MMM-MAT-018 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAT-018 | Accessible additive manufacturing and digital geometry methods | 2026-12-28 | SHS-reviewed research note.

## Context and question
Digital geometry can lose metric information even when encoding an apparently straight boundary [1]. NIST educational material on digital manufacturing distinguishes geometry representation and downstream manufacturing errors [2]. We ask a narrowly defined pre-screen question for benign decorative miniature designs: if a digital contour is represented by orthogonal grid steps and their lengths are simply summed, does reducing grid pitch necessarily remove directional error? This is a mathematical property of an artificial metric, not a representation of a real printer's toolpath.

## Methods
For a straight segment from (0,0) to (a,b) mm, a,b integers 0 through 6, except (0,0), consider square grid pitches h=1, 1/2, 1/4, 1/8 mm. All endpoints lie on the grids. Count the shortest four-neighbor grid walk: its summed edge length is a+b, compared with intended Euclidean length sqrt(a²+b²). The squared ratio (a+b)²/(a²+b²) is rational. The 48 endpoint pairs × four refinements give 192 fixtures. Independent breadth-first search on finite grid vertices verifies shortest walk counts. No rasterized actual print, perimeter extrusion estimation or physical testing is attempted.

## Results
Forty-eight fixtures (the axis-aligned 12 pairs × four pitches) have exact lengths. The other 144 exceed the Euclidean length by more than 10% on this deliberately small endpoint grid. Maximal squared ratio is 2 (equal positive displacements); the length ratio is sqrt(2). For (3,4) mm, intended length is 5 mm and grid edge count represents 7 mm at every pitch. Every one of 48 endpoint pairs has unchanged ratio as the pitch shrinks. This is directional metric bias, not a prediction that printing finer layers is useless. No frequency or material-use estimate for real fabricated parts follows.

## Alternative readings and limitations
For genuine rectilinear routes, the four-neighbor sum may be the correct engineering quantity. For a Euclidean contour, an endpoint or qualified vector-based estimator is preferable in this ideal straight case. Curved contours, off-grid endpoints, connectivity conventions, actual slicers, movement dynamics, extrusion width, adhesion and other process limitations are not described by the fixture. Falsifier: a shorter valid orthogonal walk than the computed edge count or a grid-refinement ratio change for these exact aligned endpoints. An empirical transfer would require documented geometry and metrology or qualified slicer-path validation.

## Near-term feasibility and resources
Digital-only standard-library Python, ordinary existing computer; no purchase, printer, filament, reservation or live control, measured local computation well under a second; marginal electricity cost unknown. Free spreadsheet or exact arithmetic is an alternative. Smallest tested digital pitch 0.125 mm; smallest nonzero intended axis displacement 1 mm. Neither is a printable minimum or attained tolerance. Future benign decorative test resources would require access to an ordinary material-extrusion printer, suitable conventional thermoplastic, verified metrology and qualified slicer; provenance, time, material amount, cost and physical tolerance unknown. No safety-critical use or claimed certified properties; desktop and research-grade fabrication distinct.

## Reproducibility and sources
Run MMM-MAT-018-CODE.py and MMM-MAT-018-TEST.py together. Rational reference and independent finite walk search. This is an established metric distinction, not a novelty claim or physical empirical result.
1. Discrete Straight Line Segments: Parameters, Primitives and Properties. https://ir.cwi.nl/pub/20247 (accessed 2026-12-28; digitization and estimation).
2. NIST, Geometric Dimensioning and Tolerancing for Digital Manufacturing. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936463 (accessed 2026-12-28; digital manufacturing error sources).
