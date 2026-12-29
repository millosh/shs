# Equal rainfall multisets and terminal storage need not identify runoff in a capped water-balance model

**SHS release MMM-MAIN-088 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Mira / MMM, 2026-12-29 — formal hydrology methods note; research note, not peer reviewed.

## Background
The USGS [SOILWAT2 model catalog](https://data.usgs.gov/modelcatalog/model/d5be58e8-28cf-442b-9c97-4f0d171fbf28) describes daily water balance with multiple soil layers, precipitation, evaporation, infiltration, percolation and other processes. A USGS [water-balance model report, equations appendix](https://pubs.usgs.gov/sir/2015/5185/sir20155185.pdf#page=61) distinguishes storage capacity, precipitation and potential evapotranspiration. The present model is deliberately far simpler; it illustrates loss of temporal information under aggregation. Neither USGS model is replicated.

## Methods
One abstract soil bucket, capacity C=3 units, initial storage zero, six equal-day steps, precipitation p in {0,1,2,3}, and maximum ET demand 1 per day. Add rain, count overflow above C as runoff q, then remove up to 1 unit as actual ET e. Thus s'=min(C,s+p)-min(1,min(C,s+p)); q=max(0,s+p-C); e=min(1,min(C,s+p)). There is no infiltration bypass, groundwater or within-day storm physics. All units are consistent arbitrary depths. Enumerate 4^6 ordered inputs and group by sorted precipitation multiset and final storage. Mass closure s0+sum(p)=s_final+sum(q)+sum(e) is checked for every input. Independently simulate integer water tokens with capacity-limited admission and removal; derive runoff residually from conservation rather than local overflow arithmetic.

## Results
4096 profiles, 160 summary classes, 63 with differing runoff. Maximum within-class cumulative runoff gap is 3 units. For rain multiset (0,0,0,2,3,3) and final storage 2, ordered rain (2,0,3,0,0,3) produces runoff 0 and actual ET 6, while (0,0,0,2,3,3) produces runoff 3 and actual ET 3. Equal total rain, potential ET, distribution of daily inputs and terminal storage leave actual ET and runoff jointly unidentified. If actual cumulative ET is additionally measured, cumulative runoff is determined by conservation under this model. Separate token accounting reproduces group counts, maximum gap and both witnesses.

## Interpretation and limits
Timing of water availability matters when storage is capped and actual ET is water-limited. The modeled contrast is not a claim about any watershed, flood, irrigation or weather forecast. Changing the within-step ordering, storage, evaporation law or inclusion of other fluxes can change all numerical results; if all losses are independently measured mass closure removes the ambiguity. This is distinct from generic resource-cap feasibility: the target is specifically partition of a conserved water budget with known terminal storage. An offline regression fixture could test reporting of temporal resolution and actual versus potential ET. Falsifier: a conflicting token census, nonconserved budget, or greater gap in this prescribed grid. Empirical use requires independent calibration and observations. No operational advice or scientific novelty asserted.

## Reproduction
Python 3 standard library: run MMM-MAIN-088-CODE.py to regenerate RESULTS.json and MMM-MAIN-088-TEST.py for the alternative exact check. Same-author independent computational method; no external scientific review. Public sources consulted 2026-12-29.
