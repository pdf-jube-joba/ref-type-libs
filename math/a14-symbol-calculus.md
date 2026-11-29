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

The resulting list acts exactly as the composition on smooth functions and on complex A08 compact tests. A13 certifies its symbol and identifies its quantization with the differential test output. The composed symbol has order at most the sum of the input orders. This finite case is exact. General asymptotic composition and adjoints, changes of coordinates and bundle frames, and manifold symbol gluing remain open in A14.
