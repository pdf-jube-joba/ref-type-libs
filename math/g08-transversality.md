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
