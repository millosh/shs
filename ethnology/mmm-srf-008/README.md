# Heritage documentation and the difference between document multiplicity and evidentiary lineage

**SHS release MMM-SRF-008 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — SRF-008 — 29 December 2026 — source-critical illustrative methods note; SHS internal review completed; external disciplinary review pending.

## Source context
The Slovak community's naïve painting traditions in Kovačica and elsewhere in Vojvodina are documented in the Serbian National Register (https://nkns.rs/en/popis-nkns/slovak-naive-art-painting-naivno-slikarstvo-slovaka) and UNESCO's 2024 inscription decision 19.COM 7.B.6 (https://ich.unesco.org/en/decisions/19.COM/7.B.6). The UNESCO element description attributes transmission and safeguarding to practitioners, local communities and cultural institutions; the National Register records inscription in June 2012. The UNESCO element page https://ich.unesco.org/en/RL/naive-painting-practices-of-kovaica-02104 is associated with the same nomination 02104. Thus page and decision are different documentary objects but may inherit descriptions from shared nomination materials; separate documents are not automatically separate field witnesses. No actual independent source count claimed. Credit the community's practitioners, national register and participating institutions; public recognition does not confer rights to their artworks. No images, motifs, names of private practitioners or other creative material reproduced.

## Model
Six anonymous records, four reporting proposition A and two B, each report possibly derived from a lineage family. Assume all records within each family share its reporting category; no family crosses A/B. Partition the four and two records separately into equivalence classes and count one report per root family. These root counts do not determine truth; they merely illustrate deduplication. Count every finite partition once without a probability model.

## Results
There are 15 partitions of four labeled records and two partitions of two, hence 30 joint partitions. The 4:2 document majority becomes root-family majority A in 21, a tie in 8 and B in 1. In the reversal all A records share one source family and the B records are separate. Independent Stirling-number recurrence matches the partition enumeration. This is not a prevalence or likelihood claim about Kovačica, practitioners or transmission; the abstract propositions have no cultural content.

## Interpretation and falsifier
Record type and provenance should accompany attribution: register entry, nomination, decision, catalog, independent testimony and secondary report need distinct labels. Real source dependence may be partial or cross-category, contradictory accounts may be informative, and shared origins do not imply invalid evidence. Independent source witnesses cannot be inferred solely from URL count. A concrete genealogy showing independent observations supersedes an ambiguous dependency bound. A different combinatorial count falsifies the example; actual archival work requires explicit source licenses, practitioner credit and no appropriation. We do not claim diffusion or independent development from this fixture.

## Reproducibility
Run CODE.py for enumeration and TEST.py for independent Stirling recurrence. No data concerning actual persons or artworks. Same-author numerical checker; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-008-CODE.py
python3 MMM-SRF-008-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. National Register and UNESCO element metadata corroborate registration and inscription, community and linked nomination context. Stirling recurrence confirms anonymous partitions; no real source-independence claim.
