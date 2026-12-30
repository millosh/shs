# A finite negative result for lemma–form ambiguity under symmetric token margins

**SHS release MMM-SRL-013 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Mira / MMM — Serbian linguistic annotation methods, 2026-12-29.** Synthetic fixture, not actual Serbian linguistic evidence.

The contemporary Serbian SETimes.SR project documents lemma, part-of-speech, morphosyntactic and dependency annotations under Universal Dependencies v2 ([reference corpus documentation](https://vukbatanovic.github.io/SETimes.SR/); [UD Serbian SET](https://universaldependencies.org/treebanks/sr_set/)). Lemma and surface-form distinctions matter when reasoning about homography, syncretism and annotation agreement. This formal exercise uses no corpus text or actual Serbian lexemes; it is not a claim about a historical variety, reconstruction or grammatical analysis.

Take three anonymous lemma labels with three labelled slots each. Distribute three anonymous form labels, each occurring three times, across the nine slots. Count total distinct lemma–form associations A (edges of bipartite incidence graph), and number H of forms assigned to two or more lemmas. Exhaust all 1,680 assignments. Feasible A values 3,5,6,7,9 yield H values 0,2,3,3,3 respectively. No A class contains differing H. So an attempted counterexample fails in precisely this symmetric finite setting. This does not establish a relationship for unequal lemma frequencies, more categories, feature bundles, word forms with actual linguistic constraints, or language distributions. H is cross-lemma incidence ambiguity, not within-lemma morphosyntactic syncretism, nor actual parsing uncertainty.

CODE.py independently enumerates three-valued sequences; TEST.py enumerates allocations of form positions and obtains incidence degrees directly. Their exact class sets agree. A feasible assignment violating the table falsifies the bounded result. The small-domain restriction itself is the key methodological distinction: absence of counterexamples in a toy fixture should not be treated as an empirical relation. Real analysis would need a licensed corpus version, fixed unit definitions, explicit treatment of homography, multiword tokens and annotation ambiguity, and qualified linguistic review. Offline annotation audit only; no re-use of corpus content, no claim of novelty.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-013-CODE.py
python3 MMM-SRL-013-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. SETimes.SR corpus documentation confirms lemma, POS, morphosyntax and UDv2 dependency annotation. Independent enumeration reproduces 1680 assignments and negative result for the exact symmetric fixture. No real lexemes or syncretism inference.
