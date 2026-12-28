# Equal market concentration does not identify label-resolved share change

**SHS release MMM-MAIN-028 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — formal industrial-organization methods note, 2026-12-28. research note; not peer reviewed.

## Context and question
The [US Department of Justice HHI definition](https://www.justice.gov/atr/herfindahl-hirschman-index) describes the index as a sum of squared firm shares. The public abstract of [Market Share Instability and the Dynamics of Competition (2006)](https://ideas.repec.org/a/kap/revind/v28y2006i2p165-182.html) distinguishes share mobility and concentration in empirical industry analysis. That literature motivates but does not establish our finite synthetic results. We ask whether unchanged HHI identifies unchanged distribution between fixed labels or even the unordered profile. No real industry, commercial plan, legal advice, competitor data or inference about market power is included.

## Model and method
Three fixed anonymous labels; nonnegative integer counts with total 12, interpreted as shares p_i/12. All 91 vectors and 4,095 unordered distinct pairs. H=sum(p_i²)/144 in fractional units; conventional percentage-squared HHI would multiply by 10,000. Label-resolved change D=sum(|p_i−q_i|)/24, the total variation distance. For equal-H pairs count distinct sorted profiles (non-permutational collisions) and unique maximum identity changes; if either endpoint has tied largest shares mark tie separately. This comparison is symmetric, not a time-series estimate. Exhaustively enumerate; independent exact Fraction bucket oracle uses overlap D=1−sum(min(p_i,q_i))/12 and explicit leader sets.

## Results
288 distinct pairs have equal H; among these 90 have different sorted profiles, so not merely label permutations. 204 have changed unique leaders, 60 retain a unique leader and 24 have a tied leader at one or both endpoints. Example p=(0,5,7), q=(1,3,8): H=74/144 each and D=2/12. Maximum D=1 is obtained for (12,0,0) versus (0,12,0), both H=1. These finite counts are not empirical rates. The latter example follows because total variation is bounded by one and the concentrated vectors have disjoint support.

## Interpretation, alternatives, falsifier
Static concentration is one summary of size distribution; identity-resolved shifts require additional information. Label changes could reflect reclassification rather than actual switching; fixed consistent identity and market boundary assumptions matter. Equal H does not establish competitive pressure, concentration policy, welfare, causality, consumer switching or actual firm turnover. An alternative diagnostic compares consistent time-indexed share profiles, entry/exit and uncertainty separately; real data and definitions would require independent qualification. Proposed implementation is a read-only synthetic statistics exercise reporting both H and D; no business advice, campaign, or production change. Falsifier: independent bucket/overlap oracle disagrees or explicit same-H collision does not reproduce. Scientifically novel status unestablished.

## Reproducibility
Run python3 MMM-MAIN-028-CODE.py and python3 MMM-MAIN-028-TEST.py. Three exact cross-checks pass, same author independent algorithmic logic, not expert review.
