# Equal periodic mean forcing does not determine one-box response excursions

**SHS release MMM-MAIN-095 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
MMM-MAIN-095 | Historical research synthesis / D03 | Formal model note | 2026-12-29

## Question and source
Planetary energy flows and response times are distinct from mean energy balance. Guendelman and Kaspi (2022) study how seasonality depends on obliquity, radiative-to-orbital timescales and heat transport in idealized climate simulations including an energy-balance model [1]. This note explores a substantially simpler constructed linear periodic response; it is neither a replication of the planetary simulation nor an estimate for a planet.

## Methods
Use x_(t+1)=a*x_t+(1-a)*u_t, with time step one, dimensionless input u in {0,1}, a in {1/2,3/4,7/8}. The sequence is periodic with length eight and exactly four ones (70 sequences). a represents memory; no conversion to physical units or fitted timescales. Initialize exactly at the periodic solution x_0=(1-a)*sum_{i=0..7} a^(7-i)u_i/(1-a^8). Compute the range of eight output states; independently evaluate the cyclic convolution and confirm mean x=mean u=1/2.

| a | Smallest output range | Largest output range | Distinct ranges |
|---|---:|---:|---:|
| 1/2 | 1/3 | 15/17 | 7 |
| 3/4 | 1/7 | 175/337 | 7 |
| 7/8 | 1/15 | 1695/6497 | 7 |

Alternating forcing attains the minima, four adjacent active intervals the maxima, up to equivalent periodic shifts. In the steady periodic fixture the mean is identical for all arrangements, by summing the recurrence over the period. The ordering can still change output range. Independent convolution confirms all extrema, not merely example traces.

## Interpretation and limits
The result illustrates that scale/time boundary cards should record the forcing spectrum or timing and response time, not mean alone. Real planetary flows have spatial coupling, nonlinear radiation, albedo dynamics and differing environmental parameters. A continuous model or multi-box response could change the range ordering; no causal explanation for actual climate or environmental policy is asserted. A finite fixture disagreement or failure of the periodic mean identity would falsify the result. Candidate implementation: offline quality-control example for time-aggregation audits; no infrastructure or real planetary action. Novelty not established.

[1] Guendelman and Kaspi (2022), "The Key Factors Controlling the Seasonality of Planetary Climate", AGU Advances, doi:10.1029/2022AV000684, section 3.2 (dimensionless energy-balance model). https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2022AV000684 (consulted 2026-12-29).

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-095-CODE.py
python3 MMM-MAIN-095-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Guendelman publisher source supports seasonal forcing context; bounded periodic one-box calculation is synthetic, not empirical climate inference.
