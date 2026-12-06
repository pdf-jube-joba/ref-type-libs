# A10 Rellich compactness

## Requirements

- Primary implementation: [`sobolev_compactness`](../libs/analysis/sobolev_compactness/README.md).
- Prove relative compactness in lower-order Sobolev spaces for Sobolev-bounded families with common compact support.
- Expose frequency cutoff and translation estimates and compactness of operators with smooth kernels.
- Prove compatibility with direct sums, restrictions, and cutoffs for gluing over finitely many coordinate neighborhoods.

## Dependencies

- [A09 Sobolev estimates on Euclidean spaces](a09-euclidean-sobolev.md)

## Status

For nonnegative integer orders \(k\) and \(k+q\) with \(q>0\), the Euclidean order-lowering map sends each Sobolev-bounded family with common compact physical support to a relatively compact subset of \(H^k\). The conclusion is compactness of the closure in the lower-order Sobolev norm.

A fixed smooth compact cutoff preserves the supported physical class and localizes Schwartz approximants. The modulus-one Fourier kernel and Cauchy–Schwarz then give uniform convergence of Fourier integrals. Plancherel identifies the normalized integrals with the retained \(L^2\) blocks. Paired real and imaginary Arzelà–Ascoli nets control the retained blocks after multiplication by the bounded lower-order weight. The uniform high-frequency estimate gives finite nets for the full lower-order image, whose closure is compact by completeness.

The compactness conclusion is preserved by lower-order smooth compact cutoffs and by compactly supported chart transport in the A09 model. Binary direct sums have compact closure in the product of the lower-order norm topologies.

General smooth-kernel compactness, restriction on local Sobolev spaces, and the assembly over a finite chart cover remain open.
