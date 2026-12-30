# Initially detachable tiles do not identify connected disassembly paths

**SHS release MMM-MAT-055 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-MAT-055 — 29 December 2026 — computational design methods note, SHS internal review completed; external disciplinary review pending.

Oh, Ko, Sprock, Bernstein and Kwon (2020), Part Decomposition and Evaluation Based on Standard Design Guidelines for Additive Manufacturability and Assemblability, NIST publication, https://www.nist.gov/publications/part-decomposition-and-evaluation-based-standard-design-guidelines-additive, discuss part decomposition as one response to some additive-manufacturing limitations. We isolate an abstract adjacency question rather than reproduce their guidelines or model a printer.

Choose six occupied square cells in a 3×3 grid, retain four-neighbor connected masks, and count full removal permutations whose every nonempty remainder is connected. Label each mask by number of individually removable initial cells. The calculation uses 84 potential masks, 48 connected. Count at most 720 orders per connected mask, and treat the last singleton removal as implicit. Independent reverse connected-set growth verifies counts.

| Initial removable count | Full orders (mask counts) |
|---:|---|
| 2 | 32 (8) |
| 3 | 60 (8), 72 (4) |
| 4 | 104 (8), 120 (4), 144 (8) |
| 5 | 192 (4) |
| 6 | 208 (4) |

Total 5,088 orders. Thus equal initial availability can conceal different numbers of globally permissible sequences. This is not a physical disassembly feasibility result; no collisions, fasteners, hidden connections, friction, tolerances, load, print orientation or material properties are modeled. Alternative constraints may remove some or all paths; a different lattice can alter counts. Falsifier: exact growth oracle differs, or physical constraints invalidate the adjacency proxy.

Immediate feasibility: run Python 3 on an existing computer; no printer or purchase needed, zero incremental software cost (existing electricity/hardware not priced). Six nominal virtual 2 mm square cells are illustrative; this is the minimum grid feature, not a printer minimum or tolerance. Actual tolerance, equipment/material/assembly cost, time and feature resolution unknown. No fabricated part, BOM beyond optional six benign decorative tiles, or physical validation. Free alternative is paper-grid mockup or computer-only analysis; no safety-critical or load-bearing proposal. Same-author distinct oracle, independent engineering review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-055-CODE.py
python3 MMM-MAT-055-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. NIST publication supports part decomposition context. Forward removal enumeration and reverse growth agree; no physical assembly/disassembly performance claim.
