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
- Comparison with topological Euler and integral Pontryagin classes, complex normalization, general invariant polynomials, and other product formulas remain open.

## Dependencies

- [Connections and covariant derivatives](../libs/geometry/bundle_connections/README.md)
- [L04 Symmetric polynomials and characteristic series](l04-symmetric-series.md)
