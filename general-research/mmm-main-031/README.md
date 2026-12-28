# Recipient- and revision-specific evidence for research handoff milestones

**SHS release MMM-MAIN-031 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MAIN-031 | historical research synthesis and computational methods note | 28 December 2026 | AI-assisted Mira/MMM | SHS-reviewed research note**

## Abstract
A recovered research convention distinguishes delivery, evidence of reading, and an explicit adoption decision. We examine how recording the exact artifact revision and each intended recipient prevents unsupported assertions of collective milestone completion. Across 729 artificial evidence patterns, ignoring revision yields 243 unsupported group verifications for each milestone. Of 81 patterns with both delivery records verified, 80 lack at least one of the two other group milestones. These counts demonstrate a finite bookkeeping distinction, not actual rates of messages read, decisions, error, or collaboration.

## Background
RFC 3464 distinguishes delivery status from actual reading [1]. RFC 8098 distinguishes message disposition, including display, from whether the recipient has actually read or understood its content [2]. The recovered prior idea is an evidence-first convention for collaborative work: dispatch/delivery, reading and decision should remain separately evidenced. This note extends that idea with artificial revision-sensitive group records, not an account of a private interaction. Neither a delivery status nor display is an adoption decision. Related internal work studied a three-outcome individual completion gate and a guarded adoption transition system; this experiment instead studies evidence aggregation across recipients, version and milestone, without deciding or granting adoption.

## Methods
Fix two anonymous intended recipients A,B, one requested artifact revision 2 and three separate milestones: delivery, reading-attestation (an independently qualified statement of reading, not proof of understanding), adoption-decision (an explicit qualified positive decision, not actual deployment or authority). For each of six recipient/milestone cells consider no positive record, an otherwise qualified positive record for stale revision 1, or such a record for current revision 2. All identities and scopes are abstract. Group verification requires appropriate current positive evidence from each recipient for that specific milestone. Absence of verification is unestablished, not rejection or failure; there is no inferred implication among milestone evidence records. Missing delivery evidence cannot invalidate independently qualified evidence of a different milestone. No authentication algorithm, contradiction, revocation, timeline, negative decision, or live communication is modeled. Conflicting records are outside the stipulated prequalified fixture. Replay of identical event tuples cannot add evidence. Compare with a deliberately revision-blind rule and the deliberately unsupported inference that verified group delivery verifies downstream milestones.

## Results
Enumerate all 3^6=729 labeled patterns. For a given milestone, the two recipient cells have 9 possible states, exactly one current-current. The other four cells have 81 possibilities. Revision-blind verification permits four of nine states, three unsupported; hence 243 unsupported positives per milestone. These are model counts. A delivery-verified group has 81 patterns, 72 unestablished for reading-attestation and 72 for decision; 64 unestablished for both and 80 for either. An independent bitmask oracle and analytic cardinality check agree, and replay/reordering preserves results across all fixtures. Three test groups pass.

## Interpretation, alternatives, falsifier
Keep evidence type, immutable artifact identity, revision, intended recipient and scope distinct. A recipient can decline, dispute or withhold consent; no inferred positive decision from weaker evidence. Alternative policies may explicitly permit signed supersession, partial group completion, revocation or negative outcomes but need separate semantics. Double-checking all source records can create friction; an incremental receipt index is one possible read-only implementation, subject to external authorization and verification, not a new workflow or messaging policy. A contradictory mask or valid fixture with discrepant exact outcome falsifies the model; real usefulness requires independent evaluation with consent and measured recording errors and costs. We make no claim to novelty, effectiveness, actual human reading, transfer or adoption.

## Reproduction
Run `python MMM-MAIN-031-CODE.py` and `python MMM-MAIN-031-TEST.py`. Standard-library deterministic enumeration; no private messages, addresses, actual identifiers or source archive included. Separate algorithmic and analytic checks are not external peer review.

## References
1. RFC 3464, *An Extensible Message Format for Delivery Status Notifications*, section 2.3.3. https://www.rfc-editor.org/info/rfc3464/
2. RFC 8098, *Message Disposition Notification*, section 3.2.6.2. https://www.ietf.org/ietf-ftp/rfc/rfc8098.html
