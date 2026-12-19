# Higher classifying stacks and banded gerbes

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ST-IDs distinguish models of O15 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Fix a Grothendieck site with a terminal object and use its ∞-topos of sheaves of spaces. A denotes an abelian sheaf, regarded as a discrete group object. In the example of ST14 take the étale site of a complex scheme. No connection or differential refinement is implicit.

## ST13

**higher classifying stacks** · O15-013 · MSC2020 18N60 55P20 55N30

Iterated classifying object BⁿA · [T32](FAMILIES_31_45.md#t32) · [T34](FAMILIES_31_45.md#t34) · [T06](FAMILIES_01_15.md#t06)

| Principle | Model under review |
|---|---|
| Structure | Starting with A take n successive deloopings for n ≥ 1. The result is the internal Eilenberg–Mac Lane object K(A,n). |
| Symmetry | Looping once at the base section recovers Bⁿ⁻¹A and looping n times recovers A. |
| Dimension | The only nonzero positive homotopy sheaf is A in degree n. This counts homotopical degree. The space of sections can have lower homotopy groups. |
| Classification | For a representable test T on a subcanonical site, components of the mapping space into BⁿA give sheaf cohomology Hⁿ(T,A). |
| Realization | BA classifies torsors and B²A classifies A-banded gerbes. In spaces compare [D04](OBJECTS_03_CLASSIFIERS.md#d04). |

**G** Pulling back along T′ → T transports the entire space of cocycles and equivalences. **T** Delooping requires group structure. Recovering an affine group by tensor automorphisms is a separate construction. **Cn** A unitary twist needs extra coefficient and realization choices. **Sch** Descent keeps coherent homotopies between gluing data.

**Check.** At the trivial object of Map(T,B²A), the group of automorphisms up to higher arrows is H¹(T,A) and the group of automorphisms of the identity arrow is H⁰(T,A). Keeping only H² loses both.

## ST14

**gerbes** · O15-014 · MSC2020 18F20 14F20

Gerbe banded by an abelian sheaf A · [T32](FAMILIES_31_45.md#t32) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | A stack in groupoids which locally has objects and whose objects are locally isomorphic. A band identifies their automorphism sheaves compatibly with A. |
| Symmetry | For a chosen object, twisting by an A-torsor produces another. A global object neutralizes the gerbe. |
| Dimension | The gerbe has groupoid-valued tests. Degree two indexes its classification. In the finite étale example the relative algebraic dimension is zero. |
| Classification | Band-preserving equivalence classes correspond to H² of the base with coefficients in A. The neutral class has a global object. |
| Realization | For a line bundle L and r ≥ 2, take the μ_r-gerbe of rth roots of L with no chosen section of L. |

**G** An object over f:T → X consists of a line M on T and an isomorphism from its rth power to f*L. **T** A character of μ_r detects the band on a sheaf fiber even when there is no global root on the base. **Cn** A unitary character can supply a circle-valued cocycle on a suitable presentation for twisted convolution. **Sch** The Kummer sequence sends the class of L to the obstruction in H²(X,μ_r). Twisted sheaves retain the band action.

**Check.** On ℙ¹ over ℂ the line 𝒪(1) has local square roots. A global root would have degree 1/2. The square-root gerbe therefore has nonzero class and μ₂ automorphisms over every geometric point. In [ST19](OBJECTS_15_ORBIFOLDS.md#st19) a specified section restricts the nontrivial inertia to the marked divisor.

**References.** [Stacks Project, Gerbes](https://stacks.math.columbia.edu/tag/06NY), Giraud, *Cohomologie non abélienne*, and Lurie, [Higher Topos Theory](https://arxiv.org/abs/math/0608040), §7.2.2. The cohomology classification here fixes an abelian band. General nonabelian gerbes require additional conventions.
