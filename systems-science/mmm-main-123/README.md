# Equal task redundancy does not identify contextual substitute differentiation

**SHS release MMM-MAIN-123 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · abstract systems methods · SHS internal review completed; external disciplinary review pending.

Tononi, Sporns and Edelman (1999), "Measures of degeneracy and redundancy in biological networks," PNAS 96(6), 3257–3262, [DOI 10.1073/pnas.96.6.3257](https://doi.org/10.1073/pnas.96.6.3257), distinguish structurally different elements capable of overlapping function from redundancy. The following anonymous incidence fixture is a different, explicitly constructed contextual reporting measure, not the authors' information-theoretic measure or empirical neural/biological model.

Consider four labelled abstract elements and four labelled tasks; each element has exactly two capability labels and each task exactly two elements assigned. For each task t, compare the complete two-label profiles of its two stipulated passers. Count tasks whose two passers differ on at least one other task. This tests whether a shared function in one context occurs alongside different other recorded capabilities; it says nothing about physical structures, independence, real fitness, failure causes or task implementation.

Enumerate all 6^4 possible ordered rows (two-element task subsets), keeping column sums two. Independently enumerate ordered column pairs, transpose, and require row sums two. Ninety labelled matrices qualify: 18 have zero tasks with differing alternate profiles, 72 have four. The zero witness repeats profiles {0,1} twice and {2,3} twice; the four witness forms a simple four-task cycle in the multigraph in which each element joins its two tasks. Since each task vertex has degree two, the loopless multigraph on four vertices is either two double-edge components or a four-cycle; under these constraints there is no middle value. Thus even identical element and task degrees leave contextual differentiation unresolved.

The result concerns abstract recorded capability labels, not true degeneracy or reliability. The multiple-context labels may be incomplete, different in cost or simultaneous feasibility; identical labels do not imply physically identical elements. Unlike single- versus double-loss truth-table studies this fixture has no failure states, instead compares predeclared context profiles. An offline evidence schema can retain contextual labels and separate actual structural qualification. Falsifier: transpose enumeration, graph argument or source labeling disagrees. No practical optimization, biological manipulation or infrastructure change. Python 3, same-author alternate oracle passed; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-123-CODE.py
python3 MMM-MAIN-123-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Tononi et al. 1999 distinguishes degeneracy and redundancy. Exact 90 matrices and 18/72 split confirmed by transpose and degree-two graph argument. Abstract label differentiation only.
