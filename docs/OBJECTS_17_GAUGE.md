# Higgs bundles, instantons and the Hitchin system

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MD-IDs distinguish models of O17 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

For the Higgs and Hitchin records take a smooth connected projective complex curve C of genus g ≥ 2 with canonical bundle K, rank n ≥ 1, degree d and group GL_n. Allow the determinant and trace to vary. MD21 instead uses the round four-sphere and compact gauge group SU(2). MD24 and MD25 state the general definitions with their own hypotheses.

## MD06

**Higgs-bundle and instanton moduli** · O17-006 · MSC2020 14H60 14D20 53C07

Dolbeault moduli of Higgs bundles · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17) · [T18](FAMILIES_16_30.md#t18)

**Range.** [MD25](OBJECTS_17_GAUGE.md#md25) defines Higgs bundles for every connected reductive group G on every smooth projective variety X over ℂ, with stability, fixed determinant and poles at marked points. On a curve the integrability condition φ∧φ = 0 is empty. In higher dimension it is part of the definition. Three further cases on the curve C are common. For SLₙ the determinant is trivial and Φ trace-free. For a fixed line bundle Λ one asks for det E ≅ Λ and tr Φ = 0, as Hitchin did for rank two and odd degree. The stable part then has dimension 2(n²−1)(g−1). For marked points one uses parabolic pairs with simple poles. The coarse space is a good moduli space in the sense of [MD23](OBJECTS_17_FUNCTORS.md#md23). The correspondence of the Realization row needs degree zero, in higher dimension vanishing rational Chern classes. For d ≠ 0 the matrices satisfy the relation with central value exp(2πid/n), as in [LC12](CLASSIFIERS_06_GEOMETRY.md#lc12). The table takes GLₙ on C with varying determinant.

| Principle | Model under review |
|---|---|
| Structure | Use a rank-n vector bundle E and a holomorphic map Φ:E → E ⊗ K. Test slope stability on proper nonzero invariant subbundles of smaller rank. |
| Symmetry | Bundle automorphisms must commute with the field. On the stable locus only scalars remain. Scaling the field gives an external action. |
| Dimension | Stable coarse dimension 2n²(g−1)+2 over ℂ. The stack of stable pairs, as in [CL13](CLASSIFIERS_01_COEFFICIENTS.md#cl13), has dimension one less. |
| Classification | The semistable coarse space identifies S-equivalent pairs. Each class has a polystable representative. Coprime n and d force semistability to imply stability. |
| Realization | In degree zero nonabelian Hodge theory relates polystable pairs to semisimple complex representations. This correspondence depends on the complex curve and is generally nonalgebraic. |

**G** An object over T has a bundle and relative Higgs field on C × T with stability imposed fiberwise. **T** Tensoring Higgs pairs adds their fields by the Leibniz rule. Two pairs of rank n and degree d give rank n² and degree 2dn. Fixed rank and degree are closed under this operation only for n=1 and d=0. **Cn** The harmonic metric solves the analytic equations for a polystable degree-zero pair. The corresponding flat monodromy need not be unitary. **Sch** The commutator with Φ defines the two-term deformation complex End E → End E ⊗ K.

**Check.** In rank one every line is stable and the field is a holomorphic one-form. The coarse space is Picᵈ(C) × H⁰(C,K), of dimension 2g. The zero section retains all degree-d lines.

## MD21

**Higgs-bundle and instanton moduli** · O17-006 · MSC2020 53C07 58E15 14D21

Framed and unframed SU(2) instantons on the round S⁴ · [T08](FAMILIES_01_15.md#t08) · [T13](FAMILIES_01_15.md#t13) · [T23](FAMILIES_16_30.md#t23)

**Range.** [MD24](OBJECTS_17_GAUGE.md#md24) defines instantons for every compact Lie group G on an oriented Riemannian four-manifold X, with the reducible and the obstructed solutions, and with the conditions at infinity on noncompact X, such as a holonomy at infinity on ℝ³ × S¹. On a closed X the charge gives only a virtual dimension, 8k − 3(1−b₁+b₊) for SU(2). It is the dimension of the irreducible part if no irreducible solution is obstructed, which holds for generic metrics when X is simply connected. On the round S⁴ no solution is obstructed for any G, so the table needs no generic metric. For SU(2) and k ≥ 1 there all solutions are irreducible, since a reducible one splits into line bundles with harmonic curvature, and H²(S⁴) vanishes. For SU(3) and k = 1 every solution is reducible, and the moduli space of dimension 5 is larger than the virtual dimension 4. The table takes SU(2) on the round four-sphere.

| Principle | Model under review |
|---|---|
| Structure | Fix a principal SU(2)-bundle of charge k ≥ 1 with orientation and sign chosen so the anti-self-dual equation is F_A⁺=0. Divide by smooth gauge transformations with or without a fixed frame at one point. |
| Symmetry | Based gauge transformations act freely. Irreducible connections have central unbased stabilizer {±1}. |
| Dimension | Real dimension 8k for the framed moduli and 8k−3 for the unframed moduli on the round sphere. The regularity hypothesis matters on other four-manifolds. |
| Classification | Classify smooth anti-self-dual connections up to the selected gauge group. Ideal instantons in the Uhlenbeck compactification require extra strata. |
| Realization | Stereographic projection relates the sphere model to finite-action instantons on ℝ⁴ with the appropriate condition at infinity. |

**G** A test family varies the bundle and vertical connection smoothly with a compatible framing when required. **T** A group representation gives an associated bundle and induced connection. **Cn** The elliptic deformation operator combines the gauge-fixing adjoint with the self-dual projection of the covariant derivative. **Sch** The deformation complex has adjoint-valued forms in degrees zero, one and self-dual two. Its cohomology records isotropy, deformations and obstructions.

**Check.** For k=1 four center coordinates and one positive scale account for five unframed parameters. The framing supplies three more through SU(2)/{±1}. This gauge instanton example is distinct from a gravitational instanton metric.

## MD14

**Hitchin systems** · O17-014 · MSC2020 14H70 37J35 53D30

GL_n Hitchin fibration · [T18](FAMILIES_16_30.md#t18) · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Use the characteristic coefficients of Φ to map MD06 into the direct sum of H⁰(C,K^i) for i from 1 to n. [LC11](CLASSIFIERS_06_GEOMETRY.md#lc11) has the base for other reductive groups and for fields with poles. |
| Symmetry | Conjugation leaves the coefficients unchanged. Scaling Φ by λ multiplies coefficient i by λ^i. |
| Dimension | Base dimension N=n²(g−1)+1. The stable coarse total space has dimension 2N. |
| Classification | The invariant polynomial map is coarser than the isomorphism class of the pair. MD22 describes the missing data over a smooth connected spectral curve. |
| Realization | For coprime rank and degree this gives a proper algebraically completely integrable Hitchin system with generic Lagrangian fibers. |

**G** Formation of the characteristic polynomial commutes with pullback in a family. **T** Exterior powers encode characteristic coefficients through their traces. **Cn** A holomorphic Hamiltonian on moduli is not automatically a self-adjoint quantum operator. **Sch** The derived direct image of coefficients along the Hitchin map can study changes over the discriminant.

**Check.** For n=2 and g=2 the two spaces of sections have dimensions 2 and 3 by Riemann–Roch. Thus a ten-dimensional total space maps to a five-dimensional base with generic fiber dimension five.

## MD22

**Hitchin systems** · O17-014 · MSC2020 14H60 14H70 14K30

Smooth spectral fiber of the Hitchin map · [T26](FAMILIES_16_30.md#t26) · [T18](FAMILIES_16_30.md#t18)

| Principle | Model under review |
|---|---|
| Structure | At a base point with smooth connected spectral curve Σ inside the total space of K, use its finite degree-n projection π to C and the tautological coordinate η. |
| Symmetry | The Jacobian of Σ acts simply transitively on the degree-fixed Picard fiber by tensoring. |
| Dimension | Adjunction gives genus g_Σ=1+n²(g−1). This is the complex dimension of the smooth coarse fiber. |
| Classification | The spectral correspondence identifies the fiber with Pic of Σ in degree d+n(n−1)(g−1). Keep the degree shift explicit. |
| Realization | A spectral line L gives E=π_*L. Multiplication by η induces Φ. The spectral curve itself is recovered from the characteristic polynomial. |

**G** For families on the smooth connected locus use the relative Picard functor. A universal line may require rigidification. **T** The action of the Jacobian uses its tensor law. The fiber has no origin specified by this torsor description. **Cn** A compact Picard torus supports Fourier analysis after choosing an origin and measure. **Sch** The degree shift follows from χ(Σ,L)=χ(C,π_*L). Singular spectral curves may require torsion-free sheaves.

**Check.** For n=2, g=2 and d=1 the spectral genus is five and the line degree is three. Both Euler characteristics equal −1. The fiber is a torsor under a five-dimensional Jacobian.

**References.** Hitchin, *The self-duality equations on a Riemann surface* and *Stable bundles and integrable systems*, Beauville, Narasimhan and Ramanan, *Spectral curves and the generalised theta divisor*, Simpson, *Higgs bundles and local systems*, Nitsure, *Moduli space of semistable pairs on a curve* (1991), for the properness of the Hitchin map in every rank, Uhlenbeck, *Removable singularities in Yang–Mills fields* (1982), for the extension of finite-action instantons from ℝ⁴ to S⁴, and Atiyah, Hitchin and Singer, *Self-duality in four-dimensional Riemannian geometry*. Compare [MD18](OBJECTS_17_SYSTEMS.md#md18) for the degree-zero representation target and [MD04](OBJECTS_17_FUNCTORS.md#md04) for the Picard scheme.

## MD24

**Higgs-bundle and instanton moduli** · O17-006 · MSC2020 53C07 57R57 58D27

Instantons for compact groups on oriented four-manifolds · [T08](FAMILIES_01_15.md#t08) · [T13](FAMILIES_01_15.md#t13) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | X is a connected oriented Riemannian four-manifold, closed unless a condition at infinity is named, G a compact Lie group and P → X a principal G-bundle. An instanton is a connection A on P with F_A⁺ = 0 and finite energy, the integral of ‖F_A‖². The moduli space is the set of solutions modulo the smooth automorphisms of P, with the quotient topology |
| Symmetry | The stabilizer Γ_A of A is the centralizer of its holonomy group in G. It contains the center Z(G), and A is called irreducible if the two are equal. The framed moduli space consists of pairs of a solution A and a point in the fiber of P over a base point, modulo all automorphisms of P. These act freely on the pairs, and G acts on the framed space with stabilizers Γ_A |
| Dimension | For closed X the virtual dimension is s = −2p₁(ad P)[X] − (1−b₁+b₊) dim G. For simple simply connected G and charge k it is 4h^∨k − (1−b₁+b₊) dim G, where h^∨ is the dual Coxeter number, n for SU(n). It is the dimension near A if H²_A = 0 and Γ_A is finite |
| Classification | Near A the moduli space is κ⁻¹(0)/Γ_A, where κ is a smooth equivariant map from a neighborhood of 0 in H¹_A to H²_A and H⁰_A, H¹_A, H²_A are the cohomology groups of Ω⁰(ad P) → Ω¹(ad P) → Ω⁺(ad P) |
| Realization | On ℝ⁴ the construction of Atiyah, Drinfeld, Hitchin and Manin gives all instantons for the classical groups by linear algebra. On a compact Kähler surface the irreducible SU(n) instantons correspond to the stable holomorphic bundles of rank n with trivial determinant (Donaldson, Uhlenbeck and Yau) |

**G** A family over a manifold T is a bundle on X × T with connections along X that are instantons for every t. The framed moduli space carries a universal family. Over the irreducible part without framing the center of G can obstruct one. **T** A homomorphism G → H takes instantons to instantons and can enlarge stabilizers. For U(n) one fixes the connection on the determinant line and asks that the trace-free part of F_A⁺ vanishes. **Cn** The operator d_A^∗ ⊕ d_A⁺ from Ω¹(ad P) to Ω⁰(ad P) ⊕ Ω⁺(ad P) is elliptic. On closed X its index is s. **Sch** On a compact Kähler surface H¹_A is the coherent cohomology H¹(X,End₀E) of the trace-free endomorphisms, and H²_A is H²(X,End₀E) together with a copy of H⁰_A.

**Generic metrics and reducible solutions.** Let X be closed and simply connected and G = SU(2) or SO(3). For a generic metric H²_A = 0 at every irreducible solution, so the irreducible part is a manifold of dimension s (Freed and Uhlenbeck). If b₊ > 0, a generic metric has no reducible SU(2) instantons of charge k ≥ 1. For larger groups no such theorem is known in general, and one perturbs the equation (Kronheimer). If b₊ = 0, the reducible SU(2) instantons of charge one correspond to the pairs ±e in H²(X,ℤ) with e² = −1. After a small perturbation each has a neighborhood ℂ³/U(1), a cone over ℂP² (Donaldson).

**Limits.** On closed X a sequence of instantons on P has a subsequence that converges after automorphisms of P outside finitely many points, where charge is lost (Uhlenbeck). For SU(2) an ideal instanton of charge k is an instanton of charge k−l with l points of X, counted with multiplicity, where 0 ≤ l ≤ k. The closure of the moduli space in the space of ideal instantons is compact.

**Noncompact X.** The behavior at infinity is part of the problem. On ℝ⁴ finite energy implies that A extends to S⁴ (Uhlenbeck), so the framed spaces on ℝ⁴ and S⁴ agree. On an asymptotically locally Euclidean space with end modeled on ℝ⁴/Γ the limit at infinity is a flat connection, that is, a homomorphism Γ → G, and one fixes it (Kronheimer and Nakajima). On ℝ³ × S¹ one fixes the conjugacy class of the holonomy around the circle at infinity. For SU(2) with charge one, holonomy different from ±1 and no magnetic charge the framed moduli space has dimension eight, and its solutions consist of two monopoles (Kraan and van Baal). The dimension formula then has a contribution of the end. A gravitational instanton, as in [FL06](CLASSIFIERS_04_MIDDLE.md#fl06), is a metric and no connection.

**Evidence.** Definition and theorems. Atiyah, Hitchin and Singer, *Self-duality in four-dimensional Riemannian geometry* (1978), Atiyah, Drinfeld, Hitchin and Manin, *Construction of instantons* (1978), Uhlenbeck, *Removable singularities in Yang–Mills fields* (1982), Freed and Uhlenbeck, *Instantons and Four-Manifolds* (1984), Donaldson, *Anti self-dual Yang–Mills connections over complex algebraic surfaces and stable vector bundles* (1985), Donaldson and Kronheimer, *The Geometry of Four-Manifolds* (1990), Kronheimer and Nakajima, *Yang–Mills instantons on ALE gravitational instantons* (1990), Kraan and van Baal, [Periodic instantons with non-trivial holonomy](https://arxiv.org/abs/hep-th/9805168) (1998), and Kronheimer, [Four-manifold invariants from higher-rank bundles](https://arxiv.org/abs/math/0407518) (2005).

**Loss.** The quotient space forgets the stabilizers Γ_A, and the charge alone does not determine P for general G.

**Check.** On the round S⁴ take G = SU(n), n ≥ 2, and k = 1. Every solution comes from SU(2) ⊂ SU(n), and its stabilizer has dimension (n−2)². The virtual dimension is 4n − n² + 1, that is 5, 4, 1 and −4 for n = 2, 3, 4, 5. Since all H²_A vanish on the round sphere, H¹_A has dimension 4n − n² + 1 + (n−2)² = 5 for every n, and the moduli space is the same open five-ball. For n ≥ 3 the virtual dimension is not the dimension, although no solution is obstructed.

## MD25

**Higgs-bundle and instanton moduli** · O17-006 · MSC2020 14D20 14H60 14J60 53C07

Higgs bundles for reductive groups, with poles and on bases of higher dimension · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | X is a connected smooth projective variety over ℂ with an ample class H, and G a connected reductive group. A Higgs bundle is a principal G-bundle P on X with a field φ ∈ H⁰(X, ad P ⊗ Ω¹) such that φ∧φ = 0 in H⁰(X, ad P ⊗ Ω²). On a curve the condition is empty. For GLᵣ this is a vector bundle E with a map φ: E → E ⊗ Ω¹ |
| Symmetry | Isomorphisms of bundles that carry φ to φ′. Every automorphism group contains the center Z(G), and for a stable pair it is finite modulo Z(G). For SOₙ it can be larger than Z(G). Take two or more pairwise nonisomorphic stable Higgs bundles of even rank with nondegenerate quadratic forms for which φ is skew. If their orthogonal sum has trivial determinant, it is a stable pair for SOₙ with a sign for each summand. ℂ^× acts on the moduli space by scaling φ |
| Dimension | On a curve of genus g ≥ 2 the stable part of the moduli space has dimension 2(g−1) dim G + 2 dim Z(G). This is 2r²(g−1)+2 for GLᵣ and 2(r²−1)(g−1) for SLᵣ. The derived stack of all pairs has virtual dimension 2(g−1) dim G |
| Classification | (P,φ) is semistable if deg ad P_Q ≤ 0 for every proper parabolic subgroup Q of G and every reduction P_Q of P to Q outside a closed subset of codimension at least two with φ in ad P_Q ⊗ Ω¹. Degrees are taken with respect to H. It is stable if the inequality is always strict. For GLᵣ and an invariant subsheaf F of rank s the condition reads r deg F − s deg E ≤ 0. S-equivalent pairs have the same polystable representative |
| Realization | For vanishing rational characteristic classes the polystable pairs correspond to the homomorphisms π₁(X) → G whose image has reductive Zariski closure, up to conjugation (Hitchin, Simpson). This gives a homeomorphism from their moduli space to the character variety of [LC12](CLASSIFIERS_06_GEOMETRY.md#lc12). It depends on the complex structure of X |

**G** A family over T is a G-bundle on X × T with a field relative to T. Semistability is an open condition on T. **T** A homomorphism G → G′ that maps the connected center of G into Z(G′) takes semistable pairs to semistable pairs. So (P,φ) is semistable exactly if the vector bundle ad P with the field [φ,·] is. **Cn** A polystable pair has a reduction of P to a maximal compact subgroup with Λ(F+[φ,φ^∗]) = c, where Λ contracts with the Kähler form and c is a constant in the center of the Lie algebra (Hitchin, Simpson). The equation uses a Kähler metric in the class of H. **Sch** Automorphisms, deformations and obstructions of a pair lie in the hypercohomology in degrees 0, 1 and 2 of ad P → ad P ⊗ Ω¹ → ad P ⊗ Ω² → … with differential [φ,·]. Its square is zero because φ∧φ = 0.

**Moduli spaces.** On a curve the semistable pairs of a fixed topological type have a quasi-projective good moduli space as in [MD23](OBJECTS_17_FUNCTORS.md#md23) (Hitchin, Nitsure, Simpson, Faltings). For dim X ≥ 2 and GLᵣ Simpson tests semistability of torsion-free pairs by the Hilbert polynomials of invariant subsheaves and obtains a quasi-projective space for every Hilbert polynomial. Pairs that are semistable in this sense are semistable for the slope, and pairs that are stable for the slope are stable in this sense. For vanishing rational Chern classes the two notions of semistability agree (Simpson). Gómez and Sols treat other reductive groups.

**Fixed determinant.** Fix a line bundle Λ on a curve C and take pairs with an isomorphism det E ≅ Λ and tr φ = 0. Hitchin's paper of 1987 takes rank two and odd degree. Let M_Λ be their moduli space and M that of all pairs of rank r and degree deg Λ. Then M = (M_Λ × T^∗Pic⁰(C))/Pic⁰(C)[r], where the r-torsion points act by tensor product, and the dimensions 2(r²−1)(g−1) and 2g add up to 2r²(g−1)+2. For trivial Λ these are the pairs for SLᵣ. The quotient of M_Λ by the r-torsion points is a component of the moduli space for PGLᵣ.

**Poles.** Let D be a finite set of points of C. A parabolic Higgs bundle has a flag in the fiber of E at each point of D, with weights in [0,1), and a field φ: E → E ⊗ K(D) whose residues preserve the flags. Semistability uses the degree plus the sum of the weights. Polystable ones of parabolic degree zero correspond to polystable filtered local systems of degree zero on C∖D (Simpson). [SC13](CLASSIFIERS_10_GEOMETRIC.md#sc13) defines the parabolic degree and counts the parameters on ℙ¹. Fields with poles of higher order and fixed polar parts correspond to connections with irregular singularities (Biquard and Boalch). With any line bundle in place of K one gets the twisted pairs of Nitsure.

**Hitchin map.** The coefficients of the characteristic polynomial of φ, and the invariant polynomials for general G, define the map of [MD14](OBJECTS_17_GAUGE.md#md14) and [LC11](CLASSIFIERS_06_GEOMETRY.md#lc11). On a curve it is proper on the space of semistable pairs (Hitchin for rank two, Nitsure for GLᵣ, Faltings for reductive G).

**Real groups.** Let G₀ be a connected real semisimple Lie group with finite center, K₀ a maximal compact subgroup and 𝔨 ⊕ 𝔭 the Cartan decomposition of the Lie algebra. A Higgs bundle for G₀ is a principal bundle P for the complexification of K₀ with a field φ ∈ H⁰(X, P(𝔭_ℂ) ⊗ Ω¹) such that φ∧φ = 0. If G₀ is a complex group, this is the definition above. On a curve a Higgs bundle for SL₂(ℝ) is a line bundle L with sections of L² ⊗ K and L⁻² ⊗ K. The pairs on a curve that are polystable in the sense of García-Prada, Gothen and Mundet i Riera correspond to the reductive homomorphisms π₁(C) → G₀ up to conjugation.

**Evidence.** Definition and theorems. Hitchin, *The self-duality equations on a Riemann surface* (1987), Simpson, *Harmonic bundles on noncompact curves* (1990), *Higgs bundles and local systems* (1992) and *Moduli of representations of the fundamental group of a smooth projective variety* I, II (1994), Nitsure, *Moduli space of semistable pairs on a curve* (1991), Faltings, *Stable G-bundles and projective connections* (1993), Biquard and Boalch, [Wild nonabelian Hodge theory on curves](https://arxiv.org/abs/math/0111098) (2004), Gómez and Sols, *Stable Higgs G-sheaves* (2008), and García-Prada, Gothen and Mundet i Riera, [The Hitchin–Kobayashi correspondence, Higgs pairs and surface group representations](https://arxiv.org/abs/0909.4487) (2009), for real groups.

**Loss.** The moduli space keeps the polystable representative of a pair and forgets extensions and automorphisms. The homeomorphism with the character variety does not respect the two complex structures.

**Check.** On an abelian surface take the trivial bundle of rank two and φ = A dx + B dy with constant matrices. Then φ∧φ = (AB−BA) dx∧dy, so A and B commute, and up to S-equivalence the pair is given by its two joint eigenvalues, four parameters. Without the condition the invariants tr A, det A, tr B, det B and tr AB give five. The semistable pairs of rank two with vanishing rational Chern classes form Sym²(T^∗Pic⁰(X)), of dimension 8, and the character variety of π₁(X) = ℤ⁴ in GL₂ is Sym²((ℂ^×)⁴), also of dimension 8.
