# Polarized K3 surfaces, fourfolds and higher-dimensional Shimura examples

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MD-IDs distinguish models of O17 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

The manuscript places fourfolds and higher Shimura stacks on the real eight-dimensional floor. For a fourfold that number measures the fiber. For MD11 it measures a particular parameter space. The examples below state which object is measured. Polarizations in MD10 and MD16 are classes, without an extra scalar automorphism of a chosen line bundle.

## MD10

**moduli stacks of K3 surfaces and fourfolds** · O17-010 · MSC2020 14J28 14J10

Primitively polarized K3 surfaces of degree 2d · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32) · [T17](FAMILIES_16_30.md#t17)

**Range.** In general a K3 surface over a scheme S is a smooth proper algebraic space over S whose geometric fibers are K3 surfaces as in [Y24](OBJECTS_10_SURFACES.md#y24). A polarization λ is a section of its relative Picard sheaf that is ample on the geometric fibers, and isomorphisms respect λ. For λ primitive of degree 2d the stack is separated, Deligne–Mumford and of finite type over ℤ, and smooth of relative dimension 19 over ℤ[1/2d] (Rizov). Over ℂ every λ is a multiple mλ₀ of a primitive one, so all polarizations of degree 2d form the disjoint union over m² dividing d of the primitive stacks of degree 2d/m². Fixing a lattice of rank r in the Picard group, with an ample class in it, leaves 20−r parameters, see [SX36](SUPPLEMENTAL_08_COMPLEX.md#sx36). All complex K3 surfaces form an analytic stack of dimension 20, the quotient of the non-Hausdorff manifold of marked K3 surfaces by the isometries of the K3 lattice. Automorphism groups are then discrete and can be infinite, and projective surfaces lie on countably many divisors. The table takes the primitive case over ℂ.

| Principle | Model under review |
|---|---|
| Structure | Fix d positive. Take smooth projective K3 surfaces with a primitive ample class h of square 2d. |
| Symmetry | The subgroup of automorphisms preserving h is finite. |
| Dimension | The surface has complex dimension two. The polarized stack has complex dimension 19. |
| Classification | Compare by polarized isomorphisms. Distinguish marked periods from their arithmetic quotient and ample from merely nef classes. |
| Realization | The orthogonal complement of h in the K3 lattice has signature (2,19). The ample period image excludes the relevant root hyperplanes. |

**G** In a family the class stays of type (1,1) and ample. **T** The integral H² lattice, Hodge structure and ample class are essential for polarized Torelli. **Cn** A spectral realization using the Ricci-flat metric requires specifying its Kähler class. **Sch** The primitive cohomology of a smooth family has a Gauss–Manin connection and Hodge filtration.

**Check.** The polarized period vector lies in a rank-21 complex space. Projectivizing gives dimension 20 and the isotropy equation gives dimension 19. Positivity is open. For d=2 a smooth quartic in ℙ³ supplies an example.

## MD16

**moduli stacks of K3 surfaces and fourfolds** · O17-010 · MSC2020 14J42 14J35 14J10

Polarized hyperkähler fourfolds of K3^[2] deformation type · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32)

**Range.** In general an irreducible holomorphic symplectic manifold is a simply connected compact Kähler manifold X of dimension 2m whose holomorphic two-forms are the multiples of one nowhere degenerate form. It is also called hyperkähler, a word that in [N10](OBJECTS_08_HERMITIAN.md#n10) includes flat tori and noncompact manifolds. H²(X,ℤ) carries the Beauville–Bogomolov form, of signature (3,b₂−3). The deformations of X have b₂−2 parameters, and those that keep a polarization b₂−3. For a fixed deformation type and Hilbert polynomial the polarized ones form a smooth separated Deligne–Mumford stack of dimension b₂−3. In dimension four two types are known: K3^[2] with b₂ = 23 and stacks of dimension 20, and the generalized Kummer type with b₂ = 7 and stacks of dimension 4. By a theorem of Guan b₂ is 23 or at most 8. For m = 1 one gets K3 surfaces with b₂ = 22 and dimension 19. Maps are isomorphisms that preserve the polarization. Other fourfolds are covered by [MD17](OBJECTS_17_POLARIZED.md#md17). The table takes type K3^[2] and one component.

| Principle | Model under review |
|---|---|
| Structure | Fix an admissible polarization type including Beauville–Bogomolov square and divisibility, and choose a component. Use irreducible holomorphic symplectic fourfolds deformation equivalent to the Hilbert square of a K3 surface. |
| Symmetry | Polarized automorphisms preserve the form on H² and the ample class. |
| Dimension | The fourfold has complex dimension four. The polarized deformation space has dimension 20. |
| Classification | Polarized isomorphism requires more than the numerical type. Monodromy and the Kähler cone matter in period comparisons. |
| Realization | The second cohomology lattice has rank 23. Orthogonality to one polarization gives signature (2,20). |

**G** A family of polarized K3 surfaces gives a relative Hilbert square with additional divisor data. **T** An integral Hodge isometry needs the appropriate parallel transport and cone conditions for a Torelli comparison. **Cn** The compatible metric on a complex fiber depends on a Kähler class. **Sch** The primitive H² variation gives a local period map.

**Check.** The polarized period quadric has dimension 22−2=20. Varying a degree-fixed polarized K3 supplies only 19 parameters for its Hilbert squares with a fixed induced polarization type. The extra deformation direction need not preserve the Hilbert-square presentation.

## MD17

**moduli stacks of K3 surfaces and fourfolds** · O17-010 · MSC2020 14J32 14J35 14J10

Smooth sextic Calabi–Yau fourfolds with their projective embedding · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

**Range.** In general a moduli stack of fourfolds over ℂ is the case n = 4 of the groupoid in [FL07](CLASSIFIERS_04_MIDDLE.md#fl07): smooth proper families with a polarization of Hilbert polynomial P. By Matsusaka's theorem a fixed power of the polarization is very ample, so the stack is a quotient of a quasi-projective scheme by a projective linear group. If no fiber is uniruled, as for K trivial or ample, the polarized automorphism groups are finite and the stack is separated and Deligne–Mumford (Matsusaka and Mumford). If K is semiample, its coarse space is quasi-projective (Viehweg). Fano fourfolds, polarized by −K, can have groups of positive dimension. The K-semistable ones with their singular limits have a projective good moduli space as in [MD23](OBJECTS_17_FUNCTORS.md#md23). At an unobstructed point the dimension is h¹(E)−h⁰(E)+1, where E is the extension of the tangent bundle by 𝒪 given by the polarization. It is 426 for sextics, 20 for cubics and for type K3^[2] in [MD16](OBJECTS_17_POLARIZED.md#md16), 10 for abelian fourfolds and −24 for ℙ⁴. The table takes one embedded family.

| Principle | Model under review |
|---|---|
| Structure | Use smooth degree-six hypersurfaces in ℙ⁵ over ℂ, modulo projective coordinate changes. This is one embedded family. |
| Symmetry | PGL₆ acts on the smooth open of the projective polynomial space with finite stabilizers. |
| Dimension | The fiber has complex dimension four. The quotient stack has complex dimension 426. |
| Classification | Use projective equivalence of embedded hypersurfaces. Other Calabi–Yau deformation types need their own records. |
| Realization | Adjunction gives canonical bundle 𝒪(6−6) and the hypersurface sequence gives vanishing of intermediate structure-sheaf cohomology. |

**G** A family with fixed coordinates is a map into the smooth open of the linear system. **T** Middle cohomology with the hyperplane class gives a polarized primitive Hodge structure. **Cn** A metric comparison needs a chosen Kähler class and normalization. **Sch** The universal hypersurface yields a degree-four cohomology variation.

**Check.** There are binomial(11,5)=462 sextic monomials. Removing one overall scale and 35 projective coordinate directions gives 426. The Fermat polynomial lies in the smooth open because its partial derivatives never vanish simultaneously in projective space.

## MD11

**higher Shimura stacks** · O17-011 · MSC2020 14G35 14K10

A higher-dimensional product of Siegel Shimura stacks · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32) · [T17](FAMILIES_16_30.md#t17)

**Range.** In general take any Shimura datum (G,X) as in [AM06](OBJECTS_18_SHIMURA.md#am06) and any compact open subgroup K of G(𝔸_f). The Shimura stack is the quotient stack of X × G(𝔸_f)/K by G(ℚ). It is a finite disjoint union of stacks [Γᵢ∖X] with Γᵢ = G(ℚ) ∩ gᵢKgᵢ⁻¹ and has the dimension of X. Higher is read as dim X ≥ 2. The stabilizers are finite exactly if Z(ℚ) ∩ K is finite for the center Z of G. For GL₂ over a totally real field F ≠ ℚ this group contains infinitely many units of F, which act trivially and are usually divided out. If it is finite and K′ ⊂ K is neat, open and normal, the stack is the quotient of the variety of level K′ by K/K′, hence it is defined over the reflex field. Dimension four occurs for 𝒜₂ × 𝒜₁, products of four modular curves, Hilbert modular stacks of totally real fields of degree four and unitary groups of signature (4,1). Points have automorphism groups and no higher homotopy, so as higher stacks in the sense of [PR11](CLASSIFIERS_05_DESCENT.md#pr11) these stacks are 1-truncated, and categorical height adds nothing. The table takes 𝒜₂ × 𝒜₁ at full level.

| Principle | Model under review |
|---|---|
| Structure | Use the product of the standard genus-two and genus-one Siegel data at full integral level without a marking. Higher here means higher-dimensional. It does not specify higher categorical truncation. |
| Symmetry | The product arithmetic group acts factorwise on the product of Siegel domains. Inversion on each factor contributes inertia. |
| Dimension | The classifier has complex dimension 3+1=4, hence real dimension eight. The product abelian variety has dimension three. |
| Classification | Classify ordered factors with their respective principal polarizations. Keep the splitting as part of the problem. |
| Realization | The product stack 𝒜₂ × 𝒜₁ maps to 𝒜₃ by product polarization. The map forgets the chosen decomposition. |

**G** A test gives a polarized abelian surface and a polarized elliptic curve over the same base. **T** The decomposition of the weight-one variation supplies projectors onto the two summands. **Cn** The two symmetric domains admit invariant metrics before division by the arithmetic group. **Sch** Adding compatible full levels gives transition maps for pulling back cohomological coefficients.

**Check.** The product has complex dimension four while 𝒜₃ has dimension six. A product of three pairwise nonisogenous elliptic curves permits three choices of the distinguished elliptic factor, illustrating the loss of information.

**References.** Gritsenko, Hulek and Sankaran, [The Kodaira dimension of the moduli of K3 surfaces](https://arxiv.org/abs/math/0607339), Debarre and Macrì, [On the period map for polarized hyperkähler fourfolds](https://arxiv.org/abs/1704.01439), Beauville, *Variétés kähleriennes dont la première classe de Chern est nulle* (1983), Rizov, [Moduli stacks of polarized K3 surfaces in mixed characteristic](https://arxiv.org/abs/math/0506120) (2006), Huybrechts, *Lectures on K3 Surfaces* (2016), for marked K3 surfaces, Matsusaka, *Polarized varieties with a given Hilbert polynomial* (1972), for the very ample power in MD17, Matsusaka and Mumford, *Two fundamental theorems on deformations of polarized varieties* (1964), Matsumura and Monsky, *On the automorphisms of hypersurfaces* (1963), for the finite stabilizers in MD17, Viehweg, *Quasi-projective Moduli for Polarized Manifolds* (1995), Guan, *On the Betti numbers of irreducible compact hyperkähler manifolds of complex dimension four* (2001), Liu, Xu and Zhuang, [Finite generation for valuations computing stability thresholds and applications to K-stability](https://arxiv.org/abs/2102.09405) (2022), for the moduli of Fano varieties, and Deligne, *Variétés de Shimura*. Compare [MD09](OBJECTS_17_CURVES.md#md09) and [Y24](OBJECTS_10_SURFACES.md#y24). No general dimension is assigned to all fourfold or Shimura moduli.
