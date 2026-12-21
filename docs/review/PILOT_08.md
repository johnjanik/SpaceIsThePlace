# Pilot 8 · The adelic crown

**Review disposition.** The crown is a point of contact between constructions. It has no privileged dimension. This packet traces the [A-series](../ARITHMETIC.md#8-which-quotient-carries-the-period), the [nine-step route](../../data/routes/prime-to-adele.json) and the absolute chart. Claim numbers refer to the [ledger](../../data/claims/claims.jsonl). Human decision pending. No identity change or release approval.

## Units

Work over $\mathbb Q$. A01 is the restricted product of $\mathbb Q_q$ relative to $\mathbb Z_q$ over finite primes. A02 adds the real place. Basic opens constrain finitely many places and impose integrality at the remaining finite places.

**0 → 1.** A03 consists of those $x$ for which every component is nonzero and $v_q(x_q)=0$ almost everywhere. Indeed both $x$ and its inverse must be integral almost everywhere. The old route singled out zeros. Take $x_\infty=1$ and $x_q=q$ for every finite prime. All entries are nonzero but the inverse fails integrality at every prime.

Give A03 the topology induced by $x\mapsto(x,x^{-1})$ into A02 squared. The old reverse caption denied continuity for the subspace topology. Inclusion is continuous for either topology. To see strict refinement, change just one finite component of 1 to $q$, at a prime $q$ escaping every finite set. These idèles converge adelically to 1. Their inverses stay outside the open set with every finite component integral. Going back forgets the inverse coordinate and does not restore addition on units.

**2.** Diagonal $\mathbb Q^\times$ acts by $x\mapsto rx$. For A04 choose
$r=\operatorname{sgn}(x_\infty)\prod_q q^{-v_q(x_q)}$.
Then $rx$ has positive real component and unit finite components. Two such representatives differ by a positive rational unit everywhere finite, hence by 1. Sign and valuations are locally constant in the idèle topology, so normalization and its inverse on classes are continuous. Thus
$C_\mathbb Q\simeq\mathbb R_{>0}\times\widehat{\mathbb Z}^{\times}$.
The first coordinate is the product norm. The section cannot recover the original idèle. A06 has real component 1. Maximal compactness in the finite idèles follows because each valuation maps a compact subgroup to a finite subgroup of $\mathbb Z$. The full idèles also admit a real sign.

## Quotients

**3.** Restart at A02. A05 is the orbit set for the same rational action on the entire ring. Multiplication $([u],[x])\mapsto[ux]$ is well-defined for A04 acting on A05 since changing either representative only rescales by a rational. Hecke characters evaluate on A04. They are not the acting group. Unit classes inject continuously by the quotient property. Recover their group topology separately. A lift of a class requires a representative.

The zero orbit is closed, contradicting the old blanket density claim. For $y=(1,0_f)$, the sequence $y/n$ stays in one orbit and converges to zero. Its orbit is not closed, so A05 fails even $T_1$. The atlas parks LN-D06 under its separation convention. No general prohibition on dimension theories follows. The displayed scaling subgroup acts faithfully (test the class of 1) and has real dimension 1. **0188 blocked** because LN-SY01 asks for an automorphism object. The provisional LN-R01 counts 2 and 4 need a registry audit. Structure depth stays derived and the classifier measurement unknown.

**4.** A06 acts on the right by $[x]\mapsto[xu]$. A07 is the double quotient
$\mathbb Q^\times\backslash\mathbb A_\mathbb Q/\widehat{\mathbb Z}^{\times}$.
Real scaling $s_t=(e^t,1_f)$ commutes with both actions. Lifting gives an A06 orbit and a choice of lift can change the stabilizer relative to the quotient. A11 instead uses $(g,k)\cdot h=ghk^{-1}$ for rational $g$ and compact level $k\in K$ in a reductive adelic group. For $\mathrm{GL}_1$ and trivial level this gives A04. Finite unit level gives the positive reals. Neither contains the nonunit strata. A higher-rank extension needs a specified enlargement.

## Period

**5.** Mark $x_p$ with zero at $p$ and ones elsewhere. In A05, $s_t x_p=r x_p$ forces $r=1$ at any other finite prime, hence $t=0$. In A07 solve $s_t x_p=r x_p u$. The real coordinate forces $r=e^t$. Each $q\ne p$ requires $u_q=r^{-1}$, possible exactly when $v_q(r)=0$. There is no constraint at $p$. Unique factorization gives the stabilizer $p^\mathbb Z$ and proves sufficiency. Forgetting the marking returns to the sector. The zero adèle itself is fixed by every scale.

**6.** In logarithmic time the homogeneous parameter is $\mathbb R/(\log p)\mathbb Z$ (dimension 1). Its least positive period is $\log p$. Exponentiation recovers $p$ only with that clock and family. Reconstructing the marked orbit uses the ambient model and marking rule.

**7.** Choose a coefficient line and identify positive passage with arithmetic Frobenius. Glue $(t+\log p,v)\sim(t,Fv)$. Forgetting the local system leaves the circle, then one may read off its period. At 3 the trivial and quadratic lines give $+1,-1$ respectively. At 5 they agree. At 2 inertia for $\mathbb Q(i)$ acts by sign, so the invariant line has dimension zero over characteristic zero. For an independent orientation test take the character modulo 5 with $\chi(2)=i$. At 2 it is unramified and reversing the generator gives $-i$. This test changes the coefficient system. See [Pilot 6](PILOT_06.md#transport) and Connes–Consani, [Knots, primes and class field theory](https://arxiv.org/pdf/2501.06560), §§1, 3.1 on the lifted orbits and arithmetic monodromy. The cover supplies extra information.

## Comparison

**8.** The dashed comparison with [Z20](../OBJECTS_13_CURVES.md#z20) stops at missing data. Even with a fixed untilt, trivial bundles of ranks one and two with their standard Frobenius identifications are distinct admissible local inputs. A numerical period imposes no rank selection. A10 adds monodromy but no marked untilt, integral period-space bundle or Frobenius modification. Reverse navigation returns to A10 without a mathematical inverse. The negative scope claim 0186 is established. Existence of a bridge remains open in this model.

| Requirement in [MA10](../OBJECTS_22_ABSOLUTE.md#ma10) | Evidence still needed for this proposal |
|---|---|
| Q11-001 · base | Test objects, morphisms and descent. Compare [monoid schemes](../OBJECTS_14_ABSOLUTE.md#dg11) and [Λ-geometry](../OBJECTS_14_ABSOLUTE.md#dg17) separately. |
| Q11-002 · sheaves | Integral and analytic structure with period comparisons at each leg. |
| Q11-003 · rescaling | A lift compatible with local Frobenius, including ramification and an archimedean prescription. |
| Q11-004 · coefficients | Tensor functors carrying motivic examples and compatible realizations. |
| Q11-005 · integral data | Lattices, norms, degrees and change-of-model laws. |
| Q11-006 · differentials | A cotangent theory controlling deformations and obstructions. |

These are proposed tests for A12, not universal axioms. Require explicit localization to local shtukas, motivic examples and a checkable result others can reproduce. The [manuscript](../SpaceIsThePlace.tex), lines 1354–1389, motivates this comparison. Both Gestalt edges express a search for a common source. Neither arrow supplies an inverse projection.

**Four readings.** Grothendieck asks for functorial families and keeps stabilizers in a quotient groupoid. At zero the rational stabilizer is all of $\mathbb Q^\times$. Tannakian reconstruction asks for tensor data and a fiber functor beyond one return value. Connes retains the action groupoid and can study its crossed product after specifying a completion. Scholze’s local comparison asks for the marked divisor and integral Frobenius data above. No equivalence of these four descriptions is asserted.

## Rerun

The original discrepancies above also reached the flow caption and the DG11 comparison. The revised cards identify the acting group, the quotient for the period and both model locators. Run python3 scripts/check_pilot_08.py for exact rational tests, route continuity, chart support, scope and the generated matrix. Use --write to refresh only its marked block. Run scripts/check_data.py and scripts/check_data_selftest.py for cross-file and destructive-copy checks. The rerun passes on the corrected data. Finite examples exercise the proofs above. They cannot certify an absolute construction. Browser interaction and human approval remain separate.
