export const meta = {
  name: 'names-second-round',
  description: 'Settle open manuscript names batch by batch: one author writes the missing definitions, then an independent second reader tries to refute them',
  phases: [
    { title: 'Write', detail: 'one author per batch: general definitions, new sections, sources, verdict per name' },
    { title: 'Second reading', detail: 'one independent reader per batch derives every new sentence again and tries to refute it' },
  ],
}

// args: { dir: '<absolute path of tools/names>', batches: [{ id: 'A09' }, { id: 'A10', written: true }] }
// written: the author's file is finished, only the second reading is missing
const D = args && args.dir
const list = (args && args.batches) || []
if (!D || !list.length) throw new Error('args needs dir and batches')

const strings = d => ({ type: 'array', items: { type: 'string' }, description: d })
const WRITE = {
  type: 'object',
  properties: {
    batch: { type: 'string' },
    validator: { type: 'string', description: 'last line printed by validate.py' },
    resolved: { type: 'integer' }, stillPartial: { type: 'integer' }, ambiguous: { type: 'integer' },
    ranges: { type: 'integer', description: 'number of Range lines' },
    newSections: strings('IDs of new sections'),
    corrections: strings('false sentences found in existing reviews, one sentence each with the ID'),
    doubts: strings('statements of your own text that you are least sure of, one sentence each'),
  },
  required: ['batch', 'validator', 'resolved', 'stillPartial', 'ambiguous', 'ranges', 'newSections', 'corrections', 'doubts'],
}
const SECOND = {
  type: 'object',
  properties: {
    batch: { type: 'string' },
    validator: { type: 'string', description: 'last line printed by validate.py --second' },
    accepted: { type: 'integer' }, amended: { type: 'integer' }, rejected: { type: 'integer' },
    errors: strings('mathematical errors in the new text, one sentence each with the ID'),
    nameChanges: strings('names whose status you changed, with the reason'),
    disputes: strings('points where a third opinion is needed'),
  },
  required: ['batch', 'validator', 'accepted', 'amended', 'rejected', 'errors', 'nameChanges', 'disputes'],
}

const common = b => `Use ${D}/work/tmp/${b}/ for scratch files. Work in few, large steps: put several checks into one script and one call, print only what you need, do not read a file twice. Send several independent searches in one turn. Besides that folder and your own output file change nothing in the repository, and run no git command that writes. Your return value is only the short summary, the file is the result.`

const write = b => `Read ${D}/BRIEF.md completely first. It is your contract. You are the author of batch ${b}.

${D}/work/new_sections.md lists the sections and general definitions that finished batches have added since the dossier was written, and their notes on other reviews. Link to them and map names to them, and define nothing twice.

Then read ${D}/work/dossier/${b}.md completely. It contains your directions, the open names with the reason why each is open, the manuscript lines, the open points and the reviews on your pages. Settle every name in it as the brief describes, write ${D}/batches/${b}.json and run \`cd ${D} && python3 validate.py ${b}\` until it prints OK. Look at the finished text once with \`python3 preview.py ${b}\`.

The aim is that as many names as possible become resolved because their general definition now stands in the register, correct in every case a specialist would try. Work through all names in order without skipping any. Save the file after the first few names and extend it. If ${D}/batches/${b}.json already exists, an earlier author was interrupted: check what is there and go on.
${common(b)}`

const second = b => `Read ${D}/BRIEF.md completely first. It is your contract. You are the second reader of batch ${b}.

${D}/work/new_sections.md lists the sections and general definitions that finished batches have added. A new text that defines the same thing again has to agree with them and link to them.

Follow the order given there under "Second reader's output": first ${D}/work/dossier/${b}.md and your own view of each name, then the author's file ${D}/batches/${b}.json with \`cd ${D} && python3 preview.py ${b}\`. Derive every new sentence again. Look for the case that breaks it. Confirm each source with a search or remove it. Then write ${D}/batches/${b}.second.json and run \`cd ${D} && python3 validate.py ${b} --second\` until it prints OK. Look at the result once with \`python3 preview.py ${b} --merged\`.

Do not change the author's file. Save your file early and extend it. If ${D}/batches/${b}.second.json already exists, an earlier reader was interrupted: check what is there and go on.
${common(b + '/second')}`

const results = await pipeline(
  list,
  b => b.written ? { validator: 'finished earlier' } : agent(write(b.id), { label: `write:${b.id}`, phase: 'Write', schema: WRITE }),
  (r, b) => {
    if (!r) { log(`${b.id}: the author returned nothing, no second reading`); return { batch: b.id, author: null, second: null } }
    if (r.resolved !== undefined) log(`${b.id}: ${r.resolved} resolved, ${r.stillPartial} partial, ${r.ambiguous} ambiguous, ${r.ranges} Range lines, new ${r.newSections.join(' ') || 'none'}, validator ${r.validator}`)
    return agent(second(b.id), { label: `second:${b.id}`, phase: 'Second reading', schema: SECOND }).then(v => ({ batch: b.id, author: r, second: v }))
  },
)
const done = results.filter(Boolean)
const failed = list.map(b => b.id).filter(id => !done.some(d => d.batch === id && d.author && d.second))
if (failed.length) log(`incomplete batches: ${failed.join(', ')}`)
return { done, failed }
