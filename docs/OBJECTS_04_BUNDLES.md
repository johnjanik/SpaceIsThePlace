# L17–L22 · Bundles and connections

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

L-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Comparisons use the hypotheses in each record.

## L17

**fiber bundles** · O04-017 · MSC2020 55R10 55R15

Smooth locally trivial bundles · [T08](FAMILIES_01_15.md#t08) · [T32](FAMILIES_31_45.md#t32)

**Range.** In general a fiber bundle with fiber F is a continuous map p: E → B such that B is covered by open sets U with a homeomorphism from p⁻¹(U) to U × F over U. Here F is any space, and some authors let it vary with the component of B. Maps are commutative squares, and an isomorphism of bundles over B is a homeomorphism over B. Transition functions are homeomorphisms of (U ∩ V) × F over U ∩ V. If F is compact and Hausdorff they are the continuous maps from U ∩ V to Homeo(F) with the compact-open topology, and numerable bundles are classified by [B,BHomeo(F)] as in [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06). A bundle with structure group G is P ×ᴳ F for a principal G-bundle P, and then P belongs to the data, as in Steenrod's definition. A surjective submersion need not be locally trivial: on ℝ² without the origin the map (x,y) ↦ x has a connected fiber over x ≠ 0 and a disconnected one over 0. A proper surjective submersion of manifolds with connected base is a bundle by Ehresmann's theorem. The Dimension row needs manifolds. The table takes manifolds and smooth maps.

| Principle | Model under review |
|---|---|
| Structure | A smooth surjection E → B locally isomorphic over B to U × F. Compare by bundle isomorphisms over a fixed base |
| Symmetry | Fiber-preserving diffeomorphisms over B |
| Dimension | For base dimension n and fiber dimension r the total dimension is n+r |
| Classification | Transition diffeomorphisms varying smoothly in the base satisfy the cocycle law. Compare after refinement and changes of trivialization |
| Realization | Forgetting the projection drops which points share a fiber |

**G** Test maps pull back bundles. **T** Representations require a structure group. **Cn** Scalar functions restrict to fibers. **Sch** Products U × F glue along a cocycle by descent.

**Check.** The cylinder and Möbius strip both have interval fibers over a circle but their boundaries have two components and one respectively. Allow fibers with boundary in this example.

## L18

**principal bundles** · O04-018 · MSC2020 55R10 55R35

Smooth principal G-bundles · [T08](FAMILIES_01_15.md#t08) · [T23](FAMILIES_16_30.md#t23) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Fixed Lie group G, locally trivial right G-torsors over B with equivariant maps over B |
| Symmetry | Gauge transformations over the identity |
| Dimension | Total dimension dim B + dim G |
| Classification | Use smooth transition cocycles modulo change of sections and refinement. On CW bases the topological classification is that of [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06), see also [B01](DIMENSIONS.md). Over a manifold every continuous principal G-bundle is isomorphic to a smooth one, and smooth bundles that are continuously isomorphic are smoothly isomorphic, so the two classifications agree |
| Realization | An action on F gives the associated bundle P ×ᴳ F |

**G** Families of torsors define the smooth classifying stack. **T** A representation gives an associated vector bundle compatibly with tensor products. **Cn** Invariant functions descend to the base. **Sch** Descent retains gauge automorphisms.

**Check.** A global section s gives the trivialization (b,g) ↦ s(b)g by simple transitivity on each fiber. A principal bundle without a section cannot be trivial.

## L19

**tangent bundles** · O04-019 · MSC2020 58A32 57R22

Tangent functor · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Tangent vectors are first-order velocities. A smooth f induces Tf by composing curves with f |
| Symmetry | Diffeomorphisms lift by their derivatives |
| Dimension | Rank n over a real n-manifold, total dimension 2n |
| Classification | Tangent transition functions are chart Jacobians. A bundle isomorphism need not be the derivative of a base map |
| Realization | Velocities in classical mechanics live in TM. Choosing a frame gives coordinates in each fiber |

**G** Curves probe tangent vectors. **T** The standard frame representation gives TM. **Cn** Vectors act as derivations on smooth functions at points. **Sch** Sections form the tangent sheaf.

**Check.** On ℝ the derivative of x ↦ x² sends (x,v) to (x²,2xv). At zero all velocities collapse. The chain rule gives functoriality.

## L20

**cotangent bundles** · O04-020 · MSC2020 58A32 53D05

Cotangent bundle · [T08](FAMILIES_01_15.md#t08) · [T18](FAMILIES_16_30.md#t18)

| Principle | Model under review |
|---|---|
| Structure | T*M is the fiberwise dual of TM. For f from M to N dualize the derivative to a bundle map f* T*N → T*M over M |
| Symmetry | Diffeomorphisms lift to symplectomorphisms |
| Dimension | Rank n and total dimension 2n |
| Classification | Dual frame transitions define the vector bundle. Retain the tautological form for the canonical phase space |
| Realization | The tautological form λ at ξ evaluates a vector by ξ on its projected velocity. Set ω=−dλ. Hamiltonians are extra functions |

**G** Pullback tests one-forms along smooth maps. **T** Use the dual frame representation. **Cn** Poisson observables require no quantization here. **Sch** One-forms form the cotangent sheaf.

**Check.** In coordinates λ=Σ pᵢ dqᵢ and ω=Σ dqᵢ ∧ dpᵢ. For a constant map M → N, the derivative dual kills each input covector over the image, and a choice of basepoint in M is still required.

## L21

**Möbius strips** · O04-021 · MSC2020 57R22 57R20

Möbius band as a disk bundle · [T08](FAMILIES_01_15.md#t08) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Identify (0,t) with (1,−t) in [0,1] × [−1,1]. Use fiberwise isometries of the underlying metric line bundle |
| Symmetry | Fiber sign reversal descends globally |
| Dimension | Base 1, fiber 1 with boundary, total 2 |
| Classification | The real line bundle has nonzero first Stiefel–Whitney class in H¹(S¹,ℤ/2), classifying the nontrivial line over the circle |
| Realization | The unit disk bundle is compact. The full line bundle has unbounded fibers |

**G** A section is a function satisfying the sign gluing. **T** Sign representation associates the line to the double cover. **Cn** Functions on the band obey the same endpoint identification. **Sch** Local sections glue with a sign.

**Check.** A real section with nonzero opposite endpoint values must vanish somewhere. Hence no nowhere-zero section exists. The unit endpoints form one connected double cover of the base.

## L22

**connections** · O04-022 · MSC2020 53C05 53C07

Principal connections · [T08](FAMILIES_01_15.md#t08) · [T23](FAMILIES_16_30.md#t23)

**Range.** In general a connection on a smooth fiber bundle [L17](OBJECTS_04_BUNDLES.md#l17), or on any surjective submersion π: E → B, is a smooth subbundle H of TE with TE = H ⊕ ker dπ. Maps are bundle maps whose differential preserves H, and sameness is an isomorphism of this kind. Two connections differ by a section over E of Hom(π*TB, ker dπ). The curvature, the vertical part of the bracket of two lifted vector fields, vanishes exactly when H is integrable. A curve in B lifts for a short time through each point over its start. H is complete if every lift exists as long as the curve. This holds on bundles with compact fibers, for principal connections and for linear connections on vector bundles. It fails for dy = y² dx on ℝ × ℝ → ℝ, where the lift through (0,1) is y = 1/(1−x). Transport along whole curves needs completeness, which Ehresmann's definition includes. Flat complete connections with fiber F over a connected B correspond to homomorphisms π₁(B) → Diff(F) up to conjugation. The table takes principal connections, the G-invariant H on [L18](OBJECTS_04_BUNDLES.md#l18).

| Principle | Model under review |
|---|---|
| Structure | A G-equivariant horizontal complement to vertical vectors on L18. Maps preserve the connection. Fix the principal bundle when comparing gauges |
| Symmetry | Gauge group acts on connections by pullback |
| Dimension | Horizontal rank dim B, vertical rank dim G. Connection differences are adjoint-valued one-forms on B |
| Classification | Compare modulo gauge. On connected smooth B the flat Betti classification across bundles uses representations π₁(B) → G up to conjugation. For a linear algebraic group G [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) has their stack with families |
| Realization | Horizontal lifting gives parallel transport. Flatness ensures homotopy invariance relative to endpoints |

**G** Paths and loops probe transport. **T** Associated bundles inherit compatible connections. **Cn** Unitary representations give unitary transports. **Sch** Flat connections give locally constant transport data.

**Check.** On a trivial U(1)-bundle over a circle of period 2π use ∇=d+i a dθ with constant real a. Curvature vanishes, yet transport around the positive generator equals exp(−2πi a). Gauge classes therefore see a modulo integers. This models a gauge field without imposing field equations.

**Evidence.** See Husemoller, *Fibre Bundles*, on local triviality and classification, Lee, *Introduction to Smooth Manifolds*, Chs. 3, 10–11 and 22, Milnor–Stasheff, *Characteristic Classes*, §4, and Kobayashi–Nomizu, *Foundations of Differential Geometry* I, Ch. II. Steenrod, *The Topology of Fibre Bundles* (1951), treats topological bundles with structure group. For connections without structure group see Ehresmann, *Les connexions infinitésimales dans un espace fibré différentiable* (1950), Kolář, Michor and Slovák, *Natural Operations in Differential Geometry* (1993), and del Hoyo, [Complete connections on fiber bundles](https://arxiv.org/abs/1512.03847), who proves that every smooth fiber bundle has a complete one. Müller and Wockel, [Equivalences of smooth and continuous principal bundles with infinite-dimensional structure group](https://arxiv.org/abs/math/0604142), compare smooth and continuous principal bundles. Flat Betti data here do not address étale comparison or the classification of curved connections.
