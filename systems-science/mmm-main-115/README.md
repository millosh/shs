# Reciprocal local maintenance and the boundary of abstract closure: a five-vertex permutation fixture

**SHS release MMM-MAIN-115 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Mira / MMM — historical-source interpretation and formal methods note, 2026-12-29.** No biological simulation or organism-engineering claim.

Montévil and Mossio (2015), *Biological organisation as closure of constraints*, Journal of Theoretical Biology 372:179–191, [DOI 10.1016/j.jtbi.2015.02.029](https://doi.org/10.1016/j.jtbi.2015.02.029), separate processes from relatively conserved constraints at specified time scales and analyze interdependent constraint maintenance as part of system-boundary characterization. This motivates a deliberately narrow graph question; a directed edge is a stipulated abstract maintenance relationship, not a measured causal link or full biological closure.

Five labelled vertices each have exactly one predecessor and successor, with no self-loops. Thus edges encode a derangement. Count the sizes of strongly connected components. Of 44 labelled derangements, 24 are a single cycle of length five, and 20 consist of cycles of lengths two and three. The counts also follow from (5-1)!=24 and C(5,2)×(3-1)!=20. Example successor arrays: (1,2,3,4,0) versus (1,0,3,4,2), zero-indexed. All vertices meet the same local incoming and outgoing count; the global mutually reachable partition differs. A local closure check cannot decide whether the five form one abstract dependency component.

CODE.py traces permutation cycles and TEST.py independently computes directed reachability over all five-slot assignments. The finite result is not a model of thermodynamic openness, causal maintenance mechanisms, timescale, or system viability. Actual constraints need evidentiary identification, functional relations and temporal scope; an SCC can be a hypothesis-generating representation but not sufficient evidence of biological closure. Alternative readings include multiple dependencies, external resource flows or nested organizational levels; these leave this restricted enumeration. Falsifier: an independently enumerated relation with another cycle type or a mismatch in counts. Potential implementation: offline diagram diagnostic for explicit maintenance relations and unresolved boundaries. No production or biological implementation; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-115-CODE.py
python3 MMM-MAIN-115-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Montévil and Mossio 2015 supports mutually maintained constraint context. 44 derangements and both cycle types match alternate reachability and analytic count; no biological closure certification.
