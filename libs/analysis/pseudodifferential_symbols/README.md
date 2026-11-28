# Pseudodifferential symbols on Euclidean open sets

Instantiate `pseudodifferential_symbols.Euclidean[n := n, rows := p, columns := q].On[U := U]` for an open subset \(U\) of \(\mathbb R^n\) and complex \(p\times q\) matrices.

`Symbol m` is the class \(S^m_{1,0}(U;\mathbb C^{p\times q})\) for real \(m\). A symbol has jointly smooth real and imaginary parts in every entry. For all compact \(K\subset U\), every pair of derivative lists \(\beta,\alpha\), and every matrix entry, `estimates` supplies a nonnegative constant \(C\) such that
\[
|\partial_x^\beta\partial_\xi^\alpha a_{ij}(x,\xi)|
\le C(1+|\xi|^2)^{(m-|\alpha|)/2}
\qquad (x\in K,\ \xi\in\mathbb R^n).
\]
Lists retain multiplicity and represent iterated coordinate derivatives. The joint calculus proves that adjacent partial derivatives commute. `MatrixBounds.sharedEstimate` supplies a single constant for all entries.

- `partialX` preserves order and `partialXi` lowers it by one. `Jets.mixed` handles arbitrary mixed derivatives. `raiseOrder` gives the inclusions for increasing real orders, and `Operations.sum` adds symbols of the same order. `Operations.sumMax` uses the larger order when the inputs have different orders.
- `Examples.zeroSymbol` works at every real order. `Examples.constantSymbol` places every constant matrix in order zero. `Examples.FrequencyCoordinate[j := j].symbol` places the coordinate \(\xi_j\), in every entry, in order one. `Smoothing.SmoothingSymbol` is the intersection over all real orders.
- `Classical.Expansion` represents jointly smooth homogeneous terms on the punctured frequency space and bounds every differentiated finite remainder on \(|\xi|\ge 1\). The \(k\)-th coefficient has degree \(m-k\), and the remainder after \(k\) terms has order \(m-k\). `Classical.leadingTerm` extracts the degree \(m\) term from a given expansion.
- `SchwartzBounds.estimate` bounds the product of any symbol jet with a Schwartz function, uniformly on compact spatial sets and with any of the natural weights from A06. `FourierInput.lift` embeds A08 complex test functions on \(U\) into the Schwartz space.
- `Quantization.Left.quantize` gives the pointwise left-quantization formula for vectors of Schwartz functions, with the Fourier normalization from A06. `Quantization.Left.test` accepts vectors of A08 test functions on \(U\).
- `FourierCutoff` proves componentwise convergence to the Fourier integral for any sequence of measurable frequency cutoffs bounded by one and converging pointwise to one.

The pointwise Fourier formula is a step toward the full operator theory. General oscillatory amplitudes, proper support, smoothness of the pointwise operator output, the action on distributions, the smoothing operator theorem, principal symbol uniqueness, differential operator agreement, and asymptotic realization remain open in A13.
