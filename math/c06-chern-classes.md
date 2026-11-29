# C06 Chern classes

## Requirements

- Primary implementation: `chern_classes`.
- Construct integral Chern classes of complex bundles over finite CW bases from projective-bundle relations.
- Prove naturality, normalization, rank vanishing, and the Whitney sum formula.
- Use splitting to prove dual, conjugate, tensor, and exterior-power formulas; compute values for line bundles and projective spaces.

## Projective-relation construction

The `chern_classes` package constructs integral Chern classes for continuous
positive-rank complex orthogonal projector families on finite CW bases.
In `Complex.Over`, the exponent `j` in the projective basis indexes the
class of order `r - j` in degree `2(r - j)`, where `r` is the rank.
`InDegree` selects the class by its positive order, and `zeroClass` is the
unit in degree zero.

The construction takes the coordinates of the first power outside the C05
basis, transports each summand to its nonnegative degree, and passes from
the empty-pair model to ordinary integral cohomology. For the Euler
generator `u` of the tautological line, the coefficient on the right of
the equation for `u^r` is `(-1)^(r-j+1) c_(r-j)` at exponent `j`.
`Relation` gives the finite sum of the shifted pullback cup terms,
proves the equation, and proves that it uniquely determines the signed
classes.

`Naturality` uses the C05 comparison square for empty pairs to transport
the relation along a continuous map of finite CW bases. Taking the
coordinate in each projective summand and applying the empty-pair
comparison proves ordinary cohomological pullback of the class.

## Remaining work

Extend the construction to rank zero and show independence of the
projector representation. Prove line normalization, rank vanishing, and
the Whitney sum formula. The splitting formulas and projective-space
computations remain open in this package.


## Dependencies

- [C05 Projective bundle theorem and splitting principle](c05-projective-bundle.md)
- [L04 Symmetric polynomials and characteristic series](l04-symmetric-series.md)
