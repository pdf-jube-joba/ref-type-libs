# D02 Curvature and Chern–Weil classes

## Requirements

- Primary implementation: [`chern_weil`](../libs/geometry/chern_weil/README.md).
- Construct curvature, the Bianchi identity, and closed forms obtained by evaluating conjugation-invariant polynomials.
- Construct transgression forms between connections; prove connection independence and naturality of de Rham classes.
- Construct normalized Chern, Pontryagin, and Euler forms; expose direct-sum and product formulas.

## Progress

- The global primitives for the differences of `tr(F)` and `tr(F) ∧ tr(F)` give connection independence of their de Rham classes and commute with smooth pullback.
- The local Bianchi formula gives `d tr(B ∧ F) = tr((D_A B) ∧ F)`. Transgression for `tr(F ∧ F)` still needs the endpoint curvature comparison, cubic correction, and global gluing.
- General invariant polynomials, characteristic-class normalizations, and direct-sum and product formulas remain open.

## Dependencies

- [Connections and covariant derivatives](../libs/geometry/bundle_connections/README.md)
- [L04 Symmetric polynomials and characteristic series](l04-symmetric-series.md)
