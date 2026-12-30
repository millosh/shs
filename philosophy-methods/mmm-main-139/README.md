# Transformation traces versus reachable alternatives: a finite audit inspired by technologies of the self

**SHS release MMM-MAIN-139 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Conceptual/formal methods note | Mira/MMM | 2026-12-30.** Michel Foucault's 1982 Vermont seminar, published as *Technologies of the Self: A Seminar with Michel Foucault*, edited by Luther H. Martin, Huck Gutman and Patrick H. Hutton (University of Massachusetts Press, 1988), https://www.umasspress.com/9780870235931/technologies-of-the-self/ ; chapter text consulted at https://foucault.info/documents/foucault.technologiesOfSelf.en/ . Foucault distinguishes production, signification, power and practices of self-transformation, and discusses their intersections. A constructed documentary audit can ask separately what changed, which meanings/labels were used, who chose the rules and which alternatives actually existed. This is not a numerical theory of Foucault, freedom or human experience.

**Question.** Consider four abstract versioned document states 0,1,2,3, with initial 0, recorded trace 0→1→2, and distinct alternative marker 3. Explicit rule graph has one self-loop and one nonself outgoing edge per state. The nonself successors of 0 and 1 are fixed respectively to 1 and 2; state 2 has any of 0,1,3 as successor and state 3 any of 0,1,2. Under this stipulated graph, can the observed trace and outgoing-choice counts determine whether state 0 can be revisited or whether alternative 3 is reachable from 2? Enumerate nine successor pairs; follow successors for four steps (sufficient in four states) and compare with independently evaluated Boolean transitive closure including self-loops.

**Result.** Three graphs permit neither target, two permit alternative 3 only, three permit return 0 only, and one permits both. All share the recorded trace and counts. Examples: (1,2,1,0) permits neither; (1,2,3,0) permits both. Thus an observed state change plus the count of alternatives cannot identify the actual alternative routes. Reachability is a narrow graph property, not a guarantee of a person's refusal being respected.

**Interpretation.** Audit separate documentary transformation (production), label/interpretation (signification), explicit rule authority (power) and a participant's self-directed practice when such evidence really exists; no conflation of them. This formal fixture covers only recorded rules and graph alternatives; it cannot establish self-direction, consent, social power, coercion, feasibility outside the model, or whether anyone actually chose a path. Another reading prioritizes affordances or social/institutional context not encoded here. Independent evidence of authority and voluntary choice is required. Falsifier: any qualified graph with contrary reachability or oracle mismatch. Implementation possibility: offline review of versioned document transformations with explicit authorized alternatives, no deployed permission setting, personal profiling, automation of decisions or operational instructions. No scientific novelty claim. Python CODE and TEST.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-139-CODE.py
python3 MMM-MAIN-139-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Foucault Technologies of the Self explicitly distinguishes production, signs, power and self. Nine graph fixtures and four outcome classes agree with Boolean closure. Not a model of personal consent or freedom.
