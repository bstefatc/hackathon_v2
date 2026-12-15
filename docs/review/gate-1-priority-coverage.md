Written by a Claude agent on 14 December 2026, around 14:00 Kyiv, at a teammate's request. **Not reviewed by the team. Not a decision.** It reviews the two files in `gate-1/` (in Git at `09446be`) exactly as they stand at commit `840b007`. Only what those two files say counts here: the proposals they were written from are not credited. Line numbers point into those two files.

# Does Gate 1 cover the most severe problems?

## The short answer

Partly. The business statement covers one top problem thoroughly and gives the others one table row each.

- **P-05** (the same questions reach the veteran) is covered thoroughly. Almost the whole business statement is about it.
- **P-06** (stale cards with no owner) ties for most severe, yet it is typed "Not addressed" (business statement line 77). The demo's own climax is a stale card being withdrawn (line 42), so the document undersells what it shows.
- **P-04** (first shift) also ties for most severe and gets one table row (line 75). That row names no decider's condition, no hand-over and no date. The technical overview never mentions P-04.
- **P-10** (incidents never reviewed) gets one row (line 85), and its data column does not show the problem it names.
- The business statement never says why it chose P-05 first. Brief §10 makes that choice part of the challenge, and Santa said he wants to hear why the chosen group needs it first (`SAN-05`).
- It quotes Santa's target with two of its four parts missing (line 32): "a returning elf from their first day" and "what they know shouldn't retire with them" (brief §9).

## What our solution does itself, and what it leaves to NPE's people

This section answers: which problems does the Conflict Desk solve as software, and which does Gate 1 hand to NPE's managers as a change in how they work? It reads the business statement's Type column (lines 70 to 86) and the technical overview's demo (section 1). Rows are in the priority order explained below.

None of the people-and-process answers manages individual elves. Each asks a manager (Bram, Saga, Pip, the hall leads) to change how they plan, review or hand over work. Tracking or ranking an elf is ruled out anyway (company §6, brief §7).

| Priority | Problem | What our app does | What NPE's people must do | Who |
| --- | --- | --- | --- | --- |
| 1 | P-06 Stale cards, no owner | **Half, in the demo.** It counts unowned pages and shows conflicts on the delivered rows. A reported change prints an interim card, alerts every card spot and withdraws the answer (line 42; overview step 8, test 10). The row still says "Not addressed" (finding 2). | Name a role that owns each hall's card list. Nobody reachable can (`OQ-32`) | Not named |
| 1 | P-04 First shift | Nothing. The overview does not mention it | Hand every arrival the same paper first-morning sheet | Bram and the hall leads |
| 3 | P-05 Repeat questions to the veteran | **Most of it, in the demo.** Sets competing answers side by side and picks none, holds hazard text, routes board revisions to a named role and leaves reject routes open (line 76). Prints a card only after a person confirms it (shown on stage with a teammate) | Name the card role so confirmed cards can print at NPE (`BRA-20`, `BRA-23`) | Not named |
| 3 | P-10 No incident review | Nothing | Hold a once-a-season, no-blame hall review from structured columns | Saga, with the Works Council |
| 5 | P-02 Classroom; returners repeat it | Evidence only: a course-check screen flags slides whose notes record a changed fact | Check the real deck; offer returners an optional skip of non-safety sections | Saga; the Council first |
| 5 | P-03 Returners placed away from their hall | Nothing | Change the ElfHR placement rule so a returner goes back to their hall when it has room | Elf People, after the Council and a rule owner (`OQ-10`) |
| 5 | P-07 Teaching counted nowhere | Nothing directly. Fewer repeat questions might lighten the load; that is untested | Put a cap and a "teach" allowance in the hall's October plan | Bram, who has said no (`BRA-24`) |
| 5 | P-11 Time to work alone not measured | Nothing | Run a hall-level measurement design that follows no elf | Works Council first, then Saga and Bram |
| 5 | P-12 Retiring know-how | Evidence only: a lane board shows that no station-setup page holds setup content | Roster covered off-season bench conversations for volunteers | Bram, after the Council |
| 10 | P-08 Peer translation | **First step, in the demo:** a language line on every card. Later, a checked translation, never of hazard text | Name a reader for each language (`OQ-33`) | Not named |
| 10 | P-09 Early leavers not heard | Nothing | Callers tick fixed reasons; hearing elves between seasons is not addressed | Saga |
| 12 | P-01 Late headcount | Nothing | Halls send a provisional headcount May to August | Bram, with Elf People |
| 12 | P-13 No owner outside the halls | Nothing | Each non-hall unit writes down who owns a newcomer's first weeks | Saga, then each unit head |
| 12 | P-15 LISTA know-how | Nothing | A tested handover after the freeze | Pip |
| 15 | P-14 Who logs a reject | Evidence only: prints the three conflicting routes on a sheet marked "not for the bench" | See the route done at the station | Bram |

In short:
- **The app handles directly:** most of P-05, half of P-06 and the first step of P-08.
- **The app only shows evidence for:** P-02, P-12 and P-14.
- **Left entirely to NPE's people:** the other ten.

Of the four most severe problems, two (P-04 and P-10) rest entirely on people and process. Process answers are a fair way to handle problems that are about who decides. Their weakness is that the documents give those rows one line each (findings 3 and 5).

## How the problems were ranked

[`../knowledge/problems.md`](../knowledge/problems.md) does not rank on purpose: Santa declined to (`SAN-05`, `SAN-07`). This order is one agent's proposal for the team to change.

Each problem scores 1 to 3 on three criteria, for a total from 3 to 9:
- **Harm:** 3 for safety or elves leaving, 2 for lost time or output, 1 for unmeasured.
- **Reach:** 3 for most seasonal elves or every arrival in a hall, 2 for thousands or one group, 1 for one hall or not seasonal elves.
- **Target:** fit to brief §9, with safety first (`SAN-11`). 3 directly, 2 indirectly, 1 not at all.

**Evidence** is the grade of the problem's core claim in `problems.md`, shown beside the score and not added to it.
- **Strong:** an organisers' document, Repeated, or Two people.
- **Medium:** Once alone, or Group only with sample support.
- **Weak:** Group only where the question carried the answer, or Unknown.

**How stable the order is.** If harm counts double, the top four stay the same. If the score is multiplied by evidence strength, P-10 falls to tenth, because "no review" is Group only (`SAG-24`).

## Coverage, problem by problem

**Thorough** means the documents argue the problem and its answer. **One row** means it appears only in the business statement's table. In the Type column, A means agreement.

| Tier | Problem | Harm | Reach | Target | Score | Evidence | Where the two documents treat it | Type in the business statement | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | P-06 Stale cards, no owner | 3 | 3 | 3 | 9 | Strong | Business statement lines 16, 30, 40 and 77; technical overview step 8 and test 10 | Not addressed | **Undersold** (finding 2) |
| 1 | P-04 First shift | 3 | 3 | 3 | 9 | Strong | One row, line 75; absent from the technical overview | A, to Bram and hall leads | **Thin** (finding 3) |
| 1 | P-05 Repeat questions to the veteran | 2 | 3 | 3 | 8 | Strong | Most of both documents | Built in part | Thorough |
| 1 | P-10 No incident review | 3 | 2 | 3 | 8 | Medium | One row, line 85 | A, to Saga | **Thin** (finding 5) |
| 2 | P-02 Classroom; returners repeat it | 2 | 3 | 2 | 7 | Strong | One row, line 73; course-check screen as evidence | A, to Saga | One row |
| 2 | P-03 Returners placed away from their hall | 2 | 2 | 3 | 7 | Strong | One row, line 74 | Designed | One row; target link missing (finding 4) |
| 2 | P-07 Teaching counted nowhere | 2 | 2 | 3 | 7 | Strong | One row, line 79 | A, to Bram ("his answer today is no") | **Asks against a refusal** (finding 6) |
| 2 | P-11 Time to work alone not measured | 1 | 3 | 3 | 7 | Strong | Line 50, a paragraph | Designed | Thorough |
| 2 | P-12 Retiring know-how | 2 | 2 | 3 | 7 | Strong | One row, line 80; lane board as evidence | A, to Bram | One row; target link missing (finding 4) |
| 2 | P-08 Peer translation | 2 | 2 | 2 | 6 | Strong | One row, line 78; language line on cards | Designed | One row |
| 2 | P-09 Early leavers not heard | 2 | 2 | 2 | 6 | Medium | One row, line 84 | A, to Saga; half not addressed | One row |
| 3 | P-01 Late headcount | 1 | 2 | 2 | 5 | Strong | One row, line 72 | A, to Bram | Enough for tier 3 |
| 3 | P-13 No owner outside the halls | 1 | 2 | 2 | 5 | Weak | One row, line 81 | A, to Saga | Enough for tier 3 |
| 3 | P-15 LISTA know-how | 2 | 1 | 2 | 5 | Strong | One row, line 83 | A, to Pip | Enough for tier 3 |
| 3 | P-14 Who logs a reject | 1 | 1 | 2 | 4 | Weak | One row, line 82; evidence sheet in the demo | A, to Bram | Enough for tier 3 |

Why the tier-1 scores:
- **P-06:** a stale card led to a wrong setup caught before harm (`HAL-11`, his account alone), and nobody checks cards (`HAL-24`, `BRA-41`).
- **P-04:** "I didn't know what I was supposed to do" is among the reasons Elf People hears most from early leavers (`SAG-05`, one review, an unchosen sample). It touches every arrival in a hall.
- **P-05:** veterans' time, and elves who wait or guess on night shifts (`HAL-03`, `HAL-10`).
- **P-10:** incidents fall mostly on elves in their first weeks (`SAG-08`, unchecked; `DAT-12`), and safety comes first (`SAN-11`).

## Findings

**1. The business statement never says why P-05 comes first.**
- Lines 14 to 34 argue for the three bench questions but never compare them with the other problems.
- Some of their supporting evidence belongs to P-04. Line 28 cites the early leavers' "I didn't know what I was supposed to do" (`SAG-05`), which `problems.md` files under P-04 and P-09.
- The same line says the bench phrases are named by 9.1% of respondents and are not more common in the halls (SD-43 to SD-45). The P-04 row then shows a larger first-season gap: 28.1% against 17.0% (SD-56, line 75).
- The technical overview admits that trays is the least-named phrase (risk, line 171).

A reader can fairly ask why the slice took the smaller, less hall-specific need.

*Fix:* add two or three sentences giving the reason. The documents already hold the parts:
- Paper can carry these answers (`HAL-38`, `HAL-47`).
- A wrong card is a safety risk (`HAL-11`, `SAN-11`).
- A confirm-and-print path that will not print an unchecked line is what any first-morning sheet would also need.

**2. P-06 is typed "Not addressed", but the demo addresses half of it.**
- Line 42 ends the demo at 0 confirmed on purpose: "the tool withdraws its own answer when the shelf moves instead of leaving a stale card up".
- Technical overview step 8 prints an interim card and sends a take-down alert to both card spots, and test 10 checks it.
- That is the "out-of-date guidance stays in use" half of P-06. Only "who holds the role" is unanswered (`OQ-32`).

*Fix:* split row 77 into two answers:
- **Keeping a card from staying wrong:** built in part. Unowned pages are counted and conflicts are shown on the delivered rows; withdrawal is shown on stage.
- **Who holds the role:** not addressed, or an agreement proposed to Mrs. Claus after the Night. She said a gap between departments would land on her desk and listed what she would need to decide (`MRS-01`, `MRS-02`). She was heard only in a group, and the route to her is unconfirmed (`HST-04`).

Then say once that P-06 is the first decision NPE must take. Line 30 already says printing waits on it, and the P-04 sheet would too.

**3. P-04 is one row with nothing behind it.**
- Line 75 proposes "one paper first-morning sheet per hall" to Bram and the hall leads.
- Unlike rows 79 and 84, it names no decider's condition, no hand-over and no date.
- The technical overview does not mention it.

What the knowledge base offers for the row:
- Saga wants hall sheets in place by the first Monday after the classroom week (`SAG-35`).
- No route to an elf before the first morning is confirmed, so the sheet has to reach them at the hall (`OQ-42`).
- It must be the same for everyone, optional and unlogged (`EIR-11`, `EIR-13`, `EIR-17`).
- Bram's only related answer is a "maybe" for a short brief to leads (`BRA-37`), and hall leads cannot be interviewed (`OQ-44`).

*Fix, documents only:* add the condition, the timing and the dependency on P-06 to the row.

*Fix, for Thursday:* print a one-hall sheet through the slice's print path. This also gives the demo elf something in hand at the end, instead of an interim card that says "wait" (technical overview step 8).
- The technical overview's cut line already lists the course check and the lane board as the first cuts. That time could fund the sheet.
- The team has not estimated the sheet's hours.

**4. Santa's target is quoted in part.**
- Line 32 gives "a new seasonal elf works without a veteran at their elbow in half today's time, without taking more of the veterans' December".
- Brief §9 also says "and a returning elf from their first day" and "when our long-serving elves retire, what they know shouldn't retire with them".
- Without those two parts, the reader cannot see that P-02 and P-03 (returners) and P-12 (retiring know-how) answer parts of the target.

*Fix:* quote the target in full, and point the returner part to rows P-02 and P-03 and the retirement part to row P-12.

**5. The P-10 row does not show its problem.**
- Line 85's data column gives the concentration of incidents at soldering stations (SD-52). The problem is that nobody reviews incidents or records near misses.
- The answer names no decider's condition and no date.
- The one near miss the document mentions, Halvard's unlogged stale card (line 20, `HAL-11`), is used to argue for P-05 instead.

*Fix:* cite `SAG-24` (no review step or owner, group) and `HAL-11` in the row. Add Saga's condition: aggregates only, small groups suppressed, the Council first (`SAG-42`). Give the timing: after the season.

**6. P-07 asks for what Bram refused.**
- Line 79 proposes a "teach" allowance in the October plan and says "his answer today is no (`BRA-24`)".
- That is honest, but it makes the row a request to reconsider rather than an answer.

*Fix:* say so in the Type column, or narrow the answer to what Bram left open: counts by hall or station and hours January to August (`BRA-24`).

**7. Nothing in the table shows priority.**
- Line 68 orders the rows by an elf's path through the season, which is clear. It does not show which problems matter most.

*Fix:* one sentence naming the four most severe and how each is answered would show the jury that the slice was chosen with the whole list in view.

## What the documents do well

- P-05 is argued end to end: who, why, hypothesis, measure, demo and failure tests.
- P-11, which brief §9 requires, gets a real design paragraph (line 50).
- Limits are stated plainly throughout (lines 90 to 94; technical overview section 7).

## Limits of this review

- The harm, reach and target scores are one agent's judgment from the cited findings. Another reader could score them differently.
- The verdicts judge only what the two files say. The proposals they came from may hold more.
- No new figures were computed.
