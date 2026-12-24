# Spectral schemes and spectral Deligne–Mumford stacks

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DC-IDs distinguish models of O16 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Here spectral refers to commutative ring spectra. A spectral topological space, a spectrum of an operator and the spectral side of a Langlands correspondence each require a separate interpretation.

## DC03

**spectral schemes** · O16-003 · MSC2020 14A30 55P43

Connective spectral scheme · [T34](FAMILIES_31_45.md#t34) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Glue spectra of connective E∞-rings along Zariski opens. Their structure sheaves have homotopy sheaves in nonnegative degrees only. |
| Symmetry | Ring-spectrum equivalences act contravariantly on spectral affines. |
| Dimension | Use Krull dimension of π₀ for the underlying scheme. Homotopy degrees belong to the sheaf. |
| Classification | Compare by equivalence of spectral locally ringed objects. Simplicial commutative rings and connective E∞-rings require a comparison functor, especially outside characteristic zero. |
| Realization | An ordinary ring R gives the discrete Eilenberg–Mac Lane ring spectrum HR. |

**G** A B-test of Spec A is a map of E∞-rings A → B with its coherent homotopies. **T** A map of affines induces symmetric monoidal extension of scalars on modules. **Cn** The word spectrum supplies no Hilbert space or operator realization. **Sch** Quasi-coherent modules on a spectral affine form the stable category of module spectra over A.

**Check.** The sphere spectrum and Hℤ have π₀ = ℤ. Their first homotopy groups are ℤ/2 and zero respectively. Both affine truncations give Spec ℤ but the spectral affines differ.

## DC04

**spectral algebraic stacks** · O16-004 · MSC2020 14A30 14D23

Spectral algebraic stack in the connective Deligne–Mumford case · [T34](FAMILIES_31_45.md#t34) · [T32](FAMILIES_31_45.md#t32)

**Range.** In general a spectral algebraic stack is a functor X from connective E∞-rings to spaces with étale descent, whose diagonal is representable by spectral algebraic spaces and which has a smooth atlas, a covering family of smooth maps from spectral affines. Maps are natural transformations, and equivalences are tested on every ring. Two notions of smoothness are in use for a map A → B, so name one. Fiber smooth: B is flat over A and π₀A → π₀B is smooth. Differentially smooth: B is locally finitely presented over A and its cotangent complex is projective. They agree over ℚ. Over the sphere S the ring S[t] = Σ^∞₊ℕ is only fiber smooth, and the free E∞-ring on one generator of degree 0 only differentially smooth. So BG for G = Spec S[ℤ] has a fiber smooth atlas and BGL₁ a differentially smooth one. Étale maps are smooth in both senses, so the table needs no choice. Lurie’s spectral Deligne–Mumford stacks are ∞-topoi with a sheaf of E∞-rings, locally the étale spectrum of a ring. This admits higher stacks, and nonconnective rings as on the stack of elliptic curves with global sections TMF.

| Principle | Model under review |
|---|---|
| Structure | Use an étale stack on connective E∞-rings with representable diagonal in spectral algebraic spaces and a surjective étale atlas by spectral affines. This review takes a finite étale quotient example. |
| Symmetry | A geometric object retains its stabilizer, while the atlas carries ring-spectrum information. |
| Dimension | For an étale chart use the classical dimension of its truncation. Record higher homotopy groups separately. |
| Classification | Compare stacks on spectral tests. Restricting tests to ordinary rings loses information about the spectral structure sheaf. |
| Realization | For a finite constant group H acting trivially on a spectral affine X use [X/H]. The atlas has double overlap H × X. |

**G** A test gives a map to X and an H-torsor on the test. **T** Representations on module spectra produce equivariant coefficients. **Cn** Ordinary complex representations of H capture only one realization of the symmetry. **Sch** Descent from the atlas gives H-equivariant modules with coherent action.

**Check.** Take H of order two and X the sphere affine in DC03. The atlas has two copies of X on its double overlap. Replacing X by Spec Hℤ leaves this classical quotient presentation unchanged after truncation and changes π₁ of the atlas ring from ℤ/2 to 0.

**References.** Lurie, [Spectral Algebraic Geometry](https://www.math.ias.edu/~lurie/papers/SAG-rootfile.pdf), chapter 1, and *Higher Algebra*, chapter 7. For the classical atlas test see [ST06](OBJECTS_15_ALGEBRAIC.md#st06). For the two notions of smooth map see *Spectral Algebraic Geometry*, section 11.2, and Khan, [The Morel–Voevodsky localization theorem in spectral algebraic geometry](https://arxiv.org/abs/1610.06871) (2019). For stacks with a fiber smooth atlas see Chough, [Brauer spaces of spectral algebraic stacks](https://arxiv.org/abs/2002.07946) (2020).
