# Flags, stabilizers and homogeneous quotients

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

W-IDs distinguish models of O11 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Each comparison states the data it uses.

## W03

**flag manifolds** · O11-003 · MSC2020 14M15 14M17

Complete flags in complex n-space · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17)

**Range.** In general let V be a vector space of dimension n over a field k and 0 < d₁ < ⋯ < d_r < n. The flag variety of this type parametrizes the chains F₁ ⊂ ⋯ ⊂ F_r in V with dim F_i=d_i. It is smooth and projective over k of dimension Σ_{i<j} n_i n_j, where the n_i are the successive differences of 0, d₁, …, d_r, n. All dimensions 1, …, n−1 give complete flags, and r=1 gives [W04](OBJECTS_11_FLAGS.md#w04). B-orbits correspond to the words with n_i letters i. Flag varieties of another reductive group are the G/P of [W06](OBJECTS_11_FLAGS.md#w06), over every field. Lines and planes in a space of dimension three both give ℙ², and no isomorphism between the two commutes with GL(V). Real complete flags form the compact manifold O(n)/O(1)ⁿ of dimension n(n−1)/2. In differential geometry a flag manifold is often K/C(S) for a compact connected Lie group K and the centralizer of a torus S. These are the G/P with G complex. They are simply connected, so this excludes the real flag manifold ℝP². For affine flag varieties see [Y30](OBJECTS_10_INCIDENCE.md#y30). The table takes complete flags over ℂ.

| Principle | Model under review |
|---|---|
| Structure | Nested subspaces of each dimension from 1 through n−1. |
| Symmetry | SL_n acts transitively with stabilizer the upper triangular Borel B at the standard flag. |
| Dimension | Complex dimension n(n−1)/2, real dimension n(n−1). |
| Classification | The variety classifies flags in a fixed ambient space. B-orbits are indexed by permutations. |
| Realization | SL_n/B also has compact smooth presentation SU(n) modulo its diagonal maximal torus. |

**G** Families are filtrations by subbundles with line bundle quotients. **T** Highest weight lines in exterior powers recover the standard flag through their common stabilizer. **Cn** Continuous functions on the compact manifold retain its topology. **Sch** Tautological quotient lines give coefficients varying over the flag variety.

**Check.** In dimension three the lines L in ℂ³ form ℙ², and the planes containing a fixed L form ℙ(ℂ³/L) ≅ ℙ¹. The complex dimensions add to three. See [Y17](OBJECTS_10_INCIDENCE.md#y17).

## W04

**Grassmannians** · O11-004 · MSC2020 14M15 14M17

Finite Grassmannian Gr(d,n) over ℂ · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general let V be a vector space of finite dimension n over a field k and 0 ≤ d ≤ n. Gr(d,V) represents the functor that sends a scheme S over k to the locally direct summands of rank d of V ⊗ 𝒪_S. It is smooth and projective of dimension d(n−d), and a point for d=0 and d=n. For a vector bundle E the same functor gives the Grassmann bundle Gr(d,E). Authors who parametrize quotients of rank d obtain Gr(n−d,V) by taking kernels. The rows of the table hold over every k with k in place of ℂ. The real Grassmannian is the compact manifold O(n)/(O(d) × O(n−d)) of dimension d(n−d), and the quaternionic one Sp(n)/(Sp(d) × Sp(n−d)) has dimension 4d(n−d). For 0<d<n the oriented d-planes in ℝⁿ form SO(n)/(SO(d) × SO(n−d)), a connected double cover of the real Grassmannian. It is simply connected for n ≥ 3 and a circle for n=2. For fixed d the real Grassmannians have the union BO(d), see [CL02](CLASSIFIERS_01_TOPOLOGY.md#cl02). Affine and Sato Grassmannians are other objects, see [AM08](OBJECTS_18_HECKE.md#am08) and [DY13](OBJECTS_21_LIMITS.md#dy13). The table takes k=ℂ and 0<d<n.

| Principle | Model under review |
|---|---|
| Structure | Parametrize d-dimensional subspaces for 0 < d < n. |
| Symmetry | GL_n acts transitively. The stabilizer P_d preserves a fixed d-plane. |
| Dimension | Complex dimension d(n−d) from graph coordinates Hom(W,ℂⁿ/W). |
| Classification | Use embedded subspaces. Quotienting again by change of ambient basis collapses all complex points to one orbit. |
| Realization | The Plücker embedding sends W to its top exterior line. |

**G** Test by locally direct summands of rank d in the trivial rank n bundle. **T** P_d stabilizes the decomposable exterior line setwise. **Cn** The compact quotient U(n)/(U(d) × U(n−d)) supports an invariant probability measure. **Sch** The universal exact sequence gives tautological subbundle and quotient coefficients.

**Check.** Gr(2,4) has complex dimension four. Imposing incidence with a fixed two-plane gives the three-dimensional divisor in [Y17](OBJECTS_10_INCIDENCE.md#y17).

## W05

**parabolic subgroups** · O11-005 · MSC2020 20G07 14M17

Parabolic subgroup P of a connected complex reductive G · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general let G be a smooth connected affine group over a field k. A parabolic subgroup is a smooth closed subgroup P over k with G/P proper, hence projective. Equivalently P contains a Borel subgroup over an algebraic closure. Over a base scheme P is smooth with parabolic geometric fibers. In characteristic p smoothness is a condition: B·ker(Frobenius) in SL₂ is not smooth and has quotient ℙ¹. For reductive G the parabolic subgroups are the P(λ), the g for which λ(t)gλ(t)⁻¹ has a limit at t → 0, with λ a one-parameter subgroup over k. G need not have a Borel subgroup over k. For the norm-one quaternions over ℝ only P=G exists. Then minimal parabolic subgroups replace B, see [W21](OBJECTS_11_ROOTS.md#w21). For a real reductive Lie group one takes the closed subgroups that contain a conjugate of a minimal one, MAN. In G(ℝ) these are the P(ℝ). In a Coxeter system (W,S) the parabolic subgroups are the conjugates of the W_J generated by J ⊂ S. For split G one has P_J=BW_JB. The two maximal P ⊃ B in GL₃ are not conjugate, while their W_J in S₃ are. The table takes G reductive over ℂ.

| Principle | Model under review |
|---|---|
| Structure | A closed subgroup containing a Borel, equivalently one with projective quotient G/P. Allow P = G. |
| Symmetry | P is self-normalizing. A Levi subgroup acts on its unipotent radical. |
| Dimension | For GL_n with diagonal block sizes b_i, dimension is Σ_i b_i² + Σ_{i<j} b_i b_j. |
| Classification | Fix a Borel and maximal torus. Subsets of simple roots specify standard parabolics by the roots of the Levi. |
| Realization | Block upper triangular matrices preserve the associated coordinate flag. |

**G** A test point preserves the flag after base change. **T** Stabilizing highest weight lines for suitable dominant weights cuts out P. **Cn** A closed subgroup permits induction of unitary representations. **Sch** A reduction of a G-torsor to P corresponds to a section of its associated flag bundle.

**Check.** The (2,2) block parabolic in GL₄ has dimension 12. The quotient therefore has dimension 16−12 = 4.

## W06

**$G/P$** · O11-006 · MSC2020 14M17 14L30

Projective homogeneous quotient over ℂ · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

**Range.** In general G is a connected reductive group over a field k and P a parabolic subgroup over k, see [W05](OBJECTS_11_FLAGS.md#w05). G/P is a smooth projective geometrically integral variety over k of dimension dim G − dim P, and (G/P)(k)=G(k)/P(k) by Borel and Tits. In the Classification row conjugacy means conjugacy under G(k). For k=ℝ the manifold G(ℝ)/P(ℝ) is compact. It has real dimension dim G − dim P and equals K/(K ∩ P(ℝ)) for a maximal compact subgroup K of G(ℝ). This also holds for connected semisimple real Lie groups with finite center, such as SO₀(n,1) for n ≥ 2 with the sphere S^{n−1} for minimal P. A projective variety with an action of G that becomes a G/P over a separable closure of k is a twisted flag variety. It is a G/P over k exactly if it has a k-point. A smooth conic without a k-point is the smallest example, with G the norm-one group of its quaternion algebra. Quotients of loop groups, such as affine flag varieties, are in [Y30](OBJECTS_10_INCIDENCE.md#y30). The table takes k=ℂ.

| Principle | Model under review |
|---|---|
| Structure | The fppf sheaf quotient G/P represents left cosets gP locally lifted to G. |
| Symmetry | Left G acts with stabilizers conjugate to P. |
| Dimension | Complex dimension dim G − dim P. The tangent space at the base point is Lie(G)/Lie(P). |
| Classification | For fixed G, G-equivariant isomorphism classes correspond to conjugacy classes of parabolics. |
| Realization | The projection G → G/P is a right P-torsor. |

**G** A map to G/P specifies a P-reduction of the trivial G-torsor. A global representative need not exist. **T** A P-module gives a homogeneous vector bundle by associated bundle construction. **Cn** The transformation groupoid retains the isotropy at each point. **Sch** The quotient stack [G∖(G/P)] is equivalent to BP by transitivity.

**Check.** For SL₂/B = ℙ¹, a section of SL₂ → ℙ¹ would supply a nowhere vanishing first column in the tautological line bundle of degree −1. Thus the identity test map has no global lift.

**References.** Brion, [Lectures on the geometry of flag varieties](https://arxiv.org/abs/math/0410240), §1, and Milne, [Reductive Groups](https://www.jmilne.org/math/CourseNotes/RG.pdf). Borel and Tits, *Groupes réductifs* (1965), treat parabolic subgroups over every field, Knapp, *Lie Groups Beyond an Introduction*, chapter VII, those of real groups, and Wenzel, *Classification of all parabolic subgroup-schemes of a reductive linear algebraic group over an algebraically closed field* (1993), the subgroup schemes that are not smooth, in characteristic above three. The right P-action on G is free. The subsequent left G-action on G/P has stabilizer P. These are different quotient operations.
