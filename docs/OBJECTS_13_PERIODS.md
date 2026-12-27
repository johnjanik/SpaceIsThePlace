# Complex and p-adic period domains

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Z-IDs distinguish models of O13 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## Z11

**period domains** · O13-011 · MSC2020 32G20 14D07

Polarized weight-one complex period domain · [T17](FAMILIES_16_30.md#t17) · [T23](FAMILIES_16_30.md#t23) · [T28](FAMILIES_16_30.md#t28)

**Range.** In general a period domain D is the space of polarized Hodge structures of a fixed weight k with fixed Hodge numbers on a rational vector space H with a form Q, as defined in [Z22](OBJECTS_13_PERIODS.md#z22). Points are filtrations of H_ℂ, and two marked Hodge structures are the same if the filtrations agree. For k = 1 every nondegenerate alternating Q on a space of dimension 2g gives the Siegel space of the table. Only the arithmetic groups change, since an alternating form on a lattice has elementary divisors. Three statements hold for k = 1 and can fail for k ≥ 2: D is a Hermitian symmetric space, periods of algebraic families can move in every direction, and the quotient by an arithmetic group is an algebraic variety. All three fail for k = 3 with Hodge numbers 1,1,1,1, as [Z22](OBJECTS_13_PERIODS.md#z22) shows. Orbits of Mumford–Tate groups in D are Mumford–Tate domains. The p-adic analog is [Z23](OBJECTS_13_PERIODS.md#z23). The table takes k = 1 and a unimodular lattice.

| Principle | Model under review |
|---|---|
| Structure | Fix a unimodular integral symplectic lattice of rank 2g. Parametrize polarized Hodge filtrations with Hodge numbers (g,g) by positive complex Lagrangian g-planes. |
| Symmetry | Sp(2g,ℝ) acts transitively with stabilizer U(g). Integral changes of marking act through Sp(2g,ℤ). |
| Dimension | The Siegel upper half-space has complex dimension g(g+1)/2 and twice that real dimension. |
| Classification | Marked filtrations lie in the domain. Dividing by the integral group forgets the marking. The stack quotient retains isotropy. |
| Realization | Use complex symmetric g by g matrices with positive definite imaginary part. |

**G** Locally marked families of principally polarized abelian varieties yield holomorphic period maps. **T** Rational Hodge tensors constrain the Mumford–Tate group. The integral lattice retains extra information. **Cn** An invariant metric supports an L² Laplacian on the domain. **Sch** The tautological Hodge subbundle varies inside the fixed complexified lattice.

**Check.** For g = 1 a point τ in the upper half-plane gives ℂ/(ℤ+τℤ). Replacing τ by τ+1 changes the basis and leaves the lattice fixed. Compare [U06](OBJECTS_12_QUOTIENTS.md#u06) at level one.

## Z16

**period domains** · O13-011 · MSC2020 14F30 14G22 14M15

Weakly admissible p-adic period domain for a filtered isocrystal · [T29](FAMILIES_16_30.md#t29) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general a p-adic period domain belongs to a triple (G,b,μ) as defined in [Z23](OBJECTS_13_PERIODS.md#z23): a connected reductive group G over ℚ_p, an element b of G over the completed maximal unramified extension ℚ̆_p, and a conjugacy class μ of cocharacters. It is the weakly admissible locus in the flag variety of μ. For minuscule μ the admissible locus of [Z23](OBJECTS_13_PERIODS.md#z23) lies in it and can be smaller. In the table G is GL(D) and b is the Frobenius of D. Over a residue field larger than 𝔽_p Frobenius is semilinear, and the test uses the stable subspaces of D ⊗ ℚ̆_p. There can be more of them than over ℚ_p. For p ≠ 2 and Frobenius diag(1,−1) two lines are stable over ℚ_p. Over ℚ̆_p there is a unit u with σ(u) = −u, the vectors (1,0) and (0,u) are fixed, and infinitely many lines are stable. For Frobenius diag(1,p) the eigenlines remain the only ones. The table takes D over ℚ_p, and for L finite over ℚ_p the test over L₀ in its reading G gives the same answer as the test over ℚ̆_p.

| Principle | Model under review |
|---|---|
| Structure | Fix D over ℚ_p with invertible linear Frobenius, and a filtration type. Use the weakly admissible open in the analytic flag variety. Here the residue base is 𝔽_p. |
| Symmetry | Automorphisms of D commuting with Frobenius act on filtrations. |
| Dimension | A nonempty open in this flag variety has its analytic dimension. In the example it is one. |
| Classification | Require t_H(D) = t_N(D) and t_H(D′) ≤ t_N(D′) for each stable subspace with induced filtration. Use the sum of graded indices with multiplicity and the normalized p-valuation of the Frobenius determinant. |
| Realization | For filtration lines in dimension two the ambient flag space is the analytic projective line. |

**G** For a finite extension L of ℚ_p put the filtration on D tensor L and test every subspace of D tensor L₀ stable under the semilinear Frobenius, where L₀ is the largest unramified subfield of L. **T** Weakly admissible filtered modules over the classical finite-extension setting correspond to crystalline representations via the admissibility theorem. **Cn** A filtration alone selects no complex Hilbert norm. **Sch** On the flag variety the universal filtration restricts to this open. Existence of a relative local system is a separate question.

**Check.** Take Frobenius diag(1,p) and Fil⁰ = D_L, Fil¹ a line, Fil² = 0. Both totals equal one. The first eigenline violates the inequality exactly when it equals Fil¹. The second has Newton number one and always passes. Thus precisely the first eigenline is excluded.

**Scope and references.** The weakly admissible and admissible loci need separate tests beyond classical points. See Griffiths, *Periods of integrals on algebraic manifolds*, Rapoport and Zink, *Period Spaces for p-divisible Groups*, chapter 1, and Colmez and Fontaine, *Construction des représentations p-adiques semi-stables*. [Z22](OBJECTS_13_PERIODS.md#z22) and [Z23](OBJECTS_13_PERIODS.md#z23) give the general definitions with further sources. The records Z11 and Z16 share the use of filtrations. Their positivity and slope conditions have different meanings.

## Z22

**period domains** · O13-011 · MSC2020 32G20 14D07 32M10

Griffiths domains and Mumford–Tate domains · [T17](FAMILIES_16_30.md#t17) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | Fix a finite-dimensional vector space H over ℚ, an integer k ≥ 0, numbers h^(p,q) = h^(q,p) for p+q = k and p, q ≥ 0 with sum dim H, and a nondegenerate bilinear form Q on H, symmetric for even k and alternating for odd k. D is the set of decreasing filtrations F of H_ℂ with three properties. H_ℂ is the direct sum of the spaces H^(p,q) = Fᵖ ∩ F̄^q, and these have dimension h^(p,q). Q vanishes on Fᵖ × F^(k−p+1). For v ≠ 0 in H^(p,q) the number i^(p−q)Q(v,v̄) is positive. |
| Symmetry | The automorphisms of (H,Q) form an algebraic group G over ℚ, and G(ℝ) acts transitively on D. The stabilizer V of a point is the product of the groups U(h^(p,q)) for p > q and, if k = 2m, of O(h^(m,m)). V is compact, so every arithmetic group Γ ⊂ G(ℚ) acts properly on D. |
| Dimension | D is a complex manifold of dimension (dim G(ℝ) − dim V)/2. The horizontal tangent vectors at F are the first-order changes that move each Fᵖ inside F^(p−1). |
| Classification | For a lattice H_ℤ in H the points of D modulo Aut(H_ℤ,Q) are the isomorphism classes of Hodge structures on lattices with form isomorphic to (H_ℤ,Q), with the given Hodge numbers and polarized by the form. D is nonempty if k is odd. If k is even, it is nonempty exactly if Q has signature (a,b) with a the sum of the h^(p,q) for p−q divisible by 4. |
| Realization | D is open in its compact dual, the projective variety of all filtrations with these dimensions for which F^(k−p+1) is the orthogonal space of Fᵖ. |

**G** A polarized variation of Hodge structure on a complex manifold S whose local system is trivialized by (H,Q) is a holomorphic map S → D with horizontal derivative. If the monodromy lies in Γ, a variation gives a map S → Γ∖D that locally lifts to such maps. The map determines the variation if Γ has no torsion. Otherwise a constant map can belong to a variation with finite monodromy. **T** Let U(1) act on H^(p,q) by z^(p−q), the inverse of the action of the unit circle in [AC07](CLASSIFIERS_11_COEFFICIENTS.md#ac07). The smallest algebraic subgroup M of G over ℚ whose real points contain the image is the Mumford–Tate group of the point. Its invariants in tensor products of copies of H and its dual are the rational tensors of type (p,p). Some authors call M the Hodge group and add the scalars to the Mumford–Tate group. **Cn** If V is a torus, L² harmonic forms on D with values in homogeneous line bundles realize discrete series representations of G(ℝ) by a theorem of Schmid. **Sch** The p-adic analog is [Z23](OBJECTS_13_PERIODS.md#z23). A point of D alone gives no p-adic filtration.

Types with negative p or q are reduced to this case by a Tate twist, which adds the same number to all p and q and leaves the domain unchanged. All tangent directions are horizontal for k = 1, the case of [Z11](OBJECTS_13_PERIODS.md#z11), and for k = 2 with h^(2,0) = 1. In both cases D is a Hermitian symmetric space, with two components in the second, and Γ∖D is a quasi-projective variety by the theorem of Baily and Borel. In general let K be a maximal compact subgroup of G(ℝ) that contains V. D is called classical if the projection D → G(ℝ)/K is holomorphic for an invariant complex structure on G(ℝ)/K. If G(ℝ) is simple and D is not classical, then Γ∖D carries no structure of an algebraic variety for any infinite, finitely generated discrete subgroup Γ of G(ℝ) (Griffiths, Robles and Toledo). The case k = 3 with Hodge numbers 1,1,1,1 is of this kind.

Let φ be a point of D with Mumford–Tate group M. The orbit M(ℝ)φ is a Mumford–Tate domain. It is a closed complex submanifold of D, and all its points have Mumford–Tate groups inside M. It is one point exactly if M is a torus, and then φ has complex multiplication.

Without a polarization the stabilizer can be noncompact. For marked K3 surfaces with the cup product on all of H², of signature (3,19), the lines spanned by v with Q(v,v) = 0 and Q(v,v̄) > 0 form a space of dimension 20 with stabilizer SO(2) × O(1,19). An arithmetic group does not act properly on it. Mixed Hodge structures with a fixed weight filtration and polarized graded parts have classifying spaces of their own (Pearlstein). Such a space maps onto the product of the domains of the graded parts, and each fiber is isomorphic to some ℂ^m.

**Evidence.** Griffiths, *Periods of integrals on algebraic manifolds* (1968), and Carlson, Müller-Stach and Peters, *Period Mappings and Period Domains* (second edition 2017), for D, horizontal maps and the compact dual. Green, Griffiths and Kerr, *Mumford–Tate Groups and Domains* (2012). Griffiths, Robles and Toledo, [Quotients of non-classical flag domains are not algebraic](https://arxiv.org/abs/1303.0252). Pearlstein, [Variations of mixed Hodge structure, Higgs fields, and quantum cohomology](https://arxiv.org/abs/math/9808106). Schmid, *L²-cohomology and the discrete series* (1976). Baily and Borel, *Compactification of arithmetic quotients of bounded symmetric domains* (1966).

**Loss.** A point of D forgets the variety from which the Hodge structure comes, and the lattice unless H_ℤ is fixed. The map from D to the symmetric space of G(ℝ) forgets the position in the fiber K/V.

**Check.** The complexified Lie algebra of G is Sym² of H_ℂ for odd k and Λ² for even k, with types shifted by (−k,−k). Its parts of type (−r,r) with r ≥ 1 add up to the tangent space of D, and r = 1 is the horizontal part. For k = 3 and Hodge numbers 1,1,1,1 take vectors eₚ of type (p,3−p). The products eₚe_q have type (−r,r) for p+q = 3−r. There are 2, 1 and 1 of them for r = 1, 2, 3. So D has dimension 4 = (10−2)/2, with 2 horizontal directions. For k = 2 the Hodge numbers 1,n,1 give the parts n and 0. The numbers 2,n,2 give 2n and 1, so one direction is not horizontal.

## Z23

**period domains** · O13-011 · MSC2020 14G22 14F30 14M15

p-adic period domains of a triple (G,b,μ) · [T29](FAMILIES_16_30.md#t29) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | ℚ̆_p is the completed maximal unramified extension of ℚ_p with Frobenius σ. G is a connected reductive group over ℚ_p, b an element of G(ℚ̆_p), and μ a conjugacy class of cocharacters of G over an algebraic closure of ℚ_p, with field of definition E. 𝓕 is the flag variety of filtrations of type μ, as an analytic space over Ĕ = Eℚ̆_p. A point x of 𝓕 makes V ⊗ ℚ̆_p with the Frobenius bσ a filtered isocrystal for every representation V of G. The domain 𝓕^wa consists of the points for which all of them are weakly admissible. |
| Symmetry | The group J_b(ℚ_p) of all g in G(ℚ̆_p) with g⁻¹bσ(g) = b acts on 𝓕^wa. |
| Dimension | 𝓕 is projective, and its dimension is the number of roots α of G with ⟨α,μ⟩ > 0. 𝓕^wa is open in 𝓕, so it is empty or has the same dimension. |
| Classification | Replacing b by gbσ(g)⁻¹ gives an isomorphic domain. 𝓕^wa is nonempty exactly if the class of b is acceptable for μ: its Newton point is at most the Galois average of μ in the dominance order. For GL_n this means that the Newton polygon of b lies on or above the Hodge polygon of μ and has the same end point. |
| Realization | For G = GL₂ and μ = (1,0) the space 𝓕 is the projective line of all lines F¹. The part 𝓕^wa depends on b, as the Check shows. |

**G** On the curve of [Z12](OBJECTS_13_CURVES.md#z12) b defines a G-bundle E_b, with the sign of [Z19](OBJECTS_13_DESCENT.md#z19). For minuscule μ a point x of 𝓕 over a complete algebraically closed field C changes E_b at the point of the curve that belongs to C into a G-bundle E_(b,x). The point x is admissible if E_(b,x) is trivial. **T** A weakly admissible point over a finite extension L of Ĕ gives a tensor functor from the representations of G to crystalline representations of the Galois group of L, by the theorem of Colmez and Fontaine. **Cn** The data contain no Hilbert space. The locally profinite group J_b(ℚ_p) acts on the étale cohomology of 𝓕^wa. **Sch** For minuscule μ the admissible points form an open part 𝓕^a, and the trivializations of the bundles E_(b,x) form a G(ℚ_p)-torsor over it. For compact open K in G(ℚ_p) its quotient by K is the local Shimura variety of level K, étale over 𝓕^a.

A filtered isocrystal N has a Newton number t_N(N), the p-adic valuation of the determinant of its Frobenius, and a Hodge number t_H(N) = Σ i·dim grⁱ of its filtration. It is weakly admissible if t_H(N) = t_N(N) and t_H(N′) ≤ t_N(N′) for every subspace N′ over ℚ̆_p that is stable under Frobenius, with the induced filtration. For 𝓕^wa it is enough to test one faithful representation of G.

Let μ be minuscule. A trivial bundle E_(b,x) occurs only if b lies in the set B(G,μ) of Kottwitz, which for GL_n is the set of acceptable classes. For such b every admissible point is weakly admissible, and over finite extensions of Ĕ the two conditions agree by the theorem of Colmez and Fontaine. Over larger fields they can differ. For the basic b in B(G,μ) Chen, Fargues and Shen prove that 𝓕^a = 𝓕^wa holds exactly if (G,μ) is fully Hodge–Newton decomposable. For GL_n and μ = (1,…,1,0,…,0) with d ones, 0 < d < n, this means d(n−d) ≤ n, so d = 1 or d = n−1 or n = 4 with d = 2. For n = 5 and d = 2 the isocrystal is simple, so all points of 𝓕 are weakly admissible, and some of them are not admissible. If μ is not minuscule, a filtration does not determine a change of E_b, and the admissible locus is defined in an affine Grassmannian instead of 𝓕.

The domains of Griffiths over ℂ stand in [Z22](OBJECTS_13_PERIODS.md#z22). Two classical p-adic domains lie in projective space of dimension n−1. For GL_n, basic b of slope 1/n and μ = (1,0,…,0) the domain is the whole space, the target of the period map of Lubin and Tate. For the trivial isocrystal and μ = (n−1,−1,…,−1) it is the complement of all hyperplanes defined over ℚ_p, the space of Drinfeld. The analog over a finite field 𝔽_q uses no Frobenius. For a vector space V over 𝔽_q a filtration of V ⊗ L over an extension field L is semistable if the number (Σ i·dim grⁱ)/dim of every subspace V′ ≠ 0 of V is at most that of V. The semistable filtrations form an open part of the flag variety, for lines in 𝔽_qⁿ the complement of all hyperplanes defined over 𝔽_q.

**Evidence.** Rapoport and Zink, *Period Spaces for p-divisible Groups* (1996), chapter 1, for the weakly admissible domains. Rapoport and Viehmann, [Towards a theory of local Shimura varieties](https://arxiv.org/abs/1401.2849), Proposition 3.1, with the theorem of Fontaine and Rapoport on nonemptiness. Colmez and Fontaine, *Construction des représentations p-adiques semi-stables* (2000). Chen, Fargues and Shen, [On the structure of some p-adic period domains](https://arxiv.org/abs/1710.06935), and Görtz, He and Nie, [Fully Hodge–Newton decomposable Shimura varieties](https://arxiv.org/abs/1610.05381), for the comparison of the loci. Dat, Orlik and Rapoport, *Period Domains over Finite and p-adic Fields* (2010), and Orlik, [The fundamental group of period domains over finite fields](https://arxiv.org/abs/0711.3728), for finite fields.

**Loss.** The isocrystal and the filtration forget lattices, so a point gives a p-divisible group at most up to isogeny. Weak admissibility at a point over a large field does not produce a Galois representation.

**Check.** Take G = GL₂. For b of slope 1/2 and μ = (1,0) no line is stable, so 𝓕^wa = ℙ¹, and J_b(ℚ_p) is the group of units of the quaternion division algebra over ℚ_p. For b = diag(1,p) and μ = (1,0) the two stable lines have Newton numbers 0 and 1, and only the first condition excludes a point. So 𝓕^wa is ℙ¹ without one point, as in [Z16](OBJECTS_13_PERIODS.md#z16), and J_b(ℚ_p) is the group of diagonal matrices. For b = 1 and μ = (1,−1) the stable lines are those defined over ℚ_p, all with Newton number 0. So 𝓕^wa = ℙ¹∖ℙ¹(ℚ_p), and J_b(ℚ_p) = GL₂(ℚ_p).
