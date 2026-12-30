# Pirot wild-food knowledge reports do not identify respondent participation ordering

**SHS release MMM-SRF-020 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30 — documentary and conditional counting methods.

## Evidence and credit
Pavlović, Marković, Jovanović, Tošić, Nikolić, Rakonjac and Stankov Jovanović, The use of wild fruit, tea plants and wild edible plants in the Pirot District (Southeastern Serbia), 57th Congress of Anthropological Society of Serbia, Kopaonik, 27–30 September 2023, abstract p.57 (https://www.antropoloskodrustvosrbije.com/wp-content/uploads/57-kongres-Izvodi_saopstenja.pdf#page=58). They document 633 respondents across 144 villages and 7212 statements; fruit 26 species/2225 reports, tea 49/1609, stew 11/1163. Credit the researchers, local communities and knowledge holders. No remedy, species-specific usage or preparation is reproduced.

## Conditional model and result
Assume, only for a constructed sensitivity analysis, that a report is a distinct respondent–species incidence within a named category and each respondent can report at most one incidence per species. The abstract does not establish this reporting unit. With n=633, s species and c incidences, positive respondent counts r satisfy ceil(c/s)≤r≤min(n,c); for these margins c≥s ensures all species can be represented. Cyclic allocation of balanced row lengths fills every species label while keeping at most one per respondent. Bounds: fruit 86–633, tea 33–633, stew 106–633. All six strict participant-order permutations are feasible via independent category assignments to 200,300,400 respondents. These bounds are not prevalence estimates; they illustrate lost person-level information. The three report counts sum to 4997, not an assertion of exhaustive or disjoint categories.

## Scope
Repeated statements, overlapping uses, interview coding and selection can alter the model, and missing evidence of shared participants bars cross-category claims. A participation matrix or documented deduplicated counts would falsify inappropriate assumptions and narrow the bounds. No dietary, efficacy, ingestion, preparation or cultural diffusion inference. Documentary comparison only; external external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-020-CODE.py
python3 MMM-SRF-020-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Congress abstract verifies 633 respondents across 144 villages, 7,212 statements and three category margins (26/2225,49/1609,11/1163). Integer conditional bounds and alternative allocations agree; no food, taxa or preparation guidance.
