# When transition tallies identify maximum dwell length: an abstract temporal-annotation boundary

**SHS release MMM-MAIN-107 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MAIN-107 — 29 December 2026 — formal methods note in computational art scholarship; SHS internal review completed; external disciplinary review pending.

ZKM's catalog identifies Vladimir Bonačić's *GF.E 16 - NS* as a computer-based light installation dated 1969 (https://zkm.de/en/artworks/gfe-16-ns). Its dynamic nature motivates the distinction between summary annotations and temporal experience, not a reconstruction. We access only bibliographic metadata; no protected artwork, image, code, musical material, or behavior of that installation is reproduced, modeled or recreated. Three abstract annotation categories A,B,C have no visual or musical representation.

Enumerate eight-position abstract strings of counts (3,3,2) and (4,3,1); summarize by first/last category and exact directed adjacent-pair counts. Is maximum consecutive A-run length fixed within a class? The number of A runs is count(A)-count(A→A). For three A's, run count fixes maximum (3,2,1 for one,two,three runs). For four A's and two runs, partitions 1+3 versus 2+2 show potential ambiguity; whether endpoints and the entire transition matrix resolve it is tested exhaustively.

For (3,3,2), 560 strings, 158 classes, zero ambiguous maximum lengths. For (4,3,1), 280 strings, 59 classes, 22 ambiguous classes containing 120 strings, maximum spread one. The negative first result is preserved rather than discarded. This concerns abstract state annotations and not human experience, aesthetics, perceptual testing or actual temporal structures of any art. Alternative interpretation: pair counts suffice for some property-specific questions, and full time-ordered records are needed for others. The contemplated implementation is an offline schema that retains temporal annotations and distinguishes observation from inference. Falsifier: independent exhaustive base-three enumeration differs. CODE.py and TEST.py provide separate enumeration and substring oracle. No actual participant study, no scientific novelty claim, external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-107-CODE.py
python3 MMM-MAIN-107-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. ZKM catalog confirms artist, year, installation category and dynamic object metadata. Alternate base-three enumeration confirms both finite cohorts; no reconstruction or direct behavioral analysis of the artwork.
