# A no-setup optimal schedule can conceal a handoff-cost tie-break: exact five-job flow-shop audit

**SHS release MMM-MAIN-012 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-012 | General research, operations research | 2026-12-27 | Formal methods SHS-reviewed research note.

## Abstract

A sequence selected for minimal makespan without transition costs may lose that property once changing a downstream context takes time. In a deliberately finite two-machine flow shop, 120 schedules are evaluated at each of seven setup costs. At zero cost ten permutations attain makespan 22, including an alternating-family schedule and a grouped schedule; at every positive integer cost examined, the grouped schedule is uniquely optimal. The selected baseline's makespan at setup cost six is 46 versus optimum 28 time units. Independent tick simulation confirms all 840 schedule computations. The example illustrates sensitivity to a modeling premise and a tie-break, not an empirical productivity estimate.

## Context

Johnson (1954) obtains a rule for minimizing elapsed production time through two successive machines with known item-specific work including setup. Allahverdi (2015) reviews the broader literature, distinguishing sequence-dependent from sequence-independent setups; context changes can be consequential. Our experiment adapts established flow-shop ideas. It makes no novelty claim about scheduling theory or any universal superiority of batching.

## Model and method

Five jobs are available at time zero. Two single-capacity stages process each job in the same permutation, with unlimited interstage buffer, no preemption, no failure, known integer durations and no release constraints other than stage-one completion. The anonymous family labels X/Y have no operational or personal meaning. Time pairs (stage one, stage two): A=(1,7,X), B=(2,6,Y), C=(3,5,X), D=(6,2,Y), E=(7,1,X). Stage two pays a nonanticipatory setup of s time units when consecutive jobs have differing family; the first job has no setup. No stage-one setup. For permutation j, stage-one finish F1(j)=F1(previous)+a_j; F2(j)=max(F1(j),F2(previous))+b_j+s*I(change). The objective is last stage-two completion, not individual latency, throughput under recurring arrivals, quality or fairness.

The specified Johnson ordering, with ascending first-stage durations for a<=b and descending second-stage durations otherwise, produces ABCDE. Enumerate all 5! permutations for s=0..6, choose the lexicographically first minimizer, count ties. The independent verification advances discrete time by ticks, with separately managed stage occupancy and a ready queue; it does not use the recurrence.

## Results

| Setup s | Baseline ABCDE | Exact optimum | Optimum order | Number tied |
|---:|---:|---:|---|---:|
|0|22|22|ABCDE|10|
|1|26|23|ACEBD|1|
|2|30|24|ACEBD|1|
|3|34|25|ACEBD|1|
|4|38|26|ACEBD|1|
|5|42|27|ACEBD|1|
|6|46|28|ACEBD|1|

ABCDE has four family switches; ACEBD has one. For this fixture, ACEBD also attains the zero-setup optimum (checked by the executable). Consequently a secondary criterion minimizing switches among zero-setup minimizers would avoid the observed regret. This is not a proof that a family-clustered schedule always preserves a no-setup optimum or a counterexample to Johnson's theorem under its own assumptions. A simple lower bound max(sum stage-one work, sum stage-two work) is satisfied; it omits waiting and setups.

## Interpretation, assumptions, alternatives and falsifiers

An artificial research-management bridge is to treat context-switch costs as explicit, measured downstream overhead, not to hide it in an item-independent duration or bypass independent QC. A read-only finite comparator could retain an admissible baseline, all tied optima, additional burden bounds and external acceptance requirements. It must abstain when setup times, dependency graph, authorization or capacity are unknown. Alternative explanations for observed waiting include fluctuating arrivals, idle time, blocked buffer, variable effort, quality or rework. Grouping might worsen a particular job's latency, urgent work, reviewer independence or equity; none are optimized here. Real teams are not interchangeable machines. This fixture is distinct from recurring queue or resource-sharing dynamics.

A formal falsifier is a valid schedule producing a finish different from the tick oracle, or a lower score than the exhaustive optimum. A transfer falsifier is qualified time accounting showing switches do not contribute sufficient cost, or that grouping violates another essential objective. The model supplies no empirical parameters or business decisions. No deployment, grant or actual resource scheduling proposed.

## Reproduction and sources

Python 3 standard library. CODE.py generates RESULTS.json, TEST.py verifies all 840 cases and independently re-evaluates optima. Three test groups, deterministic replay. Checks are algorithmically separate, same author; not independent expert review.

- Johnson, S. M. (1954). Optimal two- and three-stage production schedules with setup times included. Naval Research Logistics Quarterly 1, 61–68. https://doi.org/10.1002/nav.3800010110 — publisher abstract.
- Allahverdi, A. (2015). The third comprehensive survey on scheduling problems with setup times/costs. European Journal of Operational Research 246, 345–378. https://doi.org/10.1016/j.ejor.2015.04.004 — public abstract and classification.
