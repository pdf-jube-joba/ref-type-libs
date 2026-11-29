# `chern_weil`

Curvature and trace forms for smooth real vector bundles with connection.

| Entry | Purpose |
| --- | --- |
| `Local.On.Curvature` | The matrix-valued curvature (F = dA + A \wedge A), its adjoint covariant derivative in degree two, and the Bianchi identity |
| `Local.On.Curvature.Coordinates` | Comparison with the expansion in the Euclidean coordinate basis |
| `Local.On.Curvature.MixedTrace` | Local Bianchi formula for the differential of `tr(B ∧ F)` for any matrix-valued one-form `B` |
| `Local.On.QuadraticTransgression` | Endpoint curvature comparison, cubic correction, and the local transgression identity |
| `DirectSum.On.Connections.SecondChern` | Local Whitney sum formula for block-diagonal connections on a common coordinate domain |
| `Global.On.Family.Of.Paired.Using.Connections` | Direct-sum connection for paired bundles on a common chart cover, with global block curvature, trace additivity, and Whitney formulas |
| `Global.On.Family.Of.Reindex.Connection` | Reindex a covering atlas and preserve the connection data, trace forms, and classes |
| `Global.On.Family.Of.Refinement.OnCover.Connection` | Pull a connection and its curvature through refinement charts on the same manifold and compare the resulting forms and classes |
| `Global.On.Family.Of.Independent.With.Connections` | Refine independently indexed atlases by intersection, construct the smooth bundle sum, and prove the global Whitney identities for the original forms and classes |
| `Global.On.Family.Of.Curvature` | Bundle curvature assembled from the local matrices and their overlap laws, with the Bianchi identity in every bundle chart |
| `Global.On.Family.Of.Curvature.TraceForm` | The global closed form `tr(F)` and its de Rham class |
| `Global.On.Family.Of.Curvature.QuadraticTrace` | The global closed form `tr(F ∧ F)`, its de Rham class, and closed evaluations of quadratic trace polynomials |
| `Global.On.Family.Of.Curvature.QuadraticTrace.Pontryagin` | Closed real first Pontryagin form, its coordinate formula, and its de Rham class |
| `Global.On.Family.Of.Curvature.QuadraticTrace.SecondChern` | Closed unnormalized second Chern polynomial and its de Rham class |
| `Global.On.Family.Of.Transgression` | The trace of the connection difference as a primitive of the difference of the degree-two trace forms, and connection independence of their classes |
| `Global.On.Family.Of.Transgression.TraceSquare` | Global primitive for the difference of `tr(F) ∧ tr(F)` and equality of its de Rham classes |
| `Global.On.Family.Of.Transgression.QuadraticTrace` | Global primitive for the difference of `tr(F ∧ F)` and equality of its de Rham classes |
| `Global.On.Family.Of.Transgression.SecondChern` | Global primitive for the second Chern polynomial difference and connection independence of its class |
| `Global.On.Family.Of.Transgression.Pontryagin` | Scaled trace-of-curvature-square primitive and connection independence of the first Pontryagin class |
| `RankTwo.Angular.On.Cartesian` | Closed Cartesian angular one-form on a smooth nonvanishing pair |
| `RankTwo.OnManifold.Family.Of.Euler.Angular` | Normalized angular form on punctured product charts, with the curvature differential and equality in actual overlap coordinates |
| `RankTwo.OnManifold.Family.Of.Euler.Section` | Global angular one-form for a nowhere-zero smooth section and its exterior derivative |
| `RankTwo.OnManifold.Family.Of.Euler.Angular.PuncturedTotal` | Smooth punctured bundle, smooth projection, and the global form in `Tautological` |
| `RankTwo.Angular.PhasePath` | Positive unit-speed phase and its normalized interval integral |
| `RankTwo.OnManifold.Family.Of.Euler.Angular.PuncturedTotal.Tautological.Fiber` | Smooth unit-circle phase curve and the global angular form’s pullback along it |
| `RankTwo.Angular.RationalArc` | Rational semicircle and its antipodal arc, with unit vectors, positive angular density, coverage, and endpoint identities |
| `RankTwo.OnManifold.Family.Of.Euler.Angular.PuncturedTotal.Tautological.RationalFiber` | Rational circuit in an orthonormal bundle chart and the integral of the global angular form along its two arcs |
| `RankTwo.Angular.GaussianRay` | Proper interval integrals and the Riemann and Lebesgue positive-ray mass of the weighted Cartesian Gaussian |
| `RankTwo.On.Orthogonal.Euler` | Closed normalized curvature entry and its local square formula for a rank-two orthonormal metric connection |
| `RankTwo.OnManifold.Family.Of.Euler` | Euler form on an oriented orthonormal bundle atlas and its global square formula |
| `RankTwo.OnManifold.Family.Of.Transgression` | The global Euler primitive for two connections compatible with the same metric and equality of their de Rham classes |
| `RankTwo.OnManifold.Family.Of.Euler.Pullback` | Naturality of the Euler form and class for the induced metric, connection, and ordered frames |
| `Pullback.Between.Family.Of.Naturality` | Pullback of the trace forms, the second Chern polynomial, the first Pontryagin form, and their de Rham classes |
| `Pullback.Between.Family.Of.Transgression` | Pullback of the trace, second Chern polynomial, and first Pontryagin primitives |

The local curvature and covariant derivative use the convention (D_A F = dF + A \wedge F - F \wedge A).

For `B = A1 − A0`, the primitive for the difference of `tr(F ∧ F)` is `tr(B ∧ F1) + tr(B ∧ F0) − (1/3) tr(B ∧ B ∧ B)`. The chart overlap laws glue the mixed terms and the cubic term.

The unnormalized second Chern polynomial is `e₂(F) = 1/2 (tr(F) ∧ tr(F) − tr(F ∧ F))`. On a common coordinate domain, the block-diagonal connection has `e₂(F₁ ⊕ F₂) = e₂(F₁) + e₂(F₂) + tr(F₁) ∧ tr(F₂)`.

The paired bundle API uses the frames of the second bundle over the first bundle’s chart cover. `Connections.value` assembles the block-diagonal connection on the smooth bundle direct sum. `CharacteristicForms` gives the global Whitney equality, and `CharacteristicForms.Cohomology.For` gives the class formula for any connection on the sum.

For independently presented bundles, the intersection charts restrict each first-bundle chart to its overlap with a second-bundle chart. The refined connections use the induced coordinate maps. The resulting Whitney formula refers to the original curvature forms and classes.

The real first Pontryagin form uses `p₁(F) = −tr(F ∧ F)/(8π²)`. The normalization uses the circle constant from `fourier_schwartz.Normalization` with a proof that `8π²` is nonzero. `Independent.With.Connections.CharacteristicForms.Pontryagin` proves form additivity for the block-diagonal connection on the sum of independently presented bundles. Its `For` module gives class additivity for any connection on that sum.

For a rank-two connection compatible with the bundle metric, use an atlas whose ordered frames have identity Gram matrix and whose transitions have the form `[[a, b], [−b, a]]` with `a² + b² = 1`. The Euler form uses `F₁₂/(2π)`, with the first frame vector indexing the row and the second indexing the column. The connection and curvature matrices are skew, and the actual transition matrices preserve the normalized entry on overlaps. The resulting closed degree-two form satisfies `p₁(F) = e(F) ∧ e(F)` for the same connection.

For two connections preserving the same metric, the normalized entry `(A₁ − A₀)₁₂/(2π)` glues to a global one-form. Its exterior derivative is `e(F₁) − e(F₀)`. Pullback uses the metric, connection, and ordered frames induced on the pullback bundle and preserves both the Euler form and its de Rham class.

Swapping both ordered indices of the connection in each chart produces the negative Euler form in those coordinates. The corresponding global form is uniquely determined by these reversed chart entries.

Identification with the real image of the topological Euler class still requires a comparison between the curvature construction and the Thom-class definition.

On a punctured fiber chart, write `r² = u² + v²` for the squared fiber radius. The normalized angular form is `((u dv − v du)/r² − π* A₁₂)/(2π)`, where `π*` means pullback along the bundle projection. The sign follows from the action of the actual rotation matrix on the covariant derivative of the fiber coordinate vector. The chartwise differential is `−π* e(F)`. On each bundle overlap the two coordinate expressions agree after transporting the connections to the overlap and rotating the fiber coordinates.

For a nowhere-zero smooth section, the fiber coordinates in the oriented orthonormal frames give a global one-form with exterior derivative `−e(F)`. On the punctured smooth total space, the tautological section of the pullback bundle sends `(x, v)` to `v`. Its angular form has exterior derivative `−p*e(F)`, where `p` is the bundle projection. The phase curve on a fixed metric unit circle pulls the form back to a constant positive density of `1/(2π)`. Its integral over `[a,b]` is `(b − a)/(2π)`.

For slope `s` the positive-ray mass of `x g(x) g(sx)` is `1/(1+s²)`, where `g` is the repository’s Gaussian. The rational semicircle and its antipodal copy give a positively oriented circuit in each orthonormal fiber chart. The global angular integral along the two arcs is `4 J/(2π)`, where `J = ∫₋₁¹ (1+s²)⁻¹ ds`. Each Gaussian ray section has Lebesgue integral `(1+s²)⁻¹`. The remaining normalization step is to prove `4 J = 2π` by Gaussian wedge symmetry and change of variables. The radial cutoff relative form remains open.

[D02 requirements](../../../math/d02-chern-weil.md) · [Dependencies](ref.toml) · [Checking](../../USAGE.md)
