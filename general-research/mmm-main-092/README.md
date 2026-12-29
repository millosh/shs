# Equal facility centroids and bounding spans do not identify worst-case grid proximity

**SHS release MMM-MAIN-092 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Methods note; synthetic geography. UCGIS GIS&T Body of Knowledge, Modelling Accessibility (https://gistbok-ltb.ucgis.org/current/concept/AM-05-044), distinguishes locations, destination opportunities and costs of travel. OECD, The geography of services and accessibility (https://www.oecd.org/en/publications/getting-to-services-in-towns-and-villages_df1e9b88-en/full-report/component-5.html), separates proximity and network-time accessibility. We isolate a toy proximity question, not a service location recommendation.

On a 5×5 uniform demand grid, choose four distinct facility sites. Define maximum distance to the nearest site under unit Manhattan distance, and summarize layout by centroid (coordinate sums / 4) and exact bounding coordinates. Enumerate all 12,650 subsets. Direct distance computation and independent multi-source grid wavefront agree. Of 1,990 summary classes, 1,020 have different covering radii; maximum spread three grid units. For centroid (1.5,1.5) and bounding box [0,3]², four corner sites have radius 2 while four anti-diagonal sites have radius 5. The full histogram is in the result JSON.

The summary preserves center and extent but not placement; maximum distance differs from average or threshold access, transport network times, capacity, demand-weighted coverage and service quality. Equal weights, uniform travel cost and fixed site count are stipulated, not empirical. Falsify by enumerating a contradictory radius or class count under these definitions. A practical offline spatial-reporting QC could retain point sets or certified threshold-specific coverage rather than centroid alone. No actual location, maps, individuals, transport or operational allocation. Standard-library reproducibility and alternate same-author oracle; SHS internal review completed; external expert review pending. No scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-092-CODE.py
python3 MMM-MAIN-092-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. UCGIS modelling accessibility and OECD transport accessibility confirmed; checked 25 choose 4 = 12,650, and the two stated witness layouts' distances 2 and 5 on the 5×5 grid.
