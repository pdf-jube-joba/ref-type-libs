# geometric_bordism

| Entry | Result |
| --- | --- |
| Closed.On | A compact smooth manifold has a G05 Euclidean representative. |
| Closed.Between, Closed.Same, Closed.Triple | Diffeomorphism of the underlying manifolds is reflexive, symmetric, and transitive across representatives. |
| CompactBoundary.On.With | G05 produces a collar-compatible neat presentation and an ordinary Euclidean presentation of the boundary. |
| Unoriented.In.With.Between.Compact | A marking identifies the incoming and outgoing manifolds with disjoint open regions covering the entire boundary. A marking gives a neatly embedded witness, and interchanging the regions gives a witness in reverse. |
| BoundaryGluing.Between.With.Along.Compact | G04 glues two compact manifolds along a diffeomorphism of their entire boundaries. The closed quotient has a G05 Euclidean representative. |
| Cylinder.Over | The normalized compact cylinder has a neat presentation. Its boundary consists of the two end slices, which are disjoint and both open and closed in the boundary. |
| ClosedSum.Between.Compact.Atlas | Transporting charts to the two open summands gives a closed smooth manifold on the compact topological coproduct. G05 presents it in Euclidean space. |
| ClosedProduct.Between | The product of closed compact manifolds is closed and has a Euclidean presentation in the sum degree. |
| Oriented.On | A nowhere-vanishing smooth top form records an orientation. Negating the form reverses the orientation of a Euclidean representative. |
| Framed.On.With | A smooth section of the frame bundle of the tangent bundle plus a trivial summand supplies a stable tangent framing of a Euclidean representative. |

The manifold models are supplied to modules. Each representative or witness type packages Euclidean data for the supplied model. Constructing a single set of representatives that ranges over all compact manifolds in a degree still requires transporting the smooth structures onto their Euclidean images.

The cylinder construction supplies the two regions needed for a reflexivity witness. Smooth endpoint identifications, gluing along selected boundary components with the other components retained, and the resulting bordism quotient remain open. Addition and multiplication on classes require compatibility of the constructions with bordism. Oriented and framed bordism additionally require the induced boundary structures, comparison of stable tangent and normal framings, and representative independence for those structures.

[Source](src/root.ref) · [Dependencies](ref.toml) · [Checking](../../USAGE.md) · [T01 plan](../../../math/t01-geometric-bordism.md)
