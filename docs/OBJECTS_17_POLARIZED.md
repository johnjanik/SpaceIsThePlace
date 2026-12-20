# Polarized K3 surfaces, fourfolds and higher-dimensional Shimura examples

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MD-IDs distinguish models of O17 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

The manuscript places fourfolds and higher Shimura stacks on the real eight-dimensional floor. For a fourfold that number measures the fiber. For MD11 it measures a particular parameter space. The examples below state which object is measured. Polarizations in MD10 and MD16 are classes, without an extra scalar automorphism of a chosen line bundle.

## MD10

**moduli stacks of K3 surfaces and fourfolds** · O17-010 · MSC2020 14J28 14J10

Primitively polarized K3 surfaces of degree 2d · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Fix d positive. Take smooth projective K3 surfaces with a primitive ample class h of square 2d. |
| Symmetry | The subgroup of automorphisms preserving h is finite. |
| Dimension | The surface has complex dimension two. The polarized stack has complex dimension 19. |
| Classification | Compare by polarized isomorphisms. Distinguish marked periods from their arithmetic quotient and ample from merely nef classes. |
| Realization | The orthogonal complement of h in the K3 lattice has signature (2,19). The ample period image excludes the relevant root hyperplanes. |

**G** In a family the class stays of type (1,1) and ample. **T** The integral H² lattice, Hodge structure and ample class are essential for polarized Torelli. **Cn** A spectral realization using the Ricci-flat metric requires specifying its Kähler class. **Sch** The primitive cohomology of a smooth family has a Gauss–Manin connection and Hodge filtration.

**Check.** The polarized period vector lies in a rank-21 complex space. Projectivizing gives dimension 20 and the isotropy equation gives dimension 19. Positivity is open. For d=2 a smooth quartic in ℙ³ supplies an example.

## MD16

**moduli stacks of K3 surfaces and fourfolds** · O17-010 · MSC2020 14J42 14J35 14J10

Polarized hyperkähler fourfolds of K3^[2] deformation type · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Fix an admissible polarization type including Beauville–Bogomolov square and divisibility, and choose a component. Use irreducible holomorphic symplectic fourfolds deformation equivalent to the Hilbert square of a K3 surface. |
| Symmetry | Polarized automorphisms preserve the form on H² and the ample class. |
| Dimension | The fourfold has complex dimension four. The polarized deformation space has dimension 20. |
| Classification | Polarized isomorphism requires more than the numerical type. Monodromy and the Kähler cone matter in period comparisons. |
| Realization | The second cohomology lattice has rank 23. Orthogonality to one polarization gives signature (2,20). |

**G** A family of polarized K3 surfaces gives a relative Hilbert square with additional divisor data. **T** An integral Hodge isometry needs the appropriate parallel transport and cone conditions for a Torelli comparison. **Cn** The compatible metric on a complex fiber depends on a Kähler class. **Sch** The primitive H² variation gives a local period map.

**Check.** The polarized period quadric has dimension 22−2=20. Varying a degree-fixed polarized K3 supplies only 19 parameters for its Hilbert squares with a fixed induced polarization type. The extra deformation direction need not preserve the Hilbert-square presentation.

## MD17

**moduli stacks of K3 surfaces and fourfolds** · O17-010 · MSC2020 14J32 14J35 14J10

Smooth sextic Calabi–Yau fourfolds with their projective embedding · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Use smooth degree-six hypersurfaces in ℙ⁵ over ℂ, modulo projective coordinate changes. This is one embedded family. |
| Symmetry | PGL₆ acts on the smooth open of the projective polynomial space with finite stabilizers. |
| Dimension | The fiber has complex dimension four. The quotient stack has complex dimension 426. |
| Classification | Use projective equivalence of embedded hypersurfaces. Other Calabi–Yau deformation types need their own records. |
| Realization | Adjunction gives canonical bundle 𝒪(6−6) and the hypersurface sequence gives vanishing of intermediate structure-sheaf cohomology. |

**G** A family with fixed coordinates is a map into the smooth open of the linear system. **T** Middle cohomology with the hyperplane class gives a polarized primitive Hodge structure. **Cn** A metric comparison needs a chosen Kähler class and normalization. **Sch** The universal hypersurface yields a degree-four cohomology variation.

**Check.** There are binomial(11,5)=462 sextic monomials. Removing one overall scale and 35 projective coordinate directions gives 426. The Fermat polynomial lies in the smooth open because its partial derivatives never vanish simultaneously in projective space.

## MD11

**higher Shimura stacks** · O17-011 · MSC2020 14G35 14K10

A higher-dimensional product of Siegel Shimura stacks · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Use the product of the standard genus-two and genus-one Siegel data at full integral level without a marking. Higher here means higher-dimensional. It does not specify higher categorical truncation. |
| Symmetry | The product arithmetic group acts factorwise on the product of Siegel domains. Inversion on each factor contributes inertia. |
| Dimension | The classifier has complex dimension 3+1=4, hence real dimension eight. The product abelian variety has dimension three. |
| Classification | Classify ordered factors with their respective principal polarizations. Keep the splitting as part of the problem. |
| Realization | The product stack 𝒜₂ × 𝒜₁ maps to 𝒜₃ by product polarization. The map forgets the chosen decomposition. |

**G** A test gives a polarized abelian surface and a polarized elliptic curve over the same base. **T** The decomposition of the weight-one variation supplies projectors onto the two summands. **Cn** The two symmetric domains admit invariant metrics before division by the arithmetic group. **Sch** Adding compatible full levels gives transition maps for pulling back cohomological coefficients.

**Check.** The product has complex dimension four while 𝒜₃ has dimension six. A product of three pairwise nonisogenous elliptic curves permits three choices of the distinguished elliptic factor, illustrating the loss of information.

**References.** Gritsenko, Hulek and Sankaran, [The Kodaira dimension of the moduli of K3 surfaces](https://arxiv.org/abs/math/0607339), Debarre and Macrì, [On the period map for polarized hyperkähler fourfolds](https://arxiv.org/abs/1704.01439), Beauville, *Variétés kählériennes dont la première classe de Chern est nulle*, and Deligne, *Variétés de Shimura*. Compare [MD09](OBJECTS_17_CURVES.md#md09) and [Y24](OBJECTS_10_SURFACES.md#y24). No general dimension is assigned to all fourfold or Shimura moduli.
