We should be able to view all shadows simultaneously through our organizing principles and lenses.

We distinguish three independent organizing concepts in our atlas.

## 1. Principles, lenses and shadows

| Concept | Purpose | Mathematical interpretation |
|---|---|---|
| **Principles** | What questions do we ask? | Organizing predicates and invariants |
| **Lenses** | How do we examine relationships? | Selected structures, functors and comparisons |
| **Shadows** | In which mathematical world does an object manifest? | Realizations in different categories |

Our five principles should remain universal across the atlas.

- **Structure**
- **Symmetry**
- **Dimension**
- **Classification**
- **Realization**

A shadow is something to which we can apply **all five principles**.

## 2. The mathematical reason

Suppose we have a motive \(M\) and a collection of realization functors

\[
R_i:\mathcal M(k)\longrightarrow\mathcal C_i.
\]

Each realization produces a mathematical object \(R_i(M)\) within its own category.

For an elliptic curve \(E/\mathbb Q\), consider \(M=h^1(E)\).

| Principle | Betti | de Rham | \(\ell\)-adic | Crystalline¹ |
|---|---|---|---|---|
| **Structure** | Rational cohomology | Filtered vector space | Galois representation | Filtered Frobenius module² |
| **Symmetry** | Polarization and Hodge symmetries³ | Filtration-preserving transformations | Galois action | Frobenius compatibility |
| **Dimension** | Rank 2 | Rank 2 | Rank 2 | Rank 2 |
| **Classification** | Hodge structures³ | Filtered spaces | Representation category | Isocrystals with additional data |
| **Realization** | Complex periods | Differential forms | Arithmetic representations | \(p\)-adic comparison |

¹At a prime of good reduction.  
²The filtration requires the appropriate comparison with de Rham cohomology.  
³When the Betti realization is enriched with Hodge structure.

NOTE: **each column is a shadow, while each row is a principle**.

We should be able to navigate in either direction.

## 3. Matters of “fully faithful”-ness

There is a precise categorical obstruction to identifying our principles with shadows.

A functor \(R\) is fully faithful if

\[
\operatorname{Hom}_{\mathcal M}(M,N)
\xrightarrow{\sim}
\operatorname{Hom}_{\mathcal C}(R(M),R(N)).
\]

An individual realization can lose information necessary for this condition.

Our existing quadratic Artin example demonstrates this beautifully.

| Property | Unit motive | Quadratic sign motive |
|---|---|---|
| Rank | 1 | 1 |
| Hodge weight | 0 | 0 |
| Betti vector space | \(\mathbb Q\) | \(\mathbb Q\) |
| Normalized weight distribution | \(\delta_0\) | \(\delta_0\) |
| Frobenius at 3 | \(+1\) | \(-1\) |

The underlying Betti vector spaces are indistinguishable, yet the motives are different.

Even simultaneous realizations require compatibility data. Whether suitable collections of realizations reconstruct the motivic information fully is itself a deep mathematical question.

This suggests that **the comparison maps between shadows deserve as much visual prominence as the shadows themselves.**

## 4. Separate the motivic category from its realizations and expand the table.

| Shadow | Principal information retained |
|---|---|
| Betti | Topology and integral lattices |
| Hodge | Hodge decomposition and filtrations |
| de Rham | Differential and filtered structures |
| \(\ell\)-adic étale | Galois representations and arithmetic monodromy |
| Crystalline | Frobenius and positive-characteristic cohomology |
| Prismatic | Integral \(p\)-adic comparison structures |
| Rigid | \(p\)-adic cohomology of varieties in positive characteristic |
| Dynamical | Flows, periodic orbits and return maps |
| Operator-algebraic | Observables, representations and spectral invariants |
| Arithmetic Gaussian | Normalized ranks, covariance and reduction defects |

The last three require carefully specified realization constructions when applied to motives. Their proposed common origin belongs to a research program.

The motivic category occupies a different role. It is the proposed common source of the classical motivic realizations. The precise relationship between triangulated motives \(\mathbf{DM}\) and a general abelian category of mixed motives \(\mathbf{MM}\) must remain qualified.

## 5. How I now envision the interactive model

An object should have **one persistent mathematical identity** within the atlas, with multiple associated manifestations wherever justified.

The user could select an elliptic curve and activate:

- The **symmetry lens**, revealing symmetry and Galois actions across its shadows.
- The **dimension lens**, revealing geometric dimension, cohomological ranks, moduli dimension and weights.
- The **realization lens**, revealing its manifestations and comparison isomorphisms.
- The **duality lens**, revealing dual objects and pairings.
- The **reconstruction lens**, revealing which information is sufficient to recover which structures.
- The **incarnation lens**, revealing the relevant Langlands settings.

And crucially, I would add one more.

### The information-loss lens

This lens would show precisely what is preserved, forgotten, recoverable or conjecturally recoverable under each realization.

It would distinguish:

- Faithful functors
- Full functors
- Fully faithful functors
- Essentially injective functors (no object collisions; a faithful functor can fail this)
- Conservative functors
- Equivalences
- Forgetful functors
- Conjectural reconstruction maps

These properties can overlap.


## 6. The deeper organizing architecture

Our project now appears to have four independent conceptual directions.

| Direction | Governing question |
|---|---|
| **Ontology** | What exists? |
| **Principles** | What properties does it possess? |
| **Realizations** | Where and how does it manifest? |
| **Relations** | How does it connect to everything else? |

The lenses provide interactive access to these directions.

For our crown jewel, this means that we could simultaneously examine the dynamical, motivic and Gaussian shadows of the conjectural absolute geometry through any of the five organizing principles, while displaying exactly which comparisons are established and which remain conjectural.

**The visual unity of the atlas should never imply a mathematical equivalence that has yet to be established.**
