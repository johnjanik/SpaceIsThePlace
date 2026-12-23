# R05 amendment proposal · Classification by a pointed family

22 December 2026 · [R05](charts/r-05.md) · [Pilot 5](PILOT_05.md) · [review fixture](classif.json) · [executable checks](../../scripts/check_classif.py)

**Decision requested.** Admit an optional list of typed applications on a relation in a future additive schema revision. Review this first signature independently. This prototype is outside the app bundle. No freeze change, claim acceptance or live migration is implied.

## The square to check

Write M for the stack of elliptic curves and (U → M, e) for its tautological pointed family. On a test scheme S the classifying map f of (E → S, O) has a specified comparison

$$
(E,O) \xrightarrow{\alpha} (S\times_{f,M} U, f^*e).
$$

It must be an isomorphism over S taking O to the pulled-back section. Equivalently, the map to U and the structure map to S give a 2-Cartesian square with its specified 2-cell. E04 → E01 remains navigation. There is no evaluation map from M to one chosen elliptic curve.

The [moduli problem](https://stacks.math.columbia.edu/tag/072K) uses isomorphisms of pointed families. For any T → S, a point of the 2-pullback over T consists of a pointed family F/T, an identification with the restriction of E and a point of F. Transport the point using the identification. The inverse takes the restricted E with identity identification and the given point. The original identification gives the natural isomorphism back. This is compatible with further pullback and takes the marked section to the marked section. It explains the groupoid calculation behind the test. Neither an equation nor a successful finite test establishes descent for arbitrary families.

## Proposed application contract

An application ID is local to its parent edge. Resolve a record binding through the existing registry and a local term only in the declared scope. Each named role occurs once here. The order of named roles is immaterial. The two legs of a pullback are an ordered pair in this serialization. Reversing them would require transporting the named projections. The mathematical pullbacks are canonically isomorphic. Each step consumes earlier bindings, with no forward references. Require these signatures and keep the given witness with its scope.

| Step | Kind | Inputs | Output and obligation |
|---|---|---|---|
| universal | ET10.universal-family | classifier M, pointed problem | U → M with e, justified by the moduli problem |
| classify | ET10.classifying-map | base S, classifier M, pointed family E/S | f from S to M, CLM-0077 |
| restrict | ET09.base-change | ordered f and U → M | P/S with pulled-back section |
| identify | ET04.sameness-witness | E/S, P/S | α and inverse, SN02 in pointed elliptic curves over S |
| square | ET12.cartesian | f, universal projection, α, family and P | 2-Cartesian comparison, with the identification induced by the chosen chart lift |

CLM-0077 supports the classifying direction only. The other obligations are local witnesses for review. They have no independent approved claim IDs. Since 23 December 2026 CLM-0333 to CLM-0336 state them as proposed claims. Never apply these identifiers to another relation, derive a global identity from SN02, or infer a Cartesian property from commutation alone. A change of base requires a new scope and comparison. A failed witness blocks that application and its dependents. Omission of applications preserves legacy navigation and confers no inference.

## Executable scope

Use the [Weierstrass cover](https://stacks.math.columbia.edu/tag/072S) with a₁ = a₂ = a₃ = 0 over ℚ. The section is [0:1:0]. Pull back the homogeneous cubic by substituting the two coefficients at a lift of f. In the first test the lift uses (−16,0) and the source uses (−1,0). The diagonal projective change with scale 2 and weights (2,3,0) identifies the cubics over ℚ. The inverse scale is 1/2. Substitution multiplies the equation by 2⁶ and the discriminant by 2¹². A second example with both coefficients nonzero exercises weight six.

The test recomputes these identities over ℚ(√2), checks composition, and retains the distinct automorphisms with scales ±1. A different lift (−4,0) gives the same j but requires a fourth power equal to 4, impossible over ℚ by the 2-adic valuation. Scale √2 works after extension. The general short Weierstrass change fixing infinity has this scaling form in characteristic zero (Silverman, The Arithmetic of Elliptic Curves, III §1). A failed proposed scaling alone would not exclude other witnesses.

These are exact coefficient calculations on a chart. The code checks a concrete representative of the comparison. The general stack equivalence, coherence for arbitrary tests and the validity of the atlas itself remain mathematical inputs. For integration, add a dated freeze entry and schema changelog, register the reviewed signatures, validate references on live data, rerun the negative fixtures and check generated views. Roll back as one unit while retaining the legacy edge.
