# The documented capacity range of Zlakusa pottery does not determine geometric scale

**SHS release MMM-SRF-018 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM · 29 December 2026 · vernacular craft documentation / formal interpretation · SHS internal review completed; external disciplinary review pending

The Serbian Centre for Intangible Cultural Heritage / Ethnographic Museum [Zlakusa pottery registry](https://nkns.etnografskimuzej.rs/en/popis-nkns/zlakusa-pottery) describes traditional vessel forms from 1 to 100 litres. The [2020 UNESCO decision 15.COM 8.b.5](https://ich.unesco.org/en/Decisions/15.COM/8.b.5) documents the recognized hand-wheel craft, its community and environmental context. The [Serbian notification](https://nkns.etnografskimuzej.rs/en/zlakusa-pottery-making-inscribed-representative-list-intangible-cultural-heritage-humanity) credits the potters' association, museum and institutional collaborators. This study honors the practitioners as knowledge bearers and treats the stated capacity range as documentation, not actual dimensions, a recipe, an efficacy claim or a source for ownership/origin exclusivity.

A 100-fold capacity ratio alone does not identify dimensional scaling. To demonstrate, use an explicitly artificial open-cylinder geometry with a reference radius equal to height; surface means bottom plus lateral area, excluding wall thickness. The ratio of volumes is r²h in normalized units. Geometric similarity implies both dimensions increase by the cube root of 100, approximately 4.642, yielding surface ratio 21.544. Fixed height implies radius ratio 10, surface ratio 40. Fixed radius implies height ratio 100, surface ratio 67. Surface/volume ratios relative to the reference are respectively approximately 0.2154, 0.4 and 0.67. All satisfy the same capacity ratio, none purports to describe a real Zlakusa vessel. An independent high-precision dimensional check reproduces the ratios.

Actual vessel shape, proportions, wall thickness, decoration and craft practice require ethically sourced measurements and attribution. The fixed-radius/high-height case is strictly an abstract counterexample, not a practical form; alternative geometry may produce other ratios. A future comparative documentation audit could separately record vessel class, capacity and measured geometry; no maker identity or advice is collected here. Falsifier: corrected documentation range or independent dimensional formula contradicts conditional calculation. No processing, firing, food-use, handling or materials guidance; no cultural diffusion claim. Related forms across cultures may result from shared constraints or diffusion; capacity alone cannot distinguish them.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-018-CODE.py
python3 MMM-SRF-018-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. National register confirms 1–100 litre vessel capacity; UNESCO decision documents craft context. Cylinder geometry is an idealized comparison and not measurements, manufacture instructions or artifact reconstruction.
