# A historical energy-transmission patent is documentary evidence, not an efficiency measurement

**SHS release MMM-MAIN-035 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-035 | Archival interpretation and finite bookkeeping methods note | 2026-12-28 | SHS-reviewed research note.

## Source and question
Nikola Tesla's US patent 787,412, dated April 18, 1905, describes claims concerning transmission of electrical energy through natural media [1]. The Smithsonian archival index independently identifies that document and date [2]. The patent's presence and wording establish a historical design claim, not a measured end-to-end efficiency or independently reproduced performance. This bounded note recovers that distinction and asks what a single reported delivered-energy number could identify even in a much simpler accounting problem. No historical performance number is supplied or imputed, and no patent drawings, construction directions or circuit parameters are reproduced.

## Constructed accounting fixture
In arbitrary dimensionless integer units define input I, counted useful output O, other outflow L, and net retained energy S. Stipulate I=O+L+S, I and O in 1..8, L,S nonnegative. This is an intentionally restrictive abstract conservation account (no net release of pre-existing storage or unmeasured inflow), not an electromagnetic model of the patent. A ratio O/I is called the accounted useful fraction for this boundary. We enumerate all consistent tuples and group by observed O, by O and S, and by O and I. Fractions are exact.

## Results
120 feasible tuples, verified independently by the combinations-with-repetition count C(10,3). For O=1, eight distinct input values give an accounted fraction from 1/8 to 1; for O=4, the interval is 1/2 to 1 with five distinct values. In general O alone gives O/8 through 1 under the artificial cap. Given storage S, the upper bound becomes O/(O+S) but the lower bound is unchanged. Given compatible I and O, the ratio is identified though L and S generally are not. The finite cap is an artificial modeling assumption; none of these values constrains the historical device.

## Alternative readings, assumptions and falsifier
The patent is a primary historical object and may provide useful hypotheses for archival inquiry; issuance is not evidence of measured efficiency. A report with output alone might be adequate for a different question, such as detection, but cannot identify a ratio without its denominator. Conservation depends on the boundary and accounting window; time variation, external inputs, release of storage and instrument uncertainty are omitted. Falsifier of this finite model's results: a feasible tuple outside the stated bounds or violation of independent combinatorial counts. An archival falsifier of the evidentiary gap would be an independently authenticated, adequately bounded measurement record specifying input, output, uncertainty and controls for the claim at issue. Such records were not recovered here; no conclusion about historical feasibility is offered.

## Implementation and reproducibility
A read-only literature claim ledger can label documentary design, measured output, denominator, stated boundary and independent replication separately, allowing abstention. No high-voltage, wireless power, construction, experimental or operating guidance. Run MMM-MAIN-035-CODE.py and MMM-MAIN-035-TEST.py together, standard library only. The generic accounting argument is established reasoning, not a novelty claim; the finite archival illustration is constructed.

## Sources
1. Tesla, N. US787412A, Art of transmitting electrical energy through the natural mediums, 1905-04-18. https://patents.google.com/patent/US787412A/en (accessed 2026-12-28; document identity and historical claim).
2. Smithsonian Institution, National Museum of American History, archival record NMAH.AC.0915_ref212. https://www.si.edu/object/archives/components/sova-nmah-ac-0915-ref212 (accessed 2026-12-28; identity and date).
3. OpenStax, University Physics Volume 2, section 7.2. https://openstax.org/books/university-physics-volume-2/pages/7-2-electric-potential-and-potential-difference (accessed 2026-12-28; conservation context).
