# Source-to-V2.1 comparison

## Controlling baseline and integrity

The attached baseline archive was verified before extraction:

| Baseline | SHA-256 | Result |
|---|---|---|
| Frozen Version 2 archive | `ce3b78ce5cb860f78d8501b230916599178bd41d27c20d273b55db559a632322` | exact match; `unzip -t` PASS |
| Version 2 internal checksum ledger | n/a | all ten covered members PASS |
| Version 2 `manuscript.tex` | `c3e10c73dd0337240235748a2212ddec031ba000a563db034cb4e4c8b52d6242` | verified |
| Version 2 `manuscript.pdf` | `c38c4532d960cf3eb9124583c71d0c5c7f8000cfb4d2b7d0b52729ea26765037` | verified |
| Version 2 `references.bib` | `aeed239dc9079e6e3b11b8ef004ae7738d42d0dc7f174557d8173619e093bd1c` | verified |

The Version 2 archive was not modified. Its documented lineage remains the
unified V2 packet `3cadb8a429b3834a05d77d6d1266a1b6b63e461722f6f4cc8656f5a6f1e9a5ab`, the frozen V1 archive
`fdfff5bdab73955046a8c48ff93ca1829ee6c3b10ed5796eeea1800c7b9d81f9`, and the frozen Problem 2.56 audit archive `9934ddd7850e84121c3062a763931b6b0123840f734e8bea6df0154404d63d21`.
This revision uses the frozen Version 2 package itself as the immutable input.

## The sole authorized mathematical-text replacement

Version 2 contained:

```text
For a nonconstant entire scalar function h, put G_h=..., and say that h has the L-property ...
```

Version 2.1 contains:

```text
For an entire scalar function h, put G_h=..., and say that h has the L-property ...
```

The following sentence is retained verbatim:

```text
Constant first partners are vacuously ordered and are constant pullbacks.
```

This totalizes the several-variable L-property for constant first partners. It
does not change the ordered-pair direction, the atom definition, any theorem,
or any proof.

## Exact-difference proof

The source comparison was performed before compilation.

| Check | Result |
|---|---|
| Old phrase occurrences in V2 / V2.1 | `1 / 0` |
| New phrase occurrences in V2 / V2.1 | `0 / 1` |
| Unified textual diff hunks | `1` |
| Token-level non-equal operations | `1`: `a nonconstant` -> `an` |
| Prefix before the replacement | byte-identical |
| Suffix after the replacement | byte-identical |
| Reverse patch recovers V2 TeX | PASS, SHA-256 `c3e10c73dd0337240235748a2212ddec031ba000a563db034cb4e4c8b52d6242` |
| Source before Section 6 | byte-identical |
| `references.bib` | byte-identical, SHA-256 `aeed239dc9079e6e3b11b8ef004ae7738d42d0dc7f174557d8173619e093bd1c` |
| Label sequence | identical, 18 occurrences |
| Citation sequence | identical, 8 occurrences |

Thus the displayed replacement is the only mathematical-text difference from
Version 2. The new source SHA-256 is `d76a606d85f3de1a34990b13ded7587c2e4f72d393c3d442aad958d29578af87`.

## Theorem and proof preservation

Exact source-block comparisons give:

| Controlled block | Result | Block SHA-256 |
|---|---|---|
| Theorem 1.1 | unchanged | `7d92ceed768ae30f0496e50ea029c60679998aaa32d17af86c224f993abe98b5` |
| Theorem 1.2 | unchanged | `29ab4c5ef103d098a23e7f1c78cbb854a0f282e5796a4acdb97125e0f2654672` |
| Several-variable compact-tube lemma statement | unchanged | `6c17c7b84bbd6cae61c16a24801da9fc687f7f170bcbdc69558b8b9046854d72` |
| Complete proof of Theorem 1.2 | unchanged | `13df187337f14a5ee6f42119e478127310f272e45dbcbb515514e0147c77cdbf` |

Every theorem, proof, repair, citation, priority qualification, scope boundary,
and formalization limitation from Version 2 therefore remains unchanged.

## Mandatory preservation checks

| Requirement | Preserved text or status | Result |
|---|---|---|
| Explicit compact escape for the `Y`-valued map | “Give alpha the L-property when alpha(x_j) leaves every compact subset of Y.” | PASS |
| Scope boundary | retains the no-claim sentence covering “a several-variable analogue of Theorem 5.1” | PASS |
| Formalization limitation | rendered text retains that Theorem 1.2 is not formalized | PASS |
| Problem 2.56 status | retains “apparently unrecorded named-problem application of classical ... mechanisms” | PASS |
| No second novelty claim | retains “not as a second independent novelty claim or a new general monomial theorem” | PASS |
| V1 immutability | all source before Section 6 is byte-identical to V2; frozen V1 lineage unchanged | PASS |

## PDF comparison

At 200 dpi, pages 1-4 of the Version 2 and Version 2.1 PDFs are pixel-identical.
The deletion shortens one line near the bottom of page 5 and moves the
continuation at the top of page 6; the render-diff bounding boxes are confined
to those two lines. No other rendered region changes. All six Version 2.1
pages were visually inspected.

## Scope and status conclusion

No mathematical inference was added, removed, or altered apart from the exact
definition totalization authorized above. No claim of peer review,
publication, a manuscript DOI, absolute priority, a second independent
novelty, or full formal verification appears. No repository, publication,
submission, DOI-registration, deposition, or visibility action was performed.

`FIRST_INVALID_INFERENCE: NONE`
