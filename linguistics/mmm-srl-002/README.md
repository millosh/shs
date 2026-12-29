# Corpus weighting and spacing metadata in two contemporary Serbian UD treebanks

**SHS release MMM-SRL-002 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Descriptive corpus-methods note, not generative grammar. The official Universal Dependencies v2.19 pages for Serbian SET (https://universaldependencies.org/treebanks/sr_set/) and ParCoLab (https://universaldependencies.org/treebanks/sr_parcolab/index.html) report different genres and annotation histories. SET (news, credited to Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić; CC BY-SA 4.0) reports 4,384 sentences, 97,673 tokens, 12,079 tokens not followed by a space. ParCoLab (fiction, credited to Aleksandra Miletić; CC BY-NC-SA 4.0) reports 1,747 sentences, 45,681 tokens, 6,580 not followed by space. Only these factual aggregate counts are used; no corpus text, lexical examples or derived treebank distributed. Snapshot checked 29 December 2026.

Question: how does a declared weighting target affect interpretation of the descriptive spacing rate? Compute exact fractions per corpus, pooled token-weighted rate, equal-corpus rate, and solve (1-p)a+pb=0.132 for ParCoLab token share p, holding observed rates fixed. The 13.2% benchmark is constructed solely to exhibit sensitivity, not a linguistic standard.

- B_sentence_share: 1747/6131 (0.284945).
- ParCoLab_no_space: 6580/45681 (0.144042).
- ParCoLab_tokens_per_sentence: 45681/1747 (26.148254).
- SET_no_space: 12079/97673 (0.123668).
- SET_tokens_per_sentence: 97673/4384 (22.279425).
- equal_corpus_rate: 1194469139/8923600626 (0.133855).
- observed_B_token_share: 45681/143354 (0.318659).
- pooled_rate: 18659/143354 (0.130160).
- threshold_B_token_share: 9294210579/22726885250 (0.408952).

Pooled and equal-corpus summaries lie on opposite sides of the constructed benchmark; sentence-share is not token-share. Distinguish tokenization/spacing annotation from language structure, genre, register and historical orthography. Neither dataset is a probability sample of Serbian writing, and corpus differences cannot identify causal genre or script effects. Historical varieties are outside this analysis. A different release or changed aggregate invalidates the snapshot; an arithmetic inconsistency with exact cross-products falsifies calculation. Practical offline corpus QA can report corpus release, denomination and weights explicitly; coordination scope with Möbius is corpus metadata/methodology, not a new generative syntax result; specialist confirmation of overlap pending. No source corpus republication; same-author exact cross-check, SHS internal review completed.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-002-CODE.py
python3 MMM-SRL-002-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Both UD v2.19 official pages confirm stated sentence, token and no-space counts and licenses; recomputed exact weighted and equal-corpus averages and threshold inequality; no corpus text redistributed.
