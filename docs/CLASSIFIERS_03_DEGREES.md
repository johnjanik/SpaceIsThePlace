# Q03 · Cohomological bounds, truncation and degree

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ZD records give a dimension convention, its inputs and the permissible Z-axis comparison. The first MSC2020 code is primary. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Each placement is local to its stated hypotheses.

A cohomological dimension asks for vanishing above a bound across a specified class of coefficients. An index labels a group in a calculation. Record the functor and coefficients even when the same integer appears in both roles.

## ZD06

**Cohomological — Groups, sheaves and Galois groups** · Q03-006 · MSC2020 20J06 18G20

Discrete group cohomological dimension over R · [T06](FAMILIES_01_15.md#t06) · [T45](FAMILIES_31_45.md#t45)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a discrete group G and a nonzero commutative coefficient ring R |
| Symmetry | Group isomorphism preserves the result for fixed R |
| Dimension | Use the projective dimension of the trivial R[G]-module R |
| Classification | Equivalently take the least nonnegative d above which Hⁱ(G,M) vanishes for all modules M. Use infinity if unbounded |
| Realization | A projective resolution computes these derived invariants |

**G** One nonzero group witnesses a lower bound. An upper bound needs all allowed modules. **T** The trivial representation is the tensor unit. **Cn** No Hilbert completion is part of this definition. **Sch** Resolve the invariants functor in modules.

**Placement.** Record group and coefficient ring together. Do not infer an upper bound from one module.

**Loss.** Forgetting the ring conceals torsion effects.

**Check.** The cyclic group of order p has dimension zero over ℚ by averaging. Over 𝔽_p its periodic resolution gives nonzero cohomology with trivial coefficients in every degree.

## ZD18

**Cohomological — Groups, sheaves and Galois groups** · Q03-006 · MSC2020 55N30 18F20 18G20

Cohomological dimension of global sections · [T33](FAMILIES_31_45.md#t33) · [T45](FAMILIES_31_45.md#t45)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a space or site and the category of abelian sheaves |
| Symmetry | Equivalences of topoi preserve the derived global sections problem |
| Dimension | Use the least nonnegative bound d for vanishing of Hⁱ(X,F) for all i>d and all such F, or infinity |
| Classification | Specify any smaller coefficient class separately |
| Realization | Derived global sections give individual cohomology groups |

**G** Test sheaves, including nonconstant ones, on the chosen topology. **T** A monoidal structure alone gives no vanishing bound. **Cn** No operator realization assumed. **Sch** Changing sites can change the derived global sections functor.

**Placement.** Attach the bound to the site and functor. A lower bound remains a bound.

**Loss.** Restricting to a single constant sheaf may miss higher cohomology.

**Check.** Global sections on a point are exact. On the circle the constant integer sheaf has H¹ equal to ℤ, proving at least one without asserting the upper bound from that test.

## ZD19

**Cohomological — Groups, sheaves and Galois groups** · Q03-006 · MSC2020 12G10 20E18

Continuous ℓ-cohomological dimension · [T27](FAMILIES_16_30.md#t27) · [T33](FAMILIES_31_45.md#t33)

| Principle | Dimension convention |
|---|---|
| Structure | Take the profinite absolute Galois group of a field and discrete ℓ-primary torsion modules with continuous action |
| Symmetry | Changing the separable closure preserves the invariant |
| Dimension | Take the supremum, possibly infinite, of the nonvanishing degrees of continuous cohomology over all such modules |
| Classification | Use the ordinary ℓ-cohomological dimension with this torsion convention |
| Realization | For a finite field the Galois group is procyclic, isomorphic to the profinite completion of ℤ |

**G** Nonzero continuous homomorphisms to ℤ/ℓ give nonzero first cohomology with trivial action. **T** Finite coefficient systems include tensor powers of finite characters. **Cn** No operator topology replaces continuity of the action. **Sch** The field’s small étale topos realizes discrete continuous Galois modules.

**Placement.** Name the prime and the continuity convention. Separate this invariant from Krull dimension and from an individual étale cohomology group.

**Loss.** Dropping the profinite topology changes the cochain problem.

**Check.** The finite-field group has dimension one at ℓ. Its prime-to-ℓ factor has exact invariants here, and the pro-ℓ factor ℤ_ℓ has the length-one completed resolution by generator minus one. The spectrum of the field has Krull dimension zero.

## ZD14

**Homotopy truncation and cohomological degree — Higher groupoids, spectra, derived categories (not geometric dimension)** · Q03-014 · MSC2020 55S45 55P20 18N60

Homotopy truncation of spaces · [T06](FAMILIES_01_15.md#t06) · [T34](FAMILIES_31_45.md#t34)

| Principle | Dimension convention |
|---|---|
| Structure | For n ≥ 0 require vanishing of all homotopy groups above n at every base point |
| Symmetry | Weak equivalences preserve truncation |
| Dimension | Record an upper bound n or the least level when known. With negative conventions a proposition is −1-truncated and a contractible space is −2-truncated |
| Classification | Postnikov truncation is universal for maps to n-truncated spaces |
| Realization | A nontrivial discrete group G gives a connected 1-type BG |

**G** Maps from pointed spheres detect homotopy groups. **T** No tensor product is required. **Cn** No spectral operator is specified. **Sch** Truncation removes higher homotopy information.

**Placement.** Use a homotopy-level display labelled exact or upper bound. Distinguish algebraic stack dimension in ZD08.

**Loss.** The bound cannot recover lower groups or their extension data.

**Check.** K(ℤ,2) has exact truncation level two and a model ℂP^∞ with cells in unbounded dimensions. A point is also 2-truncated but has lower minimal level.

## ZD23

**Homotopy truncation and cohomological degree — Higher groupoids, spectra, derived categories (not geometric dimension)** · Q03-014 · MSC2020 18G80 55P42

Derived and spectral indexing · [T34](FAMILIES_31_45.md#t34) · [T06](FAMILIES_01_15.md#t06)

| Principle | Dimension convention |
|---|---|
| Structure | Use cochain differentials of degree +1 and stable homotopy groups indexed by integers |
| Symmetry | Quasi-isomorphisms preserve cohomology in each degree |
| Dimension | The shift convention is Hⁱ(K[r])=Hⁱ⁺ʳ(K). Suspension gives πᵢ(ΣE)=πᵢ₋₁(E) |
| Classification | A cohomological degree, range of nonzero degrees and vector dimension are three separate fields |
| Realization | The Eilenberg–Mac Lane spectrum of an abelian group has that group in stable degree zero |

**G** Maps out of shifted units probe individual degrees. **T** Degrees add in the graded tensor convention. **Cn** Operator spectra have a separate meaning. **Sch** The chosen t-structure supplies truncation functors.

**Placement.** Use signed degree only on the named grading. Neither shift computes a negative or positive spatial dimension.

**Loss.** A list of ranks omits maps and extension data.

**Check.** For a five-dimensional vector space V in degree zero, V[2] has dimension five in degree −2. The suspension squared of Hℤ has ℤ in stable degree +2.

**Sources.** Brown, *Cohomology of Groups*, chapter VIII, Serre, *Galois Cohomology*, chapter I, Godement, *Topologie algébrique et théorie des faisceaux*, and Lurie, *Higher Topos Theory*, §5.5.6.
