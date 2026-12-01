# A14 Composition and coordinate changes of pseudodifferential operators

## Requirements

- Primary implementation: `pseudodifferential_calculus`.
- Prove asymptotic expansions for composition and adjoints of local quantizations; bound each remainder's order and seminorms.
- Prove transformation laws under changes of coordinates and bundle frames and invariance of the principal symbol.
- Expose principal symbols on manifold cotangent bundles, gluing of operators, and order reduction for commutators.

## Dependencies

- [A13 Symbols and local quantization](a13-symbol-quantization.md)
- [A04 Change of variables in multiple integrals](../libs/analysis/change_of_variables/README.md)

## Checked progress

Finite scalar polynomial-frequency symbols on a Euclidean open set are represented by lists of smooth complex coefficients and real frequency polynomials. To compose two lists, apply the left polynomial to the right list one coordinate at a time. Each occurrence of (D_j=-i\partial_{x_j}) differentiates either the coefficient or the remaining input, which adds one frequency factor in the latter term. Order of composition is preserved.

The resulting list acts exactly as the composition on smooth functions and on complex A08 compact tests. A13 certifies its symbol and identifies its quantization with the differential test output. The composed symbol has order at most the sum of the input orders. This finite composition has no remainder.

The finite formal adjoint conjugates each smooth coefficient and applies the corresponding polynomial differential factors in reverse order. Expanding by the product rule puts the result back in the same finite polynomial form. Its symbol is certified at the input order, and its A13 quantization equals its complex A08 test output.

For compact complex tests, the Hermitian pairing is the integral of the first test times the conjugate of the second. The real and imaginary parts are given by the four integrals of real component products. The A08 derivative and integration-by-parts laws move each coordinate operator across this pairing, and multiplication moves across with the conjugate coefficient. The finite expansion therefore satisfies the actual identity $\langle Au,v\rangle=\langle u,A^*v\rangle$.

For an invertible affine coordinate map $\Phi(x)=Lx+b$ between Euclidean open sets, the transformed finite expansion pulls coefficients back along $\Phi^{-1}$ and replaces each frequency polynomial $p(\xi)$ by $p(L^{\mathsf T}\eta)$. The affine chain rule gives this substitution for each coordinate differential, and induction proves the exact formula for every polynomial expression and finite coefficient list.

Scalar composition with $\Phi$ gives the ordinary pullback of a compact complex A08 test. The compact support is controlled by the image of the original support under $\Phi^{-1}$. The affine operator identity holds on these actual tests, and A13's certified differential realization gives $\operatorname{Op}(a)(u\circ\Phi)=(\operatorname{Op}(a_\Phi)u)\circ\Phi$.

For a smooth one-dimensional diffeomorphism $y=\Phi(x)$ between open sets, the symbol $a_0(x)+a_1(x)\xi$ transforms to
$$
b(y,\eta)=a_0(\Phi^{-1}(y))+\bigl(a_1\Phi'\bigr)(\Phi^{-1}(y))\eta.
$$
The chain rule for $D=-i\partial$ gives the exact conjugacy on smooth functions. The same compact-test pullback as in the affine case gives the operator identity on complex A08 tests, and A13's differential realization gives the pointwise quantization identity.

For the quadratic symbol $a_0(x)+a_1(x)\xi+a_2(x)\xi^2$, the transformed coefficients are
$$
b_0=a_0\circ\Phi^{-1},\qquad
b_1=(a_1\Phi'-i a_2\Phi'')\circ\Phi^{-1},\qquad
b_2=(a_2(\Phi')^2)\circ\Phi^{-1}.
$$
Applying the product rule to the first derivative of the pullback gives the lower-order correction in $b_1$. The resulting conjugacy holds on smooth functions, on complex A08 compact tests, and pointwise for the corresponding finite A13 left quantizations.

For any finite one-dimensional polynomial expansion, put $J=\Phi'\circ\Phi^{-1}$. The chain rule replaces $D_x$ by $J D_y$. Starting from the constant expansion, a derivative step on a term $c(y)D_y^k$ produces $J(D_y c)D_y^k+JcD_y^{k+1}$. Combining constants, sums, scalar multiples, and these steps transforms every frequency polynomial. The original spatial coefficients compose with $\Phi^{-1}$ and multiply the resulting expansions. Terms of equal degree can stay separate in the finite list.

The transformed symbol has a certified order bounded by the original degree bound. Its differential action on compact complex A08 tests intertwines with pullback, and its finite A13 left quantization satisfies the same identity. The first- and second-order specializations act on the same compact tests as the closed formulas above.

For a smooth diffeomorphism between open sets of any finite Euclidean dimension, write $J_{ji}=(\partial_{x_i}\Phi_j)\circ\Phi^{-1}$. The transformed coordinate derivative is $\sum_j J_{ji}D_{y_j}$. Applying it to a term $c(y)D_y^\alpha$ produces the finite list of terms $J_{ji}(D_{y_j}c)D_y^\alpha$ and $J_{ji}cD_y^{\alpha+e_j}$ over target coordinates $j$. The construction represents each monomial by its ordered coordinate factors and keeps terms of equal degree separate. Iteration transforms each polynomial expression and each finite sum with smooth scalar coefficients.

The multidimensional expansion intertwines with pullback on smooth functions and on compact complex A08 tests. Its certified order is bounded by the original order, and its A13 left quantization at that bound satisfies the pointwise intertwining identity.

In a fixed Euclidean chart, a smooth complex frame change of finite rank has matrices $G$ from new to old coordinates and $H=G^{-1}$ from old to new coordinates. For $P=A_0+\sum_j A_j D_j$ with smooth matrix coefficients, the transformed operator has coefficients
$$
B_j=HA_jG,\qquad B_0=HA_0G+\sum_j HA_j(D_jG).
$$
The entrywise Leibniz rule proves $P_{\mathrm{new}}u=H P(Gu)$ on smooth coordinate vectors and on finite vectors of compact complex A08 tests. The degree-one coefficients transform by matrix conjugation. Derivatives of $G$ occur in the zeroth-order coefficient.

The same fixed-chart frame change holds for arbitrary finite matrix polynomial differential operators. A term consists of a smooth matrix coefficient and an ordered word of coordinate derivatives. At each letter, the Leibniz expansion differentiates the coefficient or extends the input word. For an old term $A D_w$, the transformed term with unchanged input word is $HAG D_w$. Each other term has coefficient $HA(D_vG)$ for a nonempty ordered word $v$ and an input word strictly shorter than $w$. The finite expansion preserves any given word-length bound and satisfies $P_{\mathrm{new}}u=H P(Gu)$ on smooth coordinate vectors and on vectors of compact complex A08 tests.

For the combined overlap, let $y=\Phi(x)$ map old base coordinates to new ones. Express the transition matrices $G$ and $H=G^{-1}$ on the old chart, with $G$ taking new-frame fiber coordinates to old-frame coordinates. First perform the matrix frame change in the old base coordinates. Then rewrite each matrix entry as a finite scalar polynomial expansion and apply the nonlinear coordinate change. The resulting operator satisfies
$$
\Phi^*(P_{\mathrm{new}}u)=H P_{\mathrm{old}}(G\Phi^*u)
$$
on smooth coordinate vectors and on compact complex A08 test vectors. Each scalar entry of the transformed operator has a certified order bounded by the original word-length bound. The transported frame correction of a term of length $k+1$ has order at most $k$.

The principal symbol at an order bound $m$ is the homogeneous part of degree $m$ of the actual finite expansion. On the old chart this collects precisely the derivative words of length $m$. In the coordinate recurrence, differentiating a coefficient contributes zero to the next highest degree. Each remaining factor replaces the old coordinate symbol by a Jacobian-weighted sum of new covector coordinates. The frame corrections from shorter words also contribute zero. For an old-to-new coordinate map $\Phi$ and a new covector $\zeta$, the resulting identity is
$$
\sigma_{\mathrm{new}}(\Phi(x),\zeta)=G(x)^{-1}\sigma_{\mathrm{old}}(x,D\Phi_x^{\mathsf T}\zeta)G(x).
$$
The coordinate symbol is $\zeta_j$ for $D_j=-i\partial_j$. At $m=0$ the empty derivative word contributes the constant multiplier.

In a fixed Euclidean chart the degree-$m$ symbol depends only on the action of the operator, for any common bound $m$ on the word lengths in two expansions. For a base point $x$, a real covector $\xi$, and a complex fiber vector $v$, the probe is built by successively multiplying by $i\xi\cdot(y-x)$ and dividing by the new degree, starting from $v$. A derivative word shorter than $m$ gives zero at $x$. A word of length $m$ gives the product of its covector coordinates times $v$, including the empty product at $m=0$. Evaluating the operator on these probes gives the degree-$m$ symbol applied to $v$. The basis vectors recover every matrix entry.

A smooth cutoff supported compactly in the chart and equal to one near $x$ turns each probe into a complex A08 test vector. Equality on that neighborhood preserves every ordered derivative at $x$. Equality of the operators on compact A08 test vectors therefore also determines the degree-$m$ symbol.

Finite word expansions restrict to arbitrary open subsets by restricting each coefficient. Restriction commutes with every ordered differential on restricted smooth vectors. The same word-length bound and pointwise principal symbol are preserved. On a coordinate and frame overlap, the transformed scalar entries consist of words, with their lengths controlled by the certified order estimate. Applying the normalized probe to each entry identifies the degree-$m$ symbol of the transformed operator with that of any independently supplied target list that agrees on smooth vectors on the overlap.

For a finite-rank smooth complex bundle on a smooth manifold, `PrincipalBundle` takes one finite expansion in each bundle chart, a common word-length bound, and agreement of their operator actions on every overlap. The geometric chart transitions restrict to diffeomorphisms of the overlap images. A cotangent functional is evaluated on the coordinate tangent basis, and the tangent transition identifies its coordinates with the transpose-Jacobian substitution. The smooth bundle frame transitions give the two inverse matrices in the Euclidean overlap law.

At an actual cotangent vector $\xi\in T_x^*M$, the local symbol acts by encoding an input in the frame, multiplying by the symbol matrix, and decoding in the same frame. The overlap law identifies these complex-linear endomorphisms of the actual fiber $F_x$. Pairwise equality composes through any middle chart on a triple overlap. The bundle cover and this equality give a unique fiber endomorphism with the computed local values.

The total space of the bundle pulled back to $T^*M$ is modeled by the real direct sum of the cotangent bundle and the underlying real bundle of $F$ over $M$. Its points are triples $(x,\xi,v)$, and its projection to $T^*M$ is smooth. In each product chart the degree-$m$ matrix is a finite sum of smooth coefficient entries times monomials in the covector coordinates. Multiplication by the matrix and realification of the resulting vector give a smooth coordinate map that keeps the base and covector coordinates fixed. The cotangent and complex frames identify this coordinate map with the glued fiber endomorphism. The bundle-chart cover then gives a smooth map of the total space over the cotangent bundle. The fiber action is complex-linear.

For every real $a$, the action at $a\xi$ is $a^m$ times the action at $\xi$. The degree-zero power is one, including at $a=0$. The homogeneity proof uses the degree grading and applies to all finite word expansions with the given order bound.

The same overlap hypotheses define a complex-linear operator on the bundle's actual smooth sections. Restrict the section's smooth chart components to the overlap. The inverse frame transition applied to the pulled-back target components recovers the source components, so the assumed overlap identity compares the two local differential outputs of this very section. Decoding the outputs gives the same value in the bundle fiber. These fiber values give a section whose chart components are the original smooth local differential actions. Ordered differentiation and matrix multiplication give additivity and complex homogeneity.

If an input section agrees on a chart neighborhood with the normalized degree-$m$ probe for $(x,\xi,v)$, the value of the global operator at $x$ is the smooth principal endomorphism applied to $v$. This uses locality of each differential word and the same finite probe calculation as in the Euclidean chart.

For finite matrix differential expansions the iterated Leibniz rule constructs an exact composition on smooth vectors and compact complex A08 tests. The composed word lengths are bounded by the sum of the two input bounds. At that degree the principal symbol is the pointwise matrix product of the input principal symbols. Each coefficient derivative disappears from the highest degree, and each input derivative contributes its covector coordinate. The commutator is represented by the difference of the two compositions and has the matrix commutator as its symbol at the sum of the input bounds. The degree-sum symbol vanishes when the principal symbols commute, including rank one in every dimension.

On a one-dimensional chart, the derivative words of any one length coincide. When the two input principal matrices commute at the unit covector at every point, the degree-sum coefficient can be deleted from the commutator expansion without changing its action. The retained list has order at most one less than the sum when the sum is positive. When the sum is zero the retained list is empty and the commutator acts by zero. More generally in any dimension an order-zero expansion with zero symbol acts by zero.

The commutator of two glued finite differential operators on smooth bundle sections acts in each chart by the checked local commutator expansion. This holds for two possibly different finite order bounds on the same bundle.

In every finite Euclidean dimension, deleting the words of length $d$ from a list bounded by $d$ changes each entry of its full finite symbol by the degree-$d$ principal-symbol entry. If the latter vanishes at every point and covector, the filtered and original entry symbols have the same actual left quantizers on compact tests. Cutoffs equal to one near the evaluation point transfer this equality to all smooth coordinate vectors by differential-word locality.

For finite commutators this constructs a list of order at most $m+k-1$ whenever $m+k>0$ and the two principal matrices commute pointwise. The rank-one case supplies this hypothesis automatically. When both orders are zero and the matrices commute, the reduced list is empty and the commutator is zero. In a bundle chart with commuting principal matrices the reduced list represents the same chart action of the actual global commutator on smooth sections.

For a compact spatial two-point amplitude, there is an absolutely integrable candidate for its left symbol. At fixed $x$ and $\xi$, Fourier transform the input section at frequency $\eta$ with the amplitude evaluated at $\xi+\eta$, multiply by $e^{ix\cdot\eta}$, and integrate in $\eta$ with the inverse Fourier normalization. Elliptic integration by parts in the input variable bounds the transformed section uniformly in the amplitude and Fourier frequency parameters considered separately. A two-sided logarithmic estimate for the translated frequency weight gives control at every real order $m$, including shifts near cancellation for negative $m$. These facts bound the candidate uniformly in $x$ by a constant times $\langle\xi\rangle^m$.

The Fourier transform of the product with a compact real input test equals the normalized convolution of the two Fourier transforms. The two-frequency integrand is jointly measurable. It is bounded by an integrable translated frequency weight times an integrable weighted Schwartz majorant of the test transform. Fubini and frequency translation identify the actual compact amplitude action with the left quantization integral of the candidate, pointwise for every output point and real compact test. Both inverse Fourier normalization factors are accounted for.

At fixed frequency the candidate is smooth in the output point. Each spatial derivative acts on the two spatial slots by the sum of their coordinate derivatives. This uses the diagonal derivative of the admissible profile and its commutation with frequency translation. Every spatial jet of the actual reduced integral satisfies the original order bound with a finite constant independent of the output point and frequency.

A frequency derivative commutes with reduction if the amplitude has that actual parameter derivative and the differentiated profile satisfies the bounds of order $m-1$. At fixed output point and Fourier frequency, dominated differentiation first passes the amplitude derivative through the integral in the input coordinate, with the common compact input window as support. A second dominated differentiation passes it through the outer frequency integral, using the translated order estimate and an integrable tail on a compact neighborhood of the parameter. The resulting derivative is the reduced integral of the differentiated profile, so its value has the order-$m-1$ bound.

The mixed-profile interface supplies the actual input derivative family. Its spatial step is the diagonal derivative, its frequency step is the partial derivative in the amplitude parameter, and its growth order drops by one for each frequency step. Reduction gives actual partial derivatives for every joint derivative word. Compact-local bounds for the next derivatives and the multivariable mean-value estimate give joint continuity of these integrals, hence smoothness. The mixed derivatives of the resulting A13 symbol are the reduced profiles, and their order estimates hold uniformly in the output position. For compact real tests the ordinary A13 left quantizer at this certified order agrees pointwise with the original amplitude action.

The first term in the left reduction of a compact two-point amplitude $a$ is its diagonal value $a(x,x,\xi)$. Freezing the amplitude frequency and applying Fourier inversion gives this term with the same normalization as the reduced symbol. The difference of the shifted and frozen Fourier integrands is estimated by the mean-value bound in the amplitude frequency. Integration by parts supplies enough decay in the separate Fourier frequency, and the frequency weight is controlled throughout the ball joining the two amplitude frequencies. This gives a bound by a constant times $\langle\xi\rangle^{m-1}$.

The same estimate applies to every differentiated profile. The actual derivatives of the diagonal value are these profiles evaluated on the diagonal. For a spatial step this follows by freezing frequency and applying the integrated diagonal derivative, then identifying the result by Fourier inversion. For a frequency step it follows directly from the input partial derivative law. The difference is therefore a smooth symbol of order $m-1$, with all the mixed seminorm estimates encoded in A13's symbol certificate. The first remainder is also an instance of the integral estimate used for higher truncations.

For a truncation at any natural number $N$, the frequency shift is expanded along $t\mapsto \xi+t\eta$. Its $k$th derivative is the finite contraction of the $k$ amplitude-frequency derivatives with $\eta$. Repeated one-variable differentiation and the mean-value bound control the Taylor residual on the whole segment. A Fourier weight of sufficiently high degree absorbs both the contraction and the translated order weight, leaving an integrable majorant of order $m-N$.

Fourier integration by parts replaces each frequency factor in the Taylor coefficient by $D_{y_j}=-i\partial_{y_j}$. Fourier inversion identifies the actual integrated coefficient with the corresponding finite sum of mixed derivatives at $y=x$, divided by $k!$. For every admissible differentiated profile the resulting truncation error satisfies a uniform pointwise bound at its order minus $N$.

At fixed Fourier integration frequency, the phased spectrum is jointly smooth in the spatial and amplitude-frequency variables. Its spatial derivatives are the phased spectra of the diagonal derivatives, and the frequency derivatives act on the original amplitude parameter. Schwarz commutation and the finite-sum derivative law identify the actual derivatives of the contracted Taylor coefficients. Translation preserves those derivative laws for the shifted spectrum.

The difference of the translated spectrum and the Taylor polynomial has the corresponding pointwise derivatives. On every compact frequency neighborhood the next profile's integrable envelope dominates the difference quotients. Differentiation under the integral identifies every mixed derivative of the actual truncation error with the corresponding differentiated profile's error. Thus the actual remainder is an A13 symbol of order $m-N$, with a bound for every mixed seminorm.

Each coefficient is a symbol at order $m-k$, where $k$ is its Taylor degree. This follows by subtracting consecutive certified remainders and identifying their difference with the explicit Fourier-inverted coefficient. The A13 asymptotic prefix and subtraction interfaces certify the whole expansion of the compact left reduction. The leading term is the diagonal amplitude.

The compact scalar amplitude class is closed under $a(x,y,\xi)\mapsto\overline{a(y,x,\xi)}$. The spatial swap carries the compact support and the finite spatial jet estimates to the swapped window. Conjugation changes the sign of the imaginary part. The diagonal spatial derivatives and amplitude-frequency derivatives give the corresponding mixed profiles at the same orders.

For the Euclidean Lebesgue pairing with the usual scalar Hermitian metric, the actual A13 left quantizers of the original and conjugate-swapped reductions satisfy the formal adjoint identity on compact complex A08 tests. The real tensor pairing uses spatial exchange and complex conjugation of the phase. The four real channels combine into integrable representatives of the two complex products, using the checked complex linearity of the original left quantizer. The adjoint symbol has the all-orders expansion for the conjugate-swapped amplitude. Its leading term is the conjugate diagonal, with remainders certified at order $m-N$ for every truncation.

For a scalar right symbol $b(y,\xi)$ of order $m$ with one compact support in $y$ for all $\xi$, every spatial section is a compact A08 test. Its spatial jets are the corresponding symbol jets. Integrating by parts with powers of $1-\Delta_y$ bounds its partial Fourier transform by a constant times $\langle\xi\rangle^m\langle\eta\rangle^{-2q}$ for every natural $q$. The ordinary quantizer of $b$ produces a smooth output with the same compact support on Schwartz inputs, including compact complex A08 tests.

For an arbitrary scalar left symbol $a$ of order $k$, define the compact-right composition integral by
$$
c(x,\xi)=(2\pi)^{-n}\int e^{ix\cdot\eta}a(x,\xi+\eta)\widehat{b(\cdot,\xi)}(\eta)\,d\eta.
$$
The translated weight estimate for every signed left order and the rapid decay in $\eta$ give absolute convergence and a bound by $C\langle\xi\rangle^{k+m}$ on every compact output window. The bound holds for the actual integral.

The Fourier transform of the right quantizer output is an absolutely convergent integral of $\widehat u(\xi)\widehat{b(\cdot,\xi)}(\theta-\xi)$ with the inverse Fourier normalization. A first Fubini exchange uses the compact spatial support and the weighted Schwartz majorant of $\widehat u$. A second exchange uses the translated integrable frequency envelope. Translation by $\xi$ in the inner integral proves that the actual composition of the two ordinary quantizers is the left quantization integral of $c$ on Schwartz inputs. This identity also holds for their compact complex A08 test actions.

The partial Fourier transform of the compact right symbol is jointly smooth in its frequency parameter and Fourier variable. On a compact neighborhood of the parameter a smooth cutoff makes its spatial section into a compact joint test, and the actual partial Fourier transforms agree on that neighborhood. Every parameter derivative commutes with this partial transform. The derivative symbols retain the same spatial support. At parameter derivative degree $j$, arbitrary Fourier decay holds with the right order reduced to $m-j$.

For each natural truncation degree $N$, expand the left frequency section along $t\mapsto\xi+t\eta$ at $t=0$. The actual directional jets are finite ordered contractions of the left frequency derivatives. The analogous compact-window bound for the Taylor residual uses order $k-N$ in $\xi$ times a finite power of the Fourier weight in $\eta$. The two-sided shifted-weight estimate applies along the whole segment.

The Taylor moments of the right transform are inverse Fourier transforms of actual Schwartz functions. Each occurrence of $\eta_j$ in the ordered contraction replaces the right spatial test by $D_{y_j}=-i\partial_{y_j}$ before evaluating at $y=x$. The normalized integrated finite sum therefore consists of the ordered contractions of the left frequency and right spatial derivatives with the inverse factorial. Its first term is the product $a(x,\xi)b(x,\xi)$.

The difference between the actual composition integral and this finite sum equals the integral of the pointwise Taylor residual multiplied by the right transform and the phase. Rapid decay of the right transform absorbs the polynomial growth of the Taylor residual in $\eta$. The resulting bound on each compact output window is $C\langle\xi\rangle^{k+m-N}$ for every $N$.

Spatial differentiation of the actual composition integral differentiates the left symbol or transfers the plane-wave derivative to the compact right spatial section by Fourier integration by parts. A frequency derivative differentiates either symbol and drops the combined order by one. On a compact neighborhood of the two parameters the differentiated densities share an integrable Fourier weight. Dominated differentiation gives these formulas for the integral, and the differentiated right symbols keep the original compact support.

Iterating the two rules gives actual mixed jets as finite sums of composition integrals for differentiated inputs. Their compact output window estimates give continuity of each jet by the mean-value estimate and the full A13 symbol certificate at order $k+m$. The ordinary A13 left quantizer of this certified symbol equals the actual composition on Schwartz inputs and compact complex A08 tests.

Every frozen Taylor contraction differentiates in the joint parameters by applying the same contraction to the corresponding partial derivative of the left symbol. The parameter derivative commutes with the ordered frequency derivatives by equality of mixed partials. In the residual integral, the spatial derivative again transfers the derivative of the phase to the right section. Frequency differentiation acts on either input.

The actual remainder of each truncation satisfies the same mixed derivative recurrence. The differentiated right sections are supported in the original compact window. The rapid Fourier bound for the corresponding Taylor residual gives an integrable envelope on a compact parameter neighborhood. Consequently, after any frequency jet of degree $j$, the remainder has a compact-local bound of order $k+m-N-j$. The mixed jets give a full A13 symbol certificate at order $k+m-N$ for every truncation $N$.

Consecutive certified remainders give symbols for the explicit ordered Taylor coefficients, with the coefficient of degree $j$ at order $k+m-j$. Their finite prefix plus the certified remainder equals the actual composition symbol, and the first coefficient is the pointwise product. Thus compact-right composition has an all-orders expansion with all mixed seminorm estimates.

For arbitrary scalar symbols $a$ and $b$ on Euclidean space and a real compact smooth cutoff $\chi$, the amplitude $\chi(x)b(x,\xi)$ retains the order of $b$ and has a common compact spatial support. Its ordinary quantizer is exactly multiplication by $\chi$ after quantization of $b$. The intermediate output is an actual compact complex A08 test. Applying the composition formula to it gives the full expansion, with every mixed remainder estimate, for the localized product $\operatorname{Op}(a)M_\chi\operatorname{Op}(b)$.

The two products with the same intermediate cutoff have the same scalar leading term $\chi a b=\chi b a$. Subtracting their first certified remainders and multiplying the result by $\chi$ gives an actual symbol of order $k+m-1$. Its quantizer, with compact smooth output, equals the commutator of $M_\chi\operatorname{Op}(a)$ and $M_\chi\operatorname{Op}(b)$ on compact complex tests. The cancellation uses the scalar product law.

For a smooth scalar function, the frequency-independent symbol has order zero and its ordinary quantizer is multiplication by that function. Multiplying a symbol by the same spatial function gives the exact left multiplication of its quantizer. For smooth functions $g$ and $h$, compact-right composition therefore gives a symbol for $M_h\operatorname{Op}(a)M_\chi M_g$ at the order of $a$. Its all-orders scalar expansion has certified mixed remainder estimates. On compact complex tests whose component supports lie where $\chi=1$, this quantizer agrees with $M_h\operatorname{Op}(a)M_g$. The leading symbol on the output plateau is $h a g$ modulo one lower order.

A native finite-rank A13 matrix symbol can be separated into scalar entries and reassembled with the same order bounds, including all mixed jets. Its ordinary quantizer on a vector of compact complex tests is the finite sum of the scalar entry quantizers. Applying the scalar frame formula to each index pair and summing yields an actual native matrix symbol for $M_H\operatorname{Op}(A)M_\chi M_G$. On the common input plateau the action is $M_H\operatorname{Op}(A)M_G$. Its symbol is $\chi H A G$ plus a native matrix symbol one order lower. For inverse frames this gives the matrix conjugation law on the output plateau.

A positive smooth density coefficient $\rho$ and positive smooth scalar metric coefficient $h$ give the combined chart weight $w=\rho h$. Its reciprocal is smooth. The compact scalar amplitude adjoint for the Lebesgue pairing can be conjugated by these two smooth multipliers. For a compact input test on the cutoff plateau, the resulting symbol acts by $M_{w^{-1}}\operatorname{Op}(a)^* M_w$ and satisfies the adjoint identity for the weighted pairing. The two weighted products have actual integrable representatives from the unweighted pairing on the weighted test. The symbol has an all-orders expansion with certified mixed remainder estimates. On the output plateau its leading term agrees with the Lebesgue adjoint symbol modulo one lower order, since $w^{-1}w=1$.

For compact two-point amplitudes of finite matrix rank, take the scalar conjugate-swapped reduction for each transposed entry. Native assembly gives an actual matrix quantizer. Finite sums of the integrable Hermitian products give the adjoint identity on vectors of compact complex A08 tests. Its degree-zero coefficient is the conjugate transpose of the diagonal amplitude. The matrix Taylor coefficients and every remainder are assembled at their respective orders, so the order-\(m-N\) estimates hold for all mixed jets of the actual subtraction remainder.

For smooth matrix multipliers \(G,H\), the localized frame expression \(M_H\operatorname{Op}(A)M_\chi M_G\) also has an all-orders matrix expansion. The coefficients come from summing the scalar frame coefficients over the two internal indices. The same sums certify every mixed remainder estimate, and the resulting symbol has the checked frame action on compact test vectors.

For a smooth Hermitian matrix weight \(W\) with a smooth inverse \(W^{-1}\), use the matrix frame expression with \(G=W\) and \(H=W^{-1}\) on the Lebesgue adjoint. The compact test vector \(Wv\) is formed by actual test multiplication and finite sums. On the input plateau the transformed adjoint satisfies the weighted pairing identity \(\langle Au,v\rangle_W=\langle u,A^\dagger v\rangle_W\), using the pointwise inverse law on the actual adjoint output. The two weighted densities are integrable. With a positive smooth density coefficient \(\rho\) and a smooth metric matrix \(g\) supplied with its smooth inverse, the construction uses \(W=\rho g\) and \(W^{-1}=\rho^{-1}g^{-1}\). This gives a chart adjoint with all mixed remainder estimates.

For a smooth map $\Phi$ on a Euclidean chart and a ball contained in its domain, the averaged Jacobian on pairs in the ball is
$$
M(x,y)=\int_0^1 D\Phi(y+t(x-y))\,dt.
$$
All its entries are smooth in both endpoints. The fundamental theorem of calculus gives $\Phi(x)-\Phi(y)=M(x,y)(x-y)$. Transposition gives the exact Fourier phase identity under $\xi=M(x,y)^{\mathsf T}\eta$. At diagonal points $M(x,x)=D\Phi(x)$.

For a diffeomorphism, the open set where $M$ is invertible contains the whole diagonal of this window. On this open set the inverse matrix is smooth by the cofactor formula, and its determinant magnitude is smooth by the positive square-root formula. The smooth Jacobian factor $|\det M(x,y)|/|\det D\Phi(y)|$ is one on the diagonal. These give the phase and density factors for the change of variables in the localized two-point integral.

At fixed output \(x\), take a complex compact smooth coefficient in the input and frequency variables, supported where the averaged Jacobian is invertible. Multiplication by the old Fourier phase gives actual compact integrable sections. Ordinary linear change of variables in each frequency fiber replaces \(\xi\) by \(M(x,y)^{\mathsf T}\eta\) and changes the phase to the one at the new coordinates. The integral over the input coordinate uses the compact marginal and ordinary chart change of variables. The resulting integrable density vanishes outside the transported window, and its sections carry the factor \(|\det M(x,y)|/|\det D\Phi(y)|\). The two resulting integrals agree with the same inverse Fourier normalization. This applies at finite frequency truncation. Passing to the unrestricted frequency integral still requires transported mixed seminorm estimates and convergence with the frequency cutoff depending on the spatial pair.

Two-sided linear norm bounds give two-sided comparison of the symbol weights at every signed real order. The comparison constants are explicit powers of positive factors formed from the two norm bounds and the dimension.

On every compact subset of the nonsingular pair domain, the smooth averaged transpose Jacobian and its smooth inverse have uniform linear norm bounds. Summing the absolute entries bounds each matrix norm, and compactness bounds those sums. This gives uniform weight comparison in both directions, including for negative orders. The pullback \((x,y,\eta)\mapsto (x,M(x,y)^{\mathsf T}\eta)\) is an actual smooth map. Applying the original symbol estimate on the compact image of the old output coordinate and then the weight comparison gives \(|a(x,M(x,y)^{\mathsf T}\eta)|\le C\langle\eta\rangle^m\) for each entry of every order-\(m\) symbol. This is the zeroth-jet estimate on the transported symbol. Higher transported mixed jets and the moving-cutoff convergence remain open.

If the common compact spatial support of a two-point amplitude avoids the diagonal, its spatial section jets vanish at the diagonal. The actual Fourier-inverted Taylor coefficients of its left symbol all vanish. The left symbol equals its certified remainder at every truncation, which makes the symbol smoothing with all mixed seminorm estimates.

For two compact reductions whose amplitude difference is represented on a compact set away from the diagonal, Fourier linearity and linearity of the absolutely convergent reduction integral identify the symbol difference with that smoothing symbol. Its ordinary quantizer equals the difference of the actual left quantizers on complex compact tests. This gives the smoothing correction for a change of localization when the two cutoffs produce such an off-diagonal compact difference.

For finite-rank matrix symbols of arbitrary real orders, the localized composition sums the scalar compact-right products over the intermediate matrix index. The intermediate output in each row is an actual sum of compact complex tests and agrees with multiplication by the cutoff after the native right quantizer. The resulting native symbol acts by the actual composed quantizers. The finite sums preserve the scalar expansions and certify every mixed remainder seminorm at order $k+m-N$. Its leading term is the pointwise matrix product with the intermediate cutoff.

For the actual commutator of the two output-localized matrix quantizers, subtract the two localized compositions and apply the output cutoff. The symbol has order $k+m$ and leading expression $\chi^2(AB-BA)$ modulo a native symbol of order $k+m-1$. If the full pointwise matrix symbols commute, the lower-order symbol gives exactly the same action on compact complex tests.

For classical matrix symbols, choose a common smooth frequency cutoff that vanishes near zero and is one throughout the exterior. Extending each cutoff homogeneous leading term by zero gives a smooth global symbol representative. Its jets agree with the original homogeneous jets on the exterior by locality. The first classical remainder estimate there and compact frequency bounds in the interior certify the difference at one lower order in every mixed seminorm.

If the homogeneous leading matrices commute on the punctured frequencies, their cutoff representatives commute at every frequency. Expand the full pointwise matrix product difference using the two lower-order remainders. The four surviving products each contain a first remainder and have order \(k+m-1\). Adding the checked composition remainders gives a native symbol of order \(k+m-1\) for the actual localized commutator on compact complex tests. The hypothesis concerns the homogeneous leading matrices alone.

The general local chart constructions remain open. These include full operator covariance under nonlinear changes of coordinates, intrinsic gluing of the chart adjoints in general bundle rank, principal-symbol invariance and general operator gluing.
