# Century transitions defeat a year-constant Julian–Gregorian date offset

**SHS release MMM-MAIN-120 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · comparative religious and historical documentary methods · candidate SHS internal review completed; external disciplinary review pending.

## Question and historical scope
The US Naval Observatory's [Julian Date Converter](https://aa.usno.navy.mil/data/JulianDate) explains the Julian and Gregorian leap-year rules and the historical variation in civil adoption. Religious and civil archival dates can use different calendars. We examine a mathematical normalization issue, not the actual liturgical schedule of any church, tradition or country. Whether a date is Julian, Gregorian, another calendar, or unresolved is a documentary question before conversion; "Julian date" (continuous astronomical day number) is not a Julian calendar label.

## Method
Enumerate every date label valid in both *proleptic* calendars in years 1900–2400 inclusive. Compute independently the integer astronomical day number (same noon convention for both) for each and subtract Gregorian from Julian. Compare two naive approximations: use the year's January 1 offset for every label, or its March 1 offset. Exclude and explicitly count Julian-only February 29 labels; they cannot be represented as same-label Gregorian dates. The continuous-day differences interest us, not actual observed events. An independent algorithm advances a Gregorian ordinal from the corresponding 1900 Julian New Year, incrementing once per Julian day.

## Results
Of 182,987 shared labels, four years have within-year offset transitions: 1900 (12→13), 2100 (13→14), 2200 (14→15), 2300 (15→16). The January approximation fails on 1,224 labels (306 per split year); March fails on 236 (59 per split year). Four extra Julian February 29 labels require explicit conversion rather than adding a same-label difference. Years 2000 and 2400 do not split. This is an exact calendar arithmetic result, not an empirical frequency of dating errors or historical records. The enumerated counts independently reproduce the known leap rule.

## Interpretation and falsification
A fixed offset is valid for the stated shared-label domain within ordinary years, not every century year. An alternative is to preserve both named calendar labels and their source rather than convert uncertain metadata. Actual institutions may use different calendar systems, revised Julian rules, distinct day boundaries or local adoption dates; this work does not model them. Any inconsistent offset from the independent ordinal sweep or correction of the stipulated rule falsifies the fixture. A practical offline annotation validator can demand named calendar and date validity and retain original text metadata. No canonical chronology or religious claim follows. Same-author alternate oracle passed; independent historical/technical review remains pending. Python 3 standard library only.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-120-CODE.py
python3 MMM-MAIN-120-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. USNO confirms calendar leap-year rules, historical adoption variation and continuous JD distinction. 182987 common labels and four century splits independently verified; proleptic arithmetic only.
