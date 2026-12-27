# Q04 · Negative through three

[Coverage](COVERAGE_MATRIX.md) · [Dimension conventions](COVERAGE_MATRIX.md#dimension-conventions) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

The bold heading preserves the source bundle. Each example below names the measurement or explains why it stays unplaced. ZD numbers refer to Q03. MSC2020 tags in the heading collect the row codes in order of first use, primary first. G tests families, T tensor structure, Cn operator models and Sch categorical coefficients.

## FL01

**Negative — No nonempty ordinary negative-dimensional manifolds — $BG$, derived/graded NC algebras, negative virtual dimensions (distinct grading)** · Q04-001 · MSC2020 14D23 14A30 18G80 14A22

[T32](FAMILIES_31_45.md#t32) · [T34](FAMILIES_31_45.md#t34) · [T36](FAMILIES_31_45.md#t36)

| Principle | Floor review |
|---|---|
| Structure | Fix a stack, a derived enhancement or a graded object |
| Symmetry | Stabilizers contribute to stack dimension |
| Dimension | Keep signs attached to their conventions |
| Classification | Distinguish automorphisms from obstruction directions |
| Realization | A truncation may be nonempty even with negative virtual rank |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Algebraic BG | 14D23 | ZD08 | −dim G for smooth algebraic G of finite type over a field. |
| Derived zero locus | 14A30 | ZD07 | Ambient dimension minus bundle rank in this model. |
| Derived or graded noncommutative algebra | 18G80 14A22 | ZD23 | A derived noncommutative algebra is a unital associative dg algebra over a commutative ring, up to quasi-isomorphism, as in [ZD27](CLASSIFIERS_03_DEGREES.md#zd27). [NQ01](OBJECTS_19_CATEGORIES.md#nq01) passes to its perfect modules and inverts derived Morita equivalences. A graded algebra is a direct sum of pieces Aₙ, n ∈ ℤ, with AₘAₙ ⊂ Aₘ₊ₙ and 1 ∈ A₀. Negative degree is a grading only. |

**G** Test stabilizers and square-zero extensions. **T** Ranks add with signs in complexes. **Cn** Operator gradings need their own index. **Sch** Shifts change cohomological degrees.

**Placement.** No nonempty ordinary manifold goes here. BG enters when dim G ≥ 1 and a derived zero locus when the rank exceeds the ambient dimension.

**Loss.** The same negative integer can record different phenomena.

**Check.** For the zero section of a rank-two bundle on a line the virtual value is −1 and the classical locus has dimension one.

## FL02

**0 — Points, finite/discrete sets, Cantor (covering dim. 0), Sierpiński (finite space) — $\operatorname{Spec}k$, Artinian schemes with nilpotents, finite étale schemes, $B\Gamma$, Artin motives, matrix algebras (finite spectral models if specified)** · Q04-002 · MSC2020 54F45 28A80 54D10 14A15 14D23 14C15 46L05 58B34

[T04](FAMILIES_01_15.md#t04) · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32) · [T38](FAMILIES_31_45.md#t38)

| Principle | Floor review |
|---|---|
| Structure | Compare zero-dimensional spaces with coefficients carried by them |
| Symmetry | Finite inertia can persist |
| Dimension | Zero depends on the chosen invariant |
| Classification | Separate a finite set, a scheme and a representation |
| Realization | Points can retain nilpotents through test rings |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Point, nonempty discrete set with discrete metric | 54F45 | ZD04 | Covering dimension zero, independently of cardinality. |
| Middle-thirds Cantor set | 54F45 28A80 | ZD04 ZD05 | Zero for covers and log 2/log 3 for Euclidean Hausdorff dimension. |
| Sierpiński space | 54D10 | ZD04 | Outside its scope, since the space is not Hausdorff. Under the open refinement definition every cover contains the whole space, giving zero. Its specialization chain has length one. |
| Spec k, nonzero Artinian affine schemes, nonempty finite étale schemes over k | 14A15 | ZD03 | Krull zero, even in the presence of nilpotents in the Artinian case. An Artinian scheme is the spectrum of an Artinian ring, equivalently a finite disjoint union of spectra of Artinian local rings. Its topological space is finite and discrete. See [Y31](OBJECTS_10_SCHEMES.md#y31). |
| Classifying stack BΓ of a finite étale group | 14D23 | ZD08 | Stack zero over the field. |
| Artin motive | 14C15 | ZD03 | Zero belongs to the finite étale source. Realization rank is separate. [MA01](OBJECTS_22_MOTIVES.md#ma01) defines Artin motives over every field. |
| Matrix algebra with finite spectral data | 46L05 58B34 | ZD09 | Zero summability threshold for a finite-dimensional representation with finite trace and self-adjoint D. |

**G** Probe with dual numbers. **T** Artin realizations keep the permutation representation, which nonisomorphic finite étale schemes can share. **Cn** A finite triple has a finite trace for every positive exponent. **Sch** The stack retains finite automorphisms.

**Placement.** Keep the non-Hausdorff case outside the convention of ZD04.

**Loss.** Zero does not imply one point or trivial symmetry.

**Check.** The dual numbers have one prime but admit a nonzero square-zero element. Their tangent space has dimension one.

## FL03

**1 — $\mathbb R$, $S^1=\mathrm U(1)$, trefoil knot as embedded circle, graphs, trees — $\operatorname{Spec}\mathbb Z$ and algebraic curves (Krull 1), Bruhat--Tits trees, stacky intervals/circles $[S^1/\mathbb Z_n]$, $C(S^1)\rtimes\mathbb Z_n$, Toeplitz algebra** · Q04-003 · MSC2020 22E15 57K10 05C05 54F45 20E42 13C15 14H05 57R18 46L55 47L80

[T04](FAMILIES_01_15.md#t04) · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32) · [T36](FAMILIES_31_45.md#t36)

| Principle | Floor review |
|---|---|
| Structure | Fix a curve, one-complex or quotient presentation |
| Symmetry | A rotation action and a reflection action have different stabilizers |
| Dimension | Name real, covering or Krull dimension |
| Classification | An embedding is extra structure on a circle |
| Realization | Follow the complement to FL05 |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| ℝ and S¹=U(1) | 22E15 | ZD02 | One real coordinate locally. |
| Trefoil in S³ | 57K10 | ZD02 | Embedded circle dimension one, ambient dimension three. [SX24](SUPPLEMENTAL_08_THREE.md#sx24) defines knots up to isotopy and gives both trefoils by explicit embeddings. |
| Graphs and trees | 05C05 54F45 | ZD04 | Locally finite geometric realizations with an edge have covering dimension one. Vertex sets alone may be discrete. |
| Bruhat–Tits tree of PGL₂ over ℚ_p | 20E42 | ZD04 | The edge realization is one-dimensional. |
| Spec ℤ and integral algebraic curves | 13C15 14H05 | ZD03 | Krull one. |
| Stacky circle or interval | 57R18 | ZD02 | Real orbifold dimension one in the finite transformation-groupoid models, allowing mirrors. [ST10](OBJECTS_15_ORBIFOLDS.md#st10) defines stacky circles and [ST09](OBJECTS_15_ORBIFOLDS.md#st09) stacky intervals. |
| Circle crossed product and Toeplitz algebra | 46L55 47L80 | ZD04 | One applies to the orbit circle for free finite rotations or to the symbol circle of the Toeplitz algebra, see [NQ04](OBJECTS_19_DYNAMICS.md#nq04). No spectral value follows for the algebra. [NQ02](OBJECTS_19_DYNAMICS.md#nq02) has the algebras of all actions of a finite cyclic group on the circle. |

**G** Test local branches or prime chains. **T** Transport around loops can act on coefficients. **Cn** A symbol map retains a boundary. **Sch** Groupoid sheaves keep endpoint inertia.

**Placement.** A one-dimensional origin need not give spectral dimension one.

**Loss.** An abstract circle forgets the knot type.

**Check.** Reflecting the circle gives an interval with two fixed endpoint orbits. Free cyclic rotations instead give a circle quotient.

## FL04

**2 — $S^2$, $T^2$, Riemann and symplectic surfaces, elliptic curves over $\mathbb C$, modular curves, $\mathbb H^2$ — $\mathcal M_{1,1}$, $Y_0(N)$, $[T^2/\Gamma]$, weighted projective lines, $A_\alpha$ with 2D spectral triple; $\operatorname{Spec}\mathbb Z[x]$ Krull dim. 2** · Q04-004 · MSC2020 57K20 53D05 14H52 14G35 14D23 57R18 58B34 58B32 13C15

[T13](FAMILIES_01_15.md#t13) · [T17](FAMILIES_16_30.md#t17) · [T18](FAMILIES_16_30.md#t18) · [T32](FAMILIES_31_45.md#t32) · [T38](FAMILIES_31_45.md#t38)

| Principle | Floor review |
|---|---|
| Structure | Use smooth surfaces or their stated analogues |
| Symmetry | Finite stabilizers preserve local dimension |
| Dimension | Complex curves give two real coordinates |
| Classification | Keep the moduli problem apart from its fibers |
| Realization | Analytify over ℂ before doubling |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| S², T², hyperbolic plane, Riemann and symplectic surfaces | 57K20 53D05 | ZD02 | Real two. A Riemann surface has complex dimension one. |
| Elliptic curves, Y₀(N), modular curves | 14H52 14G35 | ZD02 | Complex one under smooth complex realization. |
| Elliptic stack and weighted projective line | 14D23 | ZD08 ZD02 | Over ℂ the weighted quotient of the punctured affine plane by positive-weight multiplicative scaling has dimension 2−1=1 complex. Both stacks have real two-dimensional orbifold charts. [MD08](OBJECTS_17_CURVES.md#md08) has the elliptic stack, [ST08](OBJECTS_15_ORBIFOLDS.md#st08) the quotients ℙ(a,b), and [ST24](OBJECTS_15_ORBIFOLDS.md#st24) the weighted projective lines with any number of points, which have the same dimension. |
| Torus quotient by finite Γ | 57R18 | ZD02 | A smooth finite group action gives real two-dimensional orbifold charts. |
| Rotation algebra and Podleś sphere | 58B34 58B32 | ZD09 | Two for the flat torus triple and the isospectral sphere triple respectively. [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) and [NQ15](OBJECTS_19_QUANTUM.md#nq15) define the algebras. |
| Spec ℤ[x] | 13C15 | ZD03 | Krull two, see [U09](OBJECTS_12_POINTS.md#u09). No real surface asserted. |

**G** Test chart dimension and isotropy. **T** A symplectic form pairs two tangent directions. **Cn** Use the specified Dirac triple. **Sch** Stack descent remembers orbifold points.

**Placement.** Move the chosen Podleś spectral model here from its source association in FL05.

**Loss.** Equal real dimension does not identify a fiber of a family with its base.

**Check.** The elliptic stack and an elliptic fiber each give two real dimensions in analytic charts. Their universal family has four.

## FL05

**3 — $S^3$, $\mathbb H^3$, $\mathrm{SU}(2)$, $\mathrm{SL}_2(\mathbb R)$, knot complements, contact 3-manifolds, Thurston geometries — 3D orbifolds, Seifert fibered stacks, foliation algebras, quantum $\mathrm{SU}_q(2)$ and Podleś sphere, arithmetic threefolds (Krull 3)** · Q04-005 · MSC2020 57K35 22E15 57K10 57K30 53D10 57R18 55R10 57R30 46L55 58B32 58B34 14G40

[T13](FAMILIES_01_15.md#t13) · [T19](FAMILIES_16_30.md#t19) · [T23](FAMILIES_16_30.md#t23) · [T32](FAMILIES_31_45.md#t32) · [T38](FAMILIES_31_45.md#t38)

| Principle | Floor review |
|---|---|
| Structure | Use three-manifolds, Lie groups and specified quotient or spectral models |
| Symmetry | Local homogeneous models may have different isometry groups |
| Dimension | The Lie group, its quotient and a chosen representation have separate dimensions |
| Classification | Distinguish model geometry from a manifold locally modeled on it |
| Realization | A knot exterior has torus boundary |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Eight Thurston geometries | 57K35 | ZD02 | S³, Euclidean 3-space, hyperbolic 3-space, S² × ℝ, hyperbolic plane × ℝ, universal cover of SL₂(ℝ), Nil and Sol all have real dimension three. [SX23](SUPPLEMENTAL_08_THREE.md#sx23) defines a model geometry and lists groups, stabilizers, metrics and closed quotients. |
| SU(2) and SL₂(ℝ) | 22E15 | ZD02 | Both real three. SU(2) is diffeomorphic to S³. |
| Trefoil complement and Dehn surgery | 57K10 57K30 | ZD02 | The open complement is three-dimensional. Filling its compact exterior along a slope produces a closed three-manifold. [SX24](SUPPLEMENTAL_08_THREE.md#sx24) defines complement and exterior, [SX26](SUPPLEMENTAL_08_THREE.md#sx26) defines slopes and surgery on links, and [SX25](SUPPLEMENTAL_08_THREE.md#sx25) compares the complement with SL₂(ℤ)∖SL₂(ℝ). |
| Contact three-manifold | 53D10 | ZD02 | Three-dimensional base with a two-plane contact field. |
| Orbifold and Seifert examples | 57R18 57K35 55R10 | ZD02 | A three-orbifold has three-dimensional charts. A Seifert three-manifold has a two-dimensional orbifold base and circle fibers. [L13](OBJECTS_04_FOLIATIONS.md#l13) defines orbifolds and [ST25](OBJECTS_15_ORBIFOLDS.md#st25) Seifert fibrations over every base. |
| Foliation algebra | 57R30 46L55 | ZD09 | An ambient three-manifold alone supplies no summability threshold. [NQ30](OBJECTS_19_DYNAMICS.md#nq30) defines the algebras of a foliation. |
| Quantum SU_q(2) and Podleś sphere | 58B32 58B34 | ZD09 | For 0<q<1 the isospectral triple on the quantum group SU_q(2) of [NQ14](OBJECTS_19_QUANTUM.md#nq14) has dimension three. The isospectral triple on the Podleś sphere of [NQ15](OBJECTS_19_QUANTUM.md#nq15) has dimension two. |
| Arithmetic threefold | 14G40 | ZD03 | Krull three as total dimension. The name means an integral scheme, separated, flat and of finite type over ℤ, with generic fiber of dimension two. Flatness excludes threefolds over a finite field. Regularity and properness are extra conditions. Spec ℤ[x,y] is affine, and [U02](OBJECTS_12_MODELS.md#u02) takes projective models. |

**G** Use three-coordinate charts away from the removed knot. **T** The defining complex representation of SU(2) has rank two. **Cn** Spectral dimension requires an operator. **Sch** Orbifold charts retain isotropy.

**Placement.** Retain conditional and redirected entries with their original source association.

**Loss.** An ambient dimension does not determine a leaf or quotient dimension.

**Check.** SL₂(ℝ) has four matrix coordinates and one regular determinant equation. Quotient by SO(2) gives the two-dimensional hyperbolic plane.

**Sources.** See [ZD01, ZD02, ZD04, ZD05 and ZD16](CLASSIFIERS_03_SPACES.md), [ZD03, ZD07 and ZD08](CLASSIFIERS_03_MODULI.md), [ZD09](CLASSIFIERS_03_GROWTH.md#zd09), [ZD23](CLASSIFIERS_03_DEGREES.md#zd23), Scott, *The geometries of 3-manifolds*, Grothendieck and Dieudonné, *Éléments de géométrie algébrique I*, 6.2.1, and Atiyah and Macdonald, *Introduction to Commutative Algebra*, chapter 8, for Artinian schemes, Keller, [On differential graded categories](https://arxiv.org/abs/math/0601185), Moriwaki, [Arithmetic height functions over finitely generated fields](https://arxiv.org/abs/math/9809016), for flat integral schemes over ℤ, [The Dirac operator on SU_q(2)](https://arxiv.org/abs/math/0411609) and [Dirac operators on all Podleś quantum spheres](https://arxiv.org/abs/math/0606480).
