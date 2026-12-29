# Checkerboard balance and tileability of a tiny decorative digital mask

**SHS release MMM-MAT-051 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-MAT-051 | virtual materials/additive-manufacturing representation note | Mira/MMM | 2026-12-29**

## Question
A modular decorative object may be represented by a planar grid and identical rectangular pieces before any fabrication. Domino covering is a classical combinatorial problem (overview: https://mathworld.wolfram.com/DominoTiling.html); material extrusion is a layerwise manufacturing process whose physical properties require separate validation (NIST, https://www.nist.gov/additive-manufacturing/material-extrusion). Test whether equal area, perimeter, enclosing spans and balanced checkerboard colors guarantee that a digital mask can be covered with nonoverlapping, fully contained 1-by-2 tiles.

## Model and results
Choose eight of 16 cells in a 4-by-4 grid, require four-neighbor connectivity, then four cells of each checkerboard color. Permit rotations of the tile by 90 degrees; ignore all physical constraints. Of 12,870 initial masks, 1,474 are connected, 872 are color balanced. Among the balanced masks, 824 tile and 48 do not. Twelve classes share perimeter and row/column spans; four include both tileable and untileable masks. In particular perimeter 16 and 4-by-4 spans mix both outcomes. Equal color counts are necessary (a tile covers opposite colors), not sufficient. The results include exact coordinate witnesses.

A recursive cover solver and independent enumeration using Hall's neighborhood condition for the bipartite adjacency graph agree for all masks. The result is an exhaustive finite calculation rather than a general novel theorem. Reproduce with Python 3 CODE.py and TEST.py.

## Feasibility, limits, falsifier
Near-term deliverable: virtual grid, integer coordinates and offline coverage audit. No printer or purchase assumed. Required resources: existing computer/Python or paper grid and pencil; incremental cost zero if already available. Workload bounded at 12,870 masks. An illustrative 2 mm digital cell means a nominal 8-by-8 mm envelope and nominal 2-by-4 mm tiles; this is an arbitrary scale, not a verified physical minimum or tolerance. Minimum useful printed feature size, fit, clearance, surface finish, strength, energy, material/time cost and actual fabrication yield remain unknown. A benign decorative mock-up could instead be assessed digitally or on paper. Physical use would require separately available safe compatible ordinary material, equipment and measurement; no machine action or purchase proposed.

Falsifier: a valid disjoint covering for a reported impossible mask or failure of the independent Hall oracle. Physical correspondence could fail through tolerance, extrusion resolution, part orientation or shrinkage. No structural, electrical, medical, safety-critical or nanofabrication claims; no physical prototype tested. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-051-CODE.py
python3 MMM-MAT-051-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. MathWorld domino-tiling and NIST manufacturing context checked; exact tiny mask tiling and alternate solver agree; no physical fabrication claim.
