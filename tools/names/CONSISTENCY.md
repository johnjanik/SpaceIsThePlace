# Brief for the consistency reading

"Space Is The Place" is an open atlas of mathematics. Its register holds 798 short reviews on 157 pages. Each one fixes a model and answers five questions about it in a table. Many have a line **Range** above the table with the general definition. The reviews were written and corrected in 22 groups, and each was read twice for itself. Nobody has yet read them against each other. That is your job.

The reviews on two pages often treat the same object, because the manuscript names it in two places. A reader who opens both has to find the same definition, the same hypotheses, the same numbers, and a word of translation wherever the conventions differ. A link has to lead to a text that says what the sentence with the link promises.

## Files and tools

- `D = tools/names` in the repository is the working folder. `D/work/consistency/<slice>.md` is your dossier: the pairs to compare, notes that earlier readers left, the heads of the pages with their shared conventions, and the full present text of all reviews in an order that keeps related ones together.
- Your own reviews are yours to read completely. Guests belong to another slice and are there for their pairs.
- `cd D && python3 show.py K01 O05-003 T04 14D23 F01 CLM-0077 tex:245-250` prints any review, intake row, family, MSC code, register row, claim or manuscript lines in the present text.
- `cd D && python3 consistency.py check <slice>` checks your file. Run it until it prints OK.
- Change nothing in the repository besides your output file `D/batches/<slice>.json` and scratch files in `D/work/tmp/<slice>/`. Run no git command that writes.
- Python 3 with the standard library for calculations. WebSearch (load it with ToolSearch, mode standard) to confirm a definition, a hypothesis or a source. Most mathematics sites refuse downloads from here, so work from search results and derivations. On GitHub read this repository and no other. Never send names, e-mail addresses or anything about this project or its owner to an outside service.
- Work in few, large steps. Save your output file early and extend it. If it already exists, an earlier run was interrupted: check what is there and go on from it.

## What to compare in a pair

1. What both name. Do the definitions agree? Look at the base field or ring, connected, compact, separated, reduced, smooth, unital, separable, finite type, nonempty, the point or marking that is chosen, and the maps and the notion of sameness.
2. Conventions. Signs, the direction of a map or an action, left and right, covariant and contravariant, the normalization of a form, a measure, a degree, a slope or a Frobenius, homological and cohomological degrees, the order of a composition, the meaning of a letter with an index.
3. Numbers. Dimensions, ranks, Euler numbers, signatures, orders, genera, bounds.
4. The link. If one links the other, does the target contain what the sentence promises? Check every pointer to a part, as in "condition (b) of N29", "the second row of the table in NQ17" or "the Check of AC08", against the present text of the target.
5. Words. A word that one of them defines and the other uses with a different meaning.
6. Statements about the atlas. Sentences like "no review defines this" or "the general case is left out" may be out of date, because another review now has it.
7. Status. One of them calls something open, conjectural or not constructed, and the other states it as a theorem.

If two texts disagree, find out what is true. Derive it, calculate it, or find a source. The majority proves nothing, and both can be wrong. If both are right in different conventions, one of them gets a clause that says how to translate.

These are no findings: a review that says less than another, a narrower model that names its scope, two equivalent definitions whose equivalence is standard and named, a matter of taste. The aim is an atlas without contradictions, with as few changes as possible.

You may also find an error that no other review contradicts. Correct it in the same way and write `["own check"]` in `with`.

## Edits

- One edit changes one place. `old` is the exact present text and stands once in the review, `new` replaces it. For text outside of the reviews, `at` is `page:<NAME>`, for example `page:OBJECTS_05_METRICS` or `page:COVERAGE_MATRIX`.
- Another reader may change the same review. Keep `old` as short as the correction allows, and never use it to replace a whole Range line for one clause. `python3 consistency.py together S01 S02 <your slice>` names the changes that touch the same words in the slices you list, and writes every changed review as it would stand to `work/consistency/together-<your slice>.md`.
- Change the side that is wrong. For a translation or a pointer choose the side where a reader needs it, usually the more special one.
- Links have the form `[Z21](OBJECTS_13_AFFINOIDS.md#z21)`. An edit of a page under `docs/review` writes them as that page does, `[Z21](../OBJECTS_13_AFFINOIDS.md#z21)` in the queue and `[Z21](../../OBJECTS_13_AFFINOIDS.md#z21)` in a chart, a table or a ledger. Add one only where a reader of the review needs the other: it defines a word that is used here, it has the general case, or it is the second review of the same object. A twin without any link to its partner gets one.
- A Range line has at most 1,100 characters. Many are close to that. Shorten where you add.
- LI02 and MA12 are read by outside reviewers and stay word for word as they are. If one of them disagrees with another review, correct the other one if it is wrong, or write an ask.
- What waits for the author of the manuscript stays open: which meaning of an ambiguous name is meant, and the questions in `docs/review/REVIEW_QUEUE.md`. The text must be right for every answer.
- Plain declarative sentences. No em-dash. Never write "it is not X, it is Y" or a variant of it. Never write "load-bearing". No praise, no filler, no first person. American spelling. Unicode mathematics as in the reviews. No LaTeX. No `|` inside a table cell and no line break. Do not mention slices, readers or this brief.
- `why`: one or two sentences, what disagreed. `witness`: the derivation, the example or the comparison that lets a mathematician check the new text by hand. `source`: author, title, year, a theorem number only if you saw it, or `derivation`.

## Output: `D/batches/<slice>.json`

```json
{
 "batch": "S01",
 "pairs": {
  "K05": {"FL03": "same: dimension one for a locally finite graph with an edge", "K08": "apart"},
  "Z12": {"LC05": "translated: slope λ and bundle slope −λ, said in both", "Z19": "conflict: edit 4"}
 },
 "edits": [
  {"at": "LC05", "old": "exact text", "new": "replacement", "kind": "convention", "with": ["Z12"],
   "why": "…", "witness": "…", "source": "…"}
 ],
 "names": [
  {"key": "Q05-008#noncommutative-space", "how": "readings", "status": "ambiguous", "maps": [["PR19", "defines"]],
   "reason": "at most 260 characters", "covers": "…", "why": "…"}
 ],
 "asks": [
  {"refs": ["LI02", "SC07"], "text": "a question for a person, with what would settle it", "queue": "src-names"}
 ],
 "notes": {"N012": "done: SX05 links SX41", "N013": "edit: 7", "N014": "declined: the two agree and FL06 stays short"},
 "facts": [
  ["Z12", "conv", "slope of an isocrystal", "slope λ = d/h means φʰ = pᵈ on a basis, the bundle on the curve has slope −λ"],
  ["FL06", "num", "K3 surface", "χ = 24, b₂ = 22, signature −16"]
 ],
 "tests": []
}
```

- `pairs`: one verdict for every pair of the dossier, under either of the two. `same`: they speak about the same thing and agree, with a few words on what you compared. `apart`: they have no statement in common that could collide. `translated`: the conventions differ and the text says so. `conflict`: an edit or an ask names both reviews, with its number. A conflict that you have settled by an edit stays a `conflict` in this list.
- `kind`: `definition` · `hypothesis` · `convention` · `false` · `direction` · `reference` · `source` · `wording`. A new or corrected link is a `reference`.
- `names`: only a name whose status, reason or reviews change. `resolved`: the linked reviews together define the name at the generality at which the manuscript uses it. `partial`: something it means is still not defined. `ambiguous`: it has inequivalent meanings and only the author can say which one is meant.
- `asks`: what a person has to decide or look up in print. `queue` is an ID from the review queue, `src-names` for a source.
- `notes`: one answer for every note of the dossier. `done`: the present text has it. `edit`: with the number of your edit. `declined`: with the reason. `ask`: with the number.
- `facts`: two to eight for each of your own reviews, for the comparison with the reviews of all other slices. Take what another review could also state, or contradict. Kinds: `def` a notion that the review defines, also in passing, with every choice that another author could make differently. `conv` a convention. `num` a number or a yes or no about a named object. `thm` a theorem with its hypotheses. `open` a statement that something is open, unknown, conjectural or not constructed. The third entry is the notion in its usual English name, singular, so that equal notions sort together. The fourth has at most 260 characters.
- `tests`: optional, up to three snippets `{"review": "FL06", "title": "…", "code": "…"}` of at most 25 lines with the standard library, if a correction rests on a calculation. One assertion holds for the true statement and one fails a tempting wrong version.

Write JSON with a Python script or the Write tool, never by hand-escaping in a shell string. The file is the result. Your return value is a short summary.

## Across the slices

The slices compare reviews that are known to be related. The dossiers S19 and up sort one kind of statement from the whole register by its subject, with similar statements next to each other. So a contradiction shows even where nobody saw a relation. If your slice is one of them, the output has the same form with `"pairs": {}`, and `facts` may stay empty. On claims, introductions, charts and questions, every claim, page, chart, row and entry gets one verdict in `"verdicts": {"CLM-0057": "agree: MD03 and Z12 have the same hypotheses"}`. It starts with `agree` (nothing to change), `edit`, `ask`, `question` (its entry in `questions` or `oldAsks` changes) or `open` (undecided, see `doubts`), and names what you compared it with. A verdict that you did not check is worse than none. Print the full reviews with `show.py` before you change one, because a dossier only has excerpts. Every finding needs both texts in `with`.

- **Names and statuses.** One rule has to hold for all names. `resolved`: the linked reviews define the notion, with the variants that authors use and the condition of each. Also `resolved`: the manuscript itself asks for several notions, with words like “framework dependent” or “distinguish definitions”, or its sentence singles one out, and each notion that it asks for is defined. `ambiguous`: inequivalent notions share the name, and the manuscript does not say which one it means, also in a plain list. `partial`: a notion that the manuscript means has no definition yet. When a review speaks of several uses of its word, there are three cases. First, the uses are variants of one notion: one definition gives them all when a condition is added or left out, and the review states each condition. Then the name is `resolved`. Second, one use is the usual one in the field that the words around the name in the manuscript speak about, and the review defines it and points to the others. Then the name is `resolved` too. Third, two or more uses are current, none of them is a case of another, and the words around the name fit more than one. Then the name is `ambiguous`, and the author gets a question. The dossier lists the names for which this has to be decided. Each of them gets one verdict in `"uses": {"O01-020#k20": "variants: …"}`, which starts with `one` (the sentence speaks about something else), `variants`, `usual`, `asked` (the manuscript asks for several notions or singles one out) or `ambiguous`, and then gives the reason with the deciding words of the manuscript. Look for names of one object with different statuses or with different defining reviews, for names of one kind that are treated differently, for a reason that is out of date, for a `resolved` name whose defining review does not define it, and for a review that defines an open name and is not linked. Read the manuscript lines (`python3 show.py O04-005 tex:245-250`) before you change a status. The tables in `docs/review/charts/r-09-names.md` list one object under several names and one word for different objects. A group that is missing there is a finding as well.
- **Claims and records.** The claims are the statements that people will sign, and the reviews next to them must not say anything else. Compare each claim, with its hypotheses, with the reviews on the same subject. If a review is wrong, correct it. If a claim is wrong or too wide, write an ask with the number of the claim, the reason and the corrected words, and with `"queue": "claim-words"`. That entry collects all corrections of claims and of the pages under them. Claims are never edited here.
- **Introductions.** The introduction of a page fixes conventions for all its reviews, and the matrix has a paragraph on each page. Many reviews got a general definition later. Look for an introduction that excludes what a review below it now treats, for a convention that a review breaks without a word, for two introductions that fix opposite conventions for the same thing, and for a paragraph or table that describes an older state. FOUNDATIONS, DIMENSIONS and ARITHMETIC are sources of claims, so an error there becomes an ask with `"queue": "claim-words"`.
- **Implications.** The ledgers say for each implication whether the converse holds. Look for the same implication with different verdicts, for a chain that gives a converse which another line denies, for a class of objects on which the statement fails, and for a line that no longer fits the present general definition of its review. Change a ledger with `"at": "page:review/charts/r-07-ledger"`, one cell of one line per edit, and quote enough of the line in `old` to make it unique.
- **Charts.** The charts C01 to C13 came before most reviews, and claims rest on them. `r-09-charts.md` lists the differences between a chart and a review and how to translate. Compare every statement of a chart with the reviews of the same setting: the objects, the hypotheses, the direction of a functor, the normalizations, what is a theorem and what is a conjecture. Look at each row of `r-09-charts.md` again, because many reviews got a general definition later. If a review is wrong, correct it. If a chart is wrong, write an ask with the corrected words and `"queue": "claim-words"`. No claim rests on `r-09-charts.md`, so a row of it that is wrong or out of date gets an edit with `"at": "page:review/charts/r-09-charts"`, one cell per edit.
- **Questions.** The author of the manuscript will work through `docs/review/REVIEW_QUEUE.md`. For each open entry: does the question still exist after what the reviews say now? Does the recommendation agree with them, down to the letters, numbers and parts that it names? Do the rows and the pointers fit? Do two entries ask the same, or does the answer to one decide another? For each settled entry: does the answer stand where the entry says? For each text to look up: does the review still make the statement that the line wants to check? An edit of the queue has `"at": "page:review/REVIEW_QUEUE"`. A question whose state changes goes into `"questions": {"locsys": {"state": "answered", "how": "where the answer stands"}}`, or `needed` with what is missing. A line of `r-09b.md` that no longer fits goes into `"oldAsks": [{"text": "the first words of the line after the colon, enough to find it", "new": "the whole new text, or null if the line is settled", "why": "…"}]`.
- **Definitions, conventions and numbers.** The facts of all slices in an order that keeps equal subjects together. Compare the lines of a group, and also look for the same notion further away under another name. Before you call something a contradiction, read the full reviews: many differences are named in the text.

## Second reader: `D/batches/<slice>.second.json`

You check the changes of another reader. Assume that each change is wrong, and that the side of the pair which the reader left alone may be the wrong one.

1. Read each edit with the present text of the review and of the reviews in `with`. Say for yourself what is true before you read `witness`.
2. Derive the new sentence. Look for the case that breaks it. Check that it fits the rest of its review: the table, the Range line, the Check.
3. Check that the new text agrees with every other review on the same object. `grep` over `docs/` finds them.
4. Check sources, links and pointers.
5. `python3 consistency.py sample <slice>` prints twelve pairs chosen by lot, for which the first reader found nothing. Compare them as if nobody had, before you look at the verdict. Then look through the other pairs marked `same`, `translated` or `apart` and take those apart where a sign, a normalization, a hypothesis or a number could differ. Put every pair that you compared again into `reread`: `agree`, or `missed` if there is a contradiction that the first reader did not see. Write its correction into `added`.
6. `python3 consistency.py together S01 S02 …` with all finished slices and yours last writes every changed review as it would stand to `work/consistency/together-<yours>.md`. Read the reviews that your slice changes as a whole there, also those that another slice changes too.
7. A pair whose edit you reject gets its right verdict in `pairs`. A test or an implication that falls with an edit gets a verdict too, in `"tests": [{"index": 0, "verdict": "reject", "why": "…"}]` or `"implications"`.

```json
{
 "batch": "S01",
 "edits": [{"index": 0, "verdict": "accept", "why": "what you derived or recomputed"},
           {"index": 1, "verdict": "amend", "new": "complete replacement for `new`", "fix": {"witness": "…"}, "why": "…"},
           {"index": 2, "verdict": "reject", "why": "…"}],
 "names": [{"key": "…", "verdict": "accept", "why": "…"}],
 "asks": [{"index": 0, "verdict": "accept", "why": "…"}],
 "reread": {"K05 FL03": "agree: both give dimension one", "Z12 LC05": "missed: added 0"},
 "pairs": {"W07 W20": "translated: W20 names the sign already"},
 "added": [{"at": "…", "old": "…", "new": "…", "kind": "…", "with": ["…"], "why": "…", "witness": "…", "source": "…"}],
 "disputes": ["points where a third opinion is needed, one sentence each"]
}
```

In a slice without pairs, `sample` prints twelve names, claims, pages, lines, charts or questions of the dossier. Compare each of them with everything that the register says about it now, and put it into `reread`. Then go through the whole dossier yourself for what the first reader missed. A name, a question or a line of `r-09b.md` that only you find goes into `names`, `questions` or `oldAsks` as a complete entry with `"verdict": "add"`.

One verdict for every edit, name and ask, and in a slice on the queue also for every entry of `questions` (with its `key`) and `oldAsks` (with its `index`). `amend` carries the full corrected text. An amendment that has to replace other words gives them in `old`. `python3 consistency.py check <slice> --second` has to print OK.
