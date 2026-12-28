# An identical majority rule can yield distinct outcomes under different agendas

**SHS release MMM-MAIN-017 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-017 | Formal institutional methods illustration | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

A procedural institution may specify a majority rule while leaving the order of eligible choices unspecified. Across all 216 ordered strict preference profiles of three hypothetical voters and three abstract alternatives, 204 have a single Condorcet winner and the same outcome under all six sequential pairwise orders. The remaining 12 have cyclic majorities and three possible outcomes. This is a transparent finite demonstration of the distinction between a nominal procedure and actual outcome-affecting authority. It is not an empirical claim about institutions or a recommendation for political action.

## Background and question

Ostrom's institutional-analysis lecture treats rules-in-use and collective-choice settings as separately important in understanding outcomes. Social choice theory studies preference aggregation; the familiar Condorcet paradox shows that pairwise majority can cycle despite individual transitive preferences. We examine a narrow, explicit consequence: does holding the vote rule fixed while varying a stipulated agenda change the outcome? The established paradox is not scientifically novel; this exercise is a small reproducible illustration of a broader institutional distinction.

## Methods

Three abstract voters rank three abstract alternatives 0,1,2 from most to least preferred, strictly and completely. Enumerate 6^3=216 ordered profiles. A pairwise comparison selects the alternative preferred by at least two voters; there are no ties. For each of six ordered agendas, compare the first two then compare their winner to the third, counting the second-round winner. No strategic behavior, veto, coercion, refusal, changing preferences or authorization is modeled. For each profile compute the set of possible winners and whether a Condorcet winner defeats each rival. Independent tally counts all preference pairs from each ranking; it verifies the actual agenda result and compares the winner set. This is an abstract decision-rule audit, not actual elections, institutions or manipulation instructions.

## Results

| Majority relation | Profiles | Number of possible agenda outcomes |
|---|---:|---:|
| Condorcet winner exists | 204 | 1 |
| Three-alternative cycle | 12 | 3 |

All 1,296 agenda evaluations checked. In the cyclic case the three pairwise majorities form a directed cycle. With no Condorcet winner (strict complete relation over three labels), any two labels leave a third that beats their pairwise winner. Hence each final outcome appears under two orders. With a Condorcet winner, that label cannot lose whichever round it enters. There are six permutations of voters for each of two cycle orientations, giving 12 cyclic profiles. These counts are fixture enumerations, not a probability about real groups.

## Interpretation, alternatives, assumptions and falsifiers

A nominal rule by itself does not determine actual authority or outcomes; agenda authority is a distinct procedural variable in this illustration. Observable rules-in-use, sanction or appeal mechanisms, participation, access and decision rights require separate evidence. A fixed publicly specified ordering, a transparent recognition of cyclic preferences, or a different collective choice rule could change the modeled question; none is a universal remedy. Preference reports, strategic behavior, absent participants and rights to withhold consent are omitted. A bounded read-only research procedure could compare outcomes over all eligible alternatives and document procedure sensitivity without selecting a real action or assigning authority. Formal membership or unanimous approval is not evidence of legitimacy or authorization. Falsifier: an independently checked profile where a Condorcet winner loses or a three-cycle cannot produce all three outcomes under the specified agenda rules. More alternatives or incomplete/tied rankings require new qualification. No actual governance procedure, historical evidence, contributor-specific or private examples are published here.

## Reproduction and sources

Python standard library, three tests, independent tally across the 216 profiles and six agendas, analytic count and unanimity check. Internal formal checking is not independent peer review.

- Elinor Ostrom, Beyond Markets and States: Polycentric Governance of Complex Economic Systems, Nobel lecture (2009), institutional analysis and rules-in-use, https://www.nobelprize.org/uploads/2018/06/ostrom_lecture.pdf .
- Stanford Encyclopedia of Philosophy, Voting Methods, section 3.1, https://plato.stanford.edu/entries/voting-methods/ .
- Stanford Encyclopedia of Philosophy, Social Choice Theory, https://plato.stanford.edu/entries/social-choice/ .
