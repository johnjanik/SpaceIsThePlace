# Pilot 3 · What survives a quotient?

20 December 2026 · [Coverage](../COVERAGE_MATRIX.md) · [Review IDs and MSC2020](../FOUNDATIONS.md#3-two-quotient-experiments) · [Manuscript, lines 844–859](../SpaceIsThePlace.tex#L844-L859)

Scaling loses stabilizers when we pass to orbits. Irrational rotation loses local lifting information even though every stabilizer is trivial. These are two distinct failure tests for the atlas.

## Comparison by construction

| Construction | Scaling by nonzero real numbers | Rotation by an irrational number of turns |
|---|---|---|
| Orbit topology | S01 · two distinguishable points | R01 · uncountably many indistinguishable points |
| Action groupoid | S02 · arrows remember the multiplier | R02 · arrows remember the iterate |
| Topological quotient stack | S03 · inertia jumps at zero | R03 · trivial inertia, local lifts still required |
| Full crossed product | S04 · fixed-point quotient | R04 · irrational rotation algebra |

Keep all eight identifiers. Seven refer to review rows only. Only R04 occurs in the live records. None of these comparisons is an alias or a reason to merge records. For each column the groupoid presents the stack by descent, the stack maps to the orbit space, and the action defines a crossed product. Do not infer a route from the quotient topology alone to that algebra.

## S01

Write z for the origin orbit and u for the nonzero orbit. A saturated open has preimage empty, the punctured line or the whole line. Thus the only proper nonempty open is {u}. Use **x ≤ y iff x belongs to the closure of {y}**. Then z < u, or equivalently u specializes to z. A homeomorphism must fix both. For any space T, pulling back {u} gives a natural bijection between continuous maps T → S01 and opens of T. The inverse assigns u precisely on the chosen open.

Every open cover contains the whole space. Under the unrestricted refinement convention this gives covering dimension zero. The strict specialization chain has length one. Do not import the separable metric hypothesis of ZD04 into this non-T₁ example. See [FL02](../CLASSIFIERS_04_LOW.md#fl02) and [P12](../OBJECTS_02_LOCAL.md#p12).

## S02

The object space is ℝ, dimension one. Arrows (a,x) run from x to ax with a nonzero, so the arrow manifold has dimension two. Composition multiplies the multipliers. At zero every multiplier is an automorphism. At x ≠ 0 only a = 1 is. The projection to orbits sends all endomorphisms of zero to one identity. This is a failure of faithfulness on arrows, independently of the classification of points up to isomorphism.

## S03

Work on topological spaces with open covers. For a left action on M an object over T consists of a locally trivial right G-torsor P → T and a map f to M satisfying f(pg) = g⁻¹f(p). Arrows are equivariant bundle isomorphisms preserving f. For scaling this is a real line bundle with a section, by forming the associated line and conversely using its frame bundle. Point inertia has real dimension one at zero and zero elsewhere. No single inertia dimension describes the stack. The orbit map remembers the nonvanishing locus. For example the zero sections of the trivial and Möbius lines on the circle give the same constant orbit map and inequivalent objects.

## S04

Use the full crossed product for the action on functions by inverse scaling. Covariant pairs consist of a nondegenerate representation of C₀(ℝ) and a strongly continuous unitary implementation of scaling. A character of ℝ× twists the implementing unitaries, giving the dual action. Evaluation at zero is equivariant and onto ℂ. Its integrated map surjects onto the full group algebra of ℝ×. Indeed a compactly supported continuous scalar function on the group lifts by multiplying by any fixed C₀ function with value one at zero. The image is dense and closed. No spectral triple is selected here.

## R01

Let θ be irrational, with circle ℝ/ℤ. Two points share an orbit exactly when their difference lies in ℤθ modulo one. The cyclic subgroup is infinite and its closure is the circle since every proper closed subgroup is finite. Each orbit is countable, so there are uncountably many orbits. Any nonempty invariant open meets every orbit and therefore contains every orbit. The quotient is indiscrete. Every permutation is a homeomorphism and every continuous map to a Hausdorff target is constant. Its T₀ reflection is one point. Retain the orbit set separately.

## R02

Arrows (n,x) go from x to x+nθ. Composition adds integers. Both object and arrow manifolds have dimension one because ℤ is discrete. The equality nθ = 0 modulo one forces n = 0. The action is free but fails properness since the inverse image of the compact product of circles under (source,target) is the entire noncompact arrow space.

## R03

Apply the torsor description of S03 with G = ℤ. Local lifts to the circle differ on overlaps by locally constant integer translations. Freeness forces uniqueness of such a translation when it exists. A map to the indiscrete orbit space need not have these lifts.

**Witness.** On the real test line take the orbit of 0 at rational inputs and that of 1/2 elsewhere. These orbits are disjoint by irrationality. The map is continuous into R01. A continuous lift on any open interval would have connected image in the union of two countable orbits. Such an image is a singleton, contradicting the two values on every interval. This proves the failure even locally. In contrast, the action groupoid evaluated on a point has exactly one arrow between points in the same orbit and none otherwise. A test on individual points misses this failure of descent.

## R04

**Structure and representation · CLM-0029, 0033.** Let U be the coordinate function exp(2πix) and V implement the action on functions by pullback along x ↦ x−θ. Then VUV* = exp(−2πiθ)U, equivalently UV = exp(2πiθ)VU. A pair of unitaries satisfying this relation gives a covariant pair by continuous functional calculus on U. The full crossed product has the corresponding universal property. Replacing V by its inverse reverses the phase.

**Symmetry · CLM-0030, 0036.** The gauge circle scales V alone. Independent unit phases on U and V preserve the relation and give a faithful two-torus action. Continuity on polynomials extends by density and isometry. This witnesses a subgroup. The exact dimension of the full automorphism object remains blocked.

**Dimension · CLM-0031.** Choose the smooth rapidly decreasing Fourier algebra, its canonical trace Hilbert space doubled for spinors, and the flat Dirac operator acting on mode (m,n) by mσ₁ + nσ₂ with Pauli matrices. The generators shift a mode up to a phase, so their commutators with D are bounded. Rapid decay extends this to the smooth algebra. The square is (m²+n²)I. Resolvent compactness follows from finite lattice balls. The shell max(|m|,|n|) = k has 8k points for k ≥ 1. Ordinary trace summability is thus equivalent to convergence of the sum of k raised to 1−s. The threshold is 2 and the trace diverges at 2. This resolves the apparent conflict between the unadorned algebra in Foundations and the extra geometry chosen on the card.

**Classification · CLM-0032, 0034.** For irrational angles the unmarked unital C*-algebras are isomorphic exactly for angles related by sign and integer translation. [Rieffel, Theorem 2, p. 416](https://msp.org/pjm/1981/93-2/pjm-v93-n2-p12-s.pdf#page=3) gives uniqueness after normalization to (0,1/2). This is distinct from strong Morita equivalence. The normalized irrational locus has a clopen basis of intervals with rational endpoints and covering dimension zero. One real parameter in an ambient family does not settle LN-C01. Leave the value 1 blocked pending a declared classifier and dimension convention.

**Realization breadth · CLM-0035.** R02 is a presentation reference. Verify the registry, world and status before counting it. A covariant pair by itself cannot establish the total count.

## Four languages and presentation

| Language | Test here | Boundary |
|---|---|---|
| Grothendieck | Compare maps from a point, the circle and an interval with the torsor groupoids. | The lifting witness separates the two rotation functors. |
| Tannakian | Compare representations of the two scaling inertia groups. | No tensor category with reconstruction data for the two entire groupoids has been supplied. |
| Connes | Use covariance, the fixed-point quotient and the specified flat spectral triple. | Neither the abstract algebra nor its spectral exponent selects a unique action presentation. |
| Scholze | Ask for coefficient categories on the action nerve with compatible pullbacks and descent. | A chosen site and comparison theorem are needed before inferring equivalence with operator models. |

For the wheel and scaffold retain the existing R04 ID. A future fixture change should distinguish the symmetry lower bound from an exact value and park the unsupported classification and breadth values. Human approval, rendered checks and Lean remain open. No application data changed.

Sources for the constructions include [Noohi, Foundations of Topological Stacks I](https://arxiv.org/abs/math/0503247), Williams, *Crossed Products of C*-Algebras*, chapter 2, and [Connes–Landi on isospectral deformation](https://arxiv.org/abs/math/0011194). The explicit test cases above fix the conventions used here.

## Reproduction

Run `python3 scripts/check_pilot_03.py` from the repository root. Use `--write` to refresh the marked matrix block after claim edits. The examples enumerate all 29 labeled topologies on a three-point set, test the signed commutation law and count finite shells. The general arguments above supply the proofs. The check also verifies eight model references and the R04 claim subjects and lanes.
