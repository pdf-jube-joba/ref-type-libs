# C07 Stiefel–Whitney classes

## Requirements

- Primary implementation: `stiefel_whitney`.
- Construct mod 2 Stiefel–Whitney classes for real bundles over finite CW bases; prove naturality, normalization, and Whitney sums.
- Identify the first class with the orientation obstruction; compare the top class with the mod 2 Euler class.
- Compute total Stiefel–Whitney classes of canonical line bundles and tangent bundles on real projective spaces.

## Dependencies

- [C05 Projective bundle theorem and splitting principle](c05-projective-bundle.md)

## Projective relation and pullback

For a positive-rank real projector bundle of rank \(r\) over a finite CW
base, `stiefel_whitney.Real.Over` takes the coordinate of the \(r\)-th
power of the tautological class at exponent \(j<r\) in the C05
mod-two projective basis. The empty-pair comparison and degree shift
give a class in ordinary \(H^{r-j}(X;\mathbb F_2)\).

`InDegree` indexes the resulting classes by degree, and `Orders.class`
includes the degree-zero unit and zero in degrees above the rank. If
\(x\) is the tautological class and \(\pi\) is the projective bundle
projection, `Relation.Ordinary.degreeLaw` gives
\[
  x^r = \sum_{j=0}^{r-1} \pi^*w_{r-j}\smile x^j
    \quad\text{in } H^r(\mathbb P(E);\mathbb F_2)
\]
and proves uniqueness of the coefficients in their respective degrees.
`Naturality.Orders` proves \(f^*w_i(E)=w_i(f^*E)\) for continuous maps
between finite CW bases using the C05 pullback comparison of the real
projective bases and their tautological powers.

For a bundle presented by a constant real projector of positive rank,
`Real.Trivial` identifies its degree-zero class with the unit and proves
that all positive-degree classes vanish. The constant projector family
is pulled back from the one-point finite CW complex, whose mod-two
cohomology vanishes in positive degrees.

## Real lines and flag summands

For a real line classified by a rank-one projector, `Line.Classified`
pulls back the normalized mod-two Thom class of the canonical projective
line to the classified disk and sphere pair. Its Euler class is the
pullback along the zero section. On a finite CW base,
`Line.Over.w1ThomEuler` identifies the degree-one projective coefficient
with the mod-two Thom Euler class. The proof uses the section of the
rank-one projectivization that selects the classified line at each point.

On the actual C05 real flag tower, `Line.Flags.At` compares this
construction with each summand in the external direct sum. Its lift to
the original projectivization pulls the tautological class back to the
summand Euler class. The original projective relation can therefore be
evaluated at each flag summand, with its coefficients pulled back along
the flag projection.

## Canonical real projective line

For the canonical line \(\gamma^1\) on \(\mathbb{RP}^d\),
`Line.Canonical.On.law` computes the total class \(w(\gamma^1)=1+x\)
as a degree-indexed family. Here \(x\) is the degree-one class in the
real projective cohomology ring. The identity map of the projector
model classifies \(\gamma^1\), so the normalization of the first class
reduces to the identity pullback of \(x\). The degree-zero class is the
unit and all degrees above one vanish.

## Locally path-connected finite CW bases

`FiniteCWPaths.local` proves local path connectedness for the finite CW
base used by the orientation obstruction. A segment between two points
of a characteristic disk stays in the disk by the convexity inequality
for squares. In the disk subspace topology, its intersection with a
small sup-metric ball is a path-connected open neighborhood. The CW weak
topology makes each path component of an open set open because its
preimage in every characteristic disk is open.

## Split real projective bundles

For a real projector bundle with an ordered orthogonal decomposition
into lines \(E=L_1\oplus\cdots\oplus L_r\),
`SplitProjective.Over.With.Product.law` proves
\[
  \prod_{i=1}^{r} \bigl(x+\pi^*e_2(L_i)\bigr)
    = 0 \quad\text{in }H^r(\mathbb P(E);\mathbb F_2).
\]
The open set for \(L_i\) is defined by the nonzero trace of the compression
of its projector to the tautological line. On that set the projection
gives a line bundle isomorphism. A homotopy of the stabilized projective
classifiers identifies their mod-two Euler classes there. The opens
cover the projectivization by the projector sum law. Relative lifts of
the linear factors multiply to a class supported on the union, so the
ordinary product vanishes.

`Product.Expansion` expands this same product into powers of \(x\), with
coefficients pulled back from the base. The degree-indexed elementary
series starts with \(s_0=1\) and \(s_j=0\) for \(j>0\). Appending a line
with Euler class \(a\) replaces \(s_j\) by
\(s_j+s_{j-1}\smile a\) for \(j>0\) and keeps \(s_0=1\). The two terms
account for omitting or including that line in the elementary symmetric
sum. The proof matches this induction with the finite projective-power
expansion, including the leading unit.

For a finite CW base, `Product.Expansion.Compare.OrderSeries.all`
identifies \(w_j(E)\) with this elementary symmetric class of
\(e_2(L_1),\ldots,e_2(L_r)\) for every \(j\). It uses the vanishing
product, the characteristic-two additive inverse law, and C05
coefficient uniqueness. This includes the degree-zero unit and
vanishing above the rank.

## Whitney sum formula

For two positive-rank real projector bundles \(E\) and \(F\) over a
finite CW base, `CommonFlags.Over` takes a finite CW model of the full
flag space of \(E\). It pulls \(F\) back to this model and takes a finite
CW model of the second full flag space. The composite map to the
original base induces an injection in every mod-two cohomology degree.
The first ordered line splitting pulls back to the common model, and
the second ordered line splitting is defined there.

The Grassmannian block classifier represents \(E\oplus F\).
`BlockSplit` constructs the ordered splitting of its pullback using the
two lists of lines, embedded in their respective coordinate blocks.
The certificate proves the projector sum, containment, and pairwise
orthogonality. The real projective calibration proves that the
coordinate embeddings preserve the mod-two Euler classes of the lines.

`BlockSplit.Over.With.Whitney.formula` proves the all-degree formula for
two ordered split bundles. The common model has the block-sum splitting
and the naturality laws for the three classes.

`CommonFlags.Over.Whitney.formula` uses split convolution on the common
model, identifies both sides as pullbacks from the original base, and
applies injectivity to obtain
\[
  w_j(E\oplus F)=\sum_{i=0}^{j} w_i(E)\smile w_{j-i}(F)
  \quad\text{in }H^j(X;\mathbb F_2)
\]
for every \(j\). The projector-class construction used here takes
positive ranks for both inputs.

For a double cover with a continuous free involution that exchanges the
two points of each fiber, `OrientationCover.With` measures the sign of
path transport relative to a choice of sheet at each point. The triangle
law makes this a mod-two singular cocycle. Changing the sheets adds the
coboundary of the vertex sign change, so the resulting cohomology class
is independent of the chosen sheets.

`OrientationCover.With.Class.OnFiniteCW.law` proves that this class is
zero exactly when the cover admits a continuous section. A primitive
of the cocycle corrects the sheets to be invariant under path transport.
On a path-connected open subset of a covering chart, the corrected
section agrees with the local section of one sheet. The finite CW
neighborhood theorem supplies these open subsets. A continuous section
gives zero path signs by uniqueness of lifts.

## Canonical mod-two Euler classes

`Real.Bundle` equips the universal real projector bundle with the metric
induced by its Euclidean inclusion and verifies the classifier's fiber
rank. For a finite CW base, `Real.Over.Euler.class` is the zero-section
pullback of the canonical mod-two Thom class of the classified bundle.
`Real.Over.Euler.Pullback.law` identifies the Euler class of the actual
pulled-back metric bundle with the cohomological pullback.

`EulerSum.Over.With.law` identifies the canonical Euler class of a binary
direct sum with the cup product of the canonical Euler classes of the
two factors. It applies the zero-section map to the C04 product formula
for canonical Thom classes. The right factor is pulled back along the
identity when its base topology is presented by a separate equal value.

`EulerIsomorphism.Over.Cohomology.Canonical.law` proves that the
canonical mod-two Euler class is preserved by a bundle isomorphism.
It pulls back the target squared norm, uses radial normalization for
the two gauges, and restricts the resulting homeomorphism to the disk
and sphere pairs. The induced cohomology isomorphisms transport the
unique normalized generator on each fiber. The comparison preserves
the zero section.

`Real.Over.FlagModels.OnModel.EulerComparison.With.law` applies this
comparison to the actual ordered line splitting. It identifies the
pullback of the original Euler class with the canonical Euler class
of the iterated direct sum of the flag lines, using the identity
pullback between the equal base topologies. The top Stiefel–Whitney
comparison still requires iterating the binary Euler product on that
ordered sum, identifying the resulting product with the top split
coefficient, and descending by flag injectivity.
