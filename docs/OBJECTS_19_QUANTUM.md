# O19 · Quantum symmetry and homogeneous spaces

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

NQ-IDs distinguish models of O19 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Throughout the compact deformations take 0 < q < 1. Use minimal C∗ tensor products for compact quantum groups and algebraic tensor products for Hopf cores. Q04-005 groups the Podleś sphere with its ambient quantum group. For placement follow NQ15 and Q04-004 for the specified sphere triple. Preserve Q04-005 as a source association only.

## NQ14

**quantum $\operatorname{SU}_q(2)$** · O19-014 · MSC2020 46L67 20G42 58B32

Compact quantum SU(2) · [T37](FAMILIES_31_45.md#t37) · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | Take the universal C∗-algebra making the matrix with rows (a,−q c*) and (c,a*) unitary, with c normal |
| Symmetry | Coproduct is matrix multiplication across tensor legs |
| Dimension | Three is the real dimension of the classical group at q=1. The fundamental corepresentation has vector dimension two |
| Classification | Retain the coproduct and polynomial Hopf core |
| Realization | A diagonal circle subgroup sets c to zero and a to the circle coordinate |

**G** Characters form the maximal classical subgroup, the diagonal circle. **T** The fundamental unitary generates the corepresentation category under tensor operations and subobjects. **Cn** Use the invariant Haar state. **Sch** Intertwiners form a rigid C∗ tensor category.

**Check.** Subtracting aa*+q²cc*=1 from a*a+c*c=1 in a scalar representation forces c=0, so the characters form a circle.

## NQ15

**Podleś spheres** · O19-015 · MSC2020 58B32 46L67 58B34

Standard Podleś sphere · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | Take the right circle fixed subalgebra of NQ14 via the diagonal subgroup |
| Symmetry | Left quantum SU(2) coacts |
| Dimension | The classical quotient has real dimension two. Choose an equivariant Dirac model with linear eigenvalue growth in spin and linear multiplicities, giving spectral dimension two |
| Classification | Fix the standard quotient member of the Podleś family |
| Realization | The spectral subspaces of the circle action yield associated line modules |

**G** The fixed point condition tests descent. **T** Circle weights select the associated modules. **Cn** Haar averaging projects onto the invariant algebra. **Sch** Equivariant modules retain the left coaction.

**Check.** Both a and c have weight one, so ac* has weight zero. The summability series behaves as Σ n^(1−s), converging for s > 2.

## NQ20

**quantum groups** · O19-020 · MSC2020 17B37 16T20

Drinfeld–Jimbo enveloping algebra for sl₂ · [T37](FAMILIES_31_45.md#t37) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Over ℂ with q nonzero and not a root of unity, use K invertible with KEK⁻¹=q²E, KFK⁻¹=q⁻²F and EF−FE=(K−K⁻¹)/(q−q⁻¹) |
| Symmetry | K is group-like. Set ΔE=E⊗1+K⊗E and ΔF=F⊗K⁻¹+1⊗F |
| Dimension | Finite-dimensional simple type-one modules of highest weight n ≥ 0 have vector dimension n+1 |
| Classification | Use the Hopf algebra with the displayed coproduct convention |
| Realization | Matrix coefficients give a quantized function algebra with additional choices for a compact form |

**G** Test relations on weight modules. **T** The coproduct defines tensor products. **Cn** No operator norm completion assumed. **Sch** Keep the tensor category of type-one modules.

**Check.** The two-dimensional simple tensored with itself splits into highest weights two and zero, accounting for 3+1 dimensions.

## NQ21

**Hopf algebras** · O19-021 · MSC2020 16T05 18M05

Group Hopf algebra · [T37](FAMILIES_31_45.md#t37) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | For finite H take ℂ[H] with Δh=h⊗h, ε(h)=1 and antipode h⁻¹ |
| Symmetry | Hopf automorphisms permute group-like elements compatibly with multiplication |
| Dimension | Vector dimension equals the order of H |
| Classification | The group-like elements recover H |
| Realization | The dual Hopf algebra is the function algebra on H |

**G** Algebra maps to endomorphisms are linear representations. **T** The coproduct induces diagonal tensor actions. **Cn** The regular representation gives a finite C∗ model with h*=h⁻¹. **Sch** Finite-dimensional modules have duals via the antipode.

**Check.** For H=S₃ the product is noncommutative but Δ is cocommutative on every basis element.

## NQ22

**compact quantum groups** · O19-022 · MSC2020 46L67 18M25

Woronowicz compact quantum group · [T37](FAMILIES_31_45.md#t37) · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | A nonzero unital C∗-algebra A with coassociative unital coproduct such that Δ(A)(1⊗A) and Δ(A)(A⊗1) have dense linear spans |
| Symmetry | Left and right invariance specify the Haar state |
| Dimension | Intrinsic tensor dimension can differ from underlying Hilbert dimension |
| Classification | Distinguish universal and reduced completions of the polynomial Hopf algebra |
| Realization | Unitary coefficient spaces span a dense subalgebra |

**G** Characters detect only classical symmetries. **T** Use rigid unitary representations with their concrete fiber functor for reconstruction of the core. **Cn** The Haar GNS representation defines the reduced completion. **Sch** The forgetful tensor functor is extra data beyond fusion rules.

**Check.** For NQ14 the fundamental intrinsic dimension q+q⁻¹ exceeds its ordinary dimension two.

## NQ23

**quantum homogeneous spaces** · O19-023 · MSC2020 46L67 58B32

Right subgroup quotient · [T37](FAMILIES_31_45.md#t37) · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | Given compact quantum G and a surjective compatible map π to the functions of H, take elements x with (id⊗π)Δx=x⊗1 |
| Symmetry | The left G coaction restricts by coassociativity |
| Dimension | No general dimension subtraction for this C∗ construction |
| Classification | Keep the fixed algebra with its coaction. General ergodic coactions need not arise this way |
| Realization | Average the right coaction with the Haar state of H |

**G** Invariant elements solve an equalizer condition. **T** H corepresentations supply associated modules in the principal setting. **Cn** Averaging gives a conditional expectation. **Sch** Equivariant modules form a module category.

**Check.** For H=G apply Haar averaging to see the quotient consists of scalars. For trivial H the quotient retains all of A.

## NQ24

**quantum $G_2$ spaces (framework-dependent)** · O19-016 · MSC2020 20G42 46L67

Compact quantum group of type G₂ · [T37](FAMILIES_31_45.md#t37) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Use representative functions of the compact real form of the Drinfeld–Jimbo deformation in type G₂ |
| Symmetry | The quantum group acts on itself by coproduct |
| Dimension | Fourteen is the classical compact Lie group dimension. Seven is the vector dimension of the smaller fundamental representation |
| Classification | Fix root datum, deformation parameter and reduced completion |
| Realization | Matrix coefficients of type-one modules generate the polynomial core |

**G** Test the coaction on finite-dimensional coefficient spaces. **T** Highest weights index irreducible corepresentations. **Cn** Complete in the Haar representation. **Sch** The tensor category retains the exceptional root datum through its representation theory.

**Check.** Twelve roots plus rank two give the classical dimension fourteen. A seven-dimensional representation does not give this group a seven-dimensional base. See [NQ16](OBJECTS_19_DEFORMATIONS.md#nq16) for a different reading.

**References.** Woronowicz, *Compact matrix pseudogroups*, Podleś, *Quantum spheres*, [Dirac operators on all Podleś quantum spheres](https://arxiv.org/abs/math/0606480), Neshveyev and Tuset, *Compact Quantum Groups and Their Representation Categories*, and Chari and Pressley, *A Guide to Quantum Groups*.
