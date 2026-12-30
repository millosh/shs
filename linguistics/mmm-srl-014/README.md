# Dependency-label inventories across two Serbian UD treebanks: sensitivity to subtype collapsing

**SHS release MMM-SRL-014 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • public annotation metadata comparison, pending independent review

Universal Dependencies release 2.19 pages consulted 2026-12-29: Serbian SET, https://universaldependencies.org/treebanks/sr_set/ (news; CC BY-SA 4.0), and Serbian ParCoLab, https://universaldependencies.org/treebanks/sr_parcolab/index.html (fiction; CC BY-NC-SA 4.0). Credit the SET contributors Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić, and the ParCoLab contributor Aleksandra Miletić and its annotators. No source sentences or texts downloaded or reproduced; only factual standard relation-label inventories used. This is contemporary Serbian annotated material, not a dialectal survey, historical reconstruction or claim about the whole language.

Compute set intersection, union and Jaccard similarity on published relation label inventories, then collapse subtyped relations by taking the substring before the colon. The exact inventories have 35 and 40 labels, 34 common, union 41, J=34/41. Base inventories have 33 and 34 labels, 32 common, union 35, J=32/35. SET alone has compound; ParCoLab alone has dislocated and reparandum at base level. Results include the factual relation labels and an alternate count oracle.

The result quantifies dependence of metadata similarity on label granularity; cross-treebank label comparison can first document mapping and then inspect frequencies and sampling, if independently authorized. Different genres, corpus sizes, annotator decisions and release versions are alternative explanations. Presence in one inventory does not mean the other variety lacks the construction or that a dependency analysis is theoretically correct. No sentence counts, frequency inference, or comparison to historical literary varieties. A corrected release inventory or alternative set computation would falsify these exact metadata results. External linguistic review remains pending. Reproduce with Python CODE.py/TEST.py and supplied exact RESULTS.json/TESTS.txt. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-014-CODE.py
python3 MMM-SRL-014-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official SET and ParCoLab pages confirm all 35 and 40 relation labels, genre and license. Exact and collapsed Jaccard counts agree with alternate oracle. No corpus text reproduced; subtype comparison is inventory-only.
