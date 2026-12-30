# Dual reading of a constructed satire: formal recurrence and temporal eligibility are separate evidence

**SHS release MMM-MAIN-141 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Literary interpretation methods note | Mira/MMM | 2026-12-30.** Paul H. Fry, *Introduction to Theory of Literature*, lecture 19, The New Historicism, Yale, Spring 2009, https://oyc.yale.edu/english/engl-300/lecture-19, discusses Greenblatt, McGann and relationships between textual form, historical discourse and editing. This bounded constructed example develops a dual-reading evidence card, not a claim about Fry's complete method or actual historical satire.

**Textual fixture.** Two self-authored miniature variants: A, “The council promised every citizen a voice. The council purchased silence.” B, “The council promised every citizen a voice. The clerk purchased ink.” A contains the same two-word opening subject in both sentences; B does not. Literal lexical recurrence is coded reproducibly; a plausible interpretation of A is irony contrasting a public promise with suppression, while B may suggest a routine act, or may retain irony in a wider context. The coding does not decide meaning or author intention. Neither example is an existing quotation.

**Historical fixture.** Dates are invented ordinal positions, not real years. A can occur at 1–3, B at 2–4, an anonymous comment at 2–3; independently enumerate all 18 combinations. Test only strict temporal eligibility for each text to precede the comment. The four outcome counts (neither, B only, A only, both) are 8, 1, 7, 2 respectively. Conditional on comment position, count earlier dates independently for each edition and multiply, giving the same results. A's formal recurrence does not guarantee it predates the commentary; B can precede the comment despite its different formal device. Even strict temporal precedence does not establish access, influence, causal connection, edition identity or actual circulation.

**Implications.** Maintain parallel fields for observable form, candidate interpretive reading, dated edition evidence, evidence of access and alternative readings. A missing chronology does not erase the formal observation. Conversely a circulation date does not determine interpretation. Multiple coding rules, translation, different sentence segmentation and incomplete attestations are alternatives. For actual comparative scholarship, use verified edition and publication records and critical textual evidence; avoid forcing binary irony labels. Falsifier: distinct oracle disagrees on strict-date cases or formal rule does not reproduce; actual verified edition records would narrow the historical possibility space. Python 3 exact calculation; no third-party literary text or novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-141-CODE.py
python3 MMM-MAIN-141-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Fry Yale lecture 19 covers Greenblatt, McGann, historical discourse and editing. Original microtexts and 18 temporal cases match independent oracle; no causal literary influence inferred.
