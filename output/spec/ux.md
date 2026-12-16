# UX

Source: `index.html` (final "night sky" theme), requirements win (D-3 superseded by D-73, D-13, D-22, D-66, D-71). All copy is English. Screens named in the shell below mirror the prototype's routes (`#/halls` → `/halls`, `#/station/<id>/…` → `/stations/<id>/…`). Parts changed by change 1 are marked (C1).

## Tokens
shadcn CSS variables (HSL in the build; hex shown for reference). Defined once here.

| Token | Value | Usage |
| --- | --- | --- |
| `--background` | #f9f5e8 (cream) | content panel (`.wrap`), max-w 1120px, `rounded-lg`, padding 30px (16px below 600px) |
| `--foreground` | #13233d | body text |
| `--night` (custom) | #13233d | page background behind the panel; header text on it is `--on-night` #f9f5e8 |
| `--card` / `--card-foreground` | #fdfbf5 / #13233d | tiles, panels, tables |
| `--primary` / `--primary-foreground` | #c7333b / #ffffff | primary buttons (hover #a8262e) |
| `--secondary` / `--secondary-foreground` | #dee9fd / #263e75 | current badge, info notes, selected card item |
| `--brand` (custom) | #263e75 | headings, links, outline buttons text and border, active tab fill |
| `--muted-foreground` | #4a5670 | secondary text; on night #afc2dd |
| `--destructive` / `--destructive-soft` | #c7333b / #f8dedb | "Needs update", errors, STOP tick, "not assigned" |
| `--warning` / `--warning-soft` | #8a5a00 / #fddda4 | "Replace the paper card", closed question, "Remove for good" |
| `--border` | #dcd2be | tile, table and step borders |
| `--input` | #6b778c | field borders (`rounded-md`) |
| `--ring` | #1f5fd1 | focus: 3px outline, 2px offset, on every interactive element |
| `--glow` (custom) | #f6ac5d | tile and role-button hover/focus halo (3px) |
| `--coral` (custom) | #ec8972 | header tagline |
| `--yellow-bell` (custom) | #e0a800 | guide bell |
| `--radius` | 10px | tiles, panels (`rounded-lg`); buttons `rounded-full`; inputs `rounded-md` (6px); role buttons `rounded-xl` (12px) |
| Fonts | body `font-sans` = system-ui stack; display `font-serif` = Georgia stack (D-13) | headings, crumbs, brand |
| Type | body 16/1.5; small 13-14; tile h2 24-26 serif; crumbs 30 serif (17 below 600); card title 32 serif (23 below 600); panel h3 24 serif; picker h1 44 serif, picker intro 18; dialog h3 26 serif; badge 14 bold | |
| Spacing | grid gap 16; panel padding 18/20, margin-bottom 18; tile padding 18 (hall tile 26/14/18); button min-height 44; dialog padding 24/28 | |
| Shadow | `shadow-sm` = 0 1px 0 #13233d0f, 0 6px 18px -10px #13233d59; `shadow-lg` for the content panel and dialogs | |
| Dialog (C1) | shadcn `Dialog`: `max-w-[440px]`, `--background`, `rounded-lg`, `shadow-lg`; overlay `--night` at 70% | position select and remove |

Breakpoints: below 768px halls grid 2 columns, card split stacks; below 480px 1 column; card instruction/sample stack below 900px.

## Shell
- Header (on night): brand link to the landing route ("Station cards", tagline "North Pole Enterprises · Workshops"), tabs, role block (C1).
- Role block (C1, R1-39): "Working as <b>Santa</b>" (13px, label bold 16px), the role's `can` text beneath, and an outline pill Button "Log out". No select, no role list. Log out: DELETE session, clear the token, go to the role picker. On the role picker the tabs and the role block are hidden.
- Tabs (C1; pills, active = cream fill, `aria-current="page"`; n from `GET /api/nav`, hidden at 0): `santa`: "Halls", "Cards (n)", "Requests (n)", "Report", "Questionnaire"; `halls_administrator`: "Halls", "Cards (n)"; `hall_responsible`: one tab named "Electronics" (to `/halls/1`); `electronics_technician`: "Requests (n)"; `seasonal_elf`: "Questionnaire".
- Landing routes (C1): `santa`, `halls_administrator` `/halls`; `hall_responsible` `/halls/1`; `electronics_technician` `/requests`; `seasonal_elf` `/questionnaire`. A route outside the role's visibility redirects to the landing route. 401 from the API clears the token and shows the role picker. Unknown route: crumb "Not found" with link "To the halls".
- Footer: "Prototype. All data is invented for the demo." No reset button (D-22).
- `<title>`: "<Screen> · Station cards · NPE", e.g. "Halls · Station cards · NPE", "Card K-014 · Station cards · NPE", "Positions · Soldering · Station cards · NPE", "Questionnaire · Station cards · NPE".
- Crumbs: `Halls › <Hall> › <Station> › Cards` etc.; a crumb is a link only if the role may open it.
- Success messages are inline `role="status"` notes, not toasts. Errors: inline red `role="alert"` under the form.
- Main region is focusable (`tabindex=-1`); focus moves to it on route change.

## Screen: Role picker (`/`, no session; all roles; R1-37, R1-38)
Purpose: pick a role; no sign-in, no names, no password.
Layout: night page, centred cream card: brand, h1 "Working as", intro, grid of role Buttons (1 column below 768px, 2 above).
Components: Card, Button (`variant="outline"`, full width, label bold 20 + `can` text 16 muted, `rounded-xl`, border 2.5px).
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Intro | default | "Pick a role. There is no sign-in and no name: the role decides what you see and do." |
| Role buttons (C1) | default | five, in order, label then `can` text from `GET /api/roles`: "Santa" / "Superadmin: sees everything"; "Halls administrator" / "Sees halls and cards; selects elves for positions and removes them"; "Electronics hall responsible" / "Sees only the Electronics hall; fills its positions and keeps its station guides"; "Electronics technician" / "Changes boards and files board requests: sees only requests"; "Seasonal elf" / "Fills in the questionnaire before the season" |
| Roles | loading | 5 Skeleton buttons |
| Roles | error | red alert "Could not load the roles. Reload the page." |
| Pick | pending | button disabled, then navigate to landing |
| Pick | error | alert with the API detail |
Accessibility: buttons in tab order; heading first; focus on h1 at load.

## Screen: Halls (`/halls`; santa, halls_administrator; R1-01, R1-14, SG-14)
Purpose: six hall tiles.
Layout: crumbs "Halls"; 3-column grid; legend line below.
Components: Tile (link Card), bell Badge.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Hall tile | default | icon, name, "n stations" ("1 station"); whole tile is a link to `/halls/:id` |
| Bells | n>0 | top right: red bell with open-request count (tooltip "Cards need to be updated", aria-label "Cards need to be updated: n"); yellow bell with open guide questions (tooltip "Instructions need to be updated", aria-label "Instructions need to be updated: n") |
| Legend | always | "A red bell on a hall: open board change requests · A yellow bell: open questions in the station guides" |
| Loading | | 6 Skeleton tiles |
| Error | | alert "Could not load the halls." with "Try again" button |
Edge: long hall names wrap (h2 `margin-right` 84px when two bells).

## Screen: Hall stations (`/halls/:hallId`; santa, halls_administrator, hall_responsible for Electronics only; R1-14, R1-16, R1-17, R1-32, R1-46, SG-14)
Layout: crumbs "Halls › <Hall> › Stations"; grid of station tiles; legend.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Station tile (C1) | default | h2 name; two links in a row: "Positions: n of m filled" to `/stations/:id/positions` and "Cards: n" to `/stations/:id/cards`; line "Responsible: <role, lower case>" or red "No responsible assigned"; link "Station guide: n sheets · n open question(s)" (the open part only when n>0) |
| Near-miss link (C1) | role may read notes and station has a role | "Near-miss notes" (no count, D-63) to `/stations/:id/notes` |
| Bells | | red = cards not current, yellow = open guide questions; tile gets right margin when both |
| Legend | | "A red bell on a station: cards under a STOP card, or paper cards to replace · A yellow bell: open questions in the station guide" |
| Empty hall | 0 stations | "No stations." |
| Forbidden hall | | redirect to landing |

## Screen: Positions (C1; `/stations/:stationId/positions`; santa, halls_administrator, hall_responsible for Electronics; R1-46…R1-51, R1-53, R1-54)
Purpose: fill a station's positions with free elves before the season; remove an elf.
Layout: crumbs `Halls › <Hall> › <Station> › Positions`; one panel with h3 "Positions at <Station>", muted explainer, optional alert, table; muted languages line; link Button "To the station's cards". The old `/stations/:id/workers` redirects here.
Components: Panel, Table, native Select (`aria-label="Free elf for position n"`), Button, Dialog (two).
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Explainer | can place | "A few days before the season starts, fill each free position with an elf from the questionnaire. Each elf gets their working details by email or by post. The list shows elves whose most experience is at this station first. A selected elf is no longer free." |
| Explainer | cannot place | "Only the Electronics hall responsible and the halls administrator fill these positions." (Electronics) or "Only the halls administrator fills these positions." |
| Table | default | columns Position, Elf, Years of experience, Language, (actions) |
| Row | filled | "Position n" bold, code bold, "<n> year(s)" ("1 year"), language name; Button (outline) "Remove" only when `can_remove` |
| Row | free, can place | Select "— choose a free elf (n) —" with optgroups "Most experience: <Hall> › <Station>"; options "ELF-1001 · 3 years · Polski" + " · prefers <Hall> › <Station>" when set; primary Button "Select" |
| Row | free, cannot place | red "Free: waiting for the Electronics hall responsible or the halls administrator" (Electronics) / "Free: waiting for the halls administrator" |
| Row | free, no free elves | red "Free: no free elves left" |
| Select | no elf chosen | alert "Choose a free elf from the list first." |
| Select | dialog | heading "Select this elf?"; bold "This is a one-way action." + " Are you sure you want to select this elf?"; muted "<code> · <n year(s)> · <Language> → Position n"; when the language is new: warning note (`--warning-soft`) "<Language> is new at this station. Its n current card(s) will need new paper in every language: they go to "Replace the paper card"." or "... No card is current, so none changes now."; Buttons "Yes, select" (primary), "Cancel" (autofocus). Esc = Cancel |
| Remove | dialog | heading "Remove this elf from the station?"; "The elf becomes free again, and any station's responsible can select them."; muted "<code> · <n year(s)> · <Language> ← Position n, <Station>"; Buttons "Yes, remove" (primary), "Cancel" (autofocus) |
| Conflict | 409 | alert "That elf is no longer free." (list reloads) |
| Languages line | always | "Cards at this station come in English, Polski: every language the elves in its positions read, and English, the working language." (names of the derived list) |
| Loading / error | | Skeleton rows / alert with "Try again" |
Edge: 4 positions and 60 free elves: the Select is a long list grouped by station; long option text wraps in the cell.
Accessibility: the dialog traps focus, Esc closes, focus returns to the pressed button; each Select has an aria-label; after a save the table is re-read and the main region keeps focus.

## Screen: Questionnaire (C1; `/questionnaire`; seasonal_elf, santa; R1-41…R1-44, R1-52, R1-56)
Crumbs "Pre-season questionnaire". Layout: optional thank-you note, form panel, (Santa only) count panel.
Components: Panel, native Select, Input, Textarea, RadioGroup, Alert, Button.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Thank-you | after success | info note `role="status"`: bold "Thank you. Your worker code is ELF-3185." then "You will receive your working details by email a few days before the season starts." (or "by post") |
| Form | default | h3 "Before the season"; muted "Every elf fills this in once before the season. No name: your answers are kept under a worker code." |
| Hall | | Select "Hall you have most experience in", "— choose a hall —" |
| Station | | Select "Station you have most experience with": disabled "choose a hall first", then "— choose a station —"; changing the hall resets it and focuses it |
| Years | | Input (numeric) "Years of experience at that station", placeholder "E.g.: 3" |
| Language | | Select "Language you read best", "— choose a language —", English, Polski, Українська, Français |
| Contact | | fieldset legend "How should your working details reach you?", radios "By email" / "By post"; choosing one shows its field and focuses it: Input "Email" (placeholder "elf@npe.example") or Textarea "Postal address" (placeholder "House, street, village, postcode") |
| Contact note | per choice | destructive-soft note, text of R1-52 (three variants), `aria-describedby` of the field |
| Preferred | | Select "Preferred station this season (optional)", "— no preference —", optgroup per hall |
| Errors | submit | alert under the form, values stay: "Choose the hall you have most experience in.", "Choose the station you have most experience with.", "Years of experience is a whole number, from 0 to 99.", "Choose the language you read best.", "Choose how your working details should reach you: by email or by post.", "Write a valid email, like elf@npe.example.", "This email has already filled in the questionnaire.", "Write your full postal address: house or number, street, village or town, and postcode, on separate lines or with commas." |
| Send | default | primary Button "Send"; on success the form empties |
| Count (santa) | default | panel h3 "Answers so far": "<n elf has|elves have> filled in the questionnaire. Each answer is a free elf until a station's responsible selects them for a position." |
Edge: the email or address is never shown back. Accessibility: every input labelled; the error alert is announced; radios in one fieldset.

## Screen: Cards at a station (`/stations/:stationId/cards/:code?`, `/edit`, `/history`; santa, halls_administrator, hall_responsible for Electronics; R1-02…R1-12, R1-16, R1-21…R1-25, R1-32, R1-53)
Purpose: read, print, revise, confirm one card; near-miss note; history.
Layout: crumbs `Halls › <Hall> › <Station> › Cards`; split panel: left "Boards and cards" list grouped by board ("EL-03 · Glowbot panel"), right main. Below 768px the list stacks above the main. First card of the station is shown when no code.
Components: Card, Badge, Tabs (languages), Button, Textarea, Checkbox, Alert.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Card list item | default | "K-014 · Solder the connector"; current item filled `--secondary`, `aria-current="true"`; bell icon + aria-label "Needs update" / "Replace the paper card" when not current |
| Title row | | h2 title (en), Badge: "Current" (secondary), "Needs update" (destructive-soft), "Replace the paper card" (warning-soft) |
| Meta | | "K-014 · EL-01 Controller · Revision 2" |
| Note, needs update | status | destructive note: bold "The board changed: a STOP card hangs at the positions", then "Board EL-01, request R-1: <reason>" (request part omitted if none) and "Update the card so the STOP card can be replaced with the new one." |
| Note, replace paper | status | warning note: bold "Print revision n and replace the paper card", then "The station has n position(s). When the new card hangs in place of the STOP card at every position, confirm the replacement below." |
| Note, new language (C1) | `new_language` set | warning note: bold "A new language at the station: <Language>", then "An elf who reads <Language> joined the station, so the paper card is missing a language. Print revision n in every language of the station and replace the paper card at all n position(s), then confirm below." |
| Language tabs | station reads more than English | one tab per station language (en first; from the placed elves, R1-50), `role=tablist`, arrow keys switch; label "Machine translation" under the tab when the text is machine (R1-23, D-11); English only: no tabs |
| Instruction | default | h3 "Instruction"; numbered steps; "Sample" placeholder picture (PCB drawing) to the right |
| Confirm form | needs_replacement, role may confirm | checkbox "STOP card taken down at every position, the new card hangs" (new-language card: "The card in every language of the station hangs at every position"); Button (warn) "Confirm replacement"; error alert "Tick that the STOP card is taken down at every position and the new card hangs." (new-language card: "Tick that the card in every language of the station hangs at every position.") |
| Print card | default | primary Button "Print card" |
| Print card | needs_update | disabled, `aria-describedby`; red text "Printing is not available: first update the card for the new board." |
| Edit button | `can_edit` (santa, halls_administrator, hall_responsible; station has a role) | "Edit" (current/replace) or "Update card" (needs update); hidden otherwise; for a station with no role the button is hidden and a note reads "No responsible is assigned to this station, so its cards cannot be updated." |
| Change history | button | link "Change history", opens panel "Change history of K-014": table When, Revision, Event, Request (R1-04 copy, incl. "New language at the station (Polski), paper waiting to be replaced"); newest first |
| Near-miss form | default | panel h3 "A near miss with this card"; muted "No name. The note keeps only the card and the month: no shift, no time, nothing about who wrote it. Only the <role or **nobody: no responsible is assigned**> reads it, to fix the card."; label "What happened, or nearly happened"; Button "Leave a note" |
| Near-miss | too short | alert "Describe briefly what happened (a few words at least)." text stays |
| Near-miss | time or shift | alert "Do not give a time or a shift: the note must be anonymous." text stays |
| Near-miss | success | status "Note left. Thank you." field cleared |
Edit mode (`/edit`): muted "New revision: n+1. One step per line."; hint (D-12) "Say how to check the marking. Do not say what a revision means or call a board a reject. Anything that can hurt someone: point to a person, not to paper."; one labelled Textarea per station language (language name label; a single "English" one at an English-only station), prefilled; Buttons "Save revision n+1" (primary), "Cancel". Errors (alert): "The English instruction cannot be empty.", "Every language must have as many steps as the English (n)." Saving returns to the card view.
Loading: Skeleton for list and main. Error: alert with API detail (e.g. 403/409 messages from requirements.md).
Edge: 20+ steps scroll with the page; long step text wraps; confirm API errors appear in the same alert.
Accessibility: one h2; steps are an ordered list; tick boxes 22px (the STOP tick 40px); after save, status note announced (`role="status"`); focus returns to the main region.
Print (R1-25): print stylesheet shows only `#print-area`: 3px border, h1 22pt title in the selected language, code line "K-014 · EL-01 · Soldering · Revision 2", numbered steps 16pt, foot "Printed 2026-12-14 09:00. It hangs until a new revision arrives. Take the old card down and throw it away." Machine-translated language adds the line "Machine translation (not checked by a reader)" under the title.

## Screen: Cards waiting (`/waiting`; santa, halls_administrator; R1-15)
Crumbs "Cards waiting for action". Two panels.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Panel 1 | default | h3 "1. Update the digital card: a STOP card hangs (n)"; table Card (link "K-021 · Fit the terminal"), Board, Where ("Electronics › Soldering"), Responsible (role or red "not assigned"), Revision |
| Panel 1 | empty | "Every digital card matches its board." |
| Panel 2 | default | h3 "2. Print the paper card and hang it in place of the STOP card (n)" same table |
| Panel 2 | empty | "No paper card is waiting to be replaced." |
Below 768px the tables scroll inside the panel.

## Screen: Requests (C1; `/requests`; santa, electronics_technician; R1-05, R1-08, R1-09, R1-55)
Crumbs "Board change requests". Form panel then table panel. Both roles may file.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Form | default | h3 "The mechanic changed a board"; Selects "Hall" ("— choose a hall —", every hall), "Station" ("choose a hall first" disabled, then "— choose a station —"), "Board" ("choose a station first", then "— choose a board —", options "EL-05 · Sensor board (3 cards)"); after a board is chosen a fieldset "Cards that changed: a STOP card hangs in place of each" with one Checkbox per card "K-014 · Solder the connector"; Input "What changed" placeholder "E.g.: new board revision rev E, different connector"; STOP tick (large, red, border 3px) "STOP card hung in place of each selected card, at every position"; Button "Board replaced" (primary, hidden until tick); helper text "The mechanic keeps a stack of STOP cards ready: after changing a board, they hang a STOP card in place of each card the change affects, at once. Not every card of a board changes, so tick only those. The "Board replaced" button appears after the STOP-card tick. The ticked cards become "Needs update"; the board's other cards stay current. A bell appears on the station and the hall." |
| Card box | status needs_update | disabled, suffix muted " (already under a STOP card)" |
| Hall/station/board change | | dependent lists reset (board change clears the ticks), focus moves to the next control |
| Errors | submit | alerts: "Choose a hall.", "Choose a station.", "Choose a board." (client); API: "Describe what changed (a few words at least).", "This station has no cards for this board.", "Tick the cards that changed: at least one.", "Tick that a STOP card hangs in place of each selected card at every position.", "A ticked card already has a STOP card: it cannot be ticked again." Form values stay |
| Success | | request listed on top; form reset |
| Table | default | columns Request ("R-1" bold, created time muted), Where ("Electronics › Soldering"), Board ("EL-01 · Controller", reason muted), Replacement progress (three pills "1. Board changed, STOP cards up", "2. Updated a/n", "3. Paper replaced a/n", done = secondary, waiting = warning-soft; card codes as links for santa, plain text for the technician), State (Badge "Open" warning-soft / "Closed" secondary); newest first |
| Loading / empty | | Skeleton rows; empty "No requests." |

## Screen: Near-miss notes (`/stations/:id/notes`; santa, halls_administrator, hall_responsible for Electronics; R1-32)
Crumbs `Halls › <Hall> › <Station> › Notes`. Info note, bold "Only the <role> sees this page" (the station's role, lower case; "station's responsible" when none) then "In a working version access goes by role. The prototype has no sign-in. Notes are only for fixing the card. They do not go into the incident log and are shown to nobody in the hall." (C1). No role: destructive note "No responsible assigned / Nobody reads these notes." and no notes call (D-33). Other roles: redirect to landing.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Note | open | "2026-11 · K-0xx · Clean the tip" (card link), text, Button "Dealt with" |
| Note | handled | 60% opacity, "· dealt with", no button |
| List | empty | "No notes." |
Order: open first, then newest month. Marking announces "Note marked as dealt with."

## Screen: Report (`/report`; santa; R1-34, SG-11)
Crumbs "Report by hall". Info note "Hall and month only" + text of R1-34.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Halls table | default | columns Hall, "Stations with a role" ("7 of 9"), "Open requests with no role", "Days from request to paper replaced, average" per month with "(n requests)" or "—", "Notes <month>" per month |
| Guide table | default | h3 "Newcomers' questions to the hall's responsible"; muted explainer ("New": the question was not in the binder and was written down. "Already there": the answer was in the binder and the responsible showed the sheet. Hall and month only.); columns per month "New", "Already there", then "Sheets in binders", "Open questions"; limit paragraph "**Limit.** Only questions put to the responsible are counted, not those put to a veteran directly. Fewer new questions is not yet success: newcomers may simply not dare to ask." |
| Loading / error | | Skeleton / alert |
Tables scroll horizontally in their panel on small screens. Zero values show 0. No questionnaire or returner figure (R1-44, R1-57).

## Screen: Station guide (`/stations/:id/guide`; read: santa, halls_administrator, hall_responsible; write: hall_responsible; SG-01…SG-08, SG-12…SG-14)
Crumbs `Halls › <Hall> › <Station> › Station guide`.
Layout: info note, optional flash note, "Find a question" panel (search, three groups), "New question" form, action row. The list is English only (C1, D-71): no language tabs.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Info note | always | bold "The station guide: one binder per station"; "Kept by the hall's responsible (one person per shift). A newcomer looks in the binder first, then goes to the responsible. The responsible searches for the question here. If a question is not in the binder, the responsible writes it down and takes it to the veteran in a batch at the end of the shift, or at once if the newcomer is standing without work. Who asked, when and on which shift is not recorded. Station languages: English." (the list is the derived station languages, e.g. "English, Polski") |
| Flash | after action | `role="status"` info note with the messages of SG-04/05/06/07/08/09 |
| Search | default | label "What the newcomer asks (words from the question or the answer)"; filters as typed |
| Search | no match | "Not in the binder. Write the new question down below." and text copied to the new-question box |
| Groups | default | h4 "Open: waiting for the veteran (n)", "Closed: answered, to be printed (n)", "Printed: in the binder (n)"; empty "None." |
| Question card | default | bold question, Badge ("Open: no answer" destructive-soft, "Closed: answered" warning-soft, "Printed: in the binder" secondary), muted "<Topic> · checked by the <role>, <date>", answer |
| Question actions | printed | primary "Already in the binder: show the sheet"; link "Change the answer" |
| | closed | primary "Print the sheet and contents"; link "Change the answer" |
| | open | link "Enter the veteran's answer" |
| | read-only roles | action buttons hidden |
| New question form (C1) | default | h3 "New question"; Select "Topic"; one Textarea "Question (no name, shift or time)"; muted "Write it in English. It is translated into the station's other languages when the sheet is printed, simulated in the prototype."; Button "Record the question" disabled until text exists |
| New question | errors | alerts of SG-05; typed text stays |
| Action row | default | link-button "January binder review"; Button "Print the whole binder" (disabled when nothing closed or printed) |
| Loading / error | | Skeleton cards / alert with "Try again" |
Edge: 26 questions scroll; long answers wrap.
Accessibility: search input labelled; flash announced politely; buttons have visible names.
Print: sheet and contents use the print area (SG-07 layout): `.pb` page break before each sheet, sheet h1 24pt, lines 16pt, small notes 11pt. Translation blocks: "(Polski, machine translation)" or "Translation to come."

## Screen: Answer (`/stations/:id/guide/:questionId`; hall_responsible; SG-05…SG-07)
Crumbs `… › <Station> › Answer` (Station links to the guide). Panel: h3 question, Badge, muted topic.
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Printed notice | state printed | warning note "The sheet is already in the binder / Changing the answer returns the question to "Closed". The sheet must be reprinted and replaced in the binder." |
| Fields (C1) | default | Input "Question in English"; Textarea "Answer in English" + muted "English is the working language: write the veteran's words here." No language tabs, no translation fields (D-71) |
| Fixed answer | | Button "The veteran shows this"; muted "For what must be shown by hand or judged, or what can hurt someone: the sheet will say only "A veteran shows this at the station. Call them."" fills the answer |
| Role | default | Select "Which veteran checked it (role, no name)" with the five station roles in lower case |
| Tick | default | checkbox "I read the answer back to the veteran, and the veteran confirmed it" |
| Errors | submit | alerts of SG-06; typed text and role stay |
| Success | | back to the guide with the flash |
Buttons "Save the answer" (primary), "Cancel" (to the guide).

## Screen: January review (`/stations/:id/guide/review`; hall_responsible writes; SG-09, SG-10)
Info note "January: two days at the station" + "The responsible reads the binder aloud, and the veteran says what is true. The veteran writes nothing. Each sheet is confirmed, corrected or removed. Then the binder is printed again."
| Element | State | Behaviour and copy |
| --- | --- | --- |
| Talk form | default | h3 "Talk with the veteran, season <year>"; muted "The responsible writes down what the veteran says. No names."; Textareas "What changed at the station this season?", "What was missing from the binder?", "What in the binder is no longer true?"; Button "Save the talk" |
| Talk | errors | "Write down at least one of the veteran's answers." / "Remove names, shifts and times: we record only the station."; success flash "Talk saved." |
| Sheets table | default | h3 "Sheets in the binder"; columns Question (bold, muted "<topic> · <state label>"), Checked (date or "—"), Action: "Confirmed", "Correct" (link to Answer), "Remove" |
| Remove | armed | the row shows "Remove for good" (warn) and "No"; anything else disarms |
| Empty | | row "The binder is empty." |
| Print | | Button "Print the whole binder" disabled when empty |
Flash copy: `"<q>": confirmed, new check date <date>.` and `"<q>" is removed from the binder. It will not be in the next print.`

## Not built
Workers list and "Workers: n" link (replaced by Positions, R1-46); a "Working as" select in the header (replaced by Log out, R1-39); per-language question and answer fields and list language tabs in the guide (D-71); interim-card screens 11–13 and review-date screen 14 (removed steps; R1-31, D-2); STOP-card print; hazardous-station marks; falling snow; "Reset demo"; external fonts (D-13, D-22); night view (D-10); a returner count or questionnaire count in the Report (R1-44, R1-57); any screen showing an email or postal address (R1-45).
