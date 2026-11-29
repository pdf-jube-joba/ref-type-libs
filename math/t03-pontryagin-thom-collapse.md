# T03 Pontryagin–Thom collapse maps

## Requirements

- Primary implementation: `pontryagin_thom_collapse`.
- Construct sphere-to-universal-Thom maps from closed-manifold normal classifying maps and tubular neighborhoods.
- Prove embedding/tubular/classifying-map choice independence and homotopies induced by cobordisms.
- Expose sum/product-compatible homomorphisms for unoriented, oriented, and framed cases.

## Dependencies

- [T01 Geometric cobordism groups and products](t01-geometric-bordism.md)
- [T02 Stable homotopy classes and Thom spectra](t02-stable-thom.md)
- [G06 Tubular neighborhoods and collapse maps](g06-tubular-neighborhoods.md)

## Finite unoriented representative

For a compact smooth manifold without boundary and a chosen embedding in
`ℝ^(n+k)`, [Classifier](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Classifier.ref)
gives a continuous map to `Gr_k(ℝ^(n+k))`. In each local orthonormal normal
frame with decoder `Q`, the classifier is the orthogonal projector
`QQᵀ`. Its fixed vectors are exactly the vectors orthogonal to the
embedded tangent space. Uniqueness of the orthogonal projector gives
equality on frame overlaps.

[Pullback](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Pullback.ref)
identifies the G06 unit normal disk bundle with the T02 `FiniteThom`
pullback by keeping the base point and ambient vector. The identification
preserves the squared norm and identifies the sphere boundaries. The
induced Thom map sends the class of a normal disk vector to the class of
that same vector in the pullback. [Chosen](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Chosen.ref)
composes the supplied straight G06 tubular collapse, this induced map,
and `FiniteThom.ToUniversal.map`. It also proves that the tubular disk
image lies strictly inside a larger round disk. Rescaling that disk to
the unit disk and collapsing its boundary via T02 `Sphere.Disk` gives a
pointed map `S^(n+k) → Th(γ_k → Gr_k(ℝ^(n+k)))` and its finite pointed
homotopy class. [Of.choices](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of.ref)
supplies the tubular and enclosing disks by compactness.

[Examples.Point](../libs/topology/pontryagin_thom_collapse/src/Examples/Point.ref)
uses the G05 embedding of a point at the origin of a line. The sphere
representative sends the class of the disk centre to the class of the
zero normal vector over the classified line, which is distinct from the
Thom basepoint.

## Remaining proofs

- For a fixed embedding, transport the G06 tubular and radius comparisons
  through the normal disk identification and `ToUniversal.map`. Choose
  a common enclosing disk for their support, descend the resulting
  cylinder maps to pointed homotopies, and compare different enclosing
  radii by rescaling. For alternate normal classifying data, construct
  the finite-stage homotopy after a common ambient enlargement and
  verify that its pullback disk and sphere identifications restrict to
  the two chosen identifications. Frame independence of the orthogonal
  projector is the pointwise equality proved by the classifier.
- To compare different embeddings of the same manifold, place them in a
  common stabilized ambient space, compare the normal classifiers and
  tubular collapses along an embedding family, and identify the stabilized
  endpoints with the T02 suspension and ambient stabilization maps.
- For bordism descent, use a neat embedding of the compact bordism with
  its two collared ends. Identify the G06 boundary normal disks and
  classifying maps with those of the endpoint embeddings, then construct
  the compactly supported collapse over the height parameter and descend
  it to a pointed homotopy with the required stabilized endpoints.
- Construct the oriented lift and the framed comparison and prove the
  disjoint-union and product formulas on finite representatives. Use
  the stable group and direct-sum operations and the T01 bordism
  operations to obtain the three sum- and product-compatible
  homomorphisms.
