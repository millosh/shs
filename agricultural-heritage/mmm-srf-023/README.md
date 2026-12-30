# Locality-deletion sensitivity of reported traditional pear harvest-date coverage in one Serbian study

**SHS release MMM-SRF-023 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · agricultural heritage documentation methods note · 2026-12-30

**Abstract.** A published inventory of fifteen old pear cultivars or landraces documents a July-to-October span. Removing the largest represented locality in a hypothetical archival completeness check reduces the documented date span from 74 to 28 elapsed days. This is a sensitivity of the published inventory, not a recommendation for growing or harvesting.

## Source
Marić, S., Glišić, I., Milošević, N., Tomić, J., Milinković, M., Radičević, S., Đorđević, M. (2024), “In situ evaluation of autochthonous pear (Pyrus communis L.) genotypes grown in the central and southwest Serbia region,” *Journal of Pomology* 58(221–222), 69–80, Table 1, [doi:10.18485/pomology.2024.58.221_222.1](https://www.casopisnvd.rs/pdf-dow/58_221-222/1.pdf#page=5). The study describes 2020/2021 material sampled in individual growers' orchards and uses assigned codes for some unknown landraces. Recognize the researchers and local growers underlying this documentation. No orchard coordinates or practitioner-identifying details are reproduced. The [Natural History Museum exhibition description](https://nmar.rs/the-old-and-the-gone-fruits-of-serbia-2/) situates such fruits in traditional cultural landscapes, with uncertain origin for many varieties.

## Method and results
Transcribe month/day and locality only from Table 1. Counts: Progoreoci 2, Jezdina 11, Samaila 1, Gornji Milanovac 1. Month counts July 5, August 7, September 1, October 2. Treat listed month/day as a common non-wrapping seasonal calendar and measure maximum minus minimum ordinal day. Full span 74 days, 23 July to 5 October. Delete each locality's records in turn: remaining spans 69,28,74,74 days respectively in the listed order. Independent all-pair month-offset calculations confirm. A deletion is a simulated absence from the documentation, not removal from a real collection or an agricultural action.

## Interpretation
The largest locality contains the last-dated records and contributes substantially to the documented span; losing its documentation changes the apparent temporal range. Different selections, repeat years and location-specific conditions can alter dates. The table does not identify nationwide cultivation practice, genetic diversity, origin, climate trends, harvest recommendations or utility. Source correction or calculation mismatch falsifies the numeric result. The method supports an archive-completeness check and highlights spatial sampling imbalance. No claims of efficacy, treatment, dosing or preparation. Code and exact results use only published aggregate locality/date labels; expert review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-023-CODE.py
python3 MMM-SRF-023-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Original Marić et al. Table 1 confirms all fifteen locality/month-day rows and endpoints; independent calendar calculations agree. No private orchard coordinates, individual identities or cultivar-level claim reproduced.
