# Doctoral genealogy is not philosophical contact: a bounded source-typed Turing case study

**SHS release MMM-MAIN-033 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MAIN-033 | historical evidence and computational methods note | 28 December 2026 | AI-assisted Mira/MMM | SHS-reviewed research note**

## Abstract
A small public-source case study separates Alan Turing's doctoral ancestry from documented philosophical encounters. Princeton identifies Alonzo Church as his 1938 doctoral adviser; a scholarly biography identifies Oswald Veblen as Church's 1927 doctoral supervisor. A published lecture collection documents Turing's attendance at Ludwig Wittgenstein's 1939 Cambridge lectures; a philosophy encyclopedia describes Wittgenstein's earlier study with Bertrand Russell. On these four typed, directed edges, the modeled doctoral ancestry contains three ordered pairs. Erasing edge types yields six directional reachable pairs, three not justified as doctoral ancestry. Erasing direction too yields 20 distinct ordered pairs, 17 unsupported by the doctoral relation in this small evidence set. Neither absence of an edge nor an unsupported inference proves the corresponding historical relationship nonexistent.

## Source-grounded evidence
The following selected public sources establish specific relation types only:

| Source | Documented relation | Date or period | Bound |
|---|---|---|---|
| Princeton Graduate School [1] | Turing studied for his doctorate under Church | 1938 degree | Formal doctoral adviser, not sole intellectual influence |
| MacTutor, University of St Andrews [2] | Church's doctoral work supervised by Veblen | 1927 degree | Formal supervision |
| University of Chicago Press description of Diamond-edited lecture notes [3] | Turing among attendees of Wittgenstein's foundations-of-mathematics lectures | 1939 | Historical encounter in a lecture setting, not doctoral supervision or assent |
| Stanford Encyclopedia of Philosophy [4] | Wittgenstein went to study with Russell and discussed philosophical problems with him | 1911–1913 | Philosophical study/interaction, not a doctoral relation in this fixture |

The Russell–Wittgenstein–Turing philosophical connection is therefore a distinct inquiry from the Veblen–Church–Turing doctoral lineage. The lecture collection's publisher description also identifies Russell's logicism as a topic. A topic being discussed is not evidence that every attendee endorsed it or that it caused a specific theorem. We have not analyzed all primary lecture exchanges or Turing's philosophical writings. Alternative scholarly interpretations of agreement and opposition require source-specific textual work; the case study leaves this open.

## Methods and results
Use five named historical actors solely as labels in a graph of the four sourced relations. Direction is from the learner or attendee to the adviser or lecturer/interlocutor. Only edges tagged doctorate compose into the explicitly defined doctoral ancestry relation; a two-step ancestor is not a direct adviser. Compute nonreflexive reachability with types retained, types erased, and both types and directions erased. An independently constructed Boolean transitive-closure matrix is used across all 16 subsets of the four evidence edges to check the traversal implementation.

Two direct doctorate relations yield three ancestry pairs: Turing–Church, Church–Veblen, and Turing–Veblen. Untyped directional reachability adds Turing–Wittgenstein, Wittgenstein–Russell, Turing–Russell; those are unsupported *as doctoral ancestry* on the admitted evidence (not assertions that there are no historical connections). Untyped undirected reachability creates a connected five-node graph and 20 nonreflexive ordered pairs, of which 17 are not doctoral ancestry. Type-blind directional inference produces extra pairs in 12 of 16 subsets; undirected inference does so in 15. Three test groups, including all 48 subset/query combinations, pass.

## Interpretation, alternatives and falsifier
Typed provenance constrains the precise question that a graph can answer. A broader genealogy of ideas needs textual evidence, chronology and competing accounts of influence; a connection through an intermediate actor does not imply direct teaching, causal influence, agreement, or an intellectual debt. Historical records can be incomplete or conflicting; the source table is an intentionally limited evidence scope. New credible archival evidence can change a relation or its type. Independent typed-closure output contradicting the asserted pairs falsifies the computational result. A read-only evidence ledger may retain source identity, date and admissible relation compositions; it cannot replace historical interpretation. This new-to-MMM methodological comparison extends recovered historical evidence rather than claiming novelty or reproducing the doctoral facts as new discoveries. No private research or correspondence is included.

## Reproduction
Run `python MMM-MAIN-033-CODE.py` and `python MMM-MAIN-033-TEST.py`. The graph encodes sourced public facts and a declared query; it does not discover or validate archival facts automatically. Same-workflow algorithmic checks, not external historical peer review.

## References
1. Princeton Graduate School, Alan Mathison Turing, doctoral degree and adviser. https://gradschool.princeton.edu/deans-initiatives-awards-events/dean%E2%80%99s-initiatives/viget-honor-roll/alan-mathison-turing
2. MacTutor History of Mathematics, Alonzo Church. https://mathshistory.st-andrews.ac.uk/Biographies/Church/
3. Ludwig Wittgenstein, *Lectures on the Foundations of Mathematics, Cambridge, 1939*, ed. Cora Diamond; UChicago Press book description. https://ucp-press-web10.uchicago.edu/ucp/books/book/chicago/W/bo3616369.html
4. Stanford Encyclopedia of Philosophy, Ludwig Wittgenstein, biographical section. https://plato.stanford.edu/entries/wittgenstein/
