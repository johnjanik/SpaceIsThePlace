# R04 · Proposal: what counts as a realization

23 December 2026 · Drafted by Claude · Independent mathematical reviewer unassigned · [R04](charts/r-04.md) · [lanes](../LANES.md) · [roster](manifestations.json) · [checker](../../scripts/check_manifestations.py)

**Status.** A draft for the owner. The lane LN-R01 (realization breadth) counts the worlds in which an object shows up. It has no reviewed roster of worlds, so nine claims are blocked and the wheel shows demo numbers. This page proposes the rule and a first roster. No lane value, claim, detent or pinned fixture changes before a signature.

## Finding

The demo numbers follow two different rules. E01 leaves out its own world, its motive and its newform. M04 counts its own world and an L-function. One rule for both turns 3 and 5 around.

| Record | Demo | Count | Worlds | Reason for the difference |
|---|---|---|---|---|
| F01 | 2 | 2 | C*-algebras, finite étale schemes | None |
| C01 | 1 | none | | The ternary set C02 is one choice of metric |
| E01 | 3 | 5 | Complex tori, filtered spaces, Galois representations, motives, automorphic representations | h¹(E) and the newform were left out |
| M04 | 5 | 3 | Galois representations, automorphic representations, marked orbits | The motive itself and its L-function were counted |
| B03 | 2 | none | | B02 is the family that contains B03. B01 needs k = ℂ and a comparison theorem |
| B04 | 1 | none | | B03 is the source of the construction |
| R04 | 1 | none | | The groupoid R02 is the source of the construction |
| H01 | 1 | 1 | Homotopy types | BG₂ replaces the representation on ℝ⁷ |
| H03 | none | 1 | Homotopy types | BSpin(7) replaces the representation on ℝ⁸. Claim 0243 says 1 |
| A05 | 2, or 4 with conjectures | none | | A07 is a quotient in the same world, A08 an orbit, A09 a number, A12 a proposal |

“None” means that nothing is registered. It does not mean zero.

## Proposed rule

1. A **world** is a category with a stated sameness, base and coefficients. The roster lists fourteen.
2. A **manifestation** is an object of a world that the record fixes up to the sameness of that world, through a functor or an established theorem. Something that needs a further choice does not count. Examples are a metric, a regular model or one representation among many.
3. The home world of the record does not count.
4. L-functions, periods and other values are measurements. They do not count as worlds.
5. A world counts once, however many descriptions, primes ℓ or primes p it is shown for.
6. Every entry cites an unblocked claim about the record, its image or the chart arrow between them. A conjectural entry counts only under the inclusive filter.
7. Without a signed roster the lane has no value. A record without an entry stays unknown.

## Roster for review

| Record | World | Image | Witness | What the image keeps |
|---|---|---|---|---|
| F01 | Unital C*-algebras | F02 at n = 3 | 0005, 0010 | The set |
| F01 | Finite étale schemes over k | F03, three copies of Spec k | 0016 | The set |
| E01 | Pointed complex tori | E02 | 0076, 0060 | The curve over ℂ |
| E01 | Filtered ℚ-vector spaces | E05 | 0220 | Dimension two and one step. All E01 give isomorphic objects |
| E01 | ℓ-adic Galois representations | E06 | 0069 | The curve up to isogeny over ℚ |
| E01 | Chow motives over ℚ | h¹(E) | 0072 | The curve up to isogeny over ℚ |
| E01 | Automorphic representations | f_E | 0073, 0079 | The curve up to isogeny over ℚ |
| M04 | ℓ-adic Galois representations | M05 | 0115, 0251 | The motive |
| M04 | Automorphic representations | M07 | 0116, 0254 | The character |
| M04 | Line systems on marked orbits | A10, odd p | 0119, 0114 | One value χ₋₄(p). Arithmetic Frobenius is the return |
| H01 | Homotopy types | B01 at G = H01 | 0225, 0226 | The group, up to isomorphism. Maps are lost |
| H03 | Homotopy types | B01 at G = H03 | 0225, 0226 | The group, up to isomorphism. Maps are lost |

The last column is a note for the reader and enters no count. E05 shows why. It is a full manifestation and separates no two curves. Strength belongs to LN-R02. The statements on isogeny rest on Faltings (1983). The two statements on BG rest on Notbohm, *J. London Math. Soc.* 52 (1995), and Jackowski, McClure and Oliver, *Ann. of Math.* 135 (1992). None of these is a claim yet.

## Decisions for the owner

| Question | Recommendation |
|---|---|
| Does the home world count? | No. Then a record with one realization has breadth 1 |
| Do L-functions count? | No. They become observations |
| Do theorems such as modularity count beside functors? | Yes. The charts already draw both, and the entry says which one it is |
| May a family record such as B01 serve as image when its parameter is bound? | Yes, with the binding written in the entry |
| What does the wheel show for a record without entries? | The gutter for unknown values |

## After a signature

1. A reviewer for arithmetic signs the entries of E01 and M04, a reviewer for topology those of F01, H01 and H03.
2. The lane is computed from the signed roster. Claims 0059, 0099, 0142 and 0243 are replaced by the computed values. Claims 0035, 0042, 0051, 0167 and 0168 stay blocked, because nothing is registered for them.
3. The wheel positions of E01 and M04 change, and five records move to the gutter. That needs a dated freeze entry and new [pinned fixtures](PINNED_FIXTURES.md) in the same commit.

To go back, remove the signature and regenerate. No record or relation is touched.
