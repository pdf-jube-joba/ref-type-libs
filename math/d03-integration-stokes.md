# D03 Integration on manifolds and Stokes' theorem

## Requirements

- Primary implementation: `manifold_integration`.
- Construct integrals of compactly supported top forms on oriented manifolds, independent of coordinates and partitions of unity.
- Prove Stokes' theorem for compact manifolds with boundary/corners, including boundary orientations and signs.
- Construct integration on smooth singular simplices; expose correspondence between exterior derivative and singular coboundary.

## Simplex integration

The integral of a smooth top form over the projected standard simplex depends only on the coefficient in the ordered simplex coordinates at points of that simplex. The two smooth extensions may live on different open neighborhoods. Their restricted coefficients define continuous functions on the same compact integration region, so pointwise agreement gives equal Lebesgue integrals. In particular, pointwise agreement of the extended forms on the simplex gives equal integrals.

For the standard oriented one-simplex, the projected region is the unit interval. Its zero-extended top-form coefficient agrees with the interval representative, so the simplex integral equals the interval integral. The fundamental theorem gives the terminal value minus the initial value for the exterior derivative of a smooth zero-form. The first barycentric face is the terminal vertex and the last face is the initial vertex. Evaluating the zero-cochain of the form on the actual singular boundary gives the same signed difference.

For a smooth one-form on the ambient plane, the standard oriented two-simplex integral of its exterior derivative equals the alternating sum of its three one-simplex face integrals. Fubini and the fundamental theorem evaluate the two partial derivatives on the slices of the triangle. Reversing the parameter on one slanted-edge trace puts both traces in the same orientation. They combine to the pullback along \(t \mapsto (1-t,t)\). The other faces have the parametrizations \(t \mapsto (0,t)\) and \(t \mapsto (t,0)\). Their signs in that order are \(+1,-1,+1\). Integrating the affine chord between the endpoints of each singular edge defines a real cochain. On the three faces it gives the actual pullback integrals, so its evaluation on the singular boundary equals the derivative integral. The corresponding signed face formula in dimension three and above remains open.

## Dependencies

- [A04 Change of variables in multiple integrals](../libs/analysis/change_of_variables/README.md)
- [G04 Collars and boundary gluing](g04-collars-gluing.md)
