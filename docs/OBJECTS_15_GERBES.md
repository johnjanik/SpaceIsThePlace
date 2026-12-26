# Higher classifying stacks and banded gerbes

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ST-IDs distinguish models of O15 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Fix a Grothendieck site with a terminal object and use its ∞-topos of sheaves of spaces. In the tables A denotes an abelian sheaf, regarded as a discrete group object. The Range lines of ST13 and ST14 treat other group objects and nonabelian bands. In the example of ST14 take the étale site of a complex scheme. No connection or differential refinement is implicit in ST13 and ST14. [ST26](OBJECTS_15_GERBES.md#st26) treats gerbes with connection on manifolds.

## ST13

**higher classifying stacks** · O15-013 · MSC2020 18N60 55P20 55N30

Iterated classifying object BⁿA · [T32](FAMILIES_31_45.md#t32) · [T34](FAMILIES_31_45.md#t34) · [T06](FAMILIES_01_15.md#t06)

**Range.** In general let G be a group object of an ∞-topos. BG is pointed and connected with loop object G, and B is an equivalence from group objects to pointed connected objects (Lurie). Map(T,BG) is the space of G-torsors over T, and the homotopy sheaves of BG are those of G shifted up by one. A crossed module ∂: H → P of sheaves of groups gives a 2-group G with π₁(BG) = coker ∂ and π₂(BG) = ker ∂. For a sheaf of groups N the crossed module N → Aut N gives π₁ = Out N and π₂ = Z(N), and this BG classifies the gerbes that are locally equivalent to BN, as in [ST14](OBJECTS_15_GERBES.md#st14). For nonabelian G the set H¹(T,G) is only a pointed set. B²G needs a group structure on BG. For a 2-group this is a braiding, and for a sheaf of ordinary groups it exists exactly if G is abelian. Complexes of abelian sheaves give further examples, as for gerbes with connection in [ST26](OBJECTS_15_GERBES.md#st26). The table keeps abelian A, for which all BⁿA exist.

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

**Range.** In general a gerbe on a site is a stack in groupoids that has objects locally and whose objects over a test are locally isomorphic. The automorphism sheaves of local objects, taken up to inner automorphisms, glue to its band L. For a global object x the gerbe is the stack of Aut(x)-torsors. If L is a single abelian sheaf A, as in the table, the classes form H²(X,A). For a nonabelian band the set H²(X,L) can be empty, and if it is not, H²(X,Z(L)) acts on it simply transitively (Giraud). Then several classes can have global objects. Over BΓ for a finite group Γ a gerbe with band a group N with an outer action is an extension 1 → N → E → Γ → 1, and a global object is a splitting. For N = Q₈, Γ = C₂ and the trivial outer action, Q₈ × C₂ and the central product of Q₈ with C₄ give two classes, and both split. Gerbes that are locally equivalent to BN are classified by the 2-group of [ST13](OBJECTS_15_GERBES.md#st13), and [ST26](OBJECTS_15_GERBES.md#st26) adds connections. The table keeps an abelian band.

| Principle | Model under review |
|---|---|
| Structure | A stack in groupoids which locally has objects and whose objects are locally isomorphic. A band identifies their automorphism sheaves compatibly with A. |
| Symmetry | For a chosen object, twisting by an A-torsor produces another. A global object neutralizes the gerbe. |
| Dimension | The gerbe has groupoid-valued tests. Degree two indexes its classification. In the finite étale example the relative algebraic dimension is zero. |
| Classification | Band-preserving equivalence classes correspond to H² of the base with coefficients in A. The neutral class has a global object. |
| Realization | For a line bundle L and r ≥ 2, take the μ_r-gerbe of rth roots of L with no chosen section of L. |

**G** An object over f:T → X consists of a line M on T and an isomorphism from its rth power to f*L. **T** A character of μ_r detects the band on a sheaf fiber even when there is no global root on the base. **Cn** A unitary character can supply a circle-valued cocycle on a suitable presentation for twisted convolution. **Sch** The Kummer sequence sends the class of L to the obstruction in H²(X,μ_r). Twisted sheaves retain the band action.

**Check.** On ℙ¹ over ℂ the line 𝒪(1) has local square roots. A global root would have degree 1/2. The square-root gerbe therefore has nonzero class and μ₂ automorphisms over every geometric point. In [ST19](OBJECTS_15_ORBIFOLDS.md#st19) a specified section restricts the nontrivial inertia to the marked divisor.

**References.** [Stacks Project, Gerbes](https://stacks.math.columbia.edu/tag/06NY), Giraud, *Cohomologie non abélienne*, and Lurie, [Higher Topos Theory](https://arxiv.org/abs/math/0608040), §7.2.2. The cohomology classification here fixes an abelian band. General nonabelian gerbes require additional conventions, which the Range line of ST14 states. See Breen, [Notes on 1- and 2-gerbes](https://arxiv.org/abs/math/0611317), and for principal ∞-bundles Nikolaus, Schreiber and Stevenson, [Principal ∞-bundles: general theory](https://arxiv.org/abs/1207.0248), J. Homotopy Relat. Struct. 10 (2015). Gerbes with connection go back to Brylinski, *Loop Spaces, Characteristic Classes and Geometric Quantization* (1993), and Murray, [Bundle gerbes](https://arxiv.org/abs/dg-ga/9407015), J. London Math. Soc. 54 (1996).

## ST26

**gerbes** · O15-014 · MSC2020 53C08 55R65

Gerbes with connection · [T32](FAMILIES_31_45.md#t32) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Let M be a smooth manifold and 𝒢 a gerbe on M with band the sheaf U(1) of smooth circle-valued functions, as in [ST14](OBJECTS_15_GERBES.md#st14). A connective structure assigns to each local object x a torsor Co(x) under the sheaf iΩ¹ of imaginary one-forms, compatibly with restriction and isomorphisms, such that an automorphism g of x acts on Co(x) by adding g⁻¹dg. A curving assigns to each ∇ ∈ Co(x) an imaginary two-form B(∇), compatibly with restriction and isomorphisms, with B(∇+a) = B(∇)+da. The three-form H = dB(∇) is then global and closed |
| Symmetry | An isomorphism is an equivalence of gerbes with a compatible isomorphism of the connective structures that respects the curvings. The automorphisms of a gerbe with connective structure and curving, up to 2-isomorphism, are the circle bundles with flat connection |
| Dimension | As a differentiable stack over M the gerbe has relative dimension −1, since its fiber is BU(1). The class has degree two in the hypercohomology of the Classification row, and the curvature H is a three-form |
| Classification | Isomorphism classes form the hypercohomology Ȟ²(M; U(1) → iΩ¹ → iΩ²), with d log as first map (Brylinski). It is the group of differential characters h of degree three of [PH18](CLASSIFIERS_08_GRAVITY.md#ph18), where exp(2πi h(Σ)) is the holonomy of the Realization row and H/(2πi) is the curvature of h. Forgetting connection and curving maps it onto H³(M;ℤ), and the kernel is iΩ²(M) modulo the closed forms with periods in 2πiℤ |
| Realization | For a closed oriented surface Σ and a smooth map φ: Σ → M the pullback gerbe has an object x, and the holonomy exp ∫_Σ B(∇) for ∇ ∈ Co(x) does not depend on the choices. Bundle gerbes of Murray with connection and curving give the same classes up to stable isomorphism |

**G** Over a test manifold T an object x with ∇ ∈ Co(x) gives the two-form B(∇) on T. Two such choices differ by a circle bundle with connection, whose curvature changes B(∇). **T** Twisted vector bundles of rank n, on which the band acts by scalars, exist only if n times the class in H³(M;ℤ) vanishes, since their determinant trivializes the nth power of the gerbe. No fiber functor is specified. **Cn** The underlying gerbe determines a continuous trace algebra over M with Dixmier–Douady class in H³(M;ℤ), up to Morita equivalence. It retains neither the connective structure nor the curving. **Sch** The complex U(1) → iΩ¹ → iΩ² satisfies descent for open covers, so gerbes with connective structure and curving form a 2-stack on the site of manifolds.

**Cocycles.** On a good open cover {Uᵢ} choose objects xᵢ, isomorphisms xⱼ → xᵢ over Uᵢⱼ and ∇ᵢ ∈ Co(xᵢ). On triple overlaps the isomorphisms differ by gᵢⱼₖ: Uᵢⱼₖ → U(1), the connections give imaginary one-forms Aᵢⱼ with Aⱼₖ − Aᵢₖ + Aᵢⱼ = gᵢⱼₖ⁻¹dgᵢⱼₖ, and the curvings give two-forms Bᵢ = B(∇ᵢ) with Bⱼ − Bᵢ = dAᵢⱼ. Then H = dBᵢ on each Uᵢ, and (g,A,B) is a Čech cocycle of the complex of the Classification row.

**Higher degrees.** The complex U(1) → iΩ¹ → ⋯ → iΩⁿ⁺¹ classifies n-gerbes with connection, the differential characters of degree n+2. For n = 2 these are the 2-gerbes with connection, with the characters of degree four used in [PH18](CLASSIFIERS_08_GRAVITY.md#ph18), and bundle 2-gerbes of Stevenson give them. Breen and Messing define connections on gerbes with nonabelian band, which this section does not treat.

**Evidence.** Brylinski, *Loop Spaces, Characteristic Classes and Geometric Quantization* (1993), for connective structures, curvings and Deligne cohomology. Murray, [Bundle gerbes](https://arxiv.org/abs/dg-ga/9407015) (1996), and Murray and Stevenson, [Bundle gerbes: stable isomorphism and local theory](https://arxiv.org/abs/math/9908135) (2000). Cheeger and Simons, *Differential characters and geometric invariants* (1985). Stevenson, [Bundle 2-gerbes](https://arxiv.org/abs/math/0106018) (2004). Breen and Messing, [Differential geometry of gerbes](https://arxiv.org/abs/math/0106083) (2005).

**Check.** Glue S³ from two balls D₊ and D₋ along a neighborhood of S², and take the gerbe that is trivial on each ball with transition the circle bundle of degree k on S². With a connection of curvature F on that bundle choose curvings B₊ and B₋ with B₊ − B₋ = F on the overlap. By Stokes ∫ H over S³ is ∫ (B₊ − B₋) over S², which is ∫ F = ±2πik. For k ≠ 0 there is no global B with H = dB, since then ∫ H over S³ would vanish. For k = 1 this is the basic gerbe on S³ = SU(2).
