# Rotation-dependent feasibility in paired miniature decorative footprint layouts

**SHS release MMM-MAT-047 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
MMM-MAT-047 | Materials and accessible additive manufacturing | Computational design note | 2026-12-29

## Question
Industrial AM packing literature distinguishes usable projection profiles from rectangular envelopes; e.g. the 2018 Rapid Prototyping Journal study [1] models alternative build orientations in single-layer nesting. We isolate a much smaller digital question: whether two copies of one connected five-cell shape can fit a 5×5 grid with or without quarter-turn rotation and a nominal one-cell edge separation. This is a geometric feasibility calculation for nonfunctional decorative paper/thermoplastic tokens, not a production packing recommendation.

## Method and results
Generate all edge-connected five-cell lattice shapes by adding adjacent cells, normalize translation and classify by rotations (reflections not equated). There are 18 one-sided pentominoes. Enumerate relative offsets and, where permitted, quarter rotations of the second copy. Require each union extent <=5 and no overlap (clearance c=0), or minimum pairwise cell-center Manhattan distance >1 (c=1). This excludes side-adjacent cells but allows diagonally touching corners: it is not a physical gap tolerance. Independent oracle enumerates all absolute placements on the board and excludes edge-adjacent cells by a discrete dilation.

| Constraint | Translation only | With quarter turns |
|---|---:|---:|
| No overlap | 18/18 | 18/18 |
| No side contact | 17/18 | 18/18 |

The T-shaped pentomino is the sole shape that gains feasibility in the tested no-side-contact condition. Its two copies fit with different orientations. This is a negative result for claiming that rotation is universally needed under the first constraint; adding a specific edge separation changes the feasible set.

## Cost, dimensions, limits and falsification
Reproduction needs a laptop or existing computer, Python 3 standard library, the scripts in this package, and seconds of local computation; incremental equipment/material purchase zero if computer available. Digital cell pitch arbitrary: for an illustrative common-scale mockup, 2 mm cells would give a 10×10 mm board and 2 mm nominal arms, not evidence of printability; thickness, XY tolerance, nozzle, material, slicing, corner separation, adhesion and printer availability all unknown. Paper squares or free vector drawing suffice for nonphysical verification. A desktop FFF test with ordinary suitable consumer thermoplastic would require an existing printer and measurement tool; consumption/time/prices unknown and no hardware procurement or live machine use authorized. No print was made, no certified property or nanofabrication claim. Independent board enumeration disagreement falsifies the digital result; measured dimensional deviation would constrain applicability. True physical clearance requires metric/Minkowski geometry, machine-specific measurements and independent qualification. The digital result does not guarantee a usable gap.

[1] "A new method for single-layer-part nesting in additive manufacturing", Rapid Prototyping Journal 24(5), 840–854 (2018), doi:10.1108/RPJ-01-2017-0008 (publisher abstract consulted). https://doi.org/10.1108/RPJ-01-2017-0008 ; accessed 2026-12-29.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-047-CODE.py
python3 MMM-MAT-047-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Publisher metadata and abstract for single-layer-part nesting verified; finite grid placement and alternate feasibility test agree without physical manufacturing assumptions.
