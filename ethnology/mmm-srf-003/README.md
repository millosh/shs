# Linked participation as a topology, not a measure of cultural transmission

**SHS release MMM-SRF-003 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
MMM-SRF-003 | Serbian folk knowledge and contributions, ethnology | Formal methods note | 2026-12-29

## Documented cultural context
UNESCO's 2017 inscription documents kolo as a Serbian collective dance involving linked participants, often in a circular formation, and learning through participation and community practice [1]. Credit remains with communities, dancers, cultural associations and teachers. This note reproduces no motion sequence, music, choreography, recording, motif or song. It compares abstract open-chain and closed-circle topologies, not specific kolo variants and not a measurement of heritage continuity.

## Method and results
For n=4,...,12 abstract vertices connected in a path or a cycle, delete one or two unordered vertices, uniformly over subsets for descriptive comparison. Measure connected remaining cases and mean fraction of unordered remaining pairs sharing a component. Enumeration uses graph flood-fill; a separate oracle checks direct route existence between every surviving pair along the path/cycle. For n=8:

| Missing | Path connected cases | Circle connected cases | Path mean pair fraction | Circle mean pair fraction |
|---|---:|---:|---:|---:|
| 1 | 2/8 | 8/8 | 2/3 | 1 |
| 2 | 3/28 | 8/28 | 1/2 | 2/3 |

In the ideal cycle a single deletion always leaves a connected path, whereas a path remains connected under one deletion only when an endpoint is removed. With two deletions, cyclic adjacency of removed vertices matters. Larger cases appear in the result file. No assumptions about the actual likelihood of participant absence are justified.

## Interpretation and limits
This artificial bridge suggests describing topology separately from documented transmission institutions, frequency, community relations and learner practice. Physical adjacency does not equal teaching influence, social resilience or causation; community members may reconnect, learn from recordings or teachers, or dance in different arrangements. Similar graph patterns in other traditions do not establish diffusion or independent cultural origin. A disagreement with the pairwise graph oracle falsifies the formal result; a real ethnographic question would require consent, contextual observation and community interpretation, not this calculation. The noncommercial code is an abstract graph education tool.

[1] UNESCO Intangible Cultural Heritage, "Kolo, traditional folk dance", Serbia, nomination 01270, inscribed 2017, decision 12.COM 11.b.28. https://ich.unesco.org/en/RL/kolo-traditional-folk-dance-01270 (consulted 2026-12-29).

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-003-CODE.py
python3 MMM-SRF-003-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. UNESCO public heritage description supports participation context; synthetic topology does not establish transmission, performance or community participation rates.
