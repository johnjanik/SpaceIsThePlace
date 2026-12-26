# X07 · Integral structures on realizations

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft by Claude, 2026-12-26. Human review pending. Lean unassessed.

A lattice in a finite-dimensional vector space over the field of fractions of a Dedekind domain A is a finitely generated A-submodule that spans the space. Integral cohomology groups are taken modulo torsion.

The first MSC2020 code is primary. G examines test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## SX61

**integral lattices** · X07-017 · MSC2020 11F80 14F30 14F20 11R33

Lattices in the realizations of a motive · [T27](FAMILIES_16_30.md#t27) · [T44](FAMILIES_31_45.md#t44)

| Principle | Supplemental review |
|---|---|
| Structure | M is a motive over a number field k with coefficients in a number field E with ring of integers 𝒪. It has a Betti realization M_B, a finite-dimensional E-space, for an embedding of k into ℂ, and λ-adic realizations M_λ ≅ M_B ⊗_E E_λ with an action of G_k. An integral structure on M is an 𝒪-lattice T in M_B such that T_λ = T ⊗ 𝒪_λ is stable under G_k for every finite place λ of E. |
| Symmetry | A map (M,T) → (M′,T′) is a map of motives that sends T into T′. Two integral structures on M are the same if an automorphism of M carries one to the other. Multiplication by an element of E^× is such an automorphism. |
| Dimension | T is a projective 𝒪-module, and its rank is the dimension of M_B over E. The reduction T/λT is a representation of G_k of the same dimension over the residue field of λ. |
| Classification | T is determined by the lattices T_λ. A family of stable lattices in all M_λ comes from an integral structure exactly if it agrees with the completions of one integral structure at all but finitely many λ. For M ≠ 0 and a single λ the stable lattices in M_λ form finitely many classes up to scaling exactly if M_λ is irreducible. |
| Realization | For X smooth and projective over k the image of Hⁱ(X(ℂ),ℤ) in rational cohomology is an integral structure on Hⁱ(X) with coefficients ℚ. Its intersection with the realization of a direct summand is one for the summand. The lattices T_λ of an integral structure also give one for every other embedding of k. |

**G** If M_λ has dimension at least two, the lattices in it up to scaling are the vertices of the building of its projective linear group, as in [W07](OBJECTS_11_BUILDINGS.md#w07). The stable ones are the vertices fixed by G_k. **T** Tensor products, duals and direct sums of integral structures are integral structures. Stable lattices with the maps between them do not form an abelian category: multiplication by 2 on the lattice ℤ has kernel and cokernel zero there and no inverse. **Cn** For E = ℚ a Euclidean norm on T ⊗ ℝ gives the flat torus (T ⊗ ℝ)/T. Its Laplace operator has the eigenvalues 4π²‖ξ‖² for ξ in the dual lattice, and its volume is e^(−deg T) with the degree of [U23](OBJECTS_12_MODELS.md#u23). **Sch** A smooth and proper formal scheme over the integers of ℂ_p has a cohomology with coefficients in the ring A_inf that specializes to its étale, de Rham and crystalline cohomology with integral coefficients (Bhatt, Morrow and Scholze).

**De Rham and crystalline lattices.** Let X over k have a smooth projective model over 𝒪_k[1/N], where 𝒪_k is the ring of integers of k. The de Rham cohomology of the model is a lattice over 𝒪_k[1/N] in the de Rham realization of X. Two models become isomorphic after N is enlarged, so their lattices agree at almost all places. Let v be a place above p that does not divide N, with k_v unramified over ℚ_p. The completion of the lattice at v is the crystalline cohomology of the special fiber and carries a Frobenius. For i ≤ p−2 this lattice, with its filtration and Frobenius, determines the lattice of integral p-adic étale cohomology by the theory of Fontaine and Laffaille. Over ℂ the comparison of T with a de Rham lattice has a determinant with respect to bases of the two lattices, which is defined up to units.

**Norms and degrees.** Let λ have the residue field with q elements and the uniformizer ϖ. The norm ‖x‖ = min{q^(−m) : x ∈ ϖ^m T_λ} for x ≠ 0 in M_λ has T_λ as its unit ball, and −log_q ‖x‖ is the norm that [W07](OBJECTS_11_BUILDINGS.md#w07) gives for the lattice T_λ, written additively. A Hermitian metric on T ⊗ ℂ for each embedding of E into ℂ, compatible with complex conjugation, adds the norms at infinity, and [U23](OBJECTS_12_MODELS.md#u23) defines the degree of the resulting Hermitian bundle over 𝒪. T alone has no degree.

**More coefficients.** If a semisimple ℚ-algebra A of finite dimension acts on M and 𝔄 is an order in A, Burns and Flach ask for a lattice T that is stable under 𝔄 and G_k and for which T ⊗ ℤ_ℓ is projective over 𝔄 ⊗ ℤ_ℓ for all ℓ. For a maximal order every stable lattice is projective. For 𝔄 = ℤ[C₂] acting on ℚ(0) through the trivial character there is none, since H²(C₂,ℤ) = ℤ/2 and projective modules have no cohomology in positive degrees.

**Quadratic forms.** There an integral lattice is a lattice with a symmetric bilinear form whose values are integers, as in [FL17](CLASSIFIERS_04_EXCEPTIONAL.md#fl17). The condition is on the form. The lattice ½ℤ in ℚ is an integral structure on ℚ(0), and with the form xy it takes the value ¼.

**Evidence.** Definition. Fontaine, *Valeurs spéciales des fonctions L des motifs* (1992), and Burns and Flach, *Tamagawa numbers for motives with (non-commutative) coefficients* (2001), for lattices in motives. Fontaine and Laffaille, *Construction de représentations p-adiques* (1982), and Fontaine and Messing, *p-adic periods and p-adic étale cohomology* (1987), for small degrees. Bhatt, Morrow and Scholze, [Integral p-adic Hodge theory](https://arxiv.org/abs/1602.03148) (2018). Serre, *Abelian ℓ-adic Representations and Elliptic Curves* (1968), for stable lattices.

**Loss.** The realizations M_λ and all Euler factors forget T. The representations T_λ/λT_λ for two stable lattices have the same semisimplification, by the theorem of Brauer and Nesbitt, and need not be isomorphic.

**Check.** Let E now be an elliptic curve over ℚ, and let the coefficients be ℚ. The integral structures on h¹(E) up to sameness correspond to the elliptic curves over ℚ isogenous to E, up to isomorphism over ℚ. For y² = x³−x there are four of them, and one is y² = x³+4x. The map (x,y) ↦ (y²/x², y(−1−x²)/x²) between the two has the kernel of order two generated by (0,0). So both have the same number of points modulo every odd prime. Over 𝔽₃ both have four points. For the first curve they form the group (ℤ/2)², for the second ℤ/4. This group is the cokernel of 1−Frob₃ on the lattice T₂ of the Tate module. So the lattices differ, while the rational representations are isomorphic.
