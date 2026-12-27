# Q04 · Four through eight

[Coverage](COVERAGE_MATRIX.md) · [Dimension conventions](COVERAGE_MATRIX.md#dimension-conventions) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

The bold heading preserves the source bundle. Each example below names the measurement or explains why it stays unplaced. ZD numbers refer to Q03. MSC2020 tags in the heading collect the row codes in order of first use, primary first. G tests families, T tensor structure, Cn operator models and Sch categorical coefficients.

## FL06

**4 — Lorentzian spacetime, $\mathbb{CP}^2$, K3, abelian and Enriques surfaces, gravitational instantons, Hopf and Kodaira--Thurston manifolds, exotic $\mathbb R^4$ — Hilbert modular surfaces/stacks, $\mathcal A_1\times\mathcal A_1$, moduli of K3 (19 complex dimensions when polarized), NC K3, quantum 4-tori, $\mathbb R^4_\theta$, 4D gauge theory** · Q04-006 · MSC2020 53C50 81T13 14J26 14J28 14K05 53C25 53C26 32J15 53D05 22E25 57R55 57K40 14G35 11F41 14K10 14J10 14F08 58B34 53D55

[T08](FAMILIES_01_15.md#t08) · [T17](FAMILIES_16_30.md#t17) · [T27](FAMILIES_16_30.md#t27) · [T38](FAMILIES_31_45.md#t38)

| Principle | Floor review |
|---|---|
| Structure | Fix a real four-manifold, complex surface or named operator model |
| Symmetry | Surface automorphisms act on deformation spaces |
| Dimension | Separate object, base and parameter dimensions |
| Classification | Choose a polarization type before forming K3 moduli |
| Realization | Smooth complex surfaces double to real four |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Lorentzian spacetime and gauge theory | 53C50 81T13 | ZD02 | A chosen spacetime has real dimension four. The space of gauge fields before quotient is generally infinite-dimensional. |
| ℂP², K3 and Enriques surfaces | 14J26 14J28 | ZD02 | Each smooth complex surface gives real four. |
| Abelian surfaces | 14K05 | ZD02 | Complex dimension two regardless of the dimension of the parameter space. |
| Gravitational instantons | 53C25 53C26 | ZD02 | Complete Riemannian four-manifolds with Ric = Λg in the widest use without matter fields, complete noncompact hyperkähler ones of finite energy in the usual mathematical use. Three uses are compared below. The Eguchi–Hanson metric on the cotangent bundle of the real two-sphere gives 2+2. |
| Hopf and primary Kodaira surfaces | 32J15 | ZD02 | Compact complex surfaces, complex two even without Kähler metrics. A Hopf surface has universal cover ℂ²∖{0}, for instance the quotient by a scalar contraction, see [SX30](SUPPLEMENTAL_08_COMPLEX.md#sx30). A primary Kodaira surface is a principal bundle of elliptic curves over an elliptic curve with nonzero Chern class, see [SX32](SUPPLEMENTAL_08_COMPLEX.md#sx32). |
| Kodaira–Thurston manifold | 53D05 22E25 | ZD02 | The quotient of the real Heisenberg group times ℝ by its integer lattice has dimension 3+1 and b₁ = 3. It has a symplectic form and a primary Kodaira complex structure and no Kähler metric, see [SX31](SUPPLEMENTAL_08_COMPLEX.md#sx31). |
| Exotic ℝ⁴ and the E₈ intersection form example | 57R55 57K40 | ZD02 L01 | An exotic ℝ⁴ is a smooth manifold homeomorphic and not diffeomorphic to ℝ⁴. The closed simply connected topological E₈ manifold has topological manifold dimension four and no smoothing. Its form has rank eight. |
| Hilbert modular surfaces and stacks | 14G35 11F41 | ZD02 ZD08 | Two upper half-planes give real four in analytic charts. [AM19](OBJECTS_18_SHIMURA.md#am19) defines the surfaces and the stacks. |
| 𝒜₁ × 𝒜₁ | 14K10 | ZD08 | Complex dimension 1+1. This product parameterizes ordered pairs of elliptic curves and is smaller than 𝒜₂. |
| Primitively polarized K3 moduli | 14J10 14J28 | ZD08 | Fixed degree over ℂ gives dimension 19 on the moduli stack. |
| Noncommutative K3 category | 14F08 | ZD23 | [NQ17](OBJECTS_19_CATEGORIES.md#nq17) defines noncommutative K3 surfaces and compares four uses of the name. A Serre functor given by shift two supplies no real four-dimensional metric. |
| Quantum four-torus and Moyal ℝ⁴ | 58B34 53D55 | ZD09 | Four with the flat torus triple of [NQ05](OBJECTS_19_DEFORMATIONS.md#nq05) and the localized flat Moyal convention of [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) respectively. In Moyal ℝ⁴ the real coordinates have constant commutators, see [NQ07](OBJECTS_19_DEFORMATIONS.md#nq07). The plane of Connes and Landi, also written ℝ⁴_θ, is a different algebra whose complex coordinates commute up to phases, see [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10). |

**G** Vary the complex structure and polarization separately. **T** The K3 canonical bundle is trivial. **Cn** Specify the triple on a deformed space. **Sch** The Serre shift of a K3 category is two.

A gravitational instanton is a connected oriented four-manifold M with a complete Riemannian metric g that satisfies Ric = Λg for a constant Λ. This is the widest use of the name for solutions without matter fields. The narrower uses add conditions, and in the table each use implies the one above it. Two instantons are the same if an isometry that preserves the orientation identifies them, in (c) an isometry that respects the ordered triple of complex structures.

| Use | Conditions on the complete metric g | Example that satisfies it and not the next |
|---|---|---|
| (a) | Ric = Λg for a constant Λ, and M may be compact | The round S⁴ with Λ > 0 |
| (b) | M is noncompact, Ric = 0, and the integral of ‖Rm‖², the energy, is finite | The Riemannian Schwarzschild metric on ℝ²×S² |
| (c) | (b), and g is hyperkähler as in [N10](OBJECTS_08_HERMITIAN.md#n10) | Taub–NUT on ℝ⁴ and Eguchi–Hanson on the cotangent bundle of S² satisfy all three |

The usual meaning in mathematics is (c), and a text has to say which use it follows. Some authors also exclude flat metrics, leave out the integral in (b), or ask in (c) for curvature that decays faster than r⁻². The phrase self-dual and Ricci-flat is weaker than hyperkähler if M is not simply connected, because it gives the parallel triple only on the universal cover. Instantons of gauge theory are connections and not metrics, see [MD21](OBJECTS_17_GAUGE.md#md21).

The nonflat metrics in (c) have ends of six kinds (Sun and Zhang). The volume of a ball of large radius r grows like a power of r with exponent 4 for ALE, 3 for ALF, 2 for ALG and ALG∗, 4/3 for ALH∗ and 1 for ALH. An ALE end looks like ℝ⁴/Γ for a finite subgroup Γ of SU(2), an ALF end is a circle bundle over the end of ℝ³ or of ℝ³ modulo ±1, and an ALH end is a half line times a flat three-torus. Many examples come from the ansatz of Gibbons and Hawking. Take k ≥ 1 different points p₁, …, p_k in ℝ³, a constant ε ≥ 0 and V = ε + Σ 1/(2‖x−pᵢ‖). On the circle bundle over ℝ³∖{p₁, …, p_k} with connection form dθ+A, where θ has period 2π and dA = ★dV, the metric V‖dx‖² + V⁻¹(dθ+A)² extends over one more point for each pᵢ. For ε = 0 the end is ALE with Γ cyclic of order k, flat ℝ⁴ for k = 1 and Eguchi–Hanson for k = 2. For ε > 0 it is ALF, and k = 1 is the Taub–NUT metric.

The Schwarzschild metric is g = f dτ²+f⁻¹dr²+r²g_S with f = 1−2m/r, r ≥ 2m > 0, the round metric g_S of the unit sphere and τ of period 8πm, the only period for which it is smooth at r = 2m. It is complete and Ricci-flat with ‖Rm‖² = 48m²/r⁶, and the integral of ‖Rm‖² is 64π², which is 32π² times the Euler number 2. The isometry τ ↦ −τ reverses the orientation and exchanges the two halves of the Weyl curvature. For a hyperkähler metric one half vanishes. Then both would vanish and g would be flat, so g does not satisfy (c).

**Placement.** The 19 and 38 measurements have their own placements outside this source row.

**Loss.** Underlying topology can lose a smooth structure.

**Check.** Polarized K3 moduli vary in 19 complex directions, hence 38 real directions in smooth charts. The surface itself stays real four.

## FL07

**5 — Sasakian and contact manifolds, $\mathrm{AdS}_5$ — Higher moduli and character varieties, dimensions specified** · Q04-007 · MSC2020 53D10 53C25 53C50 14M35 14D22 14D23

[T19](FAMILIES_16_30.md#t19) · [T14](FAMILIES_01_15.md#t14) · [T32](FAMILIES_31_45.md#t32)

| Principle | Floor review |
|---|---|
| Structure | Choose a contact structure or a Lorentzian model |
| Symmetry | Contactomorphisms preserve a hyperplane distribution |
| Dimension | The plane rank is four on a contact five-manifold |
| Classification | A classifier needs its own deformation calculation |
| Realization | The standard sphere has a Kähler cone |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Contact and Sasakian S⁵ | 53D10 53C25 | ZD02 | Real five, with contact distribution of rank four. The general definitions stand in [N06](OBJECTS_08_INTEGRABILITY.md#n06) and [N14](OBJECTS_08_HOLONOMY.md#n14). |
| AdS₅ | 53C50 | ZD02 | One regular hyperboloid constraint in signature (2,4), two time and four space directions, gives five. Passing to its universal cover preserves dimension. |
| Character varieties | 14M35 | ZD08 | The GL₁ character variety of a free group on five generators is the algebraic torus (ℂ×)⁵ of complex dimension five. Its conjugation stack has complex dimension four. The general definition stands in [LC12](CLASSIFIERS_06_GEOMETRY.md#lc12). |
| Higher moduli | 14D22 14D23 | ZD08 | Three meanings in use are defined below. None of them has a general dimension, and the stack 𝓜₂,₂ of curves of genus two with two marked points is an example of complex dimension five. |

**G** Test contact volume by the square of dα wedged with α. **T** The contact hyperplanes carry a conformal symplectic pairing. **Cn** Wave operators require the Lorentzian metric. **Sch** A stack can retain scalar stabilizers.

The words higher moduli have at least three meanings in use. First, moduli spaces and stacks of dimension five and above, where a moduli problem is as in [MD01](OBJECTS_17_FUNCTORS.md#md01), a moduli space as in [MD23](OBJECTS_17_FUNCTORS.md#md23) and the dimension as in [ZD08](CLASSIFIERS_03_MODULI.md#zd08). For algebraic moduli over ℂ this is the complex dimension, for instance five for 𝓜₂,₂ and six for 𝒜₃, and smooth analytic charts have twice as many real coordinates. The moduli space of SU(2) instantons of charge one on the round S⁴ in [MD21](OBJECTS_17_GAUGE.md#md21) has real dimension five.

Second, moduli of varieties of higher dimension. Fix n ≥ 2 and a polynomial P. The objects over a base S are smooth proper morphisms X → S with geometrically connected fibers of dimension n, together with a polarization, which is a section of the relative Picard sheaf of X over S that is étale locally on S the class of a relatively ample line bundle with Hilbert polynomial P. The arrows are isomorphisms over S that respect the polarizations. Conditions on the fibers give polarized K3 surfaces ([MD10](OBJECTS_17_POLARIZED.md#md10)), hyperkähler fourfolds ([MD16](OBJECTS_17_POLARIZED.md#md16)) and sextic fourfolds ([MD17](OBJECTS_17_POLARIZED.md#md17)). For abelian varieties of dimension g ≥ 2 one adds a zero section and replaces the polarization by the homomorphism to the dual abelian variety that it defines, as in [MD09](OBJECTS_17_CURVES.md#md09).

Third, moduli problems with higher symmetries. They assign to a ring an ∞-groupoid in place of a groupoid and satisfy descent for étale covers, as in [PR11](CLASSIFIERS_05_DESCENT.md#pr11), so automorphisms have automorphisms of their own. The object K(𝔾ₘ,2) of [ST13](OBJECTS_15_GERBES.md#st13), which classifies gerbes banded by 𝔾ₘ, is an example.

The meanings are independent. 𝓜₂,₂ is higher only in the first sense, 𝒜₂ with complex dimension three only in the second, and K(𝔾ₘ,2) only in the third. Polarized K3 surfaces with dimension 19 satisfy the first and the second. In each sense two moduli problems are the same if there is an equivalence between them that is natural in the base.

**Placement.** Use five for the specified bases. Keep the algebraic example on its complex axis.

**Loss.** Dimension alone misses signature.

**Check.** The cone over the standard S⁵ is punctured ℂ³, of real dimension six.

## FL08

**6 — Quintic Calabi--Yau threefold, nearly Kähler, twistor spaces of 4-manifolds, flag $\mathrm{SL}_3/B$ over $\mathbb C$ — $\mathcal M_2$, $\mathcal A_2$, Siegel modular threefolds (complex 3); NC 3-folds, quantum Calabi--Yau/Landau--Ginzburg categories** · Q04-008 · MSC2020 14J32 14J70 53C15 53C28 14M15 14H10 14K10 14G35 14A22 14F08

[T17](FAMILIES_16_30.md#t17) · [T22](FAMILIES_16_30.md#t22) · [T23](FAMILIES_16_30.md#t23) · [T32](FAMILIES_31_45.md#t32)

| Principle | Floor review |
|---|---|
| Structure | Choose a complex threefold, a real six-manifold or a classifier |
| Symmetry | The flag stabilizer is a Borel subgroup |
| Dimension | Real six and complex three are related on smooth complex charts |
| Classification | Rigidity refers to deformations |
| Realization | Use the object or the classifier specified in the example |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Quintic and rigid Calabi–Yau threefolds | 14J32 14J70 | ZD02 | A smooth quintic in ℙ⁴ has dimension 4−1 over ℂ, see [SX34](SUPPLEMENTAL_08_COMPLEX.md#sx34). A rigid Calabi–Yau threefold has H¹ of the tangent sheaf zero, hence only trivial small deformations, and still real dimension six, see [SX33](SUPPLEMENTAL_08_COMPLEX.md#sx33). |
| Nearly Kähler S⁶ | 53C15 | ZD02 | Real six. The standard almost complex structure is nonintegrable. |
| Twistor space of an oriented Riemannian four-manifold | 53C28 | ZD02 | The sphere bundle adds two real directions. Its standard almost complex structure is integrable exactly when one half of the Weyl curvature vanishes, W₊ or W₋ according to the orientation that the complex structures induce, see [J07](OBJECTS_07_BOUNDARIES.md#j07). |
| SL₃(ℂ)/B | 14M15 | ZD02 | A line in ℂ³ varies in two complex dimensions and the plane containing it in one. |
| 𝓜₂, 𝒜₂ and genus-two Siegel modular varieties | 14H10 14K10 14G35 | ZD08 ZD02 | 3g−3 and g(g+1)/2 both give three at g=2. Smooth analytic charts have real dimension six. |
| Noncommutative threefolds, quantum Calabi–Yau and Landau–Ginzburg categories | 14A22 14F08 | ZD23 | Specify the algebra and invariant. Three uses of the words noncommutative threefold are defined below. [NQ31](OBJECTS_19_CATEGORIES.md#nq31) defines Calabi–Yau categories and [NQ32](OBJECTS_19_CATEGORIES.md#nq32) Landau–Ginzburg categories. Neither a Calabi–Yau shift nor two-periodicity determines spectral dimension six. |

**G** Check smoothness before using complex charts. **T** A volume form may reduce the structure group. **Cn** A spectral claim requires a chosen operator. **Sch** Periodicity of a category is a grading.

The words noncommutative threefold have at least three uses. First, a noncommutative projective scheme in the sense of Artin and Zhang: the category of finitely generated graded right modules over a noetherian connected graded algebra A of Gelfand–Kirillov dimension four, modulo the finite-dimensional ones, with the image of A and the shift of the grading. A noetherian Artin–Schelter regular algebra A of global dimension four with the Hilbert series (1−t)⁻⁴ gives a quantum ℙ³, and polynomials in four variables give the coherent sheaves on ℙ³.

Second, a smooth proper dg category over ℂ whose Serre functor is the shift [3], also called a noncommutative Calabi–Yau threefold. For a smooth projective threefold X the category Perf(X) has the Serre functor E ↦ E⊗K_X[3], so it is an example exactly when K_X is trivial. The part of Perf(X) that is orthogonal to 𝒪, 𝒪(1), …, 𝒪(5) for a smooth cubic sevenfold X is an example too (Kuznetsov), and it is Perf(Y) for no smooth projective threefold Y.

Third, a spectral triple of dimension six, the real dimension of a complex threefold, for instance an isospectral deformation of a closed spin six-manifold with an isometric torus action as in [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10). [NQ28](OBJECTS_19_DEFORMATIONS.md#nq28) lists the conditions under which a spectral triple is a noncommutative manifold of a given dimension.

The uses differ. ℙ³ belongs to the first one, and Perf(ℙ³) has the Serre functor E ↦ E(−4)[3], so ℙ³ does not belong to the second. The first two have neither a metric nor a Dirac operator. Two objects are the same if there is an equivalence of categories that respects the image of A and the shift in the first use, a Morita equivalence of dg categories in the second, and a unitary equivalence of spectral triples in the third.

**Placement.** Six applies to the underlying real charts. Categorical examples require separate evidence.

**Loss.** Forgetting the parameter problem confuses rigidity with dimension zero.

**Check.** The smooth quintic has 126 quintic coefficients before projectivizing. Subtract one scale and 24 projective coordinate directions for 101 moduli at a generic quintic. Its own complex dimension is three.

## FL09

**7 — $G_2$ manifolds, exotic 7-spheres, Berger space $\mathrm{SO}(5)/\mathrm{SO}(3)$ (appropriate embedding) — $[M^7/G]$ (stack dimension depends on $G$), quantum $G_2$ spaces, octonionic geometry** · Q04-009 · MSC2020 53C29 53C10 57R60 55R25 22F30 22E15 58H05 58B34 46L67

[T22](FAMILIES_16_30.md#t22) · [T23](FAMILIES_16_30.md#t23) · [T32](FAMILIES_31_45.md#t32) · [T37](FAMILIES_31_45.md#t37)

| Principle | Floor review |
|---|---|
| Structure | Use seven-dimensional bases with extra structure |
| Symmetry | The compact G₂ stabilizes a positive three-form |
| Dimension | Its Lie dimension is fourteen |
| Classification | An exotic sphere needs a smooth classification |
| Realization | A group quotient needs the embedding of its stabilizer |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| G₂ manifolds and imaginary octonions | 53C29 53C10 | ZD02 | The imaginary subspace has real dimension seven within the eight-dimensional octonions. Torsion-free is extra. |
| Exotic 7-spheres | 57R60 55R25 | ZD02 | Smooth manifolds homeomorphic and not diffeomorphic to S⁷, 27 with orientation and 14 without, see [SX35](SUPPLEMENTAL_08_COMPLEX.md#sx35). Milnor found the first ones among the S³ bundles over S⁴, of total dimension 4+3. These bundles give 10 of the 14. |
| Octonionic geometry | 53C10 53C29 | ZD02 | On this floor the geometry of seven-manifolds M with an octonionic product on ℝ ⊕ TM, defined below. Such a product is the same as a positive three-form. |
| Berger space | 22F30 22E15 | ZD02 | SO(5)/SO(3) with the irreducible embedding on trace-free real symmetric 3-by-3 matrices. |
| Differentiable quotient stack of M⁷ by G | 58H05 | Smooth stack | For a Lie group action use atlas dimension minus relative dimension, 7−dim G. A finite group preserves seven. |
| Quantum G₂ models | 58B34 46L67 | ZD09 | Seven for the chosen isospectral torus model in NQ16. The compact quantum group in NQ24 needs its own operator. Three uses of the name quantum G₂ space are defined below. |

**G** Test the three-form before a holonomy claim. **T** The imaginary octonions carry a cross product. **Cn** A torus deformation can preserve the Dirac spectrum. **Sch** Stack quotients retain isotropy.

Octonionic geometry studies manifolds whose tangent spaces are modeled on the octonions 𝕆 of [SX19](SUPPLEMENTAL_08_TOPOLOGY.md#sx19). The usual linear models are the imaginary octonions with the group G₂ = Aut(𝕆) in dimension seven, 𝕆 with the group Spin(7), which the left multiplications by imaginary units generate, in dimension eight, and 𝕆² with the group Spin(9), which consists of the rotations that permute the octonionic lines, in dimension sixteen. The split octonions give corresponding models with indefinite metrics. An object is a smooth manifold with a smooth identification of its tangent spaces with the model up to its group, which is a reduction of the frame bundle to this group. Maps are local diffeomorphisms that respect these identifications, and two structures on M are the same if a diffeomorphism of M carries one to the other. That the structure is parallel for its metric is an extra condition.

In dimension seven the structure is a smooth family of products on the fibers ℝ ⊕ TₓM such that each fiber is isomorphic to 𝕆 with real part ℝ and imaginary part TₓM. For tangent vectors v·w = −⟨v,w⟩+v×w, and φ(u,v,w) = ⟨u×v,w⟩ is a positive three-form. It determines the product, because the stabilizer of the model form in GL₇(ℝ) is G₂. So these are the structures of [N16](OBJECTS_08_HOLONOMY.md#n16), and M has one exactly when it is orientable and spin. Dimension eight is [N27](OBJECTS_08_HOLONOMY.md#n27), and the Cayley plane of [FL16](CLASSIFIERS_04_EXCEPTIONAL.md#fl16) is the main example in dimension sixteen.

The name quantum G₂ space has at least three uses. First, a deformation of a seven-manifold with a G₂ structure along a torus of symmetries of this structure, as in [NQ16](OBJECTS_19_DEFORMATIONS.md#nq16). Second, the compact quantum group of type G₂ in [NQ24](OBJECTS_19_QUANTUM.md#nq24), whose classical dimension is fourteen. Third, a quantum homogeneous space of this quantum group as in [NQ23](OBJECTS_19_QUANTUM.md#nq23): a unital C∗-algebra with a coaction of the quantum group that is ergodic, which means that only the scalars are invariant. Two of these are the same if an isomorphism of the algebras respects the coactions. For the classical group G₂ and commutative algebras these are the quotients G₂/K by closed subgroups K, for instance S⁶ = G₂/SU(3). Only the first use gives dimension seven, because G₂ has no closed subgroup of dimension seven.

**Placement.** Keep the seven-dimensional representation and the fourteen-dimensional group distinct.

**Loss.** A seven-dimensional representation need not describe the group itself.

**Check.** The Berger space has dimension 10−3=7. The irreducible five-dimensional action of SO(3) selects the embedding.

## FL10

**8 — $\mathrm{Spin}(7)$, hyperkähler fourfolds, Calabi--Yau fourfolds, $\mathrm{SU}(3)$ real Lie group — Moduli stacks of fourfolds, higher Shimura stacks, NC 8-manifolds, Connes--Landi quantum spheres** · Q04-010 · MSC2020 53C29 53C26 14J32 22E15 14D23 14G35 58B34

[T22](FAMILIES_16_30.md#t22) · [T23](FAMILIES_16_30.md#t23) · [T38](FAMILIES_31_45.md#t38)

| Principle | Floor review |
|---|---|
| Structure | Use real eight-manifolds or smooth complex fourfolds |
| Symmetry | Spin(7) acts in its real spin representation |
| Dimension | Its group has dimension 21 |
| Classification | A moduli stack of fourfolds needs its own tangent calculation |
| Realization | An analytic chart of complex dimension four gives eight real coordinates |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Spin(7) manifolds | 53C29 | ZD02 | Real eight for an admissible Cayley form, see [N27](OBJECTS_08_HOLONOMY.md#n27). |
| Hyperkähler and Calabi–Yau fourfolds | 53C26 14J32 | ZD02 | Complex four, real eight. The dimension of a family is separate. |
| SU(3) | 22E15 | ZD02 | Real eight as a compact Lie group. |
| Fourfold moduli and Shimura stacks | 14D23 14G35 | ZD08 | No universal eight. For instance 𝒜₄ has complex dimension ten. A product of four modular curves has complex dimension four. [MD17](OBJECTS_17_POLARIZED.md#md17) defines the moduli stacks of fourfolds and [MD11](OBJECTS_17_POLARIZED.md#md11) the Shimura stacks at every level. |
| Noncommutative eight-manifolds and Connes–Landi spheres | 58B34 | ZD09 | Eight for an isospectral torus deformation of round S⁸ as in [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) with inherited spin Dirac spectrum. [NQ28](OBJECTS_19_DEFORMATIONS.md#nq28) states the conditions for a noncommutative manifold of dimension eight. |

**G** Test the dimension of the actual quotient. **T** Parallel tensors can be forgotten along SG13. **Cn** Isospectral deformations preserve eigenvalue counts. **Sch** A noncommutative category needs a dimension convention.

**Placement.** Keep the homogeneous space, group and moduli parameters separate.

**Loss.** A common dimension does not identify structure groups.

**Check.** The group SU(3) has Lie dimension 3²−1=8. The standard complex representation has dimension three.

**Sources.** Gravitational instantons: Hawking, *Gravitational instantons* (1977), Gibbons and Hawking, *Classification of gravitational instanton symmetries* (1979), Biquard, Gauduchon and LeBrun, [Gravitational Instantons, Weyl Curvature, and Conformally Kaehler Geometry](https://arxiv.org/abs/2310.14387), Sun and Zhang, [Collapsing geometry of hyperkähler 4-manifolds and applications](https://arxiv.org/abs/2108.12991), Chen and Viaclovsky, [Gravitational instantons with quadratic volume growth](https://arxiv.org/abs/2110.06498), Kronheimer, *The construction of ALE spaces as hyper-Kähler quotients* (1989), and Hein, *Gravitational instantons from rational elliptic surfaces* (2012). Higher moduli: Viehweg, *Quasi-projective Moduli for Polarized Manifolds* (1995), and Toën and Vezzosi, [Homotopical algebraic geometry II](https://arxiv.org/abs/math/0404373). Noncommutative threefolds: Artin and Zhang, *Noncommutative projective schemes* (1994), and Kuznetsov, [Calabi–Yau and fractional Calabi–Yau categories](https://arxiv.org/abs/1509.07657). Octonionic geometry: Salamon and Walpuski, [Notes on the octonions](https://arxiv.org/abs/1005.2820), Leung, [Riemannian geometry over different normed division algebras](https://arxiv.org/abs/math/0303153), Parton and Piccinni, [The Role of Spin(9) in Octonionic Geometry](https://arxiv.org/abs/1810.06288), and Gluck, Warner and Ziller, *The geometry of the Hopf fibrations* (1986). Quantum homogeneous spaces: Podleś, *Symmetries of quantum spaces* (1995). Other rows: Milnor, *On manifolds homeomorphic to the 7-sphere*, Freedman, *The topology of four-dimensional manifolds*, Donaldson, *An application of gauge theory to four-dimensional topology*, [K3 moduli](https://arxiv.org/abs/math/0607339), [Berger space](https://arxiv.org/abs/2003.13169), [Connes and Landi](https://arxiv.org/abs/math/0011194). Compare [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) and [NQ16](OBJECTS_19_DEFORMATIONS.md#nq16).
