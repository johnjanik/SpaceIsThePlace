# Q03 · Hilbert dimension, traces and continuous rank

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ZD records give a dimension convention, its inputs and the permissible Z-axis comparison. The first MSC2020 code is primary. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Each placement is local to its stated hypotheses.

## ZD11

**von Neumann and continuous rank — Modules and projection lattices** · Q03-011 · MSC2020 46L10 46L08 06C20

Trace dimension of a projective module · [T36](FAMILIES_31_45.md#t36) · [T39](FAMILIES_31_45.md#t39)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a finite factor M with normalized trace τ. A projection p in Mₙ(M) represents the right module pMⁿ |
| Symmetry | Murray–von Neumann equivalence preserves trace |
| Dimension | Use the sum of τ(pᵢᵢ), with the ordinary unnormalized matrix trace on the outer matrix index |
| Classification | This gives dimension one to M and n to Mⁿ. Projection comparison in a finite factor is governed by trace |
| Realization | In a II₁ factor subprojections of the identity have every dimension in [0,1] |

**G** Test additivity on orthogonal projections. **T** Normalization must be tracked under amplification. **Cn** The trace gives a real valuation on the projection lattice, for that of M the dimension function D of [K21](OBJECTS_01_ORDER.md#k21). **Sch** Equivalent projective modules have equal dimensions.

**Placement.** A type III factor has no such faithful normal semifinite trace. Record inapplicability there, not zero or infinity.

**Loss.** A bare Hilbert representation without the acting factor and trace misses this scale.

**Check.** For M=M₂(ℂ) a minimal projection gives module dimension 1/2. Its right ideal has complex vector dimension two. Two copies make a free rank-one module.

## ZD22

**von Neumann and continuous rank — Modules and projection lattices** · Q03-011 · MSC2020 06C20 15A03

Normalized subspace rank and metric ultraproduct · [T39](FAMILIES_31_45.md#t39) · [T02](FAMILIES_01_15.md#t02)

| Principle | Dimension convention |
|---|---|
| Structure | Fix vector spaces Vₙ over one field, dimensions Nₙ tending to infinity and a nonprincipal ultrafilter. Divide subspace dimensions by Nₙ |
| Symmetry | Invertible changes of basis preserve rank and normalized rank distance |
| Dimension | Use the ultralimit of the normalized dimensions after identifying sequences at zero limiting distance |
| Classification | Distance is the dimension of the sum minus that of the intersection, divided by Nₙ |
| Realization | Ordinary convergence gives the same value for any such ultrafilter |

**G** Test a nested pair by the dimension difference. **T** For Vₙ=D tensor-powered n times, use Nₙ=(dim D)ⁿ. This is a subspace fraction. **Cn** A numerical agreement with a factor trace supplies no operator realization by itself. **Sch** The modular dimension identity descends from each finite subspace lattice.

**Placement.** Record the denominator and limiting procedure. Compare [MA21](OBJECTS_22_GAUSSIAN.md#ma21) for the motivic project.

**Loss.** A sequence of nonzero lines becomes equal to zero in the metric quotient.

**Check.** Subspaces spanned by the first floor(Nₙ/3) basis vectors have limiting rank 1/3. Complementary coordinate spaces have limiting rank 2/3. In the same way the first floor(aNₙ) basis vectors give the limiting rank a, for every a in [0,1].

## ZD15

**Hilbert-space — State space or representation** · Q03-015 · MSC2020 46C05 46L30

Hilbert dimension of a space or representation · [T42](FAMILIES_31_45.md#t42) · [T36](FAMILIES_31_45.md#t36)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a real or complex Hilbert space H with its inner product |
| Symmetry | Unitary or orthogonal equivalence preserves orthonormal basis cardinality |
| Dimension | The Hilbert dimension is the cardinality of a complete orthonormal set |
| Classification | This classifies Hilbert spaces up to linear isometry over a fixed scalar field. Classifying representations also requires the action |
| Realization | The space of square-summable sequences indexed by a set I has Hilbert dimension the cardinality of I |

**G** Test completeness by vanishing of the orthogonal complement. **T** Hilbert tensor products multiply basis cardinalities. **Cn** The GNS Hilbert space depends on the state. **Sch** The forgetful functor from representations discards the algebra action.

**Placement.** Name the scalar field, Hilbert space and representation. Distinguish a space of vectors from the manifold of rays and from the convex set of density operators.

**Loss.** The algebraic Hamel dimension and orthonormal dimension can differ. ℓ² on the natural numbers has countable Hilbert dimension but no countable Hamel basis by Baire category.

**Check.** For M₂(ℂ) the defining representation has Hilbert dimension two and the trace GNS space dimension four. Each is finite while the algebra has normalized identity trace one.

**Sources.** Murray and von Neumann, *On Rings of Operators*, Lück, *L²-Invariants*, chapter 6, and the project note *Deriving Arithmetic Gaussian Geometry*, proposition 5.1. See [OS17](OBJECTS_20_ALGEBRAS.md#os17) for the state-dependent calculation.
