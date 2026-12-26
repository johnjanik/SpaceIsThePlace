# O21 · Solenoids, symbolic dynamics and ergodicity

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DY-IDs distinguish models of O21 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## DY04

**solenoids** · O21-004 · MSC2020 22C05 22D35 54F15

p-adic solenoid for a prime p · [T41](FAMILIES_31_45.md#t41) · [T04](FAMILIES_01_15.md#t04)

**Range.** In general let nⱼ ≥ 2 be integers and xⱼ₋₁=xⱼ^(nⱼ). The limit is a compact connected abelian group of dimension one. Its dual consists of the fractions a/(n₁⋯nⱼ) in ℚ, and up to isomorphism these duals are the noncyclic subgroups of ℚ. The rows hold with n₁⋯nⱼ in place of pʲ and lim ℤ/(n₁⋯nⱼ) in place of ℤₚ. For nⱼ=j+1 the dual is ℚ, and the limit is the solenoid 𝔸/ℚ of all primes. Two of these solenoids are homeomorphic exactly if they are isomorphic as topological groups, because the dual is also the first Čech cohomology group. This happens exactly if the total exponents of p in n₁n₂⋯, with values in ℕ ∪ {∞}, agree for all but finitely many primes p and are finite on both sides for the others. So 2,3,2,3,… and 6,6,… give the same solenoid, and 2,2,… and 3,3,… give different ones. Some authors call every compact group with a dense one-parameter subgroup solenoidal, which includes circle and tori. Inverse limits of other manifolds and of branched manifolds are defined in [DY23](OBJECTS_21_SYSTEMS.md#dy23). The table keeps nⱼ=p for one prime p.

| Principle | Model under review |
|---|---|
| Structure | Take the inverse limit of circles under z ↦ zᵖ. Write coordinates x₀,x₁,… with xⱼ=xⱼ₊₁ᵖ |
| Symmetry | Coordinatewise multiplication gives a compact abelian group. Translate by the one-parameter subgroup with coordinates exp(2πit/pʲ) |
| Dimension | Covering dimension one. Projection to the first circle has zero-dimensional fiber ℤₚ |
| Classification | The compact connected group is classified by its discrete Pontryagin dual ℤ[1/p] |
| Realization | The dense real orbit through the identity meets the fiber at integer times, with first return adding one in ℤₚ |

**G** A map into the limit is a compatible sequence of circle maps. **T** Characters of the stages form the direct system of integers under multiplication by p. **Cn** Translation acts unitarily on Haar L² with the characters as eigenvectors. **Sch** The inverse diagram retains every root choice.

**Check.** Returning to the identity requires t divisible by pʲ for all j, hence t=0. Every finite projected orbit is periodic. The full orbit has no positive period.

## DY05

**symbolic dynamical systems** · O21-005 · MSC2020 37B10 37B40

Full two-sided shift on q symbols, q ≥ 2 · [T41](FAMILIES_31_45.md#t41) · [T04](FAMILIES_01_15.md#t04)

**Range.** In general a symbolic dynamical system is a subshift, a closed set X ⊂ A^ℤ with σ(X)=X over a finite alphabet A. Maps are the continuous maps that commute with the shifts, and two subshifts are the same if they are topologically conjugate. [DY24](OBJECTS_21_SYSTEMS.md#dy24) defines them together with shifts of finite type, sofic shifts, one-sided shifts, countable alphabets and shifts over other groups. The ℤ-action, covering dimension zero, the itinerary and the limit over windows hold for every nonempty subshift. The counts qⁿ, the entropy log q and the Bernoulli measures belong to the full shift. The sequences in 0 and 1 without two adjacent ones have 2, 3 and 5 words of lengths 1, 2 and 3 and entropy log((1+√5)/2), and every Bernoulli measure that charges both symbols gives them measure zero. The table keeps the full shift on q ≥ 2 symbols.

| Principle | Model under review |
|---|---|
| Structure | Use the product topology on bi-infinite words and the shift sending x to the word with nth entry xₙ₊₁ |
| Symmetry | Translations of the index give a ℤ-action |
| Dimension | The phase space has covering dimension zero. Entropy log q is measured per iterate using natural logs |
| Classification | Use topological conjugacy. Entropy is an invariant and need not classify general subshifts |
| Realization | The itinerary relative to the coordinate-zero partition recovers the word |

**G** Finite-coordinate cylinders test continuous observations. **T** Independent copies of one single-site law give a shift-invariant Bernoulli measure. **Cn** The pullback acts on continuous functions. A Koopman Hilbert representation requires a measure. **Sch** Compatible finite windows determine a point by inverse limit.

**Check.** There are qⁿ words of length n and qⁿ points fixed by the nth iterate, including shorter periods. For q=2 the second iterate fixes four words, only two of least period two.

## DY06

**ergodic systems** · O21-006 · MSC2020 37A25 37A05 37A30 37A46

Irrational circle rotation with Lebesgue probability · [T41](FAMILIES_31_45.md#t41) · [T11](FAMILIES_01_15.md#t11)

**Range.** In general (X,μ) is a σ-finite measure space with μ ≠ 0 and T: X → X is measurable. T preserves μ if μ(T⁻¹A)=μ(A) for every measurable A. It is nonsingular if μ(T⁻¹A)=0 exactly when μ(A)=0. For measurable flows and measurable actions of a locally compact second countable group on a standard Borel space this is asked of every group element. The system is ergodic if every measurable A that differs from T⁻¹A, or from each gA, by a null set has μ(A)=0 or μ(X∖A)=0. Equivalently every invariant bounded measurable function is constant almost everywhere. A map φ to (Y,ν) commutes with the actions almost everywhere and satisfies μ(φ⁻¹B)=ν(B), or for nonsingular systems μ(φ⁻¹B)=0 exactly when ν(B)=0. Systems are the same if φ has an inverse modulo null sets. If an ergodic T preserves an infinite μ, the only invariant vector in L² is 0. The converse fails for n ↦ n+1 on two copies of ℤ. The odometer on {0,1}^ℕ with the product of the weights 1/3, 2/3 is ergodic and nonsingular without an equivalent σ-finite invariant measure. The table keeps one rotation with an invariant probability.

| Principle | Model under review |
|---|---|
| Structure | Rotate ℝ/ℤ by irrational α and retain normalized Lebesgue measure |
| Symmetry | The generated ℤ-action preserves this probability |
| Dimension | The circle has topological dimension one. The invariant part of complex L² has Hilbert dimension one |
| Classification | Ergodicity means invariant measurable sets have measure zero or one modulo null sets. Compare by measure-preserving conjugacy modulo null sets |
| Realization | The first return of [DY01](OBJECTS_21_FLOWS.md#dy01) on the vertical circle realizes this map |

**G** Invariant indicators test ergodicity. **T** Fourier characters multiply by adding frequencies. **Cn** The Koopman operator f ↦ f ∘ R has eigenvalues exp(2πikα) in the Fourier basis. **Sch** [OS09](OBJECTS_20_FACTORS.md#os09) passes to the measured action groupoid and its von Neumann algebra, and [OS22](OBJECTS_20_FACTORS.md#os22) does so for every nonsingular action of a locally compact second countable group.

**Check.** Only k=0 has eigenvalue one. The first nonconstant character has zero mean but its autocorrelation has modulus one for every iterate, so the system is ergodic without being mixing.

**Comparison.** The return map of DY04 on ℤₚ is an odometer. In DY05 finite windows describe points but truncating a window does not give an autonomous shift on that window. Record whether transition maps respect the dynamics before taking a limit of systems.

**Sources.** Hewitt and Ross, *Abstract Harmonic Analysis* I, Walters, *An Introduction to Ergodic Theory*, and Lind and Marcus, *An Introduction to Symbolic Dynamics and Coding*. For the distinct all-primes solenoid see [Adelic solenoid I](https://arxiv.org/abs/1603.05676), and for the homeomorphism classes of solenoids Aarts and Fokkink, *The classification of solenoids* (1991). Nonsingular maps and infinite measures are treated in Aaronson, *An Introduction to Infinite Ergodic Theory* (1997), and Danilenko and Silva, [Ergodic theory: nonsingular transformations](https://arxiv.org/abs/0803.2424).

## DY23

**solenoids** · O21-004 · MSC2020 37D20 37B45 54F15 37C70

Solenoids of expanding maps and of towers of coverings · [T41](FAMILIES_31_45.md#t41) · [T04](FAMILIES_01_15.md#t04) · [T25](FAMILIES_16_30.md#t25)

| Principle | Model under review |
|---|---|
| Structure | K is a compact branched n-manifold of class Cʳ without boundary in the sense of Williams, see [L24](OBJECTS_04_MANIFOLDS.md#l24), n ≥ 1, r ≥ 1, and g: K → K is an immersion of class Cʳ with three properties. It expands: ‖Dgᵏ(v)‖ ≥ cλᵏ‖v‖ on TK for some c > 0, λ > 1 and all k ≥ 0. Every point of K is nonwandering for g. It flattens: every point has a neighborhood N and a j ≥ 1 with gʲ(N) inside a subset of K that is diffeomorphic to an open n-disk. The solenoid is Σ = {(x₀,x₁,…) : g(xⱼ₊₁)=xⱼ} with the shift h(x₀,x₁,…) = (g(x₀),x₀,x₁,…) |
| Symmetry | h is a homeomorphism with inverse (x₀,x₁,…) ↦ (x₁,x₂,…). It expands the path components of Σ, called leaves, and contracts the fibers of x ↦ x₀. A continuous a: K → K′ with a∘g = g′∘a induces a map Σ → Σ′ that commutes with the shifts |
| Dimension | Covering dimension n. Every point of Σ has a neighborhood homeomorphic to an n-disk times a Cantor set. In the topology of these disks, which is finer than that of Σ, every leaf is homeomorphic to ℝⁿ |
| Classification | (Σ,h) and (Σ′,h′) are conjugate exactly if g and g′ are shift equivalent, that is, if there are m ≥ 1 and continuous a: K → K′, b: K′ → K with a∘g = g′∘a, b∘g′ = g∘b, b∘a = gᵐ and a∘b = g′ᵐ |
| Realization | Every (Σ,h) is conjugate to a diffeomorphism restricted to an expanding attractor, a hyperbolic attractor whose dimension is that of its unstable leaves. Conversely every expanding attractor with a stable foliation of class C¹ arises in this way. For K = S¹ and g(z)=z² the map (z,w) ↦ (z²,w/4+z/2) of S¹ × D² into itself has an attractor conjugate to (Σ,h) |

**G** Maps T → Σ are the sequences of maps T → K that are compatible under g. The points with hᵏ(x)=x correspond by x ↦ x₀ to the points with gᵏ(x₀)=x₀. **T** The Čech cohomology of Σ is the direct limit of that of K under g∗. For g(z)=zᵐ on the circle, m ≥ 2, H¹ is ℤ[1/m], the dual of the group Σ of [DY04](OBJECTS_21_SYSTEMS.md#dy04). **Cn** If n = 1 and K is orientable, the leaves are the orbits of a flow, because x ↦ x₀ is an immersion on every leaf. Then C(Σ) ⋊ ℝ is Morita equivalent to C(Z) ⋊ ℤ for the first return map of a Cantor set Z that is transverse to the leaves and meets all of them. For general n the leaves give a groupoid with a C∗-algebra. **Sch** Every finite covering of Σ is pulled back from a finite covering of K along some x ↦ xⱼ.

**Towers of coverings.** The second class needs no self-map. Let M₀ ← M₁ ← M₂ ← … be finite coverings of degree at least two between closed connected n-manifolds, n ≥ 1. The limit is again locally an n-disk times a Cantor set. If all composites Mⱼ → M₀ are regular, it is a principal bundle over M₀ whose group is the profinite group lim π₁(M₀)/π₁(Mⱼ), and homeomorphisms act transitively on it. In general they need not. For n = 1 the limits are the solenoids of [DY04](OBJECTS_21_SYSTEMS.md#dy04).

**Comparison.** Both classes consist of solenoidal manifolds, the compact metrizable spaces that are locally an n-disk times a Cantor set. The hull of [NQ12](OBJECTS_19_DYNAMICS.md#nq12) is one with n = 2, and S¹ times a Cantor set is one in neither class. If K is a closed connected manifold, then g is a covering and Σ lies in both classes. Neither class contains the other. The solenoid of all primes has H¹ = ℚ. By flattening, H¹ of a solenoid of the first class is the direct limit of a finitely generated group under one endomorphism, and ℚ is no such limit. The solenoid in the Check has H¹ = ℤ², and a tower of circles has H¹ of rank one.

**Evidence.** Williams, [Expanding attractors](https://www.numdam.org/item/PMIHES_1974__43__169_0/) (1974), for the axioms, the local product structure, the realization by attractors and shift equivalence, after his *Classification of one dimensional attractors* (1970). For stable foliations of class C⁰ see Bothe, *Expanding attractors with stable foliations of class C⁰* (1992). For n = 1 see also Yi, [Canonical symbolic dynamics for one-dimensional generalized solenoids](https://arxiv.org/abs/math/9911143) (2001). For towers see McCord, *Inverse limit sequences with covering maps* (1965), Schori, *Inverse limits and homogeneity* (1966), with a limit that is not homogeneous, and Fokkink and Oversteegen, *Homogeneous weak solenoids* (2002). For solenoidal manifolds see Verjovsky, [Low-dimensional solenoidal manifolds](https://arxiv.org/abs/2203.10032) (2022), and for hulls of tilings Anderson and Putnam, *Topological invariants for substitution tilings and their associated C∗-algebras* (1998).

**Loss.** The space Σ without h forgets g. Every second coordinate determines the others, so g and g² have the same Σ. For g(z)=z² the shift h fixes one point and h² fixes three. The pair (Σ,h) determines (K,g) only up to shift equivalence.

**Check.** Let K consist of two circles a and b that touch at one point v, so that both enter v on one side and leave it on the other, and let g stretch a over the path aab and b over ab. Near v both incoming arcs are sent to the end of b and both outgoing arcs to the beginning of a, so g flattens with j = 1. H¹(Σ;ℤ) is the direct limit of ℤ² under the matrix ((2,1),(1,1)) of determinant one, hence ℤ². A compact connected group of dimension one has H¹ of rank one, so Σ carries no structure of a topological group. The map a ↦ ab, b ↦ a expands too, but the two incoming arcs at v are exchanged forever, so it does not flatten. In its inverse limit two arcs enter the point (v,v,…) and one leaves it, so near this point the limit is no interval times a Cantor set.

## DY24

**symbolic dynamical systems** · O21-005 · MSC2020 37B10 37B51 37B40

Subshifts, with shifts of finite type and sofic shifts · [T41](FAMILIES_31_45.md#t41) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | A is a finite set with the discrete topology and σ(x)ₙ = xₙ₊₁ on A^ℤ. A subshift is a closed X ⊂ A^ℤ with σ(X)=X. Equivalently X consists of the sequences in which no word from a set F of finite words occurs. X is of finite type if a finite F suffices, and sofic if it is the image of a subshift of finite type under a morphism |
| Symmetry | Morphisms X → Y are the continuous maps that commute with σ. They are the block codes φ(x)ₙ = Φ(xₙ₋ₘ,…,xₙ₊ₘ). The automorphisms form a countable group that contains the powers of σ |
| Dimension | Covering dimension zero if X is nonempty. The entropy is lim (1/n) log #Bₙ(X) for the set Bₙ(X) of words of length n in X. The edge shift X_M of a square matrix M with entries in ℕ = {0,1,2,…} consists of the two-sided infinite paths in the graph with Mᵢⱼ edges from i to j. Its entropy is the logarithm of the spectral radius of M, and σⁿ fixes tr(Mⁿ) of its points |
| Classification | Topological conjugacy, an invertible morphism. It preserves finite type and soficity. Every shift of finite type is conjugate to some X_M, and X_M and X_N are conjugate exactly if a chain of steps RS → SR with rectangular matrices over ℕ joins M to N. Entropy and numbers of periodic points are weaker, see the Check |
| Realization | A homeomorphism T of a compact metrizable totally disconnected space is conjugate to a subshift exactly if it is expansive: for some ε > 0 any two points x ≠ y have d(Tⁿx,Tⁿy) > ε for some n ∈ ℤ. The itinerary in a partition into clopen sets of diameter at most ε is the conjugacy |

**G** For a homeomorphism T of a space Y, equivariant maps Y → A^ℤ are the continuous maps Y → A, that is the partitions of Y into clopen sets labeled by A. They land in X exactly if no itinerary contains a word of F. **T** The product X_M × X_N is the edge shift of the Kronecker product of M and N, and the traces multiply. **Cn** The shift gives the crossed product C(X) ⋊ ℤ. For an irreducible M over {0,1} that is no permutation matrix, Cuntz and Krieger attach to M a simple C∗-algebra with K₀ = coker(1−Mᵗ). **Sch** X is the limit of the finite sets of its words on the windows [−m,m], hence a profinite set. The shift acts on the limit and on no single window.

**One-sided shifts.** These are the closed X ⊂ A^ℕ with σ(X) ⊂ X, and many authors ask σ(X)=X. The map σ is continuous with at most #A preimages of every point. If σ(X)=X, the two-sided subshift with the same words is the natural extension of X. It has the same entropy and the same number of points fixed by σⁿ. Conjugacy of one-sided shifts is finer than that of their natural extensions. The edge shifts of ((1,1),(1,1)) and of ((1,0,1),(1,0,1),(0,1,1)) are conjugate as two-sided shifts. As one-sided shifts they are not, since every point has two preimages in the first, and in the second there are points with one, two and three.

**Countable alphabets.** For an infinite countable discrete A the closed X ⊂ A^ℤ with σ(X)=X are Polish and in general not locally compact. Morphisms are again the continuous maps that commute with σ. The block codes are the uniformly continuous ones among them, and φ(x)ₙ = x_{n+xₙ} on ℕ^ℤ is no block code. For an irreducible matrix M over {0,1} with countably many rows the Markov shift X_M is locally compact exactly if every row and every column has finitely many ones.

**Other groups.** For a countable group G put (gx)(h) = x(hg) on A^G. A subshift is a closed invariant subset, and it is of finite type if a finite window and a set of patterns allowed in all its translates define it. A nonempty shift of finite type over ℤ has a periodic point. Over ℤᵈ with d ≥ 2 there are nonempty ones without a finite orbit, and no algorithm decides from the patterns whether the shift is empty.

**Substitutions.** A substitution s replaces letters by words. Its subshift consists of the sequences all of whose finite words occur in words sᵏ(a) with a ∈ A. For a ↦ aab, b ↦ ab it is minimal and infinite, so it has no periodic point and is not sofic. Its suspension by a roof that depends on x₀ only is homeomorphic to the solenoid in the Check of [DY23](OBJECTS_21_SYSTEMS.md#dy23).

**Evidence.** Lind and Marcus, *An Introduction to Symbolic Dynamics and Coding*, and Kitchens, *Symbolic Dynamics* (1998), for one-sided and countable state shifts. Hedlund, *Endomorphisms and automorphisms of the shift dynamical system* (1969), for block codes. Williams, *Classification of subshifts of finite type* (1973), for the chains RS → SR. Kim and Roush, [The Williams conjecture is false for irreducible subshifts](https://arxiv.org/abs/math/9907095) (1999), for the last sentence under Loss. Cuntz and Krieger, *A class of C∗-algebras and topological Markov chains* (1980), and for K₀ Cuntz, *A class of C∗-algebras and topological Markov chains II* (1981). Berger, *The undecidability of the domino problem* (1966), for ℤ².

**Loss.** Conjugacy forgets the alphabet and the set F. Shift equivalence of M and N, that is RM=NR, MS=SN, SR=Mᵐ and RS=Nᵐ for some m ≥ 1 and matrices R, S over ℕ, follows from conjugacy and is decidable. It does not imply conjugacy, even for irreducible matrices.

**Check.** Let X be the set of sequences in 0 and 1 without the word 11, and let Y be the even shift, in which every block of zeros between two ones has even length. The numbers of words of lengths 1 to 5 are 2, 3, 5, 8, 13 for X and 2, 4, 7, 12, 20 for Y. The block code 00 ↦ 1, 01 ↦ 0, 10 ↦ 0 maps X onto Y, so Y is sofic. Y is not of finite type, because 10ᵐ and 0ᵐ1 occur for every m and 10ᵐ1 does not occur for odd m. Both have entropy log((1+√5)/2), but σ fixes one point of X and two of Y. Equal numbers of periodic points do not suffice either: σⁿ fixes 5ⁿ+1 points for M = ((3,4),(1,3)) and for N = ((3,2),(2,3)), while the conjugacy invariant coker(1−M) is ℤ for the first and ℤ ⊕ ℤ/2 for the second.
