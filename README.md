# Rubel's L-atoms on the disk

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21803853.svg)](https://doi.org/10.5281/zenodo.21803853)
[![Verify public evidence](https://github.com/DannyExperiments/rubel-l-atoms/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/rubel-l-atoms/actions/workflows/verify.yml)
[![PDF build](https://github.com/DannyExperiments/rubel-l-atoms/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/rubel-l-atoms/actions/workflows/pdf.yml)
[![Partial logical-core Lean check](https://github.com/DannyExperiments/rubel-l-atoms/actions/workflows/logical-core.yml/badge.svg)](https://github.com/DannyExperiments/rubel-l-atoms/actions/workflows/logical-core.yml)

[Paper (PDF)](paper/manuscript.pdf) ·
[TeX source](paper/manuscript.tex) ·
[Problems and proof](proof/PROBLEM_AND_PROOF.md) ·
[Mathematical audit](audits/MATHEMATICAL_AUDIT.md) ·
[Literature audit](audits/LITERATURE_PRIORITY_AUDIT.md) ·
[Reproduce](REPRODUCIBILITY.md) ·
[Status](STATUS.md) ·
[Release v1.0.0](https://github.com/DannyExperiments/rubel-l-atoms/releases/tag/v1.0.0) ·
[DOI](https://doi.org/10.5281/zenodo.21803853)

This repository proves that a nonconstant analytic function on the unit disk
is an L-atom exactly when it is univalent, answering Function Theory Problem
5.55 proposed by L. A. Rubel. Under the natural compact-escape interpretation
on `C^n`, it also gives a negative answer to Hayman--Lingham Problem 2.56.

## Explore the proof in 3D

![Two opposite disk inputs move around a circle and map to the same square on the upper plane](visualization/proof.gif)

Follow opposite points `s` and `−s` around the lower circle. Squaring sends both to the same point on the upper circle. A function of `z²` alone must agree at those inputs, whereas the proof’s partner `β(z) = H(z²) + z` separates them by `2s`. The picture shows the fiber obstruction. Constructing an ordered partner with the required range is the analytic step in the paper.

[Download the offline 3D explorer](https://github.com/DannyExperiments/rubel-l-atoms/raw/refs/heads/main/visualization/explorer.zip) and open `index.html` to rotate the view and change the example. [View the explorer source](visualization/index.html).

### The companion problem in several variables

![Regular and singular fibers highlighted on the saddle of the real product map](visualization/monomial.gif)

On the real slice of the complex map `p(z₁,z₂) = z₁z₂`, the blue curves mark a product level. At level zero they become the coordinate axes. Both complex partial derivatives vanish at the origin, which rules out a coordinate of a holomorphic automorphism. The proof that the same map is an L-atom uses its full complex fibers.

[Download the offline product-map explorer](https://github.com/DannyExperiments/rubel-l-atoms/raw/refs/heads/main/visualization/monomial-explorer.zip) and open `index.html` to change the level. [View its source](visualization/monomial.html).

## The two problems

Problem 5.55 appears in J. M. Anderson, K. F. Barth, and D. A. Brannan,
“Research Problems in Complex Analysis,” *Bulletin of the London Mathematical
Society* 9 (1977), 129–162, DOI
[`10.1112/blms/9.2.129`](https://doi.org/10.1112/blms/9.2.129), p. 137.
Rubel proposed the problem; he is not a bylined author of the article.

For a nonconstant analytic function `alpha` on the unit disk, the question is
whether

```text
alpha is an L-atom  if and only if  alpha is univalent.
```

The answer is **yes**.

Problem 2.56 asks for the analogous several-variable relation between entire
L-atoms and coordinates of holomorphic automorphisms. With boundary approach
defined as leaving every compact subset of `C^n`, the answer is **no**:

```text
p_k(z_1,...,z_n) = z_1 ... z_k,   2 <= k <= n,
```

is an L-atom but is not an automorphism coordinate. In particular,
`p_2(z)=z_1 z_2` is a counterexample in every dimension `n >= 2`.

## Decisive ideas

For Problem 5.55, injectivity gives analytic descent through the inverse. In
the other direction, an Arakelian/Runge–Rouché construction produces a
holomorphic `H` on the actual image of `alpha` such that
`H composed with alpha + identity` is surjective onto the complex plane.
This function is an ordered partner but separates every nontrivial
`alpha`-fiber, contradicting the factorization required of an L-atom.

For Problem 2.56, orderedness forces an entire partner to be bounded on every
monomial fiber. Liouville rigidity makes it constant on each nonzero fiber,
and a global section plus the identity theorem gives factorization through
`p_k`. However, `dp_k(0)=0`, while a coordinate of an automorphism must have
nonzero differential.

## Verification and scope

| Item | Status |
|---|---|
| Problem 5.55 proof | Complete; three independent AI mathematical audits plus post-repair checks passed |
| Problem 2.56 argument | Complete under the stated compact-escape convention; three narrow audits passed |
| Canonical manuscript | Version 2.1; hash, semantic-diff, checksum, build-record, and visual audits passed |
| Literature search | Three documented lanes through 5 August 2026 |
| Priority language | Known general approximation engine; exact L-atom assembly apparently unrecorded; absolute priority not claimed |
| Lean | Partial logical core only; neither headline analytic theorem is Lean-formalized |
| Human specialist review | Not obtained |

The approximation engine is established mathematics, most directly Lemma 2
of Kalmes and Nieß (2012), DOI
[`10.1016/j.jat.2011.09.007`](https://doi.org/10.1016/j.jat.2011.09.007).
The paper does not claim a new approximation theorem. The Problem 2.56 result
is presented as an apparently unrecorded named-problem application of
classical mechanisms, not as a second independent general theorem.

## Repository map

- [`paper/`](paper/) — canonical Version 2.1 TeX, bibliography, PDF, build
  record, preflight, and exact V2-to-V2.1 comparison.
- [`proof/PROBLEM_AND_PROOF.md`](proof/PROBLEM_AND_PROOF.md) — the exact
  questions and a readable proof outline.
- [`audits/`](audits/) — public-safe mathematical, literature, and manuscript
  adjudications.
- [`formalization/`](formalization/) — the partial Lean logical core and an
  exact report of the missing complex-analysis infrastructure.
- [`scripts/`](scripts/) — dependency-free integrity and evidence-bundle
  verification.
- [`release/`](release/) — immutable-release notes and deterministic
  evidence bundle.

## Authorship and AI disclosure

DannyExperiments initiated and directed the investigation and is the
conventional human author/curator used by this research program. OpenAI
GPT-5.6 Pro generated the proof candidates and manuscript; OpenAI Codex
coordinated audits, provenance, artifact reconciliation, and repository
construction. No AI system is listed as an author. See
[`AI_DISCLOSURE.md`](AI_DISCLOSURE.md).

This repository records an AI-assisted proposed mathematical solution, not
journal acceptance, human peer review, or a claim of absolute historical
priority.
