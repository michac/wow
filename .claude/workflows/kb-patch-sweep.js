export const meta = {
  name: 'kb-patch-sweep',
  description: 'Update the KB files a patch changed (batched by folder, one checker for all), and skim the rest by folder for stale claims',
  phases: [
    { title: 'Update', detail: 'one agent per folder batch of CHANGED files, one per NEW file' },
    { title: 'Verify', detail: 'one checker over every updated file' },
    { title: 'Skim', detail: 'one cheap read-only agent per folder of unchanged files', model: 'sonnet' },
  ],
}

// args = {
//   repo:    absolute repo root
//   patch:   target version string (e.g. "12.1.7")
//   build:   client build string or ""
//   fetched: ISO date for front matter
//   ledger:  absolute path to knowledge/_meta/changelog-<patch>.md
//   items:   [{ file, verdict, why }]   verdict ∈ CHANGED | NEW — the files the patch touches
//   skim:    [{ group, files: [path, ...] }]   everything else on the old patch, one group per folder
// }
// Cost shape: CHANGED files are batched by folder (UPDATE_BATCH per agent); each NEW
// file gets its own agent, since it needs its own research. ONE checker reads every
// edited file afterwards, front matter included.
// Skim agents only read. The orchestrator re-dates the files they clear with
// `wowkb.restamp` and decides what to do with the ones they flag. No retries here:
// failures come back as a list, and /update allows one re-dispatch at most.
const A = (typeof args === 'string' ? JSON.parse(args) : args) || {}
const REPO = A.repo
const PATCH = A.patch
const BUILD = A.build || ''
const FETCHED = A.fetched
const LEDGER = A.ledger
const SKIM_CHUNK = 20
const UPDATE_BATCH = 6

const items = (A.items || []).filter((i) => i.verdict === 'CHANGED' || i.verdict === 'NEW')
const misrouted = (A.items || []).filter((i) => i.verdict !== 'CHANGED' && i.verdict !== 'NEW')
if (misrouted.length) log(`kb-patch-sweep: ${misrouted.length} item(s) with verdict RESTAMP or other were NOT updated — pass them in skim groups instead: ${misrouted.map((i) => i.file).join(', ')}`)

const skim = []
for (const g of A.skim || []) {
  for (let i = 0; i < g.files.length; i += SKIM_CHUNK) {
    const part = g.files.length > SKIM_CHUNK ? ` (${i / SKIM_CHUNK + 1})` : ''
    skim.push({ group: g.group + part, files: g.files.slice(i, i + SKIM_CHUNK) })
  }
}
if (!items.length && !skim.length) {
  log('kb-patch-sweep: no items and no skim groups — nothing to do.')
  return { error: 'nothing to do', total: 0 }
}
// Update batches: NEW files alone; CHANGED files grouped by folder, UPDATE_BATCH at a time.
const batches = []
for (const i of items.filter((x) => x.verdict === 'NEW')) batches.push([i])
const area = (f) => (/^(knowledge\/)?classes\//.test(f) ? 'classes' : f.split('/').slice(0, -1).join('/'))
const byDir = new Map()
for (const i of items.filter((x) => x.verdict === 'CHANGED')) {
  // class files are mostly one per spec folder: batch them as one area
  const d = area(i.file)
  if (!byDir.has(d)) byDir.set(d, [])
  byDir.get(d).push(i)
}
for (const list of byDir.values()) for (let k = 0; k < list.length; k += UPDATE_BATCH) batches.push(list.slice(k, k + UPDATE_BATCH))
const agentsPlanned = batches.length + (items.length ? 1 : 0) + skim.length
log(`kb-patch-sweep: ${items.length} files to update in ${batches.length} batches + 1 checker, ${skim.length} skim agents over ${skim.reduce((n, g) => n + g.files.length, 0)} files — ${agentsPlanned} agents`)

const UPDATE_ONE = {
  type: 'object',
  required: ['file', 'verdict_applied', 'content_edited', 'front_matter_patch', 'sources_added', 'summary'],
  properties: {
    file: { type: 'string' },
    verdict_applied: { type: 'string', enum: ['CHANGED', 'NEW'] },
    content_edited: { type: 'boolean' },
    front_matter_patch: { type: 'string' },
    drift_found: { type: ['string', 'null'], description: 'stale content from an older game version you could not fix, or null' },
    sources_added: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
}
const UPDATE_SCHEMA = { type: 'object', required: ['files'], properties: { files: { type: 'array', items: UPDATE_ONE } } }

const VERIFY_ONE = {
  type: 'object',
  required: ['file', 'front_matter', 'stale_claims', 'tier_downgrade', 'notes'],
  properties: {
    file: { type: 'string' },
    front_matter: { type: 'array', items: { type: 'string' }, description: 'empty when patch, reviewed and a source URL are all right; else one line per problem' },
    stale_claims: { type: 'array', items: { type: 'string' }, description: 'each one quotes the line and names the source that contradicts it' },
    tier_downgrade: { type: ['string', 'null'] },
    notes: { type: 'array', items: { type: 'string' }, description: 'concerns that are not failures' },
  },
}
const VERIFY_SCHEMA = { type: 'object', required: ['files'], properties: { files: { type: 'array', items: VERIFY_ONE } } }

const SKIM_SCHEMA = {
  type: 'object',
  required: ['group', 'files'],
  properties: {
    group: { type: 'string' },
    files: {
      type: 'array',
      items: {
        type: 'object',
        required: ['file', 'ok', 'stale_claims'],
        properties: {
          file: { type: 'string' },
          ok: { type: 'boolean', description: 'true if nothing in it contradicts the ledger or the live patch' },
          stale_claims: { type: 'array', items: { type: 'string' }, description: 'each quotes the line and says what contradicts it' },
        },
      },
    },
  },
}

const PROVENANCE = `Provenance: a claim already backed by ${REPO}/knowledge/_meta/moving-values.md or the verbatim archive ${REPO}/knowledge/_meta/patch-notes/${PATCH}.md is the floor. A lower-tier source (Icy Veins, Wowhead editorial) may add to it but never overwrite it; on disagreement keep the Tier-1 value and say so. Resolve names via game data (wago.tools DB2, the Wowhead NPC/item page).`

function updatePrompt(batch) {
  const list = batch.map((i) => `- ${i.file} — ${i.verdict}: ${i.why}`).join('\n')
  const isNew = batch.length === 1 && batch[0].verdict === 'NEW'
  return `Update World of Warcraft knowledge-base files to patch ${PATCH}. Repo root: ${REPO}. Date to stamp: ${FETCHED}.

YOUR FILES:
${list}

Most of these are small edits — a number, a date, a sentence. Make them and move on; don't rewrite what the ledger doesn't name.

1. The "why" above says what changed. When it is not enough, find the file's row in the change ledger ${LEDGER} ("KB file impact map") and read only the section(s) it points to, or the verbatim archive ${REPO}/knowledge/_meta/patch-notes/. Do not read the whole ledger.
2. ${isNew
    ? `The file does not exist yet: create it. Read one sibling file in the same folder first and follow its conventions. Full front matter: title, patch: ${PATCH}${BUILD ? `, build: ${BUILD}` : ''}, fetched: ${FETCHED}, reviewed: ${FETCHED}, sources, confidence.`
    : `For each file: read it, rewrite the claims that changed in place (no correction notes under old text — delete the old value). Front matter: patch: ${PATCH}, fetched: ${FETCHED}, reviewed: ${FETCHED}, add the source URL(s) you used.`}
3. Fetch only when the ledger and archive are too thin to write the claim. Load the tools with ToolSearch "select:WebSearch,WebFetch". Require ${PATCH} / Midnight / current-year signals; reject undated content.
4. ${PROVENANCE}
5. Keep each file's structure and voice. Every knowledge file needs at least one source URL in front matter.

Return one result per file listed, with the path exactly as given.`
}

function verifyPrompt(done) {
  const list = done.map((d) => `- ${d.file} — the updater says: ${d.summary || 'no result (updater failed)'}`).join('\n')
  return `Check a batch of just-updated WoW knowledge-base files. Repo root: ${REPO}. Live patch: ${PATCH}. Do NOT edit anything.

FILES:
${list}

For each file, check its front matter: patch: ${PATCH}, reviewed: ${FETCHED}, and at least one source URL (front_matter lists what is wrong, empty if nothing). Then read the diff (\`git -C ${REPO} diff -- <file>\`; for a new, untracked file read the whole file) and its row in the "KB file impact map" of ${LEDGER}.
- Does the file now carry the changes its row names? A file whose row names a change that is missing from the diff has a stale claim.
- stale_claims: only claims you can show are wrong — quote the line and name what contradicts it (the ledger, the archive in knowledge/_meta/patch-notes/, game data). A doubt you cannot back goes in notes.
- tier_downgrade: a claim an edit moved off a Tier-1 value onto a lower-tier source, or null. ${PROVENANCE}

Be brief. Return one entry per file listed, with the path exactly as given.`
}

function skimPrompt(g) {
  return `Read-only skim of WoW knowledge-base files for claims patch ${PATCH} made stale. Repo root: ${REPO}. Do NOT edit any file.

FILES (${g.group}):
${g.files.map((f) => `- ${f}`).join('\n')}

First read the change ledger's summary sections in ${LEDGER} (skip the impact map). Then read each file and list only claims you can show are stale: the ledger contradicts them, or they describe a dead game version (old level cap, removed currency, ended season). Quote the line. A file is ok when you find none. Don't fetch anything from the web.

Return one entry per file listed, with the path exactly as given.`
}

const updated = async () => {
  const ups = await parallel(batches.map((b) => () =>
    agent(updatePrompt(b), { label: `update:${b.length === 1 ? b[0].file.split('/').pop() : area(b[0].file)}`, phase: 'Update', schema: UPDATE_SCHEMA })
      .catch(() => null)))
  const updByFile = new Map()
  ups.forEach((u) => ((u && u.files) || []).forEach((f) => updByFile.set(f.file, f)))
  const done = items.map((i) => ({ file: i.file, ...(updByFile.get(i.file) || {}) }))
  const v = await agent(verifyPrompt(done), { label: 'verify:all', phase: 'Verify', schema: VERIFY_SCHEMA }).catch(() => null)
  const verByFile = new Map(((v && v.files) || []).map((f) => [f.file, f]))
  return items.map((item) => {
    const ver = verByFile.get(item.file)
    const stale = [...(ver ? ver.front_matter || [] : []), ...(ver ? ver.stale_claims : ['no verify result'])]
    if (!updByFile.has(item.file)) stale.unshift('no update result')
    const tier = ver ? ver.tier_downgrade : null
    return { item, upd: updByFile.get(item.file), verify: { pass: !stale.length && !tier, stale_claims: stale, tier_downgrade: tier, notes: ver ? ver.notes : [] } }
  })
}
const skimmed = () => pipeline(
  skim,
  (g) => agent(skimPrompt(g), { label: `skim:${g.group}`, phase: 'Skim', schema: SKIM_SCHEMA, model: 'sonnet', effort: 'low' })
    .then((r) => ({ g, r })),
)
const [upRes, skRes] = await parallel([updated, skimmed])

const clean = (upRes || []).filter(Boolean)
const sk = (skRes || []).filter(Boolean)
const skimFiles = sk.flatMap(({ g, r }) => {
  const seen = new Map(((r && r.files) || []).map((f) => [f.file, f]))
  return g.files.map((f) => seen.get(f) || { file: f, ok: false, stale_claims: ['skim returned no verdict for this file'] })
})
// match by group name: objects that went through pipeline() are copies, not the originals
const skimLost = skim.filter((g) => !sk.some((s) => s.g && s.g.group === g.group && s.r)).flatMap((g) => g.files)
return {
  total: items.length,
  completed: clean.length,
  passed: clean.filter((r) => r.verify && r.verify.pass).length,
  failures: clean.filter((r) => !r.verify || !r.verify.pass).map((r) => ({
    file: r.item.file,
    verdict: r.item.verdict,
    stale: r.verify ? r.verify.stale_claims : ['no verify result'],
    tier_downgrade: r.verify ? r.verify.tier_downgrade : null,
  })),
  notes: clean.filter((r) => r.verify && r.verify.notes && r.verify.notes.length).map((r) => ({ file: r.item.file, notes: r.verify.notes })),
  drift_flagged: clean.filter((r) => r.upd && r.upd.drift_found).map((r) => ({ file: r.item.file, drift: r.upd.drift_found })),
  new_files: clean.filter((r) => r.item.verdict === 'NEW' && r.upd).map((r) => r.item.file),
  skim_ok: skimFiles.filter((f) => f.ok).map((f) => f.file),
  skim_flagged: skimFiles.filter((f) => !f.ok).map((f) => ({ file: f.file, stale: f.stale_claims })),
  skim_lost: skimLost,
  misrouted: misrouted.map((i) => i.file),
}
