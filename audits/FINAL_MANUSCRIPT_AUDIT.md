# Final manuscript audit

## Canonical version

Version 2.1, dated 5 August 2026.

```text
ZIP SHA-256  b215b244265011be7b2d259193d39669f6d1f2d4d2ca10d57ef1ee8a96833497
TeX SHA-256  d76a606d85f3de1a34990b13ded7587c2e4f72d393c3d442aad958d29578af87
PDF SHA-256  a8006bc17aea5c84bb1c1b669270fc28be3a85a0ba214a440ee733aaeb5c6f93
Bib SHA-256  aeed239dc9079e6e3b11b8ef004ae7738d42d0dc7f174557d8173619e093bd1c
```

The only Version 2 to Version 2.1 source change deleted the unnecessary word
`nonconstant` from the scalar L-property definition. The theorem statements,
proofs, bibliography, and Problem 2.56 section were unchanged.

The returned package passed its internal checksum ledger, clean-build record,
six-page PDF preflight, semantic comparison, and visual inspection. The PDF
contains no author entry, unresolved citation, unresolved reference,
overfull box, clipping, overlap, or malformed equation according to the
frozen build and preflight records.

The public release preserves the audited TeX, PDF, bibliography, and Lean
source bytes. Its deterministic evidence bundle, manifest, and checksum
ledger pass the repository verifier. GitHub Actions has also completed the
protected clean PDF rebuild and partial logical-core Lean check successfully.
