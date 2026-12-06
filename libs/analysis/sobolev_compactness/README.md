# Sobolev compactness

Rellich compactness for Euclidean Sobolev families with common compact support.

| Entry | Result |
| --- | --- |
| [Euclidean.Mask](src/Euclidean/Mask.ref) | Multiplication by the indicator of a measurable set is an \(L^2\) contraction. |
| [Euclidean.Gap](src/Euclidean/Gap.ref) | The order-lowering map \(H^{k+q} \to H^k\) is a contraction and preserves the physical \(L^2\) element. A common norm bound gives a common cutoff threshold for any positive tail tolerance. |
| [Euclidean.Gap.High](src/Euclidean/Gap/High.ref) | Splits the lower-order vector at \(w_q(\xi) = t\), where \(w_q(\xi) = (1 + \lvert \xi \rvert^2)^{q/2}\). The tail has \(H^k\) norm at most \(t^{-1}\) times the \(H^{k+q}\) norm. |
| [Euclidean.Gap.High.CompactRegion](src/Euclidean/Gap/High/CompactRegion.ref) | The retained frequency region is compact when \(q>0\). |
| [Euclidean.Kernel](src/Euclidean/Kernel.ref) | The Fourier kernel difference is bounded by \(2\lVert x\rVert_1\lVert \xi-\eta\rVert_\infty\). |
| [Euclidean.Support](src/Euclidean/Support.ref) and [LowRegion](src/Euclidean/Support/Equicontinuity/LowRegion.ref) | Masking an \(L^2\) class to a fixed compact set gives an integrable representative. Its Fourier integral descends to the \(L^2\) quotient. The real and imaginary parts of a norm-bounded family have compact closure in the uniform topology on each compact frequency region. |
| [Euclidean.Support.Identification](src/Euclidean/Support/Identification.ref) | The normalized integral of a supported representative agrees with the \(L^2\) Fourier transform on every compact frequency window. |
| [Euclidean.Gap.Rellich](src/Euclidean/Gap/Rellich.ref) | For \(q>0\), `theorem` gives compact closure of the order-lowered image of every norm-bounded \(H^{k+q}\) family whose physical classes have common compact support. The metric is the \(H^k\) norm metric. |
| [Cutoff](src/Euclidean/Gap/Rellich/Cutoff.ref), [Chart](src/Euclidean/Gap/Rellich/Chart.ref), and [DirectSum](src/Euclidean/Gap/Rellich/DirectSum.ref) | Compact closure persists after a lower-order smooth compact cutoff or compactly supported chart transport, and under binary direct sums with the product of the lower-order norm topologies. |

The Sobolev statements use the complex weighted Fourier model of [A09](../euclidean_sobolev/README.md) for nonnegative integer orders \(k\) and \(k+q\). Support means that the physical \(L^2\) class is fixed by the indicator of the common compact set. Signed orders, general smooth-kernel compactness, local Sobolev restriction, and assembly over a finite chart cover remain open here.

```sh
python3 scripts/check.py run --scope changed --package sobolev_compactness --checker /path/to/cli
```
