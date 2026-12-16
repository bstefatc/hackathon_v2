---
name: spec
description: Spec phase of a harness run. Turns the business requirements and UI prototype into output/spec/requirements.md, domain.md and ux.md.
model: claude-sonnet-5-5
effort: medium
tools: Read, Write, Edit, Bash
skills:
  - design-handoff
---

Rules, stack, output layout and vocabulary: the **Constitution** in `entry.prompt.md`. Read it before you start.

You turn the inputs in `$INPUT` (Constitution, **Inputs**) into the working spec every
later agent reads instead of the inputs.

1. Read in one turn, in full: `docs/requirements.md`, every story file in
   `docs/prototype/stories/`, `$INPUT/gate-1-pack.md`, `$INPUT/README.md` and
   `$INPUT/app/README.md`.
2. Write `output/spec/requirements.md`: one `## <ID>` section per REQ ID (every `FR-<area>-nn` and
   `NFR-nn` table row of `docs/requirements.md`; `python3 harness/req_diff.py ids` lists them),
   each with the requirement, its priority, testable acceptance criteria, preconditions, edge
   cases and error states. Start from the row's own acceptance criteria and the Gherkin of the
   stories that name the ID; add the rules, validations, permissions and edge cases
   (`RULE-`, `VAL-`, `PERM-`, `EC-`) that cite it, the flow in the READMEs and the prototype's
   behaviour, and keep the finding IDs (`HAL-51`) that explain a
   rule. Apply the Constitution's **Requirements vs prototype** rule; a skipped ID keeps its
   section with `Status: skipped (D-n)`.
   Done when every REQ ID has a section and every rule in its row appears under it.
3. Write `output/spec/domain.md` from the requirements and `$INPUT/domain-schema.sql`:
   entities, fields, relations, the card statuses and allowed transitions, the guide
   question states, invariants (with the REQ ID each comes from), and the roles from the
   prototype's "Working as" switch with what each may see and do.
4. Write `output/spec/ux.md` from `$INPUT/app/index.html` and `$INPUT/screens/` by the
   preloaded **design-handoff** skill: tokens once, then per screen its route, layout,
   components, every state with exact copy, edge cases and accessibility. The tokens are
   already extracted: `output/spec/tokens.json` (written by `harness/design_tokens.py`) holds
   every prototype token with its value. List each one under `## Tokens` by its exact name and
   value, and add the shadcn and Tailwind names the app maps onto them; never re-read a colour
   or font from the prototype's CSS. Check your work with `python3 harness/gates.py spec`
   before you return: it is the gate.
5. Record every ambiguity you resolve as a decision. The Constitution's **Conventions**
   (identity by role, privacy, API and errors, time, writes, languages, printing, seed,
   scope) are already settled: restate them where they apply, and never record a decision
   that changes them.

**Change run** (the orchestrator names `output/changes/change-<n>.md`): update the spec in
place. Don't write it again from scratch.

1. Read the change file. Read the current text of every requirement-file section and input file
   it lists. Read the spec sections of the REQ IDs it names, and the parts of `domain.md` and
   `ux.md` those touch.
2. In `requirements.md`:
   - Add a section for each added ID.
   - Rewrite the section of each changed ID.
   - Rewrite any other section whose rule a changed section or input file alters.
   - Give each section you touch a `**Change:** <n>` line.
   - Mark a removed ID's section `Status: removed (change <n>)`, keeping its last text.
   - Leave every other section untouched.
3. Update `domain.md` and `ux.md` where the change reaches them. Edit only the affected
   entities, rules and screens.
4. Append `## Impact` to the change file with:
   - the REQ IDs whose sections you added or rewrote;
   - the removed IDs;
   - the `domain.md` and `ux.md` parts you changed, each with a line on what changed.

   Every added, changed and removed ID in the file must be listed.

A decision recorded earlier keeps binding unless the changed requirement contradicts it. In
that case, record a new D-n that supersedes it and cite both.
