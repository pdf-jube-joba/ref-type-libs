# Projective bundle cohomology

The projectivization of a continuous finite-dimensional orthogonal projector
family consists of pairs \\( (x,Q) \\) with \\(Q\\) of rank one and \\(P(x)Q=Q\\).
The topology is the subspace topology from the base and the ambient projective
space. The rank-one projector defines the tautological line, and \\(P(x)-Q\\)
defines its orthogonal complement in the pulled-back bundle.

| Entry | Result |
| --- | --- |
| `Complex.Over` and `Real.Over` | Projectivization, tautological line, compactness, and Hausdorffness |
| `Projectors.Lines.Bundle` | Local projective charts from continuous orthonormal frames |
| `Projectors.Over.Complement.Split` | Bundle isomorphism between the pulled-back projector image and the sum of the tautological line and its orthogonal complement |
| `Complex.Over.Complement` and `Real.Over.Complement` | Classifying map of the rank-reduced complement |
| `Complex.Flags` and `Real.Flags` | Iterated projectivizations with an ordered list of tautological lines |
| `Complex.Flags.Splitting` and `Real.Flags.Splitting` | Indexed line bundles and the orthogonal decomposition of the pulled-back projector |
| `Complex.Flags.Splitting.For.External` and `Real.Flags.Splitting.For.External` | Bundle isomorphism to the iterated external direct sum of the indexed line bundles |
| `Incidence.BaseChange` | Maps under continuous base change, with the composition law |
| `ProductStep` and `BoxAttachment` | Lift a base cell against a fiber cell when a trivialization over the characteristic disk is supplied |
| `CellSequence.Native` and `CellSequence.fullType` | Convert a native finite CW complex to an attachment sequence and obtain finite CW type from such a sequence |
| `Complex.Over.FiniteCW` and `Real.Over.FiniteCW` | Finite CW type of projectivizations and the attachment sequences on their total spaces |
| `Complex.Flags.FiniteCW` and `Real.Flags.FiniteCW` | Finite CW type of flag towers by lifting the attachment sequence at every projectivization |
| `Complex.Flags.Cohomology` and `Real.Flags.Cohomology` | Injectivity of pullback along the flag projection over compact bases |
| `Complex.Over.Classes.Projective` | Integral complex projective bundle comparison, pullback retraction, and relation |
| `Real.Over.Classes.Projective` | Mod-two real projective bundle comparison, pullback retraction, and relation |
| `Complex.Over.Classes.Naturality` and `Real.Over.Classes.Naturality` | Naturality of tautological Euler powers and of the relative comparison |

For a complex bundle of rank \(r>0\) over a finite CW complex, the
comparison sends the summand indexed by \(i\) to the cup product of its
pullback with the \(i\)-th tautological Euler power, for \(0\leq i<r\).
The Euler class has degree two. `Projective.Relative` gives the comparison
for a pair, and `Projective.At` gives it in ordinary cohomology. The
exponent-zero summand gives a retraction of projection pullback. The inverse
comparison expresses the \(r\)-th power in the same basis.

For a real bundle of rank \(r>0\) over a finite CW complex, the same
construction uses mod-two coefficients and the Euler class has degree one.

The exponent-zero retraction also applies over compact bases. A finite
subcover of the bundle charts makes the comparison available at every
projective stage, and cohomological functoriality gives injectivity along
the whole flag projection.

Over the flag space, the continuous rank-one projectors give the line
bundles and sum to the pulled-back projector with pairwise orthogonal
ranges. `External.directSum` is the right-associated sum of those line
bundles in flag order, ending in the zero bundle. `External.isomorphism`
gives the linear bundle maps and both inverse laws, and
`External.homeomorphism` gives the resulting maps of total spaces.

Run the package checker from the repository root.

```sh
python3 scripts/check.py run --scope changed --package projective_bundle_cohomology --json
```

[Source](src/root.ref) · [C05 specification](../../../math/c05-projective-bundle.md)
