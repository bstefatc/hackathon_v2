# Change 1

- Baseline: output/inputs-baseline.json (git fb1b047:prototype, taken 2026-12-15T22:42:16Z)
- Inputs now: `/Users/bohdamyr/Documents/projects/hackathon_v2/docs/prototype`, read 2026-12-15T22:52:41Z
- REQ IDs added: R1-37, R1-38, R1-39, R1-40, R1-41, R1-42, R1-43, R1-44, R1-45, R1-46, R1-47, R1-48, R1-49, R1-50, R1-51, R1-52, R1-53, R1-54, R1-55, R1-56, R1-57
- REQ IDs changed: R1-01, R1-04, R1-05, R1-06, R1-08, R1-10, R1-12, R1-13, R1-15, R1-17, R1-18, R1-19, R1-20, R1-21, R1-23, R1-26, R1-27, R1-29, R1-32, R1-33, R1-34, R1-35, SG-01, SG-05, SG-06, SG-07, SG-10, SG-11, SG-12, SG-13
- REQ IDs removed: none
- Totals: rows +21 ~30 -0, sections +3 ~7 -1, files +0 ~6 -0

Every requirement row below is quoted whole: `Was` from the baseline, `Now` from the input
file. Sections and files are listed by name: read their current text in `$INPUT`.

## Added REQ IDs

### R1-37

Now:

> | R1-37 | Nothing opens before a role is picked on a login page. The tool keeps only the role, never the name of the elf who logged in, and no time of login. | A name kept behind the screen is still a name (`EIR-31`). Whoever answers for a station is a role (R1-17). | Must | Done: the "Working as" page lists five roles (R1-38). In the demo there is no password |

### R1-38

Now:

> | R1-38 | There are five login roles, and the role decides what opens. **Santa** sees everything. The **halls administrator** sees halls and cards, selects elves for positions at any station (R1-47) and can remove an elf from a position (R1-54). The **Electronics hall responsible** sees only the Electronics hall, fills its stations' positions (R1-47) and keeps its station guides. The **Electronics technician** changes boards and sees only the Requests tab, where they file board requests (R1-05); every other page sends them back there. The **seasonal elf** sees only the questionnaire (R1-41). Any other page sends the viewer back to their own start page. Cut from eight station-level roles to these on 15 December 2026, at Bohdan's request: the stations' data still names their own responsible role (setup technician, shift lead and so on), but in the demo nobody logs in as those. | Near-miss notes are read only by the station's role (R1-32, `EIR-14`). Only an agreed role files requests (R1-05). | Must | Done |

### R1-39

Now:

> | R1-39 | A "Log out" button beside the role in the header ends the session and goes back to the login page. Switching role is done only by logging out, never from a list in the header. | One step, so a shared hall-office PC is not left open in the last role. The role is forgotten on logout. | Must | Done: replaces the "Working as" dropdown |

### R1-40

Now:

> | R1-40 | Before a pilot, NPE names how a role is proved at login (its own sign-in or a shared hall-office account), and who gives each role. | The demo trusts whoever picks a role. Nobody at NPE has been asked about sign-in. | Should (before a pilot) | Not decided |

### R1-41

Now:

> | R1-41 | Before the season every elf fills in a questionnaire once, on the **Questionnaire** tab: the hall, then the station in that hall they have most experience with, their years of experience at it, the language they read best, and how their working details reach them: by email, with their email, or by post, with their postal address (R1-56). The elf may also pick a preferred station for this season. | A station's cards and guide come in the languages its workers read, and where that list comes from was open (SG-13). Saga has no list of the languages elves read (`SAG-36`). | Must | Done: a "Seasonal elf" role on the login page sees only this tab. Station depends on hall; every field but the preferred station is required. Since 16 December the elf picks email or post, and only the matching field shows |

### R1-42

Now:

> | R1-42 | Each answer creates a free elf: a worker in no position, with a new worker code, the station of most experience, the years, the language, the email or the postal address, and the preferred station. No name is asked or stored. One answer per email; a postal address may repeat, because elves who share a home give the same one. | Reuses the worker of the data model. Where the elf works this season is decided a few days before the season (R1-47), not by the answer. | Must | Done: a repeated email is refused. Changed on 15 December 2026: the answer no longer puts the elf at a station |

### R1-43

Now:

> | R1-43 | The preferred station is a wish, not an assignment: the tool shows it to whoever fills positions, but never sorts by it or places an elf by it. | Asking for a preference can be voluntary, but using preferences to change rosters needs prior consultation (`EIR-09`). Mira, a returner, remembered no chance to state a preference (`MIR-01`, one elf). | Must | Done: shown in the dropdown only |

### R1-44

Now:

> | R1-44 | Every elf answers before the season starts, and the tool shows how many have answered. | Bohdan's requirement. | Should | Partly: Santa sees the count of answers. There is no deadline, no reminder and no list of who has not answered, which would need the full list of elves from ElfHR (R1-19) |

### R1-45

Now:

> | R1-45 | Before any real answer is collected, the Works Council sees the questionnaire: the fields, who can read the email, the postal address and the preferred station, how long they are kept, and what they are for. | An email or a postal address points to one elf, or to one home, so a worker with either is no longer anonymous: "A name kept behind the screen is still a name kept" (`EIR-31`). A record of which stations an elf worked is an individual record, "pseudonym or not" (`EIR-23`). Saga would not want Elf People to record which elf reads which language (`SAG-36`). An elf's past seasons in front of a lead are not approved by default (`EIR-11`, group round). All four are positions on described designs, not Council decisions. | Must (before a pilot) | Not done. Since 15 December the email, and since 16 December the postal address, is shown nowhere in the demo, but the station of most experience, the years and the preferred station are shown to whoever fills positions (R1-47) |

### R1-46

Now:

> | R1-46 | A station shows its positions, not a list of workers. Each position is free or holds one elf. | Puts the elf at a workplace, which the roster does not do today (`BRA-19`, `MIR-16`). Every paper card hangs at every position (README open point 3). | Must | Done: the Workers page is gone; old links open Positions. The station tile reads "Positions: 2 of 3 filled" |

### R1-47

Now:

> | R1-47 | A few days before the season starts, the station's responsible fills its positions, so that each elf can be sent their station and position, by email or by post, before they arrive (R1-52, R1-56). (Until 15 December 2026 this said "on the first day of the season"; moved at Bohdan's request.) A filled position shows the elf's code, years of experience and language. A free position shows a dropdown of all free elves, each with code, years, language, station of most experience and preferred station, and a **Select** button beside it. The Electronics hall responsible can select at Electronics stations, and the halls administrator and Santa at any station; anyone else sees "waiting for" them. | Halls receive no word of what a returner already knows (`MIR-22`, one elf). Pairings are worked out on the floor today (`BRA-09`). | Must | Done. A press with no elf chosen is refused |

### R1-48

Now:

> | R1-48 | A selected elf is no longer free: they leave the dropdown at every station, and an elf holds at most one position. | Two stations must not count on the same elf. | Must | Done |

### R1-49

Now:

> | R1-49 | The dropdown lists first the free elves whose most experience is at this station, then the rest grouped by the station of their most experience, in hall and station order. | Puts the elves who know the station at the top. | Must | Done: one group per station, headed "Most experience: hall › station" |

### R1-50

Now:

> | R1-50 | A station's card and guide languages come from the elves in its positions, plus English. | A card is read by the elves at the station, not by those who might be. | Must | Done: placing an elf adds their language to the station's cards |

### R1-51

Now:

> | R1-51 | Selecting an elf is one-way. Before it is saved, a dialog names the elf and the position and says: "This is a one-way action. Are you sure you want to select this elf?" Only **Yes, select** saves it; **Cancel** or Esc leaves the position free. (Until 15 December 2026 this requirement asked for an undo; replaced at Bohdan's request.) | A selection cannot be taken back, so the dialog is the last chance to catch a wrong one. Since 15 December it is one-way for the station's responsible only: the halls administrator can still take the elf out (R1-54). | Must | Done |

### R1-52

Now:

> | R1-52 | The email, or the postal address (R1-56), is for sending the elf their working details for the season, such as the station and position they are selected for, a few days before the season starts (after R1-47). The thank-you message after the questionnaire says so. The questionnaire says so beside the field, tells the elf the email or address is very important, and asks for an email they read, or the full address where they will be before the season, and to check it. Added 15 December 2026 at Bohdan's request; postal address added 16 December. | Today Saga could not say whether Elf People holds a personal email for every seasonal elf, or how the classroom invitation reaches them (`SAG-34`). The roster PDF does not say where to stand (`MIR-16`, one elf). | Must | Partly: the explanation is on the form. Nothing is sent: the demo sends no email and prints no letter, and which system would send either is not decided |

### R1-53

Now:

> | R1-53 | When an elf placed in a position reads a language nobody at the station read before, every **current** card of the station goes to "Replace the paper card", without a new revision. The card says which language arrived, and the confirmation tick reads "The card in every language of the station hangs at every position". Cards already waiting for an update or a replacement keep their status. The selection dialog warns of this before **Yes, select**. Added 15 December 2026 at Bohdan's request. | A card comes in every language its station's elves read (R1-50), so a new reader means the paper at the station is missing their language. Before a translation is handed to an elf, Saga would want it checked by a reader of that language who knows the station (`SAG-36`, R1-24). | Must | Done. The translation itself is not checked: a language with no stored text prints the English (R1-24 is not built) |

### R1-54

Now:

> | R1-54 | The halls administrator can remove an elf from a position, at any station. The elf becomes free again and appears in every station's dropdown, so any station's responsible can select them. A dialog names the elf, the position and the station before **Yes, remove**; **Cancel** keeps the elf in place. The station's responsible cannot remove an elf. Removing an elf does not change any card's status, even if they were the station's only reader of a language. Added 15 December 2026 at Bohdan's request. | A selection is one-way for the responsible (R1-51), so a wrong one, or an elf who leaves, needs someone else to free the position. | Must | Done. Santa can remove too |

### R1-55

Now:

> | R1-55 | The technician who files a request picks the hall, the station and the board, then ticks which of that board's cards at the station changed. Only the ticked cards go to "Needs update" and get a STOP card; the board's other cards stay current. At least one card must be ticked. A card already under a STOP card cannot be ticked again. Added 16 December 2026 at Bohdan's request. | Not every card of a board changes with a revision, and a STOP card on an unchanged card stops work for nothing (README open point 5). Who decides which cards a revision touches is not known: nobody asked could name who decides revisions (`TOV-02`, `TOV-03`). | Must | Done |

### R1-56

Now:

> | R1-56 | The elf chooses how the working details reach them: **by email** or **by post**. The choice is required, and only the field for it shows: an email, checked for its form and refused if it has answered already, or a postal address, which must have a number and at least two parts (house and street, village or town, postcode). The thank-you message names the way chosen. Added 16 December 2026 at Bohdan's request. | Not every seasonal elf may read an email: Saga could not say whether Elf People holds a personal email, or a phone number, for every seasonal elf (`SAG-34`), and Mira's phone stays in her locker on shift (`MIR-16`, one elf). A letter takes days, so whether one sent "a few days before the season" arrives in time is not known (open point 9). | Must | Done: two radio buttons, "By email" and "By post", above the field. A postal address is not checked against any register |

### R1-57

Now:

> | R1-57 | Returners are measured as the business statement's **S3 · First weeks felt better**: anonymous tea-break slips, counted by hall only, after Council review. Santa's December check goes with it: a few returners are asked whether, on day one, someone already knew they had been there before. Answers are heard in conversation and never stored as fields. Added 16 December 2026 at Bohdan's request, from [`../../business-statement.md`](../../business-statement.md#how-we-measure-success). | Santa would care that a returner walks in on day one and someone already knows she has been there before (`SAN-08`). Eira warned that an unsigned self-rating is still a self-assessment of competence (`EIR-35`, alone, a reaction). Who collects the slips is open: Bram expects them to sit unread (`BRA-37`), and Saga left to Eira whether Elf People counts as neutral (`SAG-52`). | Should | Not built: paper slips, outside the tool. The Report tab has no returner count |

## Changed REQ IDs

### R1-01

Was:

> | R1-01 | NPE's structure is held as hall → station, with no separate factory record, since there is one. A board can be used at several stations, and each station has its own cards for each board it uses. | A card is equipment at a station (`EIR-14`). ElfHR stops at hall and shift and holds no stations (brief §3, `SAG-01`), so the hall enters its own. | Must | Done (invented data). Since 15 December 2026 positions were replaced by workers ([`../domain-schema.sql`](../domain-schema.sql)). The schema says one worker per workplace, but the demo gives Board intake four workers on two workplaces so that it reads Polish and French. This breaks R1-19 |

Now:

> | R1-01 | NPE's structure is held as hall → station → position, with no separate factory record, since there is one. Each station has its own boards and each board has its own cards. Each position holds at most one elf (R1-46). | A card is equipment at a station (`EIR-14`). ElfHR stops at hall and shift and holds no stations (brief §3, `SAG-01`), so the hall enters its own. | Must | Done (invented data) |

### R1-04

Was:

> | R1-04 | Every change of status is written to the card's history, with its revision, time and request. No person is recorded. | Nobody keeps a list of the cards (`HAL-49`, `BRA-20`), and cards are not always dated (`HAL-44`). A name kept behind a screen is still a name (`EIR-31`). | Must | Done |

Now:

> | R1-04 | Every change of status is written to the card's history, with its revision, time and request. No person is recorded. | Nobody keeps a list of the cards or their dates (`HAL-49`, `HAL-44`). A name kept behind a screen is still a name (`EIR-31`). | Must | Done |

### R1-05

Was:

> | R1-05 | Anyone in an agreed role can file a change request for a board, saying what changed. | Boards just turn up at the bench (`HAL-35`). Bram and Tove could name no step that announces a revision (`BRA-15`, `TOV-03`, group rounds). `P-06` grades this Repeated. | Must | Done |

Now:

> | R1-05 | Anyone in an agreed role can file a change request for a board, saying what changed. | Nobody asked knew of a revision notice reaching the hall first. Boards just turn up at the bench (`HAL-35`, `BRA-15`, `TOV-03`). | Must | Done |

### R1-06

Was:

> | R1-06 | A request marks every card for that board, on every station and in every hall, as needing an update. | Halvard could not count how many stations a revision touches (`HAL-17`, group round). | Must | Not done: since 15 December 2026, at Bohdan's request, a request flags the board's cards at one chosen station only; other stations with the same board are not warned |

Now:

> | R1-06 | A request marks every card for that board, on every station and in every hall, as needing an update. | Nobody can count how many stations a revision touches (`HAL-17`). | Must | Not done: since 15 December 2026, at Bohdan's request, a request flags the board's cards at one chosen station only; other stations with the same board are not warned. Since 16 December it flags only the cards ticked (R1-55) |

### R1-08

Was:

> | R1-08 | When a board changes, the mechanic who changes it takes the old card down **at once** on every station and hangs a STOP card in its place (changed from hazardous stations only on 15 December 2026, at Bohdan's request): "do not guess, ask". A STOP card from the stack names no role. It is never an empty hook. | "Between me flagging and that person walking over, a wrong card stays up. On a soldering station that's the time somebody gets hurt." An empty hook sends the elf back to the veteran (`HAL-51`, alone, reacting to a described design). Against it: Bram called a Stop Card "a good idea on paper" but left which stations get one to setup technicians and Quality (`BRA-44`, alone, reacting to a scenario), and warned that sending elves to a person idles stations in October (`BRA-46`). Halvard would not stop the whole floor for one stale card (`HAL-66`), and said a new elf in October with the lead busy will not pull a card (`HAL-60`). STOP cards on every station, and the mechanic's part, were not put to anyone at NPE ([README open points 6 and 9](../README.md#open-points-for-the-team)). | Must | Done: a STOP card on every station from the mechanic's ready stack; the request button appears only after the STOP-card tick; since 15 December no station is marked hazardous |

Now:

> | R1-08 | When a board changes, the technician who changes it takes down **at once** each card the change affects (R1-55) and hangs a STOP card in its place (changed from hazardous stations only on 15 December 2026, at Bohdan's request): "do not guess, ask". A STOP card from the stack names no role (README open point 6). It is never an empty hook. | "Between me flagging and that person walking over, a wrong card stays up. On a soldering station that's the time somebody gets hurt." An empty hook sends the elf back to the veteran (`HAL-51`, alone, reacting to a described design). Safety comes first (`SAN-11`). | Must | Done: a STOP card on every station from the technician's ready stack; the request button appears only after the STOP-card tick; since 15 December no station is marked hazardous |

### R1-10

Was:

> | R1-10 | The role that answers for the station writes the new revision, and saving it raises the revision number. | An owner must have stood at the station and be told of revisions (`HAL-29`, group round). On his last change Halvard wrote the card himself and nobody checked it but him (`HAL-34`, alone); the lead may glance at a card (`HAL-24`). | Must | Partly: saving raises the revision and moves the card to "replace the paper", but anyone the demo lets open the station can save it, including at a station with no role (see R1-16) |

Now:

> | R1-10 | The role that answers for the station writes the new revision, and saving it raises the revision number. | An owner must have stood at the station and be told of revisions (`HAL-29`). Today Halvard writes cards alone and nobody checks them (`HAL-34`, `HAL-24`). | Must | Done |

### R1-12

Was:

> | R1-12 | The replacement is confirmed by hand, only after the new revision is saved, and only with a tick that the STOP card is down and the new card hangs at every position. Confirming takes one step. | Nobody stops to fill in a slip on a busy shift (`HAL-57`, alone, reacting to a described design). Checking a corrected card is nobody's job today (`BRA-41`). | Must | Done |

Now:

> | R1-12 | The replacement is confirmed by hand, only after the new revision is saved, and only with a tick that the old card is gone from every position. Confirming takes one step. | Nobody stops to fill in a slip on a busy shift (`HAL-57`). Checking a corrected card is nobody's job today (`BRA-41`). | Must | Done |

### R1-13

Was:

> | R1-13 | The night shift can see which cards changed during the day, without a screen at the bench. | Night crews can arrive to an empty hook while the note sits in an office tray (`HAL-57`). Halvard could not say who covers nights or what they receive (`HAL-21`, `HAL-02`). | Should | Not built |

Now:

> | R1-13 | The night shift can see which cards changed during the day, without a screen at the bench. | Night crews can arrive to an empty hook while the note sits in an office tray (`HAL-57`). Halvard could not say what nights receive (`HAL-21`). | Should | Not built |

### R1-15

Was:

> | R1-15 | One list shows every card waiting for action across the factory, split into "update the card" and "replace the paper", with the station and the role. | Quality cares about changed boards for batch release and wants rapid notice if a wrong card hurts someone (`TOV-02`, group round only). | Must | Done |

Now:

> | R1-15 | One list shows every card waiting for action across the factory, split into "update the card" and "replace the paper", with the station and the role. | Quality wants rapid notice of changed boards (`TOV-02`, group round only). | Must | Done |

### R1-17

Was:

> | R1-17 | Whoever answers for a station is shown and stored as a role, never as a named elf. | Described as a team decision of 14 December 2026, not yet recorded. Cards are equipment, not elves, if the owner is a role (`EIR-14`). | Must | Done |

Now:

> | R1-17 | Whoever answers for a station is shown and stored as a role, never as a named elf. | Team decision of 14 December 2026. Cards are equipment, not elves, if the owner is a role (`EIR-14`). | Must | Done |

### R1-18

Was:

> | R1-18 | Nothing records which elf read, printed, confirmed or followed a card. No count is kept per bench, per shift or per elf. | Nothing may track or rank individual elves' productivity (company §6), and any use that could identify or assess an elf needs the Works Council and Elf People (brief §8). A per-bench count points at a person (`EIR-21`, her position on a description). | Must | Done (nothing is recorded) |

Now:

> | R1-18 | Nothing records which elf read, printed, confirmed or followed a card. No count is kept per bench, per shift or per elf. | Nothing may track or rank individual elves (company §6, brief §8). A per-bench count points at a person (`EIR-21`). | Must | Done (nothing is recorded) |

### R1-19

Was:

> | R1-19 | No list of elves, no surveys and no data from ElfHR. | Eira's first answer to storing which stations each elf worked was no (`EIR-23`, a reaction to a teammate's design, not a Council decision). Saga would not want Elf People to start recording which elf speaks which language (`SAG-36`). The mockups' "surveys" tab is out of scope. | Must | **Not met since 15 December 2026:** each station lists its workers by ID, years of experience and language, with no name and no ElfHR data. No surveys. Whether the list stays is an open team decision (section 12) |

Now:

> | R1-19 | No data from ElfHR. Until 15 December 2026 this also said "no list of elves and no surveys"; that part was withdrawn at Bohdan's request for the pre-season questionnaire (R1-41 to R1-45). | Eira's first answer to storing which stations each elf worked was no (`EIR-23`). The questionnaire now stores exactly that, plus an email, so the conditions behind this requirement move to R1-45. | Must | Done for ElfHR. The questionnaire is built (R1-41) |

### R1-20

Was:

> | R1-20 | The role that confirms cards has rostered hours outside October, and the say to pull a wrong card the same day. | Bram's conditions (`BRA-23`). Halvard would work on cards February to August if it is his job and someone covers what he sets down (`HAL-27`, group round), but he will not be "the owner of a pile of pages" (`HAL-42`). Without this the flow does not run. | Should (before a pilot) | Outside the tool: an NPE decision |

Now:

> | R1-20 | The role that confirms cards has rostered hours outside October, and the say to pull a wrong card the same day. | Bram's conditions (`BRA-23`). Halvard will do it only if it counts as his job (`HAL-42`). Without this the flow does not run. | Should (before a pilot) | Outside the tool: an NPE decision |

### R1-21

Was:

> | R1-21 | A card says how to check a board's marking, and never what a revision means or whether a board is a reject. | A card that says what a revision means is wrong the day a new batch arrives (`HAL-37`); a card can say which revision is which, by the markings (`HAL-47`, alone). Calling a board a reject needs qualified review (`HAL-16`). | Must | Not enforced: steps are free text |

Now:

> | R1-21 | A card says how to check a board's marking, and never what a revision means or whether a board is a reject. | A card that says what a revision means is wrong the day a new batch arrives (`HAL-37`). Calling a board a reject needs qualified review (`HAL-16`). | Must | Not enforced: steps are free text |

### R1-23

Was:

> | R1-23 | A card comes in English and in every language its station's workers read, and every language has the same number of steps as the original. | Saga puts new seasonals whose first language is neither English nor German at about 30%, her estimate (`SAG-07`, `P-08`). Equal steps keep translations in step with the original. | Must | Done: the station's languages follow its workers (English, Polish, Ukrainian, French in the demo data). Text the demo has no translation for is a copy of the English |

Now:

> | R1-23 | Every language of a card has the same number of steps as the original. | Keeps translations in step with the original. | Must | Done |

### R1-26

Was:

> | R1-26 | The tool runs in the hall office. The bench gets paper only: no screens or phones at stations. | Benches have no screens, and phones stay in lockers (`HAL-10`, `MIR-16`). Eira would not want a break-area page to bring phones closer to the stations (`EIR-18`, her view, not a Council decision). | Must | Done (one web page, printing) |

Now:

> | R1-26 | The tool runs in the hall office. The bench gets paper only: no screens or phones at stations. | Benches have no screens, and phones stay in lockers (`HAL-10`, `MIR-16`). Eira, reacting to a described page, said nothing should bring phones closer to stations (`EIR-17`, `EIR-18`). | Must | Done (one web page, printing) |

### R1-27

Was:

> | R1-27 | It touches no core system (LISTA, FORGE, StockKeeper, Compass, and ElfHR) and needs no change during the season freeze. | The freeze from 1 December covers the first four (company §6). Pip said a small app in a hall office that touches no core system does not need the freeze sign-off (`PIP-17`, his conditions, not an approval). | Must | Done |

Now:

> | R1-27 | It touches no core system (FORGE, ElfHR, LISTA, StockKeeper) and needs no change during the season freeze. | The freeze from 1 December (company §6). Pip said a small app in a hall office that touches no core system does not need the freeze sign-off (`PIP-17`, his conditions, not an approval). | Must | Done |

### R1-29

Was:

> | R1-29 | Any technical log holds nothing that points to an elf, is kept briefly, is used for security only, and is written down for the Council. | Eira's conditions for a log (`EIR-18`); the Council has not discussed logs. | Should | The prototype keeps no log of its own, but its font requests to Google (R1-35) can be logged outside NPE |

Now:

> | R1-29 | Any technical log holds nothing that points to an elf, is kept briefly, and is written down for the Council. | Eira's conditions for a log (`EIR-18`). | Should | The prototype keeps no log |

### R1-32

Was:

> | R1-32 | Anyone can leave a near-miss note against a card, in the hall office, without a name. The note keeps the card and the month, never the shift, the time of day or who wrote it. Only the station's role reads the text, and only to fix the card. Counts leave the tool only by hall and month. | Nobody asked has seen a near-miss form or been asked to log one (`HAL-24`, `BRA-15`), and a near miss from a stale card went unlogged (`HAL-11`). Eira: cards are equipment, not elves, provided near-miss notes cannot identify anyone by shift timing and single station (`EIR-14`). Whether a note on a station with one bench still points to one elf is for the Council to judge (R1-30). | Should | Partly: notes keep the card, the month and the text, and a notes page per station lists them. A clock time or a named shift is refused, but other time words and names are not filtered. There is no sign-in: the demo's "Working as" switch opens the notes page to the halls administrator and the hall responsible, not to the station's role |

Now:

> | R1-32 | Anyone can leave a near-miss note against a card, in the hall office, without a name. The note keeps the card and the month, never the shift, the time of day or who wrote it. Only the station's role reads the text, and only to fix the card. Counts leave the tool only by hall and month. | Nobody asked has seen a near-miss form or been asked to log one (`HAL-24`, `BRA-15`), and a near miss from a stale card went unlogged (`HAL-11`). Eira: cards are equipment, not elves, provided near-miss notes cannot identify anyone by shift timing and single station (`EIR-14`). Whether a note on a station with one bench still points to one elf is for the Council to judge (R1-30). | Should | Done: the note form under each card refuses a time or a shift, and a notes page per station. Partly: the notes are open to the Electronics hall responsible, the halls administrator and Santa, not to the station's own role (nobody logs in as it, R1-38), and the login has no password |

### R1-33

Was:

> | R1-33 | The first pilot covers the Electronics stations that work with Glowbot boards, between February and August, with nothing on the live floor before the Night. | Halvard would not rank stations but put anything with a Glowbot board first, because those boards have had revisions (`HAL-27`, group). Bram named Glowbot boards as his worry (`BRA-16`, group). Asked alone, Halvard named the soldering stations and did not mention Glowbot boards (`HAL-31`), so the choice is weak. February to August is quieter, though veterans still need cover (`BRA-17`, group); the window was put to them in the question. Live stations are off limits before the Night (brief §7, `BRA-06`). | Should | Partly: the Glowbot board, EL-03, has cards at six Electronics stations (Component fitting, Soldering, Flashing, Module assembly, Calibration, Board repair). Because of R1-06 one Glowbot revision needs six requests |

Now:

> | R1-33 | The first pilot covers the Electronics stations that work with Glowbot boards, between February and August, with nothing on the live floor before the Night. | Halvard would not rank stations but put anything with a Glowbot board first, because those boards have had revisions (`HAL-27`, group). Bram named Glowbot boards as his worry (`BRA-16`, group). February to August is quieter, though veterans still need cover (`BRA-17`, group). Live stations are off limits before the Night (brief §7, `BRA-06`). | Should | Partly: in the demo data the Glowbot board, EL-03, is used at six Electronics stations (Component fitting, Soldering, Flashing, Module assembly, Calibration, Board repair), so one Glowbot revision needs six requests (R1-06) |

### R1-34

Was:

> | R1-34 | The tool can produce, by hall and month only, the counts the measures need: days from a request to the paper replaced, requests open with no role, stations with a role, and near-miss notes. Cards past their review date were dropped on 15 December with R1-31. | The measures are in [`../app/README.md`](../app/README.md#how-we-will-measure-success). No count per bench, shift or elf (`EIR-21`). | Should | Partly: the Report tab gives stations with a role, open requests with no role and average days per hall over all time, and near-miss notes per hall and month; only the "Santa" viewer sees it. No minimum group size is applied because none is set (`EIR-05`); Eira wants the Council to set one before anything is built (`EIR-23`) |

Now:

> | R1-34 | The tool can produce, by hall and month only, the counts the measures need: days from a request to the paper replaced, requests open with no role, stations with a role, and near-miss notes. Cards past their review date were dropped on 15 December with R1-31. | The measures are in [`../app/README.md`](../app/README.md#how-we-will-measure-success). No count per bench, shift or elf (`EIR-21`). | Should | Done: the Report tab, by hall and month, with no minimum group size applied because none is set (`EIR-05`) |

### R1-35

Was:

> | R1-35 | It runs in the North Pole data centre or on a hall office PC inside NPE's network, and sends nothing to an outside service. | Company §6 states the data-centre rule for family data under the Children's Data Charter; Pip applies it to any new tool (`PIP-14`, `PIP-20`, both group). Helga, asked alone, read her Charter as covering family data, and would want to see anything that leaves (`HEL-02`). | Must | Partly: one file, and no demo data is sent anywhere, but the page loads its fonts from Google Fonts, so every page open calls an outside service. System or local fonts would remove it |

Now:

> | R1-35 | It runs in the North Pole data centre or on a hall office PC inside NPE's network, and sends nothing to an outside service. | Data stays in the North Pole data centre unless Helga approves otherwise (company §6). Pip said the same of any new tool (`PIP-14`, `PIP-20`, both group). Helga would want to see anything that leaves (`HEL-02`). | Must | Done (one file, no network calls) |

### SG-01

Was:

> | SG-01 | Each station has one guide. A question holds only: station (set by where it is created), topic, question text and answer in English, a corrected translation per language where the responsible wrote one, the role of the veteran who checked it, and the date it was checked. | Must | Done |

Now:

> | SG-01 | Each station has one guide. A question holds only: station (set by where it is created), topic, question text, answer (one language), the role of the veteran who checked it, and the date it was checked. | Must | Done |

### SG-05

Was:

> | SG-05 | Recording a new question adds one to the hall's "new" count for the month. The question can be written in any of the station's languages; English is filled from it (simulated, SG-12). The question is refused if it is too short, if it holds a time, a shift or a person's name, or if the same text is already in the guide. The typed text stays on refusal. | Must | Partly: length and duplicate checks work. The filter catches clock times, named shifts and "yesterday", "tonight" or "this morning", but a name only when it follows "elf", "veteran" or "newcomer"; other names and time words get through |

Now:

> | SG-05 | Recording a new question adds one to the hall's "new" count for the month. The question is refused if it is too short, if it holds a time, a shift or a person's name, or if the same text is already in the guide. The typed text stays on refusal. | Must | Done |

### SG-06

Was:

> | SG-06 | The responsible enters the veteran's answer in English, may correct the translation for each of the station's languages, picks the veteran's role, and must tick that the answer was read back to the veteran and confirmed. Without the tick nothing is saved. One button fills the fixed "the veteran shows this" answer. | Must | Done |

Now:

> | SG-06 | The responsible enters the veteran's answer in one language, picks the veteran's role, and must tick that the answer was read back to the veteran and confirmed. Without the tick nothing is saved. One button fills the fixed "the veteran shows this" answer. | Must | Done |

### SG-07

Was:

> | SG-07 | Printing a closed question prints its sheet and a new contents page for the station, and the question becomes printed. The sheet shows the question and the answer in every language of the station, with each translation marked as machine or corrected, plus the checking role and date. | Must | Done, translation simulated (SG-12) |

Now:

> | SG-07 | Printing a closed question prints its sheet and a new contents page for the station, and the question becomes printed. The sheet shows the question and the answer in every language of the station, with machine translations marked as such, plus the checking role and date. | Must | Done, translation simulated (SG-12) |

### SG-10

Was:

> | SG-10 | The January talk with the veteran is three answers written by the responsible: what changed at the station this season, what was missing from the guide, what in the guide is no longer true. One talk per station and season. Text naming a time, a shift or a person is refused. | Should | Done, with the same filter limits as SG-05 |

Now:

> | SG-10 | The January talk with the veteran is three answers written by the responsible: what changed at the station this season, what was missing from the guide, what in the guide is no longer true. One talk per station and season. Text naming a time, a shift or a person is refused. | Should | Done |

### SG-11

Was:

> | SG-11 | The hall report shows, per hall and month, new questions and questions already in the guide, then the number of sheets in the guides and of open questions. Nothing per station, shift or person. The limit is shown beside it (section 7). | Must | Done. In the demo only the "Santa" viewer of the "Working as" switch opens the Report tab |

Now:

> | SG-11 | The hall report shows, per hall and month, new questions and questions already in the guide, then the number of sheets in the guides and of open questions. Nothing per station, shift or person. The limit is shown beside it (section 7). | Must | Done |

### SG-12

Was:

> | SG-12 | Answers are written in English and machine-translated into the station's other languages; the responsible can correct any translation, and a corrected one is kept. | Must | Simulated: a fixed English-to-Polish-and-Ukrainian table for the demo questions. Any other text, and any French, reads as a copy of the English until corrected by hand. "Translation to come." shows only where a text is empty |

Now:

> | SG-12 | Answers are written in one language and translated into the station's languages at print time. | Must | Simulated: a fixed table for the demo questions. Questions outside it print "Translation to come." |

### SG-13

Was:

> | SG-13 | Each station lists its languages. | Must | Done: English, the working language, plus every language the station's workers read (Polish, Ukrainian and, at Board intake, French in the demo data). The workers list this rests on runs against `EIR-23` and `SAG-36` (see the Gate 1 pack). Where an elf's language comes from is a separate problem, for Elf People at hiring. |

Now:

> | SG-13 | Each station lists its languages. | Must | The list comes from Elf People when elves are hired: in the demo, from the language each elf gives in the pre-season questionnaire, once the elf is placed at the station (R1-41, R1-50). With the clean starting data every station is English only. English is the language answers are written in. |

## Requirement-file sections (text outside the REQ rows)

- priority_1/business_requirements.md § 1. How this follows the 10 December Gate 1 pack (added)
- priority_1/business_requirements.md § 7a. Newcomers: the pre-season questionnaire (added)
- priority_1/business_requirements.md § 7b. Positions: a few days before the season (added)
- priority_1/business_requirements.md § (preamble) (changed)
- priority_1/business_requirements.md § 11. Not in priority 1 (changed)
- priority_1/business_requirements.md § 12. Open before a pilot (changed)
- priority_1/business_requirements.md § 2. How to read the tables (changed)
- repeat_interruptions/business_requirements.md § (preamble) (changed)
- repeat_interruptions/business_requirements.md § 6. Demo script (about 3 minutes) (changed)
- repeat_interruptions/business_requirements.md § 9. Open before a pilot (changed)
- priority_1/business_requirements.md § 1. How this follows the Gate 1 pack (removed)

## Other input files

- `README.md` (changed)
- `app/README.md` (changed)
- `app/index.html` (changed)
- `domain-schema.png` (changed)
- `domain-schema.sql` (changed)
- `gate-1-pack.md` (changed)

## Impact

Spec sections added (`requirements.md`, each with `**Change:** 1`): R1-37, R1-38, R1-39, R1-40, R1-41, R1-42, R1-43, R1-44, R1-45, R1-46, R1-47, R1-48, R1-49, R1-50, R1-51, R1-52, R1-53, R1-54, R1-55, R1-56, R1-57. R1-40, R1-45 and R1-57 are `Status: skipped` (D-74); R1-45 keeps built guards.

Spec sections rewritten for changed rows (each with `**Change:** 1`): R1-01, R1-04, R1-05, R1-06, R1-08, R1-10, R1-12, R1-13, R1-15, R1-17, R1-18, R1-19, R1-20, R1-21, R1-23, R1-26, R1-27, R1-29, R1-32, R1-33, R1-34, R1-35, SG-01, SG-05, SG-06, SG-07, SG-10, SG-11, SG-12, SG-13.

Other sections rewritten because a changed rule reaches them (each with `**Change:** 1`): R1-14 (language event raises the station bell; closed requests stay closed), SG-03 (English-only search, D-71).

Removed IDs: none. Global rules in `requirements.md` rewritten (five login roles, privacy line, new 404 codes).

Decisions added: D-66 to D-79 (D-66 supersedes D-5 and the role lists of D-25, D-37; D-67 supersedes the role part of D-4 and D-24; D-68 supersedes D-6, D-37, part of D-33 and D-65; D-69 supersedes D-5 for filing and D-19 for `needs_update` cards; D-71 supersedes D-27, D-58, D-60; D-72 and D-73 supersede D-3).

`domain.md` changed:
- Entities: `Role` is the five login roles; new `StationRole` (the five responsible roles); `Session` loses `created_at`; new `Position` and `Worker` (questionnaire fields, email or postal address never returned); `CardHistory` gains `language`; `ChangeRequestCard` holds the ticked cards; `StationLanguage` and `GuideQuestionText` removed; derived values listed (station languages, free elves, `new_language`, questionnaire count).
- Card transitions: language event `current` to `needs_replacement`; `needs_update` cannot be ticked again (supersedes D-19 for that status).
- Invariants: positions and workers, free-elf order, languages derived, language event, select and remove roles, request ticks, closed requests stay closed, no email or address returned.
- Roles: rewritten as the five login roles with landing, visibility and actions; station roles listed as data only.
- Seed: clean people data (58 empty positions, 60 free elves, formulas) added to the kept flow data (D-70, D-79).

`ux.md` changed:
- Tokens: role-button radius, dialog row, picker and dialog type sizes.
- Shell: role block with "Log out" replaces the "Working as" select; tabs and landing routes per role; new page titles.
- Role picker: five roles with exact copy.
- Halls and Hall stations: roles; tile gains "Positions: n of m filled", plain "Near-miss notes" link.
- New screens: Positions (with select and remove dialogs) and Questionnaire.
- Cards: new-language note and tick copy, "The station has n position(s)" line, edit button roles, per-language textareas follow derived languages.
- Cards waiting: roles. Requests: card ticks, new errors, roles (Santa and technician). Notes: roles and info copy. Report: no questionnaire count.
- Station guide: list English only, single-question form. Answer: one language, no translation fields.
- Not built: workers, header select, per-language guide fields, returner or questionnaire counts, email display.
