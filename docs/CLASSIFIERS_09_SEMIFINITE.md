# Q09 · Semifinite factors and projection dimension

[Coverage](COVERAGE_MATRIX.md#factor-types) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Start with a nonzero complex von Neumann algebra M with separable predual. Require Z(M) = ℂ1 before assigning a single factor type. For a state on a C*-algebra, first form its [represented weak closure](OBJECTS_20_ALGEBRAS.md#os17). The algebra ℂ ⊕ ℂ has a faithful trace and minimal projections but two central summands, each of type I₁.

For projections p and q write p ∼ q if a partial isometry v satisfies v* v = p and v v* = q. A finite projection has no equivalent proper subprojection. A minimal projection is nonzero and has no proper nonzero subprojection. These are different tests. In the four cases below a faithful normal semifinite trace τ classifies projections up to ∼ by their extended trace values. The chosen scale matters.

| Model | Minimal projections | Unit | Projection values in the chosen scale |
|---|---|---|---|
| Iₙ | Yes | Finite | 0, 1, …, n |
| I∞ | Yes | Infinite | Nonnegative integers and ∞ |
| II₁ | No | Finite | [0,1] |
| II∞ | No | Infinite | [0,∞] |

The table uses ordinary matrix or operator trace in type I, normalized trace in II₁ and the product trace in FT04. A faithful normal state alone is insufficient to infer a finite unit.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## FT01

**$\mathrm I_n,\mathrm I_\infty$ — Minimal projections; $B(\mathcal H)$ with usual trace** · Q09-001 · MSC2020 46L36 46L10

Type Iₙ for a positive integer n · [T36](FAMILIES_31_45.md#t36) · [T39](FAMILIES_31_45.md#t39)

| Principle | Factor review |
|---|---|
| Structure | Use Mₙ(ℂ) with the ordinary matrix trace |
| Symmetry | Unitary changes of basis preserve rank |
| Dimension | The defining space has dimension n, the algebra n² and the unit trace n |
| Classification | An orthogonal decomposition of the unit into minimal projections has n terms |
| Realization | A minimal corner is ℂ |

**G** Vary subspaces in each Grassmannian. **T** Matrix amplification multiplies the defining rank. **Cn** The trace counts orthogonal rank-one summands. **Sch** Retain the generating module when comparing module categories.

**Criterion.** Iₙ. A factor with minimal projections and finite unit is a full finite matrix algebra. Count minimal summands to recover n.

**Loss.** Normalizing the trace sends every unit to 1. The smallest positive normalized projection trace still detects 1/n.

**Check.** In M₃(ℂ) the projection diag(1,1,0) has ordinary trace 2 and normalized trace 2/3. Acting with multiplicity two leaves its intrinsic factor type I₃.

## FT02

**$\mathrm I_n,\mathrm I_\infty$ — Minimal projections; $B(\mathcal H)$ with usual trace** · Q09-001 · MSC2020 46L36 46L10

Type I∞ on a separable infinite-dimensional Hilbert space · [T36](FAMILIES_31_45.md#t36) · [T42](FAMILIES_31_45.md#t42)

| Principle | Factor review |
|---|---|
| Structure | Use B(ℓ²(ℕ)) with its usual semifinite trace |
| Symmetry | Unitary conjugation transports closed subspaces |
| Dimension | Finite projection traces are integers without an upper bound |
| Classification | Rank-one projections are minimal and the unit is infinite |
| Realization | Finite-rank corners are matrix algebras |

**G** Test increasing finite-dimensional subspaces. **T** A tensor factor may give multiplicity. **Cn** The unilateral shift witnesses infiniteness. **Sch** Keep the operator closure in view.

**Criterion.** I∞. The factor has a minimal projection and an infinite unit. The usual trace assigns 1 to every minimal projection.

**Loss.** A probability density supplies a normalized state, which never satisfies the trace identity.

**Check.** For the shift V, V*V = 1 and VV* = 1−p with p rank one. A tracial state would assign p zero, so none is faithful. With q the projection onto the even basis vectors, q ∼ 1 ∼ 1−q would give 1 = 2, so none exists.

## FT03

**$\mathrm{II}_1$ — No minimal projections; normalized finite faithful trace** · Q09-002 · MSC2020 46L36 46L10 06C20

Type II₁ with normalized trace · [T36](FAMILIES_31_45.md#t36) · [T39](FAMILIES_31_45.md#t39)

| Principle | Factor review |
|---|---|
| Structure | Fix a diffuse finite factor with τ(1) = 1 |
| Symmetry | Equivalent projections have equal trace |
| Dimension | Every real value from zero to one occurs |
| Classification | A nonzero corner pMp has normalized trace τ(−)/τ(p) |
| Realization | The hyperfinite example arises from the tracial weak closure of increasing tensor powers of M₂ |

**G** Vary subprojections of a fixed projection. **T** Use the unnormalized outer matrix trace for module dimensions. **Cn** The tracial state gives trivial modular flow. **Sch** Compare [ZD11](CLASSIFIERS_03_RANKS.md#zd11).

**Criterion.** II₁. The factor has finite unit and no minimal projections. Its normalized faithful normal trace is unique. The hyperfinite II₁ factor with separable predual is unique up to isomorphism, and other II₁ factors exist, see [OS12](OBJECTS_20_FACTORS.md#os12).

**Loss.** The trace range does not classify II₁ factors up to isomorphism or record incidence of individual projections.

**Check.** Take q ≤ p with τ(q) = 1/4 and τ(p) = 1/2. The same q has dimension 1/2 in the normalized corner. Neither projection is minimal.

## FT04

**$\mathrm{II}_\infty$ — No minimal projections; faithful normal semifinite trace with infinite unit trace** · Q09-003 · MSC2020 46L36 46L10 46L06

Type II∞ by semifinite amplification · [T36](FAMILIES_31_45.md#t36) · [T39](FAMILIES_31_45.md#t39) · [T42](FAMILIES_31_45.md#t42)

| Principle | Factor review |
|---|---|
| Structure | Take a II₁ factor R and the spatial von Neumann tensor product R ⊗̄ B(ℓ²) |
| Symmetry | Trace scaling preserves the comparison of projections |
| Dimension | The product trace τ_R ⊗ Tr has infinite unit and continuous finite values |
| Classification | Nonzero finite projections cut out II₁ corners |
| Realization | Use increasing finite matrix corners over R |

**G** Vary the cutoff projection. **T** Tensoring with B(ℓ²) makes the unit infinite, tensoring with Mₖ(ℂ) keeps it finite. **Cn** A faithful normal semifinite trace is unique up to a positive scalar. **Sch** A corner retains a choice of projection.

**Criterion.** II∞. Require a nonzero finite projection, no minimal projections and infinite unit. The first condition excludes type III.

**Loss.** An infinite unit trace alone also occurs in I∞. One finite corner hides the infinite unit of the ambient algebra.

**Check.** For p = 1 ⊗ e₁₁ the product trace is 1 and pMp is isomorphic to R. Replacing e₁₁ by a rank-k projection gives trace k.

### Sources and related records

Murray and von Neumann, *On Rings of Operators* (1936) · Takesaki, *Theory of Operator Algebras I*, chapter V · [Projection lattice](CLASSIFIERS_05_REPRESENTATIONS.md#pr15) · [Earlier factor models](OBJECTS_20_FACTORS.md) · [Type III criteria](CLASSIFIERS_09_MODULAR.md).
