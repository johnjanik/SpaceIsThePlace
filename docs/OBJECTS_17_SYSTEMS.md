# Representations, character varieties and local systems

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MD-IDs distinguish models of O17 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Let C be a smooth projective connected complex curve of genus g ≥ 2 with a chosen basepoint, Γ its topological fundamental group, and G = GL_n unless specified. Use the underlying reduced space when saying variety. A change of frame, passage to a quotient stack, semisimplification and change of coefficient theory are different operations.

## MD05

**character and representation varieties** · O17-005 · MSC2020 14D20 14L30

Framed representation scheme and variety · [T26](FAMILIES_16_30.md#t26) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | The affine scheme Hom(Γ,G) imposes the surface relation that the product of g commutators equals the identity on 2g matrices. [LC12](CLASSIFIERS_06_GEOMETRY.md#lc12) defines such a scheme for every finitely generated group and every complex reductive group. |
| Symmetry | Changing the frame acts by simultaneous conjugation. The stabilizer is the centralizer of the image. |
| Dimension | At a complex irreducible representation the scheme is smooth of dimension (2g−1)n²+1. At other points compute tangent and local dimensions separately. |
| Classification | Classify homomorphisms in a fixed basis. For g ≥ 2 the scheme is irreducible and reduced, so the variety keeps all its infinitesimal tests. |
| Realization | Choose a basis of the fiber of a Betti local system at the basepoint. |

**G** On a commutative complex algebra R use tuples of invertible R-matrices satisfying the relation. **T** Tensor constructions transport each tuple to new monodromy matrices. **Cn** Unitary matrices give a compact real form. General complex monodromy need not be unitary. **Sch** The tangent space at ρ consists of group 1-cocycles for the conjugation action on endomorphisms.

**Check.** For n=1 every commutator is trivial. The representation variety is (ℂ×)^(2g). Its dimension 2g agrees with the formula.

## MD18

**character and representation varieties** · O17-005 · MSC2020 14M35 14L24 14D22

Affine character variety · [T26](FAMILIES_16_30.md#t26) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | Take the affine geometric invariant theory quotient of the representation variety [MD05](OBJECTS_17_SYSTEMS.md#md05) by conjugation. [LC12](CLASSIFIERS_06_GEOMETRY.md#lc12) defines it for every finitely generated group and every complex reductive group. |
| Symmetry | The closed orbit in a quotient fiber has reductive stabilizer. Scalars fix every representation. |
| Dimension | At an irreducible class the complex dimension is (2g−2)n²+2 after subtracting n²−1 orbit directions. |
| Classification | Complex points correspond to completely reducible representations up to conjugation. A nonclosed orbit maps to the class of its semisimplification. |
| Realization | Invariant regular functions include traces of words in the generators. |

**G** A family of representations induces a map to the quotient. A quotient map from a test scheme need not supply a chosen family. **T** Semisimplification loses extensions between simple factors. **Cn** On the unitary locus the traces are characters of finite-dimensional ∗-representations of the full group C∗-algebra of Γ. The reduced algebra has no nonzero ones, since Γ is nonamenable. **Sch** At smooth irreducible classes first cohomology with endomorphism coefficients describes tangent directions.

**Check.** Send one generator to a two-by-two unipotent Jordan block and all others to the identity. Conjugating by diag(t,1) scales the off-diagonal entry by t. The limit is the trivial representation. The quotient identifies these two distinct isomorphism classes.

## MD13

**$\operatorname{LocSys}_G(X)$** · O17-013 · MSC2020 14D23 14F35

Classical Betti local-system stack · [T32](FAMILIES_31_45.md#t32) · [T04](FAMILIES_01_15.md#t04) · [T26](FAMILIES_16_30.md#t26)

**Range.** [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) defines the Betti stack for every connected space X with a universal cover and every affine group scheme G, flat and of finite presentation over a ring. It is the quotient of the scheme of homomorphisms π₁(X) → G by conjugation, and it depends on X only through π₁(X). The derived stack Map(X,BG) depends on the homotopy type of X. For X = S² the classical stack is BG, of dimension −dim G, and the derived one has virtual dimension −2 dim G. The other two readings of the symbol are the de Rham stack in [CL18](CLASSIFIERS_01_COEFFICIENTS.md#cl18) and [MD19](OBJECTS_17_SYSTEMS.md#md19) and the étale one in [CL19](CLASSIFIERS_01_COEFFICIENTS.md#cl19) and [MD20](OBJECTS_17_SYSTEMS.md#md20). For X smooth and projective over ℂ the Betti and the de Rham stack agree analytically. Their algebraic structures can differ, as for GLₙ on a curve with g ≥ 1. The dimension formula of the table belongs to surface groups with g ≥ 2 and to GLₙ. For connected reductive G with center Z(G) it reads (2g−2) dim G + dim Z(G) at irreducible points.

| Principle | Model under review |
|---|---|
| Structure | Use the quotient stack of the representation scheme MD05 by change of basis. Its complex points form the groupoid of rank-n local systems on the analytic curve. |
| Symmetry | Automorphisms of a local system are invertible endomorphisms commuting with monodromy. |
| Dimension | At an irreducible point the classical stack dimension is (2g−2)n²+1. The coarse dimension is larger by the scalar stabilizer dimension. |
| Classification | Keep all isomorphisms and nonsplit extensions. Apply the character map of MD18 only when the affine quotient is requested. |
| Realization | The Riemann–Hilbert correspondence for the smooth proper complex curve compares flat connections and Betti local systems analytically. |

**G** A test family allows a vector bundle on the test with a Γ-action, locally presented by matrices. **T** Evaluation at the basepoint on finite-dimensional complex local systems is a tensor fiber functor for the pro-algebraic completion. **Cn** Choosing a Hermitian metric alone does not make parallel transport unitary. **Sch** Group cohomology in degree zero gives infinitesimal automorphisms and degree one gives first-order deformations.

**Check.** At n=1 conjugation is trivial. The stack is the product of the 2g-dimensional character torus with B𝔾_m. It has classical dimension 2g−1.

## MD19

**$\operatorname{LocSys}_G(X)$** · O17-013 · MSC2020 14D24 14F10 14A30

Derived de Rham local-system stack · [T34](FAMILIES_31_45.md#t34) · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general X is smooth and proper over a field k of characteristic 0 and G is a linear algebraic group. The derived stack is Map(X_dR,BG), and its classical truncation is the stack of [CL18](CLASSIFIERS_01_COEFFICIENTS.md#cl18). Its tangent complex at P is RΓ_dR(X,ad P)[1], with cohomology in degrees −1 to 2 dim X − 1, and its virtual dimension is −χ(X) dim G. For curves it is quasi-smooth. For dim X ≥ 2 and dim G ≥ 1 it is not, since the trivial bundle has tangent cohomology in degree 2 dim X − 1 ≥ 3. For nonproper X the stack need not be algebraic, as CL18 shows for 𝔸¹, and one fixes the behavior at infinity (Pantev and Toën). The same symbol is used for the Betti stack in [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) and the étale one in [CL19](CLASSIFIERS_01_COEFFICIENTS.md#cl19). The three are inequivalent. For GL₁ on a curve the Betti coarse space is a torus (𝔾_m)^{2g}, and the de Rham one is an extension of the Jacobian by a vector space, on which every regular function is constant. The table takes a curve with g ≥ 2.

| Principle | Model under review |
|---|---|
| Structure | Use the mapping stack from the de Rham prestack of C into BG in characteristic zero. Its classical objects are principal bundles with flat algebraic connection. |
| Symmetry | Horizontal automorphisms stabilize a connection. In the geometric Langlands application take the indicated dual group as coefficient group. |
| Dimension | The tangent complex is RΓ_dR(C,ad P)[1]. Its virtual rank is (2g−2) dim G. This is the virtual dimension of [ZD07](CLASSIFIERS_03_MODULI.md#zd07), an invariant of the derived stack. |
| Classification | Record whether the test problem is derived or truncated. Riemann–Hilbert on complex points does not by itself give an algebraic isomorphism of moduli spaces. |
| Realization | For dual GL_n this gives a spectral parameter stack for global geometric Langlands. The term spectral here labels a role in the correspondence. |

**G** Test by derived families on C_dR, which ignores nilpotents in its own input by evaluating C on the reduced classical test. **T** A flat principal bundle induces flat associated bundles preserving tensor operations. **Cn** The de Rham complex admits an analytic realization. Hilbert adjoints require metric choices. **Sch** The shifted complex retains degree-one obstruction data in addition to automorphisms and deformations.

**Check.** At rank one the shifted tangent cohomology dimensions in degrees −1,0,1 are 1,2g,1. The alternating rank is 2g−2. The derived direction survives even though the classical stack of flat line bundles is smooth of dimension 2g−1.

## MD20

**$\operatorname{LocSys}_G(X)$** · O17-013 · MSC2020 14F20 14F35

Étale local systems with fixed finite coefficients · [T27](FAMILIES_16_30.md#t27) · [T33](FAMILIES_31_45.md#t33) · [T32](FAMILIES_31_45.md#t32)

**Range.** [CL19](CLASSIFIERS_01_COEFFICIENTS.md#cl19) defines étale local systems for every affine group scheme G of finite type over ℤ_ℓ and for coefficients in finite rings, in 𝒪_E, in finite extensions E of ℚ_ℓ and in ℚ̄_ℓ. It also names a stack of such systems. For any finite ring Λ and any affine group scheme G of finite type over Λ the group G(Λ) is finite, and the G-local systems on X are the G(Λ)-torsors for the étale topology, that is, continuous homomorphisms from the étale fundamental group to the discrete group G(Λ), up to conjugation. The order of Λ may be divisible by residue characteristics of X. The classification still holds, while the cohomology of a nonproper X can then be infinite. The Betti and the de Rham reading of the symbol stand in [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12), [CL18](CLASSIFIERS_01_COEFFICIENTS.md#cl18) and [MD19](OBJECTS_17_SYSTEMS.md#md19). The table takes a finite field of coefficients and GLₙ.

| Principle | Model under review |
|---|---|
| Structure | On a connected locally Noetherian scheme with geometric basepoint take locally constant free sheaves of rank n over a fixed finite field of coefficients. |
| Symmetry | Automorphisms commute with the continuous fundamental group action. |
| Dimension | Rank and image order are separate data. No algebraic dimension is assigned to the groupoid alone. |
| Classification | These sheaves correspond to continuous representations of the étale fundamental group on a finite vector space, up to change of basis. |
| Realization | A finite étale trivializing cover gives a descent presentation. |

**G** Pulling back along a test scheme restricts the local system. **T** Geometric stalks respect tensor products. A chosen stalk identifies the underlying vector space. **Cn** A finite monodromy group acts on its complex regular representation, which changes coefficients. **Sch** The fundamental group must retain the arithmetic base when it is not separably closed.

**Check.** Over Spec 𝔽₃, rank-one coefficients in 𝔽₅ admit four possibilities for the image of arithmetic Frobenius. They become trivial over an algebraic closure. See [U11](OBJECTS_12_FIELDS.md#u11). General ℓ-adic families require their own topology.

**References.** Simpson, *Moduli of representations of the fundamental group of a smooth projective variety I, II*, Goldman, *The symplectic nature of fundamental groups of surfaces*, [Stacks Project, Fundamental Groups of Schemes](https://stacks.math.columbia.edu/download/pione.pdf), Toën and Vezzosi, [Homotopical algebraic geometry II](https://arxiv.org/abs/math/0404373) (2008), for derived mapping stacks, Pantev and Toën, [Moduli of flat connections on smooth varieties](https://arxiv.org/abs/1905.12124) (2022), Brion, [Anti-affine algebraic groups](https://arxiv.org/abs/0710.5211) (2009), and Arinkin and Gaitsgory, [Singular support of coherent sheaves and the geometric Langlands conjecture](https://arxiv.org/abs/1201.6343).
