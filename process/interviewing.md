# Interviewing the stakeholder chat

How to ask North Pole Enterprises (NPE) a question and record the answer. Written for a teammate or an agent starting cold. Facts about NPE belong in [`../knowledge/`](../knowledge/), not here.

## 1. What the chat is

The chat is at <https://stakeholder-chat.vercel.app/chat>. Sign in with the pod code if asked, then check that the header shows Candy Cane Crew and Challenge F. If the page asks for the code, a person on the team types it; an agent never types or stores it. The browser pane in the Claude desktop app keeps the sign-in between visits. The mechanics of having agents post approved questions are in [`posting-with-an-agent.md`](posting-with-an-agent.md).

AI personas play NPE people. The organisers' rules are on the welcome page and in the chat's "How this chat works" guide, both kept verbatim in [`../sources/organisers/welcome.md`](../sources/organisers/welcome.md). In short:

- You ask for a person by name or role. Each person knows only their own part and will point you to someone else when they do not know.
- Nobody proposes a solution. Understanding the problem is the team's job.
- Every conversation starts fresh. A persona remembers nothing from other conversations.
- You can call a meeting of two or three people in one conversation.
- Everyone in the pod sees every conversation, and the organisers read them all. Type nothing personal.
- A turn is one pod message that got an answer. A dropped line uses no turn. From turn 60 the site suggests a new conversation; at turn 80 the conversation closes.
- One message holds at most 2,000 characters. Only one question can wait for an answer in a conversation. The whole pod shares a limit of a few messages a minute (then wait a minute) and a daily allowance (then wait until the next day).
- The chat is open until 20 December, 23:59 Kyiv time.

The team's own observation, not an organisers' statement: personas hold stable positions and a short list of facts, and improvise details when pushed beyond them. That was inferred from about 260 turns by 11 December. Treat a precise detail that appears only once as possibly improvised.

## 2. Who can be asked

The host has answered this many times one way and once the other. Four host findings say only seven people can be interviewed (`HST-05`, `HST-04`, `HST-06`, `HST-07`); one says other department heads can be asked too (`HST-03`). Yet the team holds answers from six people outside the seven, all but one of them given inside group rounds.

- The brief and welcome page list six people plus Santa as sponsor: Saga Mistel, Bram Tinselwood, Halvard Pine, Mira Tallow, Pip Kettleby and Eira Lund (welcome, brief §4).
- On 10 December, before the group rounds, the host listed exactly those seven, in `ROSTER-1` and again in `HOST-1` (`HST-05`). In `HOST-1` it also said the Head of Quality and a receiving night-shift lead are unavailable (`HST-01`).
- Later that day, inside a group round, the host said night-shift hall leads are not on offer but other named heads from the company context can be asked for, giving Juno Brightwater, Tove Ambersmith and Helga Vinter as examples (`HST-03`). That contradicts `HST-01` on Quality. Greta Nordberg, Edwin Ledgerwood and Mrs. Claus were not named, though they later answered.
- Group rounds then produced answers from Tove Ambersmith (`TOV-01` to `TOV-03`), Mrs. Claus (`MRS-01`, `MRS-02`), Edwin Ledgerwood (`EDW-01` to `EDW-03`), Helga Vinter (`HEL-01`, `HEL-03`), Juno Brightwater (`JUN-01`, `JUN-02`) and Greta Nordberg (`GRE-01`, `GRE-02`).
- On 11 December Helga answered a request made to her alone (`HEL-02`). Minutes later, asked for Mrs. Claus, the host answered out of character that she cannot be interviewed and named the same seven (`HST-04`).
- On the afternoon of 11 December the host refused Mrs. Claus twice more (`HST-06`) and refused Edwin Ledgerwood, asked for alone with a question attached (`HST-07`). That afternoon Santa, Bram, Saga and Pip each referred questions about budgets and approvals to Edwin or Mrs. Claus (`SAN-12`, `BRA-31`, `SAG-45`, `PIP-26`), so those questions cannot be taken further in the chat.
- Night-shift leads were unavailable in every host answer that mentions them (`HST-01`, `HST-03`). Nobody has asked for Henrik Dahl, the LISTA expert who retires in March (brief §2). The old operating prompt listed him as off the roster without a source.

The weight of host statements is on "seven only", but the chat did let others answer, and why is unknown. In practice:

1. Ask the seven first. Their answers carry the most weight.
2. For anyone else, try once by name, alone. Record how the request was answered, whether in character, refused, or redirected, as a host finding.
3. Treat any answer from outside the seven as weaker, and say so in the limitation cell (as `HEL-02` does).

## 3. Before asking

Check what has already been asked. Teammates and their agents use the same chat.

1. Open [`../knowledge/sessions.csv`](../knowledge/sessions.csv). Each row is one conversation, with its date, Kyiv time, opening words and number of answers recorded in Git.
2. In the chat, open the sidebar under "Your team's conversations". Each entry shows a title, a time and a message count. Compare the whole list with `sessions.csv`. Any conversation missing from the file, or with more answers than its Answers cell, is newer than the knowledge base. Read it before you send anything, in case it already answers your question.
3. Several conversations share a title, because titles are the shortened opening message. Tell them apart by the time, the second question and the turn count, and check who actually answered: a conversation can switch speakers partway.
4. Read the question you want closed in [`../knowledge/open-questions.md`](../knowledge/open-questions.md), and what the person already said in [`../knowledge/stakeholders/`](../knowledge/stakeholders/README.md) and [`../knowledge/findings.csv`](../knowledge/findings.csv). Do not ask again what a person already said alone, unless you are deliberately testing it.

If newer answers exist that nobody recorded, record them first (section 5).

## 4. How to ask so the answer is worth something

Each rule comes from something that went wrong or right. The finding row that taught it is in brackets where there is one.

1. One person per conversation when the answer matters. In a group round a later speaker can echo an earlier one. Halvard's ranking of Glowbot boards as his top worry appeared only in a group and was not repeated alone (`HAL-27`, `BRA-16`, `HAL-31`). Bram and Halvard both gave blame as the reason cards have no owner in a group, and neither mentioned it alone (`HAL-34`, `BRA-20`).
2. Re-ask alone anything heard only in a group. That is how the claims above were tested. A claim confirmed alone and unprompted is stronger (`BRA-10`, where an open question alone in `BRA-3` confirmed a group answer; `BRA-24` repeats `BRA-03`).
3. Put no figure, option or expected answer in the question. Mira's roster email came from a question that offered email as one of three options, and she did not confirm it when asked openly (`MIR-17`, `MIR-18`). The first answer recorded in `BRA-10` followed a question that offered the answer and needed an open re-ask.
4. Give context to orient, never the claim you are checking. The organisers say to tell people what you have heard, because they remember nothing (welcome). Do that for background. But do not say "you told us" when the persona has no memory of it: Halvard, told he had described pulling a row, said he did not remember telling that story and would not pick it up (`HAL-24`). And never attribute to someone what they did not say. Questions told Tove, Bram and Halvard that another person had said something no transcript shows, which weakens all three answers (`TOV-02`, `BRA-15`, `HAL-26`).
5. Ask what the person saw or did, not what should be built. "Give me a recent example", "the last time this happened", "how often, how many, how long", "who disagrees", "what have you tried". Observations hold up; opinions about a design are reactions (`HAL-34`, `HAL-35` are accounts of one real card change).
6. A follow-up in the same conversation is not a second answer. It adds detail but is not independent (`EIR-24` follows `EIR-23`).
7. Do not propose solutions in fact-finding. That rule keeps answers neutral. A design review breaks it on purpose; see rule 8.
8. When showing a proposal, show the same words to everyone. Different descriptions give answers that cannot be compared. Save the exact text as its own file under [`../sources/transcripts/`](../sources/transcripts/) before or right after sending it, as [`design-review-description.md`](../sources/transcripts/design-review-description.md) does for the 11 December round, and fill the session's "Shown a proposal" cell. Record what was and was not shown in each limitation cell (`EIR-22`, `HEL-02`, `PIP-17` each note the path that was not shown). Record each answer as a reaction to that description, not as a fact about NPE (`HAL-36`, `SAN-09`).
9. Ask what is wrong, not whether they like it. "Would this help?" invites a polite yes. Silence or no objection is not approval: Pip and Eira gave conditions, not sign-off (`PIP-16`, `PIP-17`, `EIR-22`).
10. Put an alternative to the person who must accept it, alone. A group answer about one design does not carry over to another (`EIR-15`, then `EIR-23`, `EIR-24`).
11. One plain question per message, two parts at most. Related questions about one example can share a message. The 2,000-character limit leaves room for a short recap.
12. Keep sessions short. Recent single-person sessions took one to three turns. A shared daily allowance means fewer, sharper questions beat a 60-turn sweep.
13. Never ask about individual elves and never type anything personal. The organisers read every conversation (welcome), and the Works Council agreement forbids tracking individual elves (brief §7).
14. Stay in English unless there is a reason not to. People answer in the language you use (welcome), and the team's records are in English.
15. What a person says in confidence stays out of every write-up. Halvard asked that a remark about himself stay with the team; the finding records only his request and the hall-level fact he cleared for sharing (`HAL-43`, from `HAL-1` T14 and T15). Do not repeat such a remark in any file, summary or later question, and record only that the request was made.

## 5. How to record an answer

The rules for every column, the allowed values, the strength grades, and how to add, merge and correct rows are in [`../knowledge/README.md`](../knowledge/README.md). Follow them; this section only says what to do after a session.

1. Add one row to [`../knowledge/sessions.csv`](../knowledge/sessions.csv) per new conversation, filling Session, Date, Time (Kyiv), Speakers, Format, Answers, Opening words, What it covered, Shown a proposal and Transcript. Session keys are the speaker's prefix and a running number (`HAL-5`). Session and finding prefixes are not always the same: Helga's session is `HELGA-1` but her findings are `HEL-`, and the host's sessions are `HOST-` but its findings are `HST-`.
2. Add one row to [`../knowledge/findings.csv`](../knowledge/findings.csv) per shareable claim, filling Finding ID, Stakeholder, Topic (a value from [`../knowledge/topics.csv`](../knowledge/topics.csv)), Signal, Finding, Evidence basis, Scope or limitation, Session, Answer turns, Also said in and Absorbed IDs as the README describes. Section 4 above lists what most often belongs in the limitation.
3. If the answer settles, changes or narrows an open question, update [`../knowledge/open-questions.md`](../knowledge/open-questions.md), and change any other knowledge file it affects in the same commit.
4. Run `python process/check.py` before committing.
5. When a verbatim transcript is captured, save it under [`../sources/transcripts/`](../sources/transcripts/) and never edit it afterwards. Twenty short sessions of 10 and 11 December have no transcript in Git ([`../sources/README.md`](../sources/README.md)); their exact wording lives only in the signed-in team history, and the findings rows are the only record in Git.
6. Do not copy personal details out of the chat. Record findings, not people (rule 15).

## 6. Browser mechanics for an agent

These worked on 10 December 2026. The site may have changed since; check before relying on them.

- Open your own tab (`tabs_create`) and navigate it to `/chat`. That gives a new conversation. Never post into a conversation someone else is using. To continue your own earlier conversation, reopen it from the sidebar and check its turn count first.
- Find the message box with `find` and click it by `ref`, never by coordinates. Its placeholder has been recorded both as "Ask someone by name" and as "Message to North Pole Enterprises"; search for either.
- Type, press Return, and wait about 12 seconds. Shift+Return adds a line.
- Read the replies with `javascript_tool`:

  ```js
  const t=document.querySelector('main').innerText; const p=t.split('Candy Cane Crew:'); location.pathname+'\n'+p.slice(-2).map(s=>s.split('answered.')[0]).join('\n=====\n')+(t.match(/Turn \d+ of 80/)||[''])[0]
  ```

  Check that the pathname is still your conversation, and use "Turn N of 80" as the answer count.
- Two questions in one `browser_batch` are fine when the second does not depend on the first answer. Mind the pod's per-minute limit.
- If the line drops, read the transcript before pressing "Ask again", so the question is not sent twice.
- In a long sidebar, match a distinctive phrase from the title rather than the whole title; a long lookup has timed out before.

Added on 13 December 2026 from a read-only inspection of the chat on 12 December and the contradiction-check run of 13 December (`MIR-7`, `SAN-6`, `PIP-8`):

- When a send fails the site answers with a state rather than a reply: `rate_limited` (wait a minute), `busy` (someone in the pod already has a question waiting in that conversation), `budget` (the pod's daily allowance is used up), `stopped` (the organisers paused the chat), `oversize` (over 2,000 characters), `conversation_limit` (turn 80 reached) or `unauthenticated` (sign in again). Only `rate_limited` and `busy` are worth one retry; stop on the others.
- The per-minute limit is shared by the whole pod, so running several agents at once does not ask questions faster. Separate conversations do not clobber each other, but throughput stays at a few messages a minute in total.
- The chat site is not reachable from a cloud container (the agent proxy returns 403). Run posting agents on a teammate's machine.
- In a browser shared by several agents, each agent opens its own tab in the same browser profile. The sign-in is a cookie on that profile, so a new tab is already signed in once a person has signed in once, and nobody else's tab is touched.
- `process/chat_to_transcript.py` calls `write_text(..., newline=...)`, which needs Python 3.10 or later. On macOS's built-in Python 3.9 it fails at the last step; use a newer Python.

## 7. Prompt for starting an interview session

Paste this as the first message in a fresh agent conversation opened in the repo. Replace the bracketed parts.

```text
You are interviewing North Pole Enterprises stakeholders for team Candy Cane Crew,
Challenge F (elf onboarding and knowledge). Discovery is over: this session exists
to close these open questions: [question IDs from knowledge/open-questions.md].

1. Read AGENTS.md, then process/interviewing.md in full, and follow it.
2. Read knowledge/problems.md, the open questions above in knowledge/open-questions.md,
   and the profile in knowledge/stakeholders/ of each person you plan to ask.
3. Check the team sidebar for conversations newer than knowledge/sessions.csv and
   record any you find before asking anything.
4. Plan the questions: who, alone, and the exact wording. Show me the plan and wait.
5. Ask in your own browser tab, one person per conversation, within [N] turns in total.
6. Record each session and finding as process/interviewing.md section 5 describes,
   and update the open questions the answers change.
7. Report: which questions closed, which did not and why, the new finding IDs,
   and anything that contradicts an existing row. Then stop.

Never propose a solution unless I give you a description to show, and then show it
word for word. Never type anything personal.
```
