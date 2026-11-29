# geometric_bordism

| Entry | Result |
| --- | --- |
| Closed.On | A compact smooth manifold has a G05 Euclidean representative. |
| Closed.Between, Closed.Same, Closed.Triple | Diffeomorphism of the underlying manifolds is reflexive, symmetric, and transitive across representatives. |
| CompactBoundary.On.With | G05 produces a collar-compatible neat presentation and an ordinary Euclidean presentation of the boundary. |
| Unoriented.In.With.Between.Compact | A marking identifies the incoming and outgoing manifolds with disjoint open regions covering the entire boundary. A marking gives a neatly embedded witness, and interchanging the regions gives a witness in reverse. |
| BoundaryGluing.Between.With.Along.Compact | G04 glues two compact manifolds along a diffeomorphism of their entire boundaries. The closed quotient has a G05 Euclidean representative. |
| Cylinder.Over.Ends | Both clopen ends of the normalized cylinder are diffeomorphic to the closed base. Their marking gives a neat reflexivity witness. |
| PartialBoundaryGluing.Between.With.Along.Compact | Gluing the two marked faces along their common parameter manifold gives a compact Hausdorff, second-countable pushout. The untouched incoming and outgoing faces remain disjoint. |
| PartialBoundaryGluing.Between.With.Along.Compact.Regions, PartialBoundaryGluing.Between.With.Along.Compact.Neighborhood | The two open regions away from the seam inherit smooth atlases from the original pieces. Together with the open neighborhood formed by the selected collars, they cover the pushout. |
| Representatives.From, DegreeZero | The G05 embedding yields a representative in the set for a fixed degree by transporting the maximal atlas to the image subtype. The resulting manifold is diffeomorphic to the source. The point is an explicit degree-zero representative. |
| CobordismModels.From, Unoriented.Transport | The G05 neat embedding yields a Euclidean cobordism model and a diffeomorphism. The induced boundary diffeomorphism transports the two marked faces. |
| Unoriented.Relation | The direct relation on fixed-degree representatives is reflexive by the transported cylinder and symmetric by reversing the marking. |
| ClosedSum.Between.Compact.Atlas | Transporting charts to the two open summands gives a closed smooth manifold on the compact topological coproduct. G05 presents it in Euclidean space. |
| ClosedProduct.Between | The product of closed compact manifolds is closed and has a Euclidean presentation in the sum degree. |
| Oriented.Fixed, Oriented.Between.Along | A closed Euclidean representative carries a nowhere-vanishing smooth top form. Pullback along a diffeomorphism preserves nonvanishing and commutes with orientation reversal. |
| Framed.Fixed | A closed Euclidean representative carries a smooth frame-bundle section of the tangent bundle plus a trivial summand. |

The closed representative type stores an ambient dimension, a subset, a maximal atlas on its subtype, and compactness. Cobordism models carry an atlas with boundary and a cover by half-space charts at boundary points. Each marked cobordism model admits a neat presentation.

Transitivity requires a smooth atlas across the partial seam, compatible with the two existing atlases and preserving the remaining markings. The bordism quotient, induced boundary orientations and framings, and descent of the operations remain open.

[Source](src/root.ref) · [Dependencies](ref.toml) · [Checking](../../USAGE.md) · [T01 plan](../../../math/t01-geometric-bordism.md)
