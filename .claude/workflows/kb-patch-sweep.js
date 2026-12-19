export const meta = {
  name: 'kb-patch-sweep',
  description: 'Update the KB files a patch changed (edit + check each), and skim the rest by folder for stale claims',
  phases: [
    { title: 'Update', detail: 'one agent per CHANGED/NEW file' },
    { title: 'Verify', detail: 'one checker per updated file' },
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
// Skim agents only read. The orchestrator re-dates the files they clear with
// `wowkb.restamp` and decides what to do with the ones they flag. No retries here:
// failures come back as a list, and /update allows one re-dispatch at most.
const A = (typeof args === 'string' ? JSON.parse(args) : args) || {}
const REPO = A.repo
const PATCH = A.patch
const BUILD = A.build || ''
const FETCHED = A.fetched
const LEDGER = A.ledger
const SKIM_CHUNK = 15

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
log(`kb-patch-sweep: ${items.length} files to update (${items.length * 2} agents), ${skim.length} skim agents over ${skim.reduce((n, g) => n + g.files.length, 0)} files`)

const UPDATE_SCHEMA = {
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

const VERIFY_SCHEMA = {
  type: 'object',
  required: ['file', 'pass', 'front_matter_current', 'citations_present', 'stale_claims', 'tier_downgrade', 'notes'],
  properties: {
    file: { type: 'string' },
    pass: { type: 'boolean' },
    front_matter_current: { type: 'boolean' },
    citations_present: { type: 'boolean' },
    stale_claims: { type: 'array', items: { type: 'string' }, description: 'each one quotes the line and names the source that contradicts it' },
    tier_downgrade: { type: ['string', 'null'] },
    notes: { type: 'array', items: { type: 'string' }, description: 'concerns that are not failures' },
  },
}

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

function updatePrompt(item) {
  return `Update one World of Warcraft knowledge-base file to patch ${PATCH}. Repo root: ${REPO}. Date to stamp: ${FETCHED}.

YOUR FILE: ${item.file}
VERDICT: ${item.verdict} — ${item.why}

1. In the change ledger ${LEDGER}, find your file's row in the "KB file impact map" (search for the file name) and read only the section(s) that row points to. Do not read the whole ledger.
2. ${item.verdict === 'NEW'
    ? `The file does not exist yet: create it. Read one sibling file in the same folder first and follow its conventions. Full front matter: title, patch: ${PATCH}${BUILD ? `, build: ${BUILD}` : ''}, fetched: ${FETCHED}, reviewed: ${FETCHED}, sources, confidence.`
    : `Read ${REPO}/${item.file}. Rewrite the claims the ledger says changed, in place (no correction notes under old text). Front matter: patch: ${PATCH}, fetched: ${FETCHED}, reviewed: ${FETCHED}, add the source URL(s) you used.`}
3. Fetch only when the ledger is too thin to write the claim. Load the tools with ToolSearch "select:WebSearch,WebFetch". Require ${PATCH} / Midnight / current-year signals; reject undated content.
4. ${PROVENANCE}
5. Keep the file's structure and voice. Every knowledge file needs at least one source URL in front matter.

Return the structured result; file must be "${item.file}".`
}

function verifyPrompt(item, upd) {
  return `Check a just-updated WoW knowledge-base file. Repo root: ${REPO}. Live patch: ${PATCH}.

FILE: ${item.file}
The updater says: ${upd ? JSON.stringify({ verdict: upd.verdict_applied, edited: upd.content_edited, summary: upd.summary }) : 'no result (updater failed)'}

Read the file fresh, and the ledger ${LEDGER} row for it plus the sections that row names.
- front_matter_current: patch: ${PATCH} and reviewed: ${FETCHED}.
- citations_present: at least one source URL in front matter.
- Does the body carry the changes the ledger names for this file? If it reads like the old patch with only the front matter bumped, that is a stale claim.
- stale_claims: only claims you can show are wrong — quote the line and name what contradicts it (the ledger, the patch-notes archive, game data). A doubt you cannot back goes in notes, not here.
- tier_downgrade: a claim this edit moved off a Tier-1 value onto a lower-tier source, or null. ${PROVENANCE}

pass = front_matter_current AND citations_present AND stale_claims is empty AND tier_downgrade is null. Notes never fail a file.

Return the structured result; file must be "${item.file}".`
}

function skimPrompt(g) {
  return `Read-only skim of WoW knowledge-base files for claims patch ${PATCH} made stale. Repo root: ${REPO}. Do NOT edit any file.

FILES (${g.group}):
${g.files.map((f) => `- ${f}`).join('\n')}

First read the change ledger's summary sections in ${LEDGER} (skip the impact map). Then read each file and list only claims you can show are stale: the ledger contradicts them, or they describe a dead game version (old level cap, removed currency, ended season). Quote the line. A file is ok when you find none. Don't fetch anything from the web.

Return one entry per file listed, with the path exactly as given.`
}

const updated = () => pipeline(
  items,
  (item) => agent(updatePrompt(item), { label: `update:${item.file.split('/').pop()}`, phase: 'Update', schema: UPDATE_SCHEMA }),
  (upd, item) => agent(verifyPrompt(item, upd), { label: `verify:${item.file.split('/').pop()}`, phase: 'Verify', schema: VERIFY_SCHEMA })
    .then((v) => ({ item, upd, verify: v })),
)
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
const skimLost = skim.filter((g) => !sk.some((s) => s.g === g)).flatMap((g) => g.files)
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
