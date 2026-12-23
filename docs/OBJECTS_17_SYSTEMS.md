# Representations, character varieties and local systems

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MD-IDs distinguish models of O17 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Let C be a smooth projective connected complex curve of genus g ≥ 2 with a chosen basepoint, Γ its topological fundamental group, and G = GL_n unless specified. Use the underlying reduced space when saying variety. A change of frame, passage to a quotient stack, semisimplification and change of coefficient theory are different operations.

## MD05

**character and representation varieties** · O17-005 · MSC2020 14D20 14L30

Framed representation scheme and variety · [T26](FAMILIES_16_30.md#t26) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | The affine scheme Hom(Γ,G) imposes the surface relation that the product of g commutators equals the identity on 2g matrices. |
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
| Structure | Take the affine geometric invariant theory quotient of the representation variety by conjugation. |
| Symmetry | The closed orbit in a quotient fiber has reductive stabilizer. Scalars fix every representation. |
| Dimension | At an irreducible class the complex dimension is (2g−2)n²+2 after subtracting n²−1 orbit directions. |
| Classification | Complex points correspond to completely reducible representations up to conjugation. A nonclosed orbit maps to the class of its semisimplification. |
| Realization | Invariant regular functions include traces of words in the generators. |

**G** A family of representations induces a map to the quotient. A quotient map from a test scheme need not supply a chosen family. **T** Semisimplification loses extensions between simple factors. **Cn** On the unitary locus the traces are characters of finite-dimensional ∗-representations of the full group C∗-algebra of Γ. The reduced algebra has no nonzero ones, since Γ is nonamenable. **Sch** At smooth irreducible classes first cohomology with endomorphism coefficients describes tangent directions.

**Check.** Send one generator to a two-by-two unipotent Jordan block and all others to the identity. Conjugating by diag(t,1) scales the off-diagonal entry by t. The limit is the trivial representation. The quotient identifies these two distinct isomorphism classes.

## MD13

**$\operatorname{LocSys}_G(X)$** · O17-013 · MSC2020 14D23 14F35

Classical Betti local-system stack · [T32](FAMILIES_31_45.md#t32) · [T04](FAMILIES_01_15.md#t04) · [T26](FAMILIES_16_30.md#t26)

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

| Principle | Model under review |
|---|---|
| Structure | Use the mapping stack from the de Rham prestack of C into BG in characteristic zero. Its classical objects are principal bundles with flat algebraic connection. |
| Symmetry | Horizontal automorphisms stabilize a connection. In the geometric Langlands application take the indicated dual group as coefficient group. |
| Dimension | The tangent complex is RΓ_dR(C,ad P)[1]. Its virtual rank is (2g−2) dim G. This is a virtual invariant of the derived stack. |
| Classification | Record whether the test problem is derived or truncated. Riemann–Hilbert on complex points does not by itself give an algebraic isomorphism of moduli spaces. |
| Realization | For dual GL_n this gives a spectral parameter stack for global geometric Langlands. The term spectral here labels a role in the correspondence. |

**G** Test by derived families on C_dR, which ignores nilpotents in its own input by evaluating C on the reduced classical test. **T** A flat principal bundle induces flat associated bundles preserving tensor operations. **Cn** The de Rham complex admits an analytic realization. Hilbert adjoints require metric choices. **Sch** The shifted complex retains degree-one obstruction data in addition to automorphisms and deformations.

**Check.** At rank one the shifted tangent cohomology dimensions in degrees −1,0,1 are 1,2g,1. The alternating rank is 2g−2. The derived direction survives even though the classical stack of flat line bundles is smooth of dimension 2g−1.

## MD20

**$\operatorname{LocSys}_G(X)$** · O17-013 · MSC2020 14F20 14F35

Étale local systems with fixed finite coefficients · [T27](FAMILIES_16_30.md#t27) · [T33](FAMILIES_31_45.md#t33) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | On a connected locally Noetherian scheme with geometric basepoint take locally constant free sheaves of rank n over a fixed finite field of coefficients. |
| Symmetry | Automorphisms commute with the continuous fundamental group action. |
| Dimension | Rank and image order are separate data. No algebraic dimension is assigned to the groupoid alone. |
| Classification | These sheaves correspond to continuous representations of the étale fundamental group on a finite vector space, up to change of basis. |
| Realization | A finite étale trivializing cover gives a descent presentation. |

**G** Pulling back along a test scheme restricts the local system. **T** Geometric stalks respect tensor products. A chosen stalk identifies the underlying vector space. **Cn** A finite monodromy group acts on its complex regular representation, which changes coefficients. **Sch** The fundamental group must retain the arithmetic base when it is not separably closed.

**Check.** Over Spec 𝔽₃, rank-one coefficients in 𝔽₅ admit four possibilities for the image of arithmetic Frobenius. They become trivial over an algebraic closure. See [U11](OBJECTS_12_FIELDS.md#u11). General ℓ-adic families require their own topology.

**References.** Simpson, *Moduli of representations of the fundamental group of a smooth projective variety I, II*, Goldman, *The symplectic nature of fundamental groups of surfaces*, [Stacks Project, Fundamental Groups of Schemes](https://stacks.math.columbia.edu/download/pione.pdf), and Arinkin and Gaitsgory, [Singular support of coherent sheaves and the geometric Langlands conjecture](https://arxiv.org/abs/1201.6343).
