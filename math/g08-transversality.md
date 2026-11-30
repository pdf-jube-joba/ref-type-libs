# G08 Smooth approximation and relative transversality

## Requirements

- Primary implementation: `transversality`.
- Smoothly approximate continuous maps on compact domains; prove relative versions fixing neighborhoods of closed sets where maps are already smooth.
- Use parameterized Sard and local perturbations to prove approximation by transverse maps and relative transversality of homotopies.
- Compare tangent/normal bundles of transverse preimages with pullback bundles; expose boundary-preimage and orientation compatibility.

## Dependencies

- [G06 Tubular neighborhoods and collapse maps](g06-tubular-neighborhoods.md)
- [G07 Sard's theorem](g07-sard.md)

## Supported target-chart replacement

`transversality.ChartReplacement` starts with a continuous map into a
manifold with corners. On an open source patch whose original image
lies in one target chart, it takes a smooth map into the chart model.
The model map agrees with the original coordinates off a closed support
contained in the patch. Decoding the model map and extending by the
original map gives a continuous replacement. It fixes every protected
region disjoint from the support, is smooth on the patch, and preserves
local smoothness at every point where the original map was smooth.

For a prescribed open neighborhood of the original graph, `Window.radius`
provides a uniform positive radius when the support is compact in the
patch. Coordinate changes within that radius on the support keep the
replacement graph in the window. The estimate applies within the chart
model, including constrained coordinates at a corner.

`Window.Approximate.exists` constructs the candidate when the source
patch is compact and the target chart is unconstrained. The original coordinates must be smooth on an open
neighborhood of a closed protected set in the patch. That set contains
the part of the patch outside the allowed support.

The construction takes the minimum of the graph-window radius and a
uniform radius for staying inside the chart image. It applies the
existing relative Euclidean approximation at that tolerance and
corestricts the resulting smooth map to the chart model. The replacement
agrees with the original on an open neighborhood of the protected set
in the patch and off the allowed support in the ambient source. Its
full graph belongs to the prescribed window.

`Window.Approximate.existsSmooth` also supplies local smoothness on the
first patch and preserves smoothness wherever the input map is smooth.
`Window.Approximate.Then.Approximate.exists` takes that first result and
constructs the second approximation from its actual map. The second
patch must lie in its chosen target chart for the first map and satisfy
the compactness and relative approximation conditions there.

The final graph lies in the same window. The final map agrees with the
original outside the union of the supports and on the intersection of
the two protected neighborhoods viewed as open sets in the source. It
is smooth on both patches and wherever the first map was smooth.

`ChartReplacement.Between.Sequence.exists` constructs the result for a
finite list of compatible compact patches in one graph window. Each
patch specifies its unconstrained target chart, its permitted closed
support, and a closed protected set containing the part of the patch
outside that support. The compatibility proof supplies chart containment
and smoothness of the incoming coordinates near the protected set. It
also supplies compatibility of the remaining list for each allowed
output of the current approximation. The existing compact chart
approximation constructs each output from these local conditions.

The empty list returns the initial map. For a nonempty list the final
map stays in the specified window and agrees with the initial map off
the union of the supports and on an open neighborhood of the
intersection of the protected sets. It is smooth on the union of the
patch domains and preserves every local smoothness witness of the
initial map.
