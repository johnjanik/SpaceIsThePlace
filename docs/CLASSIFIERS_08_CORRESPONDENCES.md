# Q08 · Mirror symmetry, string dualities and dual groups

[Coverage](COVERAGE_MATRIX.md#physics-theories-and-structures) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Two arrows may use similar formulas and still have different mathematical status. Each scope label applies only to the comparison stated here. A consistency check of an involution cannot establish equivalence of complete theories.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## PH30

**Mirror symmetry — Symplectic and complex algebraic geometry** · Q08-030 · MSC2020 53D37 14J33 18G70

Homological mirror symmetry for an elliptic curve and its mirror torus · [T18](FAMILIES_16_30.md#t18) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Fix compatible complex and complexified symplectic parameters |
| Symmetry | Translations and flat local systems enter the dictionary |
| Dimension | The elliptic curve has complex dimension one and the torus real dimension two |
| Classification | Compare the bounded derived category of coherent sheaves with the corresponding enlarged Fukaya category |
| Realization | Floer morphisms match algebraic morphism spaces |

**G** Vary objects on each side. **T** Track composition beyond dimensions. **Cn** No unitary transform is asserted. **Sch** Use the category conventions of Polishchuk and Zaslow.

**Scope.** Theorem. In their elliptic-curve model there is a categorical equivalence with a quasi-inverse up to isomorphism. See [PH17](CLASSIFIERS_08_GRAVITY.md#ph17).

**Loss.** A match of object counts or ranks does not verify composition.

**Check.** The structure sheaf maps to a skyscraper sheaf at a point with one-dimensional Hom. Horizontal and vertical mirror circles meet once, giving one Floer generator.

## PH31

**T-duality — Related string backgrounds** · Q08-031 · MSC2020 81T30 81T33

Free closed-string compact boson on a circle of radius R with α′ positive · [T23](FAMILIES_16_30.md#t23) · [T37](FAMILIES_31_45.md#t37)

| Principle | Physics review |
|---|---|
| Structure | Label states by integer momentum n and winding w |
| Symmetry | Exchange n and w while replacing R by α′/R |
| Dimension | Compact dimension stays one |
| Classification | Use p_L and p_R equal to n/R plus and minus wR/α′ respectively |
| Realization | Right-moving oscillators reflect |

**G** Vary R above zero. **T** Track left and right sectors. **Cn** Compare paired spectra. **Sch** Keep the charge lattice.

**Scope.** Theorem. The free compact-boson transformation preserves the spectrum and squares to the identity with this convention.

**Loss.** Dropping winding destroys the symmetry. General backgrounds need additional conditions.

**Check.** Substitution fixes p_L and negates p_R. The radius √α′ is fixed.

## PH32

**S-duality — Strong/weak coupling regimes** · Q08-032 · MSC2020 81T13 81T60 81T35

Montonen–Olive comparison for four-dimensional N = 4 supersymmetric Yang–Mills with simply laced algebra · [T23](FAMILIES_16_30.md#t23) · [T37](FAMILIES_31_45.md#t37)

| Principle | Physics review |
|---|---|
| Structure | Record gauge group, line lattice, discrete data and complex coupling τ |
| Symmetry | Exchange electric and magnetic charges and dualize the group |
| Dimension | Four-dimensional coupling is distinct from the complex structure parameter of an auxiliary torus even when identified by compactification |
| Classification | Compare theories with compatible choices of global form |
| Realization | The six-dimensional (2,0) construction on a torus motivates cycle exchange |

**G** Vary couplings. **T** Weights exchange with coweights. **Cn** Track line operators. **Sch** Twisting and compactifying enter [LI10](CLASSIFIERS_07_DUALITIES.md#li10).

**Scope.** Physical prediction. S acts by τ ↦ −1/τ and (e,m) ↦ (−m,e) in the chosen conventions. The inverse reverses the charge rotation.

**Loss.** The coupling alone forgets charge conjugation and global form.

**Check.** S twice fixes τ but sends (e,m) to (−e,−m). At τ = i the coupling is already fixed by S.

## PH33

**AdS/CFT — Bulk gravity and boundary conformal theory** · Q08-033 · MSC2020 81T35 83E05 81T60

Type IIB on AdS₅ × S⁵ with flux N and the four-dimensional N = 4 gauge theory · [T14](FAMILIES_01_15.md#t14) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

| Principle | Physics review |
|---|---|
| Structure | Choose boundary conditions and the interacting SU(N) sector in the standard example |
| Symmetry | SO(4,2) and SO(6) match conformal and R-symmetries up to covers |
| Dimension | Ten bulk dimensions split into five plus five with four boundary dimensions |
| Classification | The proposed dictionary matches states and observables |
| Realization | Large N and large ’t Hooft coupling with weak string coupling support the classical supergravity approximation |

**G** Vary boundary sources. **T** Match symmetry representations. **Cn** Keep the observable algebra. **Sch** Distinguish the boundary construction in [PH20](CLASSIFIERS_08_GRAVITY.md#ph20).

**Scope.** Conjecture. Full duality would allow reconstruction on the matched sector. Classical supergravity alone supplies no inverse for all finite-N observables.

**Loss.** A leading large-N limit discards subleading terms. String-scale and loop corrections involve distinct parameters.

**Check.** Gauge algebra dimension N²−1 and its leading approximation N² differ by one. The product geometry has opposite curvature signs on its factors and zero mixed sectional curvature for nondegenerate mixed planes.

## PH34

**Langlands duality — Reductive groups and dual root data** · Q08-034 · MSC2020 20G05 17B22 14D24

Connected split reductive group with chosen split maximal torus · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Use the based root datum including integral character and cocharacter lattices |
| Symmetry | Exchange roots and coroots and transpose the perfect lattice pairing |
| Dimension | Rank is preserved |
| Classification | The dual datum specifies the complex Langlands dual group up to isomorphism |
| Realization | Dual representations enter geometric Satake |

**G** Track torus homomorphisms. **T** See [LC07](CLASSIFIERS_06_GEOMETRY.md#lc07). **Cn** Root data alone give no Hilbert representation. **Sch** A tensor category requires coefficients.

**Scope.** Theorem. Dualizing the based root datum twice recovers it. This statement does not assert every Langlands correspondence.

**Loss.** The Lie algebra alone omits the isogeny type. Nonsplit L-groups also require Galois action.

**Check.** SL₂ has dual PGL₂. Dualizing again recovers the simply connected form.

### Sources and related records

[Elliptic mirror theorem](https://arxiv.org/abs/math/9801119) · [Target-space duality](https://arxiv.org/abs/hep-th/9401139) · [Kapustin–Witten](https://arxiv.org/abs/hep-th/0604151) · [Maldacena](https://arxiv.org/abs/hep-th/9711200) · [Geometric Satake](https://arxiv.org/abs/math/0401222).
