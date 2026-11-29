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
| PartialBoundaryGluing.Between.With.Along.Compact.Smooth | The signed collar charts and the two off-seam atlases form an atlas on the compact pushout. Both transition directions on each overlap are smooth. The retained faces give a smooth marking of the entire boundary. |
| Representatives.From, DegreeZero | The G05 embedding yields a representative in the set for a fixed degree by transporting the maximal atlas to the image subtype. The resulting manifold is diffeomorphic to the source. The point is an explicit degree-zero representative. |
| CobordismModels.From, Unoriented.Transport | The G05 neat embedding yields a Euclidean cobordism model and a diffeomorphism. The induced boundary diffeomorphism transports the two marked faces. |
| Unoriented.Relation, Unoriented.Relation.Quotient | The direct relation is reflexive by the cylinder, symmetric by reversal, and transitive by smooth partial gluing. The quotient identifies two representatives exactly when they are bordant. Diffeomorphic representatives determine the same class. |
| ClosedSum.Between.Compact.Atlas | Transporting charts to the two open summands gives a closed smooth manifold on the compact topological coproduct. G05 presents it in Euclidean space. |
| BordismSum.Between.With, Unoriented.Relation.Sum | The disjoint union of two compact marked cobordisms carries the sum atlas and the paired incoming and outgoing markings. It gives a direct bordism between Euclidean presentations of the two boundary sums. |
| Unoriented.Relation.Quotient.Addition | Disjoint union induces a binary operation in each degree. Its value on classes is the class of any Euclidean presentation of the smooth sum. Addition is associative and commutative, with the empty class as a two-sided unit. Marking both ends of the cylinder incoming proves that every class is its own additive inverse. |
| ClosedProduct.Between | The product of closed compact manifolds is closed and has a Euclidean presentation in the sum degree. |
| BoundaryProduct.Between.With.Using | A marked bordism times a closed manifold has boundary smoothly identified with the old boundary times the closed factor. The identification transports both markings. |
| UnorientedProduct.Quotient | Cartesian product preserves direct bordism in each variable and descends in the sum degree. A Euclidean presentation of the smooth product computes its class. |
| ProductUnit, ProductDistributivity | The point class is a two-sided product unit, with degree transport for the right-unit law. Cartesian product distributes over addition in both variables. The laws use smooth identifications of the geometric representatives. |
| ProductAssociativity, ProductCommutativity | Smooth reassociation and factor exchange give the class laws after transport along the corresponding equalities of degrees. |
| UnorientedGraded | Homogeneous classes have an additive commutative group in every degree and a unital, distributive product with explicit graded associativity and commutativity. Degree transport composes, is independent of the equality proof, and preserves zero, addition, and multiplication. Degree zero is a commutative ring. |
| UnorientedDirectSum | Finite lists of homogeneous classes modulo coefficient equality are in bijection with the families that vanish from some degree onward. Addition is pointwise. Convolution sums the transported products of pairs of terms that contribute to each degree. The point is the unit of the resulting commutative ring. |
| Oriented.Fixed, Oriented.On.Rays, Oriented.Between.Along.Rays | A closed Euclidean representative carries a nowhere-vanishing smooth top form. Positive pointwise rescaling defines its orientation class. Form reversal and smooth diffeomorphism pullback descend to these classes. |
| OrientedBoundary.On.With, OrientedBoundary.On.Rays.Boundary | Outward-first contraction induces a continuous field of boundary orientation rays. The construction is independent of the inward normal used to compute it, descends under positive rescaling of the ambient form, and reverses every boundary ray when the ambient volume is reversed. |
| OrientedBoundary.On.With.Between.Compact, OrientedBoundary.CylinderProduct | A compact marked cobordism with an ambient orientation class has a canonical induced boundary orientation. The model product form `dt ∧ ω` contracts to `−ω` at the incoming end and to `ω` at the outgoing end. |
| AmbientTangent | The tangent space of an adapted region is linearly isomorphic to the ordinary tangent space of its ambient manifold. The adapted chart derivative is independent of the selected patch. |
| Cylinder.Over.Oriented, Cylinder.Over.Ends.AtEnd.Smooth.MarkingDerivative | The normalized cylinder carries a nowhere-zero pointwise product top-form field. Pullback through the actual smooth end markings gives the negative incoming and positive outgoing orientation rays. The field and end rays respect positive rescaling of the base form. |
| Oriented.Fixed.Relation | The direct relation uses a compact Euclidean marked cobordism with signed endpoint orientation laws. Reversing the ambient orientation and swapping the markings proves symmetry. Positive rescaling at either endpoint preserves the relation. |
| Framed.Fixed | A closed Euclidean representative carries a smooth frame-bundle section of the tangent bundle plus a trivial summand. |

The closed representative type stores an ambient dimension, a subset, a maximal atlas on its subtype, and compactness. Cobordism models carry an atlas with boundary and a cover by half-space charts at boundary points. Each marked cobordism model admits a neat presentation.

The cylinder field still needs continuity in the normalized charts and orientation transport to a compact Euclidean presentation to give reflexivity of the direct oriented relation. Oriented gluing and the quotient, and stable tangent and normal comparison for framed boundaries remain open.

[Source](src/root.ref) · [Dependencies](ref.toml) · [Checking](../../USAGE.md) · [T01 plan](../../../math/t01-geometric-bordism.md)
