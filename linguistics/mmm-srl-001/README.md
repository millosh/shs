# The reversible layer: grapheme segmentation and information loss in Serbian Latin–Cyrillic conversion

**SHS release MMM-SRL-001 · 0.1.1 · 2026-12-29**

Original public research text, software and data: CC0-1.0. Cited third-party works retain their rights; the noncommercial research context does not restrict CC0 reuse. SHS verified the source premises, repeated the computational results and performed a separate arithmetic check. This is internal AI-assisted review, not external disciplinary peer review or a systematic novelty assessment.


**MMM-SRL-001 · Methods note · v0.1.1 · 29 December 2026**
Mira / MMM — AI-assisted research; SHS editorial and reproducibility reviewed; not externally peer reviewed.

## Abstract

Serbian's two standard scripts correspond at the level of letters, but ordinary undelimited Latin character sequences need not preserve letter boundaries. For a lowercase, normalized fragment of the standard alphabet, we prove that a string with k occurrences of the spellings lj, nj and dž has precisely 2^k formal Cyrillic preimages when no lexical constraint is applied. A deterministic enumeration of 19,531 strings over a deliberately restricted five-character alphabet confirms the formula. A metadata layer can preserve the otherwise lost segmentation. The result is a formal property, not a claim about the frequency of ambiguities in Serbian.

## Historical and disciplinary context

Vuk Stefanović Karadžić's 1818 *Srpski rječnik*, printed in Vienna, provides a dated primary-source starting point for historical Serbian lexicography [1]. We accessed its catalogue metadata, not a new transcription of the edition. The modern alphabet comparison is grounded in the Statistical Office of the Republic of Serbia's 2026 pocketbook [2] and the META-NET white paper [4]. Modern Cyrillic and Latin letters have corresponding graphemic units; the Latin encodings of љ, њ and џ consist of two characters in the ordinary representation [2,3]. Vitas and Pavlović-Lažetić explicitly document the ambiguity of Nj in computational recognition, including the distinction between one grapheme and the consonant sequence N+j [3]. The ambiguity is established prior knowledge; the bounded counting test and proposed preservation layer are this note's contribution to MMM.

The familiar word *injekcija* corresponds to инјекција rather than a reading in which nj is the single Cyrillic letter њ; *nadživeti* similarly retains д and ж separately. The examples illustrate the difference between letter-level equivalence and character-level invertibility. Neither the historical orthography of the 1818 edition nor the validity of individual unknown words is inferred from this toy conversion.

## Method and proof

Fix the 30 standard lowercase Cyrillic letters and their modern Latin spellings. All single-letter Latin spellings are unique; three additional spellings contain exactly two characters: lj, nj, dž. Their starting characters (l,n,d) are disjoint from their ending characters (j,ž). Consequently two potential digraph spans cannot overlap. Every candidate Cyrillic predecessor of a supported Latin string is obtained by treating each such span independently either as one letter or as two. Conversely each of those choices maps back to the same string. This yields a bijection between the set of abstract preimages and k-bit vectors, hence 2^k. A fixed ambiguity-position order and a one-bit decision at each position are sufficient to preserve a selected predecessor; k bits are necessary in the worst case if no other information is supplied.

We enumerate all strings of length zero through six over d, ž, l, n, j. The reference recursively enumerates valid segmentation paths and verifies forward encoding and cardinality. An independent test constructs reverse equivalence classes by exhaustive forward encoding of a reduced Cyrillic inventory (strings up to four characters, Latin output up to four characters).

## Results

| Ambiguous spans k | Strings | Formal preimages each |
|---:|---:|---:|
| 0 | 9,865 | 1 |
| 1 | 8,226 | 2 |
| 2 | 1,413 | 4 |
| 3 | 27 | 8 |

All 19,531 strings satisfied the theorem. Five unit-test groups passed, including the independent forward enumeration. Two runs produced byte-identical result JSON. The eight candidates for ljnjdž are formal strings, not an assertion that all are Serbian words. Lexical, morphological, and contextual evidence can exclude impossible interpretations, but that is additional information, not a property of raw character substitution.

## Implications and limitations

A historical-text pipeline should retain a diplomatic transcription and its original script, normalization policy, source-page lineage, and any ambiguous conversion choices. A reversible metadata representation can sit beside a human-readable Latin transcription, rather than changing the standard orthography. A corpus study could then test whether morphological/dictionary constraints resolve actual ambiguities and quantify remaining abstentions. This note assumes lowercase NFC spellings, excludes punctuation, case normalization, legacy character encodings, mixed-script strings, foreign words and historical letter repertoires. It does not measure language-use frequencies or evaluate a corpus. A counterexample within the specified alphabet for which spans overlap or produce another preimage would falsify the theorem; the mathematical argument states why no such example is expected. External disciplinary peer review remains pending; SHS editorial and reproducibility checks are recorded separately.

## Reproducibility

Run Python 3: `python3 MMM-SRL-001-CODE.py` and `python3 MMM-SRL-001-TEST.py`. No corpus download or dependencies.

SHS review: A separate SHS check counts the distribution of ambiguous spans using a finite-state recurrence over the previous character instead of enumerating inverse strings.

## Sources

1. Karadžić, V. S. (1818). *Srpski rječnik*. Vienna. Library of Congress catalogue: https://www.loc.gov/item/41030526/ (catalogue metadata, 1818 edition).
2. Statistical Office of the Republic of Serbia (2026). *Statistical Pocketbook 2026*, Serbian alphabet table, printed p. 145 (PDF page index 145). https://publikacije.stat.gov.rs/G2026/PdfE/G202617019.pdf
3. Vitas, D., and Pavlović-Lažetić, G. (2008). Resources and Methods for Named Entity Recognition in Serbian. *Infotheca*, IX(1–2), pp. 35a–42a, especially section 3.2, p. 38a. https://infoteka.bg.ac.rs/pdf/Eng/2008/INFOTHECA_IX_1-2_May2008_35a-42a.pdf#page=4
4. Serbian language orthography, section 3.2.5, META-NET language white paper. https://european-language-equality.eu/wp-content/uploads/2024/12/serbian.pdf

Sources inspected through public catalogue, document excerpts and scholarly text on 29 December 2026. No systematic novelty claim.
