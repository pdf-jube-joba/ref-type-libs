# D03 Integration on manifolds and Stokes' theorem

## Requirements

- Primary implementation: `manifold_integration`.
- Construct integrals of compactly supported top forms on oriented manifolds, independent of coordinates and partitions of unity.
- Prove Stokes' theorem for compact manifolds with boundary/corners, including boundary orientations and signs.
- Construct integration on smooth singular simplices; expose correspondence between exterior derivative and singular coboundary.

## Simplex integration

The integral of a smooth top form over the projected standard simplex depends only on the coefficient in the ordered simplex coordinates at points of that simplex. The two smooth extensions may live on different open neighborhoods. Their restricted coefficients define continuous functions on the same compact integration region, so pointwise agreement gives equal Lebesgue integrals. In particular, pointwise agreement of the extended forms on the simplex gives equal integrals. The signed face Stokes formula for these simplex integrals remains open.

## Dependencies

- [A04 Change of variables in multiple integrals](../libs/analysis/change_of_variables/README.md)
- [G04 Collars and boundary gluing](g04-collars-gluing.md)
