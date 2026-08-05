# FT-2305055 formalization feasibility and dependency audit

## Scope and receipt

This report audits the repaired candidate in
`canonical/reconciled_v1/RECONCILED_PROOF_V1.md`.  It separates the exact
unit-disk theorem from the stronger Riemann-surface surjectivization theorem
and the optional moderate-algebra consequences.  No theorem below is called
formally verified unless an actual Lean kernel run is recorded.

Library inspection was pinned to two reproducible snapshots:

- the locally installed toolchain, Lean `4.30.0`, kernel commit
  `d024af099ca4bf2c86f649261ebf59565dc8c622`, together with the existing local
  project manifest pinning mathlib `v4.30.0` at
  `c5ea00351c28e24afc9f0f84379aa41082b1188f`;
- the latest stable mathlib release found during this audit, `v4.32.1`, commit
  `520045ab14e26149ee970e2e617ca04b09bde5d6`.

The complete `Mathlib/` source tree at the latter commit was searched, not
only the generated documentation index.  No source occurrence of `Runge`,
`Rouche`, `Rouché`, or `Riemann surface` was found.  This is evidence about
the named infrastructure at that exact commit, not a claim that no lower-level
ingredients could be assembled into those theorems.

## Executive verdict

`FORMALIZATION_FEASIBILITY: LOW` for the complete theorem with current mathlib.

`FULL_THEOREM_READY_FOR_ARISTOTLE: NO`

`SMALLEST_KERNEL_CHECKABLE_MILESTONE:` the pure logical factorization core:
injectivity gives factorization through the literal image, while an eligible
function separating one nontrivial fiber cannot factor and therefore refutes
the abstract atom predicate.  This milestone is checked in
`FT2305055LogicalCore.lean`.

`FIRST_LIBRARY_GAP:` ordinary Runge approximation on Runge compact subsets of
an arbitrary plane domain, together with a strong cofinal Runge exhaustion.
Even if those are supplied, Rouché's theorem (or an equivalent zero-counting
disk lemma) is also absent as a ready theorem.

Confidence: **high** on the negative readiness verdict; **moderate** on the
effort estimates.

## 1. Theorem dependency DAG

```text
M0  Pure factorization core [kernel checked]
    |-- injective alpha => every set-function factors through Image alpha
    `-- eligible fiber-separator => not AtomLike

M1  Exact analytic definitions on the unit disk
    |-- disk as a subtype of Metric.ball 0 1
    |-- holomorphic functions as total functions analytic on the disk
    |-- image G_h = Set.range h
    |-- boundary sequence / compact-escape L-property
    |-- OrderedLPair and LAtom, including constants
    `-- equivalence of norm-to-one and disk compact escape

M2  Compact-tube characterization
    |-- (CT) => orderedness [only this direction is load-bearing]
    `-- orderedness => (CT) [cofinal compact exhaustions and diagonal choice]

M3  Univalent direction
    |-- injective holomorphic alpha is open
    |-- derivative of an injective holomorphic function is nonzero
    |-- analytic local inverses glue to an analytic inverse on G_alpha
    `-- f = (f o alpha^{-1}) o alpha

M4  Disk-specialized affine surjectivization
    |-- image Omega = alpha(D) is an open connected plane domain
    |-- critical points/values and choice of regular values
    |-- analytic inverse islands at regular values
    |-- strong compact Runge exhaustion of Omega
    |-- adjoining one closed disk preserves the Runge condition
    |-- ordinary Runge approximation on a disconnected compact
    |-- summable estimates => locally uniform holomorphic limit H
    |-- Rouché disk coverage for H o alpha + id
    `-- surjectivity onto C

M5  Nonunivalent direction
    |-- instantiate M4 with b(z)=z
    |-- compact alpha-tube gives bounded f-values
    |-- surjectivity makes the bounding disk compact in G_f=C
    |-- hence (f,alpha) is ordered
    `-- f(u)-f(v)=u-v separates every nontrivial alpha-fiber

M6  Exact Rubel theorem
    `-- M3 + M5

M7  Optional stronger results [not needed for M6]
    |-- arbitrary connected Riemann-surface source Theorem B
    |-- generalized compact-escape characterization
    |-- moderate-algebra characterization
    `-- bounded-domain/proper-map/exponential corollaries
```

The first sensible full formalization target is **M6 with Theorem B restricted
to the unit disk**.  Formalizing M7 first would add a Riemann-surface library
wall without helping certify the original problem.

## 2. Existing mathlib support at the pinned versions

| Needed object or result | Exact available API | Assessment |
|---|---|---|
| Holomorphicity on a plane domain | `AnalyticAt`, `AnalyticWithinAt`, `AnalyticOnNhd`, and `AnalyticOn` in `Mathlib.Analysis.Analytic.Basic`; alternatively `DifferentiableOn ℂ f U` | Available. `AnalyticOnNhd` is the closest representation of a function holomorphic on a neighborhood of every point of `U`. |
| Composition | `AnalyticOnNhd.comp'`, `AnalyticOnNhd.comp`, `AnalyticOnNhd.comp_analyticOn` | Available. |
| Open mapping theorem | `AnalyticOnNhd.is_constant_or_isOpen` in `Mathlib.Analysis.Complex.OpenMapping` | Available for complex normed spaces and preconnected sets. It is enough to prove the actual image is open after excluding constancy. |
| Locally uniform convergence | `TendstoLocallyUniformlyOn` and `TendstoLocallyUniformly`; compact-set characterization `tendstoLocallyUniformlyOn_iff_forall_isCompact` | Available. |
| Weierstrass theorem | `TendstoLocallyUniformlyOn.differentiableOn` in `Mathlib.Analysis.Complex.LocallyUniformLimit` | Available for functions on open subsets of `ℂ`. |
| Analytic local inverse | `AnalyticAt.analyticAt_localInverse`; also `OpenPartialHomeomorph.analyticAt_symm` and `.analyticAt_symm'` | Available once nonvanishing/invertibility of the derivative is established. |
| Isolated-zero machinery | `AnalyticOnNhd.eqOn_zero_or_eventually_ne_zero_of_preconnected`, related results in `Mathlib.Analysis.Analytic.IsolatedZeros`, and analytic-order infrastructure | Substantial support exists, but no ready theorem was located giving exactly the discreteness/countability of critical values in the candidate's general Riemann-surface scope. |
| Compact escape | `Filter.cocompact`, `Filter.hasBasis_cocompact`, `Filter.mem_cocompact`, `IsCompact.compl_mem_cocompact` | Available as generic topology. The L-property and the equivalence with `|z_n| -> 1` on the disk remain project definitions/lemmas. |
| Compactness in the disk/plane | `IsCompact`, metric closed balls, proper-space compactness, image/preimage lemmas | Available. |
| Univalent analytic inverse on the image | Local inverse and open-map pieces exist, but no single ready lemma was located saying an injective holomorphic map on a plane domain has a holomorphic inverse on its image | Derivable, but nontrivial project work. In particular, the derivative-nonzero step must be supplied. |
| Riemann surfaces | No general Riemann-surface module or named API was detected in the full `v4.32.1` tree | Missing for the stronger Theorem B/M7. Do not use the stronger source scope as the first target. |
| Strong Runge exhaustion | No named definition or theorem detected | Missing and load-bearing. |
| Runge/O-convex compacta and ordinary Runge approximation | No named definition or theorem detected | Missing and load-bearing. The disconnected-compact application cannot be replaced by elementary polynomial approximation without proving the required domain theorem. |
| Rouché with multiplicities | No named theorem detected | Missing. The candidate needs only the specialized consequence that a perturbation of the affine comparator has a zero in the disk, but that still requires a zero-counting theorem or a new direct proof. |

### Important representation choice

Mathlib functions are total.  A holomorphic function on a domain should
therefore be represented as a total `ℂ -> ℂ` function plus
`AnalyticOnNhd ℂ f U`, with equality and composition required only on `U`.
For `phi in O(G_alpha)`, values of the total representative outside
`G_alpha` are irrelevant.  This avoids inventing a separate partial-function
type while matching the manuscript's semantics.

For the domain itself, use

```lean
def Disk : Set ℂ := Metric.ball 0 1
```

and either quantify over `z : ℂ` with `z ∈ Disk`, or use the subtype
`{z : ℂ // z ∈ Disk}`.  The subtype makes source sequences cleaner; total
complex functions plus restriction to the subtype make the analytic API
slightly more verbose.  This design choice should be frozen before M1.

## 3. What is kernel checked now

The file `FT2305055LogicalCore.lean` was checked directly with:

```text
Lean 4.30.0
kernel commit d024af099ca4bf2c86f649261ebf59565dc8c622
command: lean formalization/FT2305055LogicalCore.lean
result: exit code 0, no output
SHA-256: f2b581a3ef6c38d33a92cfb19aa05ffcb450c4067d456c81426cfadd0cd784ae
```

It contains no `sorry`, axiom, complex-analysis import, or model-generated
oracle.  It checks exactly these statements:

1. `factorsThroughImage_of_injective`;
2. `not_factorsThrough_of_fiberSeparates`;
3. `not_atomLike_of_eligible_fiberSeparator`;
4. `atomLike_of_injective` for the abstract eligibility predicate.

This is deliberately a **logical-core milestone**, not a formalization of the
L-property, holomorphic factorization, Theorem B, or Theorem A.  Its value is
that the final fiber-separation cashout and the underlying set factorization
are now pinned down and reusable in the eventual analytic development.

## 4. Missing infrastructure for the complete theorem

### 4.1 First hard wall: Runge theory

The proof needs all of the following in a compatible API:

1. a predicate saying a compact `K` is Runge in an open connected
   `Omega : Set ℂ` (no relatively compact component of `Omega \ K`);
2. existence of a nested, cofinal, strong compact Runge exhaustion of every
   plane domain;
3. the disk-adjunction lemma used in the manuscript;
4. ordinary Runge approximation for a function analytic on a neighborhood of
   a compact Runge subset of a plane domain;
5. support for the disconnected compact
   `K_(n-1) union closedBall a_n r_n` and its piecewise analytic datum.

Items 2 and 4 are major complex-analysis theorems, not routine Lean glue.
They are the decisive reason the full candidate is not Aristotle-ready.

### 4.2 Second hard wall: zero counting

The proof invokes Rouché on a circle.  A reusable formalization should prove a
standard theorem with multiplicities, but the exact candidate can initially
use the narrower statement:

> If `P(w)=c*(w-a)` maps the boundary circle to modulus `n+1`, `|xi| <= n`,
> and `T` is holomorphic near the closed disk with `|T-P|<1` there, then
> `T-xi` has a zero in the open disk.

This specialized lemma is enough for M4.  It must still be kernel proved; a
numerical root finder or an invocation of the informal theorem is not enough.

### 4.3 Remaining analytic infrastructure

- show an injective nonconstant holomorphic map has nonzero derivative;
- construct/glue its local analytic inverses into the inverse on the image;
- formalize critical points and select a regular value outside each compact;
- establish local uniform convergence from the manuscript's summable compact
  estimates;
- formalize cofinal compact exhaustions and all index monotonicity;
- prove the compact-tube lemma, including the converse diagonal sequence;
- prove that norm-to-one sequences in the disk are exactly the relevant
  compact-escaping sequences.

For M6 these tasks can all be restricted to subsets of `ℂ`; the general
Riemann-surface branch should wait.

## 5. Aristotle and human-Lean recommendation

### Aristotle

Aristotle is a reasonable tool for:

- filling the set-theoretic and filter bookkeeping after the definitions are
  frozen;
- proving the easy compact-tube implication;
- closing elementary norm estimates and the affine-root calculation;
- checking the final ordered-pair/fiber-separation assembly once the analytic
  lemmas are already available with exact Lean statements.

Aristotle is not a realistic single-run route to:

- invent and integrate a Runge approximation library;
- formalize strong Runge exhaustions;
- formalize Rouché/argument-principle zero counting;
- simultaneously design a Riemann-surface API and prove Theorem B.

Therefore the full manuscript should **not** be submitted to Aristotle as if a
failure or timeout were evidence against the mathematics.  A useful Aristotle
dispatch begins only after a human has created M1 and exact statement stubs for
M2--M5, and ideally after Runge and the specialized Rouché lemma are present.

### Recommended split

1. **Human Lean formalizer:** freeze definitions; implement M1; prove or import
   the univalent inverse theorem; design and prove the Runge/Rouché library.
2. **Aristotle:** attack isolated glue lemmas with all dependencies stated,
   one theorem per request, requiring a compiling artifact and no `sorry`.
3. **Human review:** inspect every imported theorem and ensure that no axiom,
   classical placeholder, or widened codomain changes the paper's scope.

Realistic effort, assuming an experienced mathlib complex-analysis
contributor:

- M1 plus the easy half of M2: about 3--7 working days;
- full M2 and M3: about 2--4 additional weeks;
- the missing Runge and zero-counting infrastructure plus M4: roughly 3--6
  expert-months, with high variance;
- M5--M6 after M4: days, not months.

Multiple contributors and upstream reuse could shorten this.  Aristotle alone
is unlikely to do so.

## 6. No-gap formalization specification

The eventual repository should pin one Lean/mathlib commit and contain the
following theorem ladder.  Every layer must compile with no `sorry`, no
project axiom encoding an imported analytic theorem, and no unreviewed native
oracle.

### Layer A: definitions

1. `Disk`, `HolomorphicOnDisk`, and literal image `G`.
2. `BoundarySeq z := Tendsto (fun n => ‖z n‖) atTop (nhds 1)`.
3. `LProperty h z` using compact subsets of `Set.range h` and finiteness of
   visits.
4. `OrderedLPair f g` with the exact implication direction from the paper.
5. `LAtom alpha`, including analytic partners and analytic factorization on
   the actual image.
6. Constants and the proof that totalizing them does not change atomicity.

### Layer B: topology and factorization

7. exact compact-tube predicate;
8. compact-tube implies orderedness;
9. orderedness implies compact-tube for nonconstant partners;
10. injective analytic alpha has analytic inverse on its actual image;
11. univalent implies L-atom.

### Layer C: disk surjectivization

12. plane-domain and Runge-compact definitions;
13. strong compact Runge exhaustion;
14. closed-disk adjunction;
15. ordinary Runge approximation on the exact disconnected compact;
16. regular-value inverse-island selection in the disk scope;
17. locally uniform limit and preservation of each island estimate;
18. specialized Rouché disk-coverage lemma;
19. `exists_surjective_affine_pullback_disk` for arbitrary analytic `b` on
    the disk and actual image `alpha(D)`.

### Layer D: final theorem

20. instantiate Layer C with `b(z)=z`;
21. prove the resulting `f` is an ordered partner by the compact-tube bound;
22. prove it separates a nontrivial fiber;
23. conclude nonunivalent implies not L-atom;
24. combine with item 11 to obtain the exact biconditional.

### Layer E: optional extensions

Only after Layer D is complete should the project add Riemann surfaces,
general compact escape, the moderate algebra, or Theorem C.  A compiled Layer
E fragment must not be described as strengthening the formal verification of
the original theorem unless all of Layer D is already kernel checked.

## Final recommendation

Keep the formalization track active, but do not make it a release gate for the
paper unless the project is prepared for a substantial new mathlib complex-
approximation development.  The immediate efficient move is:

1. retain the checked logical core as an accurately labelled artifact;
2. formalize M1 and the easy half of M2;
3. open a narrowly scoped human/formalizer project for Runge approximation and
   the specialized Rouché lemma;
4. use Aristotle only on bounded sublemmas after their APIs exist.

The correct public status, until M6 compiles, is **formalization feasibility
audited; logical core kernel checked; full theorem not formally verified**.
