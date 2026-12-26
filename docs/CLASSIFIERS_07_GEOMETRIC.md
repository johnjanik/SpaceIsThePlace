# Q07 · Local, global and analytic geometry

[Coverage](COVERAGE_MATRIX.md#langlands-incarnations) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

The shared word Hecke can denote a functor on a sheaf category or an integral operator on a Hilbert space. Read the domain and codomain before transferring any spectral assertion. See [Q06 Hecke geometry](CLASSIFIERS_06_GEOMETRY.md) for the common correspondence.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## LI05

**Local geometric — Fargues--Fontaine curve — Fargues--Scholze program** · Q07-005 · MSC2020 14G45 14D24 11S37

Fargues–Scholze spectral action for split reductive G over a p-adic field F · [T29](FAMILIES_16_30.md#t29) · [T32](FAMILIES_31_45.md#t32) · [T45](FAMILIES_31_45.md#t45)

| Principle | Langlands incarnation |
|---|---|
| Structure | Use the relative Fargues–Fontaine curve and coefficients in ℚ̄_ℓ with ℓ distinct from p and a fixed square root of q. The other square root twists a parameter of GL₂ by the unramified quadratic character |
| Symmetry | Bundle strata encode groups of automorphisms including G(F) at the trivial bundle |
| Dimension | The dimension of the schematic curve does not grade the entire sheaf category |
| Classification | Separate the stack of Weil parameters from its semisimple points |
| Realization | Use perfect complexes on the parameter stack acting on the lisse derived category on Bun_G |

**G** Test bundles on relative curves. **T** Geometric Satake supplies dual-group coefficients. **Cn** Smooth representations occur through bundle strata. **Sch** Perfect complexes give endofunctors by the spectral action.

**Bridge.** Theorem. The Fargues–Scholze construction includes a monoidal action and attaches semisimple parameters to irreducible smooth representations. On the stratum of b the lisse derived category is the derived category of all smooth representations of G_b(F), the automorphism group of the isocrystal of b, called J_b(ℚ_p) in [Z23](OBJECTS_13_PERIODS.md#z23) for F = ℚ_p. On all of Bun_G the lisse derived category contains sheaves extended by zero from the open stratum of the trivial bundle. So its objects need not be locally constant, in contrast to the lisse sheaves of [CL19](CLASSIFIERS_01_COEFFICIENTS.md#cl19). See [LC05](CLASSIFIERS_06_ARITHMETIC.md#lc05), where the p-adic field is called E, and [LC15](CLASSIFIERS_06_SPECTRAL.md#lc15). Fargues and Scholze treat every reductive group over every non-Archimedean local field, and the action also exists over ℤ_ℓ under a condition on ℓ. For quasisplit G they conjecture an equivalence between the compact objects of the category on Bun_G and the bounded coherent complexes on the parameter stack with quasicompact support, for integral coefficients with nilpotent singular support.

**Loss.** An action alone does not establish an equivalence of the acting and receiving categories. The chart named Local geometric shows another program, critical-level modules and opers over the complex formal disc, see [C08](review/charts/chart-08.md). Semisimplification can lose monodromy as in [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04).

**Check.** The unit perfect complex acts by the identity. For a split torus the trivial character of the dual torus and its tensor product with itself must therefore induce the same unit operation.

## LI06

**Global geometric — Smooth algebraic curves — Bundle stacks and local systems** · Q07-006 · MSC2020 14D24 14F10 14A30

Unramified de Rham geometric Langlands over ℂ for connected reductive G and smooth connected projective curve X · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32) · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general the base field is algebraically closed of characteristic zero. Hecke functors make the half-twisted D-modules on Bun_G ([LC09](CLASSIFIERS_06_GEOMETRY.md#lc09)) a module category over QCoh(LocSys). There is one functor to QCoh(LocSys) that is linear for this action and whose global sections are, up to a shift, the vacuum Whittaker coefficient. This is the de Rham cohomology of the pullback to the stack of twisted N-bundles, tensored with the exponential D-module of a nondegenerate character. This functor lifts uniquely to sheaves with nilpotent singular support ([LC10](CLASSIFIERS_06_GEOMETRY.md#lc10)) if compact objects go to complexes bounded below, and the theorem says that this lift is an equivalence. De Rham belongs to the name. In the Betti version of Ben-Zvi and Nadler sheaves with nilpotent singular support on the analytic Bun_G replace D-modules, and representations of the fundamental group replace flat bundles. A version with restricted variation also covers ℓ-adic sheaves. Marked points change both sides. The table keeps the unramified case over ℂ.

| Principle | Langlands incarnation |
|---|---|
| Structure | Fix the half-twisting convention on Bun_G and the derived stack of dual-group de Rham local systems |
| Symmetry | Hecke functors match dual-group operations |
| Dimension | The base curve, the bundle stack and the tangent complex have separate dimensions |
| Classification | Compare categories rather than isomorphism classes of their underlying moduli points |
| Realization | Use nilpotent singular support on the spectral side |

**G** Families retain bundle and connection automorphisms. **T** Satake makes tensor compatibility visible. **Cn** An operator on half-densities needs an analytic realization. **Sch** Retain derived directions in the spectral category.

**Bridge.** Theorem. The characteristic-zero proof series gives $\mathrm{DMod}_{1/2}(\mathrm{Bun}_G(X))\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}^{\mathrm{dR}}_{\check G}(X))$ in this setting. See [LC09–LC10](CLASSIFIERS_06_GEOMETRY.md#lc09).

**Loss.** Removing the singular-support condition changes the assertion. This theorem alone gives no analytic spectrum on a Hilbert space.

**Check.** For Gₘ the nilpotent cone in the dual Lie algebra consists only of zero. The support condition becomes zero singular support even though the derived stack can have obstruction directions.

## LI07

**Analytic geometric — Curves over local fields — Hecke operators and spectral theory** · Q07-007 · MSC2020 22E57 47B07

Etingof–Frenkel–Kazhdan parabolic PGL₂ model on the complex projective line · [T28](FAMILIES_16_30.md#t28) · [T38](FAMILIES_31_45.md#t38) · [T32](FAMILIES_31_45.md#t32)

**Range.** In general four distinct points of ℙ¹ become 0, t, 1, ∞ with t ≠ 0, 1 by a Möbius transformation. An open dense part of the moduli space consists of the trivial bundle with the lines of slopes 0, y, 1, ∞ over these points. So the Hilbert space is the space L²(ℂ) of half-densities φ(y)abs(dy). The modification at x along the line of slope s, followed by the one at ∞, changes y into the z with z(s−x)(s−y) = (ts−xy)(s−1). For given z this is a quadratic equation in s with the discriminant f_t(x,y,z) = (xy+yz+zx−t)²+4xyz(1+t−x−y−z). Up to a positive constant (Hₓφ)(y) = ∫φ(z)abs(f_t(x,y,z))⁻¹d²z. The operators Hₓ are self-adjoint and commute with L = ∂_y y(y−1)(y−t)∂_y + y. If Lφ = μφ and Hₓφ = β(x)φ, then β is real and single-valued, and Lβ = μβ holds in x together with its complex conjugate. So the oper L−μ has real monodromy. The numbers μ with this property index the joint eigenspaces, which have dimension one (Etingof, Frenkel and Kazhdan). For more points, other curves, groups and local fields see the Bridge. The table keeps four points and F = ℂ.

| Principle | Langlands incarnation |
|---|---|
| Structure | Fix four distinct marked points and use the paper’s Hilbert space of square-integrable half-densities on the stable parabolic moduli locus, with its two parity components identified by the modification at one marked point. In [SC12](CLASSIFIERS_10_GEOMETRIC.md#sc12), where the parameters sᵣ at the marked points are nonzero, a unitary K has this role, and Q_y = K H_y there corresponds to Hₓ here |
| Symmetry | Normalized Hecke operators at unmarked points commute |
| Dimension | The Hilbert space can be infinite-dimensional while joint eigenspaces are finite-dimensional |
| Classification | Record joint eigenvalue functions and their multiplicities |
| Realization | A Hecke modification defines an integral operator with the prescribed measure normalization |

**G** Keep the moving modification point separate from the marked set. **T** The modification type is discrete data. **Cn** Compactness and self-adjointness are analytic theorems in this example. **Sch** A sheaf kernel by itself does not specify a Hilbert completion.

**Bridge.** Theorem. In this genus-zero model the commuting compact self-adjoint Hecke operators admit an orthogonal joint eigenspace decomposition. See Proposition 3.11 and Theorem 3.17 of the parabolic study. In general take a split group G and a smooth projective curve over a local field F, which is ℝ, ℂ or a field as in [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04). A half-density on the F-points of a locus in Bun_G is a section of a square root of the bundle of densities, so the product of one with the conjugate of another can be integrated. The very stable locus consists of the bundles without nonzero nilpotent Higgs field. The Hecke operator of a coweight λ at a point x integrates a half-density over the modifications of type λ at x. For simple G and λ ≠ 0 Etingof, Frenkel and Kazhdan conjecture that these operators are compact, normal and commuting on square-integrable half-densities, and for F = ℂ that the opers for the dual group with real monodromy index their joint spectrum.

**Loss.** One operator can have coincident eigenvalues on different joint eigenspaces. Compactness in this example cannot be assumed on arbitrary moduli spaces.

**Check.** For a joint eigenvalue function β choose x with β(x) nonzero, possible by Theorem 3.17. The joint space lies inside a nonzero-eigenvalue eigenspace of the compact Hₓ and is therefore finite-dimensional.

### Sources and related records

[Fargues–Scholze](https://arxiv.org/abs/2102.13459) · [Geometric Langlands I](https://arxiv.org/abs/2405.03599) and [V](https://arxiv.org/abs/2409.09856) · [Analytic Hecke operators](https://arxiv.org/abs/2103.01509) · [Parabolic PGL₂ study](https://arxiv.org/abs/2106.05243).
