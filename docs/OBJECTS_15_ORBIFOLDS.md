# Weighted lines, stacky curves, orbifolds and Seifert fibrations

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ST-IDs distinguish models of O15 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

ST08 and ST19 use complex algebraic stacks in their tables. The Range line of ST08 takes any base scheme, and [ST24](OBJECTS_15_ORBIFOLDS.md#st24) treats stacky curves over any field. ST09–ST12 use smooth quotient stacks. The Seifert model specifies both the three-dimensional total space and the orbifold base, in ST12 for one family and in [ST25](OBJECTS_15_ORBIFOLDS.md#st25) in general. Keep real and complex dimensions explicit.

## ST08

**weighted projective lines** · O15-008 · MSC2020 14D23 14M25

Weighted projective stack ℙ(a,b) · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general ℙ(a,b) is the quotient of 𝔸² minus the origin by 𝔾_m acting with weights a and b, over any base scheme and for all positive integers a and b, and it depends only on the unordered pair. If a prime p divides a and is not invertible on the base, the stabilizer μ_a is not étale, and ℙ(a,b) is an Artin stack with finite linearly reductive stabilizers that is not Deligne–Mumford. For d = gcd(a,b) the map ℙ(a,b) → ℙ(a/d,b/d) is the gerbe of dth roots of 𝒪(1). The same name is standard for the lines of Geigle and Lenzing, the projective line with any finite number of points of chosen orders, which [ST24](OBJECTS_15_ORBIFOLDS.md#st24) defines. The two meanings share exactly the ℙ(a,b) with coprime a and b, which have at most two special points. ℙ(4,6) has generic stabilizer μ₂, and a line with three points of order at least two is no ℙ(a,b). The table works over ℂ.

| Principle | Model under review |
|---|---|
| Structure | For positive integers a,b divide ℂ² minus the origin by 𝔾_m acting with weights a,b. Allow ineffective actions. |
| Symmetry | On the first and second axes the stabilizers are μ_a and μ_b. Off both axes the stabilizer is μ_gcd(a,b). |
| Dimension | Complex stack dimension one and real analytic dimension two. |
| Classification | Compare the stacks with their inertia. Their coarse projective lines alone cannot determine the weights. |
| Realization | A compact smooth presentation of the analytic stack uses the circle action on S³ with the same weights. ST12 treats the coprime case. |

**G** A test consists of a line bundle L and sections of its powers a and b with no common zero. **T** The weight-one character gives a line bundle detecting the stabilizers. **Cn** The compact action groupoid gives an equivariant operator model after analytification. **Sch** Equivariant coherent sheaves on the punctured plane encode sheaves on the quotient.

**Check.** ℙ(2,3) has trivial generic stabilizer and special orders 2 and 3. ℙ(4,6) has generic order two and special orders 4 and 6. Both have coarse space ℙ¹.

## ST09

**stacky intervals** · O15-009 · MSC2020 57R18 57S17

Interval with two mirror endpoints · [T32](FAMILIES_31_45.md#t32) · [T08](FAMILIES_01_15.md#t08)

**Range.** In general a stacky interval is a connected orbifold of dimension one, possibly ineffective as in the Range line of [L13](OBJECTS_04_FOLIATIONS.md#l13), whose coarse space is an interval. The group K at interior points acts trivially. An end has a chart [(−ε,ε)/H] with K ⊂ H of index two, where the elements outside K act by the reflection. A compact interval with two such ends is given by H₀ ⊃ K ⊂ H₁, up to isomorphisms that agree on K up to conjugation, and its fundamental group is H₀ *_K H₁. ℝ modulo ±1 has one mirror end, and an open interval times BK has none. In the family [S¹/ℤₙ] of the manuscript, ℤₙ acting through rotations gives a stacky circle as in [ST10](OBJECTS_15_ORBIFOLDS.md#st10). Otherwise n is even, a generator acts by a reflection, K = ℤ_{n/2} and H₀ = H₁ = ℤₙ. This is the interval of the table times BK exactly if n/2 is odd, and not for n = 4. The table keeps K = 1 and two mirror ends.

| Principle | Model under review |
|---|---|
| Structure | Take the quotient stack of the unit circle by complex conjugation. Allow reflections in the orbifold convention. |
| Symmetry | The two fixed points have order-two isotropy acting by tangent reflection. All other stabilizers are trivial. |
| Dimension | Real dimension one. The mirror strata have dimension zero. |
| Classification | Record both endpoint groups with their tangent actions. |
| Realization | The real part gives the coarse interval [−1,1]. |

**G** A test consists of a double cover and an equivariant circle-valued map. **T** A boundary fiber can transform by the sign character. **Cn** The crossed product by reflection retains the endpoint actions. **Sch** An equivariant local system includes involutions over the two endpoints.

**Check.** Near 1, conjugation takes the angular coordinate θ to −θ. The local coarse half-interval forgets the sign on the tangent line, whereas the stack retains it.

## ST10

**circles and curves** · O15-010 · MSC2020 57R18 57S17

Stacky circles from cyclic actions · [T32](FAMILIES_31_45.md#t32) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Let the cyclic group C_n act on S¹ by multiplying by the kth powers of nth roots of unity. |
| Symmetry | The common stabilizer has order gcd(n,k), including n for the trivial action. |
| Dimension | Real dimension one in every case. |
| Classification | Separate free actions, effective quotients and residual ineffective isotropy. |
| Realization | Writing d = gcd(n,k), the map z ↦ z^(n/d) identifies the coarse quotient with a circle. |

**G** A test uses a principal C_n-bundle with equivariant map to S¹. **T** A character restricts to the common stabilizer on each fiber. **Cn** Transformation groupoid convolution includes the finite group labels. **Sch** Descent for the free action recovers sheaves on the quotient circle.

**Check.** For n ≥ 2 the choice k=1 presents an ordinary circle. The choice k=0 gives S¹ × BC_n, having the same coarse space and isotropy C_n everywhere.

## ST19

**circles and curves** · O15-010 · MSC2020 14D23 14H30

Stacky curve from a root of a marked divisor · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26) · [T31](FAMILIES_31_45.md#t31)

| Principle | Model under review |
|---|---|
| Structure | For a smooth complex curve C, a point D and integer r ≥ 2, take the rth root stack of the line bundle and canonical section of D. |
| Symmetry | The stabilizer is μ_r over D and trivial on the complement. |
| Dimension | Complex dimension one. The marked residual gerbe has dimension zero. |
| Classification | Retain the map to C and the root order. The marking fixes where the inertia occurs. |
| Realization | In a local parameter x the chart is the quotient of u by μ_r acting through scalar multiplication with x = u^r. |

**G** A test over C specifies a line with section and an identification of its rth tensor power with the pulled-back pair. **T** Fiber characters record weights modulo r. **Cn** After complex realization the local action rotates the uniformizing disc. **Sch** Equivariant modules in the chart retain the μ_r grading.

**Check.** For r=3 a loop around the puncture permutes the three lifts by a primitive cube root. The missing center is restored with order-three inertia. Compare the everywhere-banded root gerbe [ST14](OBJECTS_15_GERBES.md#st14).

## ST11

**3D orbifolds** · O15-011 · MSC2020 57R18 57M60

Effective three-dimensional cyclic orbifold chart · [T32](FAMILIES_31_45.md#t32) · [T08](FAMILIES_01_15.md#t08) · [T25](FAMILIES_16_30.md#t25)

| Principle | Model under review |
|---|---|
| Structure | Use [ℝ³/C_n] for n ≥ 2 acting by rotation through 2π/n about an axis. [L13](OBJECTS_04_FOLIATIONS.md#l13) defines orbifolds in general. |
| Symmetry | The axis has full cyclic isotropy and the complement has trivial isotropy. |
| Dimension | Real chart dimension three, singular stratum dimension one. |
| Classification | Keep the normal-plane representation together with the group along the axis. |
| Realization | Write the chart as ℂ × ℝ. The map (z,t) ↦ (zⁿ,t) realizes a coarse space homeomorphic to ℝ³. |

**G** A test map to the quotient stack is a principal C_n-cover of the test with a rotation-equivariant map to ℝ³. **T** The tangent representation splits into the trivial axis and a rotation plane. **Cn** Continuous functions on the coarse space cannot distinguish the different n. The smooth invariant functions on the chart determine n. **Sch** Sheaf fibers on the axis can carry nontrivial cyclic characters.

**Check.** With the Euclidean quotient metric a small normal circle of radius ρ has length 2πρ/n. The quotient topology alone misses the cone angle.

## ST12

**Seifert fibered stacks** · O15-012 · MSC2020 57K35 57S15 57R18

Seifert circle bundle over an orbifold stack · [T32](FAMILIES_31_45.md#t32) · [T23](FAMILIES_16_30.md#t23) · [T08](FAMILIES_01_15.md#t08)

**Range.** In general the base is any orbifold B of dimension two, possibly with mirrors or ineffective, and the total space is a stack M with a bundle M → B of circles with structure group O(2), see [ST25](OBJECTS_15_ORBIFOLDS.md#st25). Over a chart [U/Γ] it is [(U×S¹)/Γ] for a homomorphism Γ → O(2). M is a manifold exactly if every stabilizer of B acts freely on its fiber. An action of S¹ on M with quotient B exists exactly if the structure group reduces to SO(2), so the readings G and T need this. ST25 has the Seifert invariants, any number of exceptional fibers, every Euler number, nonorientable cases and total spaces with isotropy. The table keeps S³ over ℙ(a,b) with coprime a and b, with base of genus zero, fibers of orders a and b over two points, exceptional when the order exceeds one, and Euler number ±1/(ab).

| Principle | Model under review |
|---|---|
| Structure | Let S¹ act on S³ in ℂ² with coprime positive weights a,b. Use the quotient stack as base and S³ as the total manifold. |
| Symmetry | The action is locally free. The coordinate orbits have multiplicities a and b. A multiplicity of one gives an ordinary fiber. |
| Dimension | The total space has real dimension three, the fibers dimension one and the base stack dimension two. |
| Classification | Compare circle bundles over orbifold bases. Multiplicities alone need not classify general Seifert fibrations. |
| Realization | The base is the smooth orbifold of ST08. Each positive real scaling orbit in the punctured plane meets S³ once by strict monotonicity of its squared norm. |

**G** Pullback of S³ to a test of the base stack is an ordinary principal circle bundle. **T** Characters of the circle give associated lines on the orbifold. **Cn** The crossed product for the weighted action retains the exceptional orbit data. **Sch** Equivariant bundles on S³ descend to orbifold vector bundles.

**Check.** Weights (1,1) give the Hopf fibration. Weights (2,3) keep S³ fixed and give two exceptional fibers over a coarse two-sphere. The map to that coarse sphere fails to be a principal circle bundle at those fibers.

**References.** Cadman, [Using stacks to impose tangency conditions on curves](https://arxiv.org/abs/math/0312349), Amer. J. Math. 129 (2007), 405–427, Geiges and Lange, [Seifert fibrations of lens spaces](https://arxiv.org/abs/1608.06844), Adem, Leida and Ruan, *Orbifolds and Stringy Topology*, Watts, [The differential structure of an orbifold](https://arxiv.org/abs/1503.01740), Rocky Mountain J. Math. 47 (2017), for the smooth functions in ST11, and the correction of Geiges and Lange, [arXiv 2009.08767](https://arxiv.org/abs/2009.08767), Abh. Math. Semin. Univ. Hambg. 91 (2021), which concerns nonorientable bases. These are particular presentations of the source examples, including one local three-dimensional chart.

## ST24

**circles and curves** · O15-010 · MSC2020 14D23 14H30 14A20

Stacky curves with any finite set of points and orders · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | A stacky curve over a field k is a smooth separated Deligne–Mumford stack 𝒳 of finite type over k, geometrically connected and of dimension one, with a dense open substack that is a scheme. Its coarse space X is a smooth curve. 𝒳 is tame if its stabilizers have order prime to the characteristic of k. A tame stacky curve is the iterated root stack of X, as in [ST19](OBJECTS_15_ORBIFOLDS.md#st19), along distinct closed points P₁,…,P_r with separable residue fields and orders e₁,…,e_r ≥ 2 prime to the characteristic |
| Symmetry | An isomorphism of tame stacky curves is an isomorphism of the coarse curves that matches the points and their orders. It is unique up to a unique 2-isomorphism, since the identity has only the trivial 2-automorphism when the generic stabilizer is trivial |
| Dimension | Dimension one. For proper X of genus g the orbifold Euler characteristic is χ(𝒳) = 2 − 2g − Σ(1 − 1/eᵢ)·deg Pᵢ with deg Pᵢ = [κ(Pᵢ):k], and the canonical divisor of 𝒳 has degree −χ(𝒳) |
| Classification | Tame stacky curves correspond to the data (X; P₁,e₁; …; P_r,e_r) up to isomorphisms of X that match points and orders. For proper X over ℂ the topological type is (g; e₁,…,e_r), and 𝒳 is called spherical, Euclidean or hyperbolic as χ(𝒳) is positive, zero or negative |
| Realization | Over ℂ a proper stacky curve is the quotient [Y/G] of a smooth proper curve by a finite group, unless it is ℙ¹ with one stacky point or with two of different orders. Its analytic space is a closed orientable orbifold of dimension two without mirrors |

**G** Over a test T a map to 𝒳 is a map f: T → X with line bundles Mᵢ, sections sᵢ and isomorphisms Mᵢ^{eᵢ} ≅ f*𝒪(Pᵢ) that carry sᵢ^{eᵢ} to the canonical section, for i = 1,…,r. **T** Vector bundles on 𝒳 correspond to parabolic bundles on X with weights in (1/eᵢ)ℤ at Pᵢ (Borne). At a stacky point the fiber is a representation of μ_{eᵢ}, and its characters record the weights. **Cn** For a presentation [Y/G] over ℂ the crossed product C(Y) ⋊ G represents 𝒳 up to Morita equivalence. For proper X of genus g its K-theory has rank 2 + Σ(eᵢ − 1) in even degree and 2g in odd degree. **Sch** Coherent sheaves on 𝒳 are μ_{eᵢ}-equivariant coherent sheaves in the charts of ST19. Pushforward to X is exact for tame 𝒳 and forgets the weights.

**Lines of Geigle and Lenzing.** For n ≥ 2 let λ₁,…,λ_n be distinct points of ℙ¹(k), with λ₁ = ∞, λ₂ = 0 and λᵢ ∈ k× for i ≥ 3, and let p₁,…,p_n ≥ 1. Let L be the abelian group generated by x₁,…,x_n with p₁x₁ = … = p_nx_n, and S the L-graded algebra k[X₁,…,X_n] modulo Xᵢ^{pᵢ} − X₂^{p₂} + λᵢX₁^{p₁} for i ≥ 3, with deg Xᵢ = xᵢ. The weighted projective line is the quotient stack of Spec S minus the origin by Spec k[L]. Its coherent sheaves are the finitely generated L-graded S-modules modulo those of finite length. It is the root stack of ℙ¹ at the λᵢ with orders pᵢ, its Picard group is L, and its derived category of coherent sheaves is equivalent to that of modules over the canonical algebra of Ringel with the same data (Geigle and Lenzing). For n = 2 and coprime weights it is ℙ(p₁,p₂) of [ST08](OBJECTS_15_ORBIFOLDS.md#st08). With three points of order at least two it is no ℙ(a,b).

**Generic stabilizer and wild points.** If the generic stabilizer is a nontrivial group H, rigidification along H (Abramovich, Corti and Vistoli) gives a gerbe over a stacky curve as above. For example ℙ(4,6) → ℙ(2,3) is the μ₂-gerbe of square roots of 𝒪(1). If p = char k divides the order of a stabilizer, the stacky point is wild, and its order no longer determines it. For m prime to p let ℤ/p act on the smooth projective curve of the equation yᵖ − y = xᵐ by y ↦ y+1. The quotient stack has coarse space ℙ¹, one stacky point with stabilizer ℤ/p and canonical degree −2 + (m+1)(p−1)/p, so different m give nonisomorphic stacky curves. For algebraically closed k Kobin classifies stacky points of order p by such equations. A root stack of an order divisible by p is a tame Artin stack with stabilizer μ_e and no Deligne–Mumford stack. Twisted curves also have nodes, with the local form of uv = 0 modulo μ_e acting by (ζu, ζ⁻¹v), and are not smooth.

**Uniformization.** Over ℂ the orbifold fundamental group of a proper stacky curve is ⟨a₁,b₁,…,a_g,b_g,c₁,…,c_r | c₁^{e₁} = … = c_r^{e_r} = [a₁,b₁]⋯[a_g,b_g]c₁⋯c_r = 1⟩. Unless 𝒳 is ℙ¹ with one stacky point or with two of different orders, its universal cover is ℙ¹, ℂ or the upper half plane as χ(𝒳) is positive, zero or negative, and 𝒳 is the quotient by this group. The modular stack of level 13 in [U06](OBJECTS_12_QUOTIENTS.md#u06) has generic stabilizer ±1. Its rigidification has genus zero, two punctures and points of orders 2, 2, 3 and 3, so χ = 2 − 2 − 2·(1/2) − 2·(2/3) = −7/3.

**Evidence.** Behrend and Noohi, [Uniformization of Deligne–Mumford curves](https://arxiv.org/abs/math/0504309), Voight and Zureick-Brown, [The canonical ring of a stacky curve](https://arxiv.org/abs/1501.04657), and Geraschenko and Satriano, [A "bottom up" characterization of smooth Deligne–Mumford stacks](https://arxiv.org/abs/1503.05478), for stacky curves and root stacks. Geigle and Lenzing, *A class of weighted projective curves arising in representation theory of finite dimensional algebras* (1987). Borne, [Fibrés paraboliques et champ des racines](https://arxiv.org/abs/math/0604458). Kobin, [Artin–Schreier root stacks](https://arxiv.org/abs/1910.03146), and Kobin and Zureick-Brown, [Wild stacky curves and rings of mod p modular forms](https://arxiv.org/abs/2510.08821), for wild points. Abramovich, Corti and Vistoli, [Twisted bundles and admissible covers](https://arxiv.org/abs/math/0106211) (2003), for rigidification and twisted curves.

**Check.** For the orders (2,3,7) over ℂ, χ = 2 − 1/2 − 2/3 − 6/7 = −1/42. The group PSL₂(𝔽₇) of order 168 has elements x and y of orders 2 and 3 whose product has order 7, and they generate it. Sending c₁, c₂, c₃ to x, y, (xy)⁻¹ gives a surjection with torsion-free kernel, so the corresponding cover is a smooth curve Y with χ(Y) = 168·(−1/42) = −4, of genus three. It is the Klein quartic. For the orders (2,3,5), χ = 1/30, and the icosahedral group of order 60 gives χ(Y) = 2, so Y = ℙ¹.

## ST25

**Seifert fibered stacks** · O15-012 · MSC2020 55R55 57K30 57R18

Seifert fibrations over two-dimensional orbifolds · [T32](FAMILIES_31_45.md#t32) · [T23](FAMILIES_16_30.md#t23) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | A Seifert fibration is a map p: M → B of smooth stacks onto an orbifold B of dimension two that is a bundle with fiber S¹ and structure group O(2). Over a chart [U/Γ] of B it is [(U×S¹)/Γ] for a homomorphism Γ → O(2). B may have mirrors or be ineffective, and M may have isotropy. M is a three-manifold exactly if every stabilizer Γ_u acts freely on S¹, that is, injectively through rotations, so that Γ_u is cyclic |
| Symmetry | Isomorphisms are isomorphisms of M that carry fibers to fibers and cover an isomorphism of B. Reversing the orientation of M replaces every βᵢ below by −βᵢ and e by −e |
| Dimension | M has dimension three, B dimension two and the fibers dimension one. If M is a manifold and B is effective, the regular fibers near an exceptional fiber with stabilizer of order α wind α times around it |
| Classification | Let M be a closed oriented three-manifold fibered over an effective base without mirrors whose surface is orientable of genus g. Its data are coprime pairs (α₁,β₁),…,(α_r,β_r) with αᵢ ≥ 1, where the αᵢ ≥ 2 are the orders of the stabilizers, and its Euler number is e = −Σβᵢ/αᵢ. Two data give fibrations that are isomorphic by a map that preserves the orientation of the total space exactly if they have the same g, the same classes βᵢ/αᵢ modulo ℤ with αᵢ ≥ 2, counted with multiplicity, and the same e (Neumann and Raymond). Every datum occurs |
| Realization | One manifold can carry several fibrations: S³ fibers over the orbifold of [ST08](OBJECTS_15_ORBIFOLDS.md#st08) for every coprime pair a, b, as in ST12. The unit tangent bundle of a closed orientable orbifold B of dimension two without mirrors is fibered over B with e = ±χ(B), where χ(B) = χ(F) − Σ(1 − 1/αᵢ) if B is effective and F is the surface under it, as in [ST24](OBJECTS_15_ORBIFOLDS.md#st24) |

**G** A test map T → B pulls p back to a bundle of circles over T with structure group O(2). It is a principal S¹-bundle exactly if the structure group reduces to SO(2), which an action of S¹ on M with quotient B provides. **T** If the structure group reduces to SO(2), M is the unit circle bundle of an orbifold line bundle on B whose degree is e up to sign. Otherwise the nontrivial characters of S¹ give no line bundles on B. **Cn** If S¹ acts on M with quotient B, the crossed product C(M) ⋊ S¹ is Morita equivalent to the groupoid C∗-algebra of B, so it forgets e. **Sch** If M and B are orientable, the class h of a regular fiber is central in π₁(M), and local systems on M restrict to representations of h. Over a nonorientable surface with M orientable, loops that reverse the orientation of the base invert h.

**Fundamental group and homology.** With the data above π₁(M) = ⟨a₁,b₁,…,a_g,b_g,c₁,…,c_r,h | h central, cᵢ^{αᵢ}h^{βᵢ} = 1, [a₁,b₁]⋯[a_g,b_g]c₁⋯c_r = 1⟩. For an orientable M over a nonorientable surface with crosscaps v₁,…,v_k the relations are vⱼhvⱼ⁻¹ = h⁻¹, cᵢh = hcᵢ, cᵢ^{αᵢ}h^{βᵢ} = 1 and v₁²⋯v_k²c₁⋯c_r = 1. For an orientable surface b₁(M) is 2g if e ≠ 0 and 2g + 1 if e = 0. For g = 0 and e ≠ 0 the group H₁(M) is finite of order α₁⋯α_r·|e|.

**Geometry and examples.** A closed orientable Seifert manifold has the geometry S³ if χ(B) > 0 and e ≠ 0, S²×ℝ if χ(B) > 0 and e = 0, Nil if χ(B) = 0 and e ≠ 0, 𝔼³ if χ(B) = 0 and e = 0, the universal cover of SL₂(ℝ) if χ(B) < 0 and e ≠ 0, and ℍ²×ℝ if χ(B) < 0 and e = 0 (Scott), see [SX23](SUPPLEMENTAL_08_THREE.md#sx23). If M is not orientable, its geometry is that of the case e = 0, because the orientation cover has a map that preserves fibers and reverses the orientation, so its Euler number equals its own negative. The Brieskorn sphere Σ(2,3,7) fibers over the sphere with orders 2, 3 and 7. For one orientation it has the data (2,1), (3,1), (7,−6) and e = 1/42, and as the link of x²+y³+z⁷ = 0 it has e = −1/42. Over the projective plane with one exceptional fiber (α,1) the oriented total space has π₁ ≅ ℤ/4α and is a lens space. The correction of Geiges and Lange concerns such fibrations of lens spaces over nonorientable bases.

**Stacks and orbifolds.** The same charts apply if B has mirrors or is ineffective or if M has isotropy. Where Γ_u reflects U and rotates the fiber by π, a manifold M contains a solid Klein bottle, so an orientable manifold has a base without mirrors. Bonahon and Siebenmann classify Seifert fibered 3-orbifolds, whose fibers are circles or intervals, the quotient of a circle by a reflection. Kollár's Seifert 𝔾_m-bundles over normal varieties are the algebraic counterpart.

**Evidence.** Seifert, *Topologie dreidimensionaler gefaserter Räume* (1933). Neumann and Raymond, *Seifert manifolds, plumbing, μ-invariant and orientation reversing maps* (1978), for the invariants. Scott, *The geometries of 3-manifolds* (1983). Bonahon and Siebenmann, *The classification of Seifert fibred 3-orbifolds* (1985). Geiges and Lange, [Seifert fibrations of lens spaces](https://arxiv.org/abs/1608.06844), with the correction arXiv 2009.08767. Kollár, [Seifert 𝔾_m-bundles](https://arxiv.org/abs/math/0404386).

**Check.** The Poincaré homology sphere fibers over the sphere with orders 2, 3 and 5 with data (2,1), (3,1), (5,−4), so e = −1/30. The relation matrix of H₁ in c₁, c₂, c₃, h has rows (2,0,0,1), (0,3,0,1), (0,0,5,−4), (1,1,1,0) and determinant ±1, so H₁ = 0. The data (2,1), (3,1), (5,1) give determinant ±31, so the orders alone do not determine M. For the homology sphere χ(B) = 1/30 > 0 and e ≠ 0, so the geometry is S³, and π₁ is the binary icosahedral group of order 120, an extension of the icosahedral group of order 60 by the group of order two generated by h.
