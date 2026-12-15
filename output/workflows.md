# Workflows: Station Cards prototype ("Картки станцій")

> **Status.** Written by an AI agent (Claude), acting as business analyst and QA, on 15 December 2026. Not reviewed by the team. It records what the prototype at `http://127.0.0.1:8080/` did when driven in a browser with Playwright, compared against [`business-statement.md`](../business-statement.md) (Bench Guide v3.2). The served page is byte-identical to [`prototype/app/index.html`](../prototype/app/index.html). Nothing in the prototype was changed.

## How to read this document

Every step carries one of four evidence tags:

| Tag | Meaning |
| --- | --- |
| **[O] Observed** | Done in the browser; the screen or stored state showed the result. |
| **[S] Simulated** | The prototype only *records a claim* that something happened in the physical world (for example a tick box saying a paper card was hung). The app cannot know whether it is true. |
| **[I] Inferred** | Read from on-screen text or source code but not run end to end (for example printing to real paper). |
| **[M] Missing** | Required by the business statement; no screen, control or state for it exists. |

`BS Lnn` points to a line in `business-statement.md`. Requirement IDs (`BR-nn`) are defined in [requirements-coverage.md](requirements-coverage.md).

**Test environment.** Chromium via Playwright MCP, 1280×800 and 375×812. Demo data reset with **Скинути демо** before and after testing. `window.print` was stubbed in the page during testing so the print layout could be captured without a dialog; print output was checked with print-media emulation, not on paper. Screenshots: [`output/screens/`](screens/).

## 1. Application map

The UI is in Ukrainian. There is **no login and no role selection**: every user can do everything. The notes page says so itself: "У робочій версії вхід — за роллю. У прототипі входу немає." [O]

```mermaid
flowchart TD
    H["Холи (Halls)<br/>route /halls<br/>6 hall tiles, bell = open requests"] --> HS["Hall › Станції<br/>route /hall/:id<br/>station tiles: role, hazard flag,<br/>bell, 'hang interim now', overdue reviews"]
    HS --> SC["Station › Картки<br/>route /station/:id/cards/:code<br/>boards + cards, card detail, print,<br/>interim / replace / review panels, near-miss form"]
    HS --> SP["Station › Посади<br/>route /station/:id/positions<br/>what to swap at each position"]
    HS --> SN["Station › Записки<br/>route /station/:id/notes<br/>near-miss notes, mark reviewed"]
    SC --> E["Card › Edit<br/>…/:code/edit<br/>new revision, 3 languages"]
    SC --> HI["Card › Історія змін<br/>…/:code/history<br/>event log"]
    NAV["Top nav"] --> T["Картки (n)<br/>route /todo<br/>factory-wide work queue"]
    NAV --> R["Запити (n)<br/>route /requests<br/>new change request + list"]
    NAV --> REP["Звіт<br/>route /report<br/>hall × month counts"]
    NAV --> H
    F["Footer: Скинути демо"] -.-> H
    X["Unknown route / card"] --> NF["'Не знайдено' + link home"]
```

| Screen | Route | Verified |
| --- | --- | --- |
| Halls | `#/halls` | [O] 6 halls; Electronics bell 3; "Без тимчасової картки: 2" |
| Stations of a hall | `#/hall/1` … `#/hall/6` | [O] Electronics 9 stations; Woodcraft 3, one with "Відповідального не призначено" |
| Station cards / card detail | `#/station/:id/cards[/:code]` | [O] |
| Card edit | `…/:code/edit` | [O] |
| Card history | `…/:code/history` | [O] |
| Positions | `#/station/:id/positions` | [O] |
| Near-miss notes | `#/station/:id/notes` | [O] |
| Cards (work queue) | `#/todo` | [O] |
| Requests | `#/requests` | [O] |
| Report | `#/report` | [O] |
| Not found | any unknown id | [O] "Не знайдено" |

## 2. Actors

| Actor in the business statement | Where they appear in the prototype | Evidence |
| --- | --- | --- |
| Setup technician (writes and verifies cards; BS L96–L100) | Only as a **role label** on a station ("Відповідає: технік налагодження"). No way to act *as* a technician. | [O] |
| Shift / hall lead (pulls cards, handover; BS L104–L106) | Role label "керівник зміни" on some stations; used as fallback "ask" role on interim cards for stations with no owner. | [O]; fallback [O] on K-146 |
| Quality (classifies stations; BS L97, L102) | Role label "технік якості" on Тестування / Перевірка. No classification function. | [O] / [M] |
| Note-taker in bench card sessions (BS L85, L96) | Not present. | [M] |
| Newcomer / returner / late starter (paper only; BS L79) | Not modelled; correct, the app keeps no elf records. They meet only printed cards. | [O] (absence) |
| "Someone" who files a change request | Any user on the **Запити** tab; requester is not recorded. | [O] |
| Anyone (near-miss note) | Any user on any card. | [O] |
| IT, Council, Helga (governance; BS L143–L147) | Not in the app; the report states "Мінімальний розмір групи ще не встановлено: це вирішує Рада". | [O] text |

## 3. Card lifecycle as built vs as specified

### 3.1 State machine observed in the prototype

Card states held in stored data: `current` (Чинна), `needs_update` (Потрібне оновлення), `replace_paper` (Замініть паперову), plus a boolean `interimUp` on hazardous stations and a `reviewDue` date.

```mermaid
stateDiagram-v2
    [*] --> Current: seed data
    Current --> NeedsUpdate: change request for the card's board (WF-02)
    NeedsUpdate --> NeedsUpdate_Interim: hazardous station: tick + "Тимчасова висить" (WF-03)
    NeedsUpdate --> ReplacePaper: save new revision (WF-04)
    NeedsUpdate_Interim --> ReplacePaper: save new revision (WF-04)
    Current --> ReplacePaper: edit without any request (WF-09)
    ReplacePaper --> Current: tick + "Підтвердити заміну" (WF-05)
    ReplacePaper --> NeedsUpdate: another request on same board (observed via R-5)
    Current --> Current: review tick + "Переглянуто, без змін" (WF-07)
    note right of NeedsUpdate: printing blocked
    note right of NeedsUpdate_Interim: interim step is optional:\nK-139 went to ReplacePaper without it
```

### 3.2 Lifecycle in the business statement (BS L83–L94) and the gap

```mermaid
flowchart LR
    S["Bench card session [M]"] --> D["Draft [M]"]
    D -->|"Technician runs the station [M]"| L["LIVE card · Rev C<br/>[partial: 'Чинна', numeric revision]"]
    L -->|"Revision seen at the bench [partial: board-level request]<br/>or lead pulls a wrong card [partial: free edit]"| R["Needs re-verify<br/>[O: 'Потрібне оновлення']"]
    R -->|"Safety station"| X["Stop Card on the hook<br/>[partial: interim card, optional, other wording]"]
    R -->|"Plain station stays open"| V["Technician verifies new revision<br/>[M: no verification step]"]
    X --> V
    V --> L
    L --> P["Printed card [O], Change strip [M],<br/>First-Hour Walk [M]"]
    L --> H["Revision history, roles only<br/>[partial: events only, no role, old text lost]"]
```

## 4. Observed workflows

### WF-01 Browse to a station card

- **Actors:** any user (no login). **Preconditions:** app loaded; seed data present.
- **Requirements:** BR-01, BR-02, BR-38 (hall level).

| # | Step | Result | Tag |
| --- | --- | --- | --- |
| 1 | Open `#/halls` | 6 hall tiles; Electronics shows bell **3** and "Без тимчасової картки: 2" | [O] |
| 2 | Click **Electronics** | 9 station tiles; each with positions, card count, responsible role; Паяння and Ремонт плат marked "Небезпечна станція"; bells 2 / 1 / 3 | [O] |
| 3 | Click **Картки: 7** on Паяння | Left: boards EL-01/02/03 with cards and status badges. Right: first card K-014 "Чинна · Редакція 2 · Перегляд до 2027-06-11", 3 steps, "Зразок" placeholder | [O] |
| 4 | Switch tab **English / Polski** | Only the steps change language; title, labels and metadata stay Ukrainian | [O] |
| 5 | Breadcrumb "Паяння" | Links to `#/hall/1`, not to the station | [O] (minor defect) |

**Alternative path:** unknown station or card id → "Не знайдено" with a link to the halls [O].

### WF-02 Raise a board change request ("revision seen")

- **Actors:** anyone; requester not recorded. **Trigger:** a board changed (BS L100 says the technician at the bench marks "revision seen").
- **Requirements:** BR-14, BR-16.

```mermaid
flowchart TD
    A["Запити tab"] --> B{"Board chosen?"}
    B -- no --> E1["'Оберіть плату.'"]
    B -- yes --> C{"Reason ≥ 5 chars?"}
    C -- no --> E2["'Опишіть, що змінилось…'<br/>(input kept)"]
    C -- yes --> D{"Board has cards?"}
    D -- no --> E3["'Для цієї плати ще немає карток.'<br/>(not reachable with seed data)"]
    D -- yes --> F["Request R-n created, status Відкритий"]
    F --> G["Every card of that board, on every station → 'Потрібне оновлення'<br/>printing blocked; history entry"]
    G --> H["Bells: hall + station; nav counters update"]
    G --> I{"Station hazardous?"}
    I -- yes --> J["Red 'Повісити тимчасову зараз' → WF-03"]
    I -- no --> K["Card waits for new revision → WF-04"]
```

| # | Step | Result | Tag |
| --- | --- | --- | --- |
| 1 | Submit empty form | "Оберіть плату." | [O] |
| 2 | EL-01 + reason "rev" | "Опишіть, що змінилось (хоча б кілька слів)."; board and text kept | [O] |
| 3 | EL-01 + valid reason, while R-1 on EL-01 is still open | **Accepted** as R-5. R-1 progress dropped from "Тимчасові 2/2 · Оновлено 2/3 · Папір 1/3" to "1/2 · 0/3 · 0/3"; K-015 (already at revision 2, awaiting paper) went back to "Потрібне оновлення" | [O] defect GAP-08 |
| 4 | WC-02 (hazardous lathe, no owner) | R-6 created; K-146 shows interim panel; interim card says "Спитай: керівник зміни" | [O] |
| 5 | "Board has no cards" check | Every seed board has cards, so it cannot be triggered from the UI | Not verifiable |

**Differences from the business statement:** the trigger is **per board, factory-wide**, raised from a central tab, not "revision seen" marked by the technician on a card at the bench; no requester role; no station context.

### WF-03 Hazardous station: interim card ("Stop Card")

- **Actors:** anyone. **Preconditions:** card in "Потрібне оновлення" on a station flagged hazardous.
- **Requirements:** BR-17, BR-23, BR-24, BR-30.

| # | Step | Result | Tag |
| --- | --- | --- | --- |
| 1 | Open K-021 (Паяння) after R-2 | Red box "Небезпечна станція: зніміть стару картку зараз… Повісьте на кожну посаду (3) тимчасову картку… Порожнього гачка не лишайте." | [O] |
| 2 | **Тимчасова висить** without tick | "Поставте позначку, що стару картку знято й тимчасова висить." | [O] |
| 3 | **Друкувати тимчасову картку** | Print layout: "ТИМЧАСОВА КАРТКА · K-021 · Монтаж клеми · Паяння / Плату EL-02 змінено (R-2). Стара інструкція більше не чинна. / Не вгадуй. Не вмикай і не продовжуй сам. / Спитай: технік налагодження." ([screen](screens/05-print-interim-K-021.png)) | [O] layout, [I] paper |
| 4 | Tick + **Тимчасова висить** | Panel becomes "На станції висить тимчасова картка … з 2026-12-15 12:04"; hall "Без тимчасової картки" drops; history "Стару знято, висить тимчасова" | [O] + [S] (the hook itself) |
| 5 | **Skip path:** on K-139 (Ремонт плат, no interim) go straight to edit and save | Accepted. Card moves to "Замініть паперову", red warning disappears, history has **no** interim entry; after confirm the card is "Чинна" | [O] defect GAP-01 |

```mermaid
flowchart LR
    N["Needs update on hazardous station"] --> Q{"Interim confirmed?"}
    Q -- "yes (tick)" --> U["interimUp = true"] --> W["Edit → save revision"]
    Q -- "no — still allowed" --> W
    W --> RP["Замініть паперову"] --> C["tick 'Тимчасову/Стару картку знято… нова висить'"] --> CUR["Чинна; interimUp cleared"]
```

### WF-04 Update a card (new revision)

- **Actors:** intended "the responsible role"; actually anyone. **Preconditions:** any card (current or out of date).
- **Requirements:** BR-06, BR-09, BR-36.

| # | Step | Result | Tag |
| --- | --- | --- | --- |
| 1 | **Оновити картку / Редагувати** | Three text areas (UK, EN, PL), one step per line, "Нова редакція: 2" | [O] |
| 2 | Ukrainian with 4 lines, EN/PL with 3 | "У кожній мові має бути стільки ж кроків, скільки українською (4)." **Typed text is discarded**, form re-renders with stored text | [O] defect GAP-15 |
| 3 | Ukrainian empty | "Українська інструкція не може бути порожньою." | [O] |
| 4 | Valid 3/3/3 lines | Revision 2 saved; status "Замініть паперову"; review date reset to today + 6 months (2027-06-15); history "Нова редакція, чекає заміни паперу" | [O] |
| 5 | Save with **no text change** (K-139, K-100) | Accepted as a new revision | [O] GAP-16 |
| — | Old revision text | Overwritten in stored state; not viewable anywhere | [O] GAP-05 |
| — | "Technician has run the station" check | No such field or step | [M] GAP-03 |

### WF-05 Print and replace the paper card

- **Requirements:** BR-09, BR-10, BR-11, BR-13, BR-19, BR-37.

| # | Step | Result | Tag |
| --- | --- | --- | --- |
| 1 | Print on an out-of-date card | Button disabled; "Друк недоступний: спершу оновіть картку під нову плату." | [O] |
| 2 | Print a current card (K-014) | "Паяння роз'єму / K-014 · EL-01 · Паяння · Редакція 2 / steps / Надруковано 2026-12-15 12:04. Висить, доки не надійде нова редакція. Стару картку зніміть і викиньте." ([screen](screens/03-print-card-K-014.png)) | [O] layout |
| 3 | Print with English tab selected (K-100) | English title and steps; **Ukrainian** station name, "Редакція", footer | [O] GAP-11 |
| 4 | On "Замініть паперову": confirm without tick | "Поставте позначку, що стару картку знято з усіх посад." | [O] |
| 5 | Tick + **Підтвердити заміну** without printing first | Accepted; card "Чинна"; R-2 closed automatically; bells and counters drop (Картки 6→5, Запити 3→2) | [O]; GAP-17 |
| — | Printed card lacks: last-verified date, verifier role, role to call, safety wording, blame-free "stop and call" line | — | [M] GAP-04 |

### WF-06 Request progress and auto-close

| Step | Result | Tag |
| --- | --- | --- |
| Requests list shows per request: "1. Запит · Тимчасові x/y · 2. Оновлено x/n · 3. Папір замінено x/n", linked cards, Відкритий/Закрито | [O] |
| After K-021 became current, R-2 showed 1/1 · 1/1 · 1/1 and "Закрито" | [O] |
| Two open requests on the same board share cards; closing cards closes both | [I] from R-1/R-5 counters |

### WF-07 Periodic review ("Перегляд до")

- **Requirements:** partly BR-06 (station check), extra feature EXT-03.

| # | Step | Result | Tag |
| --- | --- | --- | --- |
| 1 | Open K-136 (review date 2026-11-25 passed) | Status still **"Чинна"** and printable; amber box "Термін перегляду минув…" | [O] GAP-18 |
| 2 | **Переглянуто, без змін** without tick | "Поставте позначку, що картку звірено на станції." | [O] |
| 3 | Tick "Звірено на станції…" + confirm | Review date → 2027-06-15; revision stays 1; history "Переглянуто, без змін" | [O] + [S] |

### WF-08 Near-miss notes (submit and triage)

- **Note:** the business statement **excludes** this feature on purpose (BS L181). See BR-57.

| # | Step | Result | Tag |
| --- | --- | --- | --- |
| 1 | "брак" (too short) | "Опишіть коротко, що сталося (хоча б кілька слів)." | [O] |
| 2 | "О 14:30 брак поклали не в той ящик" | "Не вказуйте час чи зміну: записка має бути анонімною." Text kept | [O] |
| 3 | "Night shift: Mira put the reject in the wrong box at 2pm" | **Saved**: a name, a shift and a time stored verbatim with card and month | [O] defect GAP-02 |
| 4 | Open `#/station/7/notes` | Banner "Цю сторінку бачить лише технік якості" but no access control; notes listed with month and card | [O] |
| 5 | **Розглянуто** | Note greyed out | [O] |
| — | Station with no owner (Токарний верстат) | Form text reads "Читає лише ніхто: відповідального не призначено, щоб виправити картку." (broken sentence) | [O] GAP-20 |

### WF-09 Ad-hoc correction (edit without a request)

| Step | Result | Tag |
| --- | --- | --- |
| Edit current K-100, save | Revision 2, "Замініть паперову", history entry with request "—"; no reason field | [O] GAP-14 |

This is the closest the prototype has to "lead pulls a wrong card" (BS L87), but there is no pull action, no reason, no withdrawal record.

### WF-10 Work queue and positions (nearest to handover)

| Screen | Result | Tag |
| --- | --- | --- |
| **Картки** tab | Four groups: "Зараз: небезпечні станції без тимчасової картки", "1. Оновити цифрову картку", "2. Надрукувати й замінити паперову", "3. Переглянути: термін минув"; each row: card, board, hall › station, role, revision | [O] |
| **Посади** (Паяння) | "На кожній посаді висить повний набір паперових карток станції (7)." Table per position: cards hanging, to replace (K-015), stale without new revision, hang interim now | [O] |
| Shift handover view, Change strip, night view | Not present | [M] |

### WF-11 Hall report

- **Requirements:** BR-38 to BR-47.

| Column | Example (Electronics after testing) | Tag |
| --- | --- | --- |
| Станцій з роллю | 9 з 9 | [O] |
| Перегляд прострочено | 2 | [O] |
| Відкриті запити без ролі | 0 (Woodcraft 1 after R-6 on the ownerless lathe) | [O] |
| Днів від запиту до заміни паперу, **середнє** | 2.9 (запитів: 1) | [O] |
| Записок 2026-10 / 11 / 12 | 0 / 1 / 2 | [O] |

Header: "Лише хол і місяць. Жодного числа на посаду, зміну чи ельфа… Мінімальний розмір групи ще не встановлено: це вирішує Рада." Cells of 1 and 2 are shown. [O]

### WF-12 Persistence and reset

| Step | Result | Tag |
| --- | --- | --- |
| State stored under `localStorage["npe-cardflow-v4"]` (halls, stations, positions, boards, cards, requests, history, notes) | [O] |
| **Скинути демо** restores seed data and returns to halls | [O] |
| No network calls other than the page and a missing `favicon.ico` (404) | [O] |
| Layout at 375 px: no horizontal overflow on Requests | [O] |

## 5. Workflows required by the business statement but absent

| ID | Workflow (BS reference) | Actors | Status |
| --- | --- | --- | --- |
| MW-01 | Bench card session → Draft card (L85, L96) | Technician, note-taker | [M] No card creation, no Draft state |
| MW-02 | Station-run verification before a card counts as current (L97, L150) | Technician | [M] |
| MW-03 | "Revision seen" marked at the bench on one card (L100) | Technician | Partial: board-level request (WF-02) |
| MW-04 | Classify stations; unclassified stations blocked with Stop Card (L102, L149) | Technicians + Quality | [M] Hazard flag is fixed seed data |
| MW-05 | Lead pulls a card; only a technician puts a new revision up at safety stations; unrecovered spares logged (L104–L105) | Shift lead, technician | [M] |
| MW-06 | Shift handover against the Change strip (L106) | Lead | [M] (Positions screen is a partial aid) |
| MW-07 | Print First-Hour Walk and Change strip for every arrival (L92, L109) | Lead | [M] |
| MW-08 | Hollow page link + rule-based flags (placeholder, no owner, other version) (L98) | Technician | [M] |
| MW-09 | Tally items → card steps (L101) | Technician | [M] |
| MW-10 | Personal login, role-based permissions (L144–L145) | All users, IT | [M] |
| MW-11 | Weekly hall snapshot with small-cell suppression (L117–L118) | Report reader | [M] |

```mermaid
flowchart TD
    subgraph Required_and_missing["Required by BS, not in prototype"]
      MW01["MW-01 Bench session → Draft"] --> MW02["MW-02 Station-run check → LIVE"]
      MW02 --> MW07["MW-07 Walk + Change strip"]
      MW04["MW-04 Classify stations / block unclassified"]
      MW05["MW-05 Pull & put back, unrecovered spares"] --> MW06["MW-06 Handover vs Change strip"]
      MW10["MW-10 Personal login + roles"]
    end
    subgraph Built["Built in prototype"]
      WF02["WF-02 Board request"] --> WF03["WF-03 Interim (optional)"] --> WF04["WF-04 New revision"] --> WF05["WF-05 Print + replace"]
      WF07["WF-07 Periodic review"]
      WF08["WF-08 Near-miss notes (excluded by BS)"]
      WF11["WF-11 Hall report"]
    end
    MW02 -. "would gate" .-> WF05
    MW10 -. "would gate" .-> WF04
```
