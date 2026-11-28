# A13 Symbols and local quantization

## Requirements

- Primary implementation: `pseudodifferential_symbols`.
- Define matrix-valued symbols \(S^m_{1,0}\) on Euclidean open sets and classical homogeneous expansions; prove derivative estimates.
- Construct oscillatory integrals as cutoff limits and properly supported quantization operators acting on test functions and distributions.
- Expose smoothing operators, principal symbols, agreement with differential operators, and realization of asymptotic series.

## Dependencies

- [A06 Schwartz spaces and the Fourier transform](a06-schwartz-fourier.md)
- [A08 Distributions and weak derivatives](../libs/analysis/distributions/README.md)

## Implementation progress

The [Euclidean symbol package](../libs/analysis/pseudodifferential_symbols/README.md) implements the real-order matrix-valued symbol classes, compact-set estimates, spatial and frequency differentiation, order inclusions, and concrete examples. It also defines classical expansions through homogeneous terms and finite remainder estimates on the exterior frequency region.

The package converts A08 test functions to A06 Schwartz functions and supplies a pointwise left-quantization formula with an absolutely integrable Fourier integrand. It proves cutoff convergence for the Fourier integral. General oscillatory amplitudes, properly supported operators, distributional action, smoothing operators, principal-symbol uniqueness, differential operator agreement, and realization of asymptotic series remain open.
