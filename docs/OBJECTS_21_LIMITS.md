# O21 · Sato Grassmannians and ind- and pro-objects

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DY-IDs distinguish models of O21 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Keep the polarization and admissibility condition with each Grassmannian. The algebraic and analytic constructions below use different completions. A comparison requires specifying a common domain.

## DY13

**Sato Grassmannians** · O21-013 · MSC2020 14M15 14H70 37K20

Algebraic Sato Grassmannian over a field k · [T26](FAMILIES_16_30.md#t26) · [T42](FAMILIES_31_45.md#t42)

**Range.** In general the name covers several sets of subspaces W. Three are compared here. In the algebraic model of this table W ⊂ k((z)), over any field k, and the projection to P has finite-dimensional kernel and cokernel. The other two take closed W in a complex Hilbert space H₊ ⊕ H₋ with Fredholm projection to H₊. The projection to H₋ is Hilbert–Schmidt in [DY19](OBJECTS_21_LIMITS.md#dy19), which gives a Hilbert manifold, and only compact in the version of Segal and Wilson. So the second set lies in the third. Match orthonormal bases of H₊ and H₋ with z⁻¹,z⁻²,… and 1,z,z²,…. For k = ℂ, sending W to its vectors with finite H₊-part embeds both into the algebraic model and keeps the index. No two of the three agree. The graph of z⁻ⁿ ↦ zⁿ⁻¹ is an algebraic point that comes from no compact one, and the graph of z⁻ⁿ ↦ zⁿ⁻¹/√n comes from a compact point outside the Hilbert–Schmidt model. A sentence about the Sato Grassmannian must say which model it uses. The table keeps the algebraic one.

| Principle | Model under review |
|---|---|
| Structure | Polarize k((z)) into P=z⁻¹k[z⁻¹] and L=k[[z]]. Use subspaces W whose projection to P has finite-dimensional kernel and cokernel. Such W are discrete, hence closed, in the z-adic topology |
| Symmetry | All continuous linear automorphisms g of k((z)) act, since L ∩ g(L) has finite codimension in L and in g(L). If g(L)=L the index is kept, multiplication by z raises it by one |
| Dimension | Index equals dim(W ∩ L) minus dim(k((z))/(W+L)). This integer grades loci of subspaces |
| Classification | In the big cell projection is invertible and W is the graph of a linear map P → L |
| Realization | Krichever data, that is a complete integral curve, a regular rational point p with a coordinate, and a line bundle trivialized near p, yield examples by Laurent expansion of sections off p |

**G** Over a test ring the big cell uses graphs from the negative polynomial part to formal power series. **T** Tensoring geometric coefficient bundles requires separate trivializations. **Cn** No Hilbert norm or Schatten condition has been chosen. **Sch** The two-term projection complex retains kernel and cokernel.

**Check.** P has index zero. Adding the constants raises the index to one. Deleting the z⁻¹ direction from P gives index −1. All three subspaces are infinite-dimensional.

## DY19

**Sato Grassmannians** · O21-013 · MSC2020 58B15 47A53 58B20

Hilbert–Schmidt restricted Grassmannian · [T42](FAMILIES_31_45.md#t42) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | Polarize a complex separable Hilbert space as H₊ ⊕ H₋ with both summands infinite-dimensional |
| Symmetry | Unitaries whose commutator with the positive projection is Hilbert–Schmidt act on the restricted Grassmannian |
| Dimension | The component label is a Fredholm index. The graph chart is infinite-dimensional |
| Classification | Require a closed W whose projection onto H₊ is Fredholm and whose projection into H₋ is Hilbert–Schmidt. [DY13](OBJECTS_21_LIMITS.md#dy13) compares this model with the algebraic one and with the version that asks only for a compact projection into H₋ |
| Realization | Graphs of Hilbert–Schmidt maps H₊ → H₋ form the chart around H₊ |

**G** Test smooth families in the Hilbert–Schmidt chart norm. **T** The determinant line uses exterior powers of the finite kernel and cokernel. **Cn** The orthogonal projection onto W differs from the reference projection by a Hilbert–Schmidt operator. **Sch** The index is locally constant in norm-continuous Fredholm families.

**Check.** With bases indexed by n ≥ 1, diagonal entries 1/n give a Hilbert–Schmidt graph of index zero. Entries 1/√n give a compact map whose squared singular values are not summable, so its graph fails this test.

## DY15

**ind-objects and pro-objects** · O21-015 · MSC2020 18A30 18C35

Filtered ind-object · [T45](FAMILIES_31_45.md#t45) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Use a small filtered diagram Xᵢ in an essentially small category C, for example finite-dimensional vector spaces |
| Symmetry | Cofinal reindexing preserves the formal object |
| Dimension | Stage dimensions may grow. The index set alone says nothing about dimension |
| Classification | Maps from (Xᵢ) to (Yⱼ) in Ind(C) are limᵢ colimⱼ Hom_C(Xᵢ,Yⱼ) |
| Realization | Add a zero coordinate at each inclusion kⁿ → kⁿ⁺¹. The vector-space colimit is the direct sum of countably many copies of k |

**G** Maps from a constant finite-dimensional test factor through a finite stage. **T** Tensoring by a fixed finite-dimensional space acts stagewise. **Cn** Analytic completion requires an additional topology. **Sch** The presheaf is a filtered colimit of representables. Compare [Y14](OBJECTS_10_LIMITS.md#y14).

**Check.** Every vector has finite support. The sequence of all ones is absent. A single finite stage need not contain the images of every map from every test.

## DY21

**ind-objects and pro-objects** · O21-015 · MSC2020 18A30 18A35

Cofiltered pro-object · [T45](FAMILIES_31_45.md#t45) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Use a small cofiltered system in C, equivalently the opposite of an ind-object in the opposite category |
| Symmetry | Passing to a cofinal subsequence of an inverse tower preserves the pro-object |
| Dimension | Finite stages can yield an infinite limit with covering dimension zero |
| Classification | Maps from (Xᵢ) to (Yⱼ) in Pro(C) are limⱼ colimᵢ Hom_C(Xᵢ,Yⱼ) |
| Realization | The truncation tower kⁿ⁺¹ → kⁿ gives the vector-space product k^ℕ with the product topology for discrete k |

**G** Morphisms to a constant finite-dimensional target factor through a stage. **T** Dualizing finite-dimensional stages reverses the arrows. **Cn** For finite k, continuous complex-valued observables can be uniformly approximated by cylinder functions. **Sch** Preserve the diagram when passing to a realization. Compare [Y15](OBJECTS_10_LIMITS.md#y15).

**Check.** The all-ones sequence gives compatible truncations at every stage. For finite k of size at least two the product is a Cantor space. Its covering dimension is zero even though the algebraic stage dimensions grow.

**Reading the two morphism formulas.** First choose a representative map at a sufficiently large stage using the colimit. The outer limit imposes compatibility. For ind-objects compatibility runs over source stages. For pro-objects it runs over target stages.

**References.** Álvarez Vázquez, Muñoz Porras and Plaza Martín, *The algebraic formalism of soliton equations over arbitrary base fields*, Plaza Martín, [Arithmetic infinite Grassmannians and the induced central extensions](https://arxiv.org/abs/0810.0354), Andruchow and Larotonda, [Hopf–Rinow Theorem in the Sato Grassmannian](https://arxiv.org/abs/0808.2525), and Kashiwara and Schapira, *Categories and Sheaves*, chapter 6. The determinant line of DY19 is constructed in Pressley and Segal, *Loop Groups* (1986). Determinant lines built from kernel and cokernel are in Quillen, *Determinants of Cauchy–Riemann operators over a Riemann surface* (1985). Segal and Wilson, *Loop groups and equations of KdV type* (1985), use compact operators in place of Hilbert–Schmidt ones.
