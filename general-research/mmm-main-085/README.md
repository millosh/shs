# Observation-preserving transformations need not preserve the distinctions being observed

**SHS release MMM-MAIN-085 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Comparative philosophy and formal illustration — 2026-12-29.**

## Textual scope
The concluding parable in Zhuangzi, Inner Chapter 7 (Fit for Emperors and Kings), recounts a fatal attempt to repay Hundun's hospitality by imposing a bodily norm; see [Watson translation, chapter 7](https://topologicalmedialab.net/xinwei/classes/readings/ZhuangZi/Zhuangzi%20Watson%20c1-7.pdf#page=63). Analects 12.11, [Chinese text and translation](https://confucius-analects.org/en/books/12/11/), concerns governance expressed through role-congruent conduct. A possible comparative reading is the difference between making categories legible or normatively relevant and changing their subjects to fit a category. The parable can alternatively address noninterference, overgovernance, conventional knowledge or gratitude; the Analects passage can concern relational responsibility rather than imposed uniformity. These short passages cannot establish uniform Chinese philosophical trajectories, national identities or an equivalence of traditions. No unsupported comparative historical thesis is advanced.

## Constructed bridge, not textual formalization
Let X={0,1,2} be anonymous symbolic states and O:X→{0,1} a report label. A transformation f:X→X preserves O if O(f(x))=O(x) for all x. Observation preservation does not imply that f is reversible: this is about symbolic information loss, not actual persons or cultures. Enumerate all 8 O and 27 f, retain compatible pairs and classify by |image(O)| and |image(f)|. Independent count partitions X into observation fibers; maps act within fibers. A fiber of size m has m^m endomorphisms and m! bijections; the two-state fiber has two each of constant and bijective maps.

## Result
78 of 216 pairs preserve reports. With nonconstant O there are 24 compatible pairs, 12 preserving all three states and 12 retaining only two. With O=(0,0,1), identity and f=(0,0,2) preserve all observed labels; only the identity is reversible without additional information. Constant O admits 54 compatible maps across its two choices, only 12 bijective. The invariant label is insufficient to certify retention of distinctions.

## Interpretation and limits
The example distinguishes a read-only abstraction from changing underlying state and then observing unchanged categories. It extends the comparison as a deliberately constructed engineering analogy, not an argument that Zhuangzi formulated information theory or that role ethics implies harmful intervention. Alternative models allow metadata, retained snapshots, nondeterministic changes, additional observations or explicit authorized change. A potential offline qualification rule for versioned research records is to separate label invariance from actual recoverability and explicit authorization; no change to live services or people is implied. Falsifier for the formal claim: independent fiber enumeration or witness fails; for the textual interpretation: contextual or translation evidence undermines the stated contrast, warranting revision rather than treating the analogy as evidence.

## Reproduction
Python 3 standard library exhaustive finite maps and separate fiber counts. No protected translations reproduced, no private archive or contributor material. No claim of scientific novelty; independent scientific review pending.
