# T16–T30 · Structures, symmetries and arithmetic bases

[Matrix](COVERAGE_MATRIX.md) · [Review rules](ONTOLOGY.md) · [Manuscript, master families](SpaceIsThePlace.tex) · Draft, 2026-12-19

Each T-ID indexes an overlapping family. Where a line named Range stands above a table, it defines the wider class for which the family stands, and the table works one model of it. The chosen model fixes the scope of the primary MSC2020 code and any secondary codes. A model can use only the invertible maps. The dimension refers to that model. A comparison is limited to its stated hypotheses. For the language notes, G uses test objects, T uses tensor reconstruction, Cn uses observables and Sch uses categorical coefficients. “Open” means unassessed here. Examples are local to their family, with no automatic approval or propagation of codes to other records.

## T16

**Conformal geometry** · MSC2020 53C18

**Range.** In general the metrics exp(2f)g with smooth real f form one class, where g is nondegenerate of any signature (p,q). [J04](OBJECTS_07_CONFORMAL.md#j04) states maps and isomorphisms for all signatures. The boundary of anti-de Sitter space carries a Lorentzian class, see [J08](OBJECTS_07_BOUNDARIES.md#j08), which also describes the weaker data on null infinity, where the form is degenerate, and on boundaries of hyperbolic spaces. [J05](OBJECTS_07_CONFORMAL.md#j05) adds a compatible connection, [J07](OBJECTS_07_BOUNDARIES.md#j07) constructs twistor spaces, and [N03](OBJECTS_08_INTEGRABILITY.md#n03) treats oriented surfaces through complex charts. Angles need a definite metric. For p, q ≥ 1 the class has null vectors, and they determine it up to sign. The rows Symmetry, Dimension and Classification hold in every signature. The conformal group can have infinite dimension: on ℝ² with the metric du dv the map (u,v) ↦ (a(u),b(v)) is conformal for any two increasing diffeomorphisms a and b of ℝ. The table keeps definite metrics.

| Principle | Working scope |
|---|---|
| Structure | Smooth positive-definite conformal classes with conformal diffeomorphisms |
| Symmetry | Conformal group of the chosen class |
| Dimension | Real n≥2 |
| Classification | Metrics differing by a smooth positive factor represent one class on a fixed base |
| Realization | The class of a metric from T13 forgets length scale but keeps angles |

**G** Tangent planes test angles. **T** Conformal frames admit weighted representations. **Cn** A metric representative fixes a volume density. **Sch** Coefficient comparison open.

## T17

**Complex geometry** · MSC2020 32Q99 32C15

| Principle | Working scope |
|---|---|
| Structure | Complex manifolds and holomorphic maps |
| Symmetry | Biholomorphisms |
| Dimension | Complex n, underlying real 2n |
| Classification | Biholomorphism respects holomorphic charts in both directions |
| Realization | Forgetting complex charts gives T08. E02 is an example |

**G** Holomorphic polydisc probes. **T** Holomorphic frames yield tensor bundles. **Cn** Global holomorphic functions are constant on connected compact examples. **Sch** Structure sheaf records local holomorphic functions.

## T18

**Symplectic geometry** · MSC2020 53D05

| Principle | Working scope |
|---|---|
| Structure | Manifolds with closed nondegenerate two-form and symplectomorphisms |
| Symmetry | Symplectic diffeomorphism group |
| Dimension | Real 2n by nondegeneracy |
| Classification | Darboux coordinates give a local normal form, global equivalence requires matching the form |
| Realization | Inverse bivector gives a nondegenerate T20 structure with consistent sign convention |

**G** Surface pullbacks test the form. **T** Symplectic frames give associated bundles. **Cn** Quantization requires further choices. **Sch** Sheaf quantization comparison open.

## T19

**Contact geometry** · MSC2020 53D10

**Range.** In general a contact structure on a manifold M of dimension 2n+1 is a smooth field ξ of hyperplanes in the tangent spaces that is locally ker α for a one-form α with α∧(dα)ⁿ nowhere zero. Maps are the diffeomorphisms that carry ξ to ξ′. A coorientation is an orientation of the line bundle TM/ξ. It exists exactly if ξ=ker α for a global form α, as in [N06](OBJECTS_08_INTEGRABILITY.md#n06). The rows Symmetry, Classification and Realization need it. The unoriented line elements of the plane form ℝ² × ℝP¹ with ξ the kernel of cos θ dx+sin θ dy. The form changes sign under θ ↦ θ+π, and ξ has no coorientation. In general the orientations of the lines of TM/ξ form a double cover of M whose contact structure is cooriented. For the symplectization take the nonzero covectors that vanish on ξ, a symplectic submanifold of T*M. [N14](OBJECTS_08_HOLONOMY.md#n14) treats contact forms with a metric, [N19](OBJECTS_08_POISSON.md#n19) brackets of functions. Fields of lower rank whose brackets span TM stand in [G14](OBJECTS_05_TENSORS.md#g14). The table keeps cooriented structures.

| Principle | Working scope |
|---|---|
| Structure | Cooriented hyperplane fields locally ker α with α∧(dα)ⁿ nowhere zero, coorientation-preserving contactomorphisms |
| Symmetry | Pullback changes a defining form by a positive factor |
| Dimension | Real 2n+1, distribution rank 2n |
| Classification | Same cooriented field iff global defining forms differ by a smooth positive factor |
| Realization | A chosen α yields symplectization with form d(eᵗα) on ℝ×M |

**G** Curves test tangency. **T** No fiber functor selected. **Cn** Reeb dynamics depend on α. **Sch** Microlocal coefficients open.

## T20

**Poisson geometry** · MSC2020 53D17

| Principle | Working scope |
|---|---|
| Structure | Manifolds with Lie bracket on smooth functions satisfying Leibniz, maps preserving brackets by pullback |
| Symmetry | Poisson diffeomorphisms |
| Dimension | Leaf dimension equals even bivector rank at a point, possibly varying |
| Classification | Poisson isomorphism preserves the entire bracket |
| Realization | Symplectic leaves give T18. Zero bracket gives point leaves |

**G** Pairs of functions test the bracket. **T** No tensor category fixed. **Cn** A formal star product exists for every bracket. A quantization by operators requires extra structure. **Sch** Brackets restrict to open sets.

## T21

**Generalized and exceptional geometry** · MSC2020 53D18 53C15

**Range.** In general the objects are vector bundles with a map to TM, an invariant tensor and a bracket on sections, and structures on such bundles. Each kind has its own maps. [N23](OBJECTS_08_GENERALIZED.md#n23) defines Courant algebroids. The exact ones extend TM by T*M and are classified by H³(M,ℝ). [N18](OBJECTS_08_POISSON.md#n18) defines Dirac structures, [N24](OBJECTS_08_GENERALIZED.md#n24) generalized complex and [N28](OBJECTS_08_GENERALIZED.md#n28) generalized Kähler structures. In all three the bracket may contain a closed three-form H. The bundles of exceptional generalized geometry are glued from TM and bundles of tensors and have rank 6, 10, 16, 27 or 56. [N30](OBJECTS_08_GENERALIZED.md#n30) defines them, [N25](OBJECTS_08_GENERALIZED.md#n25) a case of rank 56. For any H a complex structure, acting diagonally, is generalized complex exactly if H has no part of type (0,3), and a symplectic form, after a shift by a two-form, exactly if H is exact. On ℝ⁴/ℤ⁴ with H=dx∧dy∧dz every complex structure is and no symplectic form is. The table keeps generalized complex structures with H=0.

| Principle | Working scope |
|---|---|
| Structure | Untwisted generalized complex structures on TM ⊕ T*M with orthogonal square root of −1 and involutive +i eigenbundle |
| Symmetry | Diffeomorphisms and closed two-form transforms acting on structures |
| Dimension | Real base 2n, real bundle rank 4n |
| Classification | Compare up to these transformations. Exceptional extensions need a separate bundle and group |
| Realization | Complex and symplectic structures give two examples, see Gualtieri, Generalized Complex Geometry |

**G** Test involutivity on local sections. **T** Spinor description uses additional representation data. **Cn** Operator reconstruction open. **Sch** Local eigenbundles glue by descent.

## T22

**Special holonomy geometry** · MSC2020 53C29 53C10

| Principle | Working scope |
|---|---|
| Structure | Riemannian manifolds with parallel defining tensors and tensor-preserving isometries |
| Symmetry | Holonomy lies in the stabilizer, equality needs proof |
| Dimension | G₂ case 7, Spin(7) case 8, see H01–H04 |
| Classification | Classify the chosen reduction and connection up to compatible isometry |
| Realization | Forgetting the parallel form yields T13. Flat tori have trivial holonomy |

**G** Parallel transport around loops tests holonomy. **T** Invariant tensors constrain the holonomy representation. **Cn** Dirac data need spin choices, which a G₂ or Spin(7) reduction fixes. **Sch** Coefficient comparison open.

## T23

**Lie and homogeneous geometry** · MSC2020 22F30 22E15

**Range.** In general the family contains groups, linear representations and actions. [W01](OBJECTS_11_GROUPS.md#w01) defines Lie groups with smooth homomorphisms, [Y06](OBJECTS_10_GROUPS.md#y06) algebraic groups over a field, [W02](OBJECTS_11_GROUPS.md#w02) the reductive ones with root data in [W16](OBJECTS_11_ROOTS.md#w16), [W11](OBJECTS_11_DUALITY.md#w11) representations with intertwiners. A smooth, continuous or algebraic action may have any number of orbits ([ST03](OBJECTS_15_GROUPOIDS.md#st03)). [G17](OBJECTS_05_HOMOGENEOUS.md#g17) treats symmetric spaces, [W06](OBJECTS_11_FLAGS.md#w06) flag varieties. The rows are about one transitive action, as in [G18](OBJECTS_05_HOMOGENEOUS.md#g18). For any smooth action G/Gₓ maps injectively onto the orbit of x, and the orbit can have fewer open sets than G/Gₓ. One example is ℝ acting on ℝ²/ℤ² along lines of slope √2. An algebraic action over a field k can be transitive over an algebraic closure and have no point over k. Then it is no G/H, as the curve x²+y²=−1 over ℝ with the rotations x²+y²=1 shows. The table keeps G/H for a Lie group G.

| Principle | Working scope |
|---|---|
| Structure | For fixed Lie group G use spaces G/H for closed Lie subgroups and smooth equivariant maps |
| Symmetry | G acts by translation, equivariant automorphisms given by normalizer modulo H |
| Dimension | Real dim G−dim H |
| Classification | Equivariant isomorphism iff stabilizers are conjugate |
| Realization | Orbit map identifies the quotient with its transitive model |

**G** A map out of G/H corresponds to an H-fixed point. **T** An H-representation gives an associated homogeneous bundle. **Cn** Functions on G/H carry the translation action. **Sch** Equivariant descent uses the action groupoid.

## T24

**Convex and integral geometry** · MSC2020 52A20 53C65

**Range.** In general convex geometry treats convex sets in real vector spaces of any dimension with affine maps ([J09](OBJECTS_07_CONVEX.md#j09)) and sets with an abstract operation of mixing ([J16](OBJECTS_07_CONVEX.md#j16)). A function is convex if the set above its graph is convex, as for the energy in [PH04](CLASSIFIERS_08_CLASSICAL.md#ph04). Valuations ([J10](OBJECTS_07_CONVEX.md#j10)) are the functionals V with V(K∪L)+V(K∩L)=V(K)+V(L) whenever K∪L is convex. An integral transform sends a function f on X to ξ ↦ ∫k(x,ξ)f(x)dx for a kernel k, such as exp(−ix·ξ) for the Fourier transform. In integral geometry ξ is a line, a plane or another subset over which one integrates. [J15](OBJECTS_07_CONVEX.md#j15) states the Crofton and kinematic formulas and the Radon transform, [J11](OBJECTS_07_CONVEX.md#j11) the planar case. The Classification row needs closed sets, since an open disc and its closure have the same support function. A square and some ellipse have equal area and perimeter, while the Radon transform determines an integrable function on ℝⁿ for n ≥ 2. The table keeps compact bodies.

| Principle | Working scope |
|---|---|
| Structure | Nonempty compact convex bodies in ℝⁿ with Euclidean congruences |
| Symmetry | Stabilizers inside the Euclidean group |
| Dimension | Affine hull dimension, n for bodies with interior |
| Classification | Support functions determine embedded compact convex sets by intersection of supporting half-spaces |
| Realization | Projection volumes and integral valuations extract coarser data |

**G** Linear functionals test support. **T** No fiber functor selected. **Cn** Support functions are scalar observables. **Sch** Sheaf comparison open.

## T25

**Stratified and singular geometry** · MSC2020 58A35 32S60

**Range.** In general the spaces have a locally finite partition into manifolds, the strata, or singular points in another sense, and each kind has its own maps. [V01](OBJECTS_09_STRATA.md#v01) takes subsets of a manifold with the conditions of Whitney, [V02](OBJECTS_09_STRATA.md#v02) topological pseudomanifolds, [V03](OBJECTS_09_STRATA.md#v03) charts ℝᵏ × C(L) without an embedding, [V05](OBJECTS_09_SINGULARITIES.md#v05) sheaves of smooth functions. [V07](OBJECTS_09_STRATA.md#v07) treats metrics with conical points, [V06](OBJECTS_09_QUOTIENTS.md#v06) and [L13](OBJECTS_04_FOLIATIONS.md#l13) local quotients by finite groups. [V04](OBJECTS_09_SINGULARITIES.md#v04) treats varieties over any field, where a point is singular if its local ring is not regular. The partition belongs to the data, since a point of ℝ² may be declared a stratum. Ambient maps as in the Structure row need an embedding. The topology can hide a singular point: t ↦ (t²,t³) is a homeomorphism from ℂ onto the complex curve y²=x³, which is singular at the origin. The table keeps Whitney stratified subsets.

| Principle | Working scope |
|---|---|
| Structure | Whitney stratified subsets of smooth manifolds with stratum-preserving ambient diffeomorphisms |
| Symmetry | Automorphisms preserve frontier incidence |
| Dimension | Record each real stratum dimension, e.g. crossing axes have 1 and 0 |
| Classification | Frontier poset alone misses link topology |
| Realization | Send strata to their frontier order in T02 |

**G** Local transverse slices probe links. **T** Local systems on strata see monodromy. **Cn** Operator model open. **Sch** Constructible sheaves encode gluing across strata.

## T26

**Algebraic geometry** · MSC2020 14A15

**Range.** In general the objects are built from zero sets of polynomials with their rings of functions. Varieties over a field stand in [Y01](OBJECTS_10_VARIETIES.md#y01). Algebraic spaces ([Y12](OBJECTS_10_LIMITS.md#y12)) are quotients of schemes by étale equivalence relations, and algebraic stacks ([ST05](OBJECTS_15_ALGEBRAIC.md#st05)) keep automorphisms of points. Formal schemes ([Y13](OBJECTS_10_LIMITS.md#y13)) have sheaves of topological rings. Ind-schemes ([Y14](OBJECTS_10_LIMITS.md#y14)) are filtered colimits of schemes along closed immersions, pro-schemes ([Y15](OBJECTS_10_LIMITS.md#y15)) cofiltered systems. [DC01](OBJECTS_16_DERIVED.md#dc01) takes simplicial rings and [DG09](OBJECTS_14_ABSOLUTE.md#dg09) monoids in place of rings. The functor on S-schemes still determines an algebraic space, a formal scheme and an ind-scheme. It does not determine a derived scheme: over a field k the origin of the line and its derived intersection with itself have the same points in every k-algebra. Spf ℤ_p has one point, while ℤ_p has Krull dimension one. The table keeps schemes over S.

| Principle | Working scope |
|---|---|
| Structure | Schemes over a fixed base S with S-morphisms |
| Symmetry | S-automorphisms |
| Dimension | Krull dimension and fiber dimensions recorded separately |
| Classification | Functor on test S-schemes determines the scheme by Yoneda |
| Realization | On affines ring maps reverse direction. Underlying topology loses nilpotents |

**G** Dual numbers detect tangent directions. **T** Tensor reconstruction needs hypotheses on sheaves and functors. **Cn** Complex points require a base map. **Sch** Quasi-coherent complexes supply coefficients.

## T27

**Arithmetic geometry** · MSC2020 14G40 14G25

**Range.** In general the base is a number field, a function field in one variable over a finite field, a completion of these such as [U13](OBJECTS_12_FIELDS.md#u13), a finite field, or a Dedekind scheme ([Y11](OBJECTS_10_LIMITS.md#y11)) with such a field at its generic point. Objects are schemes over it ([Y09](OBJECTS_10_SCHEMES.md#y09), [U03](OBJECTS_12_MODELS.md#u03)), stacks ([AM03](OBJECTS_18_MODULAR.md#am03), [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01)) and quotients of adelic groups ([U21](OBJECTS_12_QUOTIENTS.md#u21)). [U05](OBJECTS_12_MODELS.md#u05) adds metrics at the Archimedean places, which function fields lack. A realization is a functor to another geometry or to a coefficient category ([Z13](OBJECTS_13_CLASSICAL.md#z13)). Examples are étale cohomology with its Galois action and the complex points for an embedding of a number field in ℂ, which by Serre depend on it even up to homeomorphism. Reduction modulo p needs an integral model ([U04](OBJECTS_12_MODELS.md#u04)). Spec ℤ and Spec ℤ[1/p] are models of Spec ℚ, and only the first has a point over p. The table keeps schemes over ℤ.

| Principle | Working scope |
|---|---|
| Structure | Finite type schemes over Spec ℤ with base-preserving maps. Integral models of ℚ-schemes are taken flat |
| Symmetry | Automorphisms over ℤ |
| Dimension | For E03 total Krull 2, generic fiber 1 |
| Classification | Compare integral models over the base, retaining special fibers |
| Realization | Base change to ℚ forgets the fibers over all primes, good or bad. Reduction modulo p gives a different functor |

**G** ℤp-points test integral lifting. **T** Galois actions on cohomology give representation data. **Cn** Adelic observables need a specified construction. **Sch** Étale coefficients distinguish generic and special fibers.

## T28

**Analytic geometry** · MSC2020 32C15 32A10

**Range.** In general K is a field complete for an absolute value, and a space over K is glued from zero sets of power series that converge over K, with their functions. For K=ℂ this is [Z13](OBJECTS_13_CLASSICAL.md#z13), and [Z02](OBJECTS_13_CLASSICAL.md#z02) defines Stein spaces. [Z01](OBJECTS_13_CLASSICAL.md#z01) treats K=ℝ. For non-Archimedean K there are rigid spaces ([Z04](OBJECTS_13_AFFINOIDS.md#z04)), Berkovich spaces ([Z03](OBJECTS_13_AFFINOIDS.md#z03)) and adic spaces ([Z05](OBJECTS_13_AFFINOIDS.md#z05)). They restrict coverings or add points, since in the topology of K the function that is 0 for |x|<1 and 1 for |x|=1 is locally a power series. [Z21](OBJECTS_13_AFFINOIDS.md#z21) defines a spectrum for every commutative Banach ring. An analytic ring is a condensed ring with a chosen class of complete modules ([DC10](OBJECTS_16_ANALYTIC.md#dc10)), and [DC20](OBJECTS_16_ANALYTIC.md#dc20) glues analytic stacks. The rows Dimension and Realization are about ℂ. Over ℝ the equation x²+y²=0 gives one point whose ring has dimension one, and x²+y²=−1 gives none. The table keeps complex spaces.

| Principle | Working scope |
|---|---|
| Structure | Hausdorff complex analytic spaces locally cut out by holomorphic ideals, with analytic morphisms |
| Symmetry | Analytic automorphisms |
| Dimension | Local complex dimension given by the local analytic ring |
| Classification | Isomorphism uses the structure sheaf including nilpotents |
| Realization | Complex analytification of separated finite type ℂ-schemes maps T26 here. Analytic rings in T35 need separate data |

**G** Analytic test spaces can carry nilpotents. **T** Tensor reconstruction open. **Cn** Global functions can fail to distinguish points. **Sch** Analytic sheaves glue on open covers.

## T29

**Non-Archimedean geometry** · MSC2020 14G22 12J25

**Range.** A valuation on a field K is a map v from K× to an ordered abelian group with v(xy)=v(x)+v(y) and v(x+y) ≥ min(v(x),v(y)) for x+y ≠ 0. For values in ℝ the absolute value |x|=exp(−v(x)) satisfies |x+y| ≤ max(|x|,|y|), for example on [U13](OBJECTS_12_FIELDS.md#u13). The family contains rigid ([Z04](OBJECTS_13_AFFINOIDS.md#z04)), Berkovich ([Z03](OBJECTS_13_AFFINOIDS.md#z03)), adic ([Z05](OBJECTS_13_AFFINOIDS.md#z05)) and perfectoid spaces ([Z06](OBJECTS_13_PERFECTOID.md#z06)), and the diamonds ([Z07](OBJECTS_13_DESCENT.md#z07)) and stacks ([Z10](OBJECTS_13_DESCENT.md#z10)) tested by perfectoid spaces. [G07](OBJECTS_05_METRICS.md#g07) treats ultrametric spaces without a field. For a radius r of which no positive power is a value of K the algebra in [Z14](OBJECTS_13_AFFINOIDS.md#z14) is a field, with Krull dimension zero and analytic dimension one. An adic affinoid needs a subring A⁺ beside A. For A=K⟨T⟩ the ring of all f with |f| ≤ 1 gives the closed disc, and the smallest choice that contains all c ∈ K with |c| ≤ 1 adds one point. The table keeps strict affinoids.

| Principle | Working scope |
|---|---|
| Structure | Rigid affinoids over complete nontrivially non-Archimedean K with analytic maps |
| Symmetry | Bounded K-algebra automorphisms act contravariantly |
| Dimension | Krull dimension of the affinoid algebra |
| Classification | Affinoids correspond contravariantly to their affinoid algebras |
| Realization | The closed unit disc has algebra K⟨T⟩. Berkovich and adic points require distinct conventions |

**G** Extension-field points probe bounded evaluations. **T** Fiber functors need coefficients. **Cn** Normed K-algebras require different analysis from complex C*-algebras. **Sch** Admissible covers define sheaf descent.

## T30

**Tropical and characteristic-one geometry** · MSC2020 14T10 15A80

**Range.** In general the scalars form an idempotent semiring, where a+a=a ([DG03](OBJECTS_14_TROPICAL.md#dg03)), such as the tropical semifields in [DG13](OBJECTS_14_TROPICAL.md#dg13). Tropical varieties of any codimension stand in [DG01](OBJECTS_14_TROPICAL.md#dg01) for tori and in [DG12](OBJECTS_14_TROPICAL.md#dg12) for toric varieties. [DG18](OBJECTS_14_TROPICAL.md#dg18) defines balanced weighted complexes and abstract tropical curves without an algebraic variety, [DG02](OBJECTS_14_TROPICAL.md#dg02) polyhedral complexes. In characteristic one a topos carries a sheaf of idempotent semirings, as in [U07](OBJECTS_12_QUOTIENTS.md#u07) and [U19](OBJECTS_12_QUOTIENTS.md#u19). The rows are about hypersurfaces in ℝⁿ and say nothing about these topoi. For an ideal the tie in the reading G is needed for every polynomial in it, and generators do not suffice. Over ℂ with the trivial valuation 1+x+y and x+2y vanish together only at (−2,1), which gives the point (0,0). Both minima occur twice at all (t,t) with t ≤ 0. The table keeps hypersurfaces with min and +.

| Principle | Working scope |
|---|---|
| Structure | Min-plus tropical hypersurfaces, using integral affine coordinate changes |
| Symmetry | Integral affine stabilizer of the weighted complex |
| Dimension | For min(0,x,y) the corner locus has polyhedral dimension 1 |
| Classification | Compare embedded complexes with multiplicities. Different polynomials can share a locus |
| Realization | Valuation of torus coordinates forgets units, with closure for tropicalization. Characteristic-one sites remain separate |

**G** A tie for the minimum tests membership in the hypersurface. **T** Tensor comparison open. **Cn** Idempotent addition differs from complex operator addition. **Sch** Polyhedral sheaves require a chosen topology.
