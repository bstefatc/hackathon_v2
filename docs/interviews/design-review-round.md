# Design-review round (draft, not sent)

Status: draft for the team to check. Nothing here has been sent to the stakeholder chat.

The earlier rounds asked stakeholders for facts. This round shows them the proposal and asks what is wrong with it. The first two interviews of this kind, with Pip and Eira on 11 December, each returned concrete conditions (`PIP-15`, `PIP-16`, `EIR-17` to `EIR-20`). [Session index](session-index.md#phone-channel-checks) · [Claim ledger](../../evidence/claim-ledger.csv)

The discovery protocol says never to propose solutions to stakeholders. That rule kept the fact-finding neutral. This round departs from it on purpose, so its answers are recorded as reactions to one stated design and not as facts about NPE. [Discovery protocol](../../findings/prompt.md)

## The description every person gets

Change this paragraph to match what the team decides to build before anything is sent. Every person gets the same words.

> Here is what we are thinking of proposing. Each hall keeps a short list of the questions its newcomers ask every October. Each question gets either an answer that someone in the hall has confirmed and dated, or the line "ask the setup lead". Every newcomer gets that list on paper on their first morning, in a language they read, and the same answers hang as cards at the bench. Veterans give the answers outside the season, as counted work. An AI model drafts the wording and the translations, and a person confirms every line before it is printed. When something changes on the floor, the hall withdraws the answer and gets a list of the cards to take down. Nothing is recorded about any elf.

## Who gets asked, and what

Each person gets a new conversation of their own. The first message is the opening line, the description above and the first question. The second question is a default. Replace it if the first answer raises something more useful.

| Person | First question | Default second question | What the answer could change |
| --- | --- | --- | --- |
| **Halvard Pine**, senior setup technician | Think of your row last October. Where would this have gone wrong? And what would you need before you would give your answers to it? | Which of the questions you hear every October would you never put on a card, and why? | The hypothesis that the common questions are routine, and the dependency on veterans' counted time (business statement, sections 3 and 5). |
| **Bram Tinselwood**, head of Workshops | Picture this in one of your halls next October. What would make you stop it? And what would it have to show you by December for you to want it in a second hall? | The proposal needs one role in the hall that confirms each answer and takes old cards down. What would that role have to be given for the job to get done? | The confirming role and the pilot measures (business statement, sections 4 and 5). |
| **Mira Tallow**, seasonal elf | Think of your first morning in Assembly & Wrapping this year. What would have had to be on that sheet for it to be worth reading, and what would have made you ignore it? | After that first morning, when you were unsure about something at the station, what did you do? Tell us about one time. | What goes on the sheet, and whether newcomers would still ask when unsure (business statement, section 3; technical overview, the sheet). |
| **Saga Mistel**, head of Elf People | From where Elf People sits, what in this would worry you? And what would you need from the halls for it to work alongside the classroom week? | The sheet has to be in languages the newcomers read. What would Elf People need to see before a translated work instruction is handed to an elf? | The language dependency and the handover from classroom to hall (business statement, section 5; technical overview, the translate step). |
| **Santa**, sponsor | This covers the routine questions in one hall. It leaves out hands-on skill and where returners are placed. What would you need to see next October to say it was worth doing? And is there anything it leaves out that you would not accept being left out? | We can show that routine questions fall and that newcomers can use the sheet. We cannot yet show that they work alone sooner without someone judging each elf. How would you want us to handle the part we cannot measure yet? | The success measures and what the proposal leaves out (business statement, sections 4 and 6). |

Opening line for each message: "Could we speak with [name]? [First name], we're the Candy Cane Crew analysts."

Pip and Eira are not in this round, because both reviewed a design on 11 December. Mrs. Claus could be added with one question, on what she would need brought to her to name a role for the cards (`MRS-01`).

## Rules for the round

- **One person, one conversation.** Tell nobody what anyone else said.
- **Same description for everyone.** A different description gives answers that cannot be compared.
- **Ask what is wrong, not whether they like it.** "Would this help?" invites a polite yes.
- **No options in a question.** The roster-email mistake came from a question that listed three (`MIR-17`, `MIR-18`).
- **Two turns each.** That is about ten turns for five people, out of a shared daily allowance.
- **Record each answer as a reaction to this description.** Give it a finding ID, cite the session and turn, and note that it is one answer from one conversation.

## Limits

These agents hold stable positions and a short list of facts, and they improvise details when asked for something beyond those. A reaction to a design draws on the stable part, which is why this round should work better than more fact questions. That is our inference from about 260 turns and not something the organisers have stated.

A person saying nothing against the proposal is not approval. Pip and Eira both said they sign nothing on a description.
