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

[Geometric bordism](../libs/geometry/geometric_bordism/README.md) supplies Euclidean presentations for compact manifolds and their boundaries, marked unoriented witnesses and their reversal, and full-boundary gluing. Closed representatives have disjoint sums and products, orientation reversal, and stable tangent framing data. The cylinder has a neat presentation and the boundary is partitioned into two open ends.

To construct the bordism equivalence relation, identify the cylinder ends smoothly and glue along selected boundary components while preserving the other marked components. Transport the smooth structures to Euclidean images to form a set of representatives in each degree. Establish induced boundary orientations and stable framings, then prove that the operations descend to the resulting quotient sets.
