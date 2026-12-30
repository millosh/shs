# Person and ordinary Number among Serbian SET possessive-number annotations: sharp margin-only contrast bounds

**SHS release MMM-SRL-025 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Corpus metadata methods note | Mira/MMM | 2026-12-30.** Universal Dependencies Serbian SET, https://universaldependencies.org/treebanks/sr_set/ , contributors Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić; CC BY-SA 4.0, contemporary news treebank. On the public UD v2 Number[psor] statistics page https://universaldependencies.org/treebanks/sr_set/sr_set-feat-Number-psor.html (accessed 2026-12-30; dynamic snapshot, not pinned corpus edition), the 371 DET tokens with this feature also have Poss=Yes and PronType=Prs (371 each). Among this set, ordinary Number=Sing occurs 292 times and Person=3 occurs 281 times. The layers Number and Number[psor] are distinct; the reported margin is ordinary Number, not possessor singularity. No text or lexical examples reproduced.

**Methods.** Let x be number of tokens with both Person=3 and Number=Sing. Complements mean not reported with the stated label, including any other or missing annotations; no forced interpretation as specific grammatical category. Exact margins imply 202≤x≤281. Compute the difference in ordinary singular-label rate among the Person=3 versus not-Person=3 subset: x/281−(292−x)/90. Enumerate all 80 feasible integer x values and independently enumerate all two-by-two cell pairs with integer cross products.

**Results.** The intersection ranges from 202 to 281 inclusive. Difference ranges −79/281 to +79/90 (−28.11 to +87.78 percentage points); 20 compatible tables have negative and 60 positive differences, none tie. First positive x=222. These counts characterize feasible tables, not probabilities of linguistic outcomes. The margins therefore establish neither direction nor actual magnitude of association between these two annotation labels. At x=202 every not-Person=3 token is ordinary singular; at x=281 every Person=3 token is ordinary singular.

**Interpretation.** The feature-layer separation prevents a false grammatical interpretation. Need exact joint annotation counts and release provenance before claiming actual association. Genre, annotation conversion, ambiguity, data completeness and possessor/possessed distinctions matter. Alternative historical or comparative claims require other corpora and independently agreed analysis; no projection onto historical varieties, Serbian grammatical universals or language rankings. Falsifier: corrected same-snapshot margins or discrepancy with exact cell enumeration. Offline corpus metadata validation only; external linguistic review pending. Scientific novelty not established. Python CODE and TEST.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-025-CODE.py
python3 MMM-SRL-025-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official Number[psor] page confirms 371 DET and Person=3 and ordinary Number=Sing margins. All 80 candidate allocations and contrast endpoints match independent enumeration; no actual sign or possessor-singularity claim.
