export const meta = {
  name: 'consistency-reading',
  description: 'Read related reviews of the atlas side by side: one reader per slice compares every pair, corrects contradictions and lists facts for the global comparison',
  phases: [
    { title: 'Side by side', detail: 'one reader per slice: a verdict for every pair, edits where two reviews disagree, facts for the comparison across slices' },
    { title: 'Second reading', detail: 'an independent reader tries to refute every change' },
  ],
}

// args: { dir: '<absolute path of tools/names>', slices: ['S01', …], phase: 'read' | 'second' }
const D = args && args.dir
const list = (args && args.slices) || []
const what = (args && args.phase) || 'read'
if (!D || !list.length) throw new Error('args needs dir and slices')

const strings = d => ({ type: 'array', items: { type: 'string' }, description: d })
const READ = {
  type: 'object',
  properties: {
    slice: { type: 'string' },
    validator: { type: 'string', description: 'last line printed by consistency.py check' },
    pairs: { type: 'integer' }, same: { type: 'integer' }, translated: { type: 'integer' }, conflict: { type: 'integer' }, apart: { type: 'integer' },
    edits: { type: 'integer' }, links: { type: 'integer', description: 'edits that only add or correct a link' },
    contradictions: strings('each real contradiction between two reviews, one sentence with both IDs and what is true'),
    errors: strings('false statements found that no other review contradicts, one sentence each with the ID'),
    doubts: strings('what you could not settle, or what a reader of another slice should compare'),
  },
  required: ['slice', 'validator', 'pairs', 'same', 'translated', 'conflict', 'apart', 'edits', 'links', 'contradictions', 'errors', 'doubts'],
}
const SECOND = {
  type: 'object',
  properties: {
    slice: { type: 'string' },
    validator: { type: 'string', description: 'last line printed by consistency.py check --second' },
    accepted: { type: 'integer' }, amended: { type: 'integer' }, rejected: { type: 'integer' }, added: { type: 'integer' },
    reread: { type: 'integer', description: 'pairs compared again' }, missed_pairs: { type: 'integer', description: 'of them with a contradiction that the first reader had not seen' },
    sample_missed: { type: 'integer', description: 'of the twelve pairs chosen by lot, those with a contradiction that the first reader had not seen' },
    errors: strings('mathematical errors in the changes of the first reader, one sentence each with the ID'),
    missed: strings('contradictions that the first reader had missed, one sentence each'),
    disputes: strings('points where a third opinion is needed'),
  },
  required: ['slice', 'validator', 'accepted', 'amended', 'rejected', 'added', 'reread', 'missed_pairs', 'sample_missed', 'errors', 'missed', 'disputes'],
}

const common = s => `Use ${D}/work/tmp/${s}/ for scratch files. Work in few, large steps: put several checks into one script and one call, print only what you need, do not read a file twice. Tool output above about 30 KB is cut, so print long files in parts of about 28,000 characters and send several of these calls in one turn. Send several independent searches in one turn. Besides that folder and your own output file change nothing in the repository, and run no git command that writes. Your return value is only the short summary, the file is the result.`

const read = s => `Read ${D}/CONSISTENCY.md completely first. It is your contract. You are the reader of slice ${s}.

Then read ${D}/work/consistency/${s}.md completely, from the first line to the last: the pairs, the notes, the heads of the pages and all reviews. Compare every pair of the list as the brief describes and give each one a verdict. When two reviews disagree, find out by a derivation, a calculation or a search which one is right, and write the edit. Answer every note. Collect the facts of your own reviews while you read them.

What counts is whether two reviews contradict each other or a definition, a sign, a number, a hypothesis or a pointer is wrong. Read with that question in mind and compare the exact words. Do not skip pairs that look harmless, and do not call a pair the same before you have looked at the statements that both make. Style is no subject.

Write ${D}/batches/${s}.json with a Python script. Save it after the first reviews and extend it. If it already exists, an earlier reader was interrupted: check what is there and go on. Before you finish, list the finished files with \`ls ${D}/batches/S??.json\` and run \`python3 consistency.py together\` with these slices and yours last. If one of your edits touches words that another slice changes, choose other words or leave the change to the other slice and say so in the note of the pair. Finish when \`cd ${D} && python3 consistency.py check ${s}\` prints OK.
${common(s)}`

const second = s => `Read ${D}/CONSISTENCY.md completely first. It is your contract. You are the second reader of slice ${s}.

The first reader compared the pairs in ${D}/work/consistency/${s}.md and wrote ${D}/batches/${s}.json. Follow the order given under "Second reader". For each edit print the present text of the review it changes and of the reviews it was compared with (\`cd ${D} && python3 show.py ID ID …\`), decide for yourself what is true, and only then read the reason. Look for the case that breaks the new sentence, and for a third review that says something else. Then compare the pairs of the sample and further pairs as described there, for a slice that has pairs.

If ${D}/work/consistency/doubts.md exists, it lists what the first readers of all slices could not settle. Settle the points that concern the reviews of your slice where a derivation or a search can do it, also those that another slice raises. A point that stays open and matters goes into \`disputes\`.

Write ${D}/batches/${s}.second.json with a Python script, and do not change the first reader's file. Save early and extend. If your file already exists, an earlier reader was interrupted: check what is there and go on. Finish when \`cd ${D} && python3 consistency.py check ${s} --second\` prints OK.
${common(s + '-second')}`

phase(what === 'read' ? 'Side by side' : 'Second reading')
const results = await parallel(list.map(s => () =>
  agent(what === 'read' ? read(s) : second(s), {
    label: `${what}:${s}`,
    phase: what === 'read' ? 'Side by side' : 'Second reading',
    schema: what === 'read' ? READ : SECOND,
  }).then(r => {
    if (!r) log(`${s}: returned nothing`)
    else if (what === 'read') log(`${s}: ${r.pairs} pairs, ${r.conflict} conflicts, ${r.edits} edits (${r.links} links), validator ${r.validator}`)
    else log(`${s}: ${r.accepted} accepted, ${r.amended} amended, ${r.rejected} rejected, ${r.added} added, validator ${r.validator}`)
    return r
  })))
const failed = list.filter((s, i) => !results[i])
if (failed.length) log(`incomplete slices: ${failed.join(', ')}`)
return { done: results.filter(Boolean), failed }
