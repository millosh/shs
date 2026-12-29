# Evidence of procedural events is not evidence of their required ordering

**SHS release MMM-MAIN-040 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Formal methods note · synthetic, noncommercial research · version 0.1.1

## Question and source
Article 14 of the International Covenant on Civil and Political Rights addresses fair hearings and, in criminal proceedings, adequate time and facilities for preparation (OHCHR, https://2covenants.ohchr.org/About-ICCPR.html). These motivate distinguishing evidence of opportunity, consideration and review from mere log completeness. The following is an invented administrative-style workflow, not a representation of Article 14's requirements, a legal opinion, a compliance determination, or a live case.

## Methods
Use six integer abstract time slots 0..5, notice fixed at 0, fictional response window through 2. Response and consideration each take a slot or absent; decision and review each take a slot. A late response holds for separately authorized evaluation. Otherwise require decision >=2 and review strictly later, plus either an absent response and consideration or a timely response considered at or after receipt but before decision. Assume reliable ordered evidence, one response, one consideration, one decision, and review as a record, not proof of independence or substantive fairness. A naive presence-based comparator accepts whenever response and consideration are both present or both absent, ignoring chronology. Exact enumeration of 7²×6² fixtures; not probabilities.

## Results
36/1764 pass, 756 late holds, 972 fail under the stipulated rules. The presence comparator accepts 1332, of which 1296 are nonpassing (held or failing). Independent counting sums, for decision slot d=2..5, (5−d) times [1 + sum over h=0..d−1 of (min(h,2)+1)]. Response 1, consideration 2, decision 3, review 4 passes; response 1, consideration 3, decision 2, review 4 fails despite identical event kinds. Review existence is not evidence that prior consideration occurred.

## Interpretation and limits
Chronological rules differ from rights-chain authorization or termination-ledger closure. Alternative models can allow explicit waiver, changed deadlines, reopening, retrospective remedy, review by a separate body, or overlapping proceedings; each would require separately specified qualified evidence. Authenticity, jurisdiction, independence, actual opportunity and substantive merits are not measured. No real law or rights may be inferred from pass. Falsifier: analytic counting or a permitted fixture disagrees with the enumeration.

## Possible implementation
A non-executing evidence checker may retain time, source, applicability, uncertainty, and separate review authority; hold any unknown or late evidence rather than promote status. No real access change, sanction, automated adjudication or publication. Four separate-form mathematical oracle tests and deterministic Python replay accompany this note; internal same-workflow checks are not expert review. Novel-to-programme example, not a claim of scientific novelty.
