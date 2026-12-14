export const meta = {
  name: 'gate1-converge',
  description: 'Ground the organisers sample data, digest every Gate 1 draft, and converge on ONE candidate proposal with a decision sheet. Opus agents. Writes knowledge/ and proposals/ only; no commit, no push.',
  whenToUse: 'Run first, before gate1-write. Needs sample_data/, knowledge/, proposals/ and monday-14-docs/ in the working tree. Optional args: { lean: true } runs 2 designers and 2 judges instead of 4 and 3.',
  phases: [
    { title: 'Ground', detail: 'profile the six sample CSVs, hunt links across them, digest the binding constraints, write and re-derive the figures', model: 'opus' },
    { title: 'Extract', detail: 'one reader per family of existing drafts: what it proposes, which problems it reaches, which data it assumed', model: 'opus' },
    { title: 'Map', detail: 'P-01..P-15 against the data and the drafts; 3-4 problem groups', model: 'opus' },
    { title: 'Design', detail: 'independent candidate proposals from different starting points', model: 'opus' },
    { title: 'Judge', detail: 'jury, stakeholder and builder lenses score every candidate', model: 'opus' },
    { title: 'Synthesize', detail: 'one writer produces proposals/gate-1-converged-proposal.md', model: 'opus' },
    { title: 'Verify', detail: 'three adversarial lenses on the written proposal, then one fixer', model: 'opus' },
  ],
}

// ---------------------------------------------------------------------------------------------
// Settings
// ---------------------------------------------------------------------------------------------

const MODEL = 'opus'
const LEAN = !!(args && args.lean)
const PROPOSAL_PATH = 'proposals/gate-1-converged-proposal.md'
// Full notes go to this folder as plain .txt files; prompts carry only short summaries and the paths.
// It is listed in .git/info/exclude, and process/check.py reads .md files only, so it never reaches a commit or the checker.
const WORK = '.gate1-work'

// ---------------------------------------------------------------------------------------------
// Text every agent gets
// ---------------------------------------------------------------------------------------------

const PRE = `You are one agent in a pipeline that helps the Candy Cane Crew (four engineers) finish Gate 1 of the AI Hackathon vol 2, Challenge F "Elf onboarding and knowledge" at North Pole Enterprises (NPE). The repo root is your working directory. AGENTS.md is already in your context; its nine rules apply to everything you write.

WHAT GATE 1 IS (organisers' slides, file "AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf" in the repo root, pages 7, 8 and 11):
- Due Monday 14 December 2026, 18:00 Kyiv. A pod that misses it is disqualified.
- Business statement, finalised: who has the problem, why it matters, the hypothesis, and how success will be measured.
- Technical solution overview, finalised: what the pod will build, the architecture, and how the pod will use AI to deliver it.
- Then: Tue 15 and Wed 16 December build and test (an end-to-end working slice, mentor feedback, "the Christmas Curveball", failure scenarios, security, human review). Thu 17 December: release candidate, evidence pack, 5-minute demo, 3-minute Q&A.
- Judging: business outcome 25% (problem, benefit, success metric); working solution 25% (a live end-to-end scenario); engineering quality 25% (tests, architecture, reliability); AI-first execution 25% (AI across the whole lifecycle).
- A project cannot win if its main user journey does not work, if it creates an obvious security, privacy or responsible-AI risk, or if the team cannot explain or test its important AI failure scenarios.
- The sponsor: "I'm not asking you for an app. I'm asking you to understand one of our problems better than we do, and to show me something that actually helps." The slides add: "AI is not the deliverable. It is how the team becomes more capable."

WHAT CHANGED ON 13 DECEMBER 2026: the organisers' sample data arrived in sample_data/. Every draft under proposals/ and monday-14-docs/ was written before that, by AI agents, on fixtures the drafts invented for themselves. None has been reviewed or adopted by the team. Treat each claim in those drafts as a hypothesis to check. Words such as "validated", "confirmed", "decided" or "approved" inside them have no standing.

THE SAMPLE DATA (brief section 6 describes it). Six CSV files, as delivered:
- sample_data/elfhr_seasonal_extract.csv, 3,000 rows: elf_key, department, hall_or_team, role, seasons_worked, previous_hall_or_team, contract_start, contract_end, left_early, onboarding_completed, course_attended, preferred_language
- sample_data/exit_survey.csv, 2,500 rows: response_id, department, seasons_worked, prepared_score, what_helped, what_was_missing
- sample_data/workplace_incident_log.csv, 190 rows: incident_id, date, hall, equipment, seasons_worked, weeks_since_start, severity, description
- sample_data/hollow_page_index.csv, 9,000 rows: page_id, title, space, author, owner, created, last_edited, views_last_season
- sample_data/hollow_page_texts.csv, 203 rows: page_id, title, text
- sample_data/onboarding_course_slides.csv, 112 rows: day, slide_no, section, title, slide_text, speaker_notes, last_revised
These are synthetic, anonymised samples that the organisers say are realistic. They are the data the team's demo must run on. They are not NPE production data, and the ElfHR file is a sample of about 3,000 of about 9,500 seasonal elves. Every figure you report from them states its numerator, its denominator and the file and columns it came from. A share of the sample is not a count for NPE. Spellings of departments, halls and languages vary on purpose: say whether a figure is on raw strings or after an alias table, and which table.

HOW TO WORK:
- Do not invoke any skill with the Skill tool, and do not read anything under .claude/ or _bmad/. The 42 skills vendored there are generic templates; several are interactive, and the BMAD ones write to _bmad-output/. They are out of scope for this pipeline.
- You are read-only unless your task names you the writer of specific files. Never commit, push, stash, switch branch or delete a file. Never post in the stakeholder chat. No network access is needed.
- Working notes: this pipeline keeps its intermediate results as plain-text files in the folder .gate1-work/ at the repo root (create it if it is missing). It is not part of the repo and is never committed. When your task gives you a note path there, write your FULL result to that one file with the Write tool, as plain text with the headings your task lists, and return only the short summary your output asks for: later agents read your note, so everything they need must be in it. When your task points you to other agents' notes, read them. Never write a .md file there, and never write any other file there.
- Do not open the big CSVs with a file-reading tool. Start from: python -I process/sample_data_profile.py (a raw profile, no alias merging). For anything further, pipe a throwaway script to Python on standard input from the Bash tool, so that no script file is written anywhere: python -I - sample_data <<'EOF' ... EOF (the script reads the folder from sys.argv[1]). Standard library only. Never write a script file, and never write an output file other than your note and the files your task names.
- Cite NPE facts by the knowledge base's own IDs: finding IDs such as HAL-03 with the limit from the row's "Scope or limitation" cell, P-nn, OQ-nn, "brief §7", "company §6". Never cite the E-###, S-### or A-### numbers used inside monday-14-docs, and never the retired C1-C17, Q-01..Q-12 or C-01..C-29 IDs.
- Nothing is approved by any stakeholder; they stated conditions. HAL-43 records a confidence: never repeat, summarise or hint at what Halvard Pine said about himself.
- Two different things are both called "AI" here, and you must keep them apart: (a) AI inside the product at run time, if any, and (b) how the four-person pod uses AI to do discovery, design, build, test and review. The technical overview must explain (b) whatever the answer to (a) is.
- Say "unknown" or "not in the data" rather than guess. Be concrete: file paths, column names, row ids, counts.
- Your final structured output is the return value of a function call, read by a script and by other agents. Put the content in it; do not address a person.`

// ---------------------------------------------------------------------------------------------
// Schemas
// ---------------------------------------------------------------------------------------------

const S = { type: 'string' }
const SA = { type: 'array', items: { type: 'string' } }
const obj = (properties, required) => ({ type: 'object', properties, required })
const arr = (properties, required) => ({ type: 'array', items: obj(properties, required) })

const DATA_SUMMARY_SCHEMA = obj({
  note_path: S,
  headline_facts: arr({ statement: S, value: S, counted_as: S }, ['statement', 'value', 'counted_as']),
  alias_decisions_a_person_should_check: SA,
  data_quality_problems: SA,
  absent_from_data: SA,
}, ['note_path', 'headline_facts', 'absent_from_data'])

const CROSSLINK_SUMMARY_SCHEMA = obj({
  note_path: S,
  threads: arr({ topic: S, story: S, problems: SA }, ['topic', 'story', 'problems']),
  scenarios: arr({ name: S, persona: S, in_one_line: S, must_be_invented: SA, problems: SA }, ['name', 'persona', 'in_one_line', 'must_be_invented', 'problems']),
  absent_from_data: SA,
}, ['note_path', 'threads', 'scenarios', 'absent_from_data'])

const CONSTRAINTS_SUMMARY_SCHEMA = obj({
  note_path: S,
  constraints: arr({
    rule: S, source: S,
    kind: { type: 'string', enum: ['hard rule', 'stated condition', 'date', 'approval', 'judging rule'] },
  }, ['rule', 'source', 'kind']),
  must_not_claim: SA,
  stale_notes: arr({ file: S, what_is_stale: S, correction: S }, ['file', 'what_is_stale', 'correction']),
}, ['note_path', 'constraints', 'must_not_claim', 'stale_notes'])

const EXTRACT_SUMMARY_SCHEMA = obj({
  note_path: S,
  family: S,
  files_read: SA,
  proposals: arr({
    name: S, one_line: S, primary_user: S,
    metric_measurable_from_sample_data: { type: 'string', enum: ['yes', 'partly', 'no'] },
    problems_addressed: arr({
      p: S, strength: { type: 'string', enum: ['core', 'partial', 'mentioned only'] },
    }, ['p', 'strength']),
    assumed_data_missing_from_sample: SA,
    strongest: SA,
    weakest: SA,
    reusable_paths: SA,
    open_review_findings: { type: 'number' },
  }, ['name', 'one_line', 'primary_user', 'metric_measurable_from_sample_data', 'problems_addressed', 'assumed_data_missing_from_sample', 'strongest', 'weakest']),
  cross_cutting_insights: SA,
}, ['note_path', 'family', 'files_read', 'proposals'])

const WRITE_LOG_SCHEMA = obj({
  files_changed: SA,
  what_changed: SA,
  figure_ids: arr({ id: S, figure: S, value: S, definition: S }, ['id', 'figure', 'value', 'definition']),
  alias_tables: arr({ column: S, canonical: S, variants: SA }, ['column', 'canonical', 'variants']),
  check_py_result: S,
  not_done: SA,
}, ['files_changed', 'what_changed', 'check_py_result'])

const DATA_VERDICT_SCHEMA = obj({
  verdicts: arr({
    id: S, claimed: S, found: S,
    verdict: { type: 'string', enum: ['match', 'mismatch', 'definition ambiguous', 'could not derive'] },
    note: S,
  }, ['id', 'claimed', 'found', 'verdict']),
  missing_caveats: SA,
}, ['verdicts'])

const MAP_SCHEMA = obj({
  problems: arr({
    id: S, title: S,
    data_verdict: { type: 'string', enum: ['quantifies', 'supports', 'contradicts', 'silent'] },
    data_evidence: S, interview_strength: S,
    covered_by: arr({ proposal: S, strength: S }, ['proposal', 'strength']),
    reachable_by_a_gate1_product: { type: 'string', enum: ['yes', 'partly', 'no'] },
    why: S,
  }, ['id', 'title', 'data_verdict', 'data_evidence', 'reachable_by_a_gate1_product', 'why']),
  groups: arr({
    key: S, name: S, statement: S, who_has_it: S, p_ids: SA,
    best_data_evidence: S, best_interview_evidence: S,
  }, ['key', 'name', 'statement', 'who_has_it', 'p_ids', 'best_data_evidence', 'best_interview_evidence']),
  reconciliation_with_teammate_groups: S,
  problems_no_draft_reaches: SA,
}, ['problems', 'groups', 'reconciliation_with_teammate_groups', 'problems_no_draft_reaches'])

const DESIGN_SUMMARY_SCHEMA = obj({
  note_path: S,
  name: S,
  one_sentence: S,
  who_has_the_problem: S,
  hypothesis: S,
  metric_primary: S,
  metric_baseline_and_source: S,
  metric_target: S,
  groups_addressed: arr({
    group: S, p_ids: SA, coverage: { type: 'string', enum: ['core', 'partial', 'none'] },
  }, ['group', 'p_ids', 'coverage']),
  p_ids_not_addressed: SA,
  journey: SA,
  where_ai_runs: S,
  must_be_invented: SA,
  build_in_one_paragraph: S,
  top_risks: SA,
  decisions_for_the_team: SA,
}, ['note_path', 'name', 'one_sentence', 'who_has_the_problem', 'hypothesis', 'metric_primary', 'metric_baseline_and_source', 'metric_target', 'groups_addressed', 'p_ids_not_addressed', 'journey', 'where_ai_runs', 'must_be_invented', 'top_risks', 'decisions_for_the_team'])

const judgeSchema = keys => obj({
  verdicts: arr({
    design: { type: 'string', enum: keys },
    business_outcome: { type: 'number' },
    working_solution: { type: 'number' },
    engineering_quality: { type: 'number' },
    ai_first_execution: { type: 'number' },
    fatal_flaws: SA,
    disqualifier_risks: SA,
    strongest_ideas: SA,
    required_changes: SA,
  }, ['design', 'business_outcome', 'working_solution', 'engineering_quality', 'ai_first_execution', 'fatal_flaws', 'strongest_ideas', 'required_changes']),
  ranking: { type: 'array', items: { type: 'string', enum: keys } },
  reasoning: S,
}, ['verdicts', 'ranking', 'reasoning'])

const SYNTH_SCHEMA = obj({
  path: S, name: S, summary: S,
  base_design: S, grafted: SA,
  problem_groups: arr({ name: S, p_ids: SA, coverage: S }, ['name', 'p_ids', 'coverage']),
  decision_sheet: arr({ decision: S, recommendation: S, alternatives: SA }, ['decision', 'recommendation']),
  check_py_result: S,
}, ['path', 'name', 'summary', 'base_design', 'problem_groups', 'decision_sheet', 'check_py_result'])

const FINDINGS_SCHEMA = obj({
  findings: arr({
    severity: { type: 'string', enum: ['blocker', 'major', 'minor'] },
    location: S, claim: S, problem: S, evidence: S, fix: S,
  }, ['severity', 'location', 'problem', 'fix']),
  overall: S,
}, ['findings', 'overall'])

const FIX_SCHEMA = obj({
  applied: arr({ finding: S, change: S }, ['finding', 'change']),
  not_applied: arr({ finding: S, why: S }, ['finding', 'why']),
  check_py_result: S,
  residual_risks: SA,
}, ['applied', 'not_applied', 'check_py_result'])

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
// Phase 1a: Ground. Four data analysts and one constraints reader, in parallel.
// ---------------------------------------------------------------------------------------------

const ANALYSTS = [
  {
    key: 'workforce',
    files: 'sample_data/elfhr_seasonal_extract.csv and sample_data/exit_survey.csv',
    prompt: `Profile the ElfHR seasonal extract and the exit survey.

1. Build alias tables for department and for hall_or_team (and previous_hall_or_team), using the unit and hall names in sources/organisers/company.md and brief §3 as the canonical names. Give each mapping a confidence. List the values you could not place (for example "Production", "Other", the "Seasonal Pool" teams) and say what each could mean; do not force them. Do the same for preferred_language (names and two-letter codes).
2. Returners (seasons_worked above 1): how many have a previous hall recorded; of those, how many are in the same hall this season and how many in a different one, after your alias table. Give the figure three ways: raw strings, "certain" aliases only, and all aliases, so a reader sees how much the answer depends on the mapping. Break the result down by hall where the numbers allow. Compare with the 45% in knowledge/numbers.md (SAG-02) and the limits recorded there.
3. Late starters: course_attended against contract_start, how many, first season or returner, in which halls. Compare with "about 900" (SAG-15) and say what scaling a sample share to 9,500 would and would not justify.
4. Leaving early: by first season or returner, by course attended, by hall, by contract_end week. left_early is blank for some rows: report the result with blanks excluded and as bounds. onboarding_completed against the brief's 98%.
5. Language: share of first-season elves whose preferred language is neither English nor German, after alias merging; by hall.
6. Exit survey: prepared_score overall, by seasons band and by department. The brief's "38% prepared well" has no stated definition: report score 4-5 and score 5 only, and say which is closer. Who answers the survey: compare its mix by seasons and department with the ElfHR sample, and say whether early leavers can be in it (brief §2, §3).
7. what_helped and what_was_missing are near-closed vocabularies. Count every phrase, overall and by seasons band and department, and map each phrase to the P-nn problem in knowledge/problems.md it speaks to, or to none.
List what a reader might expect in these two files and will not find.`,
  },
  {
    key: 'incidents-and-course',
    files: 'sample_data/workplace_incident_log.csv and sample_data/onboarding_course_slides.csv',
    prompt: `Profile the workplace incident log and the onboarding course slides.

Incident log:
1. Alias table for hall. Incidents by hall, equipment, severity and month.
2. By seasons_worked (first season against returner) and by weeks_since_start (it is blank for some rows: report with blanks excluded and as bounds). Compare with the 58% in knowledge/numbers.md and knowledge/problems.md P-10 and the limits recorded there.
3. Read every description. Classify the trailing remarks and repeated phrases ("First week on the station", "Veteran was with another new elf", "new to this hall", "Normally works in ...", guard not used, and whatever else recurs) and count each class. For each class say which P-nn it speaks to. Report how many incidents involve an experienced elf in an unfamiliar hall.
4. The log has 190 rows and the brief says about 190 incidents were reported last season, while the ElfHR file is a sample of about 3,000 of 9,500. Say plainly which rates can and cannot be computed by combining the two files.

Course slides:
5. Structure by day and section, slide counts, last_revised range. Read all 112 slides and all speaker notes.
6. List every slide or note that names a system, place or rule that has changed or that the note itself doubts (brief §6 says some do), with slide numbers.
7. What the three days cover and what they do not: is there anything specific to a hall, a station or a machine? How long is the safety part and what is it? In which languages?
8. Set the course content against the exit survey's what_was_missing phrases (run the profile script to see them): which missing items could a classroom course ever cover, and which could it not?
List what a reader might expect in these two files and will not find.`,
  },
  {
    key: 'hollow',
    files: 'sample_data/hollow_page_index.csv and sample_data/hollow_page_texts.csv',
    prompt: `Profile The Hollow (the wiki): the page index and the page texts.

1. Index: pages by space; owners blank, "(deactivated user)", and owner different from author; age of last edit; view concentration (share of views on the top 10, 100 and 500 pages; pages with 0 views). Are the most viewed pages the useful ones? List the 20 most viewed with space and last edit.
2. Duplicates: normalise titles (strip "Copy of", "(old)", "v2", "DRAFT", ": user guide", "checklist", "FAQ -", "How to ...", "Onboarding:", "Policy:", "Process:" and similar) and count pages per topic. Which topics have the most competing pages? How many station-setup pages are there, for how many distinct stations, and how are they spread across spaces?
3. Texts: only 203 pages have text. Read all of them (there are few distinct texts). Classify each distinct text as: real instruction, pointer to a person, pointer elsewhere, placeholder or stub, stale marker, meeting note. Count pages per class. Quote every text that carries a real instruction in full; they are short.
4. Conflicts: find every set of pages on one topic whose texts disagree (rejects in FORGE, board revisions, battery trays, guards, and any other). For each set give page ids, titles, last_edited, views and owner from the index, and say which page an elf searching by title would most likely open. Three text rows have page ids that are not in the index: report them and what they contain.
5. What this means for any design that searches, retrieves from or summarises The Hollow: how much answerable content is in the sample, for which questions, and what a retrieval demo on this sample would actually return. Be blunt.
6. What the index alone can support without page text: ownership gaps, staleness, duplication, view patterns. Give counts.
List what a reader might expect in these two files and will not find.`,
  },
]

const CROSSLINK_PROMPT = `Hunt the links that run ACROSS the six sample files. The organisers built the samples to be realistic, so the same story may show up in several files. Use all six.

1. For each of these threads, and any other you find, gather what each file holds, with counts and row ids: which board revision is which; where battery trays are kept; how a reject is logged in FORGE; machine guards and machine safety; the soldering station; returners placed in a hall they do not know; the three-day course repeated by returners; late starters and the one-day course; training in the elf's language; who to ask when the veteran is busy and veterans split between newcomers; no phones or screens on the floor; out-of-date Hollow pages and slides; station setups that nobody has written down; places or systems that were renamed or closed.
2. For each thread say what story the files tell together, which P-nn problems in knowledge/problems.md it speaks to, and what a five-minute demo could show from it.
3. Propose the three to five strongest end-to-end scenarios a live demo could replay using rows exactly as delivered. For each: the persona, each step with the file, columns and row ids it reads, and everything the scenario would still have to invent. Rank them by how little they invent.
4. List what is NOT in any of the six files although the existing drafts lean on it. Check at least: Halvard Pine's question tally, station cards, revision notices, roster PDFs, any measure of time to work alone, any per-elf performance data, veteran teaching time, station-level assignments.`

const CONSTRAINTS_PROMPT = `Digest what binds any proposal. Read knowledge/constraints.md in full, the overview table and the blocking entries of knowledge/open-questions.md, the section "Figures that do not exist" in knowledge/numbers.md, sources/organisers/brief.md sections 7 to 10, sources/organisers/company.md section 6, knowledge/stakeholders/README.md and process/deliverables.md.

Return:
1. Every constraint a design must respect, each with its source ID, who stated it, its kind, and the consequence for a design in one plain sentence. Keep hard rules (organisers' documents) apart from conditions one person stated. Include the judging rules from your briefing as kind "judging rule".
2. Sentences a Gate 1 document must not contain, because the evidence does not carry them (withdrawn, conflicting or not-accepted claims; anything presented as approved; individual tracking).
3. The figures the team wanted and nobody could supply.
4. Open questions that would block a design, by OQ id.
5. Notes in the repo that became stale when the sample data and the organisers' slides arrived on 13 December 2026. Check at least OQ-37 and OQ-38 in knowledge/open-questions.md, the "What is missing" list in sources/README.md, and the paragraph "Where these facts come from" in process/deliverables.md. For each give the file, what is stale and the corrected wording. Do not edit anything.`

// ---------------------------------------------------------------------------------------------
// Phase 1b: Extract. One reader per family of existing drafts.
// ---------------------------------------------------------------------------------------------

const FAMILIES = [
  {
    key: 'bench-answers-documents',
    files: 'monday-14-docs/README.md; monday-14-docs/deliverables/01-business-statement.md; monday-14-docs/deliverables/02-technical-solution-overview.md; every .md under monday-14-docs/deliverables/adr/ and monday-14-docs/deliverables/c4/ (skip the .svg files); monday-14-docs/docs/ai-usage-log.md; monday-14-docs/docs/workflow.md',
    note: 'This is the most complete pair of Gate 1 documents in the repo ("Bench Answers"). Report its structure too: which sections a finished pair needs, and which of its eight ADRs would survive a change of product.',
  },
  {
    key: 'bench-answers-discovery',
    files: 'monday-14-docs/discovery/option-assessment.md; ost.md; jtbd-canvas.md; synthesis.md; assumptions-candidates.md; constraints-and-numbers.md; numbers-crosscheck.md; chat-questions-before-monday.md (all under monday-14-docs/discovery/); monday-14-docs/evidence/assumptions-register.md',
    note: 'The option assessment scored seven options. Report each option as its own proposal entry, with its score and the reason it won or lost, so that no earlier idea is lost. Skip monday-14-docs/evidence/evidence-register.md, finding-id-map.csv and the two interviews-*.md files: they copy knowledge/findings.csv, which is the source of record.',
  },
  {
    key: 'bench-answers-reviews',
    files: 'review/README.md; review/review-round-1.md; review/review-round-2.md; review/pr-11-astra-ultra-review.md; and under monday-14-docs/discovery/: critique-business-statement.md, critique-technical-solution-overview.md, revision-log-business-statement.md, revision-log-technical-solution-overview.md, consistency-check.md, evidence-audit.md, self-check-business-statement.md',
    note: 'These are reviews, not proposals. Use one proposal entry named "Bench Answers (as reviewed)" and put the weight on open_review_findings: every finding still open, in one line each, with its ID. Then say which findings are about Bench Answers only and which would hit ANY proposal the team writes (metric baselines, approvals, GitLab route, evidence with no transcript).',
  },
  {
    key: 'bench-guide',
    files: 'proposals/gate-1-bench-guide-zero-runtime-ai.md; proposals/bench-guide-schema.sql; tools/offline_prep/prep_contract.py; tests/ai_failures/test_ai_failures.py; process/guard-spec.md; process/guard.py (skim for what it enforces); process/ci.py; process/grill-protocol.md; process/ai-usage-log.md; review/bench-guide-blind-grilling.md; review/option-c-astra-cross-critique.md',
    note: 'This family already has running code: a guard, a CI entry point and AI-failure tests. Say exactly what runs today (try: python -m process.ci, read-only) and what of it any final proposal could keep as evidence of engineering quality and AI-first execution.',
  },
  {
    key: 'change-control-and-station-coach',
    files: 'proposals/gate-1-decision-proposal.md; proposals/gate-1-station-coach.md',
    note: 'Two rival drafts: change control for station knowledge, and a coach for the first station walk. Report each as its own proposal entry, and what three blind AI raters changed (the decision proposal describes it).',
  },
  {
    key: 'hub-and-earlier-ideas',
    files: 'proposals/station-coverage-hub.md; proposals/gate-1-pack.md; review/gate-1-pack-knowledge-audit.md; proposals/earlier-options.md',
    note: 'station-coverage-hub.md is a teammate\'s own document (Bohdamyr Stefaniuk) and gained a section "Problem groups" on 13 December that sorts its 16 issues into five groups A to E, keyed to the retired C IDs. Translate each group to P-nn using the "Formerly" lines in knowledge/problems.md and report the grouping in cross_cutting_insights. Report the Hub, the 10 December pack, and each of the nine earlier ideas as proposal entries (short ones are fine).',
  },
  {
    key: 'budget-bands-and-stakeholders',
    files: 'proposals/budget-tiers.md; proposals/README.md; every file under proposals/by-stakeholder/; knowledge/stakeholders/README.md',
    note: 'Report each budget band as a proposal entry. In cross_cutting_insights give, per stakeholder, the one thing they would need to see in a Gate 1 proposal and the one thing they refuse, with finding IDs.',
  },
]

const extractPrompt = family => `Read one family of existing drafts and report what it proposes, so that a later stage can compare all drafts without re-reading them. Family: ${family.key}.

Files to read in full: ${family.files}.

${family.note}

For every proposal in the family, fill one entry:
- what it proposes, for which user, what would be built, any AI in the product at run time, and how it says the pod uses AI in delivery;
- its hypothesis and its success metric, where the baseline for the metric was to come from, and whether that baseline can be computed from the six sample files as delivered (open the files' headers and run python -I process/sample_data_profile.py before you answer);
- which problems P-01 to P-15 in knowledge/problems.md it addresses and how strongly: "core" only if the draft contains a mechanism that would change the problem, "partial" if it touches part of it, "mentioned only" if it names the problem without a mechanism. Be strict: a draft that lists a problem as context does not address it;
- every piece of data it assumed (fixtures, tallies, cards, datasets) and whether that data exists in sample_data/;
- review findings against it that are still open;
- its strongest and weakest parts, judged against the Gate 1 rules in your briefing;
- artifacts worth reusing whatever the final proposal is (a section, a test, a diagram, an ADR, a script), with paths.

Then list insights that cut across the family, and claims the drafts make about NPE that you could not find a finding ID for or that the cited row does not carry.`

// ---------------------------------------------------------------------------------------------
// Run Ground and Extract side by side. Extract does not need the data facts; Ground does not
// need the drafts. Everything after this needs both, so this is the one real barrier.
// ---------------------------------------------------------------------------------------------

log(`gate1-converge: ${LEAN ? 'lean' : 'full'} run on model ${MODEL}. Full notes go to ${WORK}/. Not read by any agent, on purpose: monday-14-docs/evidence/evidence-register.md, finding-id-map.csv, discovery/interviews-*.md (copies of knowledge/findings.csv), the .svg diagrams, sources/transcripts/ (cited through findings.csv), .claude/ and _bmad/.`)

// Appended to a task whose full result goes to a note.
const noteRule = (path, headings) => `

Write your full result to ${path} (plain text), under these headings: ${headings}.
Then return the summary. Keep every list in the summary to the items that matter most, at most eight per list and one or two sentences each; the detail belongs in the note, which later agents will read.`

const DATA_HEADINGS = 'ALIAS TABLES (column, canonical name, variants, confidence, note); FACTS (one per line: statement | value | numerator / denominator | file and columns | method | limitation | how it compares with the brief or the interviews | the P-nn it bears on); DATA QUALITY PROBLEMS; NOT IN THESE FILES; SURPRISES'
const CROSSLINK_HEADINGS = 'THREADS (for each: topic, the story the files tell together, the evidence per file with counts and row ids, the P-nn it speaks to, what a demo could show); SCENARIOS (for each, ranked by how little it invents: name, persona, every step with the file, columns and row ids it reads, what must be invented, the P-nn it speaks to); NOT IN ANY FILE'
const CONSTRAINT_HEADINGS = 'CONSTRAINTS (for each: the rule, its source ID, who stated it, its kind, the consequence for a design); MUST NOT CLAIM; FIGURES THAT DO NOT EXIST; OPEN QUESTIONS THAT BLOCK (OQ id, question, what it blocks); STALE NOTES (file, what is stale, corrected wording)'
const EXTRACT_HEADINGS = 'one block per proposal with: NAME; WHAT IT PROPOSES; USER; WHAT IS BUILT; AI IN THE PRODUCT; AI IN DELIVERY; HYPOTHESIS; METRIC AND BASELINE (and whether the sample data can compute it); PROBLEMS ADDRESSED (P-nn, strength, mechanism); DATA ASSUMED (and whether each exists in sample_data/); OPEN REVIEW FINDINGS (with their IDs); STRONGEST PARTS; WEAKEST PARTS; REUSABLE ARTIFACTS (paths and what each is). Then, once for the family: CROSS-CUTTING INSIGHTS; CLAIMS NEEDING RECHECK'
const DESIGN_HEADINGS = 'NAME AND ONE SENTENCE; WHO HAS THE PROBLEM; WHY IT MATTERS (each claim with its source); PROBLEM GROUPS (core, partial or none, with the mechanism); PROBLEMS NOT ADDRESSED (P-nn, why, the sentence the business statement should say); HYPOTHESIS; SUCCESS METRIC (definition, baseline and how it was computed, target, how it is measured without tracking an individual, guardrails, kill criteria); DEMO JOURNEY (each step: actor, file, columns and row ids, rule or model or person, and whether it needs data that is not in sample_data/); WHAT WE BUILD; OUT OF SCOPE; ARCHITECTURE (components, data flow, stack, where a model runs, behaviour with the model off); AI IN THE PRODUCT (each task, why not a rule, failure scenarios with guard and test); AI IN DELIVERY (each lifecycle stage, how, the human check, evidence in the repo); DATA FIT (reads as delivered, needs an alias table, must be invented); CONSTRAINTS (each and how it is respected); BUILD PLAN (half-day slots for Tuesday and Wednesday, four people); IF A REQUIREMENT CHANGES MID-BUILD; TOP RISKS; REUSE FROM EXISTING DRAFTS (paths); DECISIONS FOR THE TEAM'

const dataNote = key => `${WORK}/data-${key}.txt`
const CROSSLINK_NOTE = `${WORK}/data-crosslinks.txt`
const CONSTRAINT_NOTE = `${WORK}/constraints.txt`
const extractNote = key => `${WORK}/extract-${key}.txt`
const designNote = key => `${WORK}/design-${key}.txt`

const groundChain = async () => {
  // parallel() never rejects: a failed agent comes back as null and is reported below.
  const first = await parallel([
    ...ANALYSTS.map(a => () =>
      ask(`data:${a.key}`, 'Ground', `Files: ${a.files}.\n\n${a.prompt}\n\nEvery fact needs its numerator, denominator, file and columns, the method in one line, and its limitation. Where a fact bears on a figure in knowledge/numbers.md or a claim in knowledge/problems.md, say whether it agrees, differs or cannot be compared, and why.` + noteRule(dataNote(a.key), DATA_HEADINGS), DATA_SUMMARY_SCHEMA)
        .then(r => r && { key: a.key, ...r })),
    () => ask('data:crosslinks', 'Ground', CROSSLINK_PROMPT + noteRule(CROSSLINK_NOTE, CROSSLINK_HEADINGS), CROSSLINK_SUMMARY_SCHEMA),
    () => ask('ground:constraints', 'Ground', CONSTRAINTS_PROMPT + noteRule(CONSTRAINT_NOTE, CONSTRAINT_HEADINGS), CONSTRAINTS_SUMMARY_SCHEMA),
  ])
  const facts = ok(first.slice(0, ANALYSTS.length))
  const crosslinks = first[ANALYSTS.length]
  const constraints = first[ANALYSTS.length + 1]
  if (facts.length < ANALYSTS.length) log(`Ground: ${ANALYSTS.length - facts.length} of ${ANALYSTS.length} data analysts returned nothing; the figures section will be thinner.`)
  if (!crosslinks) log('Ground: the cross-file analyst returned nothing; designers get no ready-made demo scenarios.')
  if (!constraints) log('Ground: the constraints reader returned nothing; designers and judges must read knowledge/constraints.md themselves.')
  const dataNotes = facts.map(f => dataNote(f.key)).concat(crosslinks ? [CROSSLINK_NOTE] : [])

  // One writer for the knowledge base, so no two agents touch the same file.
  const written = await ask('ground:write-figures', 'Ground', `You are the ONLY writer of these files in this pipeline: process/sample_data_profile.py, knowledge/numbers.md, knowledge/open-questions.md, sources/README.md (its "What is missing" list only), process/deliverables.md (its paragraph "Where these facts come from" only) and AGENTS.md (one table row only, see step 3). Touch nothing else. You write no note.

Data analysts profiled the organisers' sample data. Read their notes in full before you start: ${dataNotes.join(', ')}.

Their headline facts, for orientation only (publish from the notes and from your own run of the script, not from this list): ${J(facts.map(f => ({ analyst: f.key, headline_facts: f.headline_facts, alias_decisions_a_person_should_check: f.alias_decisions_a_person_should_check })))}

A constraints reader found these notes in the repo stale: ${J(constraints ? constraints.stale_notes : [])}

Do this, in order:
1. Extend process/sample_data_profile.py so that one run prints every figure you are about to publish. Add the alias tables as plain dictionaries near the top, each entry commented with its confidence; keep "certain" aliases apart from "likely" and "guess" ones, and print alias-dependent figures both ways. Keep the raw sections that are there. Standard library only, deterministic output, no writes, no network. Run it and read the output. Where the script and an analyst's note disagree on a number, find out which is right before you publish it.
2. In knowledge/numbers.md add a second-level section "Figures from the organisers' sample data" immediately before "Figures that do not exist". Open it with a short paragraph: the files arrived on 13 December 2026 in sample_data/; they are synthetic, anonymised samples (brief §6); a figure here is a share of a sample and not a finding about NPE; the command that prints them all. Then one table with the columns: ID | Figure | Value | Counted as (numerator / denominator, file and columns) | What it counts | What it cannot show | Against the brief and the interviews. Give each row an ID SD-01, SD-02, and so on. Include only figures the script prints. Publish the figures a proposal is likely to need (between 25 and 45 rows), not every count in the notes. In the last column say where a figure agrees with, differs from or cannot be compared with a figure already in this file or a claim in knowledge/problems.md, citing finding IDs. Do not edit existing rows; if the sample bears on one, say so in your new row. Do not add anything to knowledge/findings.csv: a dataset is not a speaker. Do not edit knowledge/problems.md.
3. In AGENTS.md, add one row to the table under "## IDs": the pattern SD-07, meaning "A figure computed from the organisers' sample data", defined in knowledge/numbers.md. Change nothing else in AGENTS.md.
4. Correct the stale notes: OQ-37 (the five datasets were received on 13 December 2026 in sample_data/, commit 69ea075; say whether the transcription of Halvard Pine's tally is among them, and keep the question open for whatever is still missing), OQ-38 (the slides are now in the repo root as "AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf", commit 08562fc; pages 7, 8 and 11 carry the timeline, the Monday deadline and the judging weights), the "What is missing" list in sources/README.md, and the "Where these facts come from" paragraph of process/deliverables.md. Follow the conventions each file already uses for an answered or partly answered item.
5. Run python process/check.py and fix what it reports in the files you own. Run git status --short and confirm only your files changed.

Return the list of SD ids with their definitions exactly as published, and the alias tables exactly as they are in the script.`, WRITE_LOG_SCHEMA)

  // Independent re-derivation, blind to the script.
  let dataCheck = null
  if (written) {
    dataCheck = await ask('ground:rederive', 'Ground', `Re-derive every figure in the section "Figures from the organisers' sample data" of knowledge/numbers.md, independently. Do NOT open or run process/sample_data_profile.py, and do not read the notes in ${WORK}/: write your own code from each row's definition. Where a definition depends on an alias table, use this one, which the writer published: ${J(written.alias_tables || [])}

For each SD id return the claimed value, the value you found, and a verdict. "definition ambiguous" means two reasonable readings of the row give different numbers; say which readings. Then list caveats a careful reader would need that the row does not give (a missing denominator, a sample share written as if it were an NPE count, a figure that depends on a guessed alias, a comparison with an interview figure that counts something else). Default to doubt: if you cannot reproduce a number exactly, it is a mismatch.`, DATA_VERDICT_SCHEMA)
    const bad = dataCheck ? dataCheck.verdicts.filter(v => v.verdict !== 'match') : []
    if (!dataCheck) log('Ground: the re-derivation agent returned nothing. The SD figures are UNVERIFIED.')
    if (bad.length || (dataCheck && ok(dataCheck.missing_caveats).length)) {
      log(`Ground: ${bad.length} SD figure(s) did not reproduce and ${ok(dataCheck.missing_caveats).length} caveat(s) are missing; sending both lists to a fixer.`)
      await ask('ground:fix-figures', 'Ground', `You are the only writer of process/sample_data_profile.py and knowledge/numbers.md in this step. An independent agent re-derived the SD figures in knowledge/numbers.md and reports these problems:

${J({ not_matching: bad, missing_caveats: dataCheck.missing_caveats || [] })}

For each: work out who is right by recomputing it yourself with fresh code. Correct the script and the row so that they agree with the data; where the definition was ambiguous, rewrite it so that only one reading is possible; add the missing caveats to the "What it cannot show" cell. If a figure cannot be made exact, remove the row and say so. Run the script and python process/check.py when done.`, FIX_SCHEMA)
    }
  }
  return { facts, crosslinks, constraints, written, dataCheck, dataNotes }
}

const [ground, extractsRaw] = await parallel([
  () => groundChain(),
  () => parallel(FAMILIES.map(f => () =>
    ask(`extract:${f.key}`, 'Extract', extractPrompt(f) + noteRule(extractNote(f.key), EXTRACT_HEADINGS), EXTRACT_SUMMARY_SCHEMA)
      .then(r => r && { key: f.key, ...r }))),
])
if (!ground) throw new Error('The Ground stage failed as a whole; nothing downstream can be trusted without it. Resume the workflow to retry.')
const extracts = ok(extractsRaw)
if (extracts.length < FAMILIES.length) log(`Extract: ${FAMILIES.length - extracts.length} of ${FAMILIES.length} draft families returned nothing and are MISSING from the comparison: ${FAMILIES.filter(f => !extracts.some(e => e.key === f.key)).map(f => f.key).join(', ')}.`)

// What later prompts carry about the drafts: the short summaries and where the full notes are.
// Lists are cut here as well as in the instructions, so one talkative agent cannot flood every later prompt.
const top = (list, n) => (list || []).slice(0, n)
const draftDigest = extracts.map(e => ({
  family: e.family, full_note: extractNote(e.key),
  proposals: (e.proposals || []).map(p => ({
    name: p.name, one_line: p.one_line, user: p.primary_user,
    metric_from_sample_data: p.metric_measurable_from_sample_data,
    problems: (p.problems_addressed || []).map(a => `${a.p} ${a.strength}`).join('; '),
    missing_data: top(p.assumed_data_missing_from_sample, 4),
    strongest: top(p.strongest, 3), weakest: top(p.weakest, 3),
  })),
  cross_cutting_insights: top(e.cross_cutting_insights, 6),
}))
const draftIndex = extracts.map(e => ({
  family: e.family, files_read: e.files_read,
  proposals: (e.proposals || []).map(p => ({ name: p.name, one_line: p.one_line, reusable_paths: top(p.reusable_paths, 6) })),
}))

// Coverage matrix in plain code: which draft claims which problem, and how strongly.
const coverage = {}
for (const e of extracts) for (const p of e.proposals || []) for (const a of p.problems_addressed || []) {
  const id = (String(a.p).match(/P-\d{2}/) || [])[0]
  if (!id) continue
  if (!coverage[id]) coverage[id] = []
  coverage[id].push({ proposal: p.name, strength: a.strength })
}

const NOTES = `Full notes from earlier stages, in ${WORK}/ (read the ones your task rests on; the summaries in this prompt are only an index):
- sample data: ${ground.dataNotes.join(', ') || 'none written'}
- binding constraints: ${ground.constraints ? CONSTRAINT_NOTE : 'not written; read knowledge/constraints.md'}
- existing drafts, one note per family: ${extracts.map(e => extractNote(e.key)).join(', ') || 'none written'}
- published figures: the section "Figures from the organisers' sample data" in knowledge/numbers.md (SD ids)`

// ---------------------------------------------------------------------------------------------
// Phase 2: Map. P-01..P-15 against data and drafts; 3-4 groups.
// ---------------------------------------------------------------------------------------------

const map = await ask('map:problems', 'Map', `You are read-only. Do not edit knowledge/problems.md: it holds what the interviews and the organisers' documents show, and a figure from a synthetic sample is not a finding about NPE. What the sample shows per problem goes into the proposal, through your output.

Read knowledge/problems.md in full, the section "Figures from the organisers' sample data" in knowledge/numbers.md, the section "Problem groups" in proposals/station-coverage-hub.md, and the cross-file note ${CROSSLINK_NOTE}.

${NOTES}

What the cross-file analyst found in the sample data, in short: ${J(ground.crosslinks)}

Which existing draft claims to address which problem (strength as judged by the agents that read the drafts): ${J(coverage)}

Do this:
1. For each of P-01 to P-15: does the sample data quantify it, support it, contradict it, or say nothing? Cite SD ids. A problem the interviews established stays established when the data is silent; say "silent", do not downgrade it. Note the interview strength from the problem's own strength table, in a few words. Say whether a product the pod could build and demo by Thursday 17 December could reach the problem at all, and why. Some cannot (a hiring calendar, a succession plan); say so plainly.
2. Sort the fifteen into three or four groups. Every problem belongs to exactly one group. A group is a problem, not a feature: name it by what goes wrong and for whom, in words a hall lead would use, and give its one-sentence statement, who has it, its strongest sample-data evidence (SD ids) and its strongest interview evidence (finding IDs with their grade). Problems that no product can reach may form a group of their own ("outside what a product can change"); do not hide them inside another group. Do not rank the groups: the sponsor declined to rank.
3. Reconcile your groups with the teammate's groups A to E (translate the retired C IDs in that section through the "Formerly" lines of problems.md): where they agree, where they differ, and why yours differ.
4. List the problems that no existing draft reaches with a real mechanism.

Return all fifteen problems; keep each text field to one or two sentences.`, MAP_SCHEMA)

if (!map) throw new Error('Map stage returned nothing; cannot design without the problem groups. Resume the workflow to retry this stage.')
log(`Map: ${map.groups.length} problem groups: ${map.groups.map(g => `${g.name} [${(g.p_ids || []).join(', ')}]`).join(' | ')}`)

// ---------------------------------------------------------------------------------------------
// Phase 3: Design. Independent candidates from different starting points.
// ---------------------------------------------------------------------------------------------

const ANGLES = [
  {
    key: 'D1', label: 'data-first',
    brief: 'Start from the sample data. Take the strongest scenarios the cross-file analyst found and design the smallest product whose whole demo journey, and whose metric baseline, read rows exactly as delivered. Anything the design must invent counts against it.',
  },
  {
    key: 'D2', label: 'problem-first',
    brief: 'Start from the problem groups. Design ONE coherent product (not a platform of modules) that gives each reachable group a real mechanism, and that says honestly what it leaves alone and why. Breadth that cannot be built in two days counts against it.',
  },
  {
    key: 'D3', label: 'repair-the-best-draft',
    brief: 'Start from the strongest existing draft lineage (the dated, veteran-confirmed bench answers with change control, in its Bench Answers, Bench Guide and decision-proposal forms). Read those drafts themselves, not only the notes about them. Keep what their reviews praised and their running code (guard, CI, AI-failure tests). Repair the lineage against the sample data: replace every invented fixture with real rows, fix the metric whose baseline does not exist, close the open review findings. If the data shows the lineage cannot be repaired, say so and propose the nearest thing that can.',
  },
  {
    key: 'D4', label: 'jury-first',
    brief: 'Start from the judging rules. Design for a five-minute live demo that cannot fail, a metric a juror can check, an architecture four engineers can build and test in two days, AI failure scenarios the team can explain and test on stage, and a clear account of AI across the whole lifecycle. Then check that it still solves a real problem for a named person at NPE.',
  },
]
// A lean run keeps the two angles that differ most: start from the data, or repair the lineage the team has invested in.
const angles = LEAN ? ANGLES.filter(a => a.key === 'D1' || a.key === 'D3') : ANGLES
if (LEAN) log(`Design: lean run, angles dropped: ${ANGLES.filter(a => !angles.includes(a)).map(a => a.label).join(', ')}.`)

const designInputs = J({
  problem_groups: map.groups,
  problems: map.problems,
  problems_no_draft_reaches: map.problems_no_draft_reaches,
  sample_data_threads_and_scenarios: ground.crosslinks,
  constraints: ground.constraints ? { constraints: ground.constraints.constraints, must_not_claim: ground.constraints.must_not_claim } : null,
  existing_drafts: draftDigest,
})

const designsRaw = await parallel(angles.map(a => () =>
  ask(`design:${a.label}`, 'Design', `Design one candidate proposal for Gate 1. Your starting point: ${a.brief}

Other agents are designing from different starting points; you will not see their work. Do not hedge toward a middle: commit to your starting point and make the best case for it.

${NOTES}

The index prepared by earlier stages:

${designInputs}

Requirements for every candidate:
- One named user with one problem, stated so that a hall lead would recognise it. Each "why it matters" claim carries its source: an SD id, a finding ID with its limit, or a section of the organisers' documents.
- For each problem group: core, partial or none, with the mechanism. For each of P-01 to P-15 you do not address: why, and the one sentence the business statement should say about it. Covering a problem means changing it, not mentioning it.
- A falsifiable hypothesis ("We believe that ... for ... will ... We will know when ...").
- A success metric with a baseline the team can compute today from the sample data, or an honest statement that no baseline exists and how the first one would be taken. It must work without tracking or ranking any individual elf (brief §7, §8). Add guardrail measures and kill criteria.
- A user journey for the live demo, step by step: actor, the file, columns and row ids each step reads, and whether the step is a rule, a model or a person. Open the rows and check them. Mark every step that needs data which is not in sample_data/.
- What the pod builds by Wednesday 16 December evening, and what is out of scope.
- Architecture: components, data flow, stack, where a model runs if anywhere, and what the product does with the model switched off.
- AI in the product: each task, why a rule would not do, and its failure scenarios with a guard and a test for each. If the product needs no model at run time, say so and justify it against the judging rules.
- AI in delivery: how the four-person pod uses AI at each lifecycle stage (discovery, design, build, test, review, demo), with the human check at each stage. Point to evidence already in the repo (process/ai-usage-log.md, process/guard.py, tests/ai_failures/, the interview records).
- Data fit: what reads as delivered, what needs an alias table, what must be invented.
- How each binding constraint is respected.
- A build plan in half-day slots for Tuesday and Wednesday with four people, and what you would do when the organisers change a requirement mid-build ("the Christmas Curveball").
- Top risks, what to reuse from existing drafts (paths), and the decisions only the team can make.` + noteRule(designNote(a.key), DESIGN_HEADINGS), DESIGN_SUMMARY_SCHEMA)
    .then(d => d && { key: a.key, angle: a.label, full_note: designNote(a.key), ...d })))
const designs = ok(designsRaw)
if (!designs.length) throw new Error('No design agent returned a candidate. Resume the workflow to retry the Design stage.')
if (designs.length < angles.length) log(`Design: ${angles.length - designs.length} of ${angles.length} candidates are missing.`)
const keys = designs.map(d => d.key)

// ---------------------------------------------------------------------------------------------
// Phase 4: Judge. Three lenses, each sees every candidate.
// ---------------------------------------------------------------------------------------------

const LENSES = [
  {
    key: 'jury',
    brief: 'You are a hackathon juror who has read eight pods\' documents today. Score strictly by the four judging criteria and look hard for the three things that stop a project from winning. Reward a problem understood better than the sponsor understands it; punish a product looking for a problem.',
  },
  {
    key: 'stakeholders-and-evidence',
    brief: 'You speak for the people at NPE and for the evidence. Read knowledge/constraints.md and the profiles in knowledge/stakeholders/ for Eira Lund, Bram Tinselwood, Saga Mistel, Halvard Pine, Mira Tallow, Pip Kettleby and Santa. For each candidate: which stated condition does it break, which claim leans on a finding graded Withdrawn, Conflicting, Not accepted, Group only or Never asked, where does it track or rank an individual, where does it treat a condition as an approval, where does it quote a sample share as an NPE fact?',
  },
  {
    key: 'builder-and-data',
    brief: 'You are the engineer who has to build it on Tuesday and stand next to it on Thursday. For each candidate, trace every step of the demo journey to rows in sample_data/ (open the files with python -I and check that the rows exist and say what the design needs them to say). What must be invented? Does the metric baseline compute? Is the build plan real for four people in two days? Can each AI failure scenario be tested? What breaks when the model is off or the network is down?',
  },
]
const lenses = LEAN ? LENSES.filter(l => l.key !== 'stakeholders-and-evidence') : LENSES
if (LEAN) log('Judge: lean run, the stakeholders-and-evidence lens is dropped; the Verify stage still checks evidence.')

const judgementsRaw = await parallel(lenses.map(l => () =>
  ask(`judge:${l.key}`, 'Judge', `Judge the candidate proposals below. Your lens: ${l.brief}

Each candidate's full design is in its note (the full_note path in its entry). Read every candidate's note in full before you score any of them; the entries below are summaries.

Score each candidate from 0 to 10 on each of the four judging criteria, as seen through your lens (10 = could win the hackathon on this criterion, 5 = passable, 0 = disqualifying). A fatal flaw is something that, unrepaired, means the candidate should not be the team's proposal; list none if there is none. List the ideas in each candidate that the final proposal should keep even if the candidate loses, and the changes it would need to win. Then rank the candidates and explain the ranking in a paragraph. Refer to each candidate by its key exactly: ${keys.join(', ')}.

${NOTES}

Problem groups: ${J(map.groups)}

Binding constraints, in short: ${J(ground.constraints ? ground.constraints.constraints : [])}

Candidates: ${J(designs)}`, judgeSchema(keys))
    .then(j => j && { lens: l.key, ...j })))
const judgements = ok(judgementsRaw)
if (judgements.length < lenses.length) log(`Judge: ${lenses.length - judgements.length} of ${lenses.length} lenses returned nothing; the ranking rests on fewer views.`)

// Scoreboard in plain code.
const scoreboard = designs.map(d => {
  const vs = judgements.map(j => (j.verdicts || []).find(v => v.design === d.key)).filter(Boolean)
  const mean = f => vs.length ? vs.reduce((s, v) => s + (Number(v[f]) || 0), 0) / vs.length : 0
  const criteria = {
    business_outcome: mean('business_outcome'), working_solution: mean('working_solution'),
    engineering_quality: mean('engineering_quality'), ai_first_execution: mean('ai_first_execution'),
  }
  const total = (criteria.business_outcome + criteria.working_solution + criteria.engineering_quality + criteria.ai_first_execution) / 4
  const fatalVotes = vs.filter(v => (v.fatal_flaws || []).length > 0).length
  return { key: d.key, angle: d.angle, name: d.name, ...criteria, total: Math.round(total * 100) / 100, fatalVotes, judged_by: vs.length }
}).sort((a, b) => (a.fatalVotes - b.fatalVotes) || (b.total - a.total))
log(`Judge: ${scoreboard.map(s => `${s.key} ${s.angle} "${s.name}" ${s.total}/10${s.fatalVotes ? ` (${s.fatalVotes} lens(es) see a fatal flaw)` : ''}`).join(' | ')}`)

// ---------------------------------------------------------------------------------------------
// Phase 5: Synthesize. One writer, one file.
// ---------------------------------------------------------------------------------------------

const synth = await ask('synthesize:proposal', 'Synthesize', `You are the ONLY writer of ${PROPOSAL_PATH} and of proposals/README.md in this pipeline. Write the single proposal the team will decide on. You write no note.

Read every candidate's full note before you write: ${designs.map(d => `${d.key} ${d.full_note}`).join(', ')}.

${NOTES}

Scoreboard (sorted: fewest fatal-flaw votes first, then mean score): ${J(scoreboard)}

Candidates, in short: ${J(designs)}

What each judging lens said: ${J(judgements)}

Problem groups and the per-problem map: ${J({ groups: map.groups, problems: map.problems, teammate_groups: map.reconciliation_with_teammate_groups })}

Binding constraints, in short: ${J(ground.constraints ? ground.constraints.constraints : [])}

Existing drafts, as an index (the full notes are listed above): ${J(draftIndex)}

How to decide: take the top candidate of the scoreboard as the base unless you can give a concrete reason not to, and say which you took. Graft in every idea the judges marked as worth keeping that fits without widening the build. Repair every fatal flaw and required change the judges raised, or say why it stands. Where two candidates differ on something only the team can settle, do not settle it: put it on the decision sheet with your recommendation.

Write ${PROPOSAL_PATH} in plain English for a teammate who has not followed the drafts, in this order:
1. Status line (AGENTS.md rule 8): drafted by Claude Opus agents in the gate1-converge workflow on 13 December 2026, not reviewed or adopted by the team, no stakeholder has approved anything.
2. The proposal in five lines: who has the problem, why it matters, the hypothesis, how success is measured, what the pod builds.
3. Decision sheet: a table of the decisions only the team can make before the Gate 1 documents are written (which proposal, which hall or cohort, which metric target, model at run time or not, and whatever else is genuinely open). For each: the recommendation, the alternatives, and what changes in the documents if the team chooses otherwise. Include the runner-up candidate in five lines as the alternative to the whole proposal.
4. The problems: the three or four groups with their P-nn, then one table with all fifteen problems: group, what the sample data shows (SD ids), whether this proposal addresses it (core, partial, no), through which mechanism, or why not and what the business statement says about it.
5. Who has the problem and why it matters, with sources.
6. Hypothesis, success metric with its baseline and how it was computed, guardrails, kill criteria.
7. What the pod builds: the demo journey step by step with the file, columns and rows each step reads; what is out of scope.
8. Architecture: one Mermaid diagram and a short component table; stack; what happens with the model off.
9. AI in the product, with failure scenarios, guards and tests. Then, as a separate section, how the pod uses AI to deliver it, stage by stage, with the human checks and the evidence already in the repo.
10. Build plan for Tuesday 15 and Wednesday 16 December, and what happens when a requirement changes mid-build.
11. Constraints and how each is respected. Risks.
12. What happens to each existing draft: one table with a row for every draft file or package under proposals/ and monday-14-docs/ (the index names them): superseded, partly reused (which parts, with paths), or kept as is.
13. What is still unknown, with OQ ids.
14. Appendix "Candidates not chosen": every candidate that is not the base, under its key and name, in enough detail that the Gate 1 documents could be written from it if the team prefers it: its user and problem, hypothesis, metric and baseline, demo journey steps with the data each reads, architecture in three lines, what it addresses of P-01 to P-15, and what each judging lens held against it. The notes in ${WORK}/ are not committed, so this appendix is the only lasting record of the other candidates: do not shorten them to a slogan.

Rules: cite every statement about NPE (finding ID with its limit, SD id, P-nn, brief § or company §). Keep evidence and proposal apart: do not restate findings at length, link them. Estimates of cost or effort are the team's and say so. Use relative links that resolve from proposals/, and never link into ${WORK}/.

Then add one row for the new file to the table in proposals/README.md, described as an unreviewed AI draft. Do NOT write a decision into proposals/README.md: only the team decides. Run python process/check.py and fix what it reports in your two files.`, SYNTH_SCHEMA)

if (!synth) throw new Error('The synthesis agent returned nothing; no proposal file was confirmed. Resume the workflow to retry this stage.')

// ---------------------------------------------------------------------------------------------
// Phase 6: Verify. Three different lenses on the written file, then one fixer.
// ---------------------------------------------------------------------------------------------

const VERIFIERS = [
  {
    key: 'data-fit',
    brief: `Check the proposal against the sample data. Recompute every figure it quotes from sample_data/ with your own code (do not trust process/sample_data_profile.py, knowledge/numbers.md or the notes in ${WORK}/; compare with them afterwards). For every step of the demo journey, open the rows it names and check they exist and say what the step needs. List everything the journey or the metric needs that is not in the six files. A sample share written as an NPE count, a figure with no denominator, and an alias assumption left unstated are each a finding.`,
  },
  {
    key: 'evidence-and-rules',
    brief: `Check the proposal against the knowledge base and AGENTS.md. For every finding ID it cites, open the row in knowledge/findings.csv: does the row carry the sentence, and is the limit that changes its meaning repeated? Check each leaned-on claim's grade in knowledge/problems.md: Withdrawn, Conflicting and Not accepted claims cannot carry a proposal. Look for anything presented as approved or validated, any retired ID (C1-C17, Q-nn, C-nn) or E-/S-/A- number, any hint of the HAL-43 confidence, any measure that tracks or ranks an individual, any change to rostering without Works Council consultation, any link into ${WORK}/. Run python process/check.py. Run git status --short and report any changed file other than these, which this pipeline may write: process/sample_data_profile.py, knowledge/numbers.md, knowledge/open-questions.md, sources/README.md, process/deliverables.md, AGENTS.md, ${PROPOSAL_PATH}, proposals/README.md.`,
  },
  {
    key: 'coverage-and-feasibility',
    brief: `Attack the proposal as a juror and as the engineer who must build it. Is each "core" or "partial" in the fifteen-problem table backed by a mechanism, or is it a mention? Is any problem missing from the table? Is the hypothesis falsifiable and the metric computable as defined? Can four people build the journey by Wednesday evening? Is each AI failure scenario testable, and is there a test named for it? Does the section on how the pod uses AI describe the pod's process (not the product), with human checks? Would any of the three "cannot win" rules bite? Is the decision sheet complete, or has the draft quietly settled something only the team can decide? Does the appendix keep each other candidate in enough detail to be written up?`,
  },
]

const reviews = ok(await parallel(VERIFIERS.map(v => () =>
  ask(`verify:${v.key}`, 'Verify', `Try to break ${PROPOSAL_PATH}. ${v.brief}

Report only problems you have checked yourself, each with where it is, what the text claims, what is wrong, your evidence, and the smallest fix. Severity: "blocker" if a Gate 1 document built on it would be wrong, unbuildable or in breach of a rule; "major" if a juror or a stakeholder would mark it down; "minor" otherwise. If something is right, do not mention it.`, FINDINGS_SCHEMA)
    .then(r => r && { lens: v.key, ...r }))))
if (reviews.length < VERIFIERS.length) log(`Verify: ${VERIFIERS.length - reviews.length} of ${VERIFIERS.length} lenses returned nothing; that part of the proposal is UNVERIFIED.`)

const findings = reviews.flatMap(r => (r.findings || []).map(f => ({ lens: r.lens, ...f })))
const count = sev => findings.filter(f => f.severity === sev).length
log(`Verify: ${count('blocker')} blocker(s), ${count('major')} major, ${count('minor')} minor finding(s) on the proposal.`)

let fix = null
if (findings.length) {
  fix = await ask('verify:fix', 'Verify', `You are the only writer of ${PROPOSAL_PATH} in this step (you may also correct a figure in knowledge/numbers.md and process/sample_data_profile.py if a finding proves it wrong). Three reviewers attacked the proposal and report:

${J(findings)}

For each finding, check it yourself first: reviewers can be wrong. Apply every blocker and major finding that holds, and every minor one that is cheap. Where a finding shows the design itself cannot stand (a journey step with no data, a metric that cannot be computed), change the design in the smallest way that makes it true and add the change to the decision sheet so the team sees it; do not paper over it with wording. Do not settle anything that belongs on the decision sheet. Run python process/check.py at the end. Return what you applied, what you did not and why, and the risks that remain.`, FIX_SCHEMA)
  if (!fix) log('Verify: the fixer returned nothing; the findings above are NOT applied.')
}

return {
  proposal: PROPOSAL_PATH,
  proposal_name: synth.name,
  summary: synth.summary,
  base_design: synth.base_design,
  grafted: synth.grafted,
  problem_groups: synth.problem_groups,
  decision_sheet: synth.decision_sheet,
  candidates: designs.map(d => ({ key: d.key, angle: d.angle, name: d.name, one_sentence: d.one_sentence, full_note: d.full_note })),
  scoreboard,
  judges_reasoning: judgements.map(j => ({ lens: j.lens, ranking: j.ranking, reasoning: j.reasoning })),
  sample_data_figures: ground.written ? ground.written.figure_ids : null,
  sample_data_figures_rederived: ground.dataCheck ? ground.dataCheck.verdicts : null,
  problems_no_draft_reaches: map.problems_no_draft_reaches,
  stale_notes_found: ground.constraints ? ground.constraints.stale_notes : null,
  verification: {
    findings_by_severity: { blocker: count('blocker'), major: count('major'), minor: count('minor') },
    applied: fix ? fix.applied : [],
    not_applied: fix ? fix.not_applied : findings.map(f => ({ finding: f.problem, why: 'no fixer result' })),
    residual_risks: fix ? fix.residual_risks : [],
    check_py: fix ? fix.check_py_result : synth.check_py_result,
  },
  files_written: [
    'process/sample_data_profile.py', 'knowledge/numbers.md', 'knowledge/open-questions.md',
    'sources/README.md', 'process/deliverables.md', 'AGENTS.md', PROPOSAL_PATH, 'proposals/README.md',
  ],
  working_notes: `${WORK}/ (not committed)`,
  next: 'Team reads the decision sheet in the proposal, records its decision and date in proposals/README.md (AGENTS.md rule 7), then run the gate1-write workflow.',
}
