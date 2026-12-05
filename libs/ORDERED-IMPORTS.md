# Ordered import migration in awase

This migration starts at the libraries revision `cef39a0a116c086eea52877e6097be4541e205ac` pinned by `ref-type-awase` at `bfe490287f8516e83963d1a6852a07855a59e5dd`. The checker baseline is `41b8d988a0c61aefda46c46bad62fae6ea50a96b`. Use the checker submodule in the local awase integration branch. It contains the separate fix for macro visibility in generated structure-definition scopes.

## Migration classes

The pinned tree has 14,186 tracked library source files. A line-based inventory found 86,327 import command lines in 12,606 files and 6,289 use command lines in 3,200 files. It also found 23,459 lines mentioning the old explicit root or parent paths. Among lines other than import or use command lines, 15,881 match the empty application followed by a member selector and 45,026 match the start of a named application. The latter two counts are search leads. They overlap, include comments and multiline openings, and do not determine which arguments are fixed by the enclosing module.

| Shape | Migrated example |
| --- | --- |
| Fixed module arguments and macro selection | `List.Mapping.Composition.Prop` opens Equality and selects its congruence macro. The three carrier parameters remain in their original modules. |
| Imported instances inherited by nested declarations | `Natural.Whiskering.Context.Laws` inherits the Functor and Operations instances from its declaration scope. `Kan.Along.Prop` specializes the already imported Natural Isomorphism with the categories captured by `Along`. |
| Local declaration used as a module argument | `List.Splits` keeps its original nominal `Split` type. The former `All[A := Split]` and `All.Mapping[B := Split]` applications become term arguments to the shared `AllPredicates` definitions. `All(A)` and its `Mapping(B)` continue to expose the specialized theorem signatures. |
| Proof-local arguments | `Distinct.Cover` replaces `Step[head := head, tail := tail, selected := selected].existence` with `stepExistence head tail selected`. The proof still constructs the same dependent choice in its induction step. |
| Program implementations declared before a late import | Bool correspondence bundles use ordinary definitions for the same six programs, specifications, and coherence proofs. The named implementation children forward to those definitions. |

The Bool-based classical proofs moved from `std.Logic.Classical` to `std.Data.Bool.Classical`, where the Bool laws precede them. Existing source references to the old package path were redirected mechanically. The move keeps the original proof and the same Bool carrier. The generic relation predicates used by the Nat arithmetic proofs live with the relation definitions, so arithmetic can import them without depending on the later Pair operations.

## Verification

From the libraries submodule of the joint checkout, use the release binary from the checker submodule.

```sh
python3 scripts/check_ordered_imports.py ../ref-type/target/release/cli /tmp/ordered-import-checks
```

The harness copies the selected files and original package manifests into new directories. Its projection keeps the checked proof bodies and prunes external declarations for modules outside the two selected package slices. It copies and runs the regular `scripts/check.py` driver, including enumeration, the captured source snapshot, cache lookup, and coverage validation. It adds type queries only to the disposable sources and compares their output across processes. The harness also checks both packages together, rewrites the external whiskering laws inline in a second projection, and compares the focused and whole results across the two layouts. A wrong local argument in the cover induction step must produce the same diagnostic with a populated cache and with an empty cache.

The projected workspace verified 76 module paths in both layouts. These are the focused results from the external layout. Runs after list composition share the same cache.

| Focused scope | Verified paths | Fresh steps on first run | Fresh steps on repeat | Typed imports on repeat |
| --- | ---: | ---: | ---: | ---: |
| List mapping composition | 17 | 180 | 0 | 60 |
| Distinct-list cover | 22 | 101 | 0 | 81 |
| List partition bounds | 21 | 112 | 0 | 81 |
| Whiskering laws | 65 | 296 | 0 | 29 |
| Kan extension uniqueness | 67 | 136 | 105 | 29 |

The unchanged `Kan.Along.Prop` run still performs fresh local work. Scope assembly reports a duplicate relocated map key and the checker checks from source while restoring the complete `std` prerequisite. The harness verifies the accepted types, coverage, and observed typed reuse for that path.

## Remaining migration

The complete awase libraries tree still fails enumeration with this checker. The focused list command still encountered 43 parse diagnostics during enumeration. For example, `std.Logic.Rel` and `std.Logic.Rel.QuotientOf` still have legacy openings and the remainder of `std` includes further late imports and term-local applications. Mechanical opening conversions must keep aliases in source order and make module selection explicit. Some old paths require a separate provider in an earlier scope. Indexed nominal types require a design that preserves their identity and dependent projections. In `ProjectiveResolution`, this applies to the induced submodule bundle and to the later differential and projectivity helpers. The projection does not claim verification of these deferred scopes or of the remaining packages.
