# Q08 · Mirror symmetry, string dualities and dual groups

[Coverage](COVERAGE_MATRIX.md#physics-theories-and-structures) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Two arrows may use similar formulas and still have different mathematical status. Each scope label applies only to the comparison stated here. A consistency check of an involution cannot establish equivalence of complete theories.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## PH30

**Mirror symmetry — Symplectic and complex algebraic geometry** · Q08-030 · MSC2020 53D37 14J33 18G70

Homological mirror symmetry for an elliptic curve and its mirror torus · [T18](FAMILIES_16_30.md#t18) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Fix compatible complex and complexified symplectic parameters |
| Symmetry | Translations and flat local systems enter the dictionary |
| Dimension | The elliptic curve has complex dimension one and the torus real dimension two |
| Classification | Compare the bounded derived category of coherent sheaves with the corresponding enlarged Fukaya category |
| Realization | Floer morphisms match algebraic morphism spaces |

**G** Vary objects on each side. **T** Track composition beyond dimensions. **Cn** No unitary transform is asserted. **Sch** Use the category conventions of Polishchuk and Zaslow as completed by Kreussler.

**Scope.** Theorem. In their elliptic-curve model there is a categorical equivalence with a quasi-inverse up to isomorphism. See [PH17](CLASSIFIERS_08_GRAVITY.md#ph17). Kontsevich’s conjecture asks for a Calabi–Yau manifold X with mirror X∨ that the bounded derived category of coherent sheaves on X be equivalent to the split-closed derived Fukaya category of X∨. If the Fukaya category is taken over the Novikov field as in PH17, X is a variety over this field. On the torus of area one the polygon sums converge with exp(2πiτ) in place of T if Im τ > 0, and the mirror is the elliptic curve ℂ/(ℤ+ℤτ) over ℂ. For dimension n the mirror exchanges h^(p,q) and h^(n−p,q). For threefolds the periods of X∨ predict the genus-zero Gromov–Witten invariants of X, the virtual counts of its rational curves. In physics both give the same superconformal theory with the A-model and the B-model exchanged. For Fano varieties the mirror is a function on a noncompact space, a Landau–Ginzburg model as in [NQ32](OBJECTS_19_CATEGORIES.md#nq32).

**Loss.** A match of object counts or ranks does not verify composition.

**Check.** Hom from the structure sheaf to the skyscraper sheaf at a point is one-dimensional. Horizontal and vertical mirror circles meet once, giving one Floer generator.

## PH31

**T-duality — Related string backgrounds** · Q08-031 · MSC2020 81T30 81T33

Free closed-string compact boson on a circle of radius R with α′ positive · [T23](FAMILIES_16_30.md#t23) · [T37](FAMILIES_31_45.md#t37)

| Principle | Physics review |
|---|---|
| Structure | Label states by integer momentum n and winding w |
| Symmetry | Exchange n and w while replacing R by α′/R |
| Dimension | Compact dimension stays one |
| Classification | Use p_L and p_R equal to n/R plus and minus wR/α′ respectively |
| Realization | Right-moving oscillators reflect |

**G** Vary R above zero. **T** Track left and right sectors. **Cn** Compare paired spectra. **Sch** Keep the charge lattice.

**Scope.** Theorem. The free compact-boson transformation preserves the spectrum and squares to the identity on radius, labels and oscillators. At R = √α′ a lift to vertex operators that fixes the left-moving ones squares to (−1)ⁿ⁺ʷ. On a circle bundle with flux H T-duality exchanges the first Chern class with the integral of H over the fiber (Bouwknegt, Evslin and Mathai). The string coupling changes to g_s√α′/R, and an odd number of T-dualities exchanges types IIA and IIB. This is duality in the sense (f) of [SX41](SUPPLEMENTAL_05_MEANINGS.md#sx41).

**Loss.** Dropping winding destroys the symmetry. General backgrounds need additional conditions.

**Check.** Substitution fixes p_L and negates p_R. The radius √α′ is fixed.

## PH32

**S-duality — Strong/weak coupling regimes** · Q08-032 · MSC2020 81T13 81T60 81T35

Montonen–Olive comparison for four-dimensional N = 4 supersymmetric Yang–Mills with simply laced algebra · [T23](FAMILIES_16_30.md#t23) · [T37](FAMILIES_31_45.md#t37)

| Principle | Physics review |
|---|---|
| Structure | Record gauge group, line lattice, discrete data and complex coupling τ |
| Symmetry | Exchange electric and magnetic charges and, at zero discrete theta angle, dualize the group |
| Dimension | Four-dimensional coupling is distinct from the complex structure parameter of an auxiliary torus even when identified by compactification |
| Classification | Compare theories with compatible choices of global form |
| Realization | The six-dimensional (2,0) construction on a torus motivates cycle exchange |

**G** Vary couplings. **T** Weights exchange with coweights. **Cn** Track line operators. **Sch** Twisting and compactifying enter [LI10](CLASSIFIERS_07_DUALITIES.md#li10).

**Scope.** Physical prediction. S acts by τ ↦ −1/τ and (e,m) ↦ (−m,e) for τ = θ/2π + 4πi/g². The inverse reverses the charge rotation. The line lattice is the group of the charges (e,m) of all line operators, with e in the weight lattice of the algebra and m in its coweight lattice, the dual of the root lattice. It is a maximal group of such pairs for which ⟨e,m′⟩ − ⟨e′,m⟩ is an integer for any two of them. At θ = 0 S replaces g²/4π by its inverse and so exchanges strong and weak coupling. The theory has a connection, six adjoint scalars and four adjoint Weyl fermions, and its action is the reduction of ten-dimensional super Yang–Mills theory together with a θ-term. Its vacua on flat space are the commuting sextuples of constant scalars up to conjugation. If the algebra has roots of two lengths with lacing number r, S acts by τ ↦ −1/(rτ) and passes to the dual algebra. The (2,0) theory in six dimensions is a superconformal theory with sixteen Poincaré supercharges of one chirality, whose reduction on a torus of modulus τ gives the N = 4 theory with coupling τ. It is labeled by a simply laced algebra, or is a free tensor multiplet, and has no known Lagrangian in the interacting case. Free Maxwell theory has the duality F ↦ ⋆F, type IIB strings and the N = 2 theory with group SU(2) and four flavors have an action of SL₂(ℤ).

**Loss.** The coupling alone forgets charge conjugation and global form.

**Check.** S twice fixes τ but sends (e,m) to (−e,−m). At τ = i the coupling is already fixed by S.

## PH33

**AdS/CFT — Bulk gravity and boundary conformal theory** · Q08-033 · MSC2020 81T35 83E05 81T60

Type IIB on AdS₅ × S⁵ with flux N and the four-dimensional N = 4 gauge theory · [T14](FAMILIES_01_15.md#t14) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

| Principle | Physics review |
|---|---|
| Structure | Both factors have the radius L with L⁴ = 4πg_sNα′², and S⁵ carries N units of flux of the self-dual five-form. Take the universal cover of AdS₅, boundary conditions and the interacting SU(N) sector |
| Symmetry | SO(4,2) and SO(6) match conformal and R-symmetries up to covers |
| Dimension | Ten bulk dimensions split into five plus five with four boundary dimensions |
| Classification | The proposed dictionary matches states and observables |
| Realization | Large N and large ’t Hooft coupling with weak string coupling support the classical supergravity approximation |

**G** Vary boundary sources. **T** Match symmetry representations. **Cn** Keep the observable algebra. **Sch** Distinguish the boundary construction in [PH20](CLASSIFIERS_08_GRAVITY.md#ph20).

**Scope.** Conjecture. Full duality would allow reconstruction on the matched sector. Classical supergravity alone supplies no inverse for all finite-N observables. The dictionary equates the string partition function with boundary value φ₀ with the generating function ⟨exp ∫ φ₀𝒪⟩ of the gauge theory. In the ’t Hooft limit N grows at fixed λ = g²N with g² = 4πg_s. Then the five-dimensional Newton constant has G_N/L³ = π/(2N²) and measures quantum corrections, so that perturbation theory in G_N around a classical solution is the bulk side of the 1/N expansion, and α′/L² = λ^(−1/2) measures string corrections. At finite N the observables of the theory on S³ act irreducibly on its Hilbert space, so the global algebra has type I, while algebras of smaller regions are expected to have type III₁. In general the conjecture pairs quantum gravity on spacetimes asymptotic to AdS in d+1 dimensions times a compact factor with a conformal theory in d dimensions. Further pairs are M-theory on AdS₄ × S⁷ and AdS₇ × S⁴ with the theories on M2-branes and M5-branes.

**Loss.** A leading large-N limit discards subleading terms. String-scale and loop corrections involve distinct parameters.

**Check.** Gauge algebra dimension N²−1 and its leading approximation N² differ by one. The product geometry has opposite curvature signs on its factors and zero mixed sectional curvature for nondegenerate mixed planes.

## PH34

**Langlands duality — Reductive groups and dual root data** · Q08-034 · MSC2020 20G07 17B22 14D24

Connected split reductive group with chosen split maximal torus · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Use the based root datum including integral character and cocharacter lattices |
| Symmetry | Exchange roots and coroots and transpose the perfect lattice pairing |
| Dimension | Rank is preserved |
| Classification | The dual datum specifies the complex Langlands dual group up to isomorphism |
| Realization | Representations of the dual group enter geometric Satake |

**G** Track torus homomorphisms. **T** See [LC07](CLASSIFIERS_06_GEOMETRY.md#lc07). **Cn** Root data alone give no Hilbert representation. **Sch** A tensor category requires coefficients.

**Scope.** Theorem. Dualizing the based root datum twice recovers it. This is duality in the sense (e) of [SX41](SUPPLEMENTAL_05_MEANINGS.md#sx41). For a reductive group over a field that need not split, the absolute Galois group acts on the based root datum of the split form through a finite quotient. A pinning lifts this action to the dual group, and the L-group is their semidirect product. This statement does not assert every Langlands correspondence.

**Loss.** The Lie algebra alone omits the isogeny type. Nonsplit L-groups also require Galois action.

**Check.** SL₂ has dual PGL₂. Dualizing again recovers the simply connected form.

### Sources and related records

[Elliptic mirror theorem](https://arxiv.org/abs/math/9801119) and [its completed proof](https://arxiv.org/abs/math/0012018) · Sheridan, [Homological mirror symmetry for Calabi–Yau hypersurfaces in projective space](https://arxiv.org/abs/1111.0632), over the Novikov field · [Target-space duality](https://arxiv.org/abs/hep-th/9401139) · [Order of T-duality on states](https://arxiv.org/abs/1707.08888) · [Line operators and discrete theta angles](https://arxiv.org/abs/1305.0318) · [Kapustin–Witten](https://arxiv.org/abs/hep-th/0604151) · [Maldacena](https://arxiv.org/abs/hep-th/9711200) · Kontsevich, *Homological algebra of mirror symmetry* (1995) · Candelas, de la Ossa, Green and Parkes, *A pair of Calabi–Yau manifolds as an exactly soluble superconformal theory* (1991) · Hori and Vafa, [Mirror symmetry](https://arxiv.org/abs/hep-th/0002222) · [T-duality with H-flux](https://arxiv.org/abs/hep-th/0306062) · Polchinski, *String Theory*, volume II · Argyres, Kapustin and Seiberg, [On S-duality for non-simply-laced gauge groups](https://arxiv.org/abs/hep-th/0603048) · Witten, *Geometric Langlands from six dimensions* (2009) · Seiberg and Witten, *Monopoles, duality and chiral symmetry breaking in N=2 supersymmetric QCD* (1994) · Witten, *Anti-de Sitter space and holography* (1998) · Aharony, Gubser, Maldacena, Ooguri and Oz, *Large N field theories, string theory and gravity* (2000) · Witten, [Gravity and the crossed product](https://arxiv.org/abs/2112.12828) · Buchholz, D’Antoni and Fredenhagen, *The universal structure of local algebras* (1987) · Borel, *Automorphic L-functions* (1979) · [Geometric Satake](https://arxiv.org/abs/math/0401222).
