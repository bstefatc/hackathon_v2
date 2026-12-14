export const meta = {
  name: 'gate1-write',
  description: 'Write the two Gate 1 documents (business statement, technical solution overview) from the converged proposal and the team decision, attack them from four sides, fix, and run a final gate check. Opus agents. Writes gate-1/ only; no commit, no push.',
  whenToUse: 'Run after gate1-converge or gate1-hub, once the proposal exists. Args (all optional): { decision: "the team decision in its own words", decided_by: "names", date: "14 December 2026", proposal: "proposals/gate-1-converged-proposal.md" }. For the hub pass proposal: "proposals/gate-1-hub-proposal.md". Without a decision the documents follow the proposal recommendations and are marked as awaiting sign-off.',
  phases: [
    { title: 'Spine', detail: 'one agent fixes the facts both documents must share', model: 'opus' },
    { title: 'Draft', detail: 'two writers, one per document', model: 'opus' },
    { title: 'Attack', detail: 'cold juror, evidence auditor, consistency and constraints, engineering red team', model: 'opus' },
    { title: 'Fix', detail: 'one fixer per document', model: 'opus' },
    { title: 'Gate', detail: 'cold read of both documents against the Gate 1 checklist; one repair round if needed', model: 'opus' },
  ],
}

// ---------------------------------------------------------------------------------------------
// Settings
// ---------------------------------------------------------------------------------------------

const MODEL = 'opus'
const A = args || {}
const PROPOSAL = A.proposal || 'proposals/gate-1-converged-proposal.md'
const DECISION = A.decision || ''
const DECIDED_BY = A.decided_by || ''
const DECISION_DATE = A.date || ''
const BS = 'gate-1/business-statement.md'
const TSO = 'gate-1/technical-solution-overview.md'

// ---------------------------------------------------------------------------------------------
// Text every agent gets
// ---------------------------------------------------------------------------------------------

const PRE = `You are one agent in a pipeline that writes the two Gate 1 documents for the Candy Cane Crew (four engineers), AI Hackathon vol 2, Challenge F "Elf onboarding and knowledge" at North Pole Enterprises (NPE). The repo root is your working directory. AGENTS.md is already in your context; its nine rules apply to everything you write.

WHAT GATE 1 ASKS FOR (organisers' slides, file "AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf" in the repo root, pages 7, 8 and 11; and brief §10):
- Due Monday 14 December 2026, 18:00 Kyiv. A pod that misses it is disqualified. Both documents are pushed to the pod's GitLab repository.
- Business statement, finalised: who has the problem, why it matters, the hypothesis, and how success will be measured.
- Technical solution overview, finalised: what the pod will build, the architecture, and how the pod will use AI to deliver it.
- After Gate 1: Tue 15 and Wed 16 December build and test (an end-to-end working slice, mentor feedback, "the Christmas Curveball", failure scenarios, security, human review). Thu 17 December: release candidate, evidence pack, 5-minute demo, 3-minute Q&A.
- Judging: business outcome 25% (problem, benefit, success metric); working solution 25% (a live end-to-end scenario); engineering quality 25% (tests, architecture, reliability); AI-first execution 25% (AI across the whole lifecycle).
- A project cannot win if its main user journey does not work, if it creates an obvious security, privacy or responsible-AI risk, or if the team cannot explain or test its important AI failure scenarios.
- The sponsor: "I'm not asking you for an app. I'm asking you to understand one of our problems better than we do, and to show me something that actually helps." The slides add: "AI is not the deliverable. It is how the team becomes more capable."

WHERE THE CONTENT COMES FROM:
- The proposal to write up is ${PROPOSAL}. It was drafted by AI agents and then, possibly, edited by the team. Where the team's recorded decision differs from the proposal, the decision wins.
- Facts about NPE live in knowledge/ (findings.csv, problems.md, constraints.md, numbers.md). Figures from the organisers' sample data are the SD rows in knowledge/numbers.md and are printed by: python -I process/sample_data_profile.py. The sample files in sample_data/ are synthetic, anonymised samples (brief §6): a share of a sample is not a count for NPE, and every such figure is written with its denominator.
- The older drafts under monday-14-docs/ and the other files in proposals/ are superseded unless the proposal says a part is reused. Do not copy text from them without checking it against the proposal and the knowledge base.

IF THE PROPOSAL IS A HUB. A hub proposal gives each of the fifteen problems in knowledge/problems.md one of four types, and builds one slice:
- built: the 17 December demo has a step that reads delivered rows of sample_data/ and produces an output for this problem.
- designed: a mechanism for a later phase, behind a named gate (who must decide or be consulted first, and the condition they stated).
- agreement: no software; an agreement the pod proposes, with who decides and what the pod hands them.
- not addressed: with the reason.
Then the documents have one user, one journey, one hypothesis and one metric, all of them the slice's, and the hub is the frame around the slice. Keep every row's type exactly as the proposal has it. Never write that the pod solves, resolves or covers all fifteen problems: it gives each a typed answer, and most are designed or proposed, not built. Never invent software for a row typed agreement. If the proposal does not type its problems, ignore this paragraph.

HOW TO WORK:
- Do not invoke any skill with the Skill tool, and do not read anything under .claude/ or _bmad/.
- You are read-only unless your task names you the writer of specific files. Never commit, push, stash, switch branch or delete a file. Never post in the stakeholder chat. No network access is needed.
- Do not open the big CSVs with a file-reading tool. Pipe a throwaway script to Python on standard input from the Bash tool, so that no script file is written anywhere: python -I - sample_data <<'EOF' ... EOF (the script reads the folder from sys.argv[1]). Standard library only. Never write a script or an output file inside the repo.
- Cite NPE facts by the knowledge base's own IDs: finding IDs such as HAL-03 with the limit that changes their meaning, SD-nn, P-nn, OQ-nn, "brief §7", "company §6". Never the E-###, S-### or A-### numbers of monday-14-docs, never the retired C1-C17, Q-01..Q-12 or C-01..C-29 IDs.
- Nothing is approved by any stakeholder; they stated conditions. HAL-43 records a confidence: never repeat, summarise or hint at what Halvard Pine said about himself.
- Keep two things apart: (a) AI inside the product at run time, if any, and (b) how the four-person pod uses AI to do discovery, design, build, test and review. The technical overview must explain (b) whatever the answer to (a) is.
- Your final structured output is the return value of a function call, read by a script and by other agents. Put the content in it; do not address a person.`

const STYLE = `HOW THE DOCUMENTS READ. A juror reads eight pods' documents in one sitting and has never seen this repo.
- Plain English, full sentences, short paragraphs. Lead each section with its answer. No internal jargon, no labels invented during drafting, no option letters, no file-status talk. Define an NPE term the first time it appears (The Hollow is the wiki; FORGE is the production system; a returner is a seasonal elf who has worked a season before).
- The headings answer the organisers' questions in the organisers' words, in their order, so a juror can tick them off.
- Say each thing once. A number appears with what it counts and where it comes from. A limit is stated once, where it applies.
- Tables for things a reader compares; prose for reasoning. One Mermaid diagram in the technical overview.
- Citations sit in brackets at the end of the sentence they support, as IDs, and the document ends with a short "Sources" section that says where the IDs resolve (paths in this repo), since the documents are also pushed to another repository where relative links will not resolve. Do not use relative links into the repo in the body.
- No sentence may claim more than its source carries. "Eira Lund said the Council would need ...", never "the Council approved ...".`

// ---------------------------------------------------------------------------------------------
// Schemas
// ---------------------------------------------------------------------------------------------

const S = { type: 'string' }
const SA = { type: 'array', items: { type: 'string' } }
const obj = (properties, required) => ({ type: 'object', properties, required })
const arr = (properties, required) => ({ type: 'array', items: obj(properties, required) })

const SPINE_SCHEMA = obj({
  decision_status: { type: 'string', enum: ['recorded by the team', 'passed in args and recorded now', 'none recorded - following the proposal recommendations'] },
  decision_text: S,
  status_line_for_documents: S,
  solution_name: S,
  who_has_the_problem: S,
  problem_statement: S,
  why_it_matters: arr({ claim: S, source: S, limit: S }, ['claim', 'source']),
  problem_groups: arr({ name: S, p_ids: SA, addressed: S, how_or_why_not: S }, ['name', 'p_ids', 'addressed', 'how_or_why_not']),
  is_hub: { type: 'boolean' },
  problem_rows: arr({
    p: S, group: S,
    type: { type: 'string', enum: ['built', 'designed', 'agreement', 'not addressed'] },
    answer: S, who_decides_and_condition: S, pod_hands_over: S,
  }, ['p', 'group', 'type', 'answer']),
  hub_frame: { type: 'string', description: 'for a hub: what ties the groups together and what happens after the slice, in at most 120 words; otherwise empty' },
  hypothesis: S,
  success_metric: obj({
    primary: S, definition: S, baseline: S, baseline_source: S, target: S,
    how_measured_without_tracking_individuals: S, guardrails: SA, kill_criteria: SA,
  }, ['primary', 'definition', 'baseline', 'baseline_source', 'target', 'how_measured_without_tracking_individuals']),
  what_we_build: SA,
  out_of_scope: SA,
  demo_journey: arr({ step: S, actor: S, data_used: S, ai_rule_or_human: S }, ['step', 'actor', 'data_used', 'ai_rule_or_human']),
  architecture: obj({ components: SA, data_flow: S, stack: S, where_ai_runs: S, behaviour_with_model_off: S }, ['components', 'data_flow', 'stack', 'where_ai_runs', 'behaviour_with_model_off']),
  ai_in_product: arr({ task: S, failure_scenarios: SA }, ['task', 'failure_scenarios']),
  ai_in_delivery: arr({ lifecycle_stage: S, how: S, human_check: S, evidence_in_repo: S }, ['lifecycle_stage', 'how', 'human_check']),
  build_plan: SA,
  constraints: arr({ constraint: S, source: S, how_respected: S }, ['constraint', 'source', 'how_respected']),
  numbers: arr({ figure: S, value: S, source: S, what_it_counts: S }, ['figure', 'value', 'source', 'what_it_counts']),
  terms: arr({ term: S, meaning: S }, ['term', 'meaning']),
  problems_found_in_the_proposal: SA,
  questions_only_the_team_can_answer: SA,
}, ['decision_status', 'status_line_for_documents', 'solution_name', 'who_has_the_problem', 'problem_statement', 'why_it_matters', 'problem_groups', 'hypothesis', 'success_metric', 'what_we_build', 'demo_journey', 'architecture', 'ai_in_product', 'ai_in_delivery', 'constraints', 'numbers', 'terms', 'problems_found_in_the_proposal'])

const DRAFT_SCHEMA = obj({
  path: S, word_count: { type: 'number' }, headings: SA,
  spine_items_not_used: SA, doubts: SA,
}, ['path', 'word_count', 'headings'])

const DOC = { type: 'string', enum: ['business-statement', 'technical-solution-overview', 'both'] }
const FINDINGS_SCHEMA = obj({
  findings: arr({
    doc: DOC,
    severity: { type: 'string', enum: ['blocker', 'major', 'minor'] },
    location: S, claim: S, problem: S, evidence: S, fix: S,
  }, ['doc', 'severity', 'location', 'problem', 'fix']),
  overall: S,
}, ['findings', 'overall'])

const FIX_SCHEMA = obj({
  applied: arr({ finding: S, change: S }, ['finding', 'change']),
  not_applied: arr({ finding: S, why: S }, ['finding', 'why']),
  spine_changes: SA,
  word_count: { type: 'number' },
}, ['applied', 'not_applied'])

const GATE_SCHEMA = obj({
  ready: { type: 'boolean' },
  answers: obj({
    who_has_the_problem: S, why_it_matters: S, hypothesis: S, how_success_is_measured: S,
    what_will_be_built: S, architecture: S, how_the_pod_uses_ai_to_deliver: S,
  }, ['who_has_the_problem', 'why_it_matters', 'hypothesis', 'how_success_is_measured', 'what_will_be_built', 'architecture', 'how_the_pod_uses_ai_to_deliver']),
  checklist: arr({ item: S, pass: { type: 'boolean' }, note: S }, ['item', 'pass']),
  unresolved: arr({
    doc: DOC,
    severity: { type: 'string', enum: ['blocker', 'major', 'minor'] },
    location: S, problem: S, fix: S,
  }, ['doc', 'severity', 'location', 'problem', 'fix']),
  check_py_result: S,
  human_actions: SA,
}, ['ready', 'answers', 'checklist', 'unresolved', 'check_py_result', 'human_actions'])

// ---------------------------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------------------------

const ask = (label, phaseTitle, prompt, schema) => {
  const full = PRE + '\n\n=== YOUR TASK ===\n' + prompt
  // About 4 characters per token: warn when one prompt alone takes a large share of an agent's context.
  if (full.length > 300000) log(`${label}: the prompt is ${Math.round(full.length / 1000)}k characters; the agent has little room left to read files.`)
  return agent(full, { label, phase: phaseTitle, model: MODEL, schema })
}

const J = value => JSON.stringify(value)
const ok = list => (list || []).filter(Boolean)

// ---------------------------------------------------------------------------------------------
// Phase 1: Spine. The facts both documents must share.
// ---------------------------------------------------------------------------------------------

const decisionBlock = DECISION
  ? `The team's decision, passed to this run in the team's own words${DECIDED_BY ? ` (by ${DECIDED_BY}${DECISION_DATE ? `, ${DECISION_DATE}` : ''})` : ''}:\n"""\n${DECISION}\n"""\nThis text is the decision; where it differs from the proposal, it wins. ${DECIDED_BY ? `You are the only writer of proposals/README.md in this step: if the decision is not yet recorded there, add a section "Decisions" (or append to it) with the date, who decided, and the decision quoted exactly as given above, then one line on what it changes in ${PROPOSAL}. Add nothing the text does not say.` : 'No name came with it, so do NOT record it in proposals/README.md; report that a named teammate still has to record it (AGENTS.md rule 7).'}`
  : `No decision was passed to this run. Look in proposals/README.md for a decision the team recorded with a date. If there is one, it wins over the proposal. If there is none, follow the recommendation on each line of the proposal's decision sheet, set decision_status accordingly, and make the status line say the documents await the team's sign-off.`

const spine = await ask('spine', 'Spine', `Fix the facts that both Gate 1 documents must share, so that two writers working apart cannot drift.

Read ${PROPOSAL} in full, proposals/README.md, process/deliverables.md, and the parts of knowledge/ the proposal cites (open every cited finding row and SD row and check it carries the claim).

${decisionBlock}

If the decision names one of the candidates in the proposal's appendix "Candidates not chosen" instead of the main proposal, build the spine from that candidate, fill what the appendix leaves open from the main proposal only where the two do not conflict, and list every such fill under problems_found_in_the_proposal.

Return the spine:
- the status line both documents will carry under their title: who drafted them (AI agents in the gate1-write workflow), the date, and whether the team has adopted them, exactly as the facts stand;
- the solution's name, the one user and the problem statement in words a hall lead would recognise;
- each "why it matters" claim with its source ID and the limit that changes its meaning;
- the problem groups with their P-nn, and for each whether the proposal addresses it and how, or why not;
- is_hub: true if the proposal types each problem as built, designed, agreement or not addressed. If it is, also return problem_rows with all fifteen problems exactly once, each with the proposal's own type (apply the definitions above: if the proposal calls a row built and no demo step produces an output for it, type it designed and list the difference under problems_found_in_the_proposal), and hub_frame. The user, the hypothesis and the metric are the slice's. If it is not a hub, return is_hub false and leave problem_rows empty;
- the hypothesis, in one falsifiable sentence;
- the success metric: definition, baseline, where the baseline comes from (recompute any sample-data baseline yourself with python -I and compare with the SD row), target, how it is measured without tracking or ranking an individual, guardrails, kill criteria;
- what the pod builds, what is out of scope, and the demo journey step by step with the data each step reads;
- the architecture: components, data flow, stack, where a model runs if anywhere, what happens with the model off;
- AI in the product with its failure scenarios, and, separately, how the pod uses AI at each lifecycle stage with the human check and the evidence already in the repo;
- the build plan, the constraints with sources, every number either document may quote (value, source ID, what it counts), and the NPE terms a juror needs defined.

If the proposal contradicts itself, cites a row that does not carry the claim, or leaves out something that a document must state, do not invent a fix: list it under problems_found_in_the_proposal and choose the most cautious reading for the spine. List the questions only the team can answer.`, SPINE_SCHEMA)

if (!spine) throw new Error('The spine agent returned nothing; the two documents cannot be written consistently without it. Resume the workflow to retry.')
log(`Spine: "${spine.solution_name}". Decision: ${spine.decision_status}. ${ok(spine.problems_found_in_the_proposal).length} problem(s) found in the proposal.`)

// ---------------------------------------------------------------------------------------------
// Phase 2: Draft. Two writers, two files.
// ---------------------------------------------------------------------------------------------

const DOCS = [
  {
    key: 'business-statement', path: BS,
    brief: `Write the business statement. Length: about 900 to 1,300 words plus at most two tables; for a hub (the spine's is_hub is true), about 1,200 to 1,700 words plus at most two tables.

Sections, in this order, with these headings:
1. "Who has the problem": the one user, what happens to them today, told concretely; then who else is affected. For a hub: the slice's user first, then in a few sentences the wider set of people the hub's groups are about.
2. "Why it matters": the cost in the sample data and in what people said, each with its source; the sponsor's target outcome (brief §9) and the dates that make it urgent (brief §2). Include one table of the problems. If the proposal is not a hub: group, the problems in it (P-nn), what the data shows, and whether this proposal addresses it. If it is a hub: one row per problem, under its group, with what the data shows, the answer in one line, and its type in plain words ("built for the demo", "designed for later; needs <who> first", "an agreement we propose to <who>", "not addressed"); then one sentence with the count of each type. Be plain about what is not built and why; a juror trusts a team that says what it left out.
3. "Our hypothesis": one falsifiable sentence, then what would prove it wrong.
4. "How we will measure success": the primary measure, its baseline and where the baseline comes from, the target, how it is measured without tracking or ranking any elf (brief §7, §8), the guardrail measures, and what would make the team stop.
5. "What we are not claiming": the limits of the evidence in three or four sentences (simulated stakeholders, a synthetic sample, nothing approved). For a hub, say here that the pod builds one slice and that the rest is designed or proposed, and never that the hub solves or covers every problem.
6. "Sources".

Do not describe the architecture or the build here; one sentence naming what the pod will build, pointing to the technical solution overview, is enough.`,
  },
  {
    key: 'technical-solution-overview', path: TSO,
    brief: `Write the technical solution overview. Length: about 1,400 to 2,000 words plus one Mermaid diagram and at most four tables; for a hub (the spine's is_hub is true), up to 2,300 words and five tables.

Sections, in this order, with these headings:
1. "What we will build": the product in one paragraph, then the demo journey step by step (who does what, what the system does, which sample file and columns each step reads), then what is out of scope. For a hub: the slice is what is built; after the journey add a short part, "What the hub adds after the slice", that lists the rows typed designed with the gate each waits behind, in a table. Rows typed agreement are named in one sentence and left to the business statement: do not describe software for them.
2. "Architecture": one Mermaid diagram, a component table (component, responsibility, technology), the data the system reads and how the messy values are handled, and what the system does with the model switched off or the network down.
3. "AI in the product, and how it can fail": each AI task and why a rule would not do; a table of failure scenarios with the guard and the named test for each. If no model runs in the product at run time, say so in the first sentence and explain why that is the right design for this problem.
4. "How our pod uses AI to deliver it": a table by lifecycle stage (discovery, design, build, test, review, demo): what the AI does, what a person checks, and the evidence that exists in the repo today. This section is about the team's way of working, not the product.
5. "Quality, security and privacy": the tests and the CI gate, the personal-data rules (brief §8, company §6) and how the design keeps to them, what is never stored or sent.
6. "Plan for 15 to 17 December": half-day slots, who owns what by role, the cut line if time runs out, and how the plan absorbs a changed requirement.
7. "Risks and open questions".
8. "Sources".

Do not re-argue the business case here; one short paragraph that restates the user, the problem and the success measure, in the same words as the spine, is enough.`,
  },
]

const draftPrompt = d => `You are the ONLY writer of ${d.path}. Create the folder gate-1/ if it does not exist; create no other file.

${d.brief}

${STYLE}

The spine both documents share. Use its wording for the user, the problem, the hypothesis, the metric, the solution name and every number, so the two documents agree to the word on these:

${J(spine)}

You may read ${PROPOSAL} and the knowledge base for detail, and you may look at monday-14-docs/deliverables/ to see how a finished document of this kind is laid out, but every statement must come from the spine, the proposal or the knowledge base, never from an older draft. Put the title on the first line and the spine's status line directly under it. If the spine lacks something a section needs, write the section with what there is and report the gap in doubts; do not invent it.`

const drafts = await parallel(DOCS.map(d => () => ask(`draft:${d.key}`, 'Draft', draftPrompt(d), DRAFT_SCHEMA).then(r => r && { key: d.key, ...r })))
const written = ok(drafts)
if (written.length < DOCS.length) throw new Error(`Only ${written.length} of 2 documents were written. Resume the workflow to retry the Draft stage.`)
log(`Draft: ${written.map(w => `${w.path} (${w.word_count} words)`).join(', ')}.`)

// ---------------------------------------------------------------------------------------------
// Phase 3: Attack. Four different lenses, each reads both documents.
// ---------------------------------------------------------------------------------------------

const LENSES = [
  {
    key: 'cold-juror',
    brief: `You are a hackathon juror. Read ONLY ${BS} and ${TSO}; open nothing else in the repo. For each of the seven things Gate 1 asks for (who has the problem, why it matters, the hypothesis, how success is measured, what will be built, the architecture, how the pod uses AI to deliver it), can you state the answer in one sentence after one reading? Where you cannot, that is a finding. Then score the pair mentally against the four judging criteria and report what loses marks: a vague user, a metric without a baseline, a hypothesis that cannot fail, a journey you could not picture, AI described as a feature list, terms nobody explained, repetition, padding, anything that reads as written for the team and not for you.`,
  },
  {
    key: 'evidence-auditor',
    brief: `Audit every claim about NPE in ${BS} and ${TSO}. For each cited finding ID open the row in knowledge/findings.csv: does it carry the sentence, and is the limit that changes its meaning stated? For each SD id open knowledge/numbers.md and recompute the figure yourself from sample_data/ with python -I. A claim with no citation, a sample share written as an NPE count, a figure with no denominator, a claim graded Withdrawn, Conflicting or Not accepted in knowledge/problems.md, anything presented as approved or validated, a retired ID or an E-/S-/A- number, and any hint of the HAL-43 confidence are each a finding. Run python process/check.py and report what it says about gate-1/.`,
  },
  {
    key: 'consistency-and-constraints',
    brief: `Check ${BS} and ${TSO} against each other, against the spine below, against ${PROPOSAL} and against knowledge/constraints.md. The two documents must name the same user, problem, hypothesis, metric, target, solution and numbers, in the same words. Nothing may track or rank an individual elf or assess one (brief §7, §8); any change to rostering or measurement needs Works Council consultation and must be written as a condition, not a fact; nothing may disrupt production before 23 December; spending above EUR 50,000 needs the CFO. Check that nothing the technical overview builds lacks a reason in the business statement. If the spine's is_hub is false: every problem group the business statement says is addressed has a mechanism in the technical overview. If it is true: every row the business statement types as built has a step in the technical overview's demo journey that produces an output for it; every row typed designed names the same gate in both documents; a row typed agreement needs no mechanism in the technical overview and must not have software described for it; each of the fifteen problems appears once with the type the spine gives it; the counts by type agree; and neither document says or implies that the pod solves, resolves or covers all fifteen.`,
  },
  {
    key: 'engineering-red-team',
    brief: `You must build this on Tuesday and demo it on Thursday. Trace every step of the demo journey in ${TSO} to rows in sample_data/ (open them with python -I): do the rows exist and say what the step needs? What must be invented? Is the architecture buildable and testable by four people in two days, and is the cut line real? Is every AI failure scenario paired with a guard and a named, runnable test (see tests/ai_failures/ and process/guard.py for what exists)? What happens with the model off? Is anything personal stored or sent? Does the section on how the pod uses AI describe the pod's own process with human checks and evidence, or does it describe the product? Would any of the three "cannot win" rules bite on stage?`,
  },
]

const attack = roundLabel => parallel(LENSES.map(l => () =>
  ask(`attack:${l.key}${roundLabel}`, 'Attack', `Try to break the two Gate 1 documents. ${l.brief}

${l.key === 'cold-juror' ? 'You are given nothing but the two documents, on purpose: a juror has no other context.' : `The spine the documents were written from: ${J(spine)}`}

Report only problems you have checked yourself: which document (or both), where, what the text claims, what is wrong, your evidence, and the smallest fix. Severity: "blocker" if the document as submitted would be wrong, would miss one of the seven things Gate 1 asks for, or would breach a rule; "major" if a juror or a stakeholder would mark it down; "minor" otherwise. If something is right, do not mention it.`, FINDINGS_SCHEMA)
    .then(r => r && { lens: l.key, ...r })))

const reviews = ok(await attack(''))
if (reviews.length < LENSES.length) log(`Attack: ${LENSES.length - reviews.length} of ${LENSES.length} lenses returned nothing; that side of the documents is UNVERIFIED.`)
let findings = reviews.flatMap(r => (r.findings || []).map(f => ({ lens: r.lens, ...f })))
const count = (list, sev) => list.filter(f => f.severity === sev).length
log(`Attack: ${count(findings, 'blocker')} blocker(s), ${count(findings, 'major')} major, ${count(findings, 'minor')} minor.`)

// ---------------------------------------------------------------------------------------------
// Phase 4: Fix. One fixer per document, in parallel on different files.
// ---------------------------------------------------------------------------------------------

const fixRound = (list, roundLabel) => parallel(DOCS.map(d => () => {
  const mine = list.filter(f => f.doc === d.key || f.doc === 'both')
  if (!mine.length) return Promise.resolve({ key: d.key, applied: [], not_applied: [], spine_changes: [] })
  return ask(`fix:${d.key}${roundLabel}`, 'Fix', `You are the ONLY writer of ${d.path} in this step. Another agent is fixing the other document at the same time; do not touch it.

Reviewers report these problems (findings marked "both" also go to the other fixer):

${J(mine)}

Check each finding yourself first: reviewers can be wrong. Apply every blocker and major finding that holds, and every minor one that is cheap. Where the two documents disagree, the spine below wins, so that both fixers land on the same words. If a finding proves the spine itself wrong (a number, a row that does not carry a claim, a journey step with no data), correct the document to what the evidence carries, and report the exact change under spine_changes so the other document can follow. Do not make the document longer than its limit; cut to make room.

${STYLE}

The spine: ${J(spine)}`, FIX_SCHEMA).then(r => r && { key: d.key, ...r })
}))

let fixes = ok(await fixRound(findings, ''))
const spineChanges = () => fixes.flatMap(f => (f.spine_changes || []).map(c => ({ from: f.key, change: c })))

// ---------------------------------------------------------------------------------------------
// Phase 5: Gate. Cold read against the checklist; one repair round if it fails.
// ---------------------------------------------------------------------------------------------

const gatePrompt = previous => `Final gate check on ${BS} and ${TSO}, as they are on disk now.

1. Read the two documents cold, before anything else, and answer the seven Gate 1 questions in one sentence each, from the documents alone. If a question cannot be answered from the documents, say "not answered".
2. Walk the content items of the checklist "Before the Gate 1 deadline" in process/deliverables.md (same user, problem and measure in both; the four questions of brief §10 answered; the technical overview covers what is built, the architecture and the team's use of AI; every claim about NPE cited, with its limit; nothing measures, ranks or identifies an individual elf). Pass or fail each, with a note.
3. Add these checks: both documents carry the same status line; the two documents agree to the word on the user, the hypothesis, the metric and every shared number; each is within its length; no retired ID, no E-/S-/A- number, no relative link in the body; the fifteen problems P-01 to P-15 are each accounted for once (addressed or explicitly left out; in a hub, each with one of the four types, the same type in both documents, and no sentence saying the pod solves or covers all fifteen); the documents have one user, one hypothesis and one primary metric.
4. The fixers changed these shared facts while fixing; check both documents now agree on each: ${J(spineChanges())}
5. These findings were raised earlier; check each blocker and major one is resolved in the text: ${J(previous.filter(f => f.severity !== 'minor'))}
6. Run python process/check.py and report its last line.

Set ready to true only if every checklist item passes, no blocker or major finding remains, and check.py reports 0 errors. List what remains under unresolved, each with the document, where, what is wrong and the smallest fix. Under human_actions list what only people can do before 18:00 Kyiv on Monday 14 December: record the decision in proposals/README.md if it is not there, fill in the sign-off in the status line, and hand both files to the teammate who carries them to the pod's GitLab repository (the team has arranged that route; do not list finding the address or testing access).`

let gate = await ask('gate', 'Gate', gatePrompt(findings), GATE_SCHEMA)
let rounds = 0

if (gate && !gate.ready && ok(gate.unresolved).some(u => u.severity !== 'minor')) {
  rounds = 1
  const open = gate.unresolved.filter(u => u.severity !== 'minor').map(u => ({ lens: 'gate', ...u }))
  log(`Gate: not ready, ${open.length} blocker/major item(s) remain. Running one repair round.`)
  const more = ok(await fixRound(open, ':round-2'))
  fixes = fixes.concat(more)
  findings = findings.concat(open)
  gate = await ask('gate:round-2', 'Gate', gatePrompt(findings), GATE_SCHEMA)
}

if (!gate) log('Gate: the gate agent returned nothing. The documents exist but are NOT gate-checked.')
else log(`Gate: ${gate.ready ? 'READY for team sign-off' : 'NOT ready'}; ${ok(gate.unresolved).length} item(s) unresolved; check.py: ${gate.check_py_result}`)

return {
  documents: [BS, TSO],
  ready: gate ? gate.ready : false,
  decision_status: spine.decision_status,
  status_line: spine.status_line_for_documents,
  seven_answers: gate ? gate.answers : null,
  checklist: gate ? gate.checklist : null,
  unresolved: gate ? gate.unresolved : 'gate check did not run',
  human_actions: gate ? gate.human_actions : null,
  check_py: gate ? gate.check_py_result : null,
  problems_found_in_the_proposal: spine.problems_found_in_the_proposal,
  questions_only_the_team_can_answer: spine.questions_only_the_team_can_answer,
  attack: {
    lenses_run: reviews.map(r => r.lens),
    first_round: { blocker: count(reviews.flatMap(r => r.findings || []), 'blocker'), major: count(reviews.flatMap(r => r.findings || []), 'major'), minor: count(reviews.flatMap(r => r.findings || []), 'minor') },
    repair_rounds_after_gate: rounds,
  },
  not_applied: fixes.flatMap(f => (f.not_applied || []).map(n => ({ doc: f.key, ...n }))),
  spine_changes_made_by_fixers: spineChanges(),
}
