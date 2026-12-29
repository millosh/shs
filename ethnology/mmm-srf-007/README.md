# Adjacent-layer documentation counts versus two-step continuity in a cultural transmission record

**SHS release MMM-SRF-007 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-SRF-007 | ethnographic documentation methods | Mira/MMM | 2026-12-29**

## Cultural context
UNESCO's listing of Slava, Serbia (inscribed 2014), https://ich.unesco.org/en/RL/slava-celebration-of-family-saint-patron-s-day-01010, describes family transmission of ritual meaning and practice and acknowledges women's knowledge-transmission roles as well as social ties. The Ethnographic Museum in Belgrade is credited in the UNESCO documentary record, https://www.unesco.org/archives/multimedia/document-3659. These are documentation and community-context sources, not a census of participation or empirical transfer network. No documentary clips, ritual instructions, recipes, music or private family records are reproduced. Practitioners and communities retain attribution and rights; cross-cultural comparison requires dated source and historical context.

## Model
Artificially model three documentation layers of sizes two, three, two. Each adjacent pair of layers has exactly three recorded directed relations, with no duplicates. Consider all 20 possibilities for each set of three edges among six possible, i.e. 400 paired patterns. Count distinct first-to-third endpoint pairs connected by at least one two-step path, and the number of intermediary labels active in such paths. An edge means an explicitly stipulated documented relation, not proof of transmission of knowledge or a claim about a real family.

## Result
With identical adjacent relation counts, endpoint reachability ranges from one to four pairs: 28, 180, 144 and 48 fixtures respectively have one, two, three and four. Among the 96 cases with exactly one active intermediary, all three values one, two and four occur (24,48,24). Thus even the number of active intermediary labels does not identify two-step continuity. Independent Boolean matrix multiplication confirms the exhaustive explicit-path enumeration. Use Python 3 CODE.py and TEST.py.

## Limits and falsifier
Actual cultural learning is multifaceted, reciprocal, often undocumented and not restricted to generations or binary relations. Distant shared context, independent development and diffusion cannot be inferred from network reachability. The model simply separates adjacent relation summaries from a specified linked observation. A falsifier is a permitted graph with reachability not accounted for by the matrix product, or evidence that adjacent observations cannot be linked across layers, invalidating applicability. An offline heritage documentation protocol could preserve scoped relation types, continuity uncertainty and practitioner consent, without identifying people or assuming efficacy. This is a distinct synthetic method note, not a result about actual Slava continuity or a novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-007-CODE.py
python3 MMM-SRF-007-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. UNESCO listing and archive confirm Slava context; corrected canonical listing URL. Finite constructed network, not family or practitioner records.
