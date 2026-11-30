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
the flag projection. The next step for split coefficient identification
is to prove the cup product of the linear factors vanishes on the split
projectivization and compare its expansion with the unique projective
coefficients.
