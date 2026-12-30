# Similarity and undirected contact-component summaries do not determine minimum origin count in an abstract history model

**SHS release MMM-MAIN-135 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · formal comparative-method note · 2026-12-30

**Abstract.** In a deliberately constrained five-node historical toy model, even fixing the number of motif-present sites, possible connections between them and undirected component count does not identify a minimum number of independent origin events. The result is a mathematical caution against treating observed resemblance or contact connectivity as evidence of a unique history.

## Source context
Franz Boas (1896), “The Limitations of the Comparative Method of Anthropology,” *Science* 4(103), 901–908, [doi:10.1126/science.4.103.901](https://pubmed.ncbi.nlm.nih.gov/17815436/), distinguishes common-appearing phenomena from established histories of development, including diffusion and independent development. See the discussion on pp. 904–907 in the [public historical scan](https://hantuem2011.wordpress.com/wp-content/uploads/2014/07/boas1896-the-limitations-of-comparative-method-in-anthropology.pdf). This model is a new abstract illustration, not an account of a real historical tradition or reconstruction of any previous demonstration.

## Model and computation
Five anonymous ordered sites have any of ten forward directed edges (hypothetical opportunity for transmission, not actual transmission). Any nonempty subset has a binary motif presence. Restrict transmission to edges between present sites; each such site either originates or receives from a present predecessor. Under this model, minimum seeds equal the number of zero-indegree present vertices: each needs a seed and all other vertices are reachable from an earlier root by acyclicity. Fix presence count, induced edge count and number of undirected components. Enumerate 1024 graphs ×31 subsets=31,744 fixtures. Independent verification exhaustively searches seed subsets and computes undirected components by union.

## Results
Thirty observed classes, 15 ambiguous. With five present sites, four induced edges and one undirected component, count distribution is 1 seed (24 graphs), 2 (72), 3 (28), 4 (1). The maximum spread is three. Hence even connected possible-contact graphs can have different minimal seed counts at fixed edge and vertex totals. The fixtures are not equiprobable historical hypotheses.

## Scope
Direction, chronology, actual contact, independently attested presence and transmission are distinguishable evidence. If transmission may cross unobserved sites, losses, reinvention or backflow occur, the model changes. Minimum seed count is not a historical estimate or proof of independent invention. Genuine motif comparison requires community and practitioner attribution, detailed local history and source criticism. Corrected model assumptions or alternate computation can falsify the formal claim; real historical inference needs independent dated evidence. Offline comparative dossier audit is a possible use.  Python code and separate exact check are provided, not external peer review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-135-CODE.py
python3 MMM-MAIN-135-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Boas 1896 text p.905 confirms resemblance does not certify same development. 31744 synthetic fixtures and seed minima match explicit reachability/seed enumeration. No attribution of actual history.
