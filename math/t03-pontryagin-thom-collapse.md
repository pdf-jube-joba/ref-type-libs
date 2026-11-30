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

## Choice independence for a fixed embedding

Any two enclosing radii for the same tubular collapse give based-homotopic
maps. Each enclosing disk of radius `r` is parametrized by `v ↦ rv` on
the unit disk, so the source at every time is the same T02 `Sphere.Disk`.
The linear interpolation of the radii stays at least as large as the
smaller radius and keeps the tube image strictly inside the enclosing
disk. The disk cylinder therefore maps its entire side to the Thom
basepoint. Descent through the product quotient proves joint continuity,
fixes the adjoined basepoint, and recovers both given maps on quotient
representatives. [CompareEnclosures](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Chosen/CompareEnclosures.ref) and [SphereFamily.Descend](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/SphereFamily/Descend.ref)

For any two choices of straight tubular disk neighborhood and enclosing
disk, the two finite pointed homotopy classes are equal. The G06 convex
comparison for the straight lift supplies a homotopy of the ambient
collapses with common compact support. Postcomposing with the normal disk
identification and `ToUniversal.map` gives a homotopy into the same
universal Thom space. A single larger radius encloses the support and
both original disks. The sphere homotopy at that radius is concatenated
with the two enclosing-radius homotopies to recover the original
pointed maps. [CompareTubes](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/CompareTubes.ref)

Any classifier into the original Grassmannian whose projectors fix
exactly the embedded normal planes equals the orthogonal normal
classifier as a function. [Classifier.sameNormalPlanes](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Classifier.ref)

## Standard stabilization of the normal Thom maps

Adjoining a zero coordinate to the embedding gives the normal projector
`P ⊕ 1`. Reindexing the ambient dimension and rank identifies the
T02 rank-step classifier with the classifier of the G06 stabilized
embedding. The same reindexing gives homeomorphisms of the universal
disk and sphere pairs and their pointed Thom quotients.
[Stabilization](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization.ref)
and [RankCoordinates.Disks](../libs/topology/pontryagin_thom_collapse/src/RankCoordinates/Disks.ref)

On the suspension of the original normal Thom space, the rank-step
map agrees with the map formed from the stabilized normal disk
coordinates. At interval height `h`, the vector is the old normal
vector scaled by `√(1−h²)` with `h` appended. The cylinder ends and
the original sphere boundary map to the higher sphere boundary. The
descended map is continuous and preserves the Thom basepoint.
[RankDisk](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/RankDisk.ref)
and [ThomComparison](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/RankDisk/ThomComparison.ref)

## Product and round ambient collapses

For the embedding with one appended zero coordinate, G06 compares the
product of the original tubular collapse and the line collapse with the
round tubular collapse by a homotopy of compact support. T03
postcomposes this comparison with the higher normal Thom map into the
universal Thom space. A common round enclosing disk covers the support
strictly and can contain the chosen round enclosure. Rescaling to the
unit disk makes the whole disk-cylinder side map to the basepoint at
every time. The homotopy descends through T02 `Sphere.Disk`, fixes the
adjoined basepoint, and has the product and round collapses at its
endpoints on disk classes. Enclosing-radius independence recovers the
original round representative.
[AmbientComparison](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/AmbientComparison.ref)
and [InBall](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/AmbientComparison/InBall.ref)

## Source coordinates and the normal disk comparison

[SourceCoordinates](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/SourceCoordinates.ref)
moves the leading T02 coordinate to the appended G06 line and preserves
squared norm. The map and its inverse preserve the disk boundaries, so
they give a pointed homeomorphism on the disk quotients.
[Product](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/SourceCoordinates/Enclosures/Product.ref)
identifies the appended round unit disk with the old unit disk times the
interval using T02's radial box construction. For a cylinder point of
height `h` and old vector `v`, its round representative is the radial
multiple of the appended vector `(v, h)`. The boundary corresponds to
the cylinder side and ends. On quotient classes the map back to the
T02 suspension sends this round representative to the suspension class
of `(h, [v])`, where the interval parameter is recovered from `h`.

[CapTrack](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/RankDisk/CapTrack.ref)
interpolates on the old normal disk cylinder. At time `t` it applies
G06's round cap to `(√(1−t h²)v, h)`. On the cylinder side the squared
norm before capping is at least one, and the same holds at both ends
because `h² = 1`. The cap therefore sends the entire boundary to the
higher sphere boundary at every time. The first endpoint is the cap of
`(v, h)`. At the last endpoint the cap fixes the rank-step vector
`(√(1−h²)v, h)`.
[Comparison](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/RankDisk/CapTrack/Comparison.ref)
concatenates this family with G06's radial-to-cap comparison after
collapsing the higher boundary.
[Quotient](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/RankDisk/CapTrack/Comparison/Quotient.ref)
descends the family from the cylinder to its pointed quotient and
identifies its final map after passage to the universal Thom space with
the reindexed T02 rank step on the suspended old normal Thom space.

## One-coordinate ambient stabilization

[NormalMap](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Chosen/InBall/NormalMap.ref)
lifts the chosen old sphere collapse to the normal Thom space. Its
ambient collapse is the basepoint on and outside the enclosing sphere.
Postcomposition to the universal Thom space recovers the chosen T03
sphere map.

[BoxEndpoint](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/AmbientComparison/BoxEndpoint.ref)
uses G06's product formula on the old enclosing disk times the unit line
interval. The product is the basepoint if the horizontal coordinate is
on or outside the old enclosure, or if the line coordinate has squared
value at least one. On the reidentified source cylinder the product
equals the suspended old normal collapse followed by the radial normal
Thom map, on disk classes and at the basepoint.
[Suspended](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/AmbientComparison/BoxEndpoint/Suspended.ref)

On the cylinder boundary the radial coefficient of the source
homeomorphism is at least one half. Choose a common round enclosing
radius at least twice the old enclosing radius and twice the line
radius. Linear interpolation of the physical evaluation positions
keeps the disk-cylinder side outside the old tube and the ends in the
collapsed part of the line. It gives a based homotopy from the common
round evaluation to the product evaluation with their stated endpoint
values.
[Round comparison](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/AmbientComparison/BoxEndpoint/Round/Comparison.ref)

Concatenating the G06 ambient comparison, this enclosure homotopy,
and the normal radial-to-rank homotopy compares the chosen padded
collapse map to the reindexed T02 rank step of the suspended chosen
old collapse. The source identification moves the suspension
coordinate to the appended G06 line. The endpoint law uses the
suspension of the original universal sphere map.
[RankEndpoint](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/AmbientComparison/BoxEndpoint/Suspended/RankEndpoint.ref)
and [BoxEndpoint.oneCoordinate](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Stabilization/AmbientComparison/BoxEndpoint.ref)

## Common ambient embedding family

For two embeddings of the same compact smooth manifold,
[CommonEmbedding](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding.ref)
uses the orthogonally reindexed sum of their ambient spaces.
[Between](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between.ref)
constructs `((1−t)e₀, t e₁)`. The first coordinate recovers `e₀`
at zero, and the rescaled second coordinate recovers `e₁` for
nonzero `t`. These recoveries give injectivity and injectivity of the
differential. Compactness then gives a smooth embedding at every
parameter. The endpoints have, respectively, a trailing zero block
and a leading zero block before the common dimension reindexing.
The level-preserving graph on `[0,1] × M` is a closed embedding.
[Graph](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Graph.ref)

[Collared](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared.ref)
reparametrizes the family by a smooth step constant on each exterior
collar. The spatial differential of the joint chart map agrees with
the differential of the fixed-time embedding. Gram–Schmidt then gives
smooth local orthogonal projectors of rank equal to the common
codimension. Their fixed vectors are exactly the spatial normals,
so the projectors agree on chart overlaps.
[FixedTime](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/InChart/FixedTime.ref)
and [Overlap](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/Overlap.ref)

[Classifier](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/Classifier.ref)
identifies each spatial normal plane in the finite real Grassmannian
in split ambient coordinates. The chart formulas give continuous matrix
entries over `ℝ × M`. The atlas cover then gives a continuous
classifier and the corresponding T02 pullback disk and sphere over the
entire collared family.
[Glued](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/Classifier/Glued.ref)

## Vertical lift along the collared graph

[LevelGraph](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/InChart/LevelGraph.ref)
pairs the time coordinate with the collared embedding in each product
chart. Its differential has time component equal to the input time
component and spatial component equal to the differential of the
collared embedding. A unit time tangent gives `(1, ∂ₜF)` and a purely
spatial tangent gives `(0, DₓF(v))`. The fixed-time immersion proves
injectivity of the full chart differential.
[At](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/InChart/LevelGraph/At.ref)

The spatial projection takes a graph normal to a spatial normal.
Its inverse is the smooth linear family
`w ↦ (−⟨w, ∂ₜF⟩, w)`. The vertical ambient action sends `(a,w)` to
`(0,w)`. Its quadratic form on graph normals is `‖w‖²`, which
can vanish only at zero. The time derivative vanishes on both
closed exterior collars, including their endpoints, by approaching
from the constant side. On those collars the inverse is the inclusion
`w ↦ (0,w)`.
[Lift](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/InChart/LevelGraph/Lift.ref)
and [Collar](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/InChart/LevelGraph/Collar.ref)

[GraphTube](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/GraphTube/On/Of.ref)
constructs the G06 lift for a smooth Euclidean embedding whose
differential admits a unit time component at each point. Its action
preserves the time coordinate of the tube endpoint. Over a compact
base subset, G06 gives a relative neighborhood and a compact
restricted disk. The tube lemma for scalar multiplication gives
a positive radius whose entire scaled disk fits inside that
neighborhood. This applies once the smooth collared graph embedding
and the tangent comparison with its checked chart models are supplied.
[Placement](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/GraphTube/On/Of/Along/Inside/Placement.ref)
proves that the scaled disk is homeomorphic to its closed image and
retains the time coordinate of the zero section.
[Along](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/GraphTube/On/Of/Along.ref)

## Global collared collapse

[TrackAtlas](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/TrackAtlas.ref)
builds the ordinary smooth product atlas on `ℝ × M`. Its local
coordinates are the time coordinate and a chart of `M`. The changes
of chart keep time fixed and use the spatial change of chart. The
level-preserving graph map is assembled from the product-chart plots.
Its inverse on the image uses the inverse of the compact interpolation
graph at the reparametrized time and retains the original time.
[Embedding](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/Embedding.ref)

[TangentAt](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/TangentAt.ref)
identifies the intrinsic graph differential in the product and standard
ambient charts with the checked local graph derivative under the
orthogonal ambient reindexing. This gives the unit time tangent
everywhere and the pure time tangent on both closed exterior collars.
[CylinderTube](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube.ref)
applies G06 to the compact subset `[0,1] × M` and obtains one
positive time-preserving tube radius over that whole cylinder.

[Collapse](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Using/Collapse.ref)
uses the relative tube inverse and rescales its normal vector.
The inverse preserves time on the closed strip. Its unit disk
preimage is exactly the closed placement of the restricted disk.
The collapse sends a placed disk point to its Thom class and sends
the sphere and the exterior to the basepoint.
[Based](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Using/Collapse/Based.ref)
encloses the whole support in one round spatial disk and descends
the disk family to a based homotopy between its time-zero and
time-one sphere maps into the graph-normal Thom space.
[Universal](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Using/Collapse/Universal.ref)
includes the restricted disk into the full graph normal disk and
postcomposes with the existing T02 universal Thom map. The projected
family and its two endpoints are based in the finite graph ambient
stage. Both the tube and enclosure are obtained by existence proofs.

## Closed-collar endpoints

The intrinsic differential of the common spatial slice is the raw
slice differential followed by the orthogonal dimension reindexing.
At either closed collar, a graph normal has zero time component and
its tail is normal to the spatial slice. The vertical lift is the
inverse of the tail map there and preserves the inner product.
[CylinderTube.Collar](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Collar.ref)

The lift identifies the spatial unit disk with the graph-normal disk
over the given time by a homeomorphism that preserves the sphere.
Its placement at the graph width is the straight spatial placement at
that width, with the time coordinate restored. The moving collapse
takes a placed spatial disk representative to the lifted Thom class.
It takes the fiber sphere and the exterior of that spatial disk image
to the basepoint.
[AtLevel](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Using/AtLevel.ref)

One positive width fits the graph tube and both straight slice tubes.
With that width and the common round enclosure, the based endpoint
agrees at every class with the straight spatial collapse followed by
the Thom map induced by the vertical inclusion. This equality also
holds after composition with the graph's finite universal Thom map.
[Align](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align.ref)
[Agrees](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Using/AtLevel/Agrees/With.ref)

The graph classifier at a collar sends `(a,w)` to
`(0,P(w))`, where `P` is the actual spatial normal projector. The
graph-stage universal map sends the lifted representative to the
class of that graph plane and the same lifted vector.
[Classifier](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Collar/Classifier.ref)
[Universal](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Using/Collapse/Universal.ref)

## Finite collar coordinate comparison

The isometry `(w,a) ↦ (a,w)` moves the time coordinate from
the trailing position of the T02 ambient step to the leading
position of the graph. This acts on the entire finite universal
Thom stage by conjugating the projector and applying the isometry to
the disk vector. The map preserves the fiber norm and sphere, so it
descends to a pointed map on the quotient.
[LastCoordinate](../libs/topology/pontryagin_thom_collapse/src/LastCoordinate.ref)
[OrthogonalThom](../libs/topology/pontryagin_thom_collapse/src/OrthogonalThom.ref)

After this permutation, the T02 ambient step has projector
`(a,w) ↦ (0,Pw)` and takes a disk vector `v` to `(0,v)`.
These are the actual graph projector and lifted normal vector at a
closed collar. The two descriptions agree on the finite Thom classes
of the lifted disks and on the basepoint, hence on the entire spatial
normal Thom space.
[LastCoordinate.Thom](../libs/topology/pontryagin_thom_collapse/src/LastCoordinate/Thom.ref)
[CoordinateOrder](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Using/AtLevel/Agrees/CoordinateOrder.ref)

The common spatial source sphere stays fixed during this target
coordinate change. At the matched width and enclosure, the
closed-collar graph family gives a based homotopy between the two
straight common-slice collapse maps followed by T02 ambient padding
and the target permutation.
[Align.Comparison](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison.ref)

## Block coordinates at the stabilized endpoints

The common left embedding has its extra zero block on the right.
The common right embedding is obtained from trailing zero padding
by exchanging the two blocks. The exchange is an explicit orthogonal
isomorphism and descends, together with the dimension reindexings, to
basepoint-preserving homeomorphisms of the round disk quotient models.
Their formulas use the same exchanged ambient vector on disk
representatives and preserve the collapsed sphere.
[BlockExchange](../libs/topology/pontryagin_thom_collapse/src/BlockExchange.ref)
[Sphere transport](../libs/topology/pontryagin_thom_collapse/src/CoordinateIsometry/Sphere.ref)
[StabilizedEnds](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/StabilizedEnds.ref)

The recursive embedding uses the actual G06 stabilization at each
successor rank. Its first ambient coordinates agree with the original
embedding and each appended coordinate is zero. After reindexing,
this is exactly trailing block padding. Applying that formula to both
ends identifies the actual common-slice embeddings with the iterated
embeddings at their ordered source-sphere identifications.
[Iterated](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Iterated.ref)
[Endpoint identifications](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/StabilizedEnds/Iteration.ref)

Conjugating the finite direct-sum projector by the exchange gives
the two projectors in opposite order. The finite Thom map also
transports the rank index by natural-number commutativity. On
representatives of the T02 one-coordinate rank step, the line
coordinate moves to the front of the disk vector and the full line
projector moves to the front of the old normal projector. These
formulas descend through the rank step and hold at its quotient
basepoint.
[Finite Thom exchange](../libs/topology/pontryagin_thom_collapse/src/BlockExchange/Thom.ref)
[RankLineExchange](../libs/topology/pontryagin_thom_collapse/src/RankLineExchange.ref)

## Orientation of the coordinate exchange

The normalized top form evaluates the actual exchange of ordered
coordinate blocks of sizes \(a\) and \(b\) as \((-1)^{ab}\). The proof
orders the coordinate basis through the two index injections and counts
the alternating swaps. Dimension reindexing preserves this top form.
The common right source sphere uses this exchange followed by
reindexing on disk representatives.
[BlockExchange.Orientation](../libs/topology/pontryagin_thom_collapse/src/BlockExchange/Orientation.ref)
[Common right source](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/StabilizedEnds/Orientation.ref)

For a manifold of dimension \(n\), old normal rank \(k\), and added
block size \(b\), the ambient and normal exchanges have exponents
\((n+k)b\) and \(kb\). Their determinant product is \((-1)^{nb}\).
The block sign for \(b+1\) factors as the sign for one line times the
sign for \(b\), with the old block fixed.
[BlockSigns](../libs/topology/pontryagin_thom_collapse/src/BlockSigns.ref)

For an actual oriented T02 rank-step disk, the reordered decoder
places the new line before the old normal coordinates after the
ambient exchange. The orientation value in that frame is the old
value times \((-1)^k\). Extending both frames by any finite number of
trailing lines preserves their transition sign and their orientation
values. The disk recursion applies the T02 oriented rank-step maps
to successive quotient representatives for any sequence of interval
parameters, with the same oriented bases as the frame recursion.
[RankLineExchange.Orientation](../libs/topology/pontryagin_thom_collapse/src/RankLineExchange/Orientation.ref)
[RankOrientationIteration](../libs/topology/pontryagin_thom_collapse/src/RankOrientationIteration.ref)

## Repeated rank steps on pointed maps

An orthogonal change of ambient coordinates extends across a trailing
line by the identity on that line. The finite unoriented and oriented
Thom maps commute with the actual T02 rank step after suspending the
original change. On disk representatives the two paths have the same
normal projector and vector. In the oriented case the two extended
decoders also give the same orientation coefficient. Thom and
suspension quotient induction gives equality of the pointed maps,
including the collapsed basepoint.
[Unoriented square](../libs/topology/pontryagin_thom_collapse/src/OrthogonalThom/RankStep/Square.ref)
[Oriented square](../libs/topology/pontryagin_thom_collapse/src/OrthogonalThom/RankStep/Oriented/Square.ref)

Postcomposition by the extended coordinate changes commutes with any
finite number of actual T02 sphere rank steps. The sphere comparison
uses the checked successor homeomorphism at every stage. The resulting
maps on pointed homotopy classes descend through the sequential stable
quotient and compute on the original sphere-map representatives.
[Iteration](../libs/topology/pontryagin_thom_collapse/src/OrthogonalThom/Iteration.ref)
[Oriented iteration](../libs/topology/pontryagin_thom_collapse/src/OrthogonalThom/Iteration/Oriented.ref)
[Stable comparison](../libs/topology/pontryagin_thom_collapse/src/SpectrumComparison.ref)

For the oriented one-line exchange the pointed map is the T02 oriented
rank step followed by this Thom coordinate change. Reading its disk
representative in the transported leading-line frame gives the
previously computed factor \((-1)^k\).
[Oriented rank-line exchange](../libs/topology/pontryagin_thom_collapse/src/RankLineExchange/Oriented.ref)

## Stable comparison of the collar endpoints

The iterated endpoint source spheres use the explicit inverse of the
right coordinate identification. The map from the left source sphere
to the right is the left identification followed by that inverse.
Pulling back both checked collar maps along these identifications
gives a pointed homotopy on the left source sphere. In the graph
target, the inverse of the leading-line permutation puts the zero
time coordinate last. The repeated T02 target comparison carries the
homotopy classes to this ordered tower. Reindexing ambient dimension and
rank then gives equal stable classes represented in a tower starting at
ambient dimension \(1+d_{\mathrm{left}}\) and normal rank \(k_0+d_1\),
where \(d_{\mathrm{left}}\) is the ambient dimension of the left
iterated embedding.
[Source comparison](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/StabilizedEnds/Iteration.ref)
[Stable rank reindexing](../libs/topology/pontryagin_thom_collapse/src/RankCoordinates/Stabilized.ref)
[Transported collar equality](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable.ref)

The physical stabilization ladder uses the trailing-line source
alignment and the T02 rank map with the actual ambient and rank
reindexings at each step. The one-coordinate collapse theorem and
choice independence give the same class in its sequential quotient for
any finite iteration and every choice of tube and enclosing ball.

A sign-positive common placement can be built by appending \(d_0\)
lines to the left embedding. Its ambient dimension is \(2d_0\), so the
right source sign, the normal block sign, and their product are all
\(+1\). This extra stabilization preserves the chosen collapse class in
the physical ladder.
[Physical collapse ladder](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Iterated/Collapse.ref)
[Even block placement](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/EvenBlock.ref)

## The chosen collapses in the common tower

For two embeddings related by an ambient isometry, the manifold
chain rule transports the tangent image. Orthogonality and uniqueness
of the normal projector then identify the actual normal classifiers.
The isometry carries the normalized disk and sphere pairs and
intertwines straight tube placement. At the same width and enclosing
radius the resulting square of pointed collapse maps commutes, using
the collapse law on the tube, its complement, and the collapsed sphere.
Shrinking both chosen tubes to the smaller width and comparing
enclosures gives equality of pointed homotopy classes for arbitrary
choices.
[Classifier transport](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Equivariance.ref)
[Pointed square](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Equivariance/AtWidth.ref)
[Arbitrary choices](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Equivariance/Choices.ref)

At each physical one-line step, precomposition by the inverse of the
trailing-line source identification turns the canonical T02 step into
the physical step after the explicit target reindexing. This equality
holds on pointed maps and on their starting-level stable classes.
The actual left and right endpoint isometries identify the iterated
chosen collapses with the transported collar classes. With graph
padding, source exchange, and target reindexing, the two representatives
give equal classes in the common tower. Each iterated choice also
represents its original collapse class in its own physical ladder.
[One-line comparison](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Iterated/Collapse/Advance/CanonicalStep.ref)
[Left endpoint](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/LeftCollapse.ref)
[Right endpoint](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/RightCollapse.ref)

## Comparison with the canonical stabilization tower

The source alignment begins with the identity on the initial sphere.
At each step it uses the canonical successor sphere, suspends the
preceding alignment, then uses the actual trailing-line sphere
identification for the physical embedding. Suspension functoriality
on cylinder representatives gives the source square, including the
collapsed basepoint. On the target, rank and ambient reindexing
commute with the actual T02 rank maps, by naturality of transport and
composition of the corresponding Thom quotient maps. These pointwise
identities give the adjacent square for pointed maps and for pointed
homotopy classes. The square iterates at any finite stage and descends
to the stable quotient. The initial class maps to the original collapse
representative in T02.
The inverse stage maps use the inverse sphere alignment and inverse
Thom quotient homeomorphism. Their adjacent laws give inverse
maps on the stable quotients.
[Adjacent square](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Iterated/Collapse/CanonicalLadder/Step.ref)
[Stable quotient comparison](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Iterated/Collapse/CanonicalLadder/Descend.ref)
[Inverse on the stable quotient](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Iterated/Collapse/CanonicalLadder/Descend/Equivalence.ref)

A jointly continuous family of ambient isometries induces a pointed
homotopy on source spheres. The disk maps preserve their boundaries,
and the endpoint equalities descend on disk representatives and at
the basepoint. Precomposing an actual finite Thom map along this
homotopy preserves its stable class.
[Isometry path on collapse classes](../libs/topology/pontryagin_thom_collapse/src/CoordinateIsometry/Along/Endpoints.ref)

## The block exchange on stable collapse classes

For blocks of dimensions \(a\) and \(b\), the normalized exchange acts
on \(\mathbb R^{b+a}\). The coordinate calculation identifies the
permutation of the actual reindexed linear map. Decompose that
permutation into transpositions. Each distinct transposition is the
reflection with normal \(e_i-e_j\). Choose its sign so that its pairing
with the chosen coordinate axis is nonnegative. Moving the normal along
the segment to that axis gives a continuous family of orthogonal maps.
A repeated index contributes the identity. Composing the families
realizes the whole permutation, and the determinant of the inverse
normalized exchange identifies the endpoint multiplier as
\((-1)^{ab}\). An empty ambient space has the constant identity path.
[Normalized exchange](../libs/topology/pontryagin_thom_collapse/src/BlockExchange/Normalized.ref)
[Transposition path](../libs/topology/pontryagin_thom_collapse/src/OrthogonalPath/Exchange/ToAxis.ref)
[Word and determinant](../libs/topology/pontryagin_thom_collapse/src/BlockExchange/Normalized/Path.ref)

The positive endpoint is the identity. The negative endpoint is the
reflection reversing the chosen coordinate. The based sphere homotopy
compares the two pullbacks of any finite Thom representative. On the
right stabilized embedding, the normalized sphere action is exactly
the exchange in the actual endpoint coordinate map, with the indicated
dimension reindexing. The canonical-ladder equivalence then identifies
the positively exchanged right collapse with its original T02 class.
The even placement supplies the positive hypothesis. In the negative
case the corresponding class is represented by precomposition with
the specified reflection.
[Based action](../libs/topology/pontryagin_thom_collapse/src/BlockExchange/Normalized/Path/At.ref)
[Right collapse action](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/StabilizedEnds/Iteration/SourceAction.ref)

## Transport to a common Thom tower

Appending a block of zero coordinates commutes with the T02 rank step
through the orthogonal map that exchanges the new normal line with
that block. On disk representatives the two orders give the same
ambient vector and orthogonal projector after the exchange. The equality
preserves the boundary and the basepoint, and hence holds for the
pointed maps out of the suspension cylinder. Iterating these exchanges
gives a map on stable classes whose initial stage is the T02 ambient map.
[Adjacent square](../libs/topology/pontryagin_thom_collapse/src/AmbientPadding/RankSquare.ref)
[Stable ambient padding](../libs/topology/pontryagin_thom_collapse/src/AmbientPadding/Iteration/From.ref)

For each original collapse, the physical-to-canonical comparison
identifies its class with the chosen stabilized representative in its
own rank tower. The endpoint target isometry acts by a checked map of
rank towers. At the right endpoint the source is also pulled back along
the sphere exchange. Undoing the graph's leading time coordinate puts
its zero padding in the trailing position, exactly as in the T02
ambient map. After the final rank and dimension reindexing, the based
collar homotopy equates the images of the two canonical representatives
in this common padded tower.
[Graph padding comparison](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/TargetTransport.ref)
[Equality of transported representatives](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/LeftCollapse.ref)

## Moving collapse in the spatial Thom tower

The spatial normal classifier of the collared family takes values in the
Grassmannian of the common spatial ambient dimension. The graph tangent
comparison identifies the spatial tail of every graph normal vector as
a spatial normal. The time tangent with time component one proves that
a graph normal with zero spatial tail is zero.

For a unit graph normal disk vector $w$, let $v$ be its spatial
tail. The vector

$$
\frac{v}{1-\lVert w\rVert+\lVert v\rVert}
$$

is continuous on the closed disk, has length at most one, and has
length one on the boundary. The denominator can vanish only if
$\lVert w\rVert=1$ and $v=0$, which the time tangent rules out.
On either closed collar the graph vector is vertical and the formula
returns exactly (v). Thus the graph disk collapse can be followed by
a pointed quotient map to the finite spatial universal Thom space.
It gives a based homotopy whose endpoints are the actual spatial
tubular collapses at the aligned radius.
[Spatial normal classifier](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/SpatialClassifier.ref)
[Spatial collapse](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Using/Collapse/Spatial.ref)
[Endpoint comparison](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Spatial.ref)

Pull the homotopy back to the left stabilized source sphere. On the
right this is precomposition with the actual source block exchange
followed by the right source isometry. Orthogonal tube and classifier
naturality identifies both endpoints with the stabilized original
collapse representatives in those coordinates. Their transported classes
are equal in the fixed rank tower of the common spatial ambient
dimension. This proof uses no reflection of equality along ambient
padding.
[Fixed spatial tower comparison](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/Spatial.ref)

## Simultaneous action of the coordinate exchange

An orthogonal path induces a jointly continuous action on the finite
unoriented Thom target. On disk representatives it sends a projector
and vector to $(QPQ^{-1}, Qv)$. Continuity of the inverse uses
$(Q^{-1}v)_i = \langle Qe_i, v \rangle$. The action preserves the disk
norm and sends the sphere boundary and the adjoined point to the
basepoint. Combining it with the inverse action on the source sphere
gives a based homotopy between simultaneous transports.
[Thom family](../libs/topology/pontryagin_thom_collapse/src/OrthogonalPath/Thom.ref)
[Simultaneous homotopy](../libs/topology/pontryagin_thom_collapse/src/OrthogonalPath/Simultaneous.ref)

The right endpoint transport factors into an order-preserving
reindexing, the normalized exchange of the two ambient blocks, and
another order-preserving reindexing. The factorization holds on the
actual sphere and Thom quotient maps. The positive exchange path ends
at the identity. For a negative exchange choose the path's reference
axis in the trailing zero block of the right stabilized embedding.
The endpoint reflection fixes that embedding pointwise. Tubular
and classifier equivariance identifies its simultaneous action on
the collapse class with the identity.
[Right endpoint factorization](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/StabilizedEnds/Iteration/RightIsometry/Factor.ref)
[Reflection fixing the embedding](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/StabilizedEnds/Iteration/RightIsometry/Factor/Reference/Fixed.ref)

If the trailing block is empty, the exchange sign is positive. If
both ambient blocks are empty, the coordinate change is the identity
on the sphere and Thom target. Thus the fixed spatial tower identifies
the images of the two canonically stabilized collapse representatives
using just the order-preserving coordinate and rank identifications.
The initial-to-stabilized equalities still take place in each original
T02 rank tower.
[Ordered comparison](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/Spatial/Original/Ordered.ref)

## Ordered comparison of the rank-tower tails

For original ambient dimensions `d0` and `d1`, the left tail starts at
grade `d1` and the right tail at grade `d0`. At each tail grade, the
original T02 stage is identified with the corresponding stage of the
tower restarted at the cutoff. The identification commutes with the
actual T02 step, which raises the Thom ambient dimension and rank by
one and suspends the source sphere. Restriction to a finite tail and
inclusion induce inverse maps on the sequential colimits.

The initial source maps are the checked backward source alignment on
the left and the checked ordered reindexing followed by the backward
source alignment on the right. At each successor the map of source
spheres is the suspension of the previous map, conjugated by the
two T02 sphere-to-suspension homeomorphisms. The target uses the
inverse canonical-ladder reindexing, the appropriate ordered Thom
isometry with the same extra line adjoined at each step, and the final
rank reindexing. Precomposition and postcomposition therefore give
a commuting adjacent-stage square for every pointed map in either
original tail. At grade zero these maps recover the ordered finite
placements of the chosen collapse representatives.

The two tail comparisons descend to maps from the original stable
rank towers into the same spatial rank tower. In the collared
comparison, these maps send the two initial collapse classes to the
same class, by the checked equality of the ordered collar endpoints.
[Rank-tower tail](../libs/topology/pontryagin_thom_collapse/src/RankTower/Shift.ref)
[Ordered stage and class comparisons](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/Spatial/Original/Ordered/Tails.ref)

## Compatibility with ambient enlargement

Fix an extra ambient block of dimension $m$ in the finite T02 targets.
The ambient map adjoins a zero projector and zero vector in that
block. The normal rank and the source sphere stay fixed. On a disk
representative, padding after a Thom isometry $Q$ agrees with applying
$Q\oplus I_m$ after padding. Both routes send $(P,v)$ to
$((QPQ^{-1})\oplus 0,(Qv,0))$ and preserve the quotient basepoint.

The ambient maps used in the rank towers also reorder the extra block
past each new rank line. The block exchange commutes with extending
the isometry by the identities on both blocks. This gives a square
at every grade and hence a square on stable classes. Ambient padding
also commutes with the rank and ambient reindexings and with
precomposition by the same suspended source alignment.

For the ordered comparison, pad each original tail at its chosen
cutoff and extend the left and right Thom isometries by the identity
on the extra block. The two resulting maps of original stable
classes agree with the old maps followed by the same ambient map
out of the common tower. In particular, the two chosen collapse
classes have equal images in the enlarged common tower.
[Stable Thom isometry square](../libs/topology/pontryagin_thom_collapse/src/OrthogonalThom/Iteration/Enlarge/At.ref)
[Enlarged ordered comparison](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/Spatial/Original/Ordered/Tails/Enlarge.ref)

## Compatible ambient classifying realizations

Fix a G06 tubular collapse and its enclosing sphere. A finite
realization consists of a continuous rank-$k$ projector over the
manifold and linear maps from the original normal fibers into the
chosen Euclidean target. On the disk bundle the vector maps are
continuous, land in the projector images, and preserve the squared
norm. The resulting disk map sends the unit sphere bundle to the
boundary and descends to the finite universal Thom space. The
canonical realization recovers the original collapse.

Two such realizations can use different finite ambient dimensions.
Pad each by zero coordinates and transport it by an orthogonal
isomorphism into the same Euclidean target. Suppose there is a
continuous orthogonal path starting at the identity whose final
isometry intertwines the two padded projectors and takes the first
padded normal vector to the second at every point of the G06 disk
bundle. The projector and vector identities give equality on disk
representatives, including the boundary descent. The based Thom
homotopy then acts on the targets while the original sphere and normal
collapse stay fixed. In the common rank tower it identifies the
images of the two original stable classes under their actual ambient
and orthogonal transports.
[Compatible realizations](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Chosen/InBall/NormalMap/CompareRealizations/Compatible.ref)

## Common norm-preserving interpolation

The linear fiber map of each realization is continuous on the whole
normal bundle. To check this from continuity on the unit disk, shrink
a vector by the reciprocal of one plus its norm and recover its
image by linearity. This also extends the squared-norm and
projector-image laws to every fiber vector.

Apply the T02 bundle interpolation to the two continuous linear
embeddings. It supplies a continuous rank-$k$ projector onto the
image of the unscaled interpolation over the interval times the
base manifold. For the collapse map, use the vector

$$
\frac{((1-t)f_0(v),\,t f_1(v))}
     {\sqrt{(1-t)^2+t^2}}.
$$

The denominator is positive, and orthogonality of the two ambient
blocks makes the squared norm equal to that of $v$. The vector is
fixed by the interpolated projector, so the family maps the closed
disk bundle into the universal disk and sends the unit sphere bundle
to its boundary. It descends to a based homotopy of the fixed normal
collapse.

At either endpoint, the normalized vector is the original image in
its designated block. The interpolation projector and the placed
endpoint projector both have rank $k$. The first image lies in the
second, and the coordinate maps of their bases have a one-sided
inverse in dimension $k$. This proves equality of the projectors.
The resulting homotopy identifies the two stable images in the
common T02 tower. The left placement pads with zeros and the right
placement pads and exchanges the blocks.
[Full fiber extension](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Chosen/InBall/NormalMap/Realization/Of/WholeFiber.ref)
[Common interpolation and stable equality](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Chosen/InBall/NormalMap/BundleModel/Interpolate/Endpoints/Stable.ref)

## Stabilized embedding comparison

The two ordered tail maps into the common spatial tower are
invertible. Removing a finite prefix gives a tail restriction with
inverse inclusion.
Each source alignment is a pointed homeomorphism. Its successor is
obtained by suspending both directions and conjugating by the sphere
successor homeomorphisms. On the target, inverse rank and ambient
reindexing and the inverse orthogonal Thom map give inverses on the
Thom quotient. The inverse orthogonal map preserves the Thom
basepoint and recovers each disk representative. These inverse
maps act on pointed homotopy classes at each grade. The forward
adjacent-stage square and the two inverse laws give the inverse
adjacent-stage square, so both directions descend to stable classes.

Composing the left tail comparison with the inverse right comparison
gives a specified bijection between the original rank towers' stable
class sets. It sends the original left collapse class to the original
right collapse class for every choice of the two straight tubular
collapses and enclosing disks. The equality uses the collared split
embedding path, its compact time-preserving graph tube, and the
spatial endpoint comparisons. Compactness supplies the tube and
enclosure choices used by the theorem.
[Stable tower equivalence](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/Spatial/Original/Ordered/Tails/Equivalence.ref)
[Stabilized embedding comparison](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/StabilizedIndependence.ref)

## Coherence of ordered rank promotion

The sphere and Thom coordinates of the degree-$n$ T02 tower start
at $(n,n,0)$. Its tail at rank $k$ reindexes to the tower starting
at $(k+n,k+n,k)$. The inverse tail comparison gives a single
stable presentation for these degree-$n$ towers. Reindexing acts on
the actual pointed maps and commutes with the rank-step transition.

Shifting first by $a$ and then by $b$ agrees with shifting by
$a+b$. At each grade, the two maps are casts of the same pointed
map along equal source dimension, target dimension, and rank
indices. The cast comparison descends using representatives in
the common cofinal tail. Thus actual rank promotion agrees with
the comparison through the single degree tower, whose identity and
composition laws hold on all stable classes.
[Composed rank shifts](../libs/topology/pontryagin_thom_collapse/src/RankTower/Shift/Then.ref)
[Degree tower comparison](../libs/topology/pontryagin_thom_collapse/src/DiagonalTower/At/Promote.ref)

For the three ambient dimensions $d_i=k_i+n$, promoting the
$01$, $12$, and $02$ receivers by $d_2$, $d_0$, and $d_1$ rank
lines gives one rank and the ambient dimension $d_0+d_1+d_2$.
The ordered maps from either side of each pair commute with
successive rank steps after promotion. Within each pair, the
promoted maps preserve the comparison of arbitrary stable classes
and the equality of the chosen collapse classes. In Euclidean
coordinates, appending two zero blocks successively agrees with
appending their ordered sum. This also holds for the checked
iterated embedding formula.
[Triple receiver](../libs/topology/pontryagin_thom_collapse/src/DiagonalTower/Triple.ref)
[Promotion of pair maps](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/Spatial/Original/Ordered/Tails/RankPromotion.ref)
[Iterated embedding padding](../libs/topology/pontryagin_thom_collapse/src/Euclidean/On/Of/Iterated/Formula/Further.ref)

For actual collapse classes, the comparison of an embedding with
itself fixes its class. The composite through a middle embedding
and the direct comparison send the left class to the same right
class for every chosen straight tube and enclosure. Transporting
that right class into the triple receiver gives one value on both
routes.
[Identity and composition on collapses](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/StabilizedIndependence/WithThird/For.ref)

## Reordering the triple receiver

Let $a,b,c$ be the ambient dimensions of blocks 0, 1, and 2.
The coordinate maps send $(y,z,x)$ and $(x,z,y)$ to $(x,y,z)$
for orders $120$ and $021$, respectively. The associating
casts preserve the ordered basis. The determinants in these bases
are $(-1)^{(b+c)a}$ and $(-1)^{cb}$, also after normalizing
both maps to endomorphisms. For three one-dimensional blocks these
signs are $+1$ and $-1$.
[Rotation](../libs/topology/pontryagin_thom_collapse/src/TriplePermutation/Rotate/Sign.ref)
[Last-block exchange](../libs/topology/pontryagin_thom_collapse/src/TriplePermutation/ExchangeLast/Sign.ref)

An ambient reorder acts on a pointed map by precomposition with
the inverse source sphere isometry and postcomposition with the
orthogonal Thom map. At a suspension step the source inverse keeps
the new suspension coordinate and acts on the old sphere. The
target extends the ambient isometry by the identity on each new
rank line. The actual adjacent square descends to stable classes
for both Thom towers. The routes $120\to102\to012$ and
$120\to210\to021\to012$ have the same composite isometry as the
direct rotation. Their induced tower maps agree at every oriented
pointed stage and on all oriented and unoriented stable classes.
[Pointed tower transport](../libs/topology/pontryagin_thom_collapse/src/CoordinateTransport/Stable/Oriented.ref)
[Comparison of the two routes](../libs/topology/pontryagin_thom_collapse/src/TriplePermutation/Factor/At.ref)

The oriented Thom map carries an ordered normal frame to its
pushforward and preserves the coefficient in that frame. If the
pushed decoder is then composed with a rank-coordinate isometry
$Q$, the coefficient in the resulting frame is multiplied by
$\det Q$. A reflection of the normal coordinates therefore
reverses that coefficient. Appending each T02 rank line to both
frames preserves the coefficient comparison. The relevant
determinant is on the rank coordinates of the frame. For rank blocks of lengths
$r_0,r_1,r_2$, the corresponding reorderings have exponents
$(r_1+r_2)r_0$ and $r_2r_1$.
[Normal-frame coefficient](../libs/topology/pontryagin_thom_collapse/src/OrthogonalThom/Oriented/Reframe.ref)

The two permutations take the three-block direct-sum projector to
the ordered direct-sum projector after the corresponding rank cast.
They take the normal disk vector and the source disk vector to
the same reordered coordinates. This includes the shared padded
centers $(0,y,0)$ and $(0,0,z)$ in order $012$. The induced sphere
and Thom maps send the disk representatives to their reordered
classes and preserve the basepoints.
[Rotation on disks](../libs/topology/pontryagin_thom_collapse/src/TriplePermutation/Normal/Rotate.ref)
[Last-block exchange on disks](../libs/topology/pontryagin_thom_collapse/src/TriplePermutation/Normal/ExchangeLast.ref)

For an arbitrary pointed map, apply one canonical T02 rank step.
The leading-coordinate reflection of the new source sphere
reverses suspension time under the disk-sphere homeomorphism.
The trailing-coordinate reflection of the new target fixes the
enlarged projector. Time reversal preserves the radial scale and
negates the new line coordinate. Reflecting that line restores
the disk vector. The two reflections together give the original
unoriented pointed rank-step map and its stable class.
[Source sphere reflection](../libs/topology/pontryagin_thom_collapse/src/RankReflection/Source/Physical.ref)
[Unoriented rank-step cancellation](../libs/topology/pontryagin_thom_collapse/src/RankReflection/Plain.ref)

For the oriented Thom target, the trailing reflection changes
the sign in the appended normal frame. The joint source and target
reflections give the rank-step map followed by reversal of the
oriented plane, keeping its disk vector. This reversal is a pointed
involution of the finite oriented Thom space. Applying it again
gives equality with the original oriented pointed map.
[Oriented correction](../libs/topology/pontryagin_thom_collapse/src/RankReflection/Oriented.ref)

The adjacent square for simultaneous sphere and Thom transport
iterates on the actual pointed rank maps in both towers. For a
fixed geometric pair and a representative in either endpoint
tail, advancing by the extra ranks before applying the collar
map gives the same pointed representative as advancing in the
common receiver and applying the rank and dimension casts. Both
representatives give the image of the original class in the
promoted receiver. Applying the oriented reflection compensation
at each new rank step also gives the ordinary iterated oriented
rank map on every pointed representative.
[Repeated sphere and Thom transport](../libs/topology/pontryagin_thom_collapse/src/CoordinateTransport/Stable/Oriented.ref)
[Representatives of geometric promotion](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/Spatial/Original/Ordered/Tails/RankPromotion/Representatives.ref)
[Iterated oriented compensation](../libs/topology/pontryagin_thom_collapse/src/RankReflection/OrientedIteration.ref)

For an ambient orthogonal isometry $Q$, the round disk sphere
successor identifies its suspension with the sphere map of
$(h,v)\mapsto(h,Qv)$. The round-to-box change uses the same
radial coefficient on both disks, since $Q$ preserves the tail
norm and fixes the new height. The suspended cylinder
representatives and basepoints agree. The inverse sphere maps
obey the corresponding square.

Iterating this identification gives the actual source map in the
canonical coordinate transport at every rank. A representative
is pulled back by the inverse of the isometry with the added
identity coordinates first and pushed forward by the T02 Thom
map with the added rank lines last. The resulting representative
gives the transported stable class for any starting pointed map,
in both the oriented and unoriented towers.
[Round sphere suspension](../libs/topology/pontryagin_thom_collapse/src/CoordinateIsometry/Leading/Suspension.ref)
[Geometric source iteration](../libs/topology/pontryagin_thom_collapse/src/SourceTower/Geometric.ref)
[Oriented representative](../libs/topology/pontryagin_thom_collapse/src/CoordinateTransport/Stable/Oriented/Physical.ref)

## Matched representatives for one embedding pair

Fix the existing collar, enclosure, and endpoint data for an
ordered pair. At offset $j$ in their cofinal tails, the left and
right representatives are at original levels $d_1+j$ and $d_0+j$,
respectively. The map from left to right first applies the left
placement and then inverts the right placement on pointed maps.
This inverse uses the backward sphere equivalence and the inverse
Thom map, with the reverse dimension and rank casts. The
constructions are inverse in both directions before passing to
homotopy classes. At the initial grade the right placement uses
the ordered ambient isometry and pulls back along the left sphere
identification. The resulting pointed map agrees with the left
spatial placement.

The square commutes with every canonical rank step, so advancing
matched representatives gives matched representatives. Advancing
an arbitrary original representative into the left tail first gives
a representative of its image under the existing stable equivalence.
Further promotion into the diagonal receiver and the same
orthogonal relocation on both sides give equal pointed
representatives using the physical source and Thom maps.

For the actual right collar, choose a reference axis of the exchange.
A positive determinant gives the same initial stable image. A
negative determinant gives the reflected right representative. Comparing
arbitrary classes through different embedding pairs requires
identifying their initial placements in one receiver, including
any reflection correction.
[Matched pointed representatives](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/Spatial/Original/Ordered/Tails/Equivalence/Pointed.ref)
[Promotion and relocation](../libs/topology/pontryagin_thom_collapse/src/CommonEmbedding/On/Between/Collared/GlobalGraph/CylinderTube/Align/Comparison/InBall/Stable/Spatial/Original/Ordered/Tails/Equivalence/Pointed/Promoted.ref)

## Remaining proofs

- For tubular lifts other than the straight lift, transport G06's
  comparison through the normalized Thom identifications and verify
  compatibility with the map into the universal Thom space.
- The pairwise collar maps and the matching of arbitrary pointed
  representatives have adjacent squares within each pair. A
  comparison of arbitrary classes across pairs needs a starting
  square identifying, for example, the $01$ right source alignment
  with the reordered $12$ left source alignment on the common
  grade. The geometric comparison currently takes values in the
  unoriented rank tower. An oriented geometric comparison would
  also require chosen compatible endpoint orientations and the
  corresponding square on the oriented Thom maps.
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
