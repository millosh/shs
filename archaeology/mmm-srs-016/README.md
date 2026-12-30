# Reported radiocarbon measurements versus repetition-adjusted documentary units at Lepenski Vir

**SHS release MMM-SRS-016 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · archaeological metascience · SHS internal review completed; external disciplinary review pending.

Borić et al. (2018), “High-Resolution AMS Dating of Architecture, Boulder Artworks and the Transition to Farming at Lepenski Vir,” *Scientific Reports* 8:14221, [DOI 10.1038/s41598-018-31884-7](https://doi.org/10.1038/s41598-018-31884-7), Materials and Methods, reports 111 radiocarbon measurements at the Danube Gorges site (105 from Mesolithic/Neolithic contexts, six from later contexts). They identify 25 charcoal measurements with two duplicate groups and one triplicate; 47 animal-bone measurements with two duplicate groups; and 39 human-bone measurements with four duplicate groups and one triplicate. No individual sample identifiers, ages, isotope measurements, or genomic data are used here.

Assume the authors' enumerated duplicate/triplicate sets are disjoint within each material category and complete for the stated repetition accounting. For each group of k listed repeat measurements subtract k−1 from the measurement count. This conditional count of documentary units is 21 charcoal, 45 animal-bone, 33 human-bone, 99 overall versus 111 measurements. The source-count mix differs from the adjusted count mix: 25/111 vs 21/99; 47/111 vs 45/99; 39/111 vs 33/99. Twelve rows are excess relative to that stipulated collapse. Removing six later-context rows could reduce the adjusted count by at most six; [93,99] is a conservative, not necessarily sharp, bound without the cross-tabulation, contextual and repeat-set constraints. It is not a count of actual persons, animal individuals, occupation events, independent observations or independent dates.

The dataset underlies a documented debate about the relationship between Mesolithic/Neolithic architecture, artworks and chronology; the article discusses stratigraphy, taphonomy and reservoir offsets. A repeat may be a valuable cross-lab control, not an observation to discard; grouping by laboratory, actual dated material, context or model inclusion would answer different questions. To resolve effective information, models need measurement correlations, provenience, calibration, sample association, preservation and selection, not merely deduplication. Ancestry, material culture, identity and language remain different evidence domains. Falsifier: the published counts or explicit repeat-group expansion disagree; exact source cross-tabulation could tighten the conservative bound. Same-author deterministic checks only; independent archaeological expertise pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-016-CODE.py
python3 MMM-SRS-016-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Original Scientific Reports methods confirm 111/105/6 and all material-specific repeat group counts. Conditional deduplication arithmetic agrees; not a sample- or individual-level reconstruction.
