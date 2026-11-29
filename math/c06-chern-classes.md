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

## The relation for a split sum of complex lines

`SplitProjective` starts with the actual ordered orthogonal projector
sum for the given bundle. On its projectivization, every tautological
line projects nontrivially to at least one summand because the summand
projections sum to the identity on each bundle fiber. The nonzero loci
form an open cover.

On the open for the `i`th summand, the local projection isomorphism
identifies its Euler class with the tautological Euler class. Pullback
along the incidence projection gives the global factor
`u − π* c₁(Lᵢ)`, which restricts to zero on that open. The finite cup
product of the factors is therefore zero in degree `2r`, for rank `r`.

## Elementary symmetric coefficients in rank two

For a rank-two complex projector with a certified ordered splitting into
lines, let `a` and `b` be the Euler classes of the two actual summand
classifiers. Bilinearity and degree-two cup commutativity expand the
checked vanishing relation as
`u² = π*(a + b) ∪ u − π*(a ∪ b)`.
The constant coefficient has degree four and the linear coefficient has
degree two. Applying uniqueness of the integral projective-bundle
coefficients gives `c₁ = a + b` and `c₂ = a ∪ b` in their native grades.

## Finite product expansion in integral cohomology

For a finite list of degree-two integral cohomology classes, the
elementary symmetric recurrence computes a monic polynomial with
homogeneous coefficients. For (r) factors, the coefficient at
exponent (i) has degree (2(r-i)). The evaluation theorem expands the
ordered product of (u-a_i) as the finite sum of those coefficients
times the corresponding cup powers of (u). Its sign is
((-1)^{r-i}) at exponent (i), and the relation convention moves
the nonleading terms to the opposite side.

## Chern coefficients of a split bundle in every rank

Pullback preserves the graded cup product and the elementary coefficient
family. On the projectivization, the polynomial powers agree with the
canonical cup powers. Matching the ordered factors to the supported cup
product gives the vanishing of the full signed evaluation. Its leading
term is the canonical power in degree (2r). Moving the lower terms to
the opposite side yields the Chern relation in the projective-bundle
basis. Coefficient uniqueness identifies each Chern class with the
corresponding elementary symmetric class in its own grade.

## Convolution of elementary symmetric classes

Index the elementary coefficients by cohomological order `j` in
degree `2j`. The graded cup-product convolution in order `j` sums
the terms indexed by `0 ≤ i ≤ j`, with factors in orders `i`
and `j−i`. The coefficients for a concatenation of two lists are the
convolution of the coefficients for the two lists. Continuous pullback
commutes with this convolution. The order-indexed coefficients agree
with the complementary slots of the monic polynomial through its
degree, and vanish above that degree.

## A common finite CW splitting base

For two positive-rank complex projector families over a native finite CW
complex, take a finite CW model of the first full flag space. Pull the
second family to that model and take a finite CW model of its full flag
space. The composite pullback is injective in every integral cohomology
degree by composition and the two checked injectivity theorems. The
ordered line classifiers of the first splitting pull back along the
second model map, and the second splitting is defined on the final
model. Their certificates give actual bundle isomorphisms for both
pulled families. The Chern classes of both families on the common model
are pullbacks of their original classes.

## Concatenation of ordered splittings

The orthogonal block projector of two split families has an ordered
splitting into the concatenated lines. The coordinate embeddings
preserve the Euler classes, and the blockwise sum, containment, and
orthogonality certificate gives an external direct-sum isomorphism.

## Whitney sum formula

The Grassmannian block classifier represents the direct sum of the two
projector families. On the common finite CW model, its block diagonal
projector is the sum of the orthogonal projections onto the concatenated
ordered families. The external-sum construction turns this certificate
into a bundle isomorphism. The two isometric coordinate embeddings and
pullback composition identify the Euler classes of the embedded lines
with their original classes on the common model.

The split coefficient theorem therefore identifies the pulled-back
Chern family of the block sum with the convolution of the pulled-back
Chern families of the two summands. Naturality and pullback of the
convolution give the two sides of the formula as pullbacks from the base.
Injectivity in degree `2j` gives
`c_j(E ⊕ F) = Σ_{i=0}^j c_i(E) ∪ c_{j−i}(F)`
for every order `j` and both summands of positive rank. The finite CW
models used in the proof come from the checked existence theorem.

## Remaining work

The dual, conjugate, tensor, and exterior-power formulas and the
projective-space computations remain open.

## Dependencies

- [C05 Projective bundle theorem and splitting principle](c05-projective-bundle.md)
- [L04 Symmetric polynomials and characteristic series](l04-symmetric-series.md)
