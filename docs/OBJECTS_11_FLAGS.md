# Flags, stabilizers and homogeneous quotients

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

W-IDs distinguish models of O11 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Each comparison states the data it uses.

## W03

**flag manifolds** · O11-003 · MSC2020 14M15 14M17

Complete flags in complex n-space · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17)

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

| Principle | Model under review |
|---|---|
| Structure | The fppf sheaf quotient G/P represents left cosets gP locally lifted to G. |
| Symmetry | Left G acts with stabilizers conjugate to P. |
| Dimension | Complex dimension dim G − dim P. The tangent space at the base point is Lie(G)/Lie(P). |
| Classification | For fixed G, G-equivariant isomorphism classes correspond to conjugacy classes of parabolics. |
| Realization | The projection G → G/P is a right P-torsor. |

**G** A map to G/P specifies a P-reduction of the trivial G-torsor. A global representative need not exist. **T** A P-module gives a homogeneous vector bundle by associated bundle construction. **Cn** The transformation groupoid retains the isotropy at each point. **Sch** The quotient stack [G∖(G/P)] is equivalent to BP by transitivity.

**Check.** For SL₂/B = ℙ¹, a section of SL₂ → ℙ¹ would supply a nowhere vanishing first column in the tautological line bundle of degree −1. Thus the identity test map has no global lift.

**References.** Brion, [Lectures on the geometry of flag varieties](https://arxiv.org/abs/math/0410240), §1, and Milne, [Reductive Groups](https://www.jmilne.org/math/CourseNotes/RG.pdf). The right P-action on G is free. The subsequent left G-action on G/P has stabilizer P. These are different quotient operations.
