# Visibility and utility as separate criteria: unsupported nondominated alternatives in a finite cultural-selection analogy

**SHS release MMM-MAIN-037 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-037 | Formal methods and conceptual synthesis | 2026-12-28 | SHS-reviewed research note.

## Source and question
The cultural evolution literature discusses different transmission biases and the use of success or prestige as imperfect cues [1]. These are empirical and theoretical questions about actual cultural transmission. They do not establish that propagation, visibility and utility are the same quantity. We ask a distinct mathematical question: can a single weighted sum recover every nondominated option when two scores are intentionally kept separate? The failure of linear scalarization to recover unsupported efficient points is well established in multiobjective optimization [2]. This is a bounded illustration and exact finite audit of that phenomenon, not a claim of novel evolutionary theory.

## Method
Two arbitrary benefit scores, x visibility and y utility, are to be maximized. The choice score w x+(1−w)y has w in [0,1]. Recover the two-alternative illustration A=(0.8,0.2), B=(0.2,0.8): the choice switches at w=0.5. Extend to all unordered triples of distinct points on the 5×5 integer grid {0,1,2,3,4}². An alternative is nondominated when no other point is weakly higher in both coordinates and strictly higher in at least one. To test support over the entire continuous weight interval (including ties and endpoints), intersect each linear score inequality with [0,1] using exact fractions. Independent oracle checks every pairwise score-crossing breakpoint and an interior midpoint of every interval.

## Results
The 2,300 triples contain 3,500 nondominated occurrences; 37 nondominated occurrences in 37 triples cannot maximize any linear weighted score even allowing ties and endpoint weights. A further 26 nondominated occurrences are supported only at a singleton weight (tie or endpoint). For the witness (0,4), (1,1), (4,0), the middle point is nondominated yet never a weighted-sum winner: one endpoint scores at least 2, while the middle always scores 1. The historical two-item arithmetic gives B, B, tie, A, A at weights 0,1/4,1/2,3/4,1. These counts are of finite artificial point sets, not frequencies of social decisions.

## Alternatives, assumptions and falsifier
A weighted score can be an explicit decision preference and may be adequate if the aim is a single supported optimum. Keeping a nondominated set is useful for preserving tradeoffs, not a reason to choose every option. Constraints, nonlinear preferences, measurement reliability and causal evidence about utility require independent treatment. Visibility may proxy quality under some circumstances; utility and propagation are stipulated scores here, with no actual social observations or inference concerning institutions or organisms. A falsifier of a count is a mismatch with exact breakpoint enumeration; a real-world extension requires independently established measures and transparent scope. No general selection mechanism is inferred across systems.

## Implementation possibility and reproducibility
A read-only proposal register may retain separate visibility and outcome-evidence fields and expose nondominated alternatives without automatic ranking or operational adoption. This is a theoretical bridge, not any live governance decision. Run MMM-MAIN-037-CODE.py and MMM-MAIN-037-TEST.py together. Exact rational support and independent breakpoint oracle; no expert peer review.

## Sources
1. Stanford Encyclopedia of Philosophy, Cultural Evolution. https://plato.stanford.edu/entries/evolution-cultural/ (accessed 2026-12-28; transmission cues and biases).
2. The Power of the Weighted Sum Scalarization for Approximating Multiobjective Optimization Problems. https://link.springer.com/article/10.1007/s00224-021-10066-5 (accessed 2026-12-28; supported and unsupported solutions).
