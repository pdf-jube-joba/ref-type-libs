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

[Geometric bordism](../libs/geometry/geometric_bordism/README.md) constructs sets of closed Euclidean representatives in each degree, including the point in degree zero. Compact manifolds and their marked cobordisms have diffeomorphic Euclidean presentations.

The direct unoriented relation is reflexive by the marked cylinder, symmetric by reversal, and transitive by smooth partial gluing. The signed collar chart has explicit smooth transitions to and from each off-seam atlas. The retained faces are smoothly identified with the two regions covering the glued boundary. The fixed-degree quotient identifies exactly the bordant representatives, and diffeomorphic presentations of a manifold determine the same class.

The disjoint sum of marked compact cobordisms proves compatibility of disjoint union with the direct relation. This gives associative and commutative addition on the fixed-degree unoriented quotient with the empty class as a two-sided unit. Marking both cylinder ends incoming gives the self-inverse law.

The boundary identification for a marked bordism times a closed factor proves product compatibility in each variable, so Cartesian product descends to classes in the sum degree. The point class is a two-sided unit after the required degree transport, and product distributes over addition in both variables. Smooth reassociation and factor exchange give the product laws under the corresponding degree transports. The graded-family API packages the additive groups, product laws, and their compatibility with degree transport. Degree zero is a commutative ring. The direct-sum ring is the quotient of finite lists of homogeneous terms by coefficient equality. Its elements correspond bijectively to eventually zero coefficient families. Pointwise addition and finite convolution give a commutative ring with the point class as unit.

The oriented representatives carry nowhere-vanishing smooth top forms. Their positive-rescaling classes admit reversal and smooth pullback. For compact marked cobordisms, outward-first contraction descends from continuous volume fields to their positive-rescaling classes. The boundary rays are independent of the chosen inward normal and reverse with the ambient orientation.

The adapted-region tangent comparison gives a nowhere-zero product top-form field at every point of the normalized cylinder. The smooth end markings pull its induced rays back to the negative incoming and positive outgoing orientations. The field and ray comparisons respect positive rescaling. The direct oriented relation uses these signed endpoint conditions on compact Euclidean cobordism models. It is symmetric and is independent of the endpoint volume representatives.

The product form has smooth Euclidean extensions in the original product charts. Chartwise pullback gives continuity in the normalized atlas and transports the volume to the neat Euclidean presentation. The forward differential carries a strict inward normal to a strict inward normal and intertwines the derivatives of the end markings. The transported contractions therefore have the required signs, which proves reflexivity of the direct oriented relation.

Partial gluing uses the marked middle manifold and the minimum of the two collar widths. Its signed product chart maps nonnegative time through the outgoing collar and nonpositive time through the incoming collar with time reflected. The checked differential of the marked zero section and the opposite velocities of the actual collar paths identify the two signed traces in the glued tangent space. The constructed nonzero top form gives the same positive-rescaling class as each original marked contraction with its prescribed sign.

Smooth pullback preserves continuous top forms. The diffeomorphic marked collar windows put both volumes on one half-collar model. Their continuous coefficient ratio after reflection is positive on the seam by the marked contraction formulas. Projection and a continuous cutoff extend the correction over the right cobordism, with factor one outside the collar and the original outgoing ray preserved. The corrected forms agree at time zero. Pasting the chart coefficients on the two closed halves and transporting the result gives a continuous, nowhere-zero volume on the open seam neighborhood.

The actual positive and negative signed collar maps pull the seam volume back to the left and positively corrected right fields. The smooth overlap maps therefore carry the same top form through both off-seam chart transitions. The three compatible fields give a continuous nowhere-zero volume on the glued manifold.

The differentials of the retained markings preserve the outward-first contractions under the off-seam atlas identifications. The retained incoming ray is negative and the retained outgoing ray is positive relative to the given endpoint orientations. Transporting the volume and markings to the neat Euclidean presentation yields a witness to transitivity of the direct oriented relation.

The fixed-degree oriented quotient identifies exactly the directly bordant representatives. It uses reflexivity, symmetry, and transitivity of the marked oriented relation.

For disjoint unions, the smooth top form on the closed Euclidean presentation pulls back to the two original top forms. The compact cobordism sum carries a continuous volume obtained from the two disjoint open charts. The actual incoming and outgoing markings preserve the prescribed rays through the component differentials and transport to the neat Euclidean witness. Disjoint union therefore defines addition on oriented bordism classes, independently of the Euclidean presentation.

Exchange, reassociation, and insertion of the empty manifold are smooth diffeomorphisms of the chosen sum presentations. Pullback to each component verifies that these diffeomorphisms preserve the given top forms. The marked cylinder comparisons give commutativity, associativity, and the empty-unit laws on classes.

The cylinder with both ends marked incoming bounds the sum of a manifold and its opposite orientation. The lower end has the negative ray of the original orientation. The upper end has the positive ray of the original orientation, which is the negative ray of its opposite. The nullbordism and uniqueness of inverses give a well-defined orientation reversal on classes and an abelian group in every degree.

The Cartesian product of oriented closed representatives uses the wedge of the two projection pullbacks, in factor order. Evaluation on a split tangent tuple multiplies the two factor evaluations and proves nonvanishing. The product's oriented bordism class is independent of the Euclidean presentation and of positive rescaling of either factor's volume.

For the product top form, contraction by a normal in the first factor has the sign of the first factor contraction. A normal in the second factor contributes the sign `(-1)^dim(left)` by the signed shuffle formula. For a cobordism in the first factor, the lift of a strict inward normal with zero second component stays strictly inward in the normalized product.

For a marked cobordism in the first factor, the product field is continuous in the normalized atlas. In each product chart its coefficient is the product of the two factor coefficients and a smooth Jacobian term. Under the actual product boundary diffeomorphism, the induced contraction is the wedge of the first factor's outward contraction and the second factor's form.

After pulling back along the actual product markings, the incoming ray is negative and the outgoing ray is positive relative to the closed product orientations. The comparison uses the same positive rescaling factors as the original markings. Transport to a neat Euclidean presentation proves that multiplication by a fixed oriented right representative descends to classes in the first variable.

For a bordism in the second factor, the actual smooth exchange map identifies each closed product presentation with the normalized marking model in cobordism-first order. If the left factor has degree `n` and the right endpoints have degree `m`, the boundary correction `(-1)^n` and the bulk exchange sign `(-1)^(n(m+1))` combine to give `(-1)^(nm)`. Graded commutativity of the wedge computes this same sign for the reference forms pulled back along the two actual end maps. The sign-adjusted continuous volume gives the prescribed incoming and outgoing rays and a neat Euclidean witness.

Cartesian product is therefore well defined on both oriented quotients, with output in degree `m+n`. Its representative formula is independent of the Euclidean presentation. The smooth reassociation diffeomorphism identifies the three projection pullbacks from the nested product presentations. Pullback and wedge associativity give the same top form after the required degree transports. Transport is independent of the equality proof, composes, and commutes with multiplication. The point with constant zero-form one acts as a left and right unit after the corresponding degree identification. The comparison uses the actual product projection and the unit law for the wedge.

The smooth factor swap gives graded commutativity. For degrees `n` and `m`, the pullback of the product orientation differs from the reversed wedge order by `(-1)^(nm)`. The sign acts on the oriented quotient by iterated additive inverse, which is induced by orientation reversal.

The two smooth distributivity identifications preserve the oriented product forms. On each summand, the fixed projection agrees with the corresponding component product projection, and the varying projection factors through the actual inclusion into the original disjoint union. The disjoint-union form pulls back to the original form on each component. Wedge naturality therefore identifies both componentwise product forms, and agreement on both components identifies the form on the entire sum. Both distributivity laws descend to oriented bordism classes.

The oriented graded family exposes the additive groups, graded product and point unit, both distributive and zero-absorption laws, and the transport laws for addition, inverse and multiplication. Its degree-zero component is a commutative ring.

The oriented direct sum identifies finite lists of homogeneous classes by equality in each degree. Every resulting class has finitely supported coefficients, and truncation at any valid support bound recovers the class. Addition and orientation reversal act coefficientwise. Multiplication sums the ordered products of pairs of homogeneous terms. Transposing the two finite sums preserves the coefficient while keeping the order of the factors in each product. This proves independence of either list presentation and hence of either truncation bound. The direct sum is a ring with the point class as unit. Products of homogeneous classes satisfy the degree-dependent sign law.

The smooth stable tangent frame of a closed representative determines a linear framing at every point. The normalized cylinder has an actual fiberwise tangent splitting into the base tangent space and the time line. Together with the unchanged stabilization coordinates, this splitting extends the base framing to the cylinder fibers.

At the two marked ends, the outward-first splitting sends the line unit to the negative of the proved strict inward vector. On the tangent part it is the differential of the actual end marking followed by boundary inclusion. Restricting the cylinder product framing reflects the extra line at the incoming end and preserves it at the outgoing end. Both restrictions retain the given stable framing on the base part.

The columns of the original smooth section give smooth coordinate matrices in the base frame bundle charts. Matrix inversion gives smooth coefficients in the other direction. On the marked ends, the coordinate matrices in both directions are the corresponding base matrices with the fixed reflected or positive normal line.

The original product charts belong to and cover the normalized cylinder atlas. In each shared chart, the actual normalization differential has the identity matrix. The chart matrices for the stabilized cylinder framing use derivatives of the smooth base and time coordinate maps, the smooth matrices of the base framing, and identity on stabilization coordinates. The two coordinate derivatives form an invertible matrix on the chart points. Its nonsingular locus in the open coordinate model supplies the smooth inverse extension. Both the framing and its inverse agree with the actual fiber maps on the chart.

For a general product collar constructed from a transverse deformation, the differential at the zero section gives a stable tangent splitting along the boundary inclusion. Positive collar time maps to a strictly inward vector. The outward-first lift reverses that time coordinate, applies the actual collar differential to the resulting product tangent vector, and keeps the stabilization coordinates. Its tangential part is the boundary inclusion differential. On the normalized cylinder the common line reflection gives the incoming lift in increasing cylinder-time coordinates. The outgoing lift keeps that coordinate.

The restricted framing and its inverse have smooth local extensions along the boundary. The collar Jacobian and its inverse are smooth on the nonsingular open locus, and the frame matrices restrict there along the zero section. Both local formulas agree with the actual fiber isomorphisms throughout the resulting open boundary neighborhoods, which cover the boundary for a smooth ambient frame.

The signed seam atlas supports local stabilized frames obtained from a common smooth family of linear isomorphisms on a marked base chart. The family is extended independently of collar time. The right half uses reflection of the normal input, with the tangential and stabilization coordinates preserved. The actual half-collar differentials and the differential into the glued chart identify both half frames and their inverses with one smooth frame on the seam chart.

A global constructor takes stabilized frame fields on the two open side complements and on the signed collar, with smooth forward and inverse matrix extensions on their atlas charts. It requires agreement of the traces on the two strict collar overlaps. The trace tests use the actual collar maps to the two sides and the open inclusions into the signed collar. The product-chart criterion verifies a trace from the common time-independent frame family by evaluating its matrix on the pulled-back input. The chain rule proves agreement after transport through the glued atlas, where the three frames assemble into one smooth stabilized frame.

At each retained end the old marking factors through the corresponding open side. The differential of its inclusion into the glued manifold takes the old marked tangents to the new marked tangents and preserves strict inward normals. Applying the glued frame to the transported outward-first splitting gives the old frame evaluation with the same stabilization coordinates.

The geometric composition packages the compact glued manifold, its actual marking, the smooth stabilized frame and the retained endpoint laws. Its input class supplies smooth frames on the two open side complements and the signed collar with the checked pullback trace conditions. The endpoint reference uses a stabilized frame on the marked object and a separate line. The outward coordinate is reflected at an incoming marking and kept at an outgoing marking. Reversing any compact marked framed witness swaps its markings and reflects this output line. This preserves smoothness and changes the endpoint signs.

The fixed-presentation relation uses the ordinary closed stable frame transported to the boundaryless tangent model and split into base and stabilization coordinates. It asks for a compact Euclidean representative with a smooth stabilized framing and the two marked endpoint laws. Reversal proves symmetry of this direct relation.

A smooth diffeomorphism pulls back stabilized tangent frames by its differential and the identity on the stabilization coordinates. The smooth inverse matrix is supplied on the open nonsingular locus, which contains the actual chart points. The differential of the neat identification carries strict inward normals and intertwines the derivatives of the actual end markings. The two marked endpoint laws therefore survive neat presentation. In particular, a compatible geometric composition has a compact Euclidean framed representative with the prescribed retained ends.

The cylinder product frame reorders its output into the cobordism tangent block followed by the original stabilization block. Its normalized chart matrices and the signed endpoint formulas give the actual fixed-presentation reflexivity witness after neat embedding.

Evaluating the inverse stabilized frame on the signed output line recovers the unique strictly inward normal satisfying the marked endpoint law. Its stabilization component is zero. The ambient inverse matrices give smooth local coordinate extensions of the recovered vector, and composition with the actual marking gives smooth extensions along the face.

In a normalized boundary chart the map obtained by adding the collar coordinate times the difference between the recovered vector and the coordinate time vector fixes the zero slice. Its normal derivative is the recovered vector, and its tangential derivative on that slice is the identity. The positive normal coefficient gives a half-space inverse. Restricting its image to the actual atlas chart gives a smooth local parametrization onto an open neighborhood. Along an actual marking the outward-first lift uses the derivative of the marking and keeps the stabilization coordinates, so the local frame evaluations retain both prescribed signs.

On a rectangular collar model a smooth cutoff retimes the frame. Up to one quarter of the collar radius the retiming samples the zero slice, and from half the collar radius it samples the original collar point. It preserves the original frame at zero and preserves invertibility and smoothness of both coordinate matrices throughout the model.

For a compact embedded face, the tubular inverse followed by the normal-bundle projection gives a smooth retraction that fixes the face. The map `(b,t) ↦ e(b) + t g(b)` is smooth in the product atlas for a smooth ambient displacement field `g`. The compact tube lemma keeps its entire image inside the tubular neighborhood over one positive time interval. On each base chart the retracted time curve agrees with the global map and has initial tangent `v` when `g(b) = D e_b(v)`, because the derivative of the retraction is a left inverse to the derivative of the embedding.

For a positive smooth coefficient `a`, a second application of the tube lemma gives a common width on which the rescaled time `t a(b)` lies in the parameter interval. The retracted base map and this time map form a smooth map into the original product model. It fixes the whole zero slice pointwise and sends positive times to positive times.

The collar construction still needs the global smooth tangential and normal coefficients obtained by pulling the frame-selected vector back through an actual marked collar. It also needs the product-chart differential of the retracted and rescaled map identified with that vector, and local inverses restricted to one compact-face width with a smooth open image. After this identification, the rectangular retiming must be applied to the actual frame with agreement on the exterior overlap and the signed gluing traces. Direct framed transitivity, the framed quotient, and the stable tangent–normal comparison remain open.
