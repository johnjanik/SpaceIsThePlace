# O20 · Hochschild and cyclic cohomology

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

OS-IDs distinguish models of O20 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Specify coefficients and topology before comparing records. Algebraic Hochschild cohomology with values in A and continuous cyclic cohomology with scalar-valued multilinear cochains answer different questions.

## OS10

**Hochschild and cyclic cohomology** · O20-010 · MSC2020 16E40 16S80

Algebraic Hochschild cohomology · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | For a unital associative complex algebra A and bimodule M use cochains Hom(A⊗ⁿ,M) with Hochschild differential b |
| Symmetry | Algebra isomorphisms transport the bimodule and operations |
| Dimension | n is cochain degree. HH⁰(A,A) has vector dimension equal to that of the center |
| Classification | Compute Extⁿ over A ⊗ Aᵒᵖ from A to M using the bar resolution |
| Realization | HH¹(A,A) describes derivations modulo inner ones. HH²(A,A) governs first-order associative deformations modulo equivalence |

**G** Test a new multiplication over dual numbers with square-zero parameter ε. **T** Tensor powers here encode inputs to multilinear operations. **Cn** For normed algebras a continuity requirement changes the cochain problem. **Sch** Derived bimodule maps represent these groups.

**Check.** For A=Mₙ(ℂ) the separability element (1/n)Σᵢⱼ eᵢⱼ ⊗ eⱼᵢ splits multiplication as a bimodule map. Consequently positive Hochschild cohomology vanishes and HH⁰(A,A)=ℂ.

## OS18

**Hochschild and cyclic cohomology** · O20-010 · MSC2020 19D55 46L80 58B34

Continuous cyclic cocycle on the smooth circle · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | On the Fréchet algebra C∞(S¹) use continuous scalar multilinear cochains with cyclic symmetry up to the sign (−1)ⁿ in degree n and differential b |
| Symmetry | Orientation-preserving reparametrizations preserve the integral |
| Dimension | Degree one is a cohomological grading. Periodic cyclic theory retains parity |
| Classification | Take ψ(f₀,f₁)=(1/2πi)∫ f₀ df₁ on the positively oriented circle |
| Realization | The cocycle on invertible functions computes winding with the displayed normalization |

**G** Evaluate on (u⁻¹,u) for a smooth nowhere-zero function. **T** Products of cochains require a specified cohomology theory. **Cn** Compression of the coordinate multiplier to nonnegative modes gives the shift of [NQ04](OBJECTS_19_DYNAMICS.md#nq04). **Sch** Connes’ mixed complex uses b and B to connect Hochschild and cyclic theories.

**Check.** Integration of d(f₀f₁) gives antisymmetry and the Leibniz rule gives bψ=0. For u(z)=z the value is +1. The compressed shift has Fredholm index −1 in the kernel-minus-cokernel convention.

**References.** Loday, *Cyclic Homology*, chapters 1–2, and Connes, *Noncommutative Geometry*, chapter III. See also the periodic circle in [OS05](OBJECTS_20_SPECTRAL.md#os05).
