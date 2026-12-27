# Curves, principally polarized abelian varieties and bundle stacks

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MD-IDs distinguish models of O17 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Work over ℂ with smooth proper geometrically connected curves. Beyond this MD07 defines stable curves, which can have nodes, and MD08 and MD09 name the stacks over ℤ. The dimensions in this register are complex algebraic dimensions of the indicated classifiers. The base curve in MD12 stays fixed.

## MD07

**$\mathcal M_g$** · O17-007 · MSC2020 14H10 14D23

Smooth genus-g curve stack, g ≥ 2 · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Take unpointed curve families of genus g. Compactification by stable curves is a separate moduli problem. |
| Symmetry | Curve automorphisms are finite. The stabilizer can vary across the stack. |
| Dimension | The tangent space H¹(C,T_C) has dimension 3g−3 by Riemann–Roch since H⁰(C,T_C)=0. The curve has dimension one. |
| Classification | This is a smooth Deligne–Mumford stack. A coarse point remembers a geometric isomorphism class. In genus 0 and 1 the stack of smooth curves is algebraic as well, of dimension −3 and 0, with stabilizers PGL₂ and extensions of finite groups by elliptic curves. In genus 1 a family may then be an algebraic space over its base. For 2g−2+n > 0 the stable curves of arithmetic genus g, proper connected nodal curves with n distinct smooth marked points and finitely many automorphisms that fix them, form a proper smooth Deligne–Mumford stack of dimension 3g−3+n |
| Realization | The Torelli morphism sends a curve to its principally polarized Jacobian in MD09. |

**G** An object over T is a smooth proper family of curves with the stated fiber conditions. **T** A family carries the weight-one cohomology variation with its symplectic pairing. **Cn** Uniformization supplies a hyperbolic metric on each complex fiber and hence a Laplacian. **Sch** The relative canonical bundle pushes forward to the rank-g Hodge bundle.

**Check.** Genus two gives dimension three. Every such curve has a hyperelliptic involution, so positive-dimensional moduli coexist with nontrivial finite inertia. In this genus a decomposable principally polarized product of elliptic curves lies outside the smooth Jacobian image.

## MD08

**$\mathcal M_{1,1}$** · O17-008 · MSC2020 14H52 14H10 14D23

Pointed elliptic curve stack · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | A smooth proper genus-one curve with a section acquires the elliptic group law. The section is part of the moduli data. The base here is ℂ. The same objects over any scheme form the stack over ℤ, the level K = GL₂(ℤ̂) of [AM18](OBJECTS_18_MODULAR.md#am18), and the equation below presents it where 6 is invertible. |
| Symmetry | Pointed automorphisms have order two generically and orders four and six at j=1728 and j=0 respectively, meaning orders of the full stabilizer groups. |
| Dimension | The stack and coarse j-line each have complex dimension one. |
| Classification | The j-invariant classifies complex geometric isomorphism classes. Families with twisting require the stack. |
| Realization | Use the open of [ST08](OBJECTS_15_ORBIFOLDS.md#st08) with weights 4 and 6 where 4a³+27b² ≠ 0 for y²=x³+ax+b. |

**G** Over a base a Weierstrass choice uses a line and sections of powers four and six with nonvanishing discriminant. **T** The Hodge line retains the action of inversion on invariant differentials. **Cn** The analytic quotient by SL₂(ℤ) supports the hyperbolic Laplacian. **Sch** The universal elliptic curve exists over the stack and gives integral cohomology local systems.

**Check.** When b=0 and a≠0 the stabilizer satisfies u⁴=1. When a=0 and b≠0 it satisfies u⁶=1. At a generic pair both equations hold, leaving μ₂.

## MD09

**$\mathcal A_g$** · O17-009 · MSC2020 14K10 14G35

Principally polarized abelian varieties of dimension g · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Take abelian schemes with principal polarization as an isomorphism to the dual induced fiberwise by ample line bundles. The base here is ℂ. The same objects over any scheme form the stack 𝒜_g over ℤ. |
| Symmetry | Automorphisms are the group automorphisms that preserve the polarization. Inversion remains a stabilizer with no level structure. |
| Dimension | Classifier dimension g(g+1)/2. Each abelian variety has dimension g. |
| Classification | Use isomorphisms of polarized abelian schemes. Full symplectic level N ≥ 3 with chosen pairing convention rigidifies the complex problem. |
| Realization | Analytically take the quotient stack of Siegel upper half-space by Sp(2g,ℤ). Compare [Z11](OBJECTS_13_PERIODS.md#z11) and [CL10](CLASSIFIERS_01_MODULI.md#cl10). [AM05](OBJECTS_18_SHIMURA.md#am05) defines the coarse variety and the varieties with level. |

**G** A test family is an abelian scheme over T with the specified principal polarization. **T** The integral first cohomology with polarization retains information lost by rationalization. **Cn** A compact complex fiber admits Fourier analysis on its underlying real torus. **Sch** The Hodge filtration of the universal family produces a rank-g subbundle of rank-2g de Rham coefficients.

**Check.** For g=1 the canonical polarization identifies this stack with MD08. For g=2 both MD07 and MD09 have dimension three. The decomposable example in MD07 rules out identifying them by dimension.

## MD12

**$\operatorname{Bun}_G(X)$** · O17-012 · MSC2020 14D20 14H60 14D23

Bun_G(C) for a fixed smooth projective curve · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Fix a connected reductive complex group G and a curve C of genus g. Include all principal bundles unless a component or stability condition is selected. |
| Symmetry | At P the infinitesimal automorphisms are H⁰(C,ad P). The full stabilizer is the bundle automorphism group. |
| Dimension | The tangent complex is RΓ(C,ad P)[1]. Since ad P has degree zero and H² vanishes, the stack dimension is (g−1) dim G. |
| Classification | Compare by isomorphism over C. The stack is smooth and locally of finite type. [LC09](CLASSIFIERS_06_GEOMETRY.md#lc09) has the D-modules on it, and the stack for every smooth affine group and every projective scheme over a field, where it need not be smooth. Stable coarse moduli have a different dimension calculation. |
| Realization | For GL_n this gives [ST22](OBJECTS_15_ALGEBRAIC.md#st22). For the multiplicative group it gives the Picard stack of [MD15](OBJECTS_17_FUNCTORS.md#md15) with all degrees. |

**G** On a test T use a G-torsor on C × T. **T** Representations of G give associated vector bundles compatibly with tensor operations. **Cn** Analytic gauge quotients need a choice of smooth bundle and analytic setting. **Sch** Hecke modifications compare two bundles identified away from one point, the leg of [LC08](CLASSIFIERS_06_GEOMETRY.md#lc08). Pullback and pushforward require the chosen coefficient theory.

**Check.** For GL₂ and genus two the stack has dimension four. A stable degree-one bundle has one dimension of scalar automorphisms and a five-dimensional first-order deformation space. This gives local coarse dimension five at that stable class.

**References.** Deligne and Mumford, *The irreducibility of the space of curves of given genus*, Mumford, *Abelian Varieties*, Faltings and Chai, *Degeneration of Abelian Varieties*, Laumon and Moret-Bailly, *Champs algébriques*, Milne, [Jacobian Varieties](https://jmilne.org/math/xnotes/JVs.html) (1986), sections 12 and 13, for the theorem of Torelli in MD07, Silverman, *The Arithmetic of Elliptic Curves*, III.1, for the Weierstrass equations and the j-invariant in MD08, and Sorger, *Lectures on moduli of principal G-bundles over algebraic curves* (2000), for G-bundles in MD12. Compare the [dimension pilot](DIMENSIONS.md) and [algebraic stack review](OBJECTS_15_ALGEBRAIC.md).
