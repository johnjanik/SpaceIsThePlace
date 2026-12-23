# R04 · Proposal: what counts as a realization

23 December 2026 · Drafted by Claude · Independent mathematical reviewer unassigned · [R04](charts/r-04.md) · [lanes](../LANES.md) · [roster](manifestations.json) · [checker](../../scripts/check_manifestations.py)

**Status.** A draft for the owner. The lane LN-R01 (realization breadth) counts the worlds in which an object shows up. It has no reviewed roster of worlds, so nine claims are blocked and the wheel shows demo numbers. This page proposes the rule and a first roster. No lane value, claim, detent or pinned fixture changes before a signature.

## Finding

The demo numbers follow two different rules. E01 leaves out its own world, its motive and its newform. The card of M04 counts five chart dots: M04, M05, M07, M08 and A10. They contain its own world and an L-function. [LANES.md](../LANES.md), section 5, explains the same 5 by M05, M06, M07, M08 with M09, and A10. One rule for both turns 3 and 5 around.

| Record | Home world | Demo | Count | Worlds | Reason for the difference |
|---|---|---|---|---|---|
| F01 | Finite sets | 2 | 2 | Unital C*-algebras, finite étale schemes over k | None |
| C01 | Topological spaces | 1 | none | | The ternary set C02 is one choice of metric |
| E01 | Pointed elliptic curves over ℚ | 3 | 5 | Pointed complex tori, filtered ℚ-vector spaces, ℓ-adic Galois representations, Chow motives over ℚ, automorphic representations | h¹(E) and the newform were left out. Both records are still at intake. Without them the count is 3 |
| M04 | Chow motives over ℚ | 5 | 3 | ℓ-adic Galois representations, automorphic representations, local systems on marked orbits | The motive itself and its L-function were counted on the card. In LANES.md it is the character M06 beside M07, and the L-function |
| B03 | Algebraic stacks | 2 | none | | B02 at G = GL₂ is B03 itself. B01 needs k = ℂ and a comparison theorem |
| B04 | Algebraic stacks | 1 | none | | B03 is the source of the construction |
| R04 | Unital C*-algebras | 1 | none | | The groupoid R02 is the source of the construction |
| H01 | Compact Lie groups | 1 | 1 | Homotopy types | BG₂ replaces the representation on ℝ⁷, which has no record |
| H03 | Compact Lie groups | none | 1 | Homotopy types | BSpin(7) replaces the representation on ℝ⁸, which has no record. Claim 0243 says 1 |
| A05 | Topological spaces | 2, or 4 with conjectures | none | | A07 is a quotient in the same world and A08 an orbit in it. A09 is a number. The operator algebra has no record. A12 and the Gaussian projection of MA10 are proposals with blocked claims. The answer is none under both filters |

“None” means that nothing is registered. It does not mean zero.

## Proposed rule

1. A **world** is an entry of the roster's list: a category with a stated sameness, base and coefficients. The roster lists 14 worlds, and only these count. A new one needs a dated entry.
2. Every record used here has one home world, given in the roster. The home world of the counted record does not count. An image counts in its own home world and in no other.
3. A **manifestation** of a record is another record that is the value, at the first one, of a functor or of a correspondence given by an established theorem. The entry names the class of objects on which it is defined. This is the whole home world or a part of it with more than one isomorphism class. A constant functor, which sends every map to an identity, does not count. A family record serves once all its parameters are bound. Something that needs a further choice does not count. Examples are a metric and a regular model. The source from which the record is built does not count either, even when a theorem recovers it. An example is M01 for M04.
4. L-functions, periods and other values are observations (ET06). They do not count as worlds.
5. A world counts once, however many descriptions it has and whatever value its index takes. The indices are k, ℓ, n and p. An index is no further choice, and one value at which the image exists is enough.
6. Every entry cites claims that are established and at least reviewer-ready, with all their prerequisites. They concern the record, the image, or the relations and chart arrows on one path from the record to the image. Together they lead from the record to the image and show the structure that the world asks for. A conjectural entry cites the claim that states the conjecture, which may be blocked. It counts only under the inclusive filter.
7. An entry counts once a named person has signed it. A value carries the revision of the roster and the release hash, and it reads “at least”. Without a signed entry the lane has no value, and the record stays unknown.
8. Each record that a relation or a chart position of the same identity joins to the counted record is an entry or is left out with a reason.

## Roster for review

| Record | World | Image | Witness | What the image keeps |
|---|---|---|---|---|
| F01 | Unital C*-algebras | F02 at n = 3 | 0005, 0010 | The set |
| F01 | Finite étale schemes over k | F03 at n = 3 with trivial Galois action, three copies of Spec k | 0016 | The set |
| E01 | Pointed complex tori | E02 | 0076, 0060 | The curve over ℂ |
| E01 | Filtered ℚ-vector spaces | E05 | 0220, 0222, 0223 | Dimension two and one step. All E01 give isomorphic objects |
| E01 | ℓ-adic Galois representations | E06 | 0069 | The curve up to isogeny over ℚ |
| E01 | Chow motives over ℚ | h¹(E) | 0072 | The curve up to isogeny over ℚ |
| E01 | Automorphic representations | f_E | 0073, 0079 | The curve up to isogeny over ℚ |
| M04 | ℓ-adic Galois representations | M05 | 0115, 0251 | The motive |
| M04 | Automorphic representations | M07 | 0115, 0116, 0254 | The character |
| M04 | Local systems on marked orbits | A10, odd p | 0115, 0119, 0114 | One value χ₋₄(p). Arithmetic Frobenius is the return |
| H01 | Homotopy types | B01 at G = H01 | 0225, 0226 | The group up to isomorphism, among connected compact Lie groups. Further self-maps appear |
| H03 | Homotopy types | B01 at G = H03 | 0225, 0226 | The group up to isomorphism, among connected compact Lie groups. Further self-maps appear |

The last column is a note for the reader and enters no count. E05 shows why. It counts like any other entry and separates no two curves. Strength belongs to LN-R02. For E06 the statement on isogeny is CLM-0092 and rests on Faltings (1983). The statement on f_E follows from it. For h¹(E) the isomorphism Hom(h¹(E), h¹(E′)) = Hom(E′, E) ⊗ ℚ is enough (Scholl, *Classical motives*). That BG determines G rests on Notbohm, *J. London Math. Soc.* 52 (1995), the self-maps on Jackowski, McClure and Oliver, *Ann. of Math.* 135 (1992). The statements on f_E, h¹(E) and BG are not claims yet.

## Decisions for the owner

| Question | Recommendation |
|---|---|
| Does the home world count? | No. Then a record with one realization has breadth 1 |
| Do L-functions count? | No. They become observations |
| Do theorems such as modularity count beside functors? | Yes. The charts already draw both, and the entry says which one it is |
| May a family record such as B01 serve as image when its parameter is bound? | Yes, with the binding written in the entry |
| What does the wheel show for a record without entries? | The gutter for unknown values |
| Do images at intake count? h¹(E) and f_E are the two | Yes. Without them E01 has 3 |
| Does the source of a construction count? | No. Otherwise M04 gains M01 and has 4 |
| Is one prime enough? The block on CLM-0099 says that a prime-dependent A10 does not certify a world | Yes. Otherwise M04 has 2 |
| Is a value complete? [R04](charts/r-04.md) asks for a complete registry | No. It reads “at least”, and R04 is changed with it |
| Which level is counted? The [design freeze](../DESIGN_FREEZE.md) fixes panel → world → category with coefficients | The third. The flat list then needs its own freeze entry |
| Does a signature on an entry accept its claims? | No. None of the 20 cited claims is accepted yet, and the card says so |

## After a signature

1. A reviewer for arithmetic signs the entries of E01 and M04, a reviewer for topology those of F01, H01 and H03. Each entry has its own signature with name and date.
2. The lane is computed from the signed entries by a generator that is still to be written. F01 and C01 show a number and have no breadth claim. F01 gets a claim, C01 loses the number. The script check_measurement_review.py pins all nine claims as blocked and changes in the same commit. Claims 0059, 0099, 0142 and 0243 are replaced by the computed values. Claims 0035, 0042, 0051, 0167 and 0168 stay blocked, because nothing is registered for them.
3. Seven records change in data/entities/records.json, which no script generates. E01 gets 5 and M04 gets 3. C01, B03, B04, R04 and A05 lose the number and get a reason, and A05 also loses the conjectural 4. The R text of all ten cards changes, and so do the LN-R01 row and section 5 of LANES.md. On the wheel C01 is then parked at detents 1, 2 and 3 and R04 at detent 3. B03, B04 and A05 are parked there already. The pinned count at detent 3 goes from 4 to 6, and the pinned A05 values 0.4 and 0.8 disappear. E01 then reaches the wheel divisor 5, so a sixth world needs a larger one. That needs a dated freeze entry and new [pinned fixtures](PINNED_FIXTURES.md) in the same commit.

To go back, revert that commit. No relation is touched.
