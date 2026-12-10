# Session 03 — North Pole, Challenge F (validation round)

- Date: 2026-12-10, 17:06–17:14
- Conversation: https://stakeholder-chat.vercel.app/chat/68a89963-a88d-4abc-afa2-613726fb5122
- Answers used: 30 / 60. This was a short validation round, as agreed, so it stopped early.
- People: Eira Lund (6), Tove Ambersmith (2), Bram Tinselwood (5), Saga Mistel (5), Pip Kettleby (2), Halvard Pine (4), Mira Tallow (2), Edwin Ledgerwood (2), Mrs. Claus (2)
- Operating prompt: `prompt.md`

## 1. Context in

`session-02.md` left 17 challenges. Three working priorities were agreed before this round:
1. **Station knowledge with no owner:** C13 + C4 + C14.
2. **Returners treated as strangers:** C1 + C11 + C10.
3. **Veterans' know-how and teaching invisible:** C8 + C3 + C5.

**Goal of this round:** validation, not discovery.
- Put a plain-language data design for each priority to Eira and record her conditions.
- Find out who could own station cards and revision notices.
- Check what data exists and what blocks it (Saga, Pip).
- Get the floor view (Halvard, Mira).
- Find the approval route (Edwin, Mrs. Claus).

**Framing rule kept:** every recap names its source ("a setup technician told us"). No "you told us" to the same person.

## 2. Transcript (verbatim)

**Q1 (CCC):** Eira, we're the Candy Cane Crew analysts. You've told colleagues the Council reads a design before saying anything. Here is one, about returners: in summer, returners may choose to answer one question, which hall they'd like to return to. Elf People sees the answers. A hall lead sees only 'returning elf, asked for this hall' for elves placed there. Nothing else, no scores, and not answering changes nothing. What would the Council need changed before it could accept that?

> Eira Lund: First, I haven't said the Council reads a design before saying anything. We do require that it sees a design before anything starts, and that is a condition, not a courtesy.
>
> On your proposal: it isn't a measure of learning or readiness. It's a preference question, which is a different matter. Still, I'd have questions before I'd call it acceptable.
>
> "A hall lead sees only 'returning elf, asked for this hall'" is still an individual-level flag attached to a person. I'd need to know what a lead can do with it, and that it can't be used in rehiring, contracts or pay. Elves must be told in plain words that answering or not answering has no effect on either, and that they may say no. And what happens to the answers afterwards? I'd want that stated, not assumed.
>
> I won't tell you today whether the Council says yes. You bring us the full design and we read it.

**Q2 (CCC):** Eira, a second one, about stations: each station card gets a named owner role and a review date, a changed board revision triggers a new card, and anyone can drop an anonymous near-miss note for a station. It records stations and cards, never who reported or who worked there. Does something like that need the Council at all, and if so, what would you look for?

> Eira Lund: Whether it needs the Council depends on what it touches. Cards and stations are equipment, not elves, so a record that only describes stations is not a measure of anyone's work. I'd still want to see it, because I decide that with the design in front of me, not from a description in a meeting.
>
> What I'd look for is whether "anonymous" is true in practice. A near-miss note on one station, in one hall, on one shift, can point at a person without a name on it. I'd want to know what fields are kept, who can read the notes, and whether anyone can be identified by timing or location.
>
> I'd also look at the owner role. A role is fine; a role that quietly becomes one named elf who is blamed when a card is out of date is not. And I'd want it stated that a note is never used to judge an elf, only to fix a station.

**Q3 (CCC):** Eira, a third, about veterans retiring: for each critical station, record how many elves can run it alone, by role, not by name, and let the retiring veteran say when a successor is ready. What in that would worry the Council, and what would you want written into it?

> Eira Lund: Two things worry me. The first is the count. "How many elves can run this station alone" sounds like a role-level number, but in a hall with a handful of setup technicians it's a count of named people. If the number for one station is one or two, everyone in the hall knows who it is. So I'd want a rule about the smallest group it may be reported for, and a statement of who can see it.
>
> The second is the veteran saying when a successor is ready. That is one elf deciding another elf's standing. It is an individual assessment, whatever name you give it. I'd need to know where that judgement is recorded, who reads it, and that it can never feed into a contract, rehiring, pay or a promotion. The successor would also have to know about it and be able to say no.
>
> For the Council, I'd want written down: results shown only at team or hall level, each elf seeing only their own, nothing linked to employment decisions, elves free to decline, and the Council seeing the design before anything starts. As for the retiring veteran, I'd want it clear that he is being asked for his knowledge, not made the judge of his colleagues.

**Q4 (CCC):** Eira, you keep coming back to small groups. Is there a number the Council already uses, for example no result shown for fewer than five or ten elves? If not, who would set it?

> Eira Lund: Not one that I can give you. Nothing in what I've said so far, and nothing I can point to from the Works Council agreement, sets a number for the smallest group. I won't make one up in a meeting.
>
> Who would set it? The Council would, when it reads the design, and I'd expect Elf People in the room, since they hold the data. I'd also want Helga Vinter's view on whether a group that size can still point at a person. But that is a decision for the Council as a body, not something I decide for it across a table.

**Q5 (CCC):** Eira, last one on designs: a returner who finished the course last season would keep the safety video, the Children's Data Charter and payroll, but skip the history and the Hollow tour, and spend that time in their hall instead. Would that change to the classroom days need Council consultation?

> Eira Lund: I can't tell you from here, and I won't guess. The agreement says changes to how shifts are scheduled must be consulted on first. Moving returners' time out of the classroom and into their hall sounds like a change to where they spend their working days, so I would expect the Council to want to see it. Whether it formally counts as scheduling is something we'd decide with the design in front of us.
>
> Two things I'd look at. How does the elf's status get decided? "Finished the course last season" is a record kept about an individual, so I'd want to know who holds it and that it can't be used for anything else. And I'd want to know whether the hall is ready to receive them. If a returner is sent to the hall in place of the classroom and nobody there has time for them, that is not a benefit to the elf.

**Q6 (CCC):** Could we speak with Tove Ambersmith? Tove, we're the Candy Cane Crew analysts. A setup technician and the Head of Workshops both told us nobody checks a station card before it goes up. If the safety steps on a card had to be checked by someone, who in NPE should that be: Quality, the hall, or someone else? And what would stop it today?

> Tove Ambersmith: I can only speak to what Quality owns: product safety, inspections, recalls, and the batch release before any gift leaves the Depot. Station cards in the halls aren't something I've been told is ours, and I can't say who writes them or whether anyone checks them. I'd be guessing.
>
> I won't say who should own that check. Which department carries it is a question about responsibility, and I'm not going to take it on in a meeting. What I can say is that if a card is wrong and an elf gets hurt, I'd want to know about it quickly. As for what stops a check today, I don't know. Nobody has asked Quality to do it, as far as I'm aware.

**Q7 (CCC):** Tove, who decides that a toy's circuit board changes to a new revision: is there a design or engineering team, and who heads it? We've been told the change just turns up at the bench.

> Tove Ambersmith: I don't know. Quality inspects and releases batches, but I haven't been given anything that tells me who decides a board revision, whether there's a design or engineering team, or who would head it. I won't invent a name or a department.
>
> What I can say is that a changed board is something Quality would care about for the batch release. How a revision reaches the bench is not something I can describe.

**Q8 (CCC):** Bram, we're the Candy Cane Crew analysts. Quality told us station cards in the halls aren't theirs and nobody has asked them to check them. If each hall had to name one role responsible for its cards being current, which role would it be, and could that role keep up in October?

> Bram Tinselwood: I'm not going to name a role for you. That's a call about who carries the blame when a card is wrong, and I won't make it in a corridor.
>
> What I can tell you is what October looks like. My veterans are already stretched. Anyone I name as owner has a station to run, new elves at their elbow, and an overtime target on top. Another job on that pile has to come from somewhere, and I get strangers every October as it is.
>
> As for who writes the cards today and who checks them, I don't have that. Halvard would know his own stations better than I do.

**Q9 (CCC):** Bram, in Electronics, 9 of the 14 setup technicians can retire. If you had to pick the three stations you'd least like to lose the know-how for, could you name them today? What makes those three different?

> Bram Tinselwood: Nine of fourteen. I've heard that number, and it isn't a comfortable one. No, I can't name three for you today. I ran Electronics for years, but I haven't stood at those stations for a while, and I'm not going to guess in front of analysts and have it taken as a ranking.
>
> Anything with a Glowbot board on it, I'd worry about. A station that's out of tune can burn a good run or hurt somebody. Which three are the hardest to replace, that's a question for the technicians who set them up. Halvard would have a better answer than me.

**Q10 (CCC):** Bram, you said October leaves no room for another job. Outside the season, say February to August, how busy are your veterans and setup technicians? Is there a stretch where they could spend time on cards or with a successor?

> Bram Tinselwood: February to August is quieter than the season, yes. The halls aren't running three shifts, and there's evergreen production: books, wooden toys, plush. But I won't tell you my veterans are free. I don't have their calendars, and I won't promise you a stretch of their time when I haven't asked them.
>
> Whether a given technician has room for cards or a successor is a question for the technician and the hall. I couldn't give you a number of hours or name a month. And I'd want to know who covers the work they set down.

**Q11 (CCC):** Bram, a veteran in Electronics counts repeat questions from new elves with paper marks. Would your hall leads be able to keep the same kind of hall-level tally in October, just marks against a question, no names, or is that one job too many in the season?

> Bram Tinselwood: I can't tell you yes or no for the hall leads. I haven't asked them, and I won't promise their October for them. Every extra job in that month comes out of someone's hands, and I'm already short of those.
>
> A tally of marks on a sheet is light as jobs go. It still takes a free moment at the bench, and a veteran with six new elves at his elbow doesn't have many of those. If you want to know whether it would fit, ask a lead on the floor, not me in an office.
>
> I'd also want to know who reads the sheet and what it's used for. My halls are measured on overtime and output, and I don't want a tally of questions turning into one more number somebody holds against a hall.

**Q12 (CCC):** Saga, we're the Candy Cane Crew analysts. ElfHR has a previous-hall field for returners. Roughly what share of last season's returner records have it filled in, and could your team count it from ElfHR if asked?

> Saga Mistel: I don't have a share for you. The brief says that field is often empty, but I haven't counted how often, and I won't quote a figure I haven't checked.
>
> The 45% I do know: last season only about 45% of returning elves were placed in the hall or team they'd worked in before. That was worked out for my 2025 review, from the anonymised extract I built. As for counting it, that extract has the previous hall in it, so counting the blanks is something my team could do at team level, anonymised. I can't tell you how long it would take, and in the middle of the season I'd have to look at who has time.

**Q13 (CCC):** Saga, a fourth-season returner told us only the safety video was worth hearing again. Is changing what returners sit through in the classroom, for example keeping safety, the Charter and payroll but dropping the history and the Hollow tour, within Elf People's own power, or does someone else have to agree?

> Saga Mistel: The classroom course is run by Elf People, so the content is mine to look at. I'd be careful with "within my power", though. The three days sit in the first week of October, and the halls plan their October around when their elves are in the classroom.
>
> If returners were released earlier, that changes where they spend their working days. I'd expect the Works Council to want to see it first, because they must be consulted on anything that changes how shifts are scheduled. Whether it formally counts as scheduling, I couldn't say. I'd also want the halls to be ready to receive them, and Bram's side would have a view on that.
>
> On the content itself: the Charter and payroll are things every elf needs, and the history gives people a sense of why we do this. I wouldn't call it wasted time. But I'm open to hearing what returners say they need.

**Q14 (CCC):** Saga, between December and October there's no contact with seasonal elves. Could Elf People send last season's elves one optional message in summer today, using what ElfHR already holds, or is something stopping that?

> Saga Mistel: I can't tell you that it's possible today, because I don't know what contact details ElfHR holds for seasonal elves after their contract ends on 23 December. I haven't checked, and I won't guess.
>
> What I do know is that using family or elf data for a new purpose isn't something I'd do on my own say-so. These are employee records, so I'd want the Works Council to see what the message says and what it asks for. If it asks anything of the elf, like which hall they'd want, I'd want to be clear that answering is optional and has no effect on rehiring.
>
> And the data rules are different for contract data kept past the season. I'd need to look at how long ElfHR keeps it before I could say yes.

**Q15 (CCC):** Pip, we're the Candy Cane Crew analysts. If a small web page were built to sit beside ElfHR, reading a nightly export and never writing back, hosted in the North Pole data centre, how much work and lead time would IT need to stand it up, roughly weeks or months?

> Pip Kettleby: I can't give you weeks or months. I haven't seen a design, I don't know what the export holds or what the page would show, and I won't put a number on something that vague. IT is 38 people, four of them on seasonal contracts, and the season is running, so I'd have to look at who is free before I promised anyone anything.
>
> What I can say is that the rules are clear. Anything that runs beside our systems and doesn't replace them is how we're meant to add things during the season. Data stays in the North Pole data centre. If it touches employee records, I'd expect Elf People and the Works Council to be in the conversation, and Helga Vinter if family data is anywhere near it.
>
> I also don't know what ElfHR can export today or in what shape. That's a question for Saga's team.

**Q16 (CCC):** Saga, ElfHR holds a preferred language for each elf. Could your team share only an aggregate, for example the top languages with counts for last season, smaller ones grouped as 'other', and nothing per person? Who would have to agree?

> Saga Mistel: I know the figure I've seen: about 30% of new seasonal elves say neither English nor German is their first language. That came from the same work for my 2025 review. I haven't looked at a breakdown by language, so I can't tell you what the top languages are or how well the field is filled in.
>
> An aggregate with small languages grouped as "other" and nothing per person fits the kind of team-level, anonymised analysis the Works Council and Elf People have already approved for the extract I built. Whether that approval covers a language count in particular, I'd want to check before I said yes. I'd also want the Council to see what you plan to do with it, and I wouldn't release anything until that was settled. I can't tell you how long it would take, because the season is running and I'd have to see who on my team has time.

**Q17 (CCC):** Pip, Saga told us the previous-hall field in ElfHR is often empty and she can't say where it gets lost. When a returner signs a new contract, does ElfHR copy anything from their last contract, or does every field start blank?

> Pip Kettleby: I don't know. ElfHR is a licensed product that Elf People runs, and I haven't been told how it fills in a new contract for a returner. I won't guess whether it copies anything or starts blank.
>
> What I can tell you is what the company context says: each seasonal contract is a new hire record in ElfHR. Beyond that, how the previous-hall field gets filled is a question for Saga's team, or for whoever configures the product for them.

**Q18 (CCC):** Halvard, we're the Candy Cane Crew analysts. The Head of Workshops told us the setup technicians would know best which Electronics stations are hardest to replace. If you named the three stations whose know-how you'd least like to see walk out, which would they be, and why those?

> Halvard Pine: Hm. That's a question about my own hall, so I'll answer it, but slowly. I won't give you a ranked list across a table, because the stations aren't three separate things to me. Anything with a Glowbot board on it I'd put first. Those boards have had revisions, and a station set for one revision will quietly ruin a run on the next. You hear it when it's off, and you can't write that down.
>
> For the other two, I'd rather walk you to the stations than name them from a chair. Ask me about a day at one and I'll tell you what goes wrong there.

**Q19 (CCC):** Halvard, if someone stood beside you to learn a station, how would you yourself know they were ready to run it alone? And would you be comfortable being the one asked to say so?

> Halvard Pine: I'd know by the sound. When they stop looking at me and start listening to the station, that's the start of it. Then I'd watch them catch a mistake before it reaches the board, and tell me what they heard. A good one will say "that's off" before I do. I can't put it on a form.
>
> Being the one asked to say so, no, I'm not comfortable with that. Telling an elf "I think you're ready" at my bench is one thing. Having it written down where the hall reads it and it follows them around is another. That's a judgement about a person, and I've watched people get hurt by one line on a page. If it's my say, I'd want to know who reads it and what it's used for.

**Q20 (CCC):** Halvard, outside the season, between February and August, is there time when you could stand someone at those stations or go through your cards, or is the year just as full then?

> Halvard Pine: It's quieter, yes. No three shifts, no six new elves at once, and the evergreen work doesn't run the Electronics stations the way the Glowbot does in the season. But I couldn't tell you how many hours I'd have. I haven't counted them, and I wouldn't promise a month I haven't looked at.
>
> Whether I'd be asked to stand someone at a station is another matter. If it's my job and somebody covers what I set down, I'm glad to do it. If it's one more thing on top, it won't get done properly, and a rushed teaching is worse than none.

**Q21 (CCC):** Mira, we're the Candy Cane Crew analysts. Think of your first morning in Assembly & Wrapping this year. What is the one thing the lead could have known about you before you walked in that would have made the biggest difference?

> Mira Tallow: That I'd done this before. Three seasons in Woodcraft, and on my first morning in Assembly & Wrapping I was handed the same welcome as someone who'd never held a tool. Nobody in the hall knew, and I had to keep saying "I know how this works, just not here."
>
> The second thing would be what language I'm happiest in. My first language isn't English, and when I'm lost I'd rather be told in my own, but nobody asked. I ended up translating for newer ones myself, which is fine, but it's not the same as being planned for.
>
> If the lead had only known the first thing, I'd have started that day instead of spending the first few days proving it.

**Q22 (CCC):** Mira, if someone from NPE got in touch with you in summer, between seasons, how would you want to be reached, and what would you actually tell them if they asked how this season went?

> Mira Tallow: Honestly, a plain message to the phone or the email I gave when I signed, short, in simple words. If it comes in English only, I'd read it, but I'd answer faster if there was a line in my own language. And I'd want it to say straight away that I don't have to reply and that answering changes nothing about whether I'm taken back. Otherwise people wonder.
>
> What would I tell them? That the first days in a new hall were the hardest part, because I was treated like I'd never done this and nobody knew I had. That I sat through the same three days again, and only the safety video felt worth hearing twice. And that some friends left in their second week, and I think they never really knew what they were meant to be doing.
>
> I'd tell them all that happily, if I knew who was reading it and that it wouldn't be pinned on my name.

**Q23 (CCC):** Saga, you mentioned an extract already approved by Elf People and the Works Council for team-level, anonymised analysis. What does that extract contain, who was it built for, and could our team work from it?

> Saga Mistel: I built it for my 2025 review, for Elf People's own use. It's anonymised, with no names: department, hall or team, seasons worked, previous hall, contract dates, whether the elf left early, and which course they attended. Elf People and the Works Council approved it for team-level analysis. The exit survey comments are approved too, but only in anonymised form.
>
> Whether your team can work from it, I can't say off the cuff. The approval covers team-level analysis, so I'd want to be clear about what you'd do with it and keep it at team level, nothing per person. I'd also want the Council to see what you plan to do. As for how soon, the season is running and I'd have to see who on my team has time.

**Q24 (CCC):** Could we speak with Edwin Ledgerwood? Edwin, we're the Candy Cane Crew analysts. Santa told us spend over €50,000 goes through you. For something smaller, for example a simple web tool that runs beside existing systems, who approves it, and what would a proposal have to show you to get a yes?

> Edwin Ledgerwood: Under €50,000, it doesn't come to me. That is the line: new spending over €50,000 needs my approval, and over €500,000 needs Santa's. Below that, I don't have a rule to quote you on who signs, and I won't invent one. Whoever owns the budget it comes out of would decide, I'd assume, but I can't tell you who that would be for your case.
>
> As for what I'd want to see if it did reach me: what it costs in total, not just the first build, and what it replaces or saves. I'd also want to know who pays for it next year. I can't tell you what would make it a yes before I've seen the numbers.

**Q25 (CCC):** Edwin, the Head of Workshops estimates veterans lose about 30% of their output in October while new elves shadow them, and December brings about 410,000 overtime hours. Has finance ever put a cost on either, or linked the two?

> Edwin Ledgerwood: Not that I can point to. I haven't seen a figure from Finance for veterans' lost output in October, and I haven't seen anyone link it to the December overtime. The 410,000 hours are in ElfHR, and the 30% is Bram's estimate, as far as I know. Neither has a cost attached on my side.
>
> I could put a rate on overtime hours if someone gave me the mix of who worked them, but I won't give you a euro figure from a number and a guess. And I'd say plainly that a link between the two is a claim, not something Finance has checked.

**Q26 (CCC):** Bram, Elf People and the Works Council both said that if returners spent less time in the classroom, the hall would have to be ready to receive them. If a returner arrived at their hall a day earlier than today, who in the hall would meet them, and is there anything for them to do before the new elves arrive?

> Bram Tinselwood: Nobody is assigned to meet them today. A returner who walks in a day early would find the hall lead and whoever is already on the floor, and that's the veterans, who are setting up for the season. I haven't planned a first day for returners, because today they're in the classroom with everyone else.
>
> As for work before the new elves arrive, I can't promise you a list. There's setup, and there are stations to get ready, but whether a returner could be put on that depends on the hall and on whether they're in the hall they know. Half of mine, I'm told, are in someone else's. I'd want to know who covers the veteran's time if he's the one meeting them, and I'm not saying yes before I've asked my hall leads.

**Q27 (CCC):** Could we speak with Mrs. Claus? Mrs. Claus, we're the Candy Cane Crew analysts. Quality, the Head of Workshops and a setup technician each told us station cards and board revision notices in the halls belong to nobody in particular. When something falls between departments like that, who in NPE decides whose job it is?

> Mrs. Claus: Most departments report to me, so a gap between them would normally land on my desk. Finance, IT and Data Protection report to Santa instead. But I don't have a rule to quote you for settling whose job something is, and I won't invent one. Nobody has brought me station cards or board revision notices as an open question, so I can't tell you who writes them, checks them or owns them today.
>
> I also won't decide it across a table with the details missing. Ownership is a decision I'd make after hearing from the people who carry the work, and in the middle of the season I'm not going to add to anyone's load on a guess.

**Q28 (CCC):** Mrs. Claus, you said you'd decide ownership after hearing from the people who carry the work. What would you need brought to you to decide who owns station cards and revision notices, and when in the year would you want it?

> Mrs. Claus: I'd want to know who writes the cards and notices today, who reads them at the bench, and what has gone wrong when one was out of date. I'd want to hear it from the halls and from Quality, not only from one side. And I'd want to know what the owner would have to give up to carry it, because Bram's people are stretched in the season.
>
> On timing, I won't take it in the middle of this season. After the Night, once the retrospective has happened, is when I'd have room to look at it. I can't give you a date for a decision, and I won't promise one before I've seen what is brought to me.

**Q29 (CCC):** Halvard, in your hall, if someone had to keep the station cards current and swap them when a revision changes, who should that be, and what would they need to do it properly?

> Halvard Pine: Who it should be, I won't name from a chair. That's a question about who carries the blame when a card is wrong, and it isn't mine to hand out. I can tell you what they'd need to do it properly.
>
> They'd need to have stood at the station. Someone who's heard the board run wrong knows what a card has to warn about, and someone who has only read about it doesn't. They'd also need to be told when a revision changes. Today the new board just turns up at the bench, and you find out when the station sounds off.
>
> And they'd need the time. A card swapped in a hurry in October is worse than the old one. If it's one more thing on top of six new elves at the elbow, it won't be done right.

**Q30 (CCC):** Eira, a setup technician told us he would not be comfortable having his judgement of a successor written down where the hall can read it. Suppose readiness stayed a conversation between the veteran and the successor, and the only record were, per critical station, whether two or more people can run it, shown only above a minimum group size. Does that address the Council's concern, or is something still missing?

> Eira Lund: It moves in the right direction, because the judgement stays between two people and isn't written down where the hall reads it. I won't tell you it addresses the Council's concern. The Council says that after it has read the design.
>
> What I'd still look at is the record itself. "Two or more people can run this station" is a count, and the count only means something if someone decides when a person is counted. If that decision is the veteran's word, then his judgement has been written down after all, just as a number. I'd want to know who sets the yes or the no and where it is kept.
>
> The minimum group size is still open. Nobody has set one, and the Council would have to set it. In a small hall, even "two or more" can point at named elves.
>
> I'd also want it stated that the successor knows the conversation exists and can decline. And that the figure never reaches a contract, rehiring, pay or a promotion.

## 3. Validation results per priority

### Priority 1 — Station knowledge with no owner (C13 + C4 + C14)
| Check | Result |
|---|---|
| Problem confirmed | Yes. Nobody claims the cards or the revision notices: Tove (Q6), Bram (Q8), Halvard (Q29) and Mrs. Claus (Q27). Nobody knows where revisions come from (Tove Q7). |
| Works Council | **Lowest risk of the three.** "Cards and stations are equipment, not elves" (Eira Q2). The Council still wants to see the design. Conditions: near-miss notes must be truly anonymous (no identification by timing or location), restricted readers, an owner *role* that never becomes a blamed person, and notes used only to fix stations. |
| Owner | **Open.** The decision belongs to Mrs. Claus, after the Night and the retrospective. She wants evidence from the halls *and* Quality: who writes and reads cards today, what went wrong when a card was stale, and what the owner gives up (Q28). |
| What an owner needs | Has stood at the station, is told when a revision changes, and has protected time, not October overload (Halvard Q29). |
| Where to start | Glowbot board stations in Electronics: "a station set for one revision will quietly ruin a run on the next" (Halvard Q18; Bram Q9). |
| Verdict | **Keep as #1.** It's feasible and needs no personal data. The deliverable for Gate 1 is the evidence pack Mrs. Claus asked for plus a pilot on the Glowbot stations. |

### Priority 2 — Returners treated as strangers (C1 + C11 + C10)
| Check | Result |
|---|---|
| Problem confirmed | Yes. Mira (Q21): the one thing the lead needed to know was "that I'd done this before". Second was language. Bram (Q26): "Nobody is assigned to meet them today." |
| Data | **Found.** Saga's anonymised 2025-review extract, already approved by Elf People and the Council for team-level analysis. It has department and hall, seasons, previous hall, contract dates, left early and course attended, plus anonymised exit survey comments (Q23). The 45% figure came from it (Q12). Access needs Saga's agreement and a plan shown to the Council. |
| Works Council | **Preference question:** not a measure of the elf, but the flag a lead sees is still individual-level. Conditions (Q1): state what a lead can do with it, no use in rehiring, contracts or pay, a plain-words opt-out, and say what happens to the answers. **Shorter classroom for returners:** probably a scheduling change, so it needs consultation. "Finished the course last season" is an individual record (Q5; Saga Q13 agrees). |
| Blockers | Halls aren't ready to receive returners early (Bram Q26). Saga doesn't know whether ElfHR keeps contact data after 23 December (Q14). Nobody knows how the previous-hall field is carried over (Pip Q17). |
| Elf view | Mira would answer a short summer message, in simple words with a line in her own language, if it says replying is optional and changes nothing (Q22). |
| Verdict | **Keep as #2.** It's the strongest on data, and can be quantified now from an approved extract. It's Council-heavy, so design the elf-facing parts as optional and preference-only. |

### Priority 3 — Veterans' know-how and teaching invisible (C8 + C3 + C5)
| Check | Result |
|---|---|
| Problem confirmed | Yes. 9 of 14 can retire. Glowbot stations are the worry (Bram Q9, Halvard Q18). Readiness is judged "by the sound" and "I can't put it on a form" (Halvard Q19). |
| Works Council | **Highest risk.** A veteran's sign-off is "an individual assessment, whatever name you give it" (Eira Q3). Halvard refuses to have his judgement written down (Q19). A revised design (keep readiness verbal, record only "2 or more can run this station") "moves in the right direction", but the count still encodes the judgement, and the Council must set a minimum group size, which doesn't exist yet (Q4, Q30). |
| Time | February–August is quieter (evergreen production), but only works "if it's my job and somebody covers what I set down" (Halvard Q20; Bram Q10). |
| Money | Finance has no cost for the 30% or the overtime link. "a link between the two is a claim" (Edwin Q25). Edwin could price overtime if given the mix of who worked it. |
| C5 tally | Light work, but the hall leads haven't been asked. Bram won't let it become "one more number somebody holds against a hall" (Q11). |
| Verdict | **Keep, but reshape.** Frame it as off-season, rostered knowledge-transfer time per critical station (C3 + C8), with *no* individual readiness record. The measure is station-level and set by the Council, not by the veteran. Weakest of the three on constraints. |

### Conflict to resolve
Santa's proof for #3 is that the veteran confirms the successor (session 02, Q60). Eira and Halvard reject any **recorded** veteran judgement. The proposal: the confirmation stays a conversation, and the evidence Santa gets is qualitative (asking veterans and successors in December), not a stored field.

## 4. Register of challenges (running)

No new challenges were opened. This was a validation round. The table shows the changes since session 02.

| # | Challenge | Confidence | Change this round |
|---|---|---|---|
| C1 | Returners rostered as strangers | High | + approved extract can quantify it (Saga Q12, Q23); Mira Q21 |
| C3 | Veteran teaching time invisible | High | + no Finance cost (Edwin Q25); off-season window (Bram Q10, Halvard Q20) |
| C4 | Station knowledge stale and unreachable | High | — |
| C5 | Same repeat questions every October | High | hall-lead tally untested (Bram Q11) |
| C8 | Retiring veterans, no successors | High | + Glowbot stations named; readiness can't be recorded (Eira Q3, Q30; Halvard Q19) |
| C10 | Roster PDF tells the hall nothing | Medium-high | + Eira's conditions for a preference flag (Q1) |
| C11 | Returners repeat the full course | High | + content is Elf People's; release from classroom likely needs consultation (Saga Q13, Eira Q5); hall not ready (Bram Q26) |
| C12 | No seasonal voice between seasons | Medium-high | + Mira would answer (Q22); data retention after 23 December unknown (Saga Q14) |
| C13 | No owner or change control for station instructions | High | + Mrs. Claus is the decision route, after the Night (Q27, Q28); revision origin still unknown (Tove Q7) |
| C14 | Incidents and near misses not learned from | High | + anonymity conditions for near-miss notes (Eira Q2) |

C2, C6, C7, C9 and C15–C17 are unchanged from `session-02.md`.

## 5. Open questions and leads
- **Get Saga's 2025-review extract.** It's the quickest route to numbers for Gate 1. Next step: write a one-page team-level analysis plan for Saga and the Council.
- **Minimum group size:** not set. The Council sets it with Elf People and Helga.
- **ElfHR:** does it keep seasonal contact data after 23 December, and how is previous hall carried over? Pip and Saga don't know. It's the ElfHR configuration owner's question.
- **Board revisions:** who decides them? Unknown to Tove, Bram and Halvard. It's still the biggest gap in #1.
- **Budget owner under €50,000:** unknown (Edwin Q24). It's probably Mrs. Claus's departments or Workshops.
- **Hall leads haven't been heard directly.** Bram defers to them twice (Q11, Q26), but leads aren't on offer in the chat.

## 6. Next plan
1. Stop interviewing for now. The top 3 are validated, and the remaining gaps are documents and decisions, not discovery.
2. Write the Gate 1 pack for each priority: the problem, evidence, Council conditions met, the decision owner and the measure.
   - **#1:** the evidence pack Mrs. Claus asked for, plus a Glowbot pilot.
   - **#2:** numbers from Saga's extract, plus an optional summer preference design.
   - **#3:** off-season rostered transfer time per critical station, with no individual record.
3. Optional short round (about 10 answers), only if needed:
   - Saga: the extract access route.
   - Eira: a reaction to a written one-page design.
   - Halvard: walk through the Glowbot station failure modes.
