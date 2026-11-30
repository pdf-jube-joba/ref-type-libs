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

On a compact smooth manifold, [finite localization](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/FiniteLocalization.ref) constructs a finite smooth partition of unity subordinate to the bundle atlas. The [global degree-zero energy](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/Global.ref) sums the checked local (L^2) energies of the sections (chi_k s), with a strictly positive smooth coordinate density in each piece. It is nonnegative and equals the real diagonal of a Hermitian sesquilinear pairing. It vanishes exactly when the section vanishes everywhere. The proof uses positive measure on Euclidean open neighborhoods and the partition identity (sum_kchi_k=1).

[Comparison of finite choices](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/GlobalComparison/Equivalence.ref) gives positive constants independent of the section for any two such finite partitions, including different chart assignments and densities. Products of the partition weights give compact supports in the chart overlaps. Local comparison on these overlaps and the normalization of the two partitions give the two global estimates.

The [complex Hilbert completion](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/Global/Completion.ref) is the closure of the image of smooth sections in the finite Hilbert product of their local Euclidean (L^2) coordinates. The canonical map is complex linear, injective, isometric for the square root of the global energy, and has dense image. It preserves the global Hermitian pairing. The [comparison of completions](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/GlobalComparison/Completions/Equivalent.ref) extends the identity on smooth sections to inverse bounded complex-linear maps for any two finite choices.

For every nonnegative integer \(k\), the [Sobolev completion](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/Global/Completion/Sobolev.ref) uses a fixed finite partition, bundle atlas entries, and positive smooth coordinate densities. Each scalar component of a localized section is multiplied by the square root of its density, extended by zero, and embedded in the Euclidean Fourier \(H^k\) model. The global smooth-section norm is the square root of the sum of the squared local \(H^k\) norms. The canonical map into the Hilbert completion is complex linear, injective, isometric, and dense. For smooth sections the actual coordinate derivatives through order \(k\) have \(L^2\) norms bounded by the global Sobolev norm and vanish off the fixed compact coordinate supports. The [physical map to the degree-zero completion](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/Global/Completion/Sobolev/ToL2.ref) is an injective linear contraction and agrees with the canonical degree-zero map on smooth sections.

For two finite choices from a common smooth bundle atlas, [the Sobolev norm comparison](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/GlobalComparison/Sobolev/EquivalentNorms.ref) gives uniform bounds in both directions for smooth sections at each nonnegative integer order. On each overlap, a smooth cutoff is one on the compact support of the product of the two partition weights. The refined coordinates are sums of pullbacks of the original coordinates with coefficients formed from the inverse frame transition, the cutoff, the target partition weight, and the ratio of the square roots of the two densities. The Euclidean integer-order coordinate estimate includes the chain rule, product rule, and Jacobian bound. Summing the refined terms via the partition identity gives the global comparison.

The [comparison of the integer-order completions](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/GlobalComparison/Sobolev/CompareCompletions/Equivalent.ref) extends the identity on smooth sections in both directions. The norm estimates control the distances on the dense images of smooth sections. Completeness gives the extensions by limits of smooth approximations, and uniqueness of those limits makes the two bounded complex-linear maps inverse to one another.

The [compatibility with degree zero](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/GlobalComparison/Sobolev/CompareCompletions/Equivalent/Compatibility.ref) shows that these comparisons commute with the canonical maps into the degree-zero completions. For smooth sections both routes give the same canonical inclusion. Since both routes preserve limits, this equality extends to every element of the completions.

For every positive integer \(k\), the [canonical map from the Sobolev completion into the degree-zero completion](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/Global/Completion/Sobolev/Rellich.ref) is compact. The localized physical coordinates of smooth sections are fixed by multiplication by the indicator of the corresponding compact coordinate support. The mask is a bounded \(L^2\) operator, so this condition persists along smooth approximations of completion elements. The Euclidean compact-support Rellich theorem gives relative compactness of each coordinate image of a Sobolev ball. Finite coordinate nets give a net in the Hilbert product, and the net transfers to the complete degree-zero subspace.

The [subsequence theorem](../libs/analysis/bundle_sobolev/src/Complex/On/Family/Of/Global/Completion/Sobolev/Rellich/Ball/Sequences.ref) applies to every uniformly Sobolev-bounded sequence in the completion. It extracts one subsequence in the ambient finite product and uses the sequential closedness of the degree-zero image closure to lift its limit to the degree-zero completion.

Identification with an independently defined measurable or weak-derivative space of sections and comparison with a separately specified bundle metric remain open.
