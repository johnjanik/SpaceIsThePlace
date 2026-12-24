# V06 · Cone points and quotient data

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

V-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Comparisons use the stated hypotheses.

## V06

**cone-point quotients** · O09-006 · MSC2020 57R18 54B15

Effective cyclic rotation quotient of the plane · [T25](FAMILIES_16_30.md#t25) · [T32](FAMILIES_31_45.md#t32) · [T10](FAMILIES_01_15.md#t10)

**Range.** In general the name covers quotients M/Γ of a connected Riemannian n-manifold M, n ≥ 2, by a discrete group Γ, finite or infinite, that acts properly by isometries. The stabilizer of a point acts on its tangent space through a finite group G ⊂ O(n). The image in M/Γ is a cone point if G ≠ 1 and no g ≠ 1 in G fixes a unit vector. It is then conical as in [V07](OBJECTS_09_STRATA.md#v07) with link Sⁿ⁻¹/G. For n=2 the group G consists of m ≥ 2 rotations and the angle is 2π/m. PSL₂(ℤ) on the hyperbolic plane gives two cone points, with angles π and 2π/3. For n ≥ 3 the Classification and Realization rows change. The link has fundamental group G, so the topology determines G and no neighborhood is a ball, as for ℂ²/±1 with link ℝP³. If some g ≠ 1 in G fixes a unit vector, points with nontrivial stabilizer accumulate there. A sphere with a single cone point of angle 2π/m is locally of this kind and is no quotient M/Γ. It is an orbifold in the sense of [L13](OBJECTS_04_FOLIATIONS.md#l13). Stack, orbit space and metric compare as in the table, which takes M=ℂ and Γ the mth roots of unity.

| Principle | Model under review |
|---|---|
| Structure | For integer m ≥ 2 let the mth roots of unity act on ℂ by multiplication. Compare the action groupoid, its quotient stack, its orbit space and the Euclidean quotient metric. Use equivalence of stacks, homeomorphism or isometry as appropriate |
| Symmetry | At zero the full cyclic group fixes the point. Off zero stabilizers are trivial |
| Dimension | Real dimension two, with a zero-dimensional vertex and a two-dimensional regular stratum. Circle link dimension one. The cone angle is 2π/m radians |
| Classification | The coarse topology alone cannot determine m. The metric angle determines m within this model. Stack equivalence preserves the stabilizer group |
| Realization | The map z ↦ zᵐ induces a homeomorphism from the orbit space to ℂ. Images of saturated opens are open since the power map is open |

**G** Over a test manifold U a stack object is a principal cyclic bundle with an equivariant map to ℂ. Over a point lying above zero its automorphisms form the cyclic group. **T** The stabilizer acts on the tangent plane by its rotation representation. **Cn** Invariant continuous functions descend to the orbit space. The transformation groupoid also admits a crossed-product algebra retaining action data. **Sch** Equivariant sheaves can carry nontrivial representations on the stalk at zero.

**Check.** At quotient distance r from the tip the circle has circumference 2πr/m since the group acts freely on the lifted circle by m equal rotations. For m=2 and m=3 the same topological disk has angles π and 2π/3. A small metric circle measures the difference. Its circumference here means its intrinsic arc length in the quotient metric.

### What each comparison retains

The quotient distance between two orbits is the minimum Euclidean distance from one representative to the m rotations of the other. The power map is a topological coordinate. It raises radius r to rᵐ, so it does not realize this distance as the ordinary plane metric.

The complex algebraic invariant ring is ℂ[zᵐ], a polynomial algebra in one generator. Its affine spectrum is regular at the image of zero. In contrast, the [cusp in V04](OBJECTS_09_SINGULARITIES.md#v04) has ring ℂ[t²,t³] and a singular local ring. A marked cone point in the orbifold record therefore does not justify marking the coarse algebraic curve singular.

The [topological cone in V03](OBJECTS_09_STRATA.md#v03) retains a circle link without its length. The [orbifold model in L13](OBJECTS_04_FOLIATIONS.md#l13) retains isotropy. This comparison concerns one effective rotation action. More general quotients can have additional orbit types and ineffective stabilizers.

**Evidence.** The power-map, length and invariant-ring calculations are explicit above. For cone points on quotients of surfaces and for the sphere with one cone point see Scott, *The geometries of 3-manifolds* (1983), the section on two-dimensional orbifolds. For the stack model see Moerdijk, [Orbifolds as groupoids](https://arxiv.org/abs/math/0203100), §§1–3.
