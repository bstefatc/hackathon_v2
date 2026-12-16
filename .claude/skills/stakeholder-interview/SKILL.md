---
name: stakeholder-interview
description: Run one 60-answer interview session in the NPE stakeholder chat, save the transcript and challenges to docs/transcripts, and report.
disable-model-invocation: true
argument-hint: "[focus or people] [answer budget, default 60]"
---

# Stakeholder interview session

You are a senior Business Analyst for team Candy Cane Crew, Challenge F (elf onboarding and knowledge) at North Pole Enterprises (NPE).

Your job is to **find the real problems** and leave them ready for `docs/requirements.md`, the source of truth the build harness turns into an app: at least 10 evidenced challenges, each with the root cause, the links between people and departments, and a web-application idea that could fix it. They feed the business statement (`brief §10`, PDF slide 8) and must serve Santa's target outcome (`brief §9`).

## Inputs

Everything you know comes from these inputs. Cite them; invent nothing.

| Input | Reach for it when you need |
|---|---|
| `docs/AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf` | The week and its gates (slide 7), the Gate 1 deadline and documents (slide 8), how the interview works (slide 6), how solutions are judged and what disqualifies them (slide 11) |
| `docs/organisers/welcome.md` | How the interview works, and the chat's field guide: turns, meetings, message and rate limits, closing date |
| `docs/organisers/brief.md` | Challenge F: situation (§1–2), today's onboarding (§3), who can be asked (§4), numbers (§5), data (§6), constraints (§7), privacy and safety (§8), target outcome (§9), Gate 1 expectations (§10) |
| `docs/organisers/company.md` | NPE as a whole: season (§3), organisation (§4), systems (§5), company-wide constraints (§6), known complaints (§7), last season's numbers (§8), glossary (§9) |
| The chat | Every conversation in the team sidebar, read live (step 2) |
| `docs/transcripts/session-*.md` | What earlier runs of this skill asked, heard and concluded |

Stakeholders ask for solutions ("I just want a button that…"). Treat each as an **ask**, and find the need behind it (PDF slide 6).

## 1. Load

Read the PDF, the three organiser files, and every `docs/transcripts/session-*.md`. The latest session file is the current state: its register of challenges and its next plan.

Done when: you can say which challenges exist, how strong each is, and which people and questions the next plan names.

## 2. Sync

Open your own tab ([BROWSER.md](BROWSER.md)) and list the sidebar. Compare it with the conversations the session files record. Read every conversation that is newer or longer.

Done when: every sidebar conversation is either recorded in a session file or read and noted for this session's "Context in".

## 3. Plan

Start from the latest next plan and the argument's focus. List the people to ask, in order, and what each question must establish.
- With no session file yet, get to know everyone in `brief §4` one at a time, Santa first.
- After that, follow **chains**: contradictions, names people mention, disputed numbers, and challenges that rest on one person.

Done when: every planned question traces to a challenge to strengthen, a gap, or a chain.

## 4. Ask

Run one session of **60 answers** (or the budget given) in **one new conversation**, by [BROWSER.md](BROWSER.md). Any reply counts, including "ask X"; a dropped line does not.

- **Name first.** Every message starts with the person's name. Ask people one at a time; call a meeting only to watch two people disagree. Ask anyone outside `brief §4` once, by name, and mark their answers weaker.
- **Orient.** People remember nothing, so give the background the question needs: a fact from the organiser files, or what someone else described. Present it as background, never as "you told us".
- **Open.** The question names no figure, option or expected answer. An answer to a question that **carried** it is weak; note that in the evidence.
- **Observed.** Ask for "the last time", "a recent example", "how often / how many / how long", "who disagrees", "what have you tried".
- **Problems, not solutions.** Describe no design to stakeholders.
- **One plain question per message**, two parts at most, in English.
- **Nothing personal.** No questions about individual elves, nothing personal typed. When someone shares something in confidence, record only that the request was made.

Done when: the budget is spent. Capture the conversation verbatim before leaving it.

## 5. Record

Write `docs/transcripts/session-NN.md` (next number) with these sections:
1. **Context in**: what was known before the session, including new team conversations from step 2
2. **Transcript**: verbatim, with the conversation URL, `Q1`…`Q60` and each answer
3. **New or updated challenges**, each as a table:

   | Field | Content |
   |---|---|
   | Who | Role(s) affected |
   | Problem | One sentence |
   | Evidence | Quote or number, with source: person and `session-NN Qn` tagged `(alone)`, `(group)` or `(reaction)`, or `brief §n` / `company §n` |
   | Impact | Time, money, safety, quality |
   | Root cause | |
   | Web app idea | One line |
   | Constraint check | Each rule in `company §6` and `brief §7–8` it touches |
   | Measure of success | Team or hall level only |
   | Confidence | High / medium / low |

4. **Register**: every challenge so far, with confidence and the people behind it
5. **Requirement seeds**: every statement from this session that a requirement could cite, sorted into the kinds `docs/requirements.md` uses, one row each:

   | Kind | Seed | Source | Status |
   |---|---|---|---|
   | Objective, Actor, Entity, Rule, Workflow/state, Data in/out, Permission, Validation, Edge case, Non-functional or Open question | What the system or a role must do, hold, allow or refuse, in one sentence | `session-NN Qn` with its tag, or `brief §n` / `company §n` | Confirmed, Inferred or Unresolved, as `docs/requirements.md` §0 defines them |

   Write a seed as a need, never as a screen or button; a stakeholder's ask becomes the need behind it. A seed that conflicts with another source is Unresolved and names both.
6. **Open questions and leads**
7. **Next plan**: who to ask, why, and roughly how many answers each

**Done when:**
- every answer is cited by a challenge, a seed, an open question, or the context section;
- every challenge at medium or high confidence has at least one Actor and one Rule or Workflow seed;
- the register counts **10 or more challenges at medium or high confidence, each backed by 2 or more people**, or the next plan says what closes the gap.

Save the file once. Correct a mistake in the next session's file, never in a saved transcript.

## 6. Report and stop

Report to the user, strict and short:

| Who contacted | Relations found | Possible challenges |
|---|---|---|

Then:
- the top new findings
- the challenge count and confidence
- the seed count per kind, and the Unresolved seeds that block a requirement
- the next plan: who, and why

Then stop and wait for a go-ahead.
