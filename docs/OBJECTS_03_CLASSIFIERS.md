# D04–D06 and D10 · Representing spaces and Postnikov towers

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

D-IDs identify the mathematical models. O-IDs index the source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. All comparisons use the stated hypotheses.

## D04

**Eilenberg--Mac Lane spaces** · O03-004 · MSC2020 55P20 55N10

Eilenberg–Mac Lane spaces K(A,n) · [T06](FAMILIES_01_15.md#t06) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Fix abelian A and n ≥ 1. Use a connected pointed CW model with πₙ identified with A and other positive homotopy groups zero. For n=0 take discrete A |
| Symmetry | For n ≥ 1 based self-equivalence classes form Aut(A) |
| Dimension | Homotopy degree n. A point suffices when A is trivial |
| Classification | For CW X, unbased homotopy classes [X,K(A,n)] correspond naturally to ordinary Hⁿ(X,A) with constant coefficients |
| Realization | The identity represents a universal class. Pullback along a representing map gives the class on X |

**G** The representing object is unique up to homotopy equivalence. **T** No tensor fiber functor implicit in representability. **Cn** An operator algebra realization would need an additional model. **Sch** The spaces assemble into the Eilenberg–Mac Lane spectrum HA in [D07](OBJECTS_03_STABLE.md#d07).

**Check.** K(ℤ,1) can be a circle. A map of degree m pulls the generator of H¹ back to m times that generator. K(ℤ,2) can be infinite complex projective space, whose cells occur in arbitrarily high dimensions.

## D05

**classifying spaces** · O03-005 · MSC2020 55R35 55P20

Topological classifying space of a discrete group · [T06](FAMILIES_01_15.md#t06) · [T23](FAMILIES_16_30.md#t23)

**Range.** In general a classifying space of a contravariant homotopy functor F from CW complexes to sets is a CW complex B with a class u in F(B) such that f ↦ f*u is a bijection [X,B] → F(X) for every CW complex X. It is unique up to homotopy equivalence. Brown's theorem gives one on pointed connected complexes with pointed maps if F satisfies the wedge and Mayer–Vietoris axioms. When F(X) is the set of isomorphism classes of principal G-bundles, B is BG up to weak equivalence, for every topological group G as in [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06). The classifying space of a small category or a monoid is the realization of its nerve, see [D10](OBJECTS_03_CLASSIFIERS.md#d10). For a discrete group the two definitions agree. The table takes G discrete. Its Classification row holds for every G. For other groups BG need not be a 1-type or a K(G,1), and Aut(G) need not count the based self-equivalences: BU(1) is a K(ℤ,2), and Bℝ is contractible although Aut(ℝ) is the group of nonzero real numbers.

| Principle | Model under review |
|---|---|
| Structure | For a small discrete group G realize the nerve of its one-object groupoid. Group homomorphisms induce maps of classifying spaces |
| Symmetry | Based self-equivalence classes give Aut(G), unbased classes give Out(G) |
| Dimension | Connected 1-type even if its cellular model is infinite-dimensional |
| Classification | For CW X, [X,BG] classifies principal G-bundles up to isomorphism by pullback from the contractible universal total space EG |
| Realization | BG is K(G,1), also for nonabelian G. Only the abelian case here uses D04 ordinary cohomology |

**G** The test variable X enters contravariantly. **T** A linear local system on BG gives a representation after choosing a fiber. **Cn** The group C*-algebra uses G and a completion convention. **Sch** Local systems on the groupoid encode coherent actions.

**Check.** For G of order two, take infinite real projective space. The antipodal double cover on a circle and the trivial cover give two classes, distinguished by monodromy. Compare topological B01 and algebraic B02 in [Dimensions](DIMENSIONS.md).

## D06

**Postnikov towers** · O03-006 · MSC2020 55S45 55P20

Postnikov truncation tower · [T06](FAMILIES_01_15.md#t06) · [T34](FAMILIES_31_45.md#t34)

**Range.** In general every space X has universal maps X → PₙX to n-truncated spaces as in [ZD14](CLASSIFIERS_03_DEGREES.md#zd14), and they form its tower. P₀X is the set π₀X and P₁X is the classifying space of the fundamental groupoid. For n ≥ 2 the homotopy fiber of PₙX → Pₙ₋₁X over the image of x is K(πₙ(X,x),n). These groups form a local system on Pₙ₋₁X, and the stage is classified by a k-invariant in Hⁿ⁺¹(Pₙ₋₁X,πₙX) with local coefficients, defined in [D03](OBJECTS_03_INVARIANTS.md#d03) for connected X. For connected X the stages n ≥ 2 can be chosen as principal fibrations exactly when π₁ acts trivially on every πₙ with n ≥ 2. The real projective plane needs the twist: π₁ = ℤ/2 acts by −1 on π₂ = ℤ, and the k-invariant is the nonzero element of H³(ℝP^∞,ℤ⁻) = ℤ/2 with twisted integers ℤ⁻, while H³(ℝP^∞,ℤ) = 0. The map from X to the homotopy limit of its tower is a weak equivalence for every X. The table takes X pointed and simply connected, where the local systems are constant and P₁X is a point.

| Principle | Model under review |
|---|---|
| Structure | Pointed simply connected CW types X with functorial truncations PₙX retaining πᵢ for i ≤ n and killing higher groups. Use maps of towers up to coherence |
| Symmetry | Self-equivalences must respect the attaching classes under the induced coefficient changes |
| Dimension | Stage n records a homotopy cutoff. It does not bound the cell dimensions |
| Classification | For n ≥ 2, the extension over Pₙ₋₁X has fiber K(πₙX,n) and is classified with fixed identifications by a k-invariant in Hⁿ⁺¹(Pₙ₋₁X,πₙX) |
| Realization | X maps equivalently to the homotopy limit of its tower in spaces |

**G** Maps from X to n-truncated types factor through PₙX with the mapping-space universal property. **T** Simple connectivity removes ordinary π₁ twisting in this model. **Cn** No operator completion chosen. **Sch** Convergence here concerns spaces. General sheaf settings require independent checks.

**Check.** For S² the first stage is contractible and the second is K(ℤ,2). The third retains π₃(S²)=ℤ. Its extension cannot split as a product since P₃S² has vanishing H³ with integral coefficients while K(ℤ,3) contributes ℤ to the product. The map to P₃ is 4-connected, giving agreement through degree three.

**Evidence.** Hatcher, [*Algebraic Topology*, Ch. 4](https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf), Theorem 4.57 and the sections on Postnikov towers and obstruction theory. For D05 see [Ch. 1](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf), §§1.3 and 1.B. For spaces with nontrivial fundamental group the k-invariants have local coefficients, see Robinson, *Moore–Postnikov systems for non-simple fibrations* (1972). Hatcher's Theorem 4.69 says when a tower of principal fibrations exists.

## D10

**classifying spaces** · O03-005 · MSC2020 55R35 18N50 18B40

Classifying space of a small category or a monoid · [T06](FAMILIES_01_15.md#t06) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | BC is the geometric realization of the nerve of a small category C. A functor gives a map, and a natural transformation gives a homotopy between the maps of its two functors. A monoid M is a category with one object, and BM is its classifying space |
| Symmetry | An equivalence of categories, or a functor with an adjoint, gives a homotopy equivalence. The spaces BC and BCᵒᵖ are homeomorphic |
| Dimension | The n-cells are the strings of n composable arrows without identities. For a monoid with an element m ≠ 1 the strings (m,…,m) give cells in every dimension, even when BM is homotopy equivalent to a circle |
| Classification | π₁(BC,x) is the automorphism group of x after all arrows are inverted. Covering spaces of BC correspond to the functors from C to sets that send every arrow to a bijection. For CW X the set [X,BC] corresponds to concordance classes of sheaves of C-sets on X with representable stalks, where a C-set is a contravariant functor from C to sets |
| Realization | The order complex of a poset is the case of a thin category. Every CW complex is homotopy equivalent to BC for a poset C, and every connected one to BM for a discrete monoid M |

**G** Functors from the ordered sets [n] to C are the n-simplices of the nerve. **T** Local systems of vector spaces on BC are the functors from C to vector spaces that invert every arrow, and they are closed under tensor products. **Cn** The monoid algebras ℂ[t] of ℕ and ℂ[t,t⁻¹] of ℤ differ, although Bℕ and Bℤ are homotopy equivalent. **Sch** Derived limits over C accept every diagram of coefficients. For diagrams that invert all arrows they give the cohomology of BC with local coefficients.

**Evidence.** Segal, *Classifying spaces and spectral sequences* (1968), Quillen, *Higher algebraic K-theory I* (1973), §1, on natural transformations, adjoint functors and coverings, Weiss, [What does the classifying space of a category classify?](https://projecteuclid.org/euclid.hha/1139839512) (2005), on concordance classes, and McDuff, *On the classifying spaces of discrete monoids* (1979), on connected homotopy types. For a topological category or monoid one realizes the simplicial space of composable strings, and the usual homotopy statements ask that the identities are included by a closed cofibration. For a topological group with this property the result is homotopy equivalent to the BG of [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06), see tom Dieck, *On the homotopy type of classifying spaces* (1974). For such a monoid M the map M → ΩBM is a weak equivalence exactly when π₀(M) is a group, see McDuff and Segal, *Homology fibrations and the group-completion theorem* (1976).

**Loss.** BC forgets the direction of arrows. The monoids ℕ and ℤ both give a circle, and every category with an initial or a terminal object gives a contractible space.

**Check.** Let M = {1,e} with e² = e. The element e is a natural transformation from the identity functor of M to the functor that sends both elements to 1, because em = e for both m. So BM is contractible. The group of order two also has one cell in each dimension and gives ℝP^∞. In the normalized chains the boundary of the 2-cell is once the 1-cell for M and twice the 1-cell for the group.
