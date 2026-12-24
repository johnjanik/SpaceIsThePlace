# J01–J02 and J12–J14 · Affine and projective spaces, incidence geometries and atlases

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

J-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## J01

**Affine and projective spaces** · O07-001 · MSC2020 51N10 51A15

Real affine space · [T15](FAMILIES_01_15.md#t15)

**Range.** In general K is a field or skew field and V a vector space over K of any dimension, with scalars on a fixed side. An affine space is a nonempty set on which the additive group V acts simply transitively. A map f is affine if f(p+v)=f(p)+L(v) with L linear over K. This holds exactly if f preserves every finite combination Σtᵢpᵢ with Σtᵢ=1, and for K≠𝔽₂ combinations of two points suffice. The rows of the table hold over K, with dimensions compared as cardinals. [J14](OBJECTS_07_AFFINE.md#j14) uses points, lines and parallelism instead. For dim V ≥ 2 a bijection preserves these in both directions exactly if it is semiaffine, where L may be twisted by an automorphism of K, as in complex conjugation on ℂ². For K≠𝔽₂ the lines alone determine parallelism. Over 𝔽₂ every pair of points is a line, so all 40320 permutations of the eight points of 𝔽₂³ preserve lines, and only 1344 of them are affine. Affine planes given by axioms need not come from a skew field. The scheme 𝔸ⁿ of [Y19](OBJECTS_10_SCHEMES.md#y19) has all polynomial maps as morphisms. The table takes K=ℝ and finite dimension.

| Principle | Model under review |
|---|---|
| Structure | A nonempty torsor for a finite-dimensional real vector space V. Maps preserve affine combinations |
| Symmetry | After choosing an origin the automorphism group is V ⋊ GL(V) |
| Dimension | Real dimension n=dim V |
| Classification | Dimension determines the standard real affine model up to affine isomorphism |
| Realization | Choose coordinates and send x to [x:1] in J12. The omitted hyperplane parametrizes directions |

**G** An affine map is fixed by its values on an affine frame. **T** Differences of points transform by the linear part. **Cn** Affine coordinate functions separate points. A C₀ completion alone omits affine structure. **Sch** Local affine functions define a sheaf.

**Check.** Changing the origin translates all position vectors equally. Their differences stay fixed. The midpoint (x+y)/2 remains well-defined without an origin.

## J12

**Affine and projective spaces** · O07-001 · MSC2020 51A05 51N15

Real projective space · [T15](FAMILIES_01_15.md#t15)

**Range.** In general V ≠ 0 is a right vector space of any dimension over a field or skew field K. The points of ℙ(V) are its one-dimensional subspaces, the lines its two-dimensional ones, and the dimension is dim V − 1. Linear isomorphisms induce the projective ones, so dim V classifies ℙ(V) for fixed K. For dim V ≥ 2 a linear automorphism acts trivially exactly if it multiplies by an element of the center of K. Thus ℍP³=ℙ(ℍ⁴) has the group GL(4,ℍ)/ℝˣ and real dimension 12. For noncommutative K and dim V ≥ 2 the stabilizer of a hyperplane is larger than the affine group. On ℍP¹ without one point it contains x ↦ xd for d ∈ ℍˣ. For dim V ≥ 3 the bijections that carry lines onto lines come from semilinear isomorphisms. A projective Hilbert space is ℙ(H) for a complex Hilbert space H ≠ 0 with the transition probability of [PH10](CLASSIFIERS_08_QUANTUM.md#ph10), whose symmetries come from unitary and antiunitary maps. The plane 𝕆P² is no ℙ(V), see [J14](OBJECTS_07_AFFINE.md#j14). [Y20](OBJECTS_10_SCHEMES.md#y20) uses quotients in place of subspaces. The table takes K=ℝ and finite dimension.

| Principle | Model under review |
|---|---|
| Structure | Lines through zero in a real vector space of dimension n+1. Use projective isomorphisms induced by invertible linear maps |
| Symmetry | PGL(n+1,ℝ), since scalar matrices act trivially |
| Dimension | Real dimension n |
| Classification | The dimension fixes the real projective model. Marking a hyperplane reduces its symmetry to the affine group |
| Realization | Delete the marked hyperplane to obtain J01. A projective transformation moving it changes the affine chart |

**G** A map from a smooth test manifold into projective space specifies a line subbundle of the trivial rank n+1 bundle. **T** Linear representations descend through PGL only when scalars act trivially. **Cn** Functions on real projective space correspond to even continuous functions on the unit sphere. **Sch** The tautological line glues over standard charts.

**Check.** In ℝP² the affine lines y=0 and y=1 have closures Y=0 and Y=Z. They intersect at [1:0:0] on the removed line Z=0.

## J02

**affine and projective manifolds** · O07-002 · MSC2020 53B05 53A15

Flat real affine manifolds · [T15](FAMILIES_01_15.md#t15) · [T08](FAMILIES_01_15.md#t08)

**Range.** In a wider use every smooth manifold with a linear connection ∇ on its tangent bundle is called affine, often with ∇ torsion-free. Its maps are the diffeomorphisms that carry ∇ to ∇′. Charts as in the table, with ∇ the standard connection in each of them, exist exactly if ∇ has zero curvature and zero torsion, and ∇ then determines them up to enlargement. Both conditions are needed. The connection of the round metric on S² has zero torsion and nonzero curvature. The connection on S³ for which left-invariant fields are parallel has zero curvature and nonzero torsion. Neither sphere has an atlas as in the table, because the developing map of a nonempty compact simply connected manifold into ℝⁿ, n ≥ 1, would have an open and compact image. Charts into ℂⁿ with complex affine changes give the complex version. In algebraic geometry an affine manifold is a smooth affine variety, see [Y01](OBJECTS_10_VARIETIES.md#y01). The table takes flat torsion-free connections.

| Principle | Model under review |
|---|---|
| Structure | Smooth n-manifolds with charts into ℝⁿ and locally affine transition maps. Use affine diffeomorphisms |
| Symmetry | Automorphisms preserve the flat torsion-free connection |
| Dimension | Real n |
| Classification | Equivalent to a flat torsion-free linear connection on the tangent bundle. Compare by connection-preserving diffeomorphism |
| Realization | J01 embeds in J12 and affine changes extend projectively, giving J13 |

**G** Local affine coordinates have parallel coordinate frames. **T** Linear holonomy acts on tangent tensors and forgets translation holonomy. **Cn** Smooth functions alone need not recover the connection. **Sch** Local parallel vector fields form a local system.

**Check.** On ℝⁿ/ℤⁿ, deck transformations translate by lattice vectors. Linear holonomy is trivial while affine holonomy records the translations.

## J13

**affine and projective manifolds** · O07-002 · MSC2020 53A20 53B10

Flat real projective manifolds · [T15](FAMILIES_01_15.md#t15) · [T08](FAMILIES_01_15.md#t08)

**Range.** In general a projective structure on a smooth n-manifold, n ≥ 2, is a class of torsion-free connections on TM with the same geodesics up to parametrization. Two such connections ∇ and ∇′ are in one class exactly if ∇′ₓY=∇ₓY+θ(X)Y+θ(Y)X for a one-form θ. Maps are the diffeomorphisms that carry class to class. An atlas as in the table gives the class that in every affine chart contains the standard connection. A class comes from an atlas, unique up to enlargement, exactly if it is locally the class of a flat torsion-free connection. The obstruction is the projective Weyl tensor for n ≥ 3 and the projective Cotton tensor for n=2. For the class of a metric it vanishes exactly if the sectional curvature is constant on each component, so the product metric on S² × S¹ gives a curved structure. The Classification and Realization rows need a flat one. On a curve only the atlas carries information. Atlases into ℂPⁿ give the complex version. In complex geometry a projective manifold is a smooth projective variety over ℂ, see [Y21](OBJECTS_10_VARIETIES.md#y21). The table takes flat structures.

| Principle | Model under review |
|---|---|
| Structure | Atlases into ℝPⁿ with changes locally in PGL(n+1,ℝ). Arrows are projective diffeomorphisms. Curved structures are defined in the Range line |
| Symmetry | Automorphisms preserve the projective atlas |
| Dimension | Real n |
| Classification | On a connected marked manifold retain the developing local diffeomorphism from its universal cover and the equivariant holonomy representation, modulo simultaneous model change. Holonomy alone omits the developing image |
| Realization | A holonomy-invariant hyperplane avoided by the developing image yields an affine reduction by taking its complement |

**G** Local projective lines test the unparametrized straight paths. **T** A projective holonomy representation needs a lift to give linear holonomy on the original vector space. **Cn** Continuous functions omit the chart group. **Sch** Projective transition functions give locally constant descent data.

**Check.** Take ℝPⁿ itself with the identity atlas, n ≥ 1. Its developing image is all of projective space, so no projective hyperplane can be deleted globally while retaining this atlas. The local affine charts therefore do not give the reduction above.

**Evidence.** See Goldman, *Geometric Structures on Manifolds*, on affine and projective models, developing maps and holonomy, Baer, *Linear Algebra and Projective Geometry* (1952), and Artin, *Geometric Algebra* (1957), on spaces over skew fields, Kobayashi and Nomizu, *Foundations of Differential Geometry*, volume I, on affine connections, and Eastwood, *Notes on projective differential geometry* (2008), on classes of connections with the same geodesics. The atlas conventions here concern real locally homogeneous structures. Compare [J03](OBJECTS_07_CONFORMAL.md#j03) for the curved Cartan framework and [L22](OBJECTS_04_BUNDLES.md#l22) for connections.

## J14

**Affine and projective spaces** · O07-001 · MSC2020 51A05 51A30 51A35 51A15

Projective and affine geometries given by incidence axioms · [T15](FAMILIES_01_15.md#t15) · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | A set of points with a family of subsets called lines. Two distinct points a, b lie on exactly one line ab. If a, b, c, d are distinct and ab meets cd, then ac meets bd. Every line has at least three points. The geometry is a projective plane if it has at least two lines and any two lines meet. Maps are the collineations, the bijections that carry lines onto lines |
| Symmetry | For ℙ(V) with dim V ≥ 3 the collineations are the semilinear automorphisms of V modulo the maps x ↦ xλ with λ ∈ Kˣ. The collineations of 𝕆P² form a Lie group of dimension 78, a real form of E₆. Its subgroup F₄ is transitive on the points with stabilizer Spin(9) |
| Dimension | One less than the least number of points that lie together in no proper subspace, where a subspace contains the line through any two of its points. The plane 𝕆P² has dimension two in this sense and real dimension sixteen as a manifold |
| Classification | In dimension at least three every such geometry is isomorphic to ℙ(V) of [J12](OBJECTS_07_AFFINE.md#j12) for a right vector space V over a skew field K. A plane has this form exactly if the theorem of Desargues holds in it. Then K is unique up to isomorphism and V up to semilinear isomorphism. K is commutative exactly if the theorem of Pappus holds |
| Realization | Removing a hyperplane leaves an affine geometry, defined below. Every affine plane arises in this way from exactly one projective plane with a marked line, up to isomorphism |

**G** Finite configurations test the axioms. The theorem of Desargues concerns ten points and ten lines. **T** No tensor category is attached. With the theorem of Desargues a geometry of dimension at least two returns V up to semilinear isomorphism. **Cn** The subspaces of a finite-dimensional Hilbert space form such a geometry with orthogonal complements. The plane 𝕆P² has a map from points to lines with the same formal properties, and no Hilbert space realizes it. **Sch** Pairs of a point and a hyperplane through it project to both factors. Sheaf coefficients need a topology or a site, which the axioms do not supply.

**Desargues and Pappus.** Let o be a point and let aᵢ ≠ bᵢ for i=1, 2, 3 be points different from o such that the lines aᵢbᵢ are three distinct lines through o. The theorem of Desargues says that the three points where aᵢaⱼ meets bᵢbⱼ lie on one line. Now let two lines meet in one point, and let a₁, a₂, a₃ be distinct points of the first and b₁, b₂, b₃ distinct points of the second, all different from the common point. The theorem of Pappus says that the three points where aᵢbⱼ meets aⱼbᵢ lie on one line. Pappus implies Desargues, and ℍP² shows that the converse fails.

**Affine geometries.** A hyperplane H is a proper subspace that meets every line. The points outside H with the sets l∖H for the lines l not contained in H form an affine geometry. Two such sets are parallel if their lines meet H in the same point. A bijection between two affine geometries that preserves lines and parallelism in both directions extends to exactly one collineation. An affine plane is also given directly by three axioms on sets with at least two points, called lines. Two points lie on exactly one line, for a line l and a point p outside l exactly one line through p does not meet l, and some three points lie on no common line. Two lines are then called parallel if they are equal or disjoint. The four points of 𝔽₂² with their six pairs satisfy the axioms. From dimension three on every affine geometry is an affine space of [J01](OBJECTS_07_AFFINE.md#j01) over a skew field with its lines and parallelism.

**The octonionic plane.** The points of 𝕆P² are the pairs (x,y) of octonions and the points of one further line, namely one point for each slope m ∈ 𝕆 and one vertical point. The other lines are y=mx+k together with the point of slope m, and x=c together with the vertical point. Two points have one line and two lines have one point because (mx)x⁻¹=m and m⁻¹(mx)=x for nonzero m and x in [SX19](SUPPLEMENTAL_08_TOPOLOGY.md#sx19). This is the plane F₄/Spin(9) of [FL16](CLASSIFIERS_04_EXCEPTIONAL.md#fl16). It lies in no geometry of dimension three, since every plane in such a geometry satisfies the theorem of Desargues.

**Evidence.** Beutelspacher and Rosenbaum, *Projective Geometry: From Foundations to Applications* (1998), Sections 2.2 and 3.4, for the two theorems and the representation by vector spaces. Baer, *Linear Algebra and Projective Geometry* (1952), for every dimension and for semilinear maps. Artin, *Geometric Algebra* (1957), Chapter II, for affine planes and their coordinates. Salzmann and others, *Compact Projective Planes* (1995), and Baez, [The Octonions](https://arxiv.org/abs/math/0105155) (2002), for 𝕆P². In a finite projective plane all lines have the same number q+1 of points, and q is called the order. All planes of order at most eight have the form ℙ(V), and three of the four planes of order nine do not.

**Loss.** A line is only a set with at least three points. In dimension one the axioms therefore lose K, the cross-ratio and the group PGL(2,K), since every bijection between two lines is a collineation. A topology is extra data as well, because a discontinuous automorphism of ℂ gives a discontinuous collineation of ℂP².

**Check.** Let e₁, e₂, e₄ be anticommuting units of 𝕆 with square −1 and (e₁e₂)e₄=−e₁(e₂e₄). The triangles (1,0), (0,e₁), (e₂,e₂) and (e₄,0), (0,e₁e₄), (−e₂e₄,−e₂e₄) have corresponding vertices on the lines y=0, x=0 and y=x through (0,0). The sides through the first two vertices have slope −e₁ in both triangles, and the sides through the last two have slope 1+e₁e₂ in both. These two pairs of sides meet on the line at infinity. The remaining sides have the slopes (1−e₂)/2 and (1+e₂)/2 and meet elsewhere, so the theorem of Desargues fails. Over a skew field two equal pairs of slopes force the third.
