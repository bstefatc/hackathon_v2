export const meta = {
  name: 'gate1-reread',
  description: 'Three fresh read-only Opus readers after pull request 19 was merged: re-read both Gate 1 documents after hand edits, check the DAT to SD cross-reference in knowledge/numbers.md against both scripts, and compare the solution-neutral business statement draft v0.6 with ours for contradictions. Writes nothing.',
  phases: [
    { title: 'Reread', detail: 'three independent read-only readers', model: 'opus' },
  ],
}

const MODEL = 'opus'
const BS = 'gate-1/business-statement.md'
const TSO = 'gate-1/technical-solution-overview.md'
const HUB = 'proposals/gate-1-hub-proposal.md'
const OTHER = 'monday-14-docs/deliverables/01-business-statement.md'

const PRE = `You are one read-only reader helping the Candy Cane Crew (four engineers) finish Gate 1 of the AI Hackathon vol 2, Challenge F "Elf onboarding and knowledge" at North Pole Enterprises (NPE). The repo root is your working directory. AGENTS.md is in your context; its rules apply.

WHERE THINGS STAND (13 December 2026, evening). Gate 1 is due Monday 14 December 2026, 18:00 Kyiv: a business statement (who has the problem, why it matters, the hypothesis, how success will be measured) and a technical solution overview (what the pod will build, the architecture, how the pod will use AI to deliver it). The drafts are ${BS} and ${TSO}, written by AI agents from ${HUB}; the team has not reviewed them and no stakeholder has approved anything. Judging is 25% each on business outcome, a working end-to-end solution, engineering quality and AI-first execution; a project cannot win if its main user journey does not work, if it creates an obvious security, privacy or responsible-AI risk, or if the team cannot explain or test its important AI failure scenarios.

WHAT JUST CHANGED. A teammate's pull request 19 was merged into this branch. It records the organisers' synthetic sample data as findings DAT-01 to DAT-18 in knowledge/findings.csv, printed by process/sample_data_stats.py, and adds an eleventh grade, "Measured in sample", to knowledge/problems.md. This branch already had figures SD-01 to SD-73 in knowledge/numbers.md, printed by process/sample_data_profile.py, which the proposals and both Gate 1 documents cite. A cross-reference between the two registers was then added by hand at the head of the section "Figures from the organisers' sample data" in knowledge/numbers.md, and a few sentences in the two Gate 1 documents and the hub were edited by hand. No agent has re-read those edits. Pull request 19 also brought a different business statement draft, ${OTHER} (v0.6), which names no solution.

HOW TO WORK:
- You are read-only. Write no file, change no file, never commit, push, stash or switch branch. Never post in the stakeholder chat. Do not invoke any skill with the Skill tool, and do not read anything under .claude/ or _bmad/.
- To run a script or a recount: PYTHONIOENCODING=utf-8 python -I process/sample_data_profile.py, PYTHONIOENCODING=utf-8 python -I -B process/sample_data_stats.py, or a throwaway script piped to python -I - on standard input (standard library only).
- A figure from sample_data/ is a share of a synthetic sample, never an NPE count and never a check of what a stakeholder said.
- Nothing is approved by any stakeholder; they stated conditions. HAL-43 records a confidence: never repeat, summarise or hint at what Halvard Pine said about himself, never point to where in a transcript it is, and name no individual as the person whose knowledge is at risk. If you find such text, report the file and line only, never the content.
- Report only real defects: a wrong number, a claim its source does not carry, a dropped limit that changes meaning, a contradiction between two files, a broken rule. No style preferences. Say "none found" plainly when that is the case.
- Your final structured output is read by a script. Put the content in it; do not address a person.`

const S = { type: 'string' }
const FINDINGS = {
  type: 'object',
  properties: {
    reader: S,
    checked: { type: 'array', items: S, description: 'what you actually checked, one line each, with counts where you can' },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          severity: { type: 'string', enum: ['blocker', 'major', 'minor'] },
          file: S, where: S, what: S, evidence: S,
          fix: { type: 'string', description: 'the smallest change in exact words where possible: the old text and the new text' },
        },
        required: ['severity', 'file', 'where', 'what', 'evidence', 'fix'],
      },
    },
    not_checked: { type: 'array', items: S },
    summary: { type: 'string', description: 'at most 120 words' },
  },
  required: ['reader', 'checked', 'findings', 'not_checked', 'summary'],
}

const ask = (label, prompt) => agent(PRE + '\n\n=== YOUR TASK ===\n' + prompt, { label, phase: 'Reread', model: MODEL, schema: FINDINGS })

phase('Reread')
const results = await parallel([
  () => ask('reread:gate-1-documents', `Re-read both Gate 1 documents in full as a fresh reader: ${BS} and ${TSO}. Then check them against ${HUB} and the knowledge base.

1. The two documents agree with each other on the user, the hypothesis, the acceptance measure, the demo target, the type counts for the fifteen problems, the cost sentence, the status line (it must be the same line in both) and every number they share.
2. Every finding ID, P-nn, OQ-nn, SD-nn, DAT-nn, brief and company section they cite exists and carries the sentence it is cited for, with the limit that changes its meaning. Open the rows. Pay most attention to sentences edited by hand after the last agent pass: in the business statement, the status line, the terms list entry on the Night and the freeze, the sentences citing HAL-11 and DAT-12, the P-10 and P-13 rows, the sentence on five groups before the table, the cost paragraph and the Sources list; in the technical overview, the status line, the paragraph defining M1, the cost paragraph, the sentence on what Pip wants in writing (PIP-32), the sentence citing PIP-31 and PIP-35, the data-analysis row of the stage table, the sentence on hours in section 6 (56 = 51.5 + 4.5), and the sentence on usage-log rows 9 to 12 (open process/ai-usage-log.md and check rows 9 to 12 exist and say what the document says).
3. Every number printed beside an SD-nn or DAT-nn matches knowledge/numbers.md or the finding row. Recount from sample_data/ any number you doubt.
4. Nothing reads as approved by a stakeholder; nothing tracks or assesses an individual elf; nothing from the HAL-43 confidence (read the P-07 and P-12 rows of the business statement and the people list and test table of the technical overview word by word).
5. Where the documents and ${HUB} disagree on a fact, say which is right. The hub's section 10 says the Gate 1 documents are the current plan where the build hours differ; do not report that difference.
6. Whether a juror with no access to the repo could follow each document: any internal label left unexplained (for example an HD-, TD-, F- or K- number that the document does not define).

Set reader to "gate-1-documents".`),

  () => ask('reread:dat-sd-crossref', `Check the cross-reference between the two registers of sample-data figures. It is the paragraph "Two registers of the same files" and the table under it, at the head of the section "Figures from the organisers' sample data" in knowledge/numbers.md.

Run both scripts and read the DAT-01 to DAT-18 rows of knowledge/findings.csv and the SD-01 to SD-73 rows of knowledge/numbers.md.

1. For each of the eighteen DAT rows: does every count in it that an SD row also gives have the same value in both? List every case where the two registers give different values for the same quantity under the same definition. That would be a real contradiction, and it is the main thing to find. Recount from sample_data/ to say which is right.
2. For each table row: is the "Same counts in" cell right (do those SD rows give those counts), and is the "Where the definitions differ" cell accurate and complete? A row that says "Nothing" must really have no difference in definition that changes a value.
3. The paragraph's claims: the two classings of the 203 Hollow texts agree row for row (165 placeholders or pointers; 38 others, which the SD side splits into 23 instructions and 15 meeting or retrospective notes). Check this by classing the 203 rows both ways yourself: by the nine classes DAT-18 names, and with TEXT_CLASS and text_class() in process/sample_data_profile.py.
4. Does any DAT row contradict a sentence in ${BS}, ${TSO} or ${HUB}? Read the three for the figures they quote and compare. Known differences of definition (the week field against the week computed from the date; six slide notes against eight slides; cut-off dates for page age; a cell floor of 5 against 11) are not contradictions unless a document states one side as if it were the other.
5. knowledge/problems.md now carries DAT rows in its strength cells and some new rows graded "Measured in sample". Does any grade that ${HUB} quotes in its table of fifteen problems (the column "Evidence allows (grade)") no longer match knowledge/problems.md?

Set reader to "dat-sd-crossref".`),

  () => ask('reread:other-business-statement', `Compare the solution-neutral business statement draft ${OTHER} (v0.6, a teammate's, brought in by pull request 19) with ours, ${BS}. They are not rivals: that draft names no solution, and ours is written for one slice. The team will submit one business statement. Your job is to find where the two contradict each other on a fact, and what ours is missing that bears on our slice. Do not propose rewriting ours and do not score either.

1. Contradictions: the same fact about NPE, the same finding or the same sample figure stated differently in the two drafts. For each, open the finding row or recount, and say which is right.
2. Stated stakeholder conditions that the other draft cites and ours contradicts or leaves out, where the condition bears on our slice (three bench questions in Electronics, a hall-office tool with no model, paper cards confirmed by a person at the station, off-season confirmation, a later hall-level measure of veteran interruptions). Check ${TSO} and ${HUB} before reporting one as missing: it may be carried there. Report only conditions that are in none of the three.
3. Evidence for "why it matters" that the other draft has and ours lacks, where one sentence with its limit would make ours stronger for a juror without claiming more than the source carries. At most five, best first, each with the exact sentence you would add and where.
4. Anything in the other draft that our documents should NOT copy because it outruns its source, drops a limit or breaks a rule of AGENTS.md. Say so, so the team knows when it merges the two.
5. Decisions the two drafts make differently that only the team can settle (for example the smallest cell shown, the headline measure, the pilot window). List them as findings of severity "minor" with file "team decision".

Set reader to "other-business-statement".`),
])

const got = results.filter(Boolean)
if (got.length < 3) log(`Reread: ${got.length} of 3 readers returned; the others are unchecked.`)
const all = got.flatMap(r => (Array.isArray(r.findings) ? r.findings : []).map(f => ({ ...f, reader: r.reader })))
const sev = s => all.filter(f => f.severity === s).length
log(`Reread: ${sev('blocker')} blocker(s), ${sev('major')} major, ${sev('minor')} minor finding(s) from ${got.length} reader(s).`)
return {
  findings_by_severity: { blocker: sev('blocker'), major: sev('major'), minor: sev('minor') },
  readers: got.map(r => ({ reader: r.reader, summary: r.summary, checked: r.checked, not_checked: r.not_checked })),
  findings: all,
}
