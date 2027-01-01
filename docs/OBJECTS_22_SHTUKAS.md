# O22 · Shtukas and the absolute comparison problem

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MA-IDs distinguish models of O22 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

MA06 and MA13 give rank-one examples in equal characteristic. MA17 is an established local target in mixed characteristic. MA07 is a project proposal. MA18 describes the axioms used by a specific source. The shared source row O22-007 records why the comparison is requested.

## MA06

**local and global function-field shtukas** · O22-006 · MSC2020 11G09 14G15 14D23

Global function-field shtuka in rank one · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | On a smooth projective curve C over 𝔽_q take a line bundle L on C × S, two distinct legs x,y and an isomorphism L(x−y) ≅ σ*L with σ the q-power Frobenius on S alone |
| Symmetry | Bundle isomorphisms must commute with the modification and Frobenius identification |
| Dimension | C has dimension one. The bundle has rank one. Each free leg on C contributes one position parameter |
| Classification | Use the indicated fiber product of Hecke data with the Frobenius graph as in [AM10](OBJECTS_18_SHTUKAS.md#am10) |
| Realization | Completion at a rational leg gives a local modification after fixing the arrow convention |

**G** Pull back legs, bundle and identification on every test scheme. **T** Tensor products add signed orders for fixed leg supports. **Cn** Hecke operators at other places need a level and counting convention. **Sch** The stack retains automorphisms of compatible families.

**Check.** On ℙ¹ the divisor x−y of distinct rational points is principal. A trivial bundle works after choosing a trivialization. On a positive-genus curve a degree-zero divisor x−y need not be principal, so degree balance alone cannot justify the same trivial-bundle example.

## MA13

**local and global function-field shtukas** · O22-006 · MSC2020 11G09 14G15

Local equal-characteristic shtuka at a fixed rational leg · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | For an 𝔽_q-algebra R use a free rank-one R[[z]] module M and an isomorphism from σ*M to M after inverting z. Here σ fixes z and raises coefficients to q |
| Symmetry | Integral basis changes send the matrix b to g⁻¹bσ(g) |
| Dimension | Rank, signed order and dimension of a deformation space are distinct |
| Classification | Over a field the order is invariant under these basis changes. A full classifier retains the lattice and semilinear arrow |
| Realization | Invert the punctured arrow of MA06 before comparing with the convention of [AM15](OBJECTS_18_SHTUKAS.md#am15) |

**G** Base change transports the chosen lattice and isomorphism. **T** The order of the dual is negated. **Cn** A scaling operator with the same period specifies no lattice. **Sch** Forgetting the lattice gives a rational object.

**Check.** On the disc at x, L(x) has generator z⁻¹e for a local generator e of L. The natural inclusion has matrix z in that basis. Reversing the punctured arrow gives order −1 and the other leg gives +1.

## MA17

**candidate absolute shtukas** · O22-007 · MSC2020 14G45 14F30

Mixed-characteristic local comparison target · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | For a perfectoid field F of characteristic p with an untilt over ℚ_p, use a vector bundle on Spa W(𝒪_F) with V([ϖ]) removed and p=0 kept, as in [Z20](OBJECTS_13_CURVES.md#z20), with a Frobenius identification away from the untilt divisor, meromorphic along it |
| Symmetry | Isomorphisms respect the leg and Frobenius identification |
| Dimension | The number of legs, bundle rank and relative position are separate invariants |
| Classification | Specify the integral setting before comparing with a framed rational moduli problem |
| Realization | [AM16](OBJECTS_18_SHTUKAS.md#am16) fixes extra framing, level and modification data. At K=GL_n(ℤ_p) its diamond classifies such shtukas of the minuscule type of AM16, framed by b. Another K changes the level |

**G** Perfectoid tests retain the untilt specifying the leg. **T** Tensor operations act on the bundle and Frobenius together. **Cn** A spectrum of return times omits these data. **Sch** Descent over varying tests is part of the local theory.

**Check.** The structure line with its canonical Frobenius identification extends through the leg, giving relative position zero. Pullback preserves this unit test.

## MA07

**candidate absolute shtukas** · O22-007 · MSC2020 14G25 14C15 14F30

Proposed absolute coefficient object over an unknown base · [T27](FAMILIES_16_30.md#t27) · [T44](FAMILIES_31_45.md#t44) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Seek a rule M ↦ E_M assigning to a motive coefficients on a common base or an appropriate relative period space |
| Symmetry | Functoriality should preserve isomorphisms, duality and tensor products |
| Dimension | No base or moduli dimension has been established. Realized rank belongs to the coefficient |
| Classification | Open problem. A classifier would require a test category, descent, morphisms, a replacement for the Frobenius pullback σ* of MA06, legs, bounds and equivalence criteria |
| Realization | Require compatible specialization at p to local data as in MA17, together with comparison of integral, de Rham and étale realizations under explicit hypotheses |

**G** A proposed base must say what a family over a varying test is. **T** Seek tensor-compatible specialization before extracting ranks or taking invariants. **Cn** The adèlic dynamics gives a comparison target for orbit transport. **Sch** A coherent category of coefficients and localization functors remains to be constructed.

**Shape.** Over a smooth projective curve C over 𝔽_q a shtuka over an 𝔽_q-scheme S is a vector bundle on C × S with legs xᵢ: S → C and an isomorphism with its pullback under the q-Frobenius of S away from the graphs of the legs, see [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01). At one prime p the product of a perfectoid space S of characteristic p with Spa ℤ_p takes the place of C × S, see [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02). For Spec ℤ Scholze asks at the end of *p-adic geometry* (ICM 2018) how far a universal cohomology theory is given by a shtuka. His lecture notes *Geometry and Higher Category Theory* propose the shape: a vector bundle on a space S × Spec ℤ that is equivariant for an action of the monoid ℝ≥1, possibly with zeros and poles, where p acts by a lift of the p-Frobenius. According to the notes their own construction does not yet realize this. A product of S with Spec ℤ exists in Borger’s geometry over 𝔽₁, reading 2 of [DG19](OBJECTS_14_ABSOLUTE.md#dg19). It is the Witt space of S, and the positive integers act on it, p by a lift of the p-Frobenius. An action of ℝ≥1 is not part of these data. No choice is made here of the tests S, the space with its action, the allowed zeros and poles and the condition at infinity. So objects, maps and sameness of shtukas over Spec ℤ stay open, and the table states necessary conditions only. The numerical axioms reported in [MA18](OBJECTS_22_SHTUKAS.md#ma18) are another proposal, and no comparison with this one is constructed. On 7 December 2026 Alpöge announced a candidate notion of an absolute shtuka, whose definition is unpublished as of December 2026 ([report](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/forty-one-statements-detective.pdf)).

**Check.** Specialization must carry a tensor unit to a tensor unit. It must also distinguish the unramified sign character from the unit at 3, even though both have a one-dimensional weight-zero fiber. Make this comparison over a perfectoid field without 𝔽₉ or keep descent data to such a field, since over a field containing 𝔽₉ both characters give the structure line of MA17. Passing this test is necessary and insufficient.

## MA18

**candidate absolute shtukas** · O22-007 · MSC2020 14G40 06C20 60G15

Arithmetic object with Frobenius-invariant reduction ranks, source-specific usage · [T27](FAMILIES_16_30.md#t27) · [T39](FAMILIES_31_45.md#t39) · [T40](FAMILIES_31_45.md#t40)

**Source check, 1 January 2027.** [R16](review/charts/r-16.md#numerical-definition) checks the supplied definitions. In Definition 5.2, A1–A6 are requirements on arithmetic objects. Definition 5.3 adds the rank condition below. Definition 16.4 gives a separate categorical datum. These definitions supply no comparison with [A12](review/charts/r-16.md#a12).

| Principle | Model under review |
|---|---|
| Structure | Use the Ulam.ai reconstruction, Definitions 4.1 and 5.1–5.3. Retain its linear structures, group action, weighted paths, equivariant Gaussian filtrations and scaled lattices |
| Symmetry | Impose independence and density, local specialization, the product bound and compatible reductions in axioms A1–A6 |
| Dimension | Total rank is normalized to one with real-valued dimensions of distinguished subspaces |
| Classification | The source adds equality of image dimensions on a reduction for every matrix t over an algebraic closure of 𝔽_p and its entrywise p-power t⁽ᵖ⁾ |
| Realization | The finite-field linear model tests descent of a subspace. Recovering a semilinear bundle modification is a separate problem |

**G** Test across all matrix sizes and primes. Prime-field entries alone give a tautology. **T** Disjoint-support rank multiplicativity supplies a numerical constraint. **Cn** No time evolution on an observable algebra is specified by these axioms. **Sch** A comparison with MA07 would require an actual construction respecting reductions and coefficients.

**Check.** Over the field with p² elements choose a outside 𝔽_p and the line spanned by (1,a). The row (−a,1) kills the line but (−aᵖ,1) has image of dimension one. This detects failure of descent. The test does not recover a Frobenius eigenvalue on a descended line.

**Sources and status.** Yun, [Introduction to Shtukas and their moduli](https://arxiv.org/abs/2411.10248), Hartl and Viehmann, [The Newton stratification on deformations of local G-shtukas](https://arxiv.org/abs/0810.0821), and Scholze and Weinstein, [Berkeley Lectures](https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf). For the proposal in MA07 see Scholze, [p-adic geometry](https://arxiv.org/abs/1712.03708) (2018), section 9, and [Geometry and Higher Category Theory](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf) (lecture notes), lecture IX. For MA18 see the supplied *Shtukas over Spec Z: Definition, Calculus and Use*, §§4–5, 15–17, which is also [online](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf). MA18 describes that text by Ulam.ai (15 December 2026), which reads a structure out of the [Lean proofs](https://math.mit.edu/~drew/alpoge-anon-claude/index.html) that Alpöge released with an anonymous collaborator and Claude in the same month. Sutherland reports that Lean accepts these proofs, and leaves open whether the statements say what is intended. It is not known whether the objects that the text calls shtukas over Spec ℤ are the absolute shtukas that Alpöge announced on 7 December, see [MA07](OBJECTS_22_SHTUKAS.md#ma07). No independent verification of its attribution, underlying Lean development or downstream applications is claimed here.
