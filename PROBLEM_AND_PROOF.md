# The problems and the proof

## Problem 5.55

Let `D` be the unit disk. For a nonconstant analytic function `h` on `D`, put
`G_h=h(D)`. On a sequence `|z_n| -> 1`, say that `h` has the L-property when
`h(z_n)` eventually leaves every compact subset of `G_h`. An ordered L-pair
`(f,g)` means that the L-property for `f` implies the L-property for `g` on
every such sequence. A nonconstant analytic `alpha` is an L-atom if every
ordered partner `f` factors as

```text
f = phi composed with alpha,   phi analytic on G_alpha.
```

Rubel's Problem 5.55 asks whether the L-atoms are exactly the univalent
analytic functions.

### Answer

Yes. For every nonconstant analytic `alpha` on `D`,

```text
alpha is an L-atom  <=>  alpha is univalent.
```

### Proof structure

If `alpha` is univalent, its inverse is analytic on the open image
`G_alpha`. Every analytic `f` therefore factors through `alpha` as
`(f composed with alpha^{-1}) composed with alpha`.

For the converse, suppose `alpha` is nonunivalent. Put
`Omega=alpha(D)`. The affine-surjectivization theorem constructs
`H` analytic on the actual image `Omega` such that

```text
f(z) = H(alpha(z)) + z
```

maps `D` onto the whole complex plane. The construction uses regular-value
inverse disks escaping compact subsets of `Omega`, approximation by large
affine models on those disks, and Rouché's theorem to force disks of target
values into the range.

For every compact `K` in `Omega`, both `H(K)` and `D` are bounded, so
`f(alpha^{-1}(K))` is bounded. Since the actual range of `f` is `C`, this is
relatively compact there. The compact-tube criterion therefore makes
`(f,alpha)` an ordered L-pair.

But if `alpha(u)=alpha(v)` with `u != v`, then

```text
f(u)-f(v)=u-v != 0.
```

Thus `f` is not constant on an `alpha`-fiber and cannot factor through
`alpha`. Hence a nonunivalent `alpha` is not an L-atom.

## Problem 2.56

For entire functions on `C^n`, define boundary approach as leaving every
compact subset, equivalently norm tending to infinity, and take every
L-property relative to the function's actual image. Problem 2.56 asks whether
an entire function is an L-atom exactly when it is a coordinate of a
holomorphic automorphism of `C^n`.

### Answer under this convention

No. For `n >= 2` and `2 <= k <= n`, let

```text
p_k(z_1,...,z_n)=z_1 ... z_k.
```

Then `p_k` is an L-atom but is not an automorphism coordinate.

### Proof structure

Let `g` be an ordered partner of `p_k`. The compact-tube criterion applied to
each singleton `{c}` says that `g` is bounded on the fiber `p_k^{-1}(c)`.
For `c != 0`, this fiber is biholomorphic to
`(C*)^(k-1) x C^(n-k)`. Pulling back through exponential coordinates and
applying Liouville's theorem shows that `g` is constant on each such fiber.

The entire section

```text
s(c)=(c,1,...,1,0,...,0)
```

defines an entire function `phi=g composed with s`. On the open set where
`p_k != 0`, fiber constancy gives `g=phi composed with p_k`; the identity
theorem extends this equality across the zero fiber. Hence every ordered
partner factors through `p_k`, so `p_k` is an L-atom.

On the other hand, `dp_k(0)=0`. A coordinate of a holomorphic automorphism
must have nonzero differential because the automorphism's derivative is
invertible. Therefore `p_k` cannot be an automorphism coordinate.

The full details, auxiliary lemmas, scope conditions, and references are in
the [paper](../paper/manuscript.pdf).
