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

Finite polynomial matrix operators with smooth complex coefficients act on pairs of A08 distributions. On each compact test support, multiplication by a smooth coefficient preserves the support and satisfies a finite-order seminorm bound. The bilinear formal transpose first multiplies the test by the coefficient, then replaces each \(-i\partial_j\) in the polynomial operator by \(+i\partial_j\) in reverse composition order. For distributions induced by complex A08 test inputs, the output is the regular distribution of the compactly supported differential output. For a symbol with this polynomial representation, the differential output agrees pointwise with left quantization.

For all symbols, finite spatial Leibniz expansions have compact-local integrable envelopes. Local mean-value estimates dominate the difference quotients, and the parameter-integral theorem gives smooth left quantization with the differentiated-integral formula at every order. A spatial derivative either differentiates the symbol or inserts \(i\xi_j\) in the Fourier integrand.

A smooth real kernel with compact support in \(U\times U\) acts linearly on A08 test functions by integration against the input variable. Each spatial derivative integrates the corresponding kernel derivative. The output is a test function on \(U\) supported in the first projection of the kernel support. Both projections of the kernel support have compact inverse images of compact sets.

The same compact kernel acts on an A08 distribution on \(U\) by evaluating it on each input section of the kernel. Every section is supported in the same compact second projection. Mixed kernel derivatives control their finite-order seminorms and the difference-quotient error, yielding a smooth output with support in the first projection. For distributions induced by input test functions this action agrees with the integral operator.

For a compact kernel \(K\), each displacement section \(z\mapsto K(x,x-z)\) is a test function and its Fourier transform is Schwartz. The convolution theorem and Fourier inversion give the normalized Fourier formula for the kernel integral on test functions at each \(x\). On \(\mathbb R^n\), the construction for \(K(x,y)=a(x)b(x-y)\) with real test functions \(a,b\) yields the smoothing symbol \(a(x)\widehat b(\xi)\). Its mixed spatial and frequency jets satisfy bounds at every real order, and left quantization agrees with the compact-kernel operator on test inputs.

For a general compact real kernel, the pullback \((x,z)\mapsto K(x,x-z)\) is a smooth compactly supported joint test function. All displacement sections share one compact support bound. Spatial derivatives act on the pulled-back kernel, frequency derivatives insert displacement moments, and powers of \(1-\Delta_z\) give uniform Fourier decay at every mixed derivative. These estimates certify the displacement transform as a smoothing symbol at every real order. Its left quantization agrees with the kernel integral on test functions.

For any smoothing symbol, each frequency section is Schwartz. Its normalized inverse Fourier transform gives a displacement kernel that is jointly smooth in position and displacement. Mixed derivatives differentiate the symbol in position and insert \(i\xi_j\) for each displacement derivative. At every order, the differentiated integrands admit common integrable bounds on compact position sets, uniformly in displacement. Evaluating the displacement kernel at \(x-y\) and integrating against A08 test inputs agrees with left quantization by convolution and Fourier inversion.

A smooth compactly supported cutoff in \(U\times U\) localizes the inverse kernel of any matrix-valued smoothing symbol. A cutoff equal to one on a neighborhood of a prescribed compact subset preserves the kernel there. The localized kernel has proper support in both variables. Fourier transformation of its displacement sections gives a smoothing symbol whose inverse kernel recovers the localized kernel and whose left quantization agrees with the kernel integral on complex A08 test inputs. Evaluating the real and imaginary kernel sections on pairs of A08 distributions gives complex test-function outputs supported in the first projection of the cutoff support. On distributions induced by test inputs this action agrees with the kernel integral.

On \(\mathbb R^n\), multiplying the inverse kernel of a matrix smoothing symbol by \(b(x-y)\) for \(b\in C_c^\infty(\mathbb R^n)\) gives a smooth kernel with proper support in both variables. The proof bounds each compact projection restriction by a compact box using the displacement support. When \(b(0)\ne 0\) in positive dimension, the cutoff support is noncompact and both projections are onto. Fourier transformation of the compact displacement sections gives a smoothing symbol. To certify its mixed jets on a compact spatial set, the proof agrees with a jointly compact localization on an open neighborhood of that set. Fourier inversion recovers the displacement-cutoff kernel, and left quantization agrees with its integral on complex A08 test inputs.

The displacement-cutoff kernel acts on pairs of A08 distributions by evaluation on its real and imaginary input sections. For a compact output set, the second projection of the restricted displacement strip is a common compact input window. Multiplying the sections by any test cutoff equal to one on this window leaves the sections and all evaluations unchanged. On each open spatial window the action agrees with the smooth action of a jointly compact kernel, so its real and imaginary components are smooth on all of \(\mathbb R^n\). On distributions induced by complex A08 test inputs, the action agrees with the kernel integral and left quantization.

A closed relation inside a compact displacement strip determines compact input and output windows for compact sets. Its image of any closed input support is closed. A linear test transpose that respects these windows and satisfies the stated finite-order jet inequalities on each compact set is continuous in the A08 test-function topology. Precomposition defines a distributional action, preserves weak convergence of input distributions, and bounds the output support by the relation image of the input support.

Multiplying an arbitrary-order symbol by a real Schwartz frequency factor produces a smoothing symbol. The mixed jets satisfy compact-local bounds with every polynomial frequency weight. In particular, compact smooth frequency truncation followed by smooth displacement localization gives, at each fixed truncation, a properly supported smoothing kernel with its A08 distribution action and regular-input quantization agreement. Each real kernel component sends a real distribution to a smooth function supported in the strip image of any closed set containing the input support.

The general nonsmoothing action still requires convergence of these localized truncations in the compact-support test seminorms on the transpose side, with estimates uniform in the frequency cutoff. Oscillatory amplitudes, symbol-order construction for general polynomial representations, principal-symbol uniqueness, and realization of asymptotic series remain open.
