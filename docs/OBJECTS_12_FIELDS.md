# Prime fields, rational numbers and local completion

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

U-IDs distinguish models of O12 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions are Krull unless qualified.

## U11

**$\mathbb F_p$** · O12-011 · MSC2020 12E20 14G15

Prime field in characteristic p · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | For prime p take ℤ/pℤ, initial among nonzero unital algebras of characteristic p. |
| Symmetry | It has trivial field automorphism group. The absolute Galois group is procyclic with arithmetic Frobenius as topological generator. |
| Dimension | Cardinality p, spectrum dimension zero, ℓ-cohomological dimension one for every prime ℓ. |
| Classification | Finite extensions are unique up to isomorphism for each degree f and have p^f elements. |
| Realization | The residue map at p realizes the closed fiber of Spec ℤ. |

**G** A unital map to a nonzero ring exists exactly in characteristic p and is unique. **T** The geometric stalk functor on finite-monodromy local systems detects finite Frobenius actions. **Cn** A Frobenius permutation of a finite orbit acts unitarily with counting measure. **Sch** Étale coefficients distinguish arithmetic Frobenius x ↦ x^p from geometric Frobenius, its inverse on the algebraic closure.

**Check.** On 𝔽₈ over 𝔽₂, arithmetic Frobenius squares and geometric Frobenius takes fourth powers. They have order three and differ despite both fixing 𝔽₂.

## U12

**$\mathbb Q$** · O12-012 · MSC2020 14G25 11R56

Rational field with its places · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | The fraction field of ℤ and the initial field in characteristic zero. |
| Symmetry | Field automorphisms are trivial. Its absolute Galois group acts on the algebraic closure. |
| Dimension | The spectrum has dimension zero. Its closure as the generic point in Spec ℤ has dimension one. |
| Classification | Nontrivial absolute values up to equivalence give the real place and one place for each prime. |
| Realization | Diagonal embedding in the restricted product of completions uses ℤ_p at almost all finite places. |

**G** A ℚ-algebra structure on R exists uniquely when every nonzero integer maps to a unit. **T** Artin representations encode finite Galois quotients with a chosen fiber functor. **Cn** The additive action of ℚ on the adèles gives a compact quotient, distinct from the multiplicative action in [A05](ARITHMETIC.md). **Sch** Finite étale ℚ-algebras correspond contravariantly to finite continuous Galois sets.

**Check.** For 6/5 the normalized absolute values at 2,3,5 and infinity are 1/2, 1/3, 5 and 6/5. Their product is one and every other factor is one.

## U13

**$\mathbb Q_p$** · O12-013 · MSC2020 12J25 14G20

The p-adic completion of ℚ · [T29](FAMILIES_16_30.md#t29) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Complete for the absolute value normalized by ‖p‖ = 1/p. Its integer ring ℤ_p is the inverse limit of ℤ/pⁿℤ. |
| Symmetry | Continuous field automorphisms fix the dense rationals and hence every element. |
| Dimension | Spec ℚ_p has dimension zero, Spec ℤ_p dimension one. The additive group is a one-dimensional p-adic Lie group and is totally disconnected. |
| Classification | Fix the valued embedding of ℚ. Completion is unique up to unique compatible isometry. |
| Realization | Spec ℤ_p has generic field ℚ_p and residue field 𝔽_p. |

**G** A compatible sequence of residues modulo all pⁿ defines an integral point of the affine line over ℤ_p. **T** Restriction of a global Galois representation uses a place above p, giving a decomposition group up to conjugacy. **Cn** Haar measure normalized on ℤ_p gives volume p^(−n) to pⁿℤ_p. **Sch** The étale site of Spec ℚ_p retains inertia, which is killed on passage to the unramified quotient.

**Check.** The inverse of 2 exists in ℚ₂ and has norm 2, so it lies outside ℤ₂. Reduction modulo 2 is defined on ℤ₂ and cannot extend to the whole field.

**References.** Serre, *Local Fields* and *Galois Cohomology*, and Neukirch, *Algebraic Number Theory*. For the role of the local field in a building see [W14](OBJECTS_11_BUILDINGS.md#w14).
