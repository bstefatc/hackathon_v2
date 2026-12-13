export const meta = {
  name: 'gate1-compare',
  description: 'Compare the hub proposal with the two teammates packages (pull requests 17 and 18) on the judging criteria, graft the best parts and the 13 December findings of pull request 16 into the hub, attack the result, and score all three again. Stops after the first scoring if two lenses prefer a rival as a whole. Opus agents. Writes the two proposals and, if a figure is needed, knowledge/numbers.md; no commit, no push.',
  whenToUse: 'Run after gate1-hub and gate1-compare-digest, with pull request 16 applied to the working tree. Needs .gate1-work/compare-PR16.txt, compare-PR17.txt, compare-PR18.txt and the copies under .gate1-work/prs/.',
  phases: [
    { title: 'Judge', detail: 'three lenses score the hub, PR 17 and PR 18 and list what to graft', model: 'opus' },
    { title: 'Integrate', detail: 'one writer grafts into the hub; one corrects the narrow proposal for the 13 December findings', model: 'opus' },
    { title: 'Verify', detail: 'three adversarial lenses, then one fixer', model: 'opus' },
    { title: 'Rejudge', detail: 'three fresh readers score all three again, blind to the first scores', model: 'opus' },
  ],
}

const MODEL = 'opus'
const HUB = 'proposals/gate-1-hub-proposal.md'
const NARROW = 'proposals/gate-1-converged-proposal.md'
const WORK = '.gate1-work'
const PRS = WORK + '/prs'
const NOTES = WORK + '/compare-notes.txt'

const PRE = `You are one agent in a pipeline that helps the Candy Cane Crew (four engineers) finish Gate 1 of the AI Hackathon vol 2, Challenge F "Elf onboarding and knowledge" at North Pole Enterprises (NPE). The repo root is your working directory. AGENTS.md is already in your context; its rules apply to everything you write.

WHAT GATE 1 IS (organisers' slides, pages 7, 8 and 11): due Monday 14 December 2026, 18:00 Kyiv. Two documents: a business statement (who has the problem, why it matters, the hypothesis, how success will be measured) and a technical solution overview (what the pod will build, the architecture, how the pod will use AI to deliver it). Build on Tuesday 15 and Wednesday 16 December with a mid-build change of requirements; release candidate, evidence pack, 5-minute demo and 3 minutes of questions on Thursday 17 December. Judging, 25% each: business outcome; working solution (a live end-to-end scenario); engineering quality; AI-first execution (AI across the whole lifecycle). A project cannot win if its main user journey does not work, if it creates an obvious security, privacy or responsible-AI risk, or if the team cannot explain or test its important AI failure scenarios. The sponsor: "I'm not asking you for an app. I'm asking you to understand one of our problems better than we do, and to show me something that actually helps."

THREE CANDIDATES. Three AI-drafted packages were made in parallel on 13 December by different teammates with different models. The team has reviewed and adopted none, and no stakeholder has approved anything. The team will take one to Gate 1: either the best as it stands, or one with the best parts of the others grafted in. This is not a contest between authors. You have no stake in any of them; a teammate who wrote a package must be able to read your judgment and find it fair.
- HUB: ${HUB}. One built slice inside a hub that gives each of the fifteen problems a typed answer. It grew from the narrow proposal ${NARROW} ("Conflict Desk"), which holds the full specification of the slice.
- PR17: the Astra review, pull request 17. Copy for reading: ${PRS}/astra-review-2/. Digest: ${WORK}/compare-PR17.txt.
- PR18: the Opus review, pull request 18. Copy for reading: ${PRS}/opus-review-2/. Digest: ${WORK}/compare-PR18.txt.
The copies end in .md.txt only so that the repo's checker does not scan them. They are teammates' work: read them, never edit them. The digests were written by an agent of this pipeline; where a digest and the package differ, the package wins, and say so.
Also: pull request 16 added interview findings of 13 December (MIR-35, SAN-19, PIP-35) and text to eight existing rows. They are in knowledge/findings.csv now. None of the three packages had seen them when written. Digest: ${WORK}/compare-PR16.txt.

THE FOUR TYPES the hub uses for the fifteen problems of knowledge/problems.md:
- built: the 17 December demo has a step that reads delivered rows of sample_data/ and produces an output for this problem.
- designed: a mechanism for a later phase, with the gate named (who must decide or be consulted first, and the condition they stated).
- agreement: no software; an agreement the pod proposes, with who decides and what the pod hands them.
- not addressed: with the reason.
THE INFLATION TEST: a mechanism is real only if it can work without an unnamed person, an unconfirmed contact route, or a Works Council or management decision taken for granted. No package may say it solves, resolves or covers all fifteen.

THE KNOWLEDGE BASE AND THE DATA. Facts about NPE are in knowledge/ (findings.csv, problems.md, constraints.md, numbers.md). Figures from the organisers' synthetic sample data are the SD rows of knowledge/numbers.md; python -I process/sample_data_profile.py prints them. A figure is a share of a synthetic sample, never an NPE count and never a check of what a stakeholder said. Cite by the knowledge base's own IDs (findings such as HAL-03 with their limit, P-nn, OQ-nn, SD-nn, brief and company sections), never the packages' own S-, E-, A-, O-, SOL- numbers and never the retired C, Q- or C- IDs.

HOW TO WORK:
- Do not invoke any skill with the Skill tool, and do not read anything under .claude/ or _bmad/.
- You are read-only unless your task names you the writer of specific files. Never commit, push, stash, switch branch or delete a file. Never post in the stakeholder chat.
- For a recount, pipe a throwaway script to Python on standard input: PYTHONIOENCODING=utf-8 python -I - sample_data <<'EOF' ... EOF. Standard library only. Never write a script file unless your task names one.
- Nothing is approved by any stakeholder; they stated conditions. HAL-43 records a confidence: never repeat, summarise or hint at what Halvard Pine said about himself, never point to where in a transcript it is, and name no individual as the person whose knowledge is at risk. Copy no sentence about it from any package.
- No tracking, ranking or assessment of an individual elf (company §6, brief §7, EIR-02). ElfHR, survey and incident data need Elf People and the Works Council (brief §8).
- Say "unknown" rather than guess. Write plain, short sentences.
- Your final structured output is read by a script and by other agents. Put the content in it; do not address a person.`

const S = { type: 'string' }
const N = { type: 'number' }
const SA = { type: 'array', items: { type: 'string' } }
const obj = (properties, required) => ({ type: 'object', properties, required })
const arr = (properties, required) => ({ type: 'array', items: obj(properties, required) })
const CAND = { type: 'string', enum: ['HUB', 'PR17', 'PR18'] }
const COUNTS = obj({ built: N, designed: N, agreement: N, not_addressed: N }, ['built', 'designed', 'agreement', 'not_addressed'])

const JUDGE_SCHEMA = obj({
  lens: S,
  verdicts: arr({
    candidate: CAND,
    business_outcome: N, working_solution: N, engineering_quality: N, ai_first_execution: N,
    fatal_flaws: SA,
    own_type_counts: COUNTS,
    strongest: SA,
    weakest: SA,
    monday_work_assumed: { type: 'string', description: 'what you assumed the team finishes by Monday 18:00 for this score to hold' },
  }, ['candidate', 'business_outcome', 'working_solution', 'engineering_quality', 'ai_first_execution', 'fatal_flaws', 'own_type_counts', 'strongest', 'weakest', 'monday_work_assumed']),
  ranking: { type: 'array', items: CAND },
  grafts_into_hub: arr({
    from: { type: 'string', enum: ['PR17', 'PR18', 'PR16'] },
    idea: S, where_in_the_source: S, where_in_the_hub: S, why: S,
    hours: N,
    risk: S,
  }, ['from', 'idea', 'where_in_the_hub', 'why', 'hours']),
  what_a_rival_does_better_as_a_whole: { type: 'string', description: 'if a rival slice, user, hypothesis or metric is better than the hub one, say which and why; otherwise "nothing"' },
  recommendation: { type: 'string', enum: ['hub with grafts', 'hub rebuilt around a rival slice', 'PR18 with grafts from the hub', 'PR17 with grafts from the hub'] },
  reasoning: { type: 'string', description: 'at most 300 words' },
}, ['lens', 'verdicts', 'ranking', 'grafts_into_hub', 'what_a_rival_does_better_as_a_whole', 'recommendation', 'reasoning'])

const INTEGRATE_SCHEMA = obj({
  slice: S, hypothesis: S, metric: S,
  grafts_applied: arr({ from: S, idea: S, where: S, hours: N, displaces: S }, ['from', 'idea', 'where', 'hours']),
  grafts_declined: arr({ from: S, idea: S, why: S }, ['from', 'idea', 'why']),
  pr16_edits: arr({ finding: S, where: S, change: S }, ['finding', 'where', 'change']),
  type_counts: COUNTS,
  build_hours_total: N,
  word_count_main: N,
  new_sd_rows: SA,
  notes_path: S,
  check_py: S,
  guard: S,
  doubts: SA,
}, ['slice', 'hypothesis', 'metric', 'grafts_applied', 'grafts_declined', 'pr16_edits', 'type_counts', 'build_hours_total', 'word_count_main', 'check_py', 'guard'])

const NARROW_SCHEMA = obj({
  edits: arr({ where: S, finding: S, change: S }, ['where', 'change']),
  not_applied: arr({ where: S, why: S }, ['where', 'why']),
  check_py: S,
  guard: S,
}, ['edits', 'not_applied', 'check_py', 'guard'])

const FINDINGS_SCHEMA = obj({
  lens: S,
  findings: arr({
    severity: { type: 'string', enum: ['blocker', 'major', 'minor'] },
    where: S, what: S, evidence: S, fix: S,
  }, ['severity', 'where', 'what', 'fix']),
}, ['lens', 'findings'])

const FIX_SCHEMA = obj({
  applied: arr({ finding: S, change: S }, ['finding', 'change']),
  not_applied: arr({ finding: S, why: S }, ['finding', 'why']),
  type_counts: COUNTS,
  build_hours_total: N,
  word_count_main: N,
  check_py: S,
  guard: S,
  residual_risks: SA,
}, ['applied', 'not_applied', 'type_counts', 'check_py', 'guard', 'residual_risks'])

const ask = (label, phaseTitle, prompt, schema) => {
  const full = PRE + '\n\n=== YOUR TASK ===\n' + prompt
  if (full.length > 300000) log(`${label}: the prompt is ${Math.round(full.length / 1000)}k characters; the agent has little room left to read files.`)
  return agent(full, { label, phase: phaseTitle, model: MODEL, schema })
}
const J = value => JSON.stringify(value)
const ok = list => (Array.isArray(list) ? list : [])
const mean = values => (values.length ? values.reduce((a, b) => a + b, 0) / values.length : 0)
const twoDp = x => Math.round(x * 100) / 100
const CANDS = ['HUB', 'PR17', 'PR18']

// Ranked by mean score among the candidates that at least one lens scored. Fatal-flaw votes are
// reported beside the score and never change the order: one vote must not flip the verdict unseen.
const board = judges => CANDS.map(c => {
  const vs = judges.flatMap(j => ok(j.verdicts).filter(v => v.candidate === c))
  const crit = k => twoDp(mean(vs.map(v => Number(v[k]) || 0)))
  const row = {
    candidate: c,
    business_outcome: crit('business_outcome'), working_solution: crit('working_solution'),
    engineering_quality: crit('engineering_quality'), ai_first_execution: crit('ai_first_execution'),
    judged_by: vs.length,
    fatalVotes: vs.filter(v => ok(v.fatal_flaws).length).length,
    fatal_flaws: vs.flatMap(v => ok(v.fatal_flaws)),
  }
  row.total = twoDp(mean([row.business_outcome, row.working_solution, row.engineering_quality, row.ai_first_execution]))
  return row
}).sort((a, b) => ((b.judged_by > 0 ? 1 : 0) - (a.judged_by > 0 ? 1 : 0)) || (b.total - a.total))

const boardLine = b => b.map(r => (r.judged_by
  ? `${r.candidate} ${r.total}/10 (business ${r.business_outcome}, working ${r.working_solution}, engineering ${r.engineering_quality}, AI-first ${r.ai_first_execution}; ${r.fatalVotes} of ${r.judged_by} lens(es) see a fatal flaw)`
  : `${r.candidate} not scored`)).join(' | ')

const verdictOf = b => {
  const judged = b.filter(r => r.judged_by > 0)
  const hub = judged.find(r => r.candidate === 'HUB')
  const rival = judged.find(r => r.candidate !== 'HUB')
  const fatal = judged.filter(r => r.fatalVotes).map(r => `${r.candidate}: ${r.fatalVotes} of ${r.judged_by} lens(es)`)
  const tail = fatal.length ? ` Fatal-flaw votes: ${fatal.join('; ')}.` : ' No lens sees a fatal flaw in any candidate.'
  if (!hub) return 'The hub was not scored.' + tail
  if (!rival) return `Only the hub was scored (${hub.total}).` + tail
  if (hub.total > rival.total) return `The hub scores highest: ${hub.total} against ${rival.candidate} at ${rival.total}.` + tail
  if (hub.total === rival.total) return `The hub and ${rival.candidate} tie at ${hub.total}.` + tail
  return `${rival.candidate} scores higher than the hub: ${rival.total} against ${hub.total}.` + tail
}

const logSkipped = (judges, roundName) => judges.forEach(j => {
  const missing = CANDS.filter(c => !ok(j.verdicts).some(v => v.candidate === c))
  if (missing.length) log(`${roundName}: the ${j.lens} lens gave no verdict on ${missing.join(', ')}.`)
})

const slim = judges => judges.map(j => ({
  lens: j.lens, recommendation: j.recommendation, ranking: j.ranking, reasoning: j.reasoning,
  rival_better_as_a_whole: j.what_a_rival_does_better_as_a_whole,
  verdicts: ok(j.verdicts).map(v => ({
    candidate: v.candidate,
    scores: [v.business_outcome, v.working_solution, v.engineering_quality, v.ai_first_execution],
    own_type_counts: v.own_type_counts, fatal_flaws: v.fatal_flaws,
    strongest: ok(v.strongest).slice(0, 4), weakest: ok(v.weakest).slice(0, 5), monday_work_assumed: v.monday_work_assumed,
  })),
}))

const LENSES = [
  {
    key: 'jury',
    brief: 'You are a juror on 17 December. Score what each team would show and say, against the four 25% criteria and the three cannot-win rules. Ask what a juror sees in five minutes, whether the benefit is one a sponsor would care about, whether the metric can be recomputed on stage, whether one journey works end to end, and whether the AI failure scenarios are real and testable. A package with no demo cannot score on working solution. A frame that reads as a wish list loses marks; so does a benefit too small to matter.',
  },
  {
    key: 'stakeholders-and-evidence',
    brief: 'You hold the knowledge base. For each candidate open the finding rows it leans on and check that each carries the claim with its limit, that no Withdrawn, Conflicting or Not accepted claim carries a mechanism, that no stakeholder condition is written as an approval, that nothing tracks or assesses an individual elf, that personal data stays within brief §8 and the Works Council positions, and that figures match the SD rows. Check each against the 13 December findings. Say which candidate a stakeholder who read their own interview would recognise.',
  },
  {
    key: 'builder-and-data',
    brief: 'You will build it on Tuesday and Wednesday with three other people. For each candidate that designs a demo, trace the journey to rows of sample_data/ (recount with throwaway Python), count the invented inputs, and test the build size against about 64 person-hours with 8 held back for the change of requirements. Check what the stack needs installed. For a candidate with no build, say what would have to be designed from nothing by Monday 18:00. Name a fatal flaw only if the journey cannot be built in time or creates an obvious privacy risk.',
  },
]

const judgePrompt = (lens, round) => `You compare the three candidates through one lens: ${lens.key}.

${lens.brief}

Read ${HUB} in full. Read both digests (${WORK}/compare-PR17.txt and ${WORK}/compare-PR18.txt), then the packages themselves far enough to check the digests are fair: for PR17, BRIEFING.md.txt, deliverables/01-business-statement.md.txt and discovery/validation.md.txt; for PR18, SUMMARY.md.txt, both files under deliverables/, and discovery/solution-brief.md.txt. Read ${WORK}/compare-PR16.txt. Do not read ${NOTES} or ${WORK}/judge-verdicts.json: they hold other readers' scores, and yours must be your own.

Score each candidate from 0 to 10 on business outcome, working solution, engineering quality and AI-first execution, as the pod would stand on 17 December if it took that candidate to Gate 1. Score each on the same footing: assume the team does the Monday work the candidate still needs (say what you assumed), but not that a design which is missing gets invented. List fatal flaws only where one of the three cannot-win rules would apply. Rank the three.

ONE TYPING STANDARD. The type counts you will find were set by different agents with different strictness: the hub's by an auditor that downgraded rows, the rivals' by a digest reader. Do not compare them as given. Apply the four types and the inflation test yourself to each candidate's answer to the fifteen problems, the same way for all three, and give your own counts in own_type_counts. Use your counts, not theirs, when you compare coverage.

${round === 1 ? `Then list what to graft into the hub from PR17, PR18 and the research inputs of PR16: each idea, where it is in the source, where it would go in the hub, why it makes the hub better, the build hours it costs (0 for wording), and its risk. Take only ideas that keep the hub to one slice with one hypothesis and one metric, and that fit four people and two days; the hub's build plan is already at 56 person-hours, so an idea with hours has to be worth more than something it would push out. Rank them, best first, at most twelve. If a rival's slice, user, hypothesis or metric is better than the hub's as a whole, say so plainly under what_a_rival_does_better_as_a_whole: that is more useful than a list of small grafts, and the team has said it will let a better package win.` : 'Leave grafts_into_hub empty. Under what_a_rival_does_better_as_a_whole say what, if anything, a rival still does better than the hub.'}

Give your recommendation and your reasoning. Set lens to "${lens.key}".`

// ---------------------------------------------------------------------------------------------
phase('Judge')
const round1 = ok(await parallel(LENSES.map(l => () => ask(`judge:${l.key}`, 'Judge', judgePrompt(l, 1), JUDGE_SCHEMA)))).filter(Boolean)
if (!round1.length) throw new Error('No judge returned a result; nothing was changed. Rerun.')
if (round1.length < LENSES.length) log(`Judge: ${round1.length} of ${LENSES.length} lenses returned.`)
logSkipped(round1, 'Round 1')
const board1 = board(round1)
log(`Round 1: ${boardLine(board1)}`)
log(`Round 1 recommendations: ${round1.map(j => `${j.lens}: ${j.recommendation}`).join(' | ')}`)
log(`Round 1 verdict: ${verdictOf(board1)}`)

const grafts = round1.flatMap(j => ok(j.grafts_into_hub).map(g => ({ ...g, lens: j.lens })))
const wholes = round1.map(j => ({ lens: j.lens, text: j.what_a_rival_does_better_as_a_whole, recommendation: j.recommendation }))
const rivalVotes = round1.filter(j => j.recommendation !== 'hub with grafts')

if (rivalVotes.length >= 2) {
  log(`Stopped after round 1: ${rivalVotes.length} of ${round1.length} lenses prefer something other than the hub with grafts (${rivalVotes.map(j => `${j.lens}: ${j.recommendation}`).join('; ')}). Nothing was changed. Which package to take is the team's decision.`)
  return {
    stopped: 'after round 1',
    verdict: verdictOf(board1),
    round1: { scoreboard: board1, lenses: slim(round1) },
    grafts_proposed: grafts,
    next: 'Two or more lenses prefer a rival as a whole, or a hub rebuilt around a rival slice. No file was changed. The team decides which package to take; then either resume this run to graft into the hub anyway, or run gate1-write on the chosen package.',
  }
}

// ---------------------------------------------------------------------------------------------
phase('Integrate')
const [integrate, narrowFix] = await parallel([
  () => ask('integrate:hub', 'Integrate', `You improve the hub proposal with what the other candidates and the 13 December findings have that it lacks. You are the only writer of ${HUB} in this step, and of the note ${NOTES}. Only if a graft needs a figure that has no SD row, you may also add that row to knowledge/numbers.md and its line to process/sample_data_profile.py (recount it yourself; same seven columns; lines for existing SD ids stay byte-identical). Write no other file. Another agent is editing ${NARROW} at the same time: do not touch it, and if python process/check.py reports an error in that file, wait a minute and run it again.

Round 1 scoreboard (means of the lenses, out of 10):
${J(board1)}

What each lens says a rival does better as a whole, and its recommendation:
${J(wholes)}

The grafts the lenses proposed (the same idea may appear more than once; an idea two or three lenses ask for ranks above one that a single lens asks for):
${J(grafts)}

Each lens's verdict on the hub, for its weakest points:
${J(round1.map(j => ({ lens: j.lens, hub: ok(j.verdicts).filter(v => v.candidate === 'HUB').map(v => ({ fatal_flaws: v.fatal_flaws, weakest: v.weakest, own_type_counts: v.own_type_counts })) })))}

Read ${HUB} in full, ${WORK}/compare-PR16.txt, ${WORK}/compare-PR17.txt and ${WORK}/compare-PR18.txt, and for every graft you take, the place in the source package it comes from.

Do this, in order:
1. THE WHOLE. The lenses mostly recommend the hub with grafts, so the slice, the user, the journey, the hypothesis and the metric M1 stay. The result has exactly one of each. If one lens argued for a rival's hypothesis or metric, do not switch; record its argument under doubts so the team sees it. A stop test, a control arm, an "inconclusive" outcome or a guardrail added to the measurement plan is a graft, not a second metric.
2. THE 13 DECEMBER FINDINGS. Apply every correction that ${WORK}/compare-PR16.txt lists for the narrow proposal wherever the hub says the same thing, and check the hub for others. Cite MIR-35, SAN-19 and PIP-35 and the amended rows where they bear, each with its limit (open the rows in knowledge/findings.csv). In particular: PIP-31 is never quoted without PIP-35, and the outside-model gate is Helga Vinter's; nobody is written as the owner or decider for a small hall tool's second season; off-season veteran time names Bram's decision, the Council step and Elf People's contract check; role-only credit is justified by the Council positions and not by Halvard's wish; pooling of small cells carries EIR-35's two conditions.
3. THE GRAFTS. Take the ones that make the hub better for the jury, the stakeholders or the build, within these limits. The build plan in section 10 is already at exactly 56 person-hours with 8 held back: a graft that costs build hours must name the item or add-on it displaces (section 10's cut order says what goes first), and the table must still sum to 56; a graft that is wording costs nothing. Nothing adds a personal-data file to the app. No claim outruns its source. A graft that runs into a stated condition is written as designed, with its gate, not as built. No figure comes across from a rival without its SD row; a sample share is never scaled to an NPE count. Decline the rest and say why in one line each. Credit the source in the text where a reader would want to know ("from the Astra review", "from the Opus review", "from the research inputs of 13 December").
4. THE NOTE. Write ${NOTES} (plain text, not markdown): the round 1 scoreboard, what each package does best, what was taken from each, and what was not and why. Fair, at most 500 words. Put no score, rank or judgment of the two teammates' packages in the hub itself: fresh readers will score the three again and must not see this round's scores, and the repo is public. In the hub, section 13 gets one neutral sentence for each pull request saying what it is and where it is.
5. Keep the document readable: the main body stays at or under 9,500 words, so cut where you add. Keep the fifteen rows, their counts and sections 1 and 11 consistent with whatever changed. Update the status paragraph: it now also draws on the two reviews and the 13 December findings. Never say the hub solves, resolves or covers all fifteen.
6. Run python process/check.py and python -m process.guard check --repo-root . --proposal ${HUB}; both must pass. Count the main body with wc -w.`, INTEGRATE_SCHEMA),
  () => ask('integrate:narrow', 'Integrate', `You bring the narrow proposal ${NARROW} up to date with the interview findings of 13 December. You are the only writer of that file. Write no other file. Another agent is editing ${HUB} at the same time: do not touch it, and if python process/check.py reports an error in that file, wait a minute and run it again.

Read ${WORK}/compare-PR16.txt. Its part on sentences in the narrow proposal that are now out of date lists about twelve places, each with a correction. For each one, find the sentence in ${NARROW}, open the finding rows the correction cites in knowledge/findings.csv (MIR-35, SAN-19, PIP-35, and the amended HAL-55, BRA-39, PIP-31, PIP-34, SAN-18, SAG-51, EIR-35, EIR-37) and apply the correction in as few words as carry it, each finding with its limit. Then search the file for other sentences the same findings make wrong.

Change nothing else: no restructuring, no new sections, no change to the design, the decision sheet's recommendations, the figures or the scores. Add one sentence to the status paragraph saying the file was corrected on 13 December for the findings of pull request 16. Then run python process/check.py and python -m process.guard check --repo-root . --proposal ${NARROW}; both must pass. Report each edit and anything you did not apply and why.`, NARROW_SCHEMA),
])

if (!integrate) throw new Error(`The integrating writer returned nothing. ${HUB} may be half-edited; check it against the round 1 result before rerunning.`)
log(`Integrate: ${ok(integrate.grafts_applied).length} graft(s) applied, ${ok(integrate.grafts_declined).length} declined, ${ok(integrate.pr16_edits).length} edit(s) for the 13 December findings. Build ${integrate.build_hours_total} h. Main body ${integrate.word_count_main} words. Rows: built ${integrate.type_counts.built}, designed ${integrate.type_counts.designed}, agreement ${integrate.type_counts.agreement}, not addressed ${integrate.type_counts.not_addressed}.`)
if (!narrowFix) log(`Integrate: the agent correcting ${NARROW} returned nothing; that file may still carry sentences the 13 December findings made out of date.`)
else log(`Narrow proposal: ${ok(narrowFix.edits).length} edit(s) for the 13 December findings, ${ok(narrowFix.not_applied).length} not applied.`)

// ---------------------------------------------------------------------------------------------
const VERIFIERS = [
  {
    key: 'rules-and-inflation',
    brief: `Check the changed hub against the knowledge base and AGENTS.md. Every finding ID it cites carries the sentence with its limit, the 13 December rows included (MIR-35, SAN-19, PIP-35, and the amended HAL-55, BRA-39, PIP-31, PIP-34, SAN-18, SAG-51, EIR-35, EIR-37). Nothing is written as approved; nobody is named as an owner or decider who did not say so; nothing tracks or assesses an individual elf; nothing from the HAL-43 confidence, no pointer to where it is, and no individual named as the person whose knowledge is at risk (read the P-07, P-12 and P-15 rows word by word). Then the inflation test on each of the fifteen rows: "built" has a demo step on delivered rows in section 6; "designed" names a gate that exists and a condition actually stated; "agreement" names a real decider and a concrete artefact; counts match; no sentence says the hub solves or covers all fifteen. A graft that was written as built but runs into a stated condition is a blocker. Also check the edits made to ${NARROW} for the same findings (listed below).`,
  },
  {
    key: 'data-fit',
    brief: `Recount every figure in the hub from sample_data/ and compare with the cited SD row: value, numerator, denominator, alias tier. Pay most attention to figures that came in with the grafts: a figure taken from another package must match its SD row, and no sample share may be scaled to an NPE count. Check each journey step reads files, columns and row ids that exist, and that every invented input is marked.`,
  },
  {
    key: 'jury-and-feasibility',
    brief: `Read the changed hub as a juror and as its builder. Exactly one slice, user, journey, hypothesis and metric, stated the same way in sections 1, 5 and 6. Section 10's table still sums to 56 person-hours with 8 held back, every graft that costs hours names what it displaced, and the cut order protects the main journey. The grafts did not turn it into a patchwork: point to anything that reads as bolted on. The hub carries no score, rank or judgment of the two teammates' packages (those belong in ${NOTES} only). Both Gate 1 documents can be written from this file alone. The main body is within 9,500 words.`,
  },
]

phase('Verify')
const reviews = ok(await parallel(VERIFIERS.map(v => () => ask(`verify:${v.key}`, 'Verify', `You attack the hub proposal as it stands after grafting, ${HUB}, through one lens: ${v.key}. You are read-only.

${v.brief}

What the writers say they changed:
${J({ grafts_applied: integrate.grafts_applied, pr16_edits: integrate.pr16_edits, new_sd_rows: ok(integrate.new_sd_rows), narrow_edits: narrowFix ? ok(narrowFix.edits) : 'the narrow proposal was not corrected' })}

Report findings with a severity: blocker (a cannot-win risk, a broken rule, a wrong figure that carries a claim, an inflated row), major (would mislead the team or the jury), minor. For each: where, what is wrong, the evidence, the smallest fix. Do not report style preferences. Set lens to "${v.key}".`, FINDINGS_SCHEMA)))).filter(Boolean)

if (reviews.length < VERIFIERS.length) log(`Verify: ${reviews.length} of ${VERIFIERS.length} lenses returned; the others are unchecked.`)
const findings = reviews.flatMap(r => ok(r.findings).map(f => ({ ...f, lens: r.lens })))
const sev = s => findings.filter(f => f.severity === s).length
log(`Verify: ${sev('blocker')} blocker(s), ${sev('major')} major, ${sev('minor')} minor finding(s) on the grafted hub.`)

let fix = null
if (findings.length) {
  fix = await ask('verify:fix', 'Verify', `You fix the hub proposal. You are the only writer now of ${HUB}, of ${NARROW} where a finding is about it, and, only where a figure is wrong, of knowledge/numbers.md and process/sample_data_profile.py. Write no other file.

Findings from three adversarial readers (check each against the file and the sources before acting; they can be wrong):
${J(findings)}

Apply every blocker and major finding that holds, and minor ones where the fix is small. An inflated row is retyped and the counts follow. Section 10 still sums to 56 person-hours. Do not add length; the main body stays at or under 9,500 words. Do not weaken a limit to make a claim read better. Put no score or rank of the teammates' packages in the hub. Then run python process/check.py and python -m process.guard check --repo-root . --proposal ${HUB}; both must pass. Report what you applied, what you did not and why, the counts by type, the build hours, and the risks that remain.`, FIX_SCHEMA)
  if (!fix) log('Verify: the fixer returned nothing; the findings are unapplied and are returned with the result.')
  else log(`Fix: ${ok(fix.applied).length} applied, ${ok(fix.not_applied).length} not applied.`)
}

// ---------------------------------------------------------------------------------------------
phase('Rejudge')
const second = ok(await parallel(LENSES.map(l => () => ask(`rejudge:${l.key}`, 'Rejudge', judgePrompt(l, 2), JUDGE_SCHEMA)))).filter(Boolean)
if (second.length < LENSES.length) log(`Rejudge: ${second.length} of ${LENSES.length} lenses returned.`)
logSkipped(second, 'Round 2')
const board2 = second.length ? board(second) : null
const verdict = board2 ? verdictOf(board2) : 'The grafted hub has not been scored again: no lens returned.'
if (board2) {
  log(`Round 2: ${boardLine(board2)}`)
  log(`Round 2 recommendations: ${second.map(j => `${j.lens}: ${j.recommendation}`).join(' | ')}`)
}
log(`Verdict: ${verdict}`)

return {
  verdict,
  round1: { scoreboard: board1, lenses: slim(round1) },
  integrate,
  narrow_proposal: narrowFix,
  verification: {
    findings_by_severity: { blocker: sev('blocker'), major: sev('major'), minor: sev('minor') },
    applied: fix ? ok(fix.applied) : [],
    not_applied: fix ? ok(fix.not_applied) : findings.map(f => ({ finding: f.what, why: 'no fixer result' })),
    residual_risks: fix ? ok(fix.residual_risks) : [],
    type_counts: fix ? fix.type_counts : integrate.type_counts,
    build_hours_total: fix && fix.build_hours_total ? fix.build_hours_total : integrate.build_hours_total,
    check_py: fix ? fix.check_py : integrate.check_py,
    guard: fix ? fix.guard : integrate.guard,
  },
  round2: board2 ? { scoreboard: board2, lenses: slim(second) } : null,
  notes: NOTES,
  next: `If the hub scores highest, run gate1-write with { proposal: "${HUB}" }. If a rival scores higher, the team decides which package to take.`,
}
