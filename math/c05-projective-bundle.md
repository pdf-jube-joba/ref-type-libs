# C05 Projective bundle theorem and splitting principle

## Requirements

- Primary implementation: `projective_bundle_cohomology`.
- Construct real/complex projective and flag bundles; prove that powers of canonical-line-bundle classes form cohomology bases.
- Prove injectivity of flag-bundle pullback and splitting into line bundles; expose naturality and iterated-pullback compatibility.
- Construct finite CW types of projectivizations and flag bundles; supply bases and relations to existing singular theory.

## Implementation

The [projective bundle cohomology package](../libs/topology/projective_bundle_cohomology/README.md)
constructs real and complex projectivizations from continuous orthogonal
projector families. The rank-one projector gives the tautological line, and
subtracting it gives the complement used at the next flag stage.

The comparisons use the canonical Euler powers from C04 and the
finite-family Leray–Hirsch comparison from C11. They give the relative and
ordinary cohomology bases, the exponent-zero pullback retraction, and the
expansion of the first power outside the basis. The complex case uses
integral coefficients and the real case uses mod-two coefficients.
The comparison commutes with pullback along maps of pairs. The
projective base-change maps compose.

The finite CW construction trivializes the projected bundle over each
characteristic disk and lifts the fiber cells as products. It keeps the
actual attachment sequence for the next stage of a flag tower. The real
and complex projective and flag bundles over finite CW complexes therefore
have finite CW type.

The complex flag projection induces an injection on integral cohomology
over compact bases. The real flag projection does so with mod-two
coefficients. Each stage uses the exponent-zero retraction of the
comparison over a finite subcover, and the tower uses functoriality of
pullback.

The indexed rank-one projector families give line bundles over the flag
space. Their ranges are pairwise orthogonal, and their projectors sum to
the pulled-back projector. In the order of the flag, the external sum
starts with the zero bundle at the empty tail and adds each line by the
ordinary binary direct sum. The orthogonal complement at each step has
the remaining projector decomposition. Composing the binary bundle
isomorphisms and the pullback comparisons gives continuous inverse
bundle maps between the pulled-back bundle and the full external sum.
This construction applies to both real and complex flags.

## Dependencies

- [C04 Cohomology of projective spaces and canonical line bundles](c04-projective-cohomology.md)
- [Bundle gluing and linear operations](../libs/geometry/bundle_operations/README.md)
- [C11 Leray–Hirsch comparison](c11-leray-hirsch.md)
