# Q02 · Complex, symplectic and unitary reductions

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

SG records distinguish pointwise frame reductions from differential conditions. Dimensions are real. For a fixed tangent space of dimension n the space of reductions has dimension n² minus the stabilizer dimension. This count precedes any differential equation or quotient by diffeomorphisms. The first MSC2020 code is primary. Each row uses the five principles. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Loss refers only to the indicated comparison.

Take smooth 2m-manifolds. Use the convention ω(X,Y)=g(JX,Y), so g(X,Y)=ω(X,JY). The two tests below can vary independently. They are performed on a chosen smooth reduction, before any passage to moduli.

## SG04

**$\mathrm{GL}(m,\mathbb C)$ — Almost complex — Nijenhuis tensor zero** · Q02-004 · MSC2020 32Q60 53C10

Almost complex structure · [T08](FAMILIES_01_15.md#t08) · [T17](FAMILIES_16_30.md#t17)

| Principle | Classification claim |
|---|---|
| Structure | Choose an endomorphism J with J²=−1 |
| Symmetry | Its centralizer in GL(2m,ℝ) is GL(m,ℂ) |
| Dimension | Group dimension 2m² and pointwise choice dimension 2m² |
| Classification | A reduction is a complex vector bundle structure on the real tangent bundle. It determines an orientation |
| Realization | Complexifying splits the tangent bundle into the i and −i eigenspaces |

**G** In families test J² first and bracket closure along each manifold fiber second. **T** Complex-linear frames intertwine J. **Cn** The type component of the exterior derivative acts on forms even before integrability. **Sch** An integrable J yields the sheaf of holomorphic functions.

**Condition.** Newlander–Nirenberg gives complex coordinates exactly when N_J(X,Y)=[JX,JY]−J[JX,Y]−J[X,JY]−[X,Y] vanishes.

**Loss.** The induced orientation alone cannot recover J.

**Check.** In coordinates on ℝ⁴ write eⱼ for coordinate vectors. Put Je₁=e₂ and Je₃=a e₄ with a=exp(x₁), completing by J²=−1. Then N_J(e₁,e₃)=−J[e₁,a e₄]=e₃. In real dimension two every smooth almost complex structure is integrable.

## SG05

**$\mathrm{Sp}(2m,\mathbb R)$ — Almost symplectic — $d\omega=0$** · Q02-005 · MSC2020 53D15 53D05 53C10

Real symplectic group on the standard 2m-dimensional representation · [T08](FAMILIES_01_15.md#t08) · [T18](FAMILIES_16_30.md#t18)

| Principle | Classification claim |
|---|---|
| Structure | Choose a nondegenerate alternating two-form ω |
| Symmetry | The model stabilizer is Sp(2m,ℝ). This is the noncompact real symplectic group |
| Dimension | Group dimension m(2m+1), leaving m(2m−1) real parameters, the dimension of alternating two-forms |
| Classification | An adapted frame identifies ω pointwise with the standard form. Globally ωᵐ fixes an orientation |
| Realization | When closed, the inverse bivector gives a Poisson bracket |

**G** Test nondegeneracy on each tangent space and closure on the smooth field. **T** The alternating pairing identifies the tangent and cotangent bundles. **Cn** A quantization requires further choices. **Sch** Darboux charts exist locally in the closed case.

**Condition.** The reduction alone gives the manifolds of [N04](OBJECTS_08_INTEGRABILITY.md#n04). Closedness dω=0 is the extra condition for a symplectic structure as in [N05](OBJECTS_08_INTEGRABILITY.md#n05). In dimension two it is automatic.

**Loss.** The volume form alone loses the original pairing for m greater than one.

**Check.** On ℝ⁴ the forms a dx₁∧dx₂ + a⁻¹ dx₃∧dx₄ have the same square for all positive constants a. Multiplying the standard form by exp(x₁) preserves nondegeneracy but gives a nonzero exterior derivative.

## SG06

**$\mathrm U(m)$ — Almost Hermitian — Kähler integrability** · Q02-006 · MSC2020 53B35 32Q15 53C55

Unitary reduction and the Kähler test · [T13](FAMILIES_01_15.md#t13) · [T17](FAMILIES_16_30.md#t17) · [T18](FAMILIES_16_30.md#t18)

| Principle | Classification claim |
|---|---|
| Structure | Choose positive g and g-orthogonal J, or equivalently ω and compatible J |
| Symmetry | U(m) is the intersection of the orthogonal and real symplectic stabilizers for compatible data |
| Dimension | Group dimension m² and pointwise choice dimension 3m². Fixing g leaves m(m−1) dimensions |
| Classification | The reduction defines an almost Hermitian structure. Forgetting J or g gives different maps |
| Realization | Parallel J makes the Levi-Civita connection complex linear |

**G** Test the two differential equations on the same triple. **T** A unitary frame preserves the Hermitian pairing. **Cn** The Kähler identities relate the de Rham and Dolbeault Laplacians when both tests pass. **Sch** For integrable J the type decomposition gives the Dolbeault complex.

**Condition.** The reduction alone gives the manifolds of [N07](OBJECTS_08_HERMITIAN.md#n07). Kähler as in [N08](OBJECTS_08_HERMITIAN.md#n08) means N_J=0 and dω=0 together, equivalently ∇ᵍJ=0.

**Loss.** Closure alone misses failure of complex integrability. Integrability alone misses failure of closure.

**Check.** Use the J in SG04 with ω=dx₁∧dx₂+dx₃∧dx₄. The metric is diagonal (1,1,a,a⁻¹), hence positive, and dω=0 despite N_J≠0. Conversely standard J with g=exp(x₁)g₀ in dimension four has N_J=0 but dω≠0.

## SG07

**$\mathrm{SU}(m)$ — Special unitary — Torsion-free for holonomy in $\mathrm{SU}(m)$** · Q02-007 · MSC2020 53C10 53C29 32Q25

Special unitary reduction, m ≥ 2 · [T13](FAMILIES_01_15.md#t13) · [T17](FAMILIES_16_30.md#t17) · [T22](FAMILIES_16_30.md#t22)

| Principle | Classification claim |
|---|---|
| Structure | Add a smooth normalized nowhere-zero complex (m,0)-form Ψ to a U(m)-reduction |
| Symmetry | The determinant-one stabilizer is SU(m) |
| Dimension | Group dimension m²−1 and pointwise choice dimension 3m²+1. Over a fixed unitary reduction the extra choice is a phase circle |
| Classification | A section of the unit canonical line is required. Smooth triviality is detected by its first Chern class |
| Realization | A parallel normalized complex volume gives a Ricci-flat Kähler metric with holonomy contained in SU(m) |

**G** In a family, changing the phase changes the chosen tensor. **T** The determinant character detects the reduction from U(m). **Cn** The scalar metric Laplacian cannot detect a moving phase. **Sch** A parallel volume trivializes the holomorphic canonical line in the integrable case.

**Condition.** Require ∇ᵍJ=0 and ∇ᵍΨ=0 for this reduction to be torsion-free. Holonomy containment alone only guarantees a suitable parallel choice in adapted frames.

**Loss.** Forgetting Ψ loses its phase and can hide failure of parallelism.

**Check.** On flat ℂᵐ set Ψ=exp(i x₁)Ψ₀ for the standard normalized parallel volume Ψ₀. The metric still has trivial holonomy, yet ∇ᵍΨ=i dx₁ ⊗ Ψ. A parallel reduction exists but the displayed reduction fails the test.

**References.** Newlander and Nirenberg, *Complex analytic coordinates in almost complex manifolds*, Darboux, *Sur le problème de Pfaff*, and Kobayashi and Nomizu, *Foundations of Differential Geometry* II, chapter IX. Compare [N07–N12](OBJECTS_08_HERMITIAN.md#n07).
