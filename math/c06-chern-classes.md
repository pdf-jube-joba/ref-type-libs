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

## Rank-one normalization and rank bounds

For a complex line with projector family `P`, C05 has a single projective
summand, at exponent zero. In `Line.Over`, the C06 relation becomes
`π* c₁ = u` in ordinary integral cohomology. The continuous section
`x ↦ (x, P(x))` of the projective projection pulls the tautological
classifier back to `P`. Pullback along the section identifies `c₁` with
the Euler class of the given complex line, defined by pulling back the
universal Euler generator along `P`.

`Complex.Over.Orders` gives the class in degree `2j` for every order `j`.
It agrees with the projective-relation class in positive orders through
the rank, is the unit at order zero, and vanishes above the rank.
`ZeroRank.Over` gives the unit at order zero and zero in every positive
order for a rank-zero projector family. The pullback laws hold in every
order for both constructions.

## Projector representation independence

An isomorphism between two projected complex bundles over the same base
induces a continuous map of their projectivizations over the identity.
In `projective_bundle_cohomology.Complex.Over.Representation`, this map
sends a line to the orthogonal projector onto its image. The ambient
dimensions may differ. The image construction gives an actual line
isomorphism over the source projectivization. Interpolating the two line
classifiers in a common ambient space and applying the C04 comparison for
isometric inclusions identifies the pulled-back Euler class and its powers.

In `Complex.Over.Representation`, pulling back the target relation gives
the source relation with the target's signed coefficients. Uniqueness of
the coefficients gives equality in every positive order through the rank.
The unit and vanishing formulas extend this equality to every order.

## The projective relation on flag lines

`Complex.Over.Relation.Ordinary` expresses the signed relation as a finite
sum of ordinary cup products, with each term transported to degree `2r`.
The formula applies to candidate coefficients as well as the constructed
classes, and the equality with `u^r` characterizes the coefficients.

A continuous line in a pulled-back projector family gives a map to the
original projectivization. `LineRoot` evaluates the signed equation along
this map. The degree-two root is the Euler class of that actual line, and
its powers use the ordinary cup product. `FlagRoots` gives the equation
for every ordered summand of the C05 splitting on the actual flag space.
Pullback to the flag space detects equality of the coefficient families.

The actual flag space has a finite CW model supplied by C05. `OnModel`
uses the homotopy equivalence to keep pullback from the original base
injective, realizes the ordered split sum there, and identifies the pulled
classes by C06 naturality and line normalization.

## Cup products with local vanishing

The long exact sequence of a pair lifts an ordinary integral class that
vanishes on a subset to relative cohomology. `CupSupport.On` compares the
sequence's integer-indexed maps with ordinary restriction and forgetting
in each nonnegative degree.

`CupSupport.Join` uses the relative cup product to show that a product
of classes vanishing on two opens vanishes on their union. Iteration in
`CupSupport.Finite` gives zero for the ordinary cup product of a nonempty
finite list of classes when the corresponding opens cover the space.

## Local comparison of complex lines

`LineOverlap` treats two complex lines with Hermitian projectors `T` and
`Q` in the same finite ambient space. The scalar `tr(TQT)` measures the
compression of `Q` to the first line. It is nonzero exactly where `Q`
acts nontrivially on that line. For continuous classifier families this
scalar is continuous, so its nonzero locus is open.

On that open, projection by `Q` and projection by `T` scaled by the
reciprocal of `tr(TQT)` are continuous linear bundle maps and inverse to
each other. C05 compares the pulled-back universal Euler powers for the
two classifiers using this isomorphism.

## Remaining work

On the projectivization of a split sum of lines, use the opens where
the projection from the tautological line to a summand is nonzero.
Prove that these opens cover and that the corresponding projection
identifies the two line bundles over each open. Their Euler classes
then agree there, so each factor `u − π* c₁(Lᵢ)` vanishes on its open.
Apply finite-cover cup vanishing, identify the coefficients as the
elementary symmetric polynomials, and descend the Whitney sum formula
by flag injectivity. The subsequent splitting formulas and
projective-space computations remain open.


## Dependencies

- [C05 Projective bundle theorem and splitting principle](c05-projective-bundle.md)
- [L04 Symmetric polynomials and characteristic series](l04-symmetric-series.md)
