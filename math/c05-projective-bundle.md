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

The attachment lemmas lift one product cell and give finite CW type from
a finite sequence of actual attachments. The remaining requirements are
the construction of those sequences for projective and flag bundles,
the full flag-bundle splitting, and the flag-bundle pullback injection.

## Dependencies

- [C04 Cohomology of projective spaces and canonical line bundles](c04-projective-cohomology.md)
- [Bundle gluing and linear operations](../libs/geometry/bundle_operations/README.md)
- [C11 Leray–Hirsch comparison](c11-leray-hirsch.md)
