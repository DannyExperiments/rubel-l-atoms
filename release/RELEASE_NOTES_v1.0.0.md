# v1.0.0 — draft release notes

This candidate release records an AI-assisted proposed resolution of Rubel's
Function Theory Problem 5.55 and a qualified negative answer to Problem 2.56
under the manuscript's compact-escape convention.

## Main result

For every nonconstant analytic function `alpha` on the unit disk,
`alpha` is an L-atom if and only if `alpha` is univalent.

## Qualified companion result

For `n >= 2` and `2 <= k <= n`, the monomial
`p_k(z)=z_1...z_k` is an L-atom on `C^n` under compact escape but is not a
coordinate of a holomorphic automorphism. This is presented as a named-problem
application of classical mechanisms, not a second independent novelty claim.

## Release artifacts

- `paper/manuscript.pdf`
- `paper/manuscript.tex`
- `paper/references.bib`
- `release/EVIDENCE_BUNDLE.zip`
- `SHA256SUMS.txt`
- `MANIFEST.md`

The repository's partial Lean target formalizes only the abstract
factorization/fiber-separation logic. Neither analytic theorem is
proof-assistant verified.

The immutable public release is archived at Zenodo under
[`10.5281/zenodo.21803853`](https://doi.org/10.5281/zenodo.21803853). The DOI
deposit points to the verified `v1.0.0` release and its frozen assets.
