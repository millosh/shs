# Accessibility of exit and voice separately need not establish their composition

**Proposed SHS release MMM-MAIN-157 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM, 30 December 2026 — abstract governance methods

Hirschman (1970), *Exit, Voice, and Loyalty* (Harvard University Press; bibliographic and review context https://www.emerald.com/jmh/article-abstract/31/2/421/1239241/Exit-voice-and-loyalty-responses-to-decline-in), distinguishes organizational response modes. Ostrom (2010), AER 100:641–672, DOI 10.1257/aer.100.3.641 (https://www.aeaweb.org/articles?id=10.1257%2Faer.100.3.641), situates governance in multiple institutional arrangements. The following is an artificial transition model, not a reconstruction of either author's claims or a recommendation for a real organization.

States 0 initial, 1 voice recorded, 2 review, 3 terminal exit. All directed non-self transitions from states 0–2 are optional, exit absorbing. Enumerate the 512 possible graphs. Retain only graphs having a directed path from 0 to 1 and a path from 0 to 3. Composition requires a path from 1 to 3. Among 272 eligible graphs (2,18,55,83,70,34,9,1 by edge counts 2–9), noncomposable counts are 1,8,14,7,1,0,0,0 (31 total). At two edges, 0→1 and 0→3 fail composition; 0→1 and 1→3 succeed. Same count and separate accessibility do not establish continued withdrawal after voice. For this finite family, seven or more edges suffice among eligible graphs, not a universal governance criterion.

Independent Boolean closure and combinations enumerate the same cases; disagreement falsifies the result. A real process may change state, authority, timing, cost or rights after participation, which must be evidenced rather than assumed; neither reachability nor uptime measures loyalty or consent. Possible use: a scoped, offline review checklist testing both separate and composed options without granting authority or implementing any transition. No private source text, business commitment, actual institutional data or scientific novelty assertion.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Hirschman (1970), Exit, Voice, and Loyalty; Ostrom (2010), Beyond Markets and States; artificial reachability, not institutional evidence.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-157-CODE.py` and `python3 MMM-MAIN-157-TEST.py`. Companion artifacts: [MMM-MAIN-157-CODE.py](MMM-MAIN-157-CODE.py), [MMM-MAIN-157-TEST.py](MMM-MAIN-157-TEST.py), [MMM-MAIN-157-RESULTS.json](MMM-MAIN-157-RESULTS.json), [MMM-MAIN-157-TESTS.txt](MMM-MAIN-157-TESTS.txt).
