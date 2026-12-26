# Brief for the second round on the names

"Space Is The Place" is an open atlas of mathematics. Its register holds more than 700 short review sections. Each one fixes a model (the line under the heading) and answers five questions about it in a table. A crosswalk connects every name of the manuscript `docs/SpaceIsThePlace.tex` with the reviews that define it. 406 of the 1,129 names were open when this round began, mostly because a review works one model and the manuscript uses the name in general. Your job is to close that gap for one batch of names: write the general definition where it is missing, correctly and with a source, or say precisely why a name has to stay open. Later a person reviews everything. So each text must carry what a mathematician needs to agree with it in one reading.

This is mathematical writing for experts. A wrong general definition is worse than a name that stays open. Before you write a sentence, try to break it: the empty case, n = 0 and 1, infinite, nonseparated, nonreduced, disconnected, characteristic p, no rational point, nontrivial center, noncompact, nonunital.

## Files and tools

- `D = tools/names` in the repository is the working folder. `D/work/dossier/<batch>.md` has everything for your batch: directions, open names with the reason why each is open and the manuscript lines, open points `P…`, fuller notes, questions that wait for the owner, and the full text of the reviews on your pages.
- `cd D && python3 show.py K01 O05-003 T04 14D23 14D F01 CLM-0077 tex:245-250` prints any review section, intake row, family, MSC code or code group, register row, live record, claim or manuscript lines, in the present text.
- `D/work/new_sections.md` lists what finished batches have added, and their notes on other reviews. The dossier still shows the older text.
- `cd D && python3 validate.py <batch>` checks an author's file, `python3 validate.py <batch> --second` checks a second reader's file. Run it until it prints OK.
- Read anything in the repository. **Change nothing in it** besides your output file and `D/work/`, and run no git command that writes.
- Python 3 (standard library, no numpy) for calculations, scratch files in `D/work/tmp/<batch>/`.
- WebSearch (load it with ToolSearch, mode standard) to confirm a definition, a hypothesis, or that a cited work exists with this author, title and year. Most mathematics sites refuse downloads from here, so work from search results and derivations. On GitHub read this repository and no other. Never send names, e-mail addresses or anything about this project or its owner to an outside service.
- Work in few, large steps. Print only what you need. Save your output file early and extend it, so that an interruption loses nothing. If your output file already exists, an earlier run was interrupted: check what is there and go on from it.

## What the statuses mean

`resolved`: the linked reviews together define the name at the generality at which the manuscript uses it: which objects, which maps, when two of them are the same. It accepts no statement about the name, and no live record is needed. `partial`: something the manuscript means is still not defined. `ambiguous`: the name has inequivalent meanings and only the author can say which one is meant.

Ways to settle a name, best first:

1. **linked**: another review of the register already defines what was missing. Add the map.
2. **widened**: a restriction in the review is not needed (then drop the word), or a line **Range** above the table states the general definition. The table keeps its worked model.
3. **new**: the name stands for an object that differs from every reviewed model. It gets a section of its own.
4. **readings**: the name is ambiguous. It stays `ambiguous`, but every reading now has a definition in the register, and the new reason names the review for each reading. The answer of the author then settles it with one word.
5. **open**: the name has no definition anywhere (a program, a conjectural object without fixed conditions, a physical theory without a mathematical definition), or the manuscript leaves a choice that changes the mathematics. Say exactly which. A name for which nobody has written down conditions stays open. A conjectural object whose conditions a review states is defined, and its existence is a separate matter.

A convention that only narrows the meaning needs no decision of the owner any more when the text defines the wide meaning and says what the narrow one adds. Use this wherever you can. It removes questions from the owner's list.

## The Range line

One paragraph, above the table, that begins with the general definition and ends with what the table keeps. At most 1,100 characters. If you need more, write a new section. It says:

- the objects in general with all hypotheses, the maps, and when two objects are the same, unless the table's answer holds word for word,
- which statements of the table fail outside the model, with the smallest example, if a reader could carry them over by mistake,
- where inequivalent definitions are in use: each with its condition, what implies what, and an example that separates them.

Example of the tone, for metric measure spaces: "**Range.** In general the measure is a Borel measure on a complete separable metric space that is finite on some ball around every point. Its total mass may be infinite, as for Lebesgue measure on ℝⁿ, and its support may be smaller than the space. Two such spaces are the same if a measure-preserving isometry exists between the supports. The table takes total mass one and full support. The transport distance of its Classification row needs a finite total mass."

## New sections

A section has: an ID from your list, the intake row it belongs to, a page, a short name for the model, one to three families (T01 to T45), MSC2020 codes with the main subject first, the five table rows, the four readings, and labelled paragraphs. Write as tersely as the existing sections do, print a few with `show.py SX17 G17 DC16` first. The four readings: **G** (Grothendieck: test objects, families, functor of points), **T** (Tannaka: tensor category, fiber functor, representations), **Cn** (Connes: algebras, operators, spectral data), **Sch** (Scholze: sites, coefficients, descent). When a reading has nothing to say about the object, say what is missing instead of inventing a relation.

Labelled paragraphs by row: every section has **Check.**, one worked example that could fail, and a new section also has **Evidence.** with its sources. Rows X…: Evidence starts with one of `Definition.` `Convention.` `Theorem.` `Example.` `Construction.` `Universal property.`, and **Loss.** says which information a comparison or realization forgets. Rows Q01: Loss. Q02: Condition and Loss. Q03 and Q04: Placement and Loss. Q05: Probe and Loss. Q06: Comparison and Loss. Q07: Bridge and Loss. Q08: Scope and Loss. Q09: Criterion and Loss. Q10: Spectrum and Loss. Q11: Evidence and Loss. From Q06 on the first of the two starts with a status of one to three words and a period, as `Theorem.` in Bridge and Scope, `Spherical.` in Spectrum or `Open requirement.` in Evidence. Comparison takes `Construction.` or `Theorem.`, and for Q06-021 `Proposal.`

## Rules for text

- Plain declarative sentences. No em-dash. Never write "it is not X, it is Y" or a variant of it. Never write "load-bearing". No praise, no filler, no first person. American spelling. Unicode mathematics as in the reviews (ℝ, ⊗, ≅, π₁, ∖). No LaTeX. No `|` inside a table cell and no line break.
- Do not mention batches, readers, this brief or "the register now". The text has to stand on its own.
- Prefer added text. Change an existing sentence only if it is false, or if the restriction in it is what keeps the name open.
- Cross-references to other reviews are links as in the pages: `[K05](OBJECTS_01_SETS.md#k05)`.
- `source`: author, title, year, and a theorem, chapter or page only if you are sure of it or saw it in a search result. A wrong number is worse than none. `derivation` is a valid source when `witness` contains the argument.
- Stacks Project tags only if they occur in `data/corpus/stacks/corpus.jsonl`.

## Author's output: `D/batches/<batch>.json`

```json
{
 "batch": "A01",
 "names": [
  {"key": "O01-012#k12", "how": "widened", "status": "resolved", "maps": [["K12", "defines"]],
   "covers": "one or two sentences: why the text now reaches everything the manuscript means here"},
  {"key": "O05-016#g16", "how": "readings", "status": "ambiguous", "maps": [["G16", "defines"]],
   "reason": "new reason, at most 260 characters, one review for every reading", "covers": "…"}
 ],
 "edits": [
  {"at": "K12", "old": "exact text, once in the section", "new": "replacement", "kind": "hypothesis", "why": "…", "witness": "…", "source": "…"},
  {"at": "G02", "range": "In general the measure is …", "why": "…", "witness": "…", "source": "…"},
  {"at": "page:OBJECTS_05_COMPARISON", "old": "…", "new": "…", "kind": "source", "why": "…", "witness": "…", "source": "…"}
 ],
 "new": [
  {"id": "SX23", "row": "X08-020", "page": "SUPPLEMENTAL_08_THREE", "model": "Model geometries of dimension three",
   "families": ["T13", "T23"], "msc": ["57K35", "53C30"], "scope": "phrase for the ledger, at most 110 characters",
   "table": {"Structure": "…", "Symmetry": "…", "Dimension": "…", "Classification": "…", "Realization": "…"},
   "G": "…", "T": "…", "Cn": "…", "Sch": "…",
   "paras": [["Evidence", "Definition. …"], ["Loss", "…"], ["Check", "…"]],
   "extra": "optional: a Markdown table or paragraph that stands before the labelled paragraphs",
   "link": {"to": "G17", "type": "ET12.adjunction", "text": "…", "reverse": "…"},
   "why": "why the name needs its own section", "witness": "what you derived or recomputed", "source": "…"}
 ],
 "newPages": {"SUPPLEMENTAL_08_THREE": {"title": "X08 · Model geometries, knots and surgery", "intro": "one or two sentences: conventions shared by the sections"}},
 "points": {"P012": {"state": "settled", "how": "K12 and K15 now allow infinite sets."}, "P013": {"state": "open", "how": "why it stays"}},
 "questions": {"spaces": {"state": "answered", "how": "P18 to P23 define the wide meaning and say what the usual convention adds."}, "cubes": {"state": "needed", "how": "…"}},
 "implications": [{"review": "K20", "if": "…", "then": "…", "on": "…", "converse": "fails", "witness": "…"}],
 "tests": [{"review": "K05", "title": "…", "code": "…"}],
 "notes": [{"refs": ["K05", "T03"], "text": "anything a person or another batch has to know, for example a contradiction on a page that is not yours"}]
}
```

- `names` has every name of the dossier exactly once. `maps` lists only what changes: a new review, or a review whose relation changes (`defines`, `illustrates`, `compares`, `qualifies`, `mentions`). A resolved name needs at least one review that `defines` it. `reason` is required unless the status is `resolved`. `covers` of a name that stays open says what the reviews already define.
- `newPages` opens the pages of your directions that do not exist yet. If a finished batch has opened such a page already, repeat its title and its intro word for word and put a further convention into your section.
- `at` is a section ID on your pages, or `page:<name>` for text outside of the sections or in the source paragraphs. `kind`: `definition` · `hypothesis` · `convention` · `false` · `direction` · `reference` · `source` · `wording`. A `range` edit needs neither `old` nor `kind`.
- `why`: one or two sentences. `witness`: the example, derivation or comparison that lets a mathematician check the text by hand, with the test that a wrong version of the definition would fail. `source` as above.
- `points`: every `P…` of the dossier. For a missing source: find the real source, add it to the source paragraph of the page (kind `source`), and settle the point. If you cannot confirm it, leave the point open and name the best candidate.
- `questions`: every question of the dossier that touches your names. `answered` if the text makes the choice unnecessary, `needed` if the owner still has to choose.
- `implications`: statements "every A is a B" that your new text makes or uses, with a verdict on the converse (`holds`, `fails`, `open`) and a witness. Two to ten per batch.
- `tests`: two to five short standard-library snippets (at most 25 lines, well under a second) that compute something your new text says, exactly, with one assertion that the true statement holds and one that a tempting wrong version fails.
- Types for `link`: ET01 instance-of, subclass-of, subcategory-of, full-subcategory-of · ET02 bind-parameters, specialize-statement · ET03 functor, apply-functor, forget-structure · ET04 sameness-witness · ET05 specializes-to, degenerates-to, boundary-stratum-of, compactifies, stabilizes-to · ET06 invariant-of, realization-value, measurement · ET07 mapping-object, choose-model, glue, quotient, limit · ET08 morphism, embedding, isogeny, equips, reduces-structure · ET09 lies-over, section, base-change, generic-fiber-of, special-fiber-of · ET10 classifying-map, represents, corepresents, universal-family, rigidifies · ET11 span, hecke-correspondence, integral-transform · ET12 natural-transformation, adjunction, commutes, cartesian, reconstructs

## Second reader's output: `D/batches/<batch>.second.json`

You read the batch of another author. Assume that every new sentence is wrong until you have derived it or found it stated by a source. Work in this order:

1. Read the open names and the manuscript lines in the dossier. For each name write down for yourself what it means in general.
2. Read `D/batches/<batch>.json`, and print the edited sections with `python3 preview.py <batch>`. For every Range line, changed sentence and new section check: is the definition correct as stated, are the hypotheses complete, are maps and sameness right, does each example do what is claimed, is each implication true in the stated direction, does the converse verdict hold, do the statements of the table that are said to survive really survive?
3. For every name marked `resolved` try to refute it: name something that the manuscript means and no linked review defines.
4. Check the sources. Does the work exist with this author, title and year, and does it treat this? Remove or repair what you cannot confirm. Check MSC codes with `show.py`.
5. Run every test, then break its mathematical input and see that it notices.

```json
{
 "batch": "A01",
 "edits": [{"index": 0, "verdict": "accept", "why": "what you derived or recomputed"},
           {"index": 1, "verdict": "amend", "new": "complete replacement for `new` or `range`", "why": "…"},
           {"index": 2, "verdict": "amend", "fix": {"source": "…"}, "why": "…"},
           {"index": 3, "verdict": "reject", "why": "…"}],
 "new": [{"id": "SX23", "verdict": "amend", "fix": {"table": {"Symmetry": "…"}, "Cn": "…", "paras": [["Check", "…"]]}, "why": "…"}],
 "names": [{"key": "O01-012#k12", "verdict": "accept"}, {"key": "…", "verdict": "amend", "status": "partial", "reason": "…", "maps": [["K12", "illustrates"]], "why": "…"}],
 "points": [{"id": "P012", "verdict": "accept"}],
 "implications": [{"index": 0, "verdict": "amend", "fix": {"witness": "…"}, "why": "…"}],
 "tests": [{"index": 0, "verdict": "accept", "why": "…"}],
 "added": [{"at": "K13", "old": "…", "new": "…", "kind": "false", "why": "…", "witness": "…", "source": "…"}],
 "disputes": ["points where a third opinion is needed, one sentence each"]
}
```

One verdict for every edit, new section, name, point, implication and test. `amend` always carries the full corrected text, so that nobody has to guess. In `fix` give only the fields that change, `paras` replaces the paragraphs with the same label. The packet prints `why`, `witness` and `source` of every edit, so correct them in its `fix` when they are wrong or no longer fit. Names and points take only `accept` and `amend`. The `maps` of an amendment replace the author's list, `[]` empties it, and without the field the list stays. `added` holds errors in the reviews that you found and the author did not, applied after everything else. Amend instead of rejecting whenever a correct text exists.

Write JSON with a Python script or the Write tool, never by hand-escaping in a shell string. Finish only when the validator prints OK. The file is the result, your return value is only a short summary.
