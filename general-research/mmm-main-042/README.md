# Directed recognition evidence does not automatically establish transitive recognition

**SHS release MMM-MAIN-042 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Formal methods note · synthetic, noncommercial research · version 0.1.1

## Motivation and model
Article 6 of the WTO Agreement on Technical Barriers to Trade discusses acceptance of conformity-assessment results from other members under specified conditions, including confidence in equivalent assurance and relevant competence (WTO analytical index, https://www.wto.org/english/res_e/booksp_e/analytic_index_e/tbt_01_e.htm). This motivates separating a documented, scope-specific recognition relation from possible indirect routes. It does not imply that the following abstract graph is WTO law, any actual international agreement or a legal determination.

Four anonymous jurisdictions each have one fixed abstract assessment scope. A directed edge A→B means A has expressly evidenced recognition of B's result for that scope. No edge means no direct evidence in the model, not actual rejection. Assume no explicit permission for indirect recognition, no changing rules and no individual decision. Enumerate every loop-free directed graph, 12 possible edges (4096 graphs), compare direct relation with ordinary reachability. An unsupported inference is an edge in the latter but not the former; this is a warning about evidence, not a claim of unlawfulness.

## Results
In the elementary witness A→B and B→C, reachability adds A→C without independent evidence. A four-node directed cycle adds eight unsupported edges. Across 4096 finite cases, 3741 graphs have at least one unsupported inference, with 12288 extra edges in total (mean 3 per graph). The exact histogram in the accompanying results is computed by closure; a separately implemented oracle enumerates all simple paths of length 1–3 and checks every graph plus independent transitivity violations. These are combinatorial counts, not real international frequencies.

## Interpretation, alternatives, assumptions and falsifier
An actual agreement could explicitly authorize indirect reliance, mutual recognition or common accreditation in a particular scope. The relation then needs additional independently verified rules and time, assessment type and authority metadata; an indirect path may be entirely legitimate. Direct evidence may also be stale or inapplicable. No legal advice, trade commitment, assessment certification or actual institution is inferred. Falsifier: the simple-path oracle disagrees or a documented direct edge is incorrectly labeled missing. This example is distinct from conjunction of necessary rights along an already qualified chain: it asks whether a path establishes a new recognition edge.

## Implementation possibility
A read-only research registry could report direct evidence, candidate indirect route, jurisdiction/scope/version and unresolved authority separately, asking for qualification instead of promotion. No access creation or external decision. The original-to-programme bounded fixture is not a scientific novelty claim; tests and deterministic results accompany the note.
