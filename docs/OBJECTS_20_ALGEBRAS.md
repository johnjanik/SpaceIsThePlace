# O20 · Observable algebras and state representations

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

OS-IDs distinguish models of O20 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## OS01

**Matrix algebras $M_n(\mathbb C)$** · O20-001 · MSC2020 46L05 46L30

Full matrix algebra over ℂ · [T36](FAMILIES_31_45.md#t36) · [T39](FAMILIES_31_45.md#t39)

| Principle | Model under review |
|---|---|
| Structure | Take all operators on ℂⁿ with conjugate transpose, n ≥ 1 |
| Symmetry | Every ∗-automorphism is inner and the automorphism group is PU(n) |
| Dimension | Vector dimension n², irreducible Hilbert dimension n, normalized projection dimension rank/n |
| Classification | The size determines the ∗-isomorphism type. Every size is strongly Morita equivalent to ℂ |
| Realization | Write a state as Tr(ρa) with ρ positive of trace one |

**G** Pure states correspond to rays. **T** Tensor products multiply matrix sizes. **Cn** The algebra is a type Iₙ factor, which [FT01](CLASSIFIERS_09_SEMIFINITE.md#ft01) treats with the ordinary trace. **Sch** A minimal projection implements the Morita equivalence.

**Check.** For n=2 the density matrices form a real three-dimensional ball. The pure states form its two-dimensional boundary. A minimal projection has normalized trace 1/2.

## OS02

**finite quantum spaces** · O20-002 · MSC2020 46L35 46L05

Finite quantum space in the finite-dimensional C∗ convention · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37)

| Principle | Model under review |
|---|---|
| Structure | Use the opposite category of finite-dimensional unital complex C∗-algebras and unital ∗-homomorphisms |
| Symmetry | Permute equal blocks and conjugate within each block |
| Dimension | For blocks of sizes nᵢ the algebra dimension is Σ nᵢ². The finite primitive spectrum of a nonzero algebra has covering dimension zero |
| Classification | The multiset of block sizes classifies these algebras up to ∗-isomorphism |
| Realization | Central projections separate summands |

**G** A classical point is a character. A family with parameter algebra B uses a unital ∗-map to B. **T** The spatial tensor product models independent finite systems. **Cn** States can mix the blocks. **Sch** Finite module categories retain simple sectors, with a chosen generator needed to recover sizes.

**Check.** ℂ ⊕ M₂(ℂ) has two irreducible classes, one character and a five-dimensional algebra. A finite spectral model still needs a representation and D.

## OS03

**$C^*$-algebras** · O20-003 · MSC2020 46L05 46L85

Complex C∗-algebras and commutative reconstruction · [T36](FAMILIES_31_45.md#t36) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | A complete normed complex ∗-algebra with the C∗ identity, allowing nonunital examples |
| Symmetry | Use ∗-isomorphism for exact recovery |
| Dimension | For commutative A use covering dimension of its character space when appropriate. No default spectral dimension |
| Classification | Gelfand duality identifies commutative examples with C₀(X) for locally compact Hausdorff X. Here C₀(X) consists of the continuous functions f: X → ℂ such that the set where abs(f) ≥ ε is compact for every ε > 0 |
| Realization | The Gelfand transform evaluates at nonzero characters |

**G** For compact X and Y unital ∗-homomorphisms C(X) → C(Y) test continuous maps Y → X. For locally compact X and Y the nondegenerate ∗-homomorphisms C₀(X) → C₀(Y) are the pullbacks along proper maps Y → X. A general ∗-homomorphism is the pullback along a proper map from an open subset of Y, extended by zero. The nondegenerate ∗-homomorphisms from C₀(X) to the multiplier algebra of C₀(Y), the maps in reading (a) of [PR19](CLASSIFIERS_05_REPRESENTATIONS.md#pr19), are the pullbacks along all continuous maps Y → X. **T** No representation tensor product follows from a general algebra alone. **Cn** The direct sum of the state representations is faithful. [OS17](OBJECTS_20_ALGEBRAS.md#os17) constructs them for algebras with unit and [PR13](CLASSIFIERS_05_REPRESENTATIONS.md#pr13) for algebras without. **Sch** Strong Morita equivalence, see [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18), preserves the Hilbert module theory while allowing different algebras.

**Check.** C([0,1]) and M₂(C([0,1])) have homeomorphic primitive spectra. Only the first has characters. The primitive spectrum alone loses the block size.

## OS17

**$C^*$-algebras** · O20-003 · MSC2020 46L30 46L10

Gelfand–Naimark–Segal construction · [T36](FAMILIES_31_45.md#t36) · [T12](FAMILIES_01_15.md#t12)

| Principle | Model under review |
|---|---|
| Structure | For a state φ on unital A complete A modulo the left ideal of a with φ(a*a)=0 in the state inner product |
| Symmetry | The cyclic representation with distinguished unit vector is unique up to intertwining unitary preserving the vector |
| Dimension | For a density matrix of rank r on Mₙ the GNS Hilbert dimension is nr |
| Classification | Retain the state when passing from A to the represented bicommutant |
| Realization | Left multiplication acts and the class of 1 implements φ |

**G** Matrix coefficients recover state values. **T** Product states give tensor products of cyclic representations. **Cn** The weak closure is the von Neumann algebra to which a factor type can be assigned if its center is scalar. **Sch** The cyclic vector records data lost by retaining only the representation category.

**Check.** Identify a with aρ^(1/2) in Hilbert–Schmidt space. Only r columns vary in an eigenbasis. For M₂ a pure state gives dimension two and the normalized trace gives four.

**References.** Murphy, *C∗-Algebras and Operator Theory*, chapters 2–3, and section 5.4 for primitive ideals, and Bratteli and Robinson, *Operator Algebras and Quantum Statistical Mechanics* I, chapter 2. For strong Morita equivalence Rieffel, *Induced representations of C∗-algebras* and *Morita equivalence for C∗-algebras and W∗-algebras* (both 1974), and the definition in [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18). For the classification of finite-dimensional C∗-algebras by block sizes Davidson, *C∗-Algebras by Example* (1996), chapter III. Compare [PR14](CLASSIFIERS_05_REPRESENTATIONS.md#pr14) for algebraic and [NQ01](OBJECTS_19_CATEGORIES.md#nq01) for derived Morita equivalence.
