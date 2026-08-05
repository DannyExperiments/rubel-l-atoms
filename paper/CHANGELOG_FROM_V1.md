# Changelog from Version 1 through Version 2.1

## Version 2.1 change from Version 2

Frozen Version 2 archive SHA-256:
`ce3b78ce5cb860f78d8501b230916599178bd41d27c20d273b55db559a632322`

Version 2 remains immutable; this package is a separate Version 2.1.

### Authorized mathematical-text change

Exactly one definition phrase in the several-variable section changed:

```text
For a nonconstant entire scalar function h, put G_h=..., and say that h has the L-property ...
```

was replaced by

```text
For an entire scalar function h, put G_h=..., and say that h has the L-property ...
```

The immediately following sentence, “Constant first partners are vacuously
ordered and are constant pullbacks,” is unchanged. This is the complete
mathematical delta from Version 2.

### Explicit nonchanges

- Theorem 1.1 and Theorem 1.2 are byte-identical to Version 2.
- The several-variable compact-tube lemma, including its explicit `Y`-valued
  compact-escape definition, is byte-identical to Version 2.
- The complete proof of Problem 2.56 is byte-identical to Version 2.
- All Version 1 mathematics is unchanged; the manuscript source before
  Section 6 is byte-identical to Version 2.
- The bibliography is byte-identical to Version 2.
- The scope remark still disclaims a several-variable analogue of Theorem 5.1.
- The formalization remark still says that Theorem 1.2 is not formalized.
- The qualified Problem 5.55 priority language is unchanged.
- Problem 2.56 remains only an apparently unrecorded named-problem application
  of classical mechanisms, not a second independent novelty claim or a new
  general monomial theorem.

### Production changes

- Rebuilt the manuscript deterministically from a fresh directory.
- Re-ran all citation, reference, label, LaTeX-error, warning, and box checks.
- Rendered and visually inspected all six pages.
- Compared Version 2 and Version 2.1 renders; pages 1-4 are pixel-identical and
  only the expected two-line reflow appears on pages 5-6.
- Updated the build instructions, build log, preflight report, comparison,
  manifest, replay instructions, and checksum ledger.
- Replayed the final package from a fresh extraction and reproduced the PDF
  byte-for-byte.

## Preserved historical Version 2 changelog

# Version 2 changes from Version 1

## Baseline

Frozen V1 archive SHA-256:
`fdfff5bdab73955046a8c48ff93ca1829ee6c3b10ed5796eeea1800c7b9d81f9`

V1 remains immutable; this package is a separate Version 2.

## Every mathematical change

1. **Several-variable boundary convention added.** On `C^n`, a boundary
   sequence is defined to leave every compact subset, equivalently to have
   Euclidean norm tending to infinity. L-properties remain relative to actual
   images.
2. **Several-variable ordered pairs and L-atoms added.** The ordered direction
   is `g` having the L-property implies `alpha` having the L-property. An
   L-atom requires every entire ordered partner to factor through `alpha` by a
   holomorphic outer function on `G_alpha`. Constant first partners are
   totalized as vacuously ordered constant pullbacks.
3. **Compact-tube lemma added.** For a surjective holomorphic
   `alpha:C^n -> Y` to a sigma-compact complex space and a nonconstant entire
   `g`, orderedness is equivalent to relative compactness of
   `g(alpha^-1(K))` in `G_g` for every compact `K` in `Y`.
4. **Problem 2.56 theorem added.** For `n>=2` and `2<=k<=n`,
   `p_k(z_1,...,z_n)=z_1...z_k` is an L-atom under the compact-escape
   convention but is not a coordinate of a holomorphic automorphism of
   `C^n`. Therefore `p_2=z_1z_2` disproves the proposed equivalence in every
   dimension `n>=2`.
5. **Monomial proof added.** The proof uses the global section
   `s(c)=(c,1,...,1,0,...,0)`, compact-tube boundedness on fibers, the nonzero
   fiber model `(C*)^(k-1) x C^(n-k)`, Liouville rigidity after exponential
   covering, identity-theorem descent across the singular zero fiber, and
   `dp_k(0)=0` as the automorphism obstruction.
6. **Problem 2.56 status paragraph added.** The result is classified only as
   an apparently unrecorded named-problem application of classical
   factorization and Liouville mechanisms. It is not presented as a second
   independent novelty claim or a new general monomial theorem, and absolute
   historical priority is not claimed.
7. **Conditional-scope wording clarified.** The V1 disclaimer of a
   several-variable analogue now explicitly refers to Theorem 5.1, preserving
   the separation between the conditional moderate-algebra section and the
   literal several-variable problem.
8. **Formalization limitation extended.** Theorem 1.2 is expressly listed
   among the results not formalized by the existing partial Lean kernel.

No other mathematical statement changed. In particular, all Problem 5.55
definitions, theorem statements, proof steps, repairs, corollaries, citations,
priority language, actual-image restrictions, and conditional general-source
limitations are unchanged.

## Editorial changes

- Replaced the title with “Rubel’s L-atoms on the disk and a
  several-variable counterexample.”
- Updated PDF title and subject metadata.
- Replaced the V1 abstract with a five-sentence V2 abstract covering both
  exact answers, both mechanisms, and the qualified priority status.
- Renamed Section 1 to “The two problems and their answers.”
- Placed the exact Problem 2.56 formulation, adopted convention, and answer on
  page 1.
- Added final Section 6, “The several-variable counterexample.”
- Added the Eremenko--Rubel 1996 bibliography entry with DOI
  `10.1006/aima.1996.0087`.
- The rendered paper increased from five pages to six pages.

## Production changes

- Rebuilt deterministically with the validated V1 toolchain and environment.
- Re-ran all citation/reference/label/error/box diagnostics.
- Rendered and visually inspected all six pages.
- Replayed the final package from a fresh extraction and reproduced the PDF
  byte-for-byte.
- Generated a new V2 checksum ledger; V1 files and archive were not modified.

## Actions not performed

No repository, publication, DOI registration, submission, deposition, or
visibility action was performed. The manuscript does not claim peer review,
publication, a DOI, absolute priority, or full formal verification.

