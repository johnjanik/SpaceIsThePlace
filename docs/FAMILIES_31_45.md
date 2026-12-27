# T31–T45 · Descent, observables and reconstruction

[Matrix](COVERAGE_MATRIX.md) · [Review rules](ONTOLOGY.md) · [Manuscript, master families](SpaceIsThePlace.tex) · Draft, 2026-12-19

Each T-ID indexes an overlapping family. Where a line named Range stands above a table, it defines the wider class for which the family stands, and the table works one model of it. The chosen model fixes the scope of the primary MSC2020 code and any secondary codes. A model can use only the invertible maps. The dimension refers to that model. A comparison is limited to its stated hypotheses. For the language notes, G uses test objects, T uses tensor reconstruction, Cn uses observables and Sch uses categorical coefficients. “Open” means unassessed here. Examples are local to their family, with no automatic approval or propagation of codes to other records.

## T31

**Logarithmic geometry** · MSC2020 14A21 14D06

**Range.** In general a log structure on a space X is a sheaf of commutative monoids M with a homomorphism to (𝒪_X,·) that is bijective over the units. [DG04](OBJECTS_14_LOG.md#dg04) defines it for schemes, with the conditions fine and saturated, [DG05](OBJECTS_14_LOG.md#dg05) for algebraic stacks, [DG08](OBJECTS_14_LOG.md#dg08) for analytic spaces. [DG06](OBJECTS_14_CONES.md#dg06) and [DG15](OBJECTS_14_CONES.md#dg15) define Kato fans and Artin fans, which keep the combinatorial part. A boundary D in a smooth X gives the M of all functions that are invertible off D. Other log structures exist: on Spec k the monoid k× × ℕ with (a,n) ↦ a·0ⁿ comes from no boundary. It is the restriction of the marked affine line to its marked point. A degeneration is a flat family over a base with a marked point ([DG14](OBJECTS_14_LOG.md#dg14)). Its fiber over the marked point can be singular, as xy=0 in the family xy=t, and with the markings t=0 and xy=0 the map is log smooth. Fiber products of log schemes depend on the conditions fine and saturated. The table keeps fine saturated log schemes.

| Principle | Working scope |
|---|---|
| Structure | Fine saturated log schemes and log morphisms. A smooth pair with normal crossings boundary gives the divisorial example |
| Symmetry | Scheme automorphisms together with a compatible isomorphism of log monoids |
| Dimension | Underlying Krull dimension and characteristic monoid rank are separate |
| Classification | Compare the structure map from the log monoid to the multiplicative structure sheaf, including units |
| Realization | Forgetting log structure loses boundary data. On a smooth curve a marked point has characteristic rank one |

**G** Log points probe boundary contact. **T** Monodromy needs coefficients. **Cn** Operator model open. **Sch** Log étale sheaves use log covers.

## T32

**Groupoid and stack geometry** · MSC2020 14D23 22A22

**Range.** In general a groupoid is a small category with invertible arrows ([ST01](OBJECTS_15_GROUPOIDS.md#st01)), possibly with a smooth structure ([ST02](OBJECTS_15_GROUPOIDS.md#st02)), a topology or a measure ([OS22](OBJECTS_20_FACTORS.md#os22)). A stack assigns groupoids to the tests of a site, and objects and arrows glue ([PR10](CLASSIFIERS_05_DESCENT.md#pr10)). Equivalent stacks are the same, and Morita equivalent smooth or topological groupoids present the same stack. Manifolds as tests give differentiable stacks ([ST04](OBJECTS_15_GROUPOIDS.md#st04)) and orbifolds ([L13](OBJECTS_04_FOLIATIONS.md#l13)), schemes give algebraic stacks ([ST05](OBJECTS_15_ALGEBRAIC.md#st05)), perfectoid spaces v-stacks ([Z09](OBJECTS_13_DESCENT.md#z09)). [ST14](OBJECTS_15_GERBES.md#st14) defines gerbes and [MD23](OBJECTS_17_FUNCTORS.md#md23) the moduli spaces of a stack. The powers of an irrational rotation of the circle act freely. Their groupoid is equivalent to the set of orbits and, with its topology, Morita equivalent to no topological space. The table keeps algebraic stacks for the fppf topology.

| Principle | Working scope |
|---|---|
| Structure | Algebraic stacks on the fppf site with 1-morphisms and 2-isomorphisms. Topological groupoids require a different site |
| Symmetry | Inertia retains automorphisms at each object |
| Dimension | For a smooth group acting on a pure dimensional variety over a field, quotient stack dimension is dim X−dim G |
| Classification | Compare stacks by equivalence, allowing different presenting groupoids |
| Realization | Passing to orbit classes discards inertia, see B02 and S03 in their respective sites |

**G** Test schemes return groupoids. **T** Representations of G give bundles on BG. **Cn** Groupoid algebras require an analytic presentation. **Sch** Descent from an atlas organizes coefficients.

## T33

**Topos geometry** · MSC2020 18F10 18B25

**Range.** In general a site is a category with a Grothendieck topology ([SX40](SUPPLEMENTAL_01_DESCENT.md#sx40)). A sheaf on it is a contravariant functor to sets with unique gluing of matching sections over a cover ([ST15](OBJECTS_15_TOPOI.md#st15)). It can stand for a space, as in [Y12](OBJECTS_10_LIMITS.md#y12). A Grothendieck topos is a category equivalent to all sheaves of sets on a small site ([ST16](OBJECTS_15_TOPOI.md#st16)). Maps are geometric morphisms, and equivalent topoi are the same. An elementary topos ([ST20](OBJECTS_15_TOPOI.md#st20)) has finite limits, exponentials and a subobject classifier. Every Grothendieck topos is one, and the finite sets form one that is not Grothendieck. Sheaves of spaces form ∞-topoi ([ST17](OBJECTS_15_TOPOI.md#st17)), and descent for groupoids gives stacks ([T32](FAMILIES_31_45.md#t32)). The subterminal objects of a Grothendieck topos are the opens of a locale ([P21](OBJECTS_02_LOCALES.md#p21)), which does not determine the topos: for a group G ≠ 1 the sets with an action of G have two, like sheaves on a point. The table keeps Grothendieck topoi.

| Principle | Working scope |
|---|---|
| Structure | Grothendieck topoi and geometric morphisms with left exact left adjoint inverse image |
| Symmetry | Geometric autoequivalences |
| Dimension | Cohomological dimension depends on the coefficient setting |
| Classification | Different sites can present equivalent sheaf categories |
| Realization | A space gives its sheaf topos. Subterminal objects recover opens |

**G** Generalized points are geometric morphisms into the topos. **T** No neutral fiber functor assumed. **Cn** No operator algebra specified. **Sch** Higher sheaves require a choice of enhancement.

## T34

**Higher and derived geometry** · MSC2020 14A30 18N60

**Range.** In general the objects form an ∞-category. Two objects have a space of maps. Its paths and their homotopies are the higher morphisms, and sameness is equivalence. Spaces up to weak homotopy equivalence ([D01](OBJECTS_03_INVARIANTS.md#d01)), also as ∞-groupoids ([D09](OBJECTS_03_STABLE.md#d09)), are one example, spectra ([D07](OBJECTS_03_STABLE.md#d07)) a stable one. Derived schemes ([DC01](OBJECTS_16_DERIVED.md#dc01)) and derived stacks ([DC02](OBJECTS_16_DERIVED.md#dc02)) use simplicial commutative rings, spectral schemes ([DC03](OBJECTS_16_SPECTRAL.md#dc03)) and stacks ([DC04](OBJECTS_16_SPECTRAL.md#dc04)) connective E∞-rings. [ST17](OBJECTS_15_TOPOI.md#st17) defines ∞-topoi and [DC06](OBJECTS_16_DERIVED.md#dc06) derived categories. The derived intersection of closed subschemes Y and Z of X has the homotopy sheaves Torᵢ(𝒪_Y,𝒪_Z) over 𝒪_X. The Classification row needs affine objects, since ℙ¹ over a ring k ≠ 0 and Spec k have the same derived functions k. The two kinds of rings give the same theory over ℚ-algebras and different ones over ℤ. The table keeps affine derived schemes.

| Principle | Working scope |
|---|---|
| Structure | Derived affine schemes opposite to simplicial commutative k-algebras up to homotopy, k a commutative ring |
| Symmetry | Space of self-equivalences |
| Dimension | Classical truncation dimension differs from Tor degrees |
| Classification | Equivalence of representing derived algebras, beyond π₀ |
| Realization | Self-intersection of the origin in the affine line has Tor₁=k by the resolution using multiplication by x |

**G** Derived tests retain mapping spaces. **T** Perfect complexes are tensor data. **Cn** Operator reconstruction open. **Sch** Derived pullback uses derived tensor product.

## T35

**Condensed and analytic categorical geometry** · MSC2020 18F20 46M15

**Range.** In general a condensed set is a sheaf of sets on profinite sets below a size bound. [DC07](OBJECTS_16_CONDENSED.md#dc07) defines it for the three bounds in use, and [DC15](OBJECTS_16_CONDENSED.md#dc15) does this for groups, rings and modules. Completeness is a condition on a condensed module: every map from a profinite set extends uniquely to a chosen space of measures, as for solid modules ([DC08](OBJECTS_16_CONDENSED.md#dc08)) and p-liquid vector spaces ([DC09](OBJECTS_16_CONDENSED.md#dc09)). An analytic ring is a condensed ring with such a class of complete modules ([DC10](OBJECTS_16_ANALYTIC.md#dc10)). [DC20](OBJECTS_16_ANALYTIC.md#dc20) glues analytic stacks. Banach rings are the tests for arc-stacks ([DC12](OBJECTS_16_ANALYTIC.md#dc12)) and for the motives in [MA05](OBJECTS_22_MOTIVES.md#ma05). Maps have to respect the complete modules, since ℤ[T] has one structure with the modules solid over ℤ and another with those solid over ℤ[T]. If all bounds are allowed together, the space X in the Realization row has to be T₁. The table keeps condensed sets below one bound.

| Principle | Working scope |
|---|---|
| Structure | Condensed sets as sheaves on profinite sets with finite jointly surjective covers, fixing size bounds. Analytic rings require extra structure |
| Symmetry | Natural invertible transformations of the sheaf to itself |
| Dimension | No intrinsic numerical dimension chosen |
| Classification | Natural isomorphism on all probes with restriction maps |
| Realization | A topological space X gives S ↦ continuous maps S → X. Evaluation at one point alone drops families |

**G** Profinite tests include C01. **T** Tensor methods need condensed modules. **Cn** C*-norms require additional data. **Sch** Analytic module categories require a completeness condition, see [Clausen–Scholze](https://www.math.uni-bonn.de/people/scholze/Analytic.pdf).

## T36

**Noncommutative geometry** · MSC2020 58B34 46L05

**Range.** In general a noncommutative space is an algebra read in the opposite direction: a map A → B stands for a map from the space of B to that of A. [PR19](CLASSIFIERS_05_REPRESENTATIONS.md#pr19) compares five readings: C∗-algebras with or without unit ([OS03](OBJECTS_20_ALGEBRAS.md#os03)), up to ∗-isomorphism or strong Morita equivalence ([PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18)), von Neumann algebras with normal maps ([OS04](OBJECTS_20_FACTORS.md#os04)), algebras in a spectral triple ([OS05](OBJECTS_20_SPECTRAL.md#os05)), such as the smooth ones in [NQ05](OBJECTS_19_DEFORMATIONS.md#nq05), and dg algebras ([ZD27](CLASSIFIERS_03_DEGREES.md#zd27)) or stable categories up to derived Morita equivalence ([NQ01](OBJECTS_19_CATEGORIES.md#nq01)). Without unit the space in the Realization row is only locally compact, and a ∗-homomorphism need not give a map: the zero map C₀(ℝ) → ℂ gives no point. A commutative von Neumann algebra stands for a measure space up to null sets, and L∞([0,1]) has no normal unital ∗-homomorphism to ℂ, so no points. The table keeps unital C∗-algebras.

| Principle | Working scope |
|---|---|
| Structure | Unital complex C*-algebras viewed oppositely with unital *-homomorphisms |
| Symmetry | *-automorphisms |
| Dimension | No spectral dimension inferred from the algebra alone. For commutative algebras the covering dimension of the character space is available |
| Classification | *-isomorphism is finer than strong Morita equivalence. M₂(ℂ) and ℂ illustrate this |
| Realization | On the commutative part the character spectrum recovers compact Hausdorff spaces |

**G** Test *-maps allow noncommutative probes. **T** No tensor fiber functor fixed. **Cn** GNS requires a state to obtain a cyclic representation. **Sch** Comparison with analytic modules open.

## T37

**Quantum geometry** · MSC2020 46L67 20G42

**Range.** In general quantum symmetry replaces a group by an algebra with a coproduct. [NQ27](OBJECTS_19_QUANTUM.md#nq27) defines five kinds and [NQ23](OBJECTS_19_QUANTUM.md#nq23) homogeneous spaces. Quantization replaces functions on a Poisson manifold ([N17](OBJECTS_08_POISSON.md#n17)) by noncommuting quantities. A formal one is an associative product f⋆g=fg+ΣħⁿBₙ(f,g), n ≥ 1, on power series in ħ with bidifferential Bₙ and f⋆g−g⋆f=iħ{f,g}+O(ħ²), up to maps f ↦ f+ΣħⁿDₙf with differential Dₙ. A strict one has products for small real ħ with C∗-norms continuous in ħ and ‖(f⋆g−g⋆f)/ħ−i{f,g}‖ → 0, as in [NQ07](OBJECTS_19_DEFORMATIONS.md#nq07). One by operators is, up to unitary maps, a linear map Q from some functions to Hilbert space operators with [Q(f),Q(g)]=iħQ({f,g}). On 𝒮(ℝ) no Q on all polynomials has Q(1)=1, Q(x)=x and Q(p)=−iħd/dx. Geometric quantization takes sections of a line bundle with curvature iω/ħ on symplectic (M,ω), constant along an involutive Lagrangian P ⊂ TM⊗ℂ, with Q(f)=f−iħ∇ along X_f if X_f preserves P. U_q(sl₂) has no Haar state. The table keeps compact quantum groups.

| Principle | Working scope |
|---|---|
| Structure | Compact quantum groups as nonzero unital C*-algebras with coassociative coproduct and cancellation density, using coproduct-preserving *-isomorphisms |
| Symmetry | Quantum group automorphisms |
| Dimension | Representation dimension attached to each corepresentation |
| Classification | Retain the coproduct. Geometric quantization is a separate branch |
| Realization | A compact group gives C(G) with coproduct induced by multiplication |

**G** Characters recover ordinary points in the classical case. **T** Rigid corepresentations with concrete unitary fiber data reconstruct the dense Hopf *-algebra. Its C*-completions can differ. **Cn** Haar state gives a GNS representation. **Sch** Categorical comparison open.

## T38

**Spectral geometry** · MSC2020 58J50 58J53

**Range.** In general a geometry carries a self-adjoint operator, and sameness is an isomorphism with a compatible unitary map that carries one operator to the other. Examples are Laplacians on functions and forms ([OS08](OBJECTS_20_SPECTRAL.md#os08)), operators of Dirac type ([OS07](OBJECTS_20_SPECTRAL.md#os07)), spectral triples ([OS05](OBJECTS_20_SPECTRAL.md#os05)), also semifinite ones ([OS06](OBJECTS_20_SPECTRAL.md#os06)), and commuting families such as Hecke operators ([SC07](CLASSIFIERS_10_AUTOMORPHIC.md#sc07)). The spectrum of D is the set of λ for which D−λ has no bounded inverse. A spectral invariant depends only on the spectrum with multiplicities, as the volume of a closed manifold does. The rows Dimension and Realization need compactness. On ℝ the Laplacian has the spectrum [0,∞) and no eigenvalue, and its heat operators have infinite trace. The modular surface ([SC06](CLASSIFIERS_10_AUTOMORPHIC.md#sc06)) has eigenvalues and continuous spectrum. [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) defines a dimension by summability. The table keeps the scalar Laplacian on closed manifolds.

| Principle | Working scope |
|---|---|
| Structure | Closed Riemannian manifolds with isometries, using the nonnegative scalar Laplacian |
| Symmetry | Isometries preserve eigenspaces |
| Dimension | Real dimension n, heat trace leading order t^(−n/2) |
| Classification | Isospectrality with multiplicities can be weaker than isometry |
| Realization | Heat trace sums exp(−tλ) with multiplicity for t positive |

**G** Eigenfunctions test the operator. **T** No tensor category fixed. **Cn** A spin Dirac triple needs more than scalar eigenvalues. **Sch** Sheaf comparison open.

## T39

**Continuous geometry** · MSC2020 06C20 46L10

**Range.** In general a continuous geometry is a complete complemented modular lattice in which meets are continuous over increasing joins and joins over decreasing meets. [K21](OBJECTS_01_ORDER.md#k21) defines it with complete lattice isomorphisms as sameness and states the rank: if it is irreducible and 0 ≠ 1, there is exactly one function D to [0,1] with D(0)=0, D(1)=1 and D(a∨b)+D(a∧b)=D(a)+D(b). D(a)=D(b) holds exactly if a and b have a common complement, for the projections in [PR15](CLASSIFIERS_05_REPRESENTATIONS.md#pr15) exactly if the traces agree. The subspaces of Kⁿ for a field or skew field K are examples in which D=dim/n has only finitely many values. [ZD22](CLASSIFIERS_03_RANKS.md#zd22) obtains all of [0,1] as limits of such ranks, and [ZD11](CLASSIFIERS_03_RANKS.md#zd11) extends the rank to projective modules. A factor has a modular projection lattice exactly if it is finite, so B(ℓ²) in [OS04](OBJECTS_20_FACTORS.md#os04) gives no such geometry. In type II∞ ([OS13](OBJECTS_20_FACTORS.md#os13)) the projections below a finite p≠0 form one with D=τ/τ(p). The table keeps II₁ factors.

| Principle | Working scope |
|---|---|
| Structure | Projection lattices of type II₁ factors, with maps induced by normal *-isomorphisms |
| Symmetry | Unitary conjugation preserves trace |
| Dimension | Normalized projection dimension τ(p) ranges over [0,1] |
| Classification | Equal trace classifies projections up to Murray–von Neumann equivalence inside the factor |
| Realization | Orthogonal sums give additive dimensions, distinct from manifold dimension |

**G** Projection corners test subobjects. **T** No neutral fiber functor chosen. **Cn** Finite von Neumann trace supplies rank. **Sch** Coefficient comparison open.

## T40

**Information geometry** · MSC2020 53B12 62B11

**Range.** In general a statistical model is a family of probability laws on any sample space with parameters in a manifold. [I08](OBJECTS_06_INFORMATION.md#i08) defines regular models with Fisher metric and sameness, [I09](OBJECTS_06_INFORMATION.md#i09) computes the metric on the simplex, [I16](OBJECTS_06_INFORMATION.md#i16) adds a connection. [I13](OBJECTS_06_INFORMATION.md#i13) defines the entropy of a finite law and [I07](OBJECTS_06_INFORMATION.md#i07) the divergence. For laws p and q on any space D(p∥q)=∫ f log f dq if p=f·q, and ∞ if p has no density for q. [I10](OBJECTS_06_INFORMATION.md#i10) treats partitions, [PH11](CLASSIFIERS_08_QUANTUM.md#ph11) quantum states with channels. A Markov map sends laws linearly to laws, and neither D nor the Fisher metric increases under it. By Chentsov, metrics on all open simplices that are continuous in p and preserved by relabeling and by splitting outcomes in fixed proportions are constant multiples of the Fisher metric. The entropy −∫ p log p dx of a density depends on the coordinate, since x ↦ 2x adds log 2. The table keeps the full simplex.

| Principle | Working scope |
|---|---|
| Structure | Strictly positive laws on n labelled outcomes with relabellings, n≥2 |
| Symmetry | Permutations preserve the Fisher metric |
| Dimension | Real dimension n−1 |
| Classification | Unlabelled laws correspond to unordered probability vectors |
| Realization | p ↦ 2√p componentwise induces the Fisher metric from the radius-two sphere since the squared differential sums dpᵢ²/pᵢ |

**G** Parametric curves test Fisher length. **T** No tensor reconstruction fixed. **Cn** Positive laws are faithful states on diagonal functions. **Sch** Coefficient comparison open.

## T41

**Dynamical geometry** · MSC2020 37B02 37C27

**Range.** In general a group or monoid of times or symmetries, such as ℝ, ℤ, ℕ, [0,∞) or ℝ₊^×, acts on a space, measure space, Hilbert space or operator algebra, and maps commute with the actions. [DY01](OBJECTS_21_FLOWS.md#dy01) treats smooth flows, [DY24](OBJECTS_21_SYSTEMS.md#dy24) shifts, [DY06](OBJECTS_21_SYSTEMS.md#dy06) measure-preserving and nonsingular systems, [ST03](OBJECTS_15_GROUPOIDS.md#st03) group actions on spaces, [OS24](OBJECTS_20_FACTORS.md#os24) actions on operator algebras with crossed products and [OS15](OBJECTS_20_FACTORS.md#os15) the flow of a state. Sameness is an equivariant isomorphism of the chosen kind, for measure spaces up to null sets. [DY02](OBJECTS_21_FLOWS.md#dy02) turns a homeomorphism into a flow. Heat flow on functions is an action of [0,∞). A map that is not bijective gives an action of ℕ where some points have no past or several, and the Koopman operator under Cn need only be an isometry: for z ↦ z² on the circle its image consists of the functions of z². For measurable actions a change on a null set can change orbits. The table keeps continuous flows.

| Principle | Working scope |
|---|---|
| Structure | Continuous real flows on spaces and continuous equivariant maps |
| Symmetry | Homeomorphisms commuting with time evolution |
| Dimension | Time parameter real 1, independent of phase space dimension |
| Classification | Time-preserving conjugacy preserves periods. Orbit equivalence can change them |
| Realization | Forget parametrization to obtain an orbit relation. A08 shows why the chosen quotient matters |

**G** Equivariant maps from the time line trace orbits. **T** Monodromy requires coefficients. **Cn** Invariant probability gives Koopman unitaries on L². **Sch** Equivariant sheaves retain transport.

## T42

**Infinite-dimensional geometry** · MSC2020 58B10 46T05

**Range.** In general a manifold of infinite dimension is modeled on a class of topological vector spaces with a notion of smooth map. The table has Banach spaces, [DY07](OBJECTS_21_MANIFOLDS.md#dy07) defines Hilbert, [DY09](OBJECTS_21_MANIFOLDS.md#dy09) Fréchet and [DY17](OBJECTS_21_MANIFOLDS.md#dy17) convenient manifolds. Function spaces are the linear examples, such as C([0,1],ℝ) in [DY08](OBJECTS_21_MANIFOLDS.md#dy08). [DY25](OBJECTS_21_MAPPINGS.md#dy25) defines the manifolds of maps K → N from a compact manifold: Banach manifolds for maps of class Cᵏ, Hilbert manifolds for Sobolev classes W^(k,2), 2k>dim K, and Fréchet manifolds for smooth maps. [DY11](OBJECTS_21_MAPPINGS.md#dy11) treats loops and [DY12](OBJECTS_21_MAPPINGS.md#dy12) other mapping spaces. For smooth maps the Realization row fails: the tangent spaces of C∞(S¹,ℝ) are this space itself, and its topology comes from no norm, because closed bounded sets are compact. The inverse function theorem holds for Banach manifolds and fails for Fréchet manifolds, as the exponential map of Diff(S¹) shows. The table keeps Banach manifolds.

| Principle | Working scope |
|---|---|
| Structure | Smooth Banach manifolds with Fréchet differentiable smooth maps |
| Symmetry | Smooth invertible maps with smooth inverse |
| Dimension | Model Banach space recorded, no finite n assumed |
| Classification | Diffeomorphism depends on calculus and model space |
| Realization | A tangent space is a Banach space. A finite parameter slice is only a probe |

**G** Smooth parameter families test variation. **T** No tensor category specified. **Cn** General Banach spaces lack a chosen Hilbert structure. **Sch** Smooth descent on chart domains.

## T43

**Synthetic geometry** · MSC2020 18F40 51K10

**Range.** In general a synthetic geometry takes its objects as undefined and states axioms for them, in set theory, in a category or in the internal logic of a topos ([ST20](OBJECTS_15_TOPOI.md#st20)). [J14](OBJECTS_07_AFFINE.md#j14) gives incidence axioms for points and lines. Hilbert’s axioms add order, congruence, parallels, Archimedes’ axiom and completeness, and every plane that satisfies them is isomorphic to ℝ². In synthetic differential geometry a commutative ring R in a topos satisfies the axiom of Kock and Lawvere for D, or for every Weil algebra W: maps from the spectrum of W to R are the elements of R ⊗ W. In homotopy type theory types are spaces, identifications are paths, and ∞-topoi ([ST17](OBJECTS_15_TOPOI.md#st17)) are models. The Classification row fails with excluded middle: the map D → R with value 0 at 0 and 1 elsewhere would have the form bd, which forces R=0. A model over a field k: functors from finitely generated commutative k-algebras A to sets, with R(A)=A and D(A) the a with a²=0. By the Yoneda lemma the maps D → R are the elements a+bε of k[ε]. The table keeps D.

| Principle | Working scope |
|---|---|
| Structure | Synthetic differential geometry in a fixed topos with line R satisfying Kock–Lawvere for D defined by d²=0 |
| Symmetry | Internal automorphisms respecting chosen structure |
| Dimension | One infinitesimal direction here, independent of external point count |
| Classification | Maps D → R internally have unique form a+bd. Other synthetic axiom systems remain separate |
| Realization | Exponentiation by D gives tangent objects in the chosen model |

**G** Infinitesimal tests give derivatives. **T** No fiber functor fixed. **Cn** Ordinary scalar points may miss nilpotents. **Sch** Comparison with derived geometry open.

## T44

**Motivic geometry** · MSC2020 14C15 18M25

**Range.** In general a theory of motives over a base S has an object for each S-scheme of a chosen kind, and cohomology theories are functors on it, the realizations. Maps, relations and coefficients belong to the theory, and sameness is isomorphism or equivalence. [MA01](OBJECTS_22_MOTIVES.md#ma01) uses finite étale schemes, [MA03](OBJECTS_22_MOTIVES.md#ma03) smooth projective varieties with cycles and [MA11](OBJECTS_22_MOTIVES.md#ma11) complexes of finite correspondences. [MA28](OBJECTS_22_MOTIVES.md#ma28) defines Nori motives and [MA04](OBJECTS_22_MOTIVES.md#ma04) motivic spectra. [MA27](OBJECTS_22_MOTIVES.md#ma27) gives coefficient categories over varying bases with six operations, [MA05](OBJECTS_22_MOTIVES.md#ma05) the same for Banach rings. All of these except Artin motives have Tate twists ([MA02](OBJECTS_22_MOTIVES.md#ma02)), and [MA26](OBJECTS_22_MOTIVES.md#ma26) treats iterated extensions. Chow motives have maps that no Weil cohomology sees: a point P of infinite order on an elliptic curve E/ℚ gives the divisor P−0, a nonzero map ℚ(−1) → h(E) sent to 0. The table keeps Artin motives.

| Principle | Working scope |
|---|---|
| Structure | Rational Artin motives over ℚ in the finite-image Galois representation model with equivariant linear maps |
| Symmetry | Tensor automorphisms of the forgetful functor |
| Dimension | Representation rank, distinct from Krull dimension zero of nonempty finite étale sources |
| Classification | Intertwining isomorphism. M03 and M04 distinguish permutation and sign |
| Realization | Extending scalars to ℚℓ gives an ℓ-adic realization. Broader motives require separate equivalence conventions, and the noncommutative motives of [NQ19](OBJECTS_19_CATEGORIES.md#nq19) start from small stable categories in place of schemes |

**G** Finite étale probes supply Galois sets. **T** M04 tensor-generates the C₂ example. **Cn** Covering monodromy comparison limited to the arithmetic pilot. **Sch** Finite pushforward produces étale permutation sheaves.

## T45

**Categorical geometry** · MSC2020 18A25 18M25

**Range.** In general a category with a chosen structure takes the place of a space, such as its category of sheaves or modules. Maps are functors that keep the structure, and sameness is equivalence ([SX05](SUPPLEMENTAL_05_RELATIONS.md#sx05)). Presheaves on a category include functors of points ([PR04](CLASSIFIERS_05_TESTS.md#pr04)) and moduli functors ([CL23](CLASSIFIERS_01_MODULI.md#cl23)). A neutral Tannakian category with its fiber functor ([PH27](CLASSIFIERS_08_DUALITIES.md#ph27)), such as [W11](OBJECTS_11_DUALITY.md#w11), gives back an affine group scheme. Other structures are triangles ([DC06](OBJECTS_16_DERIVED.md#dc06)) and stability ([NQ01](OBJECTS_19_CATEGORIES.md#nq01)). [DC14](OBJECTS_16_OPERATIONS.md#dc14) defines coefficient categories with six operations, [DC21](OBJECTS_16_OPERATIONS.md#dc21) their descent and [DC11](OBJECTS_16_OPERATIONS.md#dc11) the Gestalten built from them. The structure decides what can be recovered. Over ℂ the finite-dimensional representations of ℤ/4 and ℤ/2 × ℤ/2 are equivalent as linear and not as tensor categories. The table keeps small categories.

| Principle | Working scope |
|---|---|
| Structure | Small categories and functors, with natural transformations, viewed via set-valued presheaves |
| Symmetry | Autoequivalences up to natural isomorphism |
| Dimension | No general numeric dimension |
| Classification | Yoneda identifies objects up to isomorphism by their representable presheaves. Reconstruction of whole categories requires additional conditions |
| Realization | X ↦ Hom(−,X) is fully faithful. It is contravariant in probes and covariant in X |

**G** Tests by all source objects. **T** A neutral Tannakian category with fiber functor yields its tensor group. **Cn** Commutative Gelfand duality has its own analytic hypotheses. **Sch** Reconstruction from coefficient categories requires a specified formalism and hypotheses.
