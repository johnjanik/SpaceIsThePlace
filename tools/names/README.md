# How the pages of R09b are made

The packet [R09b](../../docs/review/charts/r-09b.md) reads again the 406 names of the manuscript that R09 left open. They are split into 22 batches of related names. This folder has the instructions for the readers, the finished texts and the scripts that write the pages. `python3 plan.py` shows which batches are published and which are open.

The scripts need Python 3.11 or newer, git 2.30 or newer and bash. `pdftotext` (package poppler or poppler-utils) reads the MSC2020 codes from the PDF in `docs/`. The first run extracts the base commit into `work/`. Git ignores this folder, and everything in it can be made again.

## The next batch

1. `python3 dossier.py A09 A10` writes the reading material to `work/dossier/`. `python3 newlist.py` writes `work/new_sections.md`, which lists what the finished batches have added and their notes on other reviews.
2. An author writes `batches/A09.json`. Then an independent second reader writes `batches/A09.second.json`. [BRIEF.md](BRIEF.md) is the contract for both, and `python3 validate.py A09` or `python3 validate.py A09 --second` checks the file. [names.workflow.js](names.workflow.js) runs both readings with agents. Its arguments are `{ dir: '<absolute path of this folder>', batches: [{ id: 'A09' }, { id: 'A10' }] }`.
3. `python3 delta.py A09` prints what the batch adds or changes, `python3 wdiff.py A09` what the second reader changed, and `python3 preview.py A09 --merged` the finished sections without the rulings. `python3 show.py K05 tex:245-250` prints any present text of the atlas.
4. Settle what the readers leave open in the files of the next section. Names of one object need one status, and [the list](../../docs/review/charts/r-09-names.md#one-object-under-several-names) shows which they are. When they stand in two batches, publish the two together, or add the name to the first batch by a ruling: `{"in": "names", "add": {"key": …, "how": "linked", "status": …, "maps": …, "covers": …}}`.
5. `./rehearse.sh A09 A10` writes the pages into `work/repo`, a copy of the last commit, and runs all checks. This takes about a minute. Read the result there, `git -C work/repo diff --cached` shows what changes. A correction made in that copy needs `./rehearse.sh --continue`. The next full rehearsal writes the copy again and keeps the old one in `work/replaced.patch`.
6. `./publish.sh` carries the result into the working tree and adds the batches to `published.txt`. Commit the pages, `published.txt` and the texts and rulings of these batches together, because the next rehearsal looks for a commit whose files give the published text. Files of a batch that is not finished can wait. Change none of the published files between the rehearsal and the commit.

`./rehearse.sh` without a batch is a test of this folder. It writes the published batches again and has to end without a difference. Pages that differ from the written text stand in the line `Edited by hand since then`. A correction of a published batch takes the same way: change its ruling, rehearse without a batch and publish.

After the last batch `python3 consistency.py 8` writes eight dossiers to `work/consistency/`. Each puts reviews that define the same name side by side for one more reading.

## What the integrator decides

| File | Content |
|---|---|
| `published.txt` | The published batches and their dates. The order of the lines is the order in which the texts go into the pages. The line `# Text` names the text that was published last |
| `rulings/<batch>.json` | Changes to the merged text of the two readers: replace words, set a field, drop an entry or add an edit. `apply_ruling` in `integrate.py` gives the form |
| `questions.json` | Questions of the [review queue](../../docs/review/REVIEW_QUEUE.md) that need more than the answers in the batches. `answered` moves a question to the settled ones, `needed` gives it new cells, and `new` adds one after another. An entry outranks the answers in the batches, so take it out when a batch settles its question. `with` says what changes in an entry once a later batch is merged, for example a link to one of its new sections. When the author answers, write `answered` with the answer in `how`, without links because two pages print it, give `from` if the question was `new`, and set the status of its names by a ruling |
| `asks.json` | Questions for a person, each with its batch and the question of the queue it belongs to. `src-names` collects the printed texts that a person should open |
| `quotes.json` | Quotations in older packets that changed in more than one place. `rehearse.sh` names a quotation that needs an entry and its key |
| `focus.json` | What the index in the coverage matrix says about new supplementary pages |
| `later.json` | One row of the queue that VI01 corrected after the base commit |

## How the pages are built

`integrate.py` starts from the text of the base commit and applies all batches of the list. So each publication needs the finished texts of all earlier batches, and none is ever applied twice.

Edits that were made by hand after a publication stay. `rehearse.sh` first writes the published batches alone, then the same with the new ones, and merges only the difference into the last commit. If an edit and the new text touch the same line, it stops and names the file.

## Rules

- The pages stay a draft until a person has reviewed them. Nothing here accepts a claim or takes a decision.
- LI02 and MA12 are cited by claims that outside reviewers read. They stay as they are until that review is over.
- The author of the manuscript decides what an ambiguous name means. A batch defines every reading and asks.
