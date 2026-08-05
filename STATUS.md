# Status

Updated: 2026-08-05

## Mathematical correctness

`MATH_AUDIT_PASS`

Three independent proof-audit lanes checked the exact unit-disk theorem. One
lane found a false optional example, which was removed and replaced without
changing the headline theorem. Two originating lanes and one fresh referee
then passed the repaired proof. The several-variable theorem received three
separate narrow audits and a final manuscript-integration audit. No surviving
invalid inference is recorded.

These are AI mathematical audits, not human specialist peer review.

## Scope

The principal result is the complete unit-disk equivalence in Problem 5.55.
The paper also proves a negative answer to Problem 2.56 under the explicit
compact-escape convention on `C^n`. It does not claim that this convention is
the unique possible interpretation of every open-ended general-domain
question, nor does it classify L-atoms on all open Riemann surfaces.

## Literature and priority

`PRIORITY_AUDIT_PASS_QUALIFIED`

Three documented literature lanes through 5 August 2026 located no source
explicitly stating the unit-disk theorem or its compact-tube,
affine-pullback, and fiber-separation assembly. The existence engine is not
new: Kalmes–Nieß (2012), Lemma 2, supplies the required Arakelian-type
approximation after specialization. The classification is therefore:

```text
KNOWN GENERAL LEMMA APPLICATION WITH AN APPARENTLY UNRECORDED
EXACT L-ATOM ASSEMBLY
```

Absolute historical priority is unknown and unclaimed. The Problem 2.56
counterexample is framed only as an apparently unrecorded named-problem
application of classical factorization and Liouville mechanisms.

## Manuscript

`MANUSCRIPT_PASS`

The canonical manuscript is Version 2.1. The archive and internal checksums
pass. Its only change from Version 2 is the authorized totalization of the
several-variable L-property definition from “a nonconstant entire scalar
function” to “an entire scalar function.” All theorem statements and proofs
are unchanged. The six-page PDF passed page-by-page visual inspection.

The packaged build was reproduced byte-for-byte in the originating clean
environment. This public candidate still requires a successful GitHub Actions
replay before its repository gate can pass.

## Formalization

`FORMALIZATION_PARTIAL`

Lean 4.30.0 kernel-checks only the set-theoretic factorization and
fiber-separation logical core. The L-property, compact-tube criterion,
Runge/Arakelian approximation, Rouché theorem, surjectivization, Problem 5.55,
and Problem 2.56 are not Lean-formalized. No headline “Lean verified” claim is
made.

## Release

`PUBLIC_RELEASE_V1_0_0`

The sanitized repository is public. The immutable `v1.0.0` release and its
verified assets are archived at
[`10.5281/zenodo.21803853`](https://doi.org/10.5281/zenodo.21803853).
Journal submission and any additional external problem-page notices remain
separate owner-controlled steps.
