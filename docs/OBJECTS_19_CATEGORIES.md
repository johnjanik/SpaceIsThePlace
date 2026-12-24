# O19 · Noncommutative schemes, categories and motives

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

NQ-IDs distinguish models of O19 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## NQ01

**Noncommutative schemes** · O19-001 · MSC2020 14A22 16E45

Affine differential graded model · [T36](FAMILIES_31_45.md#t36) · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | For a unital dg algebra A over a field k retain the small idempotent-complete stable category Perf(A) of perfect right modules |
| Symmetry | Invert derived Morita equivalences |
| Dimension | The vector dimension of A changes under derived Morita equivalence. No geometric dimension is assigned here |
| Classification | Keep the k-linear enhancement up to equivalence, optionally marking the generator if the algebra must be recovered |
| Realization | Endomorphisms of the free rank-one right module recover A |

**G** Test by perfect modules over scalar extensions, recording the variance. **T** A general right-module category has no specified symmetric tensor product. **Cn** An analytic completion requires more data. **Sch** Tensoring with suitable bimodules implements exact functors.

**Check.** M₂(k) and k have equivalent perfect categories by the matrix idempotent e₁₁. The underlying algebra dimensions are four and one.

## NQ17

**noncommutative K3/Calabi--Yau geometries (framework-dependent)** · O19-017 · MSC2020 14F08 14J35 14J28

K3 category of a smooth complex cubic fourfold X · [T36](FAMILIES_31_45.md#t36) · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Take the right orthogonal to 𝒪, 𝒪(1), 𝒪(2) in Perf(X) with its enhancement |
| Symmetry | Exact autoequivalences preserve Serre duality |
| Dimension | The Serre functor is shift by two. X has complex dimension four. Neither gives the dimension of a moduli space of objects |
| Classification | Keep the admissible component as a two-Calabi–Yau category. An equivalence to a geometric K3 category requires separate evidence |
| Realization | The semiorthogonal decomposition embeds the component in Perf(X) |

**G** Test membership by vanishing of derived maps from all three exceptional objects. **T** The inherited ambient tensor product need not close on the component. **Cn** No spectral triple follows from Serre duality. **Sch** A stability condition and numerical class are extra inputs for moduli.

**Check.** For a simple object E, Ext²(E,E) is dual to End(E), hence one-dimensional. The tangent space Ext¹(E,E) is a separate calculation.

## NQ18

**Landau--Ginzburg categories** · O19-018 · MSC2020 14F08 14B05 18G80

Ungraded-potential Landau–Ginzburg model with parity grading · [T34](FAMILIES_31_45.md#t34) · [T37](FAMILIES_31_45.md#t37) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Take finite-rank matrix factorizations of W=x² on the complex affine line. An odd map d on a parity-graded free module satisfies d²=W times identity |
| Symmetry | Even basis changes conjugate d |
| Dimension | The ambient line has complex dimension one, the critical locus dimension zero, and the category is two-periodic |
| Classification | Use the dg category with morphism differential given by graded commutator, then its homotopy category |
| Realization | For this hypersurface the cokernel construction relates factorizations to the singularity category of ℂ[x]/(x²) |

**G** Over tests retain the equation after scalar extension. **T** Tensoring factorizations adds the potentials. **Cn** The odd map is algebraic and need not be self-adjoint. **Sch** Keep the parity grading under derived constructions.

**Check.** Take both arrows equal to multiplication by x. Their composites give x² and the cokernel is the residue module ℂ. Two-periodicity supplies no six-dimensional placement.

## NQ19

**noncommutative motives** · O19-019 · MSC2020 18N60 14A22

Localizing noncommutative motives · [T36](FAMILIES_31_45.md#t36) · [T44](FAMILIES_31_45.md#t44) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Apply the universal localizing invariant to small stable categories with idempotent completion |
| Symmetry | Morita equivalences induce equivalences of motives |
| Dimension | Suspension degree is a grading. No intrinsic spatial dimension assigned |
| Classification | Use the stable target universal for Morita invariance, filtered colimits and exact sequences sent to cofiber sequences |
| Realization | Nonconnective algebraic K-theory factors through this target |

**G** Test by maps from the motive of finite spectra to recover K-theory. **T** The tensor unit in this setting comes from finite spectra. **Cn** Comparison with analytic operator K-theory needs an explicit functor. **Sch** A split exact sequence gives a direct sum of motives.

**Check.** Applying additivity to NQ17 gives the motive of Perf(X) as the component motive plus three copies of the motive of Perf(ℂ). These summands record exceptional objects.

**References.** Keller, *On differential graded categories*, Kuznetsov, [Derived categories of cubic fourfolds](https://arxiv.org/abs/0808.3351), Orlov, *Triangulated categories of singularities and D-branes in Landau–Ginzburg models*, and Blumberg, Gepner and Tabuada, [A universal characterization of higher algebraic K-theory](https://arxiv.org/abs/1001.2282).
