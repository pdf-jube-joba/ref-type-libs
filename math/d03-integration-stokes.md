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

The two-simplex formula also applies to smooth forms defined on any open neighborhood of the closed parameter triangle. A compactly supported cutoff equals one on an open neighborhood of the triangle. Multiplying by the cutoff and extending by zero preserves the form and its exterior derivative on the triangle. The affine face maps restrict to open preimages of the original neighborhood. The simplex and face integrals agree with those for the extended form.

A smooth map from a neighborhood of the triangle to a Euclidean open set defines an actual singular two-simplex in that target. Pullback commutes with exterior differentiation and with the three face parametrizations. The integral of a one-form on a represented singular edge is independent of the smooth extension. Two extensions of the same edge agree on the open parameter interval, where their derivatives coincide, and the two endpoints are null. Assigning zero to edges without a smooth extension extends this assignment to all singular generators. The resulting real cochain evaluates the actual singular boundary even when some faces coincide. The integral of the exterior derivative depends only on the realized two-simplex.

The chart version starts with a manifold chart and a smooth coordinate map from a neighborhood of the parameter triangle. Composing with the inverse chart gives a smooth extension into the manifold. The induced map on singular chains transports the coordinate simplex and commutes with its boundary. The one-form cochain on the manifold integrates chart-contained edges in coordinates and uses zero outside the chart. On the pushed-forward chain this cochain gives the coordinate evaluation, so the exterior-derivative integral equals its value on the actual manifold singular boundary.

For two such presentations of the same simplex, the first coordinate map is restricted to the open preimage of the chart overlap. The manifold form's overlap law and composition of pullbacks identify the derivative integral there with the integral in the second coordinates. The transported map and the second presentation realize the same coordinate simplex, so extension independence identifies their derivative integrals. The two boundary evaluations then agree by Stokes. The standard parameter orientation is unchanged throughout.

The signed barycentric subdivision chain of a singular two-simplex is the image of the signed chain of subdivision words. Subdivision commutes with the actual singular boundary. Thus shared interior edges cancel in the singular chain group, leaving the sum of the subdivisions of the three original faces with signs \(+1,-1,+1\).

The atlas domains form an open cover. The existing mesh theorem gives a depth at which every piece lies in a chart. For a simplex with a smooth extension to a neighborhood of the parameter triangle, the affine map of each piece extends smoothly to the plane and can be restricted to an open preimage of the chart domain. This supplies smooth chart presentations for all pieces at that depth.

A represented singular edge has the same integral in every chart that supplies a smooth presentation. Restricting to the overlap and transporting the form gives this equality with the same edge parametrization. The resulting real cochain evaluates all the represented edges, including interior edges shared by pieces in different charts. Applying single-chart Stokes to each piece and extending linearly over the signed word chain identifies the finite sum of derivative integrals with this cochain evaluated on the subdivided outer boundary. At a fixed depth the sum is independent of the chart presentations.

The native subdivision of an oriented singular edge is the affine edge from its barycentre to its terminal vertex minus the affine edge from its barycentre to its initial vertex. A smooth presentation of the original edge extends along both affine maps. The signed Jacobian in each reparametrized integral gives the endpoint difference of the same primitive. Subtracting cancels the two barycentre values, including the sign of the decreasing parametrization.

Subdivision preserves the subgroup generated by represented edges and preserves their one-form cochain evaluation. Each admissible two-simplex subdivision has its entire boundary in that subgroup. The boundary chain map and further subdivision to the common depth \(r+s\) therefore identify the boundary evaluations, and hence the signed sums of the integrals of \(d\omega\), at any two admissible depths \(r\) and \(s\). For a simplex with a single-chart presentation, the original boundary is already in the subgroup, so the evaluation at every depth agrees with the original single-chart Stokes value.

For an arbitrary smooth two-form on the plane, one barycentric subdivision preserves its integral over the standard oriented triangle. The six native affine maps have vertices at the triangle barycentre, an edge midpoint, and a vertex. Their projected images are the six order regions of the three barycentric coordinates. The images cover the triangle and can overlap only on the three coordinate-coincidence lines, which have zero Lebesgue measure.

Each affine map has constant signed determinant of magnitude \(1/6\). In the order of the outer face index followed by the inner face index, the signs are \(+,-,-,+,+,-\). The affine inverse and the measure transformation identify each integral on a compact image region with the signed pullback integral on the standard triangle. The sum of the zero-extended regional coefficients agrees almost everywhere with the original coefficient. The resulting equality evaluates the actual signed barycentric subdivision chain with the pullback integrals on its cells. Independence of admissible subdivision depth for arbitrary manifold two-forms remains open.

## Dependencies

- [A04 Change of variables in multiple integrals](../libs/analysis/change_of_variables/README.md)
- [G04 Collars and boundary gluing](g04-collars-gluing.md)
