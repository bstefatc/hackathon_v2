export const meta = {
  name: 'gate1-hub',
  description: 'Turn the narrow Gate 1 proposal into a hub: each of the 15 problems gets a typed answer, three competing demo slices are judged, and one hub proposal is written and attacked. Opus agents. Writes proposals/ and knowledge/numbers.md only; no commit, no push.',
  whenToUse: 'Run after gate1-converge, when the team wants every problem answered. Needs the notes that run left in .gate1-work/. Afterwards run gate1-write with { proposal: "proposals/gate-1-hub-proposal.md" }.',
  phases: [
    { title: 'Tracks', detail: 'one designer per problem group: a typed answer for each of the 15 problems', model: 'opus' },
    { title: 'Slices', detail: 'three competing demo slices: Conflict Desk, skill handover, returner start', model: 'opus' },
    { title: 'Judge', detail: 'three lenses score the slices, one auditor tests the 15 rows for inflated coverage, new figures get IDs', model: 'opus' },
    { title: 'Synthesize', detail: 'one writer produces proposals/gate-1-hub-proposal.md', model: 'opus' },
    { title: 'Verify', detail: 'four adversarial lenses, then one fixer', model: 'opus' },
    { title: 'Gate', detail: 'final read: one slice, one hypothesis, one metric; checker, guard, length', model: 'opus' },
  ],
}

// ---------------------------------------------------------------------------------------------
// Settings
// ---------------------------------------------------------------------------------------------

const MODEL = 'opus'
const HUB = 'proposals/gate-1-hub-proposal.md'
const NARROW = 'proposals/gate-1-converged-proposal.md'
const WORK = '.gate1-work'

// ---------------------------------------------------------------------------------------------
// Text every agent gets
// ---------------------------------------------------------------------------------------------

const PRE = `You are one agent in a pipeline that helps the Candy Cane Crew (four engineers) finish Gate 1 of the AI Hackathon vol 2, Challenge F "Elf onboarding and knowledge" at North Pole Enterprises (NPE). The repo root is your working directory. AGENTS.md is already in your context; its nine rules apply to everything you write.

WHAT GATE 1 IS (organisers' slides, the PDF in the repo root, pages 7, 8 and 11):
- Due Monday 14 December 2026, 18:00 Kyiv. A pod that misses it is disqualified.
- Business statement: who has the problem, why it matters, the hypothesis, how success will be measured.
- Technical solution overview: what the pod will build, the architecture, how the pod will use AI to deliver it.
- Tue 15 and Wed 16 December: build and test an end-to-end working slice, with mentor feedback and a mid-build change of requirements ("the Christmas Curveball"). Thu 17 December: release candidate, evidence pack, 5-minute demo, 3 minutes of questions.
- Judging, 25% each: business outcome; working solution (a live end-to-end scenario); engineering quality; AI-first execution (AI across the whole lifecycle).
- A project cannot win if its main user journey does not work, if it creates an obvious security, privacy or responsible-AI risk, or if the team cannot explain or test its important AI failure scenarios.
- The sponsor: "I'm not asking you for an app. I'm asking you to understand one of our problems better than we do, and to show me something that actually helps." The slides add: "AI is not the deliverable. It is how the team becomes more capable."

WHERE THE TEAM IS (13 December 2026, evening):
- Earlier today a pipeline of AI agents profiled the organisers' sample data, digested every earlier draft, designed four candidates, judged them and wrote ${NARROW}, called Conflict Desk. It is narrow on purpose: it gives a partial answer to 3 of the 15 problems in knowledge/problems.md and says "No" to the other 12. Three AI judging lenses scored it 6 of 10 on business outcome and about 8 on the other three criteria. The one broad candidate scored highest on business outcome and last overall: too much to build in two days, and it showed staff data in groups of exactly five.
- A teammate then asked for the opposite trade: a hub in which every one of the 15 problems has an answer, with one working slice shown in the demo. That is the job of this pipeline. The team has reviewed and adopted nothing. No stakeholder has approved anything.

THE FOUR TYPES. In the hub every problem gets exactly one type, and the hub is honest only if the types are:
- built: the 17 December demo has a step that reads delivered rows of sample_data/ and produces an output for this problem. Nothing else is "built".
- designed: a mechanism for a later phase. The row names the gate (who has to decide or be consulted first, the condition they stated, its finding ID), the first step after the gate, and the data it would need.
- agreement: no software. An agreement the pod proposes to NPE. The row names who decides (a person or role that exists in the knowledge base), what the pod hands them (a named artefact, such as a one-page evidence sheet or a list of questions), and when in NPE's calendar it would be decided.
- not addressed: with the reason.
THE INFLATION TEST. A mechanism is real only if it can work without an unnamed person, an unconfirmed contact route, or a Works Council or management decision taken for granted. If it needs one of those, its type is "designed" or "agreement" and the row says who and what; it is never "built" and never "solved". The hub may say it gives every problem a typed answer and count the types. It may never say that it solves, resolves or covers all fifteen.

THE SAMPLE DATA (brief section 6). Six CSV files in sample_data/, synthetic and anonymised, delivered by the organisers on 13 December; the demo must run on them:
- elfhr_seasonal_extract.csv, 3,000 rows: elf_key, department, hall_or_team, role, seasons_worked, previous_hall_or_team, contract_start, contract_end, left_early, onboarding_completed, course_attended, preferred_language
- exit_survey.csv, 2,500 rows: response_id, department, seasons_worked, prepared_score, what_helped, what_was_missing
- workplace_incident_log.csv, 190 rows: incident_id, date, hall, equipment, seasons_worked, weeks_since_start, severity, description
- hollow_page_index.csv, 9,000 rows: page_id, title, space, author, owner, created, last_edited, views_last_season
- hollow_page_texts.csv, 203 rows: page_id, title, text
- onboarding_course_slides.csv, 112 rows: day, slide_no, section, title, slide_text, speaker_notes, last_revised
No file has a station, a skill, a card, a roster or a sign-off field. Figures already computed from these files are published in knowledge/numbers.md under "Figures from the organisers' sample data" as SD-01 to SD-52, each with numerator, denominator, columns and alias tier; python -I process/sample_data_profile.py prints every one. Use those rows before computing anything new. A figure is a share of a synthetic sample: never an NPE count, and never a check of what a stakeholder said.

WHAT IS ALREADY ON DISK. Read what your task points to; do not redo it:
- ${WORK}/data-workforce.txt, data-incidents-and-course.txt, data-hollow.txt, data-crosslinks.txt: the sample data read column by column and across files.
- ${WORK}/constraints.txt: the binding constraints, each with its source.
- ${WORK}/extract-*.txt: what every earlier draft proposes. extract-hub-and-earlier-ideas.txt covers proposals/station-coverage-hub.md and proposals/earlier-options.md; extract-budget-bands-and-stakeholders.txt covers proposals/budget-tiers.md and proposals/by-stakeholder/.
- ${WORK}/design-D1.txt to design-D4.txt: this morning's four candidates (D4 is Conflict Desk, D2 is the broad Hall Season Brief). ${WORK}/judge-verdicts.json: every lens's scores and required changes.
- ${NARROW}: Conflict Desk as written and attacked.
- proposals/station-coverage-hub.md: a teammate's own earlier hub proposal (16 issues in groups A to E). Build on it; never edit it; never use its retired C IDs.

HOW TO WORK:
- Do not invoke any skill with the Skill tool, and do not read anything under .claude/ or _bmad/.
- You are read-only unless your task names you the writer of specific files. Never commit, push, stash, switch branch or delete a file. Never post in the stakeholder chat. No network access is needed.
- Working notes go to ${WORK}/ as plain .txt files. When your task gives you a note path, write your FULL result there with the Write tool, under the headings your task lists, and return only the short summary your output asks for. Later agents read your note. Never write a .md file there.
- Do not open the big CSVs with a file-reading tool. For a new count, pipe a throwaway script to Python on standard input: PYTHONIOENCODING=utf-8 python -I - sample_data <<'EOF' ... EOF. Standard library only. Never write a script file unless your task names one.
- Cite NPE facts by the knowledge base's own IDs: findings such as HAL-03 with the limit from the row's "Scope or limitation" cell, P-nn, OQ-nn, SD-nn, "brief §7", "company §6". Open the row before you lean on it. Never cite the E-, S- or A- numbers of monday-14-docs or the retired C1-C17, Q-nn or C-nn IDs.
- Grade before you lean (AGENTS.md rule 4): a claim graded Withdrawn, Conflicting or Not accepted in knowledge/problems.md cannot carry a mechanism.
- Nothing is approved by any stakeholder; they stated conditions. HAL-43 records a confidence: never repeat, summarise or hint at what Halvard Pine said about himself. Work on veterans, retirement and successors is where that drift is likeliest: use only hall-level facts he stated openly, and name no individual as the person whose knowledge is at risk.
- No tracking, ranking or assessment of an individual elf (company §6, brief §7, EIR-02). ElfHR, survey and incident data need Elf People and the Works Council (brief §8). Write any change to rostering, placement, the course or measurement as a condition that has not been met, never as a fact.
- Keep "AI inside the product at run time" apart from "how the four-person pod uses AI to deliver".
- Say "unknown" or "not in the data" rather than guess. Be concrete: file paths, column names, row ids, counts. Write plain, short sentences.
- Your final structured output is the return value of a function call, read by a script and by other agents. Put the content in it; do not address a person.`

// The grouping a teammate brought on 13 December. It came from an outside AI model that saw neither
// the knowledge base nor the sample data, so every idea in it is a hypothesis to test.
const SUGGESTION_INTRO = 'A teammate brought the grouping below on 13 December 2026. It was written (in Ukrainian; this is a translation) by an outside AI model that had the problem list but saw neither the constraints the stakeholders stated nor the sample data. Treat each idea in it as a hypothesis: keep it, change it or drop it, and name the row that decides.'

const SUGGESTED_SLICE = 'For the hackathon it suggested: take one station and one scarce skill; the veteran shows, the returner practises with a checked card, the foreman confirms that the returner can work alone. Then the demo shows not just a knowledge base but who was handed which skill.'

const GROUPS = [
  {
    key: 'start',
    name: 'Season start and the first shift',
    ps: ['P-01', 'P-02', 'P-03', 'P-04'],
    suggestion: 'Halls submit their requests late, the course is almost the same for everyone, and past seasons\' experience is lost at placement. Suggested: collect the halls\' preliminary demand earlier; take experience and wishes into account at placement; different start plans for a newcomer, a returner and a late joiner; before the first shift both sides know who meets whom and what they start with.',
    tests: 'Placement and rostering changes need Works Council consultation (EIR-04, EIR-09, brief §7). The assignment rule does not use the previous hall (SAG-14, OQ-10). Only Elf People can change the course (SAG-18) and classroom days need the Council (SAG-26, EIR-13). Halls send headcount in September once the FORGE plan is firm (BRA-09, SAG-20), and the budget and recruitment calendar is fixed earlier (SAG-12). There must be an answer for late starters (SAG-35). A standing tool over the ElfHR extract is a new use the Council sees first (EIR-36, SAG-44). Sample: SD-04 to SD-12, SD-16, SD-19 to SD-21, SD-32 to SD-34.',
    data: 'data-workforce.txt and data-incidents-and-course.txt',
  },
  {
    key: 'station',
    name: 'Help at the station',
    ps: ['P-05', 'P-06', 'P-08'],
    suggestion: 'If an instruction is hard to find, out of date or in a language the elf does not read, they go to the veteran again. Suggested: short cards right at the station with illustrations, a checked translation, a person responsible for keeping them current, and a clear "stop here and call the foreman".',
    tests: 'Conflict Desk already designs this group for three bench questions; start from it and say what the hub adds. A wrong card is worse than none (HAL-36, MIR-19, BRA-22) and blocking a correction backfires (HAL-57). Whether a card can carry a revision is graded Conflicting (HAL-15, HAL-23, HAL-37, HAL-47). Nobody could name an owner of the cards (BRA-20, HAL-34, MRS-02). No reader who knows both the language and the station has been named for a translation (SAG-36, EIR-03, OQ-33). Deciding that a board is a reject is never for a card (HAL-16). Sample: SD-14, SD-35 to SD-50.',
    data: 'data-hollow.txt',
  },
  {
    key: 'handover',
    name: 'Mentoring and handing skills on',
    ps: ['P-07', 'P-12', 'P-15'],
    suggestion: 'Teaching takes veterans\' time but is not planned; a critical operation or system is sometimes known by only a few. Suggested: for a scarce skill choose a "veteran + successor" pair and build the time into the shift; the handover criterion is that the successor performs the task under supervision, not that they read an instruction; for IT the same principle, but separate from seasonal onboarding.',
    tests: 'Veterans\' hours from October to December are refused, and January to August is possible (BRA-24, BRA-35). Putting even 20 minutes on a roster is a scheduling change that needs prior consultation, with refusal carrying no penalty (EIR-37). Successors and transfer time are management decisions (EIR-15). The veteran will not sit in a room writing and "the sound" of a station is not for paper (HAL-41, HAL-42). A record that someone performed a task under supervision is an assessment of an individual unless designed otherwise (company §6, EIR-02, EIR-31, EIR-33). LISTA sits inside the season freeze (PIP-21, company §6). This group is where the HAL-43 confidence is most at risk. Sample: SD-27 to SD-30, SD-41, SD-51, SD-52.',
    data: 'data-incidents-and-course.txt and data-crosslinks.txt',
  },
  {
    key: 'owners',
    name: 'Who owns what',
    ps: ['P-13', 'P-14'],
    suggestion: 'It is unclear who runs onboarding outside the halls, and who in Electronics records rejects in FORGE and teaches that. Suggested: for each such process name the person responsible and the one who shows the work to the newcomer. This is a matter of agreement, not new software.',
    tests: 'The suggestion itself says agreement, not software: design what the pod hands the decider. Nobody interviewed could say who enters a reject or where (HAL-16, BRA-07; P-14 is graded Unknown twice). Mrs. Claus will not take card ownership this season and said what she would want to see first (MRS-02, a group round). FORGE is frozen (company §6). The 37.5% of the ElfHR sample outside the halls (SD-03) and the open questions on who owns that onboarding (OQ-45, OQ-48). The three reject routes in the Hollow (SD-42). Check whether P-14 belongs here or with the station group, and say so.',
    data: 'data-hollow.txt and data-workforce.txt',
  },
  {
    key: 'measure',
    name: 'Knowing whether it got better',
    ps: ['P-09', 'P-10', 'P-11'],
    suggestion: 'Course attendance does not show readiness; those who left early are barely heard. Suggested: collect short feedback right after the first shift, review incidents and near misses without consequences, and measure time to independent work by one criterion.',
    tests: 'An earlier draft\'s anonymous check-in was not accepted as a headline (EIR-35) and reader or usage analytics are out (EIR-17, EIR-18). Timing an individual is rejected (EIR-02); the sponsor asked for honesty about what can be shown (SAN-10) and said one hall is not enough to call it done (SAN-16). Fewer questions does not prove independence (HAL-12). The survey reaches finishers only (SAG-04) and the off-season contact route is unconfirmed (SAG-26, SAG-34). An incident count can turn into a hall target (EIR-19, BRA-17). Nobody measures today (brief §9). Sample: SD-09, SD-10, SD-16 to SD-18, SD-22 to SD-31.',
    data: 'data-incidents-and-course.txt and data-workforce.txt',
  },
]

// ---------------------------------------------------------------------------------------------
// Schemas
// ---------------------------------------------------------------------------------------------

const S = { type: 'string' }
const N = { type: 'number' }
const SA = { type: 'array', items: { type: 'string' } }
const obj = (properties, required) => ({ type: 'object', properties, required })
const arr = (properties, required) => ({ type: 'array', items: obj(properties, required) })
const TYPE = { type: 'string', enum: ['built', 'designed', 'agreement', 'not addressed'] }
const FIGURES_NEEDED = arr({ figure: S, definition: S }, ['figure', 'definition'])

const TRACK_SCHEMA = obj({
  note_path: S,
  group: S,
  rows: arr({
    p: S,
    type: TYPE,
    mechanism: { type: 'string', description: 'one or two sentences' },
    decider_or_gate: { type: 'string', description: 'who decides or must be consulted, and the condition they stated, with finding IDs' },
    pod_hands_over: { type: 'string', description: 'the artefact the pod gives that person, or "nothing" for a built row' },
    measure: { type: 'string', description: 'hall or station level, never an individual; baseline with SD ids or "no baseline"' },
    sample_figures: SA,
    suggestion_verdict: { type: 'string', enum: ['kept', 'changed', 'dropped'] },
    suggestion_reason: S,
  }, ['p', 'type', 'mechanism', 'decider_or_gate', 'pod_hands_over', 'measure', 'sample_figures', 'suggestion_verdict', 'suggestion_reason']),
  demo_addons: arr({ what: S, problems: SA, files_and_columns: S, personal_data: S, hours: N }, ['what', 'problems', 'files_and_columns', 'personal_data', 'hours']),
  links_to_other_groups: SA,
  regrouping_advice: SA,
  risks: SA,
  new_figures_needed: FIGURES_NEEDED,
}, ['note_path', 'group', 'rows', 'demo_addons', 'risks', 'new_figures_needed'])

const SLICE_SCHEMA = obj({
  note_path: S,
  key: S,
  name: S,
  one_sentence: S,
  workable: { type: 'string', enum: ['yes', 'only in a reduced form', 'no'] },
  user: S,
  hypothesis: S,
  metric_and_baseline: S,
  journey_steps: N,
  files_the_app_opens: SA,
  invented_inputs: SA,
  smallest_group_shown: S,
  problems_built: SA,
  problems_touched_only: SA,
  ai_in_product: S,
  failure_tests: N,
  build_hours: N,
  curveball_margin_hours: N,
  biggest_risks: SA,
  new_figures_needed: FIGURES_NEEDED,
}, ['note_path', 'key', 'name', 'one_sentence', 'workable', 'user', 'hypothesis', 'metric_and_baseline', 'journey_steps', 'files_the_app_opens', 'invented_inputs', 'smallest_group_shown', 'problems_built', 'ai_in_product', 'build_hours', 'curveball_margin_hours', 'biggest_risks', 'new_figures_needed'])

const JUDGE_SCHEMA = obj({
  lens: S,
  verdicts: arr({
    slice: S,
    business_outcome: N, working_solution: N, engineering_quality: N, ai_first_execution: N,
    fatal_flaws: SA,
    strongest_ideas: SA,
    required_changes: SA,
  }, ['slice', 'business_outcome', 'working_solution', 'engineering_quality', 'ai_first_execution', 'fatal_flaws', 'strongest_ideas', 'required_changes']),
  ranking: SA,
  reasoning: { type: 'string', description: 'at most 300 words' },
  recommended_merge: { type: 'string', description: 'which slice to build, and what to take from the others, in at most 120 words' },
}, ['lens', 'verdicts', 'ranking', 'reasoning', 'recommended_merge'])

const AUDIT_SCHEMA = obj({
  rows: arr({
    p: S,
    claimed_type: TYPE,
    verdict: { type: 'string', enum: ['holds', 'inflated', 'understated', 'mechanism missing'] },
    corrected_type: TYPE,
    why: S,
    corrected_mechanism: { type: 'string', description: 'only when the mechanism itself must change; otherwise empty' },
  }, ['p', 'claimed_type', 'verdict', 'corrected_type', 'why']),
  grouping: arr({ group: S, problems: SA, one_line: S }, ['group', 'problems', 'one_line']),
  grouping_against_teammates_a_to_e: S,
  conflicts_between_tracks: SA,
  addons_worth_building: arr({ what: S, problems: SA, hours: N, why: S }, ['what', 'problems', 'hours', 'why']),
  shared_object: { type: 'string', description: 'the one thing all five groups hang on, in two sentences, or "none found"' },
}, ['rows', 'grouping', 'conflicts_between_tracks', 'addons_worth_building', 'shared_object'])

const FIG_ROWS_SCHEMA = obj({
  rows: arr({ id: S, figure: S, value: S, definition: S, asked_for_as: S }, ['id', 'figure', 'value', 'definition']),
  already_published: arr({ asked_for_as: S, existing_id: S }, ['asked_for_as', 'existing_id']),
  not_published: SA,
  old_output_unchanged: { type: 'boolean' },
  check_py: S,
}, ['rows', 'already_published', 'not_published', 'old_output_unchanged', 'check_py'])

const REDERIVE_SCHEMA = obj({
  results: arr({
    id: S, claimed: S, found: S,
    verdict: { type: 'string', enum: ['match', 'mismatch', 'definition ambiguous', 'could not derive'] },
    note: S,
  }, ['id', 'claimed', 'found', 'verdict']),
}, ['results'])

const SYNTH_SCHEMA = obj({
  hub_name: S,
  slice_built: S,
  summary: { type: 'string', description: 'at most 200 words' },
  rows: arr({ p: S, group: S, type: TYPE, one_line: S }, ['p', 'group', 'type', 'one_line']),
  hypothesis: S,
  metric: S,
  decision_sheet: arr({ decision: S, recommendation: S, alternatives: SA }, ['decision', 'recommendation', 'alternatives']),
  grafted: SA,
  word_count_main: N,
  files_written: SA,
  check_py: S,
  doubts: SA,
}, ['hub_name', 'slice_built', 'summary', 'rows', 'hypothesis', 'metric', 'decision_sheet', 'word_count_main', 'files_written', 'check_py'])

const FINDINGS_SCHEMA = obj({
  lens: S,
  findings: arr({
    severity: { type: 'string', enum: ['blocker', 'major', 'minor'] },
    where: S, what: S, evidence: S, fix: S,
  }, ['severity', 'where', 'what', 'fix']),
  what_holds: SA,
}, ['lens', 'findings'])

const FIX_SCHEMA = obj({
  applied: arr({ finding: S, change: S }, ['finding', 'change']),
  not_applied: arr({ finding: S, why: S }, ['finding', 'why']),
  type_counts: obj({ built: N, designed: N, agreement: N, not_addressed: N }, ['built', 'designed', 'agreement', 'not_addressed']),
  residual_risks: SA,
  word_count_main: N,
  check_py: S,
  guard: S,
}, ['applied', 'not_applied', 'type_counts', 'residual_risks', 'check_py', 'guard'])

const GATE_SCHEMA = obj({
  ready: { type: 'boolean' },
  one_slice_one_hypothesis_one_metric: { type: 'boolean' },
  type_counts: obj({ built: N, designed: N, agreement: N, not_addressed: N }, ['built', 'designed', 'agreement', 'not_addressed']),
  word_count_main: N,
  check_py: S,
  guard: S,
  blockers: arr({ where: S, what: S, fix: S }, ['where', 'what', 'fix']),
  smaller_issues: SA,
  team_must_decide: SA,
}, ['ready', 'one_slice_one_hypothesis_one_metric', 'type_counts', 'word_count_main', 'check_py', 'guard', 'blockers', 'team_must_decide'])

// ---------------------------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------------------------

const ask = (label, phaseTitle, prompt, schema) => {
  const full = PRE + '\n\n=== YOUR TASK ===\n' + prompt
  if (full.length > 300000) log(`${label}: the prompt is ${Math.round(full.length / 1000)}k characters; the agent has little room left to read files.`)
  return agent(full, { label, phase: phaseTitle, model: MODEL, schema })
}
const J = value => JSON.stringify(value)
const ok = list => (Array.isArray(list) ? list : [])
const mean = values => (values.length ? values.reduce((a, b) => a + b, 0) / values.length : 0)
const round2 = x => Math.round(x * 100) / 100

// ---------------------------------------------------------------------------------------------
// Phase 1 and 2, together: five track designers and three slice designers. Neither needs the other.
// ---------------------------------------------------------------------------------------------

const trackPrompt = g => `You design one group of the hub: "${g.name}", problems ${g.ps.join(', ')}.

${SUGGESTION_INTRO}
For this group it said: ${g.suggestion}

Rows the earlier pipeline found binding for this group. They are tests, not bans, and not the full list: open each one, check what it says and its limit, and look for others. ${g.tests}

Read: the sections of knowledge/problems.md for ${g.ps.join(', ')} in full, including "How strong the evidence is", "Disputed, withdrawn or unknown" and "What any fix would have to respect"; the matching parts of knowledge/constraints.md; the finding rows those cite, in knowledge/findings.csv; ${WORK}/constraints.txt; ${WORK}/${g.data.replace(' and ', ` and ${WORK}/`)}; ${WORK}/extract-hub-and-earlier-ideas.txt and ${WORK}/extract-budget-bands-and-stakeholders.txt for what earlier drafts proposed for these problems and what stakeholders then said; proposals/station-coverage-hub.md; the SD rows of knowledge/numbers.md that bear on these problems.

For each problem, work out:
1. What may be leaned on: the claims and their strength grades. Say which claims cannot carry a mechanism.
2. What the sample shows, by SD id. If the mechanism leans on a figure that has no SD row, list it under new_figures_needed with a definition someone can recount from (numerator, denominator, file, columns, alias tier). Check numbers.md first.
3. The best mechanism you can defend, and its type under THE FOUR TYPES and THE INFLATION TEST. Prefer the smallest thing that would actually change what happens to an elf or a veteran. For each idea in the suggestion: kept, changed or dropped, and the row that decides.
4. Who decides or must be consulted, with the condition they stated, its ID and its limit; and, for an agreement, exactly what the pod hands that person: name the artefact and what is on it.
5. The measure: at hall or station level, never of an individual. Give the baseline from SD rows, or say there is none and who could produce one under which conditions.
6. How it fails, and the rule for stopping.
Then, for the group as a whole:
7. Demo add-ons: anything the pod could show for this group on 17 December in half a build slot or less (at most 8 person-hours), on delivered rows. Give files and columns, what personal data it touches and the smallest group it would show, and the hours. An add-on that needs the app to open the ElfHR, survey or incident file must say why that is safe, or be dropped. None is a fine answer.
8. How this group connects to the other four: what it needs from them and what it gives them. The teammate's hub put it this way: every station has current knowledge, enough people who can run it, and the right elves arriving at it. Say whether that still holds for this group.
9. Whether any of these problems belongs in a different group, and why.

Write your full result to ${WORK}/hub-track-${g.key}.txt with these headings: GROUP; one section per problem (EVIDENCE, SAMPLE, MECHANISM AND TYPE, SUGGESTION VERDICT, WHO DECIDES, WHAT THE POD HANDS OVER, MEASURE, FAILURE AND STOP RULE); DEMO ADD-ONS; LINKS; REGROUPING; RISKS; NEW FIGURES. Return the summary.`

const SLICE_RULES = `A SLICE is the one thing the pod builds on 15 and 16 December and shows working on 17 December: one user, one journey, one hypothesis, one metric. The hub is the frame around it, and the whole hub is judged on whether this journey works on stage. Rules for a slice:
- The journey runs end to end on delivered rows of sample_data/. Name the file, the columns and the row ids at each step. Anything not in the data (an answer a person types, a station list, a card spot) is an invented input: list every one, keep them few, and label each as invented on screen and on paper.
- It works with any AI model switched off. If a model is used at run time, say what it does that a rule cannot, how it can fail, and the test for each failure.
- Say exactly which files the app opens, at what grain anything is shown, and the smallest group ever shown. This morning's broad design drew a fatal-flaw vote for cells of exactly 5 and for its size.
- Four people, two days. Give hours per part, a total, and the cut order. Keep at least 8 person-hours free on Wednesday for the organisers' change of requirements.
- One hypothesis in the form: "We believe that <change> for <who> will <outcome>. We will know when <measure> moves from <baseline> to <target> by <when>." The baseline comes from SD rows or is stated as missing. One metric a juror can recompute on stage.
- Say which of the fifteen problems the slice makes "built" under THE INFLATION TEST, and which it only touches.
- If the honest answer is that the slice cannot work, or only in a reduced form, say so first and give the strongest reduced form. A designer who reports that is doing the job.
Write your full design to the note path with these headings: NAME AND ONE SENTENCE; WORKABLE; USER AND PROBLEM (with sample figures by SD id); HYPOTHESIS; METRIC, BASELINE, GUARDRAILS, KILL CRITERIA; JOURNEY (a table: step, actor, file and columns and rows read, rule or model or person, invented input); FILES THE APP OPENS AND SMALLEST GROUP SHOWN; ARCHITECTURE (components and stack, in a few lines); AI IN THE PRODUCT AND FAILURE TESTS; HOW THE POD USES AI TO DELIVER; BUILD PLAN WITH HOURS AND CUT ORDER; PROBLEMS BUILT AND TOUCHED; CONDITIONS STAKEHOLDERS STATED (with IDs and limits); RISKS; NEW FIGURES. Return the summary.`

const SLICES = [
  {
    key: 'S1',
    angle: 'conflict-desk',
    prompt: `You describe Conflict Desk as the hub's slice. Do NOT redesign it: it was designed, judged and attacked this morning.

Read ${NARROW} (sections 1 to 11 and the D4 block at the top of its appendix), ${WORK}/design-D4.txt and ${WORK}/judge-verdicts.json.

Then:
1. Restate it in the common form the rules below ask for, lifting its journey, hypothesis, metric, architecture and failure tests as they stand. Keep its SD ids.
2. Say what has to change for it to sit inside a hub: its name and framing, which typed rows it makes "built", and whether its first-morning sheet (its decision TD-7) should be built, at what cost in hours and margin.
3. State its weaknesses as the journey the whole hub would be judged on, without softening: business outcome scored 6 of 10 under every lens; its main path, battery trays, is the least-named survey phrase (SD-43); the phrases are no more common in the hall departments than outside (SD-44, SD-45); the confirmed answer in the demo is invented; its committed metric counts outputs.
4. Propose at most three small additions that would raise the business outcome without adding a personal-data file to the app and without more than 8 person-hours each. For each: what a juror would see, which problem it moves, hours. If none is worth it, say so.

${SLICE_RULES}`,
  },
  {
    key: 'S2',
    angle: 'skill-handover',
    prompt: `You design the slice the outside model suggested, and you test whether it can be built honestly.

${SUGGESTION_INTRO}
${SUGGESTED_SLICE}

Take it seriously: it shows a skill reaching a person, which a knowledge base alone does not. Then test it:
- "The foreman confirms the returner can work alone" is a record about an individual. Check it against company §6, brief §7, EIR-02, EIR-01 (two past cases the Council stopped), EIR-31 and EIR-33 (a role is often one person). If it cannot stand, design the nearest thing that can: for example a paper record that belongs to the elf and is stored nowhere, or a count per station of handovers done, with the smallest group that could ever be shown.
- Time for a veteran and a successor inside the shift: BRA-24, BRA-35, EIR-37, EIR-15, HAL-41, HAL-42.
- The data: no file has a station, a skill or a sign-off field. What exists: the incident log's equipment and trailing remarks (SD-27 to SD-30, SD-52), the ElfHR file's hall, role, seasons and previous hall (SD-04 to SD-06, SD-51), station-setup pages with no setup content (SD-41), the soldering texts and the pages that only point to a person (${WORK}/data-hollow.txt), the survey phrases about the veteran's time (SD-19, SD-20, SD-48). Work out which station and which skill the delivered rows can actually carry. Electronics soldering is one candidate; check it rather than assume it.
- The "checked card": Conflict Desk (${NARROW}) already builds person-confirmed cards with withdrawal. Reuse that mechanism rather than inventing a second one, and say what your slice adds to it.
- The HAL-43 confidence: this slice is about veterans handing on what they know. Name no individual as the person whose knowledge is at risk.

Read ${WORK}/data-incidents-and-course.txt, ${WORK}/data-crosslinks.txt, ${WORK}/data-hollow.txt, ${WORK}/constraints.txt, the sections of knowledge/problems.md for P-07, P-12 and P-05, the rows above in knowledge/findings.csv, and ${WORK}/extract-hub-and-earlier-ideas.txt for what stakeholders said about earlier transfer-session ideas.

${SLICE_RULES}`,
  },
  {
    key: 'S3',
    angle: 'returner-start',
    prompt: `You design a slice for elves arriving in a hall, starting from the largest signals in the sample.

The signals: the three most-named "what was missing" phrases in the exit survey are returners' (SD-19; "the same 3 days again - I've done it before", "being put back in my old hall", "I know the job, but not this hall"). More than half of hall returners with a recorded previous hall are now in a different hall, on a reading that needs guess aliases (SD-05, SD-06). Returners new to a hall appear in the incident log (SD-28). The course a returner sat is in the ElfHR file (SD-07, SD-08). This morning's four candidates all answered P-02 and P-03 with "none".

${SUGGESTION_INTRO}
For this group it said: ${GROUPS[0].suggestion}

Design the slice: a start plan by arrival type (first season; returner to the same hall; returner new to the hall; late joiner), so that before the first shift both sides know who meets whom and what they start with. Then test it:
- It must not need placement, the roster or the course to have changed: those need Works Council consultation and belong to Elf People (EIR-04, EIR-09, SAG-14, OQ-10, SAG-18, SAG-26, EIR-13, brief §7). Design what can be shown without them, and write the changes themselves as "designed" or "agreement" rows.
- A standing tool over the ElfHR extract is a new use the Council sees first (EIR-36, SAG-44, SAG-50), and the roster email idea was withdrawn (see P-04 in knowledge/problems.md). Decide who runs the tool and where: inside Elf People on their own extract, or not on personal data at all. Say exactly what a hall lead would see and the smallest group shown. No hall lead was interviewed (OQ-44).
- Avoid both fatal flaws of this morning's broad design (${WORK}/design-D2.txt and its verdicts in ${WORK}/judge-verdicts.json): too much to build, and cells of exactly 5.
- The content problem: the sample has almost no hall content (34 distinct Hollow texts, mostly stubs; no slide names a machine, SD-34). A start sheet whose lines are "NOT IN DATA" lost points this morning. Say where each line of a start plan would come from, and reuse Conflict Desk's person-confirmed answers (${NARROW}) where that fits.

Read ${WORK}/data-workforce.txt, ${WORK}/data-crosslinks.txt, ${WORK}/data-incidents-and-course.txt, ${WORK}/constraints.txt, ${WORK}/design-D2.txt, the sections of knowledge/problems.md for P-01 to P-04, and the rows above in knowledge/findings.csv.

${SLICE_RULES}`,
  },
]

log(`gate1-hub: 5 track designers and 3 slice designers on model ${MODEL}. Reuses the notes in ${WORK}/ and SD-01 to SD-52; no file under proposals/ is written before the Synthesize phase.`)

const [trackResults, sliceResults] = await parallel([
  () => parallel(GROUPS.map(g => () => ask(`track:${g.key}`, 'Tracks', trackPrompt(g), TRACK_SCHEMA))),
  () => parallel(SLICES.map(s => () => ask(`slice:${s.key}-${s.angle}`, 'Slices', s.prompt.replace('the note path', `${WORK}/hub-slice-${s.key}.txt`), SLICE_SCHEMA))),
])

const tracks = ok(trackResults).map((t, i) => (t ? { ...t, key: GROUPS[i].key, name: GROUPS[i].name, ps: GROUPS[i].ps } : null))
const missingTracks = GROUPS.filter((g, i) => !tracks[i]).map(g => g.name)
const liveTracks = tracks.filter(Boolean)
const slices = ok(sliceResults).map((s, i) => (s ? { ...s, key: SLICES[i].key, angle: SLICES[i].angle, note_path: `${WORK}/hub-slice-${SLICES[i].key}.txt` } : null)).filter(Boolean)

if (missingTracks.length) log(`Tracks: no result for ${missingTracks.join('; ')}. Their problems reach the writer without a designed answer and will be marked as such.`)
if (!slices.length) throw new Error('No slice designer returned a result. Nothing to judge; rerun.')
if (slices.length < SLICES.length) log(`Slices: ${slices.length} of ${SLICES.length} designers returned; judging those.`)

const allRows = liveTracks.flatMap(t => ok(t.rows).map(r => ({ ...r, group: t.name })))
const typeCount = rows => ['built', 'designed', 'agreement', 'not addressed'].map(t => `${t} ${rows.filter(r => r.type === t).length}`).join(', ')
log(`Tracks: ${allRows.length} problem row(s) as the designers typed them: ${typeCount(allRows)}.`)
log(`Slices: ${slices.map(s => `${s.key} "${s.name}" (workable: ${s.workable}; ${s.build_hours}h build, ${s.curveball_margin_hours}h margin)`).join(' | ')}`)

const trackDigest = liveTracks.map(t => ({
  group: t.name, note: `${WORK}/hub-track-${t.key}.txt`,
  rows: ok(t.rows).map(r => ({ p: r.p, type: r.type, mechanism: r.mechanism, decider_or_gate: r.decider_or_gate, pod_hands_over: r.pod_hands_over, measure: r.measure, sample_figures: r.sample_figures })),
  demo_addons: ok(t.demo_addons),
  regrouping_advice: ok(t.regrouping_advice).slice(0, 4),
}))
const sliceDigest = slices.map(s => ({
  key: s.key, angle: s.angle, name: s.name, one_sentence: s.one_sentence, workable: s.workable, note: s.note_path,
  user: s.user, hypothesis: s.hypothesis, metric_and_baseline: s.metric_and_baseline,
  files_the_app_opens: s.files_the_app_opens, invented_inputs: ok(s.invented_inputs).slice(0, 8), smallest_group_shown: s.smallest_group_shown,
  problems_built: s.problems_built, ai_in_product: s.ai_in_product, build_hours: s.build_hours, curveball_margin_hours: s.curveball_margin_hours,
  biggest_risks: ok(s.biggest_risks).slice(0, 5),
}))

// ---------------------------------------------------------------------------------------------
// Phase 3: three lenses on the slices, one auditor on the rows, and the new figures get IDs.
// ---------------------------------------------------------------------------------------------

const LENSES = [
  {
    key: 'jury',
    brief: 'You are a juror on 17 December. Score each slice as the thing the whole hub is judged on, against the four 25% criteria, and test it against the three cannot-win rules. A hub raises business outcome only if one journey still works on stage: ask what a juror sees in five minutes, whether the benefit is one a sponsor would care about, whether the metric can be recomputed on stage, and whether the AI failure scenarios are real and testable. Mark down anything that reads as a wish list.',
  },
  {
    key: 'stakeholders-and-evidence',
    brief: 'You hold the knowledge base. For each slice open the finding rows it leans on and check that each carries the claim with its limit, that no Withdrawn, Conflicting or Not accepted claim carries a mechanism, that no stakeholder condition is written as an approval, that nothing tracks or assesses an individual elf, and that personal data stays within what brief §8 and the Works Council positions allow. Say which slice a stakeholder who has read their own interview would recognise. Watch the HAL-43 confidence in anything about veterans and successors.',
  },
  {
    key: 'builder-and-data',
    brief: 'You will build it. Re-run the figures each slice leans on from sample_data/ (throwaway Python on standard input). Check that each journey step reads columns and rows that exist, count the invented inputs, and test the hours: four people, Tuesday and Wednesday, with 8 person-hours held back. Check what is installed in the Python on this machine (for example whether FastAPI loads) before accepting a stack. Name a fatal flaw only if the slice cannot be built in time or creates an obvious privacy risk.',
  },
]

const judgePrompt = lens => `You judge the three competing slices through one lens: ${lens.key}.

${lens.brief}

The slices, in summary (each full design is in its note; read all three notes in full before scoring):
${J(sliceDigest)}

The frame around the slice: the five track designers' typed rows for the 15 problems, for context only (another agent audits them):
${J(trackDigest.map(t => ({ group: t.group, rows: t.rows.map(r => ({ p: r.p, type: r.type, mechanism: r.mechanism })) })))}

Score each slice from 0 to 10 on business outcome, working solution, engineering quality and AI-first execution, as it would be on 17 December if built as designed. List fatal flaws only where one of the three cannot-win rules would apply. List the strongest ideas and the changes it would need. Rank the slices. Then say which one to build and what to take from the others: a merged slice is allowed only if it is still one journey with one hypothesis and one metric, and you must say what it costs in hours. For comparison, this morning's lenses scored Conflict Desk alone 6.0 / 7.7 / 8.0 / 8.0. Set lens to "${lens.key}".`

const auditPrompt = `You audit the hub's fifteen rows for inflated coverage. That is your only job.

Five designers each took one group of problems and typed every problem as built, designed, agreement or not addressed. Their summaries:
${J(trackDigest)}

Read all five notes in full (${liveTracks.map(t => `${WORK}/hub-track-${t.key}.txt`).join(', ')}), the overview table and each problem's section in knowledge/problems.md, and knowledge/constraints.md.${missingTracks.length ? ` No designer returned for: ${missingTracks.join('; ')}. Type those problems yourself from the knowledge base, conservatively, and mark them "mechanism missing" where you cannot.` : ''}

For each of P-01 to P-15, apply THE INFLATION TEST to the row as claimed:
- "built" holds only if a demo step on delivered rows produces an output for this problem. A demo add-on that no slice includes is not built.
- "designed" holds only if the gate is a person or body named in the knowledge base, the condition is one they stated (open the row), and a first step and the data are named.
- "agreement" holds only if the decider exists in the knowledge base and the artefact the pod hands over is concrete enough to draw.
- A row that leans on a Withdrawn, Conflicting or Not accepted claim is inflated.
- A row can also be understated: say so.
Give the corrected type and why, and a corrected mechanism only where the mechanism itself has to change.

Then:
- Settle the grouping: four or five groups holding all fifteen problems once each. Start from the five the designers used; move a problem only with a reason. Say in one paragraph how the result maps onto the teammate's groups A to E in proposals/station-coverage-hub.md, by P ids, never by its C ids.
- List conflicts between tracks: two groups claiming one mechanism, a measure in one group that another group's condition forbids, an add-on that needs a file another track says the app must never open.
- Rank the demo add-ons the designers proposed and keep at most three worth building beside the slice, with hours. None is a fine answer.
- Say whether one shared object ties the five groups together (the teammate's hub used the station: current knowledge, enough people who can run it, the right elves arriving). Two sentences, or "none found".`

const neededFigures = [...liveTracks, ...slices].flatMap(x => ok(x.new_figures_needed))

phase('Judge')
const [judgeResults, audit, figures] = await parallel([
  () => parallel(LENSES.map(l => () => ask(`judge:${l.key}`, 'Judge', judgePrompt(l), JUDGE_SCHEMA))),
  () => ask('audit:coverage', 'Judge', auditPrompt, AUDIT_SCHEMA),
  () => (neededFigures.length
    ? ask('figures:publish', 'Judge', `The hub's designers lean on figures from sample_data/ that may have no SD row yet. You are the only writer of knowledge/numbers.md and process/sample_data_profile.py in this step, and you may change the one sentence in knowledge/open-questions.md that names the range of SD ids.

The figures asked for (several designers may ask for the same one in different words):
${J(neededFigures)}

Steps:
1. Run the script once and keep its output for comparison.
2. Read the section "Figures from the organisers' sample data" in knowledge/numbers.md. For each figure asked for, first look for an existing row (SD-01 to SD-52) that already publishes it: if one does, report it under already_published and add nothing.
3. Recount each remaining figure yourself from the CSV files. Publish it as a new row from SD-53 onward, in the same seven columns and style: numerator, denominator, file, columns, and "raw strings" or the alias tier. Merge duplicates into one row. "What it cannot show" carries the limits that change the meaning (synthetic sample; no hall column in the survey; one phrase per row; a guess alias; one agent's classification; a small numerator). "Against the brief and the interviews" may say what a finding says on the same subject, with its ID and limit, and must never say the sample confirms, checks, supports or matches what a stakeholder said. A figure that would show a group smaller than 10 for one hall is published only at a grain where no cell is under 10, and the row says so. A figure you cannot define cleanly goes under not_published with the reason.
4. Extend the script so one run prints every new row on lines starting with its ID, computed from the files with the tables the script already has. No hard-coded results. Every output line that starts with SD-01 to SD-52 must stay byte-identical; report that honestly.
5. Update the range of SD ids where numbers.md and open-questions.md name it. Run python -I process/sample_data_profile.py and python process/check.py; both must pass.
Return each new row with a definition someone can recount from without the script, and what it was asked for as.`, FIG_ROWS_SCHEMA)
    : null),
])

const judges = ok(judgeResults).filter(Boolean)
if (!judges.length) throw new Error('No judge returned a result. The slices are designed (see the notes) but not scored; rerun to judge.')
if (judges.length < LENSES.length) log(`Judge: ${judges.length} of ${LENSES.length} lenses returned; the scoreboard uses those.`)

const scoreboard = slices.map(s => {
  const vs = judges.flatMap(j => ok(j.verdicts).filter(v => (v.slice || '').toUpperCase().startsWith(s.key)))
  const crit = k => round2(mean(vs.map(v => Number(v[k]) || 0)))
  const row = {
    key: s.key, angle: s.angle, name: s.name, workable: s.workable,
    business_outcome: crit('business_outcome'), working_solution: crit('working_solution'),
    engineering_quality: crit('engineering_quality'), ai_first_execution: crit('ai_first_execution'),
    fatalVotes: vs.filter(v => ok(v.fatal_flaws).length).length, judged_by: vs.length,
  }
  row.total = round2(mean([row.business_outcome, row.working_solution, row.engineering_quality, row.ai_first_execution]))
  return row
}).sort((a, b) => (a.fatalVotes - b.fatalVotes) || (b.total - a.total))

log(`Judge: ${scoreboard.map(r => `${r.key} "${r.name}" ${r.total}/10 (business ${r.business_outcome})${r.fatalVotes ? `, ${r.fatalVotes} lens(es) see a fatal flaw` : ''}`).join(' | ')}`)

const auditRows = audit ? ok(audit.rows) : []
if (!audit) log('Judge: the coverage auditor returned nothing; the writer gets the designers\' own types, unaudited, and the verify phase must catch inflation.')
else log(`Audit: ${auditRows.filter(r => r.verdict === 'inflated').length} row(s) inflated, ${auditRows.filter(r => r.verdict === 'understated').length} understated, ${auditRows.filter(r => r.verdict === 'mechanism missing').length} without a mechanism. After correction: ${typeCount(auditRows.map(r => ({ type: r.corrected_type })))}.`)

const newFigureRows = figures ? ok(figures.rows) : []
if (neededFigures.length && !figures) log('Figures: the publisher returned nothing; any figure without an SD id must be marked as such by the writer.')
else if (figures) log(`Figures: ${newFigureRows.length} new SD row(s)${newFigureRows.length ? ` (${newFigureRows.map(r => r.id).join(', ')})` : ''}; ${ok(figures.already_published).length} already had a row; ${ok(figures.not_published).length} not published.`)

// ---------------------------------------------------------------------------------------------
// Phase 4: one writer. In parallel, a blind recount of the new figures.
// ---------------------------------------------------------------------------------------------

const judgeDigest = judges.map(j => ({
  lens: j.lens, ranking: j.ranking, recommended_merge: j.recommended_merge, reasoning: j.reasoning,
  verdicts: ok(j.verdicts).map(v => ({
    slice: v.slice, scores: [v.business_outcome, v.working_solution, v.engineering_quality, v.ai_first_execution],
    fatal_flaws: ok(v.fatal_flaws), strongest_ideas: ok(v.strongest_ideas).slice(0, 5), required_changes: ok(v.required_changes).slice(0, 8),
  })),
}))

const synthPrompt = `You write the hub proposal. You are the only writer in this step of: ${HUB} (a new file), proposals/README.md (rows of its table only), and the status paragraph at the top of ${NARROW} (one sentence added).

THE DECISION RULE. Build the slice at the top of the scoreboard unless it has a fatal-flaw vote and a lower one does not; say which and why. Take from the other slices what the lenses recommended, only if the result is still one journey with one hypothesis and one metric. The fifteen rows take the auditor's corrected type wherever the auditor and the designer differ. If the auditor returned nothing, apply THE INFLATION TEST yourself to every row.

Scoreboard (means of the lenses, out of 10; sorted by fatal-flaw votes, then total):
${J(scoreboard)}

The lenses:
${J(judgeDigest)}

The slices in summary (read every note in full; the winning one line by line):
${J(sliceDigest)}

The fifteen rows as designed (read every track note in full):
${J(trackDigest)}

The coverage audit:
${audit ? J(audit) : 'none returned'}
${missingTracks.length ? `No track designer returned for: ${missingTracks.join('; ')}.` : ''}

Figures published in this run (cite these and SD-01 to SD-52 by id; a figure with no SD id may not carry a claim, so either leave it out or mark it "not published" and list it in doubts):
${J(newFigureRows.map(r => ({ id: r.id, figure: r.figure, value: r.value })))}

Read as well: ${NARROW} (lift from it whatever the chosen slice reuses, compressed; do not copy its 17-row decision sheet), proposals/README.md, proposals/budget-tiers.md, proposals/station-coverage-hub.md, knowledge/problems.md (the overview and whatever you cite), knowledge/constraints.md, ${WORK}/constraints.txt.

WRITE ${HUB}. It must be something four engineers can read on Monday morning and decide from, and something the two Gate 1 documents can be written from without any other proposal file. The main body, sections 1 to 14, is at most 9,000 words; the appendix at most 2,000. Count with wc -w and report it. Tables over prose where the content is a list. Sections, in this order:

Title, then a status line (AGENTS.md rule 8): drafted on 13 December 2026 by Claude Opus agents in the gate1-hub workflow; a teammate asked for every problem to be answered and brought a five-group suggestion from an outside AI model; the team has not reviewed or adopted it; no stakeholder has approved anything; the narrow proposal it grew from is ${NARROW}. Then one paragraph, "How to read this", that defines the four types and says plainly that most of the hub is designed or proposed as an agreement, not built.
1. The hub in ten lines: who has the problem; why it matters, with the two or three strongest sample figures; the groups; the count of rows by type; the slice the pod builds; the one hypothesis; the one metric; what the pod does not claim.
2. Decision sheet: at most 8 decisions that change the Gate 1 documents, numbered HD-1 onward so they cannot be confused with the narrow proposal's TD numbers. Columns: decision, recommendation, alternatives, what changes in the Gate 1 documents if the team chooses otherwise. It must include: hub or narrow (HD-1, with the narrow proposal as the alternative); which slice; the success metric; the budget band and who approves it (proposals/budget-tiers.md; spending above EUR 50,000 is the CFO's, company §6); the run-time model question. Under the table, one compact list of the smaller choices with their defaults.
3. The fifteen problems. One table, grouped, every problem once: P, what the evidence allows (with its grade), what the sample shows (SD ids), the answer in one or two sentences, type, who decides and the condition they stated (IDs), what the pod hands them, the measure. Then the counts by type, and two or three sentences on how the groups map onto the teammate's groups A to E.
4. Who has the problem and why it matters, across the groups, with sources and limits. Include what the sample shows that the interviews did not, and say where the sample does not separate the halls from the rest.
5. The slice: user, hypothesis (in the "We believe ... We will know when ..." form), the one metric with its baseline and how it was computed, guardrails, kill criteria. Hub-level outcome measures that depend on Elf People or the Council go in a separate short table marked as not available today.
6. What the pod builds by 17 December: the journey as a table (step, actor, file and columns and rows, rule or model or person, invented input), the add-ons the auditor kept if any, and what is out of scope.
7. Architecture: one Mermaid diagram and a component table. Say which files the app opens and which it never opens.
8. AI in the product, and how it can fail: each failure scenario with its guard and its test.
9. How the pod uses AI to deliver, stage by stage, with the human check at each stage and what is in the repo today. Include this run and this morning's, and say that no person has signed off the AI usage log rows.
10. Build plan for 15 and 16 December with hours per slot, a total against four people, the cut order and the margin for the change of requirements.
11. The hub beyond the slice: for each group, the phases after December, the gate before each, who decides, and the budget band each phase falls in. No date is promised for a Council step.
12. Constraints and risks, each with how it is respected. One risk must be that the hub is mostly specified and not built, and what the jury will make of that.
13. What happens to the earlier drafts: a short table for the files under proposals/ (including ${NARROW} and station-coverage-hub.md), and one line saying that the narrow proposal's section 12 lists the fate of every monday-14-docs file.
14. What is still unknown, with OQ ids.
Appendix: the slices not built, at most 250 words each, with their scores under each lens and what was taken from them; then the scoreboard.

RULES FOR THE TEXT. Never say the hub solves, resolves or covers all fifteen problems: it gives each a typed answer. Carry the limit with every claim. "Confirmed answer" may be used only as the product term the narrow proposal defines, and you must define it once. Nothing from the HAL-43 confidence, and no individual named as the person whose knowledge is at risk. Use relative links that resolve from proposals/. Mark every invented input as invented.

THEN: in proposals/README.md, add one row for ${HUB} at the top of the table (unreviewed AI draft of 13 December; the hub; not a team decision) and reword the row for gate-1-converged-proposal.md to say it is the narrow version the hub grew from and what it still holds. Record no decision there. In ${NARROW}, add one sentence to the status paragraph: a teammate asked on 13 December for every problem to be answered, and the hub proposal in gate-1-hub-proposal.md follows from that. Run python process/check.py and fix what it reports in your files.`

phase('Synthesize')
const [synth, rederived] = await parallel([
  () => ask('synthesize:hub', 'Synthesize', synthPrompt, SYNTH_SCHEMA),
  () => (newFigureRows.length
    ? ask('figures:rederive', 'Synthesize', `Recount figures from sample_data/ without the script that produced them. You are read-only.

Rules: do not run process/sample_data_profile.py and do not read its functions. Where a definition names a table (DEPARTMENT_CERTAIN, DEPARTMENT_LIKELY, the HALL_ tables, NO_OWNER, TEXT_CLASS, the TITLE_ tables, RETURNER_PHRASES and the like), you may read that table's constant in the script and nothing else. Do not read knowledge/numbers.md or anything under proposals/. Work from each definition as written; if it can be read two ways, compute both and say so; if you cannot derive a figure from the definition alone, say so and do not fit your method to the claimed value.

Figures to recount:
${J(newFigureRows.map(r => ({ id: r.id, figure: r.figure, claimed: r.value, definition: r.definition })))}`, REDERIVE_SCHEMA)
    : null),
])

if (!synth) throw new Error(`The writer returned nothing. ${HUB} may be missing or half-written; check it and proposals/README.md before rerunning.`)
log(`Synthesize: "${synth.hub_name}", slice built: ${synth.slice_built}. Rows: ${typeCount(ok(synth.rows))}. Main body ${synth.word_count_main} words.`)

const badFigures = rederived ? ok(rederived.results).filter(r => r.verdict !== 'match') : []
if (newFigureRows.length && !rederived) log('Figures: the blind recount returned nothing, so the new SD rows are checked only by the agent that wrote them.')
else if (rederived) log(`Figures: ${ok(rederived.results).length - badFigures.length} of ${ok(rederived.results).length} new row(s) reproduce in a blind recount; ${badFigures.length} do not.`)

// ---------------------------------------------------------------------------------------------
// Phase 5: four lenses attack the written file, one fixer.
// ---------------------------------------------------------------------------------------------

const VERIFIERS = [
  {
    key: 'coverage-inflation',
    brief: `Your only job is inflated coverage. For each of the fifteen rows in section 3, apply THE INFLATION TEST to the type as written: is "built" a demo step on delivered rows (find the step in section 6); does "designed" name a gate that is a person or body in the knowledge base, a condition they actually stated (open the row), a first step and the data; does "agreement" name a real decider and an artefact concrete enough to draw; does any row lean on a Withdrawn, Conflicting or Not accepted claim. Check that the counts by type match the table, that every problem appears once, and that no sentence anywhere says or implies the hub solves, resolves or covers all fifteen. Check sections 1 and 11 against section 3: nothing promised there that the table types as weaker.`,
  },
  {
    key: 'data-fit',
    brief: `Recount every figure in the file from sample_data/ (throwaway Python on standard input) and compare with the cited SD row in knowledge/numbers.md: value, numerator, denominator, alias tier, and whether the sentence says more than the row. Check every journey step in section 6: the file, columns and row ids exist and hold what the step says; every invented input is marked. Check the metric's baseline can be recomputed as described. Check that no sample share is written as an NPE count or as a check of a stakeholder's number, and that no group smaller than 10 for one hall is shown anywhere.`,
  },
  {
    key: 'evidence-and-rules',
    brief: `Open every finding ID, OQ id and brief or company section the file cites and check that it carries the sentence, with the limit that changes its meaning (one person, a reaction, a group round, an estimate, a later contradiction). Check AGENTS.md rules 2 to 6: nothing written as approved, validated or confirmed by a stakeholder; conditions written as conditions; no retired or monday-14-docs IDs; nothing from the HAL-43 confidence and no individual named as the person whose knowledge is at risk (read the sections on veterans, successors and handover twice); nothing that tracks, ranks or assesses an individual elf; every Council, Elf People and budget step written as not yet taken. Check the status line and the README rows say unreviewed and record no decision.`,
  },
  {
    key: 'jury-and-feasibility',
    brief: `Read it as a juror and as the person who has to build it. Is there exactly one slice with one user, one journey, one hypothesis and one metric, and would the journey work on stage with any model switched off? Do the build hours add up against four people over two days with at least 8 person-hours held back, and is the cut order safe for the main journey? Would any of the three cannot-win rules apply? Does the hub read as a frame around a working slice, or as a wish list: point to the sentences that make it read as a wish list. Is the decision sheet eight rows or fewer and are the recommendations ones a team could act on by Monday 18:00? Can both Gate 1 documents be written from this file alone? Is anything stated twice or longer than it needs to be?`,
  },
]

phase('Verify')
const verifyResults = await parallel(VERIFIERS.map(v => () => ask(`verify:${v.key}`, 'Verify', `You attack the written hub proposal, ${HUB}, through one lens: ${v.key}. You are read-only.

${v.brief}

Read ${HUB} in full first. Report findings with a severity: blocker (a cannot-win risk, a broken rule of AGENTS.md, a wrong figure that carries a claim, a row whose type is inflated), major (would mislead the team or the jury), minor. For each: where, what is wrong, the evidence, and the smallest fix. Also list what holds, briefly. Do not report style preferences. Set lens to "${v.key}".`, FINDINGS_SCHEMA)))

const reviews = ok(verifyResults).filter(Boolean)
if (reviews.length < VERIFIERS.length) log(`Verify: ${reviews.length} of ${VERIFIERS.length} lenses returned; the lenses that did not are unchecked.`)
const findings = reviews.flatMap(r => ok(r.findings).map(f => ({ ...f, lens: r.lens })))
const sev = s => findings.filter(f => f.severity === s).length
log(`Verify: ${sev('blocker')} blocker(s), ${sev('major')} major, ${sev('minor')} minor finding(s) on the hub proposal.`)

let fix = null
if (findings.length || badFigures.length) {
  fix = await ask('verify:fix', 'Verify', `You fix the hub proposal. You are now the only writer of ${HUB}, and, only where a figure is wrong or its definition unclear, of knowledge/numbers.md and process/sample_data_profile.py. Write no other file.

Findings from four adversarial readers (some may overlap or disagree; check each against the file and the sources before acting):
${J(findings)}
${badFigures.length ? `\nNew SD rows that a blind recount could not reproduce. Recount each yourself; correct the row and the script line, or rewrite the definition so the value follows from it alone; then correct the proposal wherever it cites the figure:\n${J(badFigures)}` : ''}

Apply every blocker and major finding that holds, and minor ones where the fix is small. Where a finding asks for a design change that only the team can choose, put it on the decision sheet (keep the sheet at 8 rows or fewer by moving a smaller choice to the list under it) and say so. A row whose type is inflated is retyped, and the counts, section 1 and section 11 follow. Do not add length: the main body stays at or under 9,000 words, so cut where you add. Do not weaken a limit to make a claim read better.

Then run python process/check.py and python -m process.guard check --repo-root . --proposal ${HUB}; both must pass. Count the main body with wc -w. Report what you applied, what you did not and why, the counts by type as the file now has them, and the risks that remain.`, FIX_SCHEMA)
  if (!fix) log('Verify: the fixer returned nothing; the findings are unapplied and are returned with the result.')
  else log(`Fix: ${ok(fix.applied).length} applied, ${ok(fix.not_applied).length} not applied. Rows now: built ${fix.type_counts.built}, designed ${fix.type_counts.designed}, agreement ${fix.type_counts.agreement}, not addressed ${fix.type_counts.not_addressed}.`)
}

// ---------------------------------------------------------------------------------------------
// Phase 6: a cold final read, and one bounded repair.
// ---------------------------------------------------------------------------------------------

phase('Gate')
const gatePrompt = `You are the last reader before the team. You have not seen how ${HUB} was made. You are read-only.

Read ${HUB} in full, then check:
1. One slice: exactly one user, one journey, one hypothesis, one metric, stated the same way in sections 1, 5 and 6.
2. The fifteen rows: every problem P-01 to P-15 once, each with one of the four types; count them; the counts stated in the file match; no sentence says the hub solves, resolves or covers all fifteen.
3. Both Gate 1 documents (business statement: who, why, hypothesis, measure; technical overview: what is built, architecture, how the pod uses AI to deliver) can be written from this file alone. Say what is missing if not.
4. The decision sheet has 8 rows or fewer and each has a recommendation.
5. Run python process/check.py and python -m process.guard check --repo-root . --proposal ${HUB}, and count the main body (sections 1 to 14) with wc -w. Report the last line of each and the count.
6. Rules: status line says unreviewed; nothing is written as approved; nothing from the HAL-43 confidence; nothing tracks or assesses an individual elf.
Set ready to true only if all six hold. List blockers with the smallest fix, smaller issues briefly, and the decisions only the team can take before Monday 18:00 Kyiv.`

let gate = await ask('gate:final-read', 'Gate', gatePrompt, GATE_SCHEMA)
let repaired = false
if (gate && !gate.ready && ok(gate.blockers).length) {
  log(`Gate: not ready, ${gate.blockers.length} blocker(s). One repair round.`)
  const repair = await ask('gate:repair', 'Gate', `A final reader found blockers in ${HUB}. You are the only writer of that file now. Fix each one with the smallest change, without adding length and without weakening a limit; if a blocker is wrong, say why and leave the text. Then run python process/check.py and python -m process.guard check --repo-root . --proposal ${HUB}; both must pass.

Blockers:
${J(gate.blockers)}`, FIX_SCHEMA)
  repaired = !!repair
  if (repair) {
    log(`Gate: repair applied ${ok(repair.applied).length} change(s), left ${ok(repair.not_applied).length}. Not re-read by another agent: check the result by hand.`)
    gate = { ...gate, repair_applied: ok(repair.applied), repair_not_applied: ok(repair.not_applied), check_py: repair.check_py, guard: repair.guard }
  } else log('Gate: the repair agent returned nothing; the blockers stand.')
} else if (!gate) log('Gate: the final reader returned nothing; the file was last checked by the fixer only.')
else log(`Gate: ready = ${gate.ready}; main body ${gate.word_count_main} words; rows built ${gate.type_counts.built}, designed ${gate.type_counts.designed}, agreement ${gate.type_counts.agreement}, not addressed ${gate.type_counts.not_addressed}.`)

return {
  proposal: HUB,
  hub_name: synth.hub_name,
  slice_built: synth.slice_built,
  summary: synth.summary,
  hypothesis: synth.hypothesis,
  metric: synth.metric,
  rows_as_written: synth.rows,
  type_counts_after_fix: fix ? fix.type_counts : null,
  decision_sheet: synth.decision_sheet,
  grafted: ok(synth.grafted),
  scoreboard,
  judges: judges.map(j => ({ lens: j.lens, ranking: j.ranking, recommended_merge: j.recommended_merge })),
  slices: slices.map(s => ({ key: s.key, name: s.name, workable: s.workable, one_sentence: s.one_sentence, note: s.note_path })),
  audit: audit ? { rows: auditRows, conflicts_between_tracks: ok(audit.conflicts_between_tracks), addons_worth_building: ok(audit.addons_worth_building), shared_object: audit.shared_object } : null,
  new_figures: newFigureRows.map(r => ({ id: r.id, figure: r.figure, value: r.value })),
  figures_rederived: rederived ? ok(rederived.results).map(r => ({ id: r.id, verdict: r.verdict })) : 'none',
  verification: {
    findings_by_severity: { blocker: sev('blocker'), major: sev('major'), minor: sev('minor') },
    applied: fix ? ok(fix.applied) : [],
    not_applied: fix ? ok(fix.not_applied) : findings.map(f => ({ finding: f.what, why: 'no fixer result' })),
    residual_risks: fix ? ok(fix.residual_risks) : [],
  },
  gate: gate || null,
  gate_repaired: repaired,
  synth_doubts: ok(synth.doubts),
  missing_tracks: missingTracks,
  next: `Read sections 1 to 3 of ${HUB}. Then run gate1-write with { proposal: "${HUB}" }.`,
}
