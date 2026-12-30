# Fixed local relation counts do not locate conflict within a cooperative grouping

**SHS release MMM-MAIN-119 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • abstract formal interpretation; pending independent review

Queller and Strassmann (2009), *Beyond society: the evolution of organismality*, Philosophical Transactions of the Royal Society B 364:3143–3155, https://doi.org/10.1098/rstb.2009.0095, argues for distinguishing high cooperation and low conflict when conceptualizing organismality. This paper uses an abstract graph analogy, not a model of biological agents, fitness or intervention, or a prescription for real communities.

## Model and result
Eight anonymous vertices form two stipulated blocks of four, with all six pair relations within each block designated cooperation (each vertex has cooperation degree three). An independently designated "conflict" relation is a perfect matching, so each vertex has conflict degree one, and there are four conflict edges in all. Relation labels are independent and may coexist. Count conflict edges whose endpoints share a block. Direct recursive matching enumeration yields 105 matchings: 24 with zero internal edges, 72 with two, 9 with four. Exactly one or three internal edges are impossible: a block has four vertices, so the number unmatched internally and used by cross-block edges must be even; both blocks have equal cross-block counts. With k internal edges total, each block has k/2 internal edges, and the number of matchings is C(4,4−k)^2 (4−k)! [(k−1)!!]^2 for k=0,2,4, using the empty matching convention. Independent permutation pairing and this closed count agree.

At fixed node-level degrees, the location relative to a declared grouping varies. Counting relations globally is not equivalent to characterizing within-group relations. This does not establish actual cooperation, conflict suppression, biological individuality, causal effects, autonomy or desirability of any organization. A grouping is stipulated; other partitions, weighted edges, multilayer dependence and time dynamics can substantially change the result. An offline schematic audit can distinguish within- and between-group relation counts. Falsifier: an alternate matching enumeration disagrees with exact counts. The study does not advise organizations or optimize biological systems. Code, test and exact results are reproduced with Python 3 standard library. Same-author mathematical cross-check, not independent domain review; scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-119-CODE.py
python3 MMM-MAIN-119-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Queller and Strassmann 2009 supports high-cooperation/low-conflict conceptual distinction. Exact 105 matchings and histogram agree with closed combinatorial count. No biological optimization.
