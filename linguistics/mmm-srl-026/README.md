# Serbian SET Voice annotation: passive-label share depends on part-of-speech eligibility

**SHS release MMM-SRL-026 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Serbian corpus methods note | Mira/MMM | 2026-12-30.** Universal Dependencies Serbian SET, Voice feature statistics, https://universaldependencies.org/treebanks/sr_set/sr_set-feat-Voice.html (public dynamic documentation, accessed 2026-12-30). Contemporary Serbian corpus annotation is not a historical reconstruction or the full grammar of Serbian.

**Data.** Displayed counts (Act, Pass, empty) are VERB (3352,0,5061), ADJ (0,1094,10567), AUX (304,0,5899). These are annotation-token counts; no underlying sentences or example word lists reproduced. Total nonempty Voice 4750; three-POS total 26277. Every listed passive tag is within the ADJ category; every listed active tag within VERB or AUX. A POS-limited extraction returning zero Pass labels therefore cannot establish absence of grammatical passive constructions.

**Calculation.** Passive share among explicitly Voice-tagged tokens across these POS is 1094/4750 (23.03%); among all three-POS tokens 1094/26277 (4.16%). These are different denominators and neither is a construction frequency. Hypothetically retain all 3656 Act-tagged tokens and include k of the 1094 Pass-tagged adjectives. The resulting conditional label share is k/(3656+k). Exact minimum k is 407 for 10%, 914 for 20%, by ceiling(q*3656/(1-q)); independently checked via cross-products. This sensitivity exercise does not propose changing corpus tags.

**Interpretation.** POS selection and eligibility should be reported before comparisons, rather than interpreting empty features as negative instances. Alternative analyses need explicit syntactic passive construction definitions, token-level dependencies, and comparable annotation guidelines; different corpus editions may change counts. No historical inference, reclassification, or statement about speakers. Falsifier: corrected documentation counts, different eligibility, or integer oracle disagreement. Use this as a corpus metadata QA note; external linguistic review remains pending. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-026-CODE.py
python3 MMM-SRL-026-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official Voice page confirms all Act, Pass and empty values. Both shares and integer threshold minima match alternate check; no construction frequency or relabeling claim.
