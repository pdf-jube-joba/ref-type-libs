# A12 Sobolev spaces of bundle sections

## Requirements

- Primary implementation: `bundle_sobolev`.
- Construct L2 and integer-order Sobolev spaces for smooth complex bundles on compact manifolds using local trivializations and positive densities.
- Prove equivalence of norms from metrics, densities, coordinates, and partitions of unity, completeness, and density of smooth sections.
- Expose pairing with dual bundles, compactness of order-lowering inclusions, and correspondence between regularity in all orders and smoothness.

## Dependencies

- [Smooth bundles, frame bundles, and associated bundles](../libs/geometry/smooth_bundles/README.md)
- [A09 Sobolev estimates on Euclidean spaces](a09-euclidean-sobolev.md)
- [A10 Rellich compactness](a10-rellich.md)
- [A04 Change of variables in multiple integrals](../libs/analysis/change_of_variables/README.md)

## Status

For one bundle trivialization, the [local construction](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/Chart.ref) takes a compact subset of its domain and a strictly positive smooth coordinate density. A smooth section supported in that compact set gives one Euclidean complex \(L^2\) class per fiber coordinate. Each representative is the coordinate component multiplied by the square root of the density and extended by zero. The representatives vanish outside the compact coordinate image, and the coordinate map respects addition and complex scalar multiplication.

The [local energy](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/Chart/Energy.ref) is the Lebesgue integral of the density times the sum of squared coordinate moduli, extended by zero. It equals the sum of the squared norms of the Euclidean \(L^2\) classes. Its square root gives the local \(L^2\) length in the chosen frame.

For two strictly positive smooth densities in the same chart and frame, [energy comparison](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/Chart/CompareDensity.ref) gives constants \(m,M>0\) such that \(mE_1(s)\le E_2(s)\le ME_1(s)\) for every smooth section supported in the fixed compact set. Compactness bounds the density ratio and its reciprocal on the coordinate image. The pointwise inequalities then pass to the actual local energies by monotonicity of the integral.

For two smooth bundle atlas entries over the same base chart, [frame comparison](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/FrameComparison/Energy.ref) gives \(mE_1(s)\le E_2(s)\le ME_1(s)\) for a fixed positive density and compact support. The positive constants are independent of the section. The proof bounds the transition and inverse matrices on the compact coordinate image and integrates the resulting pointwise estimates.

For two bundle atlas entries whose base chart domains contain the same compact set, [chart comparison](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/ChartComparison/Equivalence.ref) allows each chart to have its own positive smooth density. Change of variables identifies the right local energy with the integral of its pullback on the overlap. The transported density is the right density composed with the actual chart transition, multiplied by the absolute determinant of its real derivative. Compactness bounds its ratio to the left density and the squared action of the bundle transition matrix. Applying the same argument in the reverse direction gives two positive comparison constants independent of the supported section.

Comparison across metrics and partitions of unity, the global norm and its completion, and positive-order and compactness results remain open.
