# Formalization status

This directory contains a kernel-checked **partial logical core**, not a
formalization of either headline analytic theorem.

`lean/FT2305055LogicalCore.lean` proves only that:

- every function factors through the literal image of an injective map;
- a function separating a nontrivial fiber cannot factor through that image;
- an eligible fiber-separating witness therefore refutes an abstract atom
  predicate.

It does not formalize complex analysis, the L-property, the compact-tube
criterion, Arakelian/Runge approximation, Rouché's theorem,
affine-surjectivization, Liouville rigidity on monomial fibers, Problem 5.55,
or Problem 2.56.

The file contains no `sorry`, `admit`, or added axioms. It was checked with
Lean 4.30.0. To replay:

```sh
cd formalization
lake build
```

The exact dependency gap for a full formalization is recorded in
[`FORMALIZATION_FEASIBILITY_REPORT.md`](FORMALIZATION_FEASIBILITY_REPORT.md).
