# D04–D06 · Representing spaces and Postnikov towers

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

D-IDs identify the mathematical models. O-IDs index the source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. All comparisons use the stated hypotheses.

## D04

**Eilenberg--Mac Lane spaces** · O03-004 · MSC2020 55P20 55N10

Eilenberg–Mac Lane spaces K(A,n) · [T06](FAMILIES_01_15.md#t06) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Fix abelian A and n ≥ 1. Use a connected pointed CW model with πₙ identified with A and other positive homotopy groups zero. For n=0 take discrete A |
| Symmetry | For n ≥ 1 based self-equivalence classes form Aut(A) |
| Dimension | Homotopy degree n. A point suffices when A is trivial |
| Classification | For CW X, unbased homotopy classes [X,K(A,n)] correspond naturally to ordinary Hⁿ(X,A) with constant coefficients |
| Realization | The identity represents a universal class. Pullback along a representing map gives the class on X |

**G** The representing object is unique up to homotopy equivalence. **T** No tensor fiber functor implicit in representability. **Cn** An operator algebra realization would need an additional model. **Sch** The spaces assemble into the Eilenberg–Mac Lane spectrum HA in [D07](OBJECTS_03_STABLE.md#d07).

**Check.** K(ℤ,1) can be a circle. A map of degree m pulls the generator of H¹ back to m times that generator. K(ℤ,2) can be infinite complex projective space, whose cells occur in arbitrarily high dimensions.

## D05

**classifying spaces** · O03-005 · MSC2020 55R35 55P20

Topological classifying space of a discrete group · [T06](FAMILIES_01_15.md#t06) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | For a small discrete group G realize the nerve of its one-object groupoid. Group homomorphisms induce maps of classifying spaces |
| Symmetry | Based self-equivalence classes give Aut(G), unbased classes give Out(G) |
| Dimension | Connected 1-type even if its cellular model is infinite-dimensional |
| Classification | For CW X, [X,BG] classifies principal G-bundles up to isomorphism by pullback from the contractible universal total space EG |
| Realization | BG is K(G,1), also for nonabelian G. Only the abelian case here uses D04 ordinary cohomology |

**G** The test variable X enters contravariantly. **T** A linear local system on BG gives a representation after choosing a fiber. **Cn** The group C*-algebra uses G and a completion convention. **Sch** Local systems on the groupoid encode coherent actions.

**Check.** For G of order two, take infinite real projective space. The antipodal double cover on a circle and the trivial cover give two classes, distinguished by monodromy. Compare topological B01 and algebraic B02 in [Dimensions](DIMENSIONS.md).

## D06

**Postnikov towers** · O03-006 · MSC2020 55S45 55P20

Postnikov truncation tower · [T06](FAMILIES_01_15.md#t06) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Pointed simply connected CW types X with functorial truncations PₙX retaining πᵢ for i ≤ n and killing higher groups. Use maps of towers up to coherence |
| Symmetry | Self-equivalences must respect the attaching classes under the induced coefficient changes |
| Dimension | Stage n records a homotopy cutoff. It does not bound the cell dimensions |
| Classification | For n ≥ 2, the extension over Pₙ₋₁X has fiber K(πₙX,n) and is classified with fixed identifications by a k-invariant in Hⁿ⁺¹(Pₙ₋₁X,πₙX) |
| Realization | X maps equivalently to the homotopy limit of its tower in spaces |

**G** Maps from X to n-truncated types factor through PₙX with the mapping-space universal property. **T** Simple connectivity removes ordinary π₁ twisting in this model. **Cn** No operator completion chosen. **Sch** Convergence here concerns spaces. General sheaf settings require independent checks.

**Check.** For S² the first stage is contractible and the second is K(ℤ,2). The third retains π₃(S²)=ℤ. Its extension cannot split as a product since P₃S² has vanishing H³ with integral coefficients while K(ℤ,3) contributes ℤ to the product. The map to P₃ is 4-connected, giving agreement through degree three.

**Evidence.** Hatcher, [*Algebraic Topology*, Ch. 4](https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf), Theorem 4.57 and the sections on Postnikov towers and obstruction theory. For D05 see [Ch. 1](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf), §§1.3 and 1.B. For spaces with nontrivial fundamental group the action on higher homotopy groups may require local coefficients.
