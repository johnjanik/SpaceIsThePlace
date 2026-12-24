# R09b · Changes · Outside the reviews

[Packet](r-09b.md) · [Ledger](r-09b-ledger.md) · [Coverage matrix](../../COVERAGE_MATRIX.md)

Each entry gives the earlier words, the reason and a check, then the words that now stand in the review. A Range line stands above the table of its review, gives the general definition and has no earlier words.

## Q01 · Topology and lifting problems

- [Q01 · Topology and lifting problems](../../CLASSIFIERS_01_TOPOLOGY.md) hypothesis · “For principal bundles take a Lie group G and numerable locally trivial bundles.” · No statement about principal bundles on the page uses a Lie group. *Check:* The classification by [X,BG] is proved for Milnor's bundle of an arbitrary topological group. Lie groups, discrete groups and homeomorphism groups are cases. Source: Milnor, Construction of Universal Bundles II, 1956; Dold, Partitions of Unity in the Theory of Fibrations, 1963.
  Now: “For principal bundles take any topological group G and numerable locally trivial bundles.”
- [Q01 · Topology and lifting problems](../../CLASSIFIERS_01_TOPOLOGY.md) source · “See Milnor, *Construction of Universal Bundles II*, and Lawson and Michelsohn, *Spin Geometry*, chapter II.” · The general statement needs its sources. *Check:* tom Dieck's Theorem 14.4.1 gives the classification of numerable bundles and 14.4.12 the criterion by contractibility, as cited in later papers. Source: Dold, Partitions of Unity in the Theory of Fibrations, 1963; tom Dieck, Algebraic Topology, 2008.
  Now: “See Milnor, *Construction of Universal Bundles II*, Dold, *Partitions of Unity in the Theory of Fibrations* (1963), and tom Dieck, *Algebraic Topology* (2008), §14.4, for numerable bundles of a topological group, and Lawson and Michelsohn, *Spin Geometry*, chapter II.”

## Q02 · Frame reductions and metric signatures

- [Q02 · Frame reductions and metric signatures](../../CLASSIFIERS_02_FRAMES.md) source · “Milnor and Stasheff, *Characteristic Classes*, and Berger,” · The page names no source for indefinite metrics. *Check:* Chapter 5 shows that a compact manifold has a Lorentz metric exactly if its Euler characteristic is zero. This agrees with the Check of SG03: S² has Euler characteristic two, the torus zero. Source: O’Neill, Semi-Riemannian Geometry (1983), chapter 5.
  Now: “Milnor and Stasheff, *Characteristic Classes*, O’Neill, *Semi-Riemannian Geometry*, chapter 5, for Lorentz signature, and Berger,”

## P21–P23 and P25 · Locales, frames and formal spaces

- [P21–P23 and P25 · Locales, frames and formal spaces](../../OBJECTS_02_LOCALES.md) reference · “# P21–P23 · Locales, frames and formal spaces” · The page holds the section P25 as well. *Check:* The title lists the sections of the page, as on the page of P08 to P10 and P24.
  Now: “# P21–P23 and P25 · Locales, frames and formal spaces”

## D04–D06 · Representing spaces and Postnikov towers

- [D04–D06 · Representing spaces and Postnikov towers](../../OBJECTS_03_CLASSIFIERS.md) source · “For spaces with nontrivial fundamental group the action on higher homotopy groups may require local coefficients.” · The general statement in the Range of D06 needs a source. *Check:* For ℝP² the group H³(ℝP^∞,ℤ) is zero while the tower does not split, so constant coefficients cannot describe the stage. Source: Robinson, Moore–Postnikov systems for non-simple fibrations, 1972; Hatcher, Algebraic Topology, 2002.
  Now: “For spaces with nontrivial fundamental group the k-invariants have local coefficients, see Robinson, *Moore–Postnikov systems for non-simple fibrations* (1972). Hatcher's Theorem 4.69 says when a tower of principal fibrations exists.”

## D07–D09 · Spectra, infinite loop spaces and higher groupoids

- [D07–D09 · Spectra, infinite loop spaces and higher groupoids](../../OBJECTS_03_STABLE.md) source · “and [*Kerodon*, §3.1.5](https://kerodon.net/tag/00TR).” · The statement of D09 on realization and singular complex had no source. *Check:* The two natural maps are the unit and the counit of the adjunction, so both functors become inverse equivalences after localization. Source: Lurie, Kerodon, §3.6; Goerss and Jardine, Simplicial Homotopy Theory, 1999, Chapter I.
  Now: “and *Kerodon*, [§3.1.5](https://kerodon.net/tag/00TR) for the homotopy category of Kan complexes and [§3.6](https://kerodon.net/tag/012Y) for the comparison with topological spaces. There Theorem 3.6.4.1 of Milnor says that S → Sing|S| is a weak homotopy equivalence for every simplicial set S, and Corollary 3.6.4.2 that |Sing(Y)| → Y is one for every space Y.”

## L17–L22 · Bundles and connections

- [L17–L22 · Bundles and connections](../../OBJECTS_04_BUNDLES.md) source · “and Kobayashi–Nomizu, *Foundations of Differential Geometry* I, Ch. II.” · The wider definitions of L17 and L22 and the added sentence of L18 need sources. *Check:* The abstract of del Hoyo states the existence of complete connections, and that of Müller and Wockel states both comparison theorems. Source: del Hoyo, Complete connections on fiber bundles, 2016; Müller and Wockel, Equivalences of smooth and continuous principal bundles with infinite-dimensional structure group, 2009.
  Now: “and Kobayashi–Nomizu, *Foundations of Differential Geometry* I, Ch. II. Steenrod, *The Topology of Fibre Bundles* (1951), treats topological bundles with structure group. For connections without structure group see Ehresmann, *Les connexions infinitésimales dans un espace fibré différentiable* (1950), Kolář, Michor and Slovák, *Natural Operations in Differential Geometry* (1993), and del Hoyo, [Complete connections on fiber bundles](https://arxiv.org/abs/1512.03847), who proves that every smooth fiber bundle has a complete one. Müller and Wockel, [Equivalences of smooth and continuous principal bundles with infinite-dimensional structure group](https://arxiv.org/abs/math/0604142), compare smooth and continuous principal bundles.”

## L13–L16 · Orbifolds, foliations and leaves

- [L13–L16 · Orbifolds, foliations and leaves](../../OBJECTS_04_FOLIATIONS.md) source · “and Calegari, [§3.1, Reeb components](https://arxiv.org/pdf/math/0210148).” · The flat boundary holonomy of L16 and the wide definition of L13 had no source. *Check:* A one-sided holonomy germ h at the torus leaf glues smoothly with the identity on the other side exactly when h′(0) = 1 and all higher derivatives vanish at 0. On S³ each generator of the fundamental group of the torus has trivial holonomy on one side, so both sides must be flat. Source: Horiuchi and Mitsumatsu, Reeb components with complex leaves and their symmetries I, 2016; Moerdijk, Orbifolds as groupoids: an introduction, 2002.
  Now: “and Calegari, [§3.1, Reeb components](https://arxiv.org/pdf/math/0210148). Álvarez López, Kordyukov and Leichtnam, [Simple foliated flows](https://arxiv.org/abs/1906.06753), glue two Reeb components with meridian and longitude exchanged. The result is a smooth foliation when the holonomy of both at the boundary leaf is infinitely tangent to the identity, which L16 requires. Horiuchi and Mitsumatsu, [Reeb components with complex leaves and their symmetries I](https://arxiv.org/abs/1605.08977), study Reeb components with this holonomy. For ineffective orbifolds see Moerdijk, [Orbifolds as groupoids: an introduction](https://arxiv.org/abs/math/0203100), Henriques and Metzler, [Presentations of noneffective orbifolds](https://arxiv.org/abs/math/0302182), and Adem, Leida and Ruan, *Orbifolds and Stringy Topology* (2007). Watts, [The Differential Structure of an Orbifold](https://arxiv.org/abs/1503.01740), recovers an effective orbifold from the smooth functions on its quotient space.”

## L01–L06 and L23 · Manifolds, branching and topology change

- [L01–L06 and L23 · Manifolds, branching and topology change](../../OBJECTS_04_MANIFOLDS.md) source · “McCabe, [The Topology of Branching Universes](https://arxiv.org/abs/gr-qc/0505150), and Milnor, *Morse Theory*, §§2–3. L05, L06 and L23 are scoped examples rather than a classification of physical histories.” · The criterion for Lorentzian metrics, collars and non-Hausdorff smooth structures had no source on the page. *Check:* Reinhart's Euler number condition and Geroch's theorem give the two statements of L23 on metrics, and Borde restates both. Source: Reinhart, Cobordism and the Euler number, 1963; Geroch, Topology in General Relativity, 1967; Brown, Locally flat imbeddings of topological manifolds, 1962.
  Now: “McCabe, [The Topology of Branching Universes](https://arxiv.org/abs/gr-qc/0505150), and Milnor, *Morse Theory*, §§2–3. On boundaries and collars see Brown, *Locally flat imbeddings of topological manifolds* (1962). On non-Hausdorff manifolds see Haefliger and Reeb, *Variétés (non séparées) à une dimension et structures feuilletées du plan* (1957), Lysynskyi and Maksymenko, [Classification of differentiable structures on the non-Hausdorff line with two origins](https://arxiv.org/abs/2406.09576), and Hájíček, *Causality in non-Hausdorff space-times* (1971). On Lorentzian metrics on cobordisms see Reinhart, *Cobordism and the Euler number* (1963), Geroch, *Topology in General Relativity* (1967), and Borde, [Topology Change in Classical General Relativity](https://arxiv.org/abs/gr-qc/9406053). The tables of L05, L06 and L23 are scoped examples rather than a classification of physical histories.”

## L07–L12 · Generalized smooth, super and graded structures

- [L07–L12 · Generalized smooth, super and graded structures](../../OBJECTS_04_SMOOTH.md) source · “L09 and L11 specify conventions because usage varies.” · L10 and L11 had no source, and the wider definitions of L09, L11 and L12 need theirs. *Check:* The cited papers define supermanifolds, graded manifolds with degrees of both signs and Q-manifolds as the reviews state them. Source: Kostant, Graded manifolds, graded Lie theory, and prequantization, 1977; Kotov and Salnikov, The category of ℤ-graded manifolds: what happens if you do not stay positive, 2024.
  Now: “On the ringed spaces of L09 see Spallek, *Differenzierbare Räume* (1969). Mostow, *The differentiable space structures of Milnor classifying spaces, simplicial complexes, and geometric realizations* (1979), compares his definition with those of Chen and of J. W. Smith, *The de Rham theorem for general spaces* (1966). For Chen's plots see Baez and Hoffnung, [Convenient Categories of Smooth Spaces](https://arxiv.org/abs/0807.1704), and Stacey, [Comparative Smootheology](https://arxiv.org/abs/0802.2225). For supermanifolds see Kostant, *Graded manifolds, graded Lie theory, and prequantization* (1977), Leites, *Introduction to the theory of supermanifolds* (1980), and Varadarajan, *Supersymmetry for Mathematicians* (2004). For graded manifolds with degrees of both signs see Kotov and Salnikov, [The category of ℤ-graded manifolds](https://arxiv.org/abs/2108.13496), and Vysoký, [Global theory of graded manifolds](https://arxiv.org/abs/2105.02534). For Q-manifolds see Alexandrov, Kontsevich, Schwarz and Zaboronsky, [The Geometry of the Master Equation and Topological Quantum Field Theory](https://arxiv.org/abs/hep-th/9502010). L09 and L11 specify conventions because usage varies.”

## N23–N25, N28 and N30 · Courant, generalized and exceptional geometry

- [N23–N25, N28 and N30 · Courant, generalized and exceptional geometry](../../OBJECTS_08_GENERALIZED.md) wording · “# N23–N25 and N28 · Courant, generalized and exceptional geometry” · The page also holds N30. *Check:* The heading lists the IDs of the page. Source: Page heading.
  Now: “# N23–N25, N28 and N30 · Courant, generalized and exceptional geometry”
- [N23–N25, N28 and N30 · Courant, generalized and exceptional geometry](../../OBJECTS_08_GENERALIZED.md) source · “In N28 the sign of the first structure is reversed” · The general definition of N23 and the twisted structures need their sources. *Check:* The titles and years were compared with search results. Ševera classifies exact Courant algebroids by a class in H³(M,ℝ). Source: Liu, Weinstein and Xu (1997). Uchino (2002). Ševera (arXiv 1707.00265). Gualtieri (arXiv 1007.3485).
  Now: “For the axioms and the exact case see Liu–Weinstein–Xu, [Manin triples for Lie bialgebroids](https://arxiv.org/abs/dg-ga/9508013), Uchino, [Remarks on the definition of a Courant algebroid](https://arxiv.org/abs/math/0204010), and Ševera, [Letters to Alan Weinstein about Courant algebroids](https://arxiv.org/abs/1707.00265). For the twisted pairs of N28 see Gualtieri, [Generalized Kähler geometry](https://arxiv.org/abs/1007.3485). In N28 the sign of the first structure is reversed”

## N07–N12 and N29 · Hermitian and special unitary structures

- [N07–N12 and N29 · Hermitian and special unitary structures](../../OBJECTS_08_HERMITIAN.md) wording · “# N07–N12 · Hermitian and special unitary structures” · The page also holds N29. *Check:* The heading lists the IDs of the page. Source: Page heading.
  Now: “# N07–N12 and N29 · Hermitian and special unitary structures”

## N13–N16 and N27 · Cones and exceptional holonomy

- [N13–N16 and N27 · Cones and exceptional holonomy](../../OBJECTS_08_HOLONOMY.md) reference · “See Boyer–Galicki, *Sasakian Geometry*, the [cone definition of 3-Sasakian geometry](https://arxiv.org/pdf/1204.1630), and Joyce,” · The old link leads to a paper on Sasaki-extremal metrics that states the definition in passing, under a title that differs from the link text. The survey has 3-Sasakian manifolds as its subject. *Check:* The survey takes a Riemannian manifold as 3-Sasakian if its metric cone is hyperkähler, so the base has dimension 4n+3. This agrees with the cone dimension 4m and base dimension 4m−1 in N15. Source: Boyer and Galicki, 3-Sasakian manifolds (Surveys in Differential Geometry, 1999).
  Now: “See Boyer–Galicki, *Sasakian Geometry*, their survey [3-Sasakian manifolds](https://arxiv.org/abs/hep-th/9810250) for the definition by a hyperkähler metric cone, and Joyce,”

## N17–N22 · Poisson brackets, orbits and integration

- [N17–N22 · Poisson brackets, orbits and integration](../../OBJECTS_08_POISSON.md) source · “Courant uses the skew-symmetric bracket.” · N21 and the twisted structures of N18 had no source. *Check:* The contents of chapter 1, Geometry of Coadjoint Orbits, list the symplectic structure with the Poisson approach and the integrality condition. Source: Kirillov, Lectures on the Orbit Method (2004), chapter 1. Ševera and Weinstein, Poisson geometry with a 3-form background (2001).
  Now: “For the twist by a closed three-form see Ševera–Weinstein, [Poisson geometry with a 3-form background](https://arxiv.org/abs/math/0107133). For the symplectic form on coadjoint orbits, their place as symplectic leaves and the integrality condition see Kirillov, *Lectures on the Orbit Method*, chapter 1. Courant uses the skew-symmetric bracket.”

## V06 · Cone points and quotient data

- [V06 · Cone points and quotient data](../../OBJECTS_09_QUOTIENTS.md) source · “For the stack model see Moerdijk,” · The Range line of V06 covers quotients of any surface and names a bad orbifold. *Check:* Scott lists the bad two-dimensional orbifolds without boundary: the sphere with one cone point and the sphere with two cone points of different orders. Source: Scott, The geometries of 3-manifolds (1983).
  Now: “For cone points on quotients of surfaces and for the sphere with one cone point see Scott, *The geometries of 3-manifolds* (1983), the section on two-dimensional orbifolds. For the stack model see Moerdijk,”

## V04–V05 · Singular varieties and differentiable stratifications

- [V04–V05 · Singular varieties and differentiable stratifications](../../OBJECTS_09_SINGULARITIES.md) source · “The chosen reduced convention excludes nilpotent thickenings.” · The Range lines of V04 and V05 need their sources, and the last sentence should speak of the table only. *Check:* Definition 48 asks for a differentiable space with a stratification whose strata are embedded. The text after it identifies the reduced case with smooth structures given by singular charts. Source: Crainic and Mestre, Orbispaces as differentiable stratified spaces, Lett. Math. Phys. 108 (2018). Hartshorne, Algebraic Geometry (1977).
  Now: “For a regular point that is not smooth over a nonperfect field see Exercise III.10.1 of Hartshorne’s book. For the definition with nilpotents see Crainic and Mestre, [Orbispaces as differentiable stratified spaces](https://doi.org/10.1007/s11005-017-1011-6) (2018), Definition 48. The table of V05 takes the reduced case and excludes nilpotent thickenings.”

## V01–V03 and V07 · Strata, pseudomanifolds and links

- [V01–V03 and V07 · Strata, pseudomanifolds and links](../../OBJECTS_09_STRATA.md) wording · “# V01–V03 · Strata, pseudomanifolds and links” · The page also holds V07. *Check:* The heading lists the IDs of the page. Source: Page heading.
  Now: “# V01–V03 and V07 · Strata, pseudomanifolds and links”
- [V01–V03 and V07 · Strata, pseudomanifolds and links](../../OBJECTS_09_STRATA.md) source · “The chart model uses topological cones.” · The Range lines of V02 and V03 need their sources. *Check:* Goresky and MacPherson show that intersection homology does not depend on the stratification, so a stratification only has to exist. Papers on constructible sheaves cite Appendix A.5 for the chart Z × C(L). Source: Goresky and MacPherson, Intersection homology II (1983). Friedman and McClure, Cup and cap products in intersection (co)homology (2013). Lurie, Higher Algebra, Appendix A.5.
  Now: “For pseudomanifolds without a chosen stratification see Goresky–MacPherson, *Intersection homology II* (1983), and for boundaries Friedman–McClure, [Cup and cap products in intersection (co)homology](https://arxiv.org/abs/1106.4799). For conical charts with an arbitrary factor see Lurie, *Higher Algebra*, Appendix A.5. The chart model uses topological cones.”
