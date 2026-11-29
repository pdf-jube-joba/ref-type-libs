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

[Geometric bordism](../libs/geometry/geometric_bordism/README.md) constructs a set of closed Euclidean representatives in each degree. Any compact smooth manifold is diffeomorphic to a representative, and degree zero has an explicit point. The library constructs disjoint sums and products for supplied closed manifolds. The fixed-degree oriented and framed representative types carry top forms and stable tangent framings. Pullback along a diffeomorphism preserves nonvanishing and commutes with orientation reversal.

The two cylinder ends are smoothly identified with the base. The neat embedding transports the cylinder and its markings to a Euclidean image and proves reflexivity of the fixed-degree unoriented relation. Reversing the marking proves symmetry. Partial gluing has a compact Hausdorff, second-countable pushout that keeps the two unglued faces disjoint. The two open regions away from the seam inherit smooth structures. These regions and the open neighborhood formed by the selected collars cover the pushout.

A smooth atlas across the seam and the induced identifications of the remaining boundary are needed for transitivity and the bordism quotient. Induced boundary orientations and framings, the stable tangent and normal comparison, and the operations on bordism classes remain open.
