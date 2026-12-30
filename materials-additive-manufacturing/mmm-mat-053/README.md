# Equal digital volume, exposed area and bounding box can conceal minimum orientation contact

**SHS release MMM-MAT-053 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MAT-053 — 29 December 2026 — noncritical virtual geometry methods note; SHS internal review completed; external disciplinary review pending.

NIST's Material Extrusion overview (https://www.nist.gov/additive-manufacturing/material-extrusion) describes layerwise construction and the relevance of process measurements; this is not empirical printing. Enumerate all six-voxel, face-connected subsets of the 2x2x3 integer box spanning all axes. Define exposed face count as faces adjacent to no voxel; define minimum contact as the least count of voxels on an extreme coordinate plane across six axis-face orientations. This is digital base-plane contact incidence, not adhesion, stability, strength, support feasibility or physical resolution.

Of 304 eligible masks, 120 have 24 exposed faces (all minimum contact one). Of 184 with 26 exposed faces, 160 have minimum one and 24 have minimum two. Equal volume, bounding box and exposed area do not fix this orientation property in the second class. A separate oracle computes exposed faces as 6V−2E from pair adjacency and independently checks connectivity and plane incidence. Other metrics, such as maximum contact, simulated support needs, or actual slicer behavior, may differ. Falsifier: alternate exact enumeration disagrees.

Present resource list: ordinary computer and free standard Python, no material or printer, no physical BOM; finite 924 masks before filtering. Illustrative 2 mm cell pitch gives 4x4x6 mm outer box; nominal one or two contact cells correspond to 4 or 8 mm², not measured contact. No minimum printable feature or tolerance known; nozzle, material, orientation, calibration, and actual cost/time unspecified. Virtual CAD/grid analysis free of incremental hardware purchases is the near-term option. Optional future noncritical decorative comparison would require authorized ordinary consumer printer, compatible safe material and measuring tool, and separate process qualification; no print procedure or task reservation. Desktop material extrusion is mature but this is not research-grade nanofabrication. No use for safety-critical parts. Same-author calculation check and SHS internal review completed; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-053-CODE.py
python3 MMM-MAT-053-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. NIST material extrusion overview supports layerwise construction and measurement context; alternate connectivity and face-incidence counts agree. No adhesion, printability or physical performance claim.
