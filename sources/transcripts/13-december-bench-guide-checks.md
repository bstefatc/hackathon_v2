# Bench Guide design checks and open-question follow-ups, 13 December 2026 (verbatim)

Source: https://stakeholder-chat.vercel.app/chat, captured 2026-12-13 after reloading each `/chat/<id>` URL. Four solo conversations run at 11:30–11:35 Kyiv (`HAL-9`, `BRA-8`, `EIR-10`, `SAG-8`). Shared descriptions shown in `HAL-9` T02 and `EIR-10` T01 are recorded verbatim in [`bench-guide-checks-description.md`](bench-guide-checks-description.md).

Contents:
1. Halvard Pine: card vs. whiteboard vs. spreadsheet (`OQ-21`) and Stop Card / numbered-slip withdrawal stress test (8a4f9006) (session `HAL-9`)
2. Bram Tinselwood: observed October wrong-card handoff across stations and incoming shifts (ccda62a9) (session `BRA-8`)
3. Eira Lund: IT security login vs. role-only app split, universal walk/change list, and Council review time/cost (`OQ-52`) (86a028d9) (session `EIR-10`)
4. Saga Mistel: late starters in the 98% completion figure (`OQ-08`) and early-leaver replacement cost (`OQ-07`) (b7a9b68d) (session `SAG-8`)

---

## 1. Halvard Pine: card vs. whiteboard vs. spreadsheet (`OQ-21`) and Stop Card / numbered-slip withdrawal stress test (8a4f9006)

- Session `HAL-9`, 2026-12-13, 11:30 to 11:31. Conversation: https://stakeholder-chat.vercel.app/chat/8a4f9006-70a6-4962-8d7f-6d8d185b965a
- Answer `T01` is the reply to `Q1` below; `T02` to `Q2`. Times are Kyiv time as the chat shows them.
- Chat counter at capture: Turn 2 of 80 · 58 until we suggest a fresh one

**Q1 (CCC, 11:30):** Could we speak with Halvard Pine? Halvard, we're the Candy Cane Crew. If someone walked your stations after the season and set each card beside the whiteboard and the hall's spreadsheet, what would they find, and which of the three would they trust?

> Halvard Pine: (wipes his hands on a rag) They'd find the cards say one thing, the whiteboard says what changed last Tuesday, and the spreadsheet says what somebody meant to write down in October. The cards are mostly right, because I made them and I laminate them when a board changes. The whiteboard's right today and wrong next week. The spreadsheet I'd check against the station itself. If you want to know which one to trust, ask me about a particular station and I'll tell you what I'd go by. And in the end I trust my ears over any of them.
>
> (11:30)

**Q2 (CCC, 11:31):** Suppose behind every laminated station card hook there is a permanent Stop Card that stays visible whenever a card is pulled, saying the guidance is withdrawn and to find the duty setup lead. Beside the bench sits a two-part numbered paper slip with no names — only station, spot, card serial, and reason — so a technician can pull a wrong card immediately, keep the stub, and drop the slip at the hall office. The office tool then prints a take-down list of every registered physical copy serial across hooks and spares and blocks any new edition until every copy is ticked back in. Where would this withdrawal routine break on a busy October shift or between day and night shifts on your row?

> Halvard Pine: (turns a card over in his fingers) First, nobody has numbered those cards. I laminate them, I don't register them, so there's no list of copies to tick off. Spares live in drawers, in someone's apron, and a few walk off to the next row and don't come back.
>
> On a busy October shift, nobody stops to fill in a slip with six new elves at their elbow. They'll pull the card, say "that's wrong" out loud, and carry on. If the Stop Card's up and the duty setup lead is me, I'm at another station with my hands in a board. The elf stands there waiting, or guesses.
>
> Between shifts, the night crew comes in, sees an empty hook, and has no idea why. The slip's in a tray at the hall office, and nobody reads that tray until morning. And blocking a new edition till every copy's ticked in? I'd have a corrected card on the wall in ten minutes and a drawer of old ones for a week. A station that's wrong is wrong now, not when the paperwork clears.
>
> (11:31)

---

## 2. Bram Tinselwood: observed October wrong-card handoff across stations and incoming shifts (ccda62a9)

- Session `BRA-8`, 2026-12-13, 11:32. Conversation: https://stakeholder-chat.vercel.app/chat/ccda62a9-2275-46ac-96a4-cad4d6000058
- Answer `T01` is the reply to `Q1` below. Times are Kyiv time as the chat shows them.
- Chat counter at capture: Turn 1 of 80 · 59 until we suggest a fresh one

**Q1 (CCC, 11:32):** Could we speak with Bram Tinselwood? Bram, we're the Candy Cane Crew. The last time guidance at a station was found to be wrong during an October shift, how did people at the other affected stations find out, and what happened on the incoming shift?

> Bram Tinselwood: Hm. That's a specific one, and I don't have a specific case for you. Nothing in my head about a card or instruction being wrong across stations in October, and I'm not going to make one up. What I can tell you is how word travels in my halls: through the leads and the veterans, person to person, and the hall spreadsheets. Whether it reached every station on the incoming shift, I couldn't swear to. You'd want the hall leads or a setup technician like Halvard for the floor side.
>
> (11:32)

---

## 3. Eira Lund: IT security login vs. role-only app split, universal walk/change list, and Council review time/cost (`OQ-52`) (86a028d9)

- Session `EIR-10`, 2026-12-13, 11:33. Conversation: https://stakeholder-chat.vercel.app/chat/86a028d9-3cfc-4b3f-9ffe-745a489053b2
- Answer `T01` is the reply to `Q1` below; `T02` to `Q2`. Times are Kyiv time as the chat shows them.
- Chat counter at capture: Turn 2 of 80 · 58 until we suggest a fresh one

**Q1 (CCC, 11:33):** Could we speak with Eira Lund? Eira, we're the Candy Cane Crew. Suppose a small internal hall-office app for station cards holds only station and spot codes, card versions, copy serials, ISO weeks, and a hall role code — never elf names, shift timestamps, or learner records. Because IT security requires knowing who signed in, staff sign in with individual NPE accounts at the door, with access logs held separately by IT for security only and never shown in the app or to hall leads. Separately, at the bench, both the full first-hour walk and a list of what changed since last season are open to every elf, with nothing written down about who is a returner. Where in that split between IT security logins and a role-only app could someone still be identified or tracked, what would the Council need written down, and does offering both the full walk and a change list to everyone without recording returner status raise any concern?

> Eira Lund: Thank you for describing it precisely. I'll answer as the Council would see it.
>
> Where someone could still be identified or tracked: the individual login is the weak point. Your app holds no names, but IT holds the access log, and a log of who signed in at which door and when is, in effect, a record of who was where on which shift. Today it's "for security only." Nobody can see that promise on paper, and "never shown to hall leads" is a promise, not a safeguard. There's also a second route. A hall of eight elves, a hall role code and an ISO week can point to one person even with no name attached. Small groups are a problem. And if card versions or copy serials are tied to a station that one elf uses, that is also a trail.
>
> What the Council would want written down:
>
>
> Who may access the IT logs, for what purpose, and for how long they are kept.
>
> That the logs are never joined with the app data, and never used for rostering, performance, contracts or rehiring.
>
> That any request to use them for another purpose comes to the Council first.
>
> The smallest group size at which anything is reported, so that a role in a small hall isn't a single person.
>
> That the Council sees the design before it starts.
>
>
> On offering both the full walk and the change list to everyone without recording who is a returner: I don't see a concern in that. Nothing is recorded about the elf, and nobody is sorted into a category. Offering the same to all of them and letting each choose is the sort of thing we'd accept. I'd still want it written down that nobody is required to use either, and that nothing about who used them is kept.
>
> This is my view on what you've described, and the Council would still want to read the actual design.
>
> (11:33)

**Q2 (CCC, 11:33):** Separately, Eira: when the Council reads a written design and gives its view, how much time does that take from Council members and from the people who bring it, and does any cost fall on anyone?

> Eira Lund: I can't give you a number, because it isn't something I've measured, and nothing in front of me sets a standard turnaround. I won't invent one. The Council members are elected elves with their own halls and shifts, so the reading is done around the work, and in December it is harder than at other times.
>
> What I can say is that a short, clear design gets read faster than a long one. The people who bring it should expect to sit down with us and answer questions, not just hand over a document. As for cost, I don't know of a charge or a budget line for Council time. Whether any cost falls on a hall or on Elf People when members are released to read, I couldn't tell you.
>
> (11:33)

---

## 4. Saga Mistel: late starters in the 98% completion figure (`OQ-08`) and early-leaver replacement cost (`OQ-07`) (b7a9b68d)

- Session `SAG-8`, 2026-12-13, 11:34 to 11:35. Conversation: https://stakeholder-chat.vercel.app/chat/b7a9b68d-9acc-462e-802f-7ec32ce51424
- Answer `T01` is the reply to `Q1` below; `T02` to `Q2`. Times are Kyiv time as the chat shows them.
- Chat counter at capture: Turn 2 of 80 · 58 until we suggest a fresh one

**Q1 (CCC, 11:34):** Could we speak with Saga Mistel? Saga, we're the Candy Cane Crew. The onboarding completion figure counts elves who attended the whole classroom course. How are the elves who signed late and got the shorter course counted in it?

> Saga Mistel: Nice to meet you, Candy Cane Crew. The 98% counts elves who attended all three days, so the late starters on the one-day version aren't in that figure in the way you'd think. I'd have to check how ElfHR flags them, and I don't want to guess at a number. What I can say is that there are a good few of them, around nine hundred last season, who signed after 1 October and started mid-October, after the classroom week. They're real people who still got a proper welcome, just a shorter one.
>
> (11:34)

**Q2 (CCC, 11:35):** When a new seasonal elf leaves in their first weeks, is the place filled, and what does filling it, or leaving it empty, cost Elf People or the hall?

> Saga Mistel: I can tell you how many leave, but not what happens to each place. About 14% of new seasonal elves leave in their first three weeks. We phone around a third of them, and the top reasons are "I didn't know what I was supposed to do" and "I felt I was in the way."
>
> Whether a hall refills the place is the hall's call, and I don't have a figure for what it costs us or them. You'd have to ask Bram how the halls cope with a gap.
>
> (11:35)
