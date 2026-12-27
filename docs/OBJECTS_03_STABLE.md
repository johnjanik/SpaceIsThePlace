# D07–D09 · Spectra, infinite loop spaces and higher groupoids

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

D-IDs identify the mathematical models. O-IDs index the source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. All comparisons use the stated hypotheses.

## D07

**spectra** · O03-007 · MSC2020 55P42 55N20

Spectra in stable homotopy theory · [T06](FAMILIES_01_15.md#t06) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Use spectrum objects in pointed spaces, with levels Eₙ and equivalences Eₙ ≃ ΩEₙ₊₁ for n ≥ 0. Maps preserve this structure coherently |
| Symmetry | Stable self-equivalences |
| Dimension | Stable homotopy groups are indexed by all integers. Connective means vanishing in negative degrees |
| Classification | A map is an equivalence iff it induces isomorphisms on all stable homotopy groups. Abstract group lists omit attachment data |
| Realization | For pointed CW X the maps from its suspension spectrum to ΣⁿE in the stable homotopy category give reduced E-cohomology |

**G** Shifts of the sphere spectrum test stable homotopy. **T** Smash product gives tensor structure without a specified neutral fiber functor. **Cn** Operator spectra and spectra of rings are separate meanings. **Sch** Spectrum-valued coefficients support stable limits and colimits.

**Check.** The spectrum HA has π₀=A and all other stable groups zero. Its nonnegative levels are K(A,n). For A=ℤ the desuspension Σ⁻¹Hℤ has π₋₁=ℤ but contractible zeroth space, so evaluation at zero loses information.

## D08

**infinite loop spaces** · O03-008 · MSC2020 55P47 55P48

Infinite loop spaces with coherent deloopings · [T06](FAMILIES_01_15.md#t06) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Use grouplike E∞ spaces, with maps preserving coherent commutative multiplication. Grouplike means π₀ is a group |
| Symmetry | Equivalences preserving the E∞ structure |
| Dimension | Delooping shifts homotopy degrees. No manifold dimension implied |
| Classification | These structured spaces are equivalent as an ∞-category to the connective spectra of [D07](OBJECTS_03_STABLE.md#d07) |
| Realization | Ω∞ sends a spectrum to its structured zeroth space. On arbitrary spectra it factors through the connective cover |

**G** Maps out of a suspension spectrum are adjoint to pointed maps into Ω∞. **T** Coherent multiplication on a space is distinct from a fiber functor on representations. **Cn** No C*-model specified. **Sch** The connective restriction is needed for inverse reconstruction.

**Check.** Discrete ℤ with addition deloops to the circle and then K(ℤ,2). Forgetting the group law makes the underlying four-point spaces of ℤ/4 and ℤ/2 × ℤ/2 indistinguishable, but their structured spaces have different π₀ groups.

## D09

**higher groupoids** · O03-009 · MSC2020 18N60 18N50

Higher groupoids as ∞-groupoids · [T06](FAMILIES_01_15.md#t06) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Use Kan simplicial sets with all horns fillable, and simplicial maps localized at weak equivalences. All positive-dimensional morphisms are invertible up to higher homotopy |
| Symmetry | Coherent self-equivalences |
| Dimension | An n-type has no homotopy groups above n at any basepoint. Simplicial degree can be unbounded |
| Classification | This is a model for [D01](OBJECTS_03_INVARIANTS.md#d01) homotopy types. No equivalence with arbitrary strict higher groupoids is assumed |
| Realization | The singular complex of a space is Kan. Geometric realization and singular complex induce inverse equivalences after localization |

**G** Simplicial probes detect paths and higher homotopies. **T** Linear local systems with ordinary vector spaces factor through the fundamental groupoid. **Cn** Ordinary groupoid C*-constructions require additional analytic hypotheses. **Sch** Functors to spectra give local systems with higher transport.

**Check.** S² and a point have equivalent fundamental groupoids but different π₂. Truncation at one forgets the sphere’s degree-two data. Compare [D06](OBJECTS_03_CLASSIFIERS.md#d06).

**Evidence.** See Lurie, [*Higher Algebra*](https://www.math.ias.edu/~lurie/papers/HA.pdf), §§1.4.2–1.4.3 and Remark 5.2.6.26, and *Kerodon*, [§3.1.5](https://kerodon.net/tag/00TR) for the homotopy category of Kan complexes and [§3.6](https://kerodon.net/tag/012Y) for the comparison with topological spaces. There Theorem 3.6.4.1 of Milnor says that S → Sing|S| is a weak homotopy equivalence for every simplicial set S, and Corollary 3.6.4.2 that |Sing(Y)| → Y is one for every space Y. For simplicial conventions see [K07](OBJECTS_01_CELLS.md#k07). The equivalence in D08 includes the coherent structure, while the last example there tests what happens when it is forgotten.
