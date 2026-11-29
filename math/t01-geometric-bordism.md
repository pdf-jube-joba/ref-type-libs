# T01 Geometric cobordism groups and products

## Requirements

- Primary implementation: `geometric_bordism`.
- Use Euclidean presentations of compact manifolds to construct sets of unoriented, oriented, and framed cobordism classes.
- Prove equivalence relations using collars/gluing; construct disjoint sums, orientation reversal, products, and dimension gradings.
- Compare stable tangent/normal structures on boundaries; expose graded groups/rings independent of representatives and embeddings.

## Dependencies

- [G05 Embeddings of compact manifolds](../libs/geometry/compact_embeddings/README.md)
- [Smooth bundles, frame bundles, and associated bundles](../libs/geometry/smooth_bundles/README.md)

## Implementation status

[Geometric bordism](../libs/geometry/geometric_bordism/README.md) constructs sets of closed Euclidean representatives in each degree, including the point in degree zero. Compact manifolds and their marked cobordisms have diffeomorphic Euclidean presentations.

The direct unoriented relation is reflexive by the marked cylinder, symmetric by reversal, and transitive by smooth partial gluing. The signed collar chart has explicit smooth transitions to and from each off-seam atlas. The retained faces are smoothly identified with the two regions covering the glued boundary. The fixed-degree quotient identifies exactly the bordant representatives, and diffeomorphic presentations of a manifold determine the same class.

The disjoint sum of marked compact cobordisms proves compatibility of disjoint union with the direct relation. This gives associative and commutative addition on the fixed-degree unoriented quotient with the empty class as a two-sided unit. Marking both cylinder ends incoming gives the self-inverse law.

The boundary identification for a marked bordism times a closed factor proves product compatibility in each variable, so Cartesian product descends to classes in the sum degree. The point class is a two-sided unit after the required degree transport, and product distributes over addition in both variables. Smooth reassociation and factor exchange give the product laws under the corresponding degree transports. The graded-family API packages the additive groups, product laws, and their compatibility with degree transport. Degree zero is a commutative ring. The direct-sum ring is the quotient of finite lists of homogeneous terms by coefficient equality. Its elements correspond bijectively to eventually zero coefficient families. Pointwise addition and finite convolution give a commutative ring with the point class as unit.

The oriented representatives carry nowhere-vanishing smooth top forms. Their positive-rescaling classes admit reversal and smooth diffeomorphism pullback. For compact marked cobordisms, outward-first contraction gives a continuous boundary orientation and descends from ambient continuous volume fields to their positive-rescaling classes. Changing the inward normal preserves each boundary ray, and reversing the ambient volume reverses the induced rays. The product form `dt ∧ ω` has the incoming-negative and outgoing-positive contractions in the model coordinates.

The oriented cylinder still needs a global product orientation and transport of the model signs through the smooth end identifications. The direct oriented relation, oriented gluing, the quotient, and its operations remain open. The framed representatives carry stable tangent framings. Induced framed boundary structures, stable tangent and normal comparison, and the framed relation and quotient remain open.
