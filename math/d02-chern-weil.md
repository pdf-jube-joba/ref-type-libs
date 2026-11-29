# D02 Curvature and Chern–Weil classes

## Requirements

- Primary implementation: [`chern_weil`](../libs/geometry/chern_weil/README.md).
- Construct curvature, the Bianchi identity, and closed forms obtained by evaluating conjugation-invariant polynomials.
- Construct transgression forms between connections; prove connection independence and naturality of de Rham classes.
- Construct normalized Chern, Pontryagin, and Euler forms; expose direct-sum and product formulas.

## Progress

- The global primitives for the differences of `tr(F)` and `tr(F) ∧ tr(F)` give connection independence of their de Rham classes and commute with smooth pullback.
- The explicit global primitive for differences of `tr(F ∧ F)` commutes with smooth pullback, and its differential proves connection independence of the degree-four class.
- The unnormalized second Chern polynomial `e₂(F)` is closed. Its form, transgression, and de Rham class commute with pullback, and its class is connection independent.
- The block-diagonal connection glues across the paired bundles’ common chart cover. Its curvature splits into blocks, both curvature traces are additive, and the degree-four Whitney formula descends to de Rham classes for arbitrary connections on the sum.
- Intersection refinement handles independently indexed bundle atlases. The induced connections preserve the original trace and second Chern forms and classes, so the global Whitney formula applies to the original presentations.
- The real first Pontryagin form `−tr(F ∧ F)/(8π²)` is closed and natural. Its explicit scaled primitive is natural and proves connection independence. Whitney additivity holds on independently presented bundles, and descends to the class for any connection on their sum.
- On a rank-two oriented orthonormal atlas, metric compatibility gives skew curvature. The normalized entry `F₁₂/(2π)` glues to a closed Euler form whose wedge square is the first Pontryagin form of the same connection.
- The normalized difference entry `(A₁ − A₀)₁₂/(2π)` glues to a primitive of the Euler form difference for connections preserving the same metric. The Euler form and its de Rham class commute with pullback of the metric, connection, and oriented orthonormal frames.
- Reversing both ordered frame indices in each chart gives the negative Euler form.
- For a nowhere-zero smooth section, the fiber coordinates in the oriented orthonormal frames give a global one-form with exterior derivative `−e(F)`. On the punctured smooth total space, the tautological section of the pullback bundle sends `(x, v)` to `v`. Its angular form has exterior derivative `−p*e(F)`, where `p` is the bundle projection.
- The smooth unit-circle phase curve in a fixed fiber pulls back the global angular form to the normalized density `1/(2π)`. The integral from `a` to `b` is `(b − a)/(2π)`. For slope `s` the positive-ray mass of `x g(x) g(sx)` is `1/(1+s²)`, where `g` is the repository’s Gaussian. The rational semicircle and its antipodal copy give a positively oriented circuit in each orthonormal fiber chart. The global angular integral along the two arcs is `4 J/(2π)`, where `J = ∫₋₁¹ (1+s²)⁻¹ ds`. Each Gaussian ray section has Lebesgue integral `(1+s²)⁻¹`. The two Gaussian diagonals are null. Reflection and swapping show that the four wedges have equal Gaussian mass. Slice dilation and Tonelli give the positive wedge mass `J`, so the Gaussian plane normalization yields `4 J = 2π`. The global angular form has period `+1` on the positive rational fiber circuit.
- With squared fiber radius as the parameter, the smooth cutoff `ρ` equals `−1` at radii squared at most `1/4` and vanishes at radii squared at least `1/2`. The global primitive `β` extends `(1+ρ)α` by zero near the zero section. The closed two-form `p*e + dβ` restricts to `d(ρα)` on the punctured bundle, equals `p*e` near the zero section, and vanishes on an open neighborhood of the unit sphere. Its zero-section pullback is the Euler form.
- The integral of this closed two-form over each oriented metric unit disk fiber is `+1`. In an oriented orthonormal frame, the constant base projection kills the Euler pullback, leaving the exterior derivative of the pulled-back primitive. Rectangle Stokes on `[-1,1]²` gives four signed edge integrals of `J/(2π)`. The Gaussian normalization gives `4 J = 2π`, and the form vanishes for squared radius above `1/2`, so the square and disk have the same integral.
- The degree-two relative de Rham class of the cutoff form is defined using the mapping cone of restriction from the total space to the punctured total space. The cutoff cocycle `(p*e + dβ, ρα)` and the Euler–angular cocycle `(p*e, −α)` differ by the relative coboundary of `(β, 0)`. The induced map that keeps the ambient component and pulls back along the zero section takes this class to the de Rham Euler class.
- Smooth radial profiles may use different inner and outer squared radii. The difference of their relative Thom cocycles is the differential of the relative primitive `(β₁ − β₂, 0)`. Its ambient differential is the difference of the cutoff two-forms, and its restriction to the punctured total space is the difference of their angular components. The two profiles therefore define the same relative de Rham class, including the original profile as a special case.
- In each oriented orthonormal fiber frame, integration on the square paired with its boundary descends to the relative de Rham class. The pairing subtracts the signed integral of the punctured component along the four affine edge pullbacks from the bulk integral. Rectangle Stokes and the cancellation of corner terms in interval Stokes show that the pairing vanishes on relative coboundaries. For the cutoff representative the boundary contribution is zero, so the pairing evaluates its relative class to `+1`.
- The two affine triangles of the fiber square have ordered vertices `A,B,C` and `A,D,C` for the counterclockwise corners `A,B,C,D`. Their signed chain `[A,B,C] − [A,D,C]` cancels the common diagonal and has boundary `[B,C] − [A,D] − [D,C] + [A,B]`. The four edges come from the punctured fiber and their integration gives the boundary term of the square pairing. The simplex pullbacks give the two bulk integrals, and the comparison with the rectangular bulk integral remains open.
- Identifying the curvature class with the real image of the topological Euler class still requires a comparison with the Thom-class definition. Integral Pontryagin comparison, complex normalization, and general invariant polynomials remain open.

## Dependencies

- [Connections and covariant derivatives](../libs/geometry/bundle_connections/README.md)
- [L04 Symmetric polynomials and characteristic series](l04-symmetric-series.md)
