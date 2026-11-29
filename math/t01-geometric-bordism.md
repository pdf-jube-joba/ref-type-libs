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

[Geometric bordism](../libs/geometry/geometric_bordism/README.md) constructs a set of closed Euclidean representatives in each degree, with a diffeomorphism from any compact smooth manifold to a representative and an explicit point in degree zero. Closed representatives support disjoint sums and products. The fixed-degree oriented and framed representative types carry top forms and stable tangent framings. Orientation pullback along a diffeomorphism preserves nonvanishing and commutes with reversal.

The two cylinder ends are smoothly identified with the base, giving a neat marked reflexivity witness. The direct unoriented witness relation on compact Euclidean models is symmetric. Partial gluing has a compact Hausdorff, second-countable topological pushout that keeps the two unglued faces disjoint.

Transport the marked cylinder into the fixed-degree witness type and construct the smooth partial gluing atlas and its remaining boundary identifications. These steps are needed for the equivalence relation and its quotient. Induced boundary orientations and framings, the stable tangent and normal comparison, and the operations on bordism classes remain open.
