# Q04 · Nine through twelve and critical string dimensions

[Coverage](COVERAGE_MATRIX.md) · [Dimension conventions](COVERAGE_MATRIX.md#dimension-conventions) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

The bold heading preserves the source bundle. Each example below names the measurement or explains why it stays unplaced. ZD numbers refer to Q03. MSC2020 tags in the heading collect the row codes in order of first use, primary first. G tests families, T tensor structure, Cn operator models and Sch categorical coefficients.

## FL11

**9 — $\mathrm U(3)$, odd-dimensional contact/homogeneous spaces — Higher varieties with explicit dimensions** · Q04-011 · MSC2020 22E15 53D10 22F30 14A15

[T19](FAMILIES_16_30.md#t19) · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Floor review |
|---|---|
| Structure | Choose a compact group, contact sphere or algebraic variety |
| Symmetry | U(3) acts transitively on the unit sphere in ℂ³ |
| Dimension | The acting group and orbit have distinct dimensions |
| Classification | Use the stabilizer for each homogeneous model |
| Realization | A complex variety may instead have algebraic dimension nine |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| U(3) | 22E15 | ZD02 | Three imaginary diagonal entries and three arbitrary complex entries give nine real parameters. |
| Homogeneous contact S⁹ | 53D10 22F30 | ZD02 | U(5)/U(4) has dimension 25−16=9 and its standard contact distribution has rank eight. |
| Projective ninefold | 14A15 | ZD03 | ℙ⁹ over ℂ has Krull dimension nine and real analytic dimension eighteen. |

**G** Evaluate at one unit vector. **T** Skew-Hermitian matrices describe the Lie algebra. **Cn** Harmonic analysis on the group uses Haar measure. **Sch** The quotient has a principal bundle presentation.

**Placement.** Keep algebraic nine separate from real nine.

**Loss.** An odd dimension alone gives no contact form.

**Check.** U(3)/U(2) has dimension 9−4=5 although the group occupies nine.

## FL12

**10 — Superstring target dimension, $\mathrm{AdS}_5\times S^5$, $\mathrm{Sp}(2)$ — Complex algebraic fivefolds under smooth complex realization** · Q04-012 · MSC2020 81T30 83E50 22E15 14A15

[T14](FAMILIES_01_15.md#t14) · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Floor review |
|---|---|
| Structure | Use a target, compact group or smooth fivefold |
| Symmetry | Sp(2) acts transitively on the quaternionic unit sphere in ℍ² |
| Dimension | A target dimension specifies the sigma-model setting |
| Classification | Keep target, worldsheet and field configuration separate |
| Realization | The product metric has one timelike direction in the AdS example |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Critical superstring | 81T30 | Flat RNS target | Ten real dimensions under the stated matter and ghost assumptions. |
| AdS₅ × S⁵ | 83E50 81T30 | ZD02 | Five Lorentzian plus five Riemannian dimensions in the type IIB example. |
| Compact Sp(2) | 22E15 | ZD02 | The stabilizer Sp(1) adds three to the seven-dimensional sphere orbit. |
| Smooth algebraic fivefold | 14A15 | ZD02 | Five over ℂ gives ten real dimensions under smooth realization. |

**G** Maps from a worldsheet test the target. **T** The compact symplectic representation is quaternionic. **Cn** Central charge cancellation selects the critical value in the flat model. **Sch** Cohomology of a target has an independent grading.

**Placement.** Use a theory label for criticality and ordinary chart dimension for specified targets.

**Loss.** A common count does not establish a duality.

**Check.** For flat RNS matter the per-chiral-sector charge is D+D/2. Adding the ghost contribution −15 gives zero at D=10.

## FL13

**11 — M-theory spacetime — Higher gauge fields** · Q04-013 · MSC2020 83E50 81T30

[T14](FAMILIES_01_15.md#t14) · [T08](FAMILIES_01_15.md#t08) · [T34](FAMILIES_31_45.md#t34)

| Principle | Floor review |
|---|---|
| Structure | Use the eleven-dimensional supergravity setting of M-theory |
| Symmetry | Local orthonormal transformations preserve Lorentz signature |
| Dimension | The count belongs to the spacetime base |
| Classification | Higher gauge potentials require a separate gauge problem, for C₃ that of [PH18](CLASSIFIERS_08_GRAVITY.md#ph18). [ST26](OBJECTS_15_GERBES.md#st26) defines gerbes with connection in every degree |
| Realization | Locally the three-form potential gives a four-form field strength |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| M-theory low-energy spacetime | 83E50 | ZD02 | Eleven real Lorentzian dimensions, for example the flat metric with one time and ten space directions. |
| Higher gauge field C₃ | 83E50 81T30 | Form degree | Degree three and local field-strength degree four. The configuration space has no assigned dimension eleven. |

**G** Probe potentials on opens. **T** Exterior powers count alternating tensor components. **Cn** Quantization requires more than a component count. **Sch** Gluing potentials can involve higher gauge data.

**Placement.** Use eleven for the physical background under the stated model.

**Loss.** Local components are not physical degrees of freedom.

**Check.** A three-form at a point has binomial(11,3)=165 independent coefficients before gauge and field equations.

## FL14

**12 — Quaternionic projective space $\mathbb{HP}^3$ — Elliptic fibrations in F-theory (not literal 12D spacetime)** · Q04-014 · MSC2020 53C35 22F30 14J27 81T30

[T13](FAMILIES_01_15.md#t13) · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Floor review |
|---|---|
| Structure | Separate a quaternionic manifold from an elliptic fibration |
| Symmetry | The quaternionic isometry group acts transitively |
| Dimension | An elliptic fiber contributes one complex dimension |
| Classification | State the base dimension for each fibration |
| Realization | Use smooth complex charts on the total space |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Quaternionic projective space ℍP³ | 53C35 22F30 | ZD02 | ℍPᵐ is the space of quaternionic lines in ℍᵐ⁺¹. Its charts have m quaternionic coordinates, so ℍP³ has twelve real dimensions. [J12](OBJECTS_07_AFFINE.md#j12) defines ℙ(V) for right vector spaces over a skew field, with ℍP³=ℙ(ℍ⁴). |
| Elliptic fibration and F-theory | 14J27 81T30 | ZD17 | [N29](OBJECTS_08_HERMITIAN.md#n29) defines elliptic fibrations. Over a complex b-fold the smooth relative curve gives total complex dimension b+1. A fourfold over a threefold is real eight on smooth charts. F-theory on a Calabi–Yau total space is type IIB theory compactified on the base, with the fiber modulus up to SL₂(ℤ) as axio-dilaton and seven-branes along the discriminant. Its 10−2b extended dimensions and the 2b+2 real dimensions of the total space add up to twelve. No twelve-dimensional spacetime is asserted. |

**G** Singular fibers require local analysis. **T** Quaternionic lines have four real coordinates per affine parameter. **Cn** No extra physical time is inferred. **Sch** An elliptic modulus encodes additional data.

**Placement.** Reserve literal real twelve here for a specified manifold or smooth realization.

**Loss.** The total algebraic dimension does not determine a physical spacetime count.

**Check.** Sp(4) has dimension 36. Its subgroup Sp(3) × Sp(1) has dimension 21+3. The difference is twelve.

## FL18

**26 — Critical bosonic string target dimension — No universal arithmetic counterpart** · Q04-018 · MSC2020 81T30

[T14](FAMILIES_01_15.md#t14) · [T42](FAMILIES_31_45.md#t42)

| Principle | Floor review |
|---|---|
| Structure | Fix the conventional flat bosonic string |
| Symmetry | Worldsheet conformal symmetry constrains the model |
| Dimension | Count free target coordinates |
| Classification | Specify critical matter content |
| Realization | The worldsheet remains two-dimensional |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Critical bosonic string | 81T30 | Flat bosonic target | D=26 in the free scalar model with reparametrization ghosts. |

**G** A map of the worldsheet has D target coordinate fields. **T** Independent matter sectors add central charges. **Cn** Ghost and matter central charges cancel at criticality. **Sch** Mode and field spaces have separate gradings.

**Placement.** No arithmetic analogue is implied by the integer 26.

**Loss.** A change of background or matter invalidates this simple count.

**Check.** Twenty-six free scalar contributions plus −26 give zero per chiral sector. The same calculation with the superstring ghost sector alone would be inappropriate.

**Sources.** Polchinski, *String Theory*, volumes I–II, Cremmer, Julia and Scherk, *Supergravity theory in eleven dimensions*, Maldacena, [The Large N Limit of Superconformal Field Theories and Supergravity](https://arxiv.org/abs/hep-th/9711200), and Vafa, [Evidence for F-Theory](https://arxiv.org/abs/hep-th/9602022).
