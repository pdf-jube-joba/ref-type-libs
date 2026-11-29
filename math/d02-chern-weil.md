# D02 Curvature and Chern–Weil classes

## Requirements

- Primary implementation: [`chern_weil`](../libs/geometry/chern_weil/README.md).
- Construct curvature, the Bianchi identity, and closed forms obtained by evaluating conjugation-invariant polynomials.
- Construct transgression forms between connections; prove connection independence and naturality of de Rham classes.
- Construct normalized Chern, Pontryagin, and Euler forms; expose direct-sum and product formulas.

## Progress

- The global primitives for the differences of `tr(F)` and `tr(F) ∧ tr(F)` give connection independence of their de Rham classes and commute with smooth pullback.
- The explicit global primitive for differences of `tr(F ∧ F)` commutes with smooth pullback, and its differential proves connection independence of the degree-four class.
- The unnormalized second Chern polynomial `e₂(F)` is closed. Its form, transgression, and de Rham class commute with pullback, and its class is connection independent. The Whitney formula holds for block-diagonal connections on a common coordinate domain.
- Global direct-sum gluing, the complex normalization, other invariant polynomials, and characteristic-class product formulas remain open.

## Dependencies

- [Connections and covariant derivatives](../libs/geometry/bundle_connections/README.md)
- [L04 Symmetric polynomials and characteristic series](l04-symmetric-series.md)
