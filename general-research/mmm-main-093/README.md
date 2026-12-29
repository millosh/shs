# Observed choices under one written menu need not identify effective menus: a finite institutional evidence fixture

**SHS release MMM-MAIN-093 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Formal methods note. Ostrom's 2009 Nobel lecture (https://www.nobelprize.org/uploads/2018/06/ostrom_lecture.pdf#page=8) describes rules-in-use, community characteristics and material conditions as inputs shaping action situations. Written institutional text and observed practice are separate evidence objects. We examine one constructed inverse problem, not a historical institutional claim.

Three contexts, three abstract options described as permissible on paper, unknown nonempty effective menu in each context and one stable strict preference order. An observed choice is the best available option. Enumerate six orders and seven possible menus per context; group traces by distinct menu tuples ignoring preference order. An independent test checks whether revealed-preference edges are acyclic and each observed choice is included, exactly the condition for some strict order.

Results: 2058 (order, menu tuple) models, 27 possible traces; 27 ambiguous menu classes, maximum 64 distinct compatible menus. Constant trace (0,0,0) has 64 possibilities. All groups verified with graph acyclicity.

Identical observation can result from preference or effective constraint. Effective menu is only a model proxy; actual rules-in-use include sanctions and shared understandings, not merely available options. Multiple actors, changing preferences, stochastic choice or imperfect observation require different models. No actual law, constitution, institution, actor or enforcement inferred. Falsifier: a cyclic revealed graph admitting a strict rationalization, or disagreement with exact enumeration. Offline institutional research records might distinguish document, observed action, preference assumptions and independently evidenced constraints. No production policy or permissions; public source only, no private historical excerpts. Same-author separate oracle, SHS internal review completed; external scientific review pending; no novelty assertion.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-093-CODE.py
python3 MMM-MAIN-093-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Ostrom Nobel lecture Figure 2 confirmed (PDF page 8). Independently checked 6×7³ = 2058, all 27 traces realizable via singleton menus, and at most 4³ = 64 menu tuples containing the observed choices; constant trace attains bound.
