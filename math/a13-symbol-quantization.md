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

The package converts A08 test functions to A06 Schwartz functions and supplies a pointwise left-quantization formula with an absolutely integrable Fourier integrand. It proves cutoff convergence for the Fourier integral. When each entrywise frequency product has a fixed Schwartz preimage, the output is smooth and each spatial derivative inserts its frequency factor under the integral. Constant matrices act by matrix multiplication, and the coordinate symbol \(\xi_j\) gives \(-i\partial_j\) on each input column.

A06 frequency polynomials multiply Schwartz functions into Schwartz functions, with quantization given by substituting \(-i\partial_j\) for \(\xi_j\). An existing symbol represented by a finite sum of frequency polynomials with smooth spatial matrix coefficients has smooth output, the corresponding higher-order differential formula on test functions, and the spatial product rule. The spatial coordinate \(x_j\) gives a concrete order-zero symbol in this family.

Regularity for arbitrary spatially dependent symbols, symbol-order construction for general polynomial representations, general oscillatory amplitudes, proper support, distributional action, smoothing operators, principal-symbol uniqueness, and realization of asymptotic series remain open.
