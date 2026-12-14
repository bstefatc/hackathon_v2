> **Status.** Proposed by Maksym Dragomirov on 14 December 2026, drafted with AI agents (Claude Opus 5.5 and GPT-6.3 Astra). Builds on Oleg Kuts's [Bench Guide v3.2](../../oleg-bench-guide-v3-1/README.md). Not reviewed by the team. Not a team decision.

# Design

**Version 2 · 14 December 2026.** This replaces the v1 "office paper" design, which the author rejected as "dead". Chosen direction: **A + B**. A's role-guided start ("What do you need to do?") is combined with B's advent board of station doors, in a warm Christmas workshop palette. The brief: "user friendly, easy to use for everyone, accessible and with some Christmas mood", for Santa and his staff.

## Overview

**Identity.** The North Pole workshop's own tool: warm, festive and plain-spoken. It should feel like opening a door on an advent calendar, and every door says clearly whether a station is safe to start. The festive layer (evergreen, cranberry, gold, gift tags, a light snow pattern) never competes with safety information. A Stop always reads as a Stop.

**Audience and scene.** Setup technicians, shift leads, Quality and hall admins, many of them occasional users and some reading English as a second language (A-110), at a hall-office PC or a tablet, day and night. So: start with the task rather than the menu, use plain words, larger type and big targets.

**Hierarchy.** (1) "What do you need to do?", with role-based task buttons. (2) The whole hall at a glance: 10 station doors. (3) One station: its card plus "What happens next", with one big action. (4) History and sources, tucked below.

| Surface | Impeccable mode | Why |
|---|---|---|
| Home: greeting, task buttons, advent board | Operate | Start a task, see the hall's state at once |
| Station page: card and next step | Operate | Do one thing: print, report a problem, write or check a card |
| Guided flows (put up a card, report a problem, sort a station) | Operate | Step by step, one decision per step |
| Print previews | Read | Floor readers, gloves on, at arm's length (HAL-23) |
| Handover, Report | Operate / Read | A checklist each shift. Equipment counts |

| Product and reference path or URL | Revision or date and surface inspected | Useful principle | Original adaptation | What to avoid |
|---|---|---|---|---|
| [Redesign options sheet](redesign-options.html) (14 Dec 2026), options A, B and C, **seen by the author** | Three sketches | A: start with the task. B: the whole hall in one look | A+B merged | C's dark night theme (not chosen) |
| v1 build captures (not in this folder) | 14 Dec 2026, **seen** | The card-centred station page works | Kept the card as the centre of the station page | Grey office mood, small type, dense rails |
| The team's earlier station-cards prototype (S-310) | Screenshot, seen | Hall → station drill-down | Doors instead of lists | Bordered boxes inside bordered boxes |

## Colors

Strategy: **Full palette, festive.** Evergreen leads, cranberry means Stop, gold marks doors and highlights, all on a warm snow-white ground. The author asked for this explicitly ("Christmas mood"), so the warm ground is a brief requirement here, not a default.

| Token | Value | Use |
|---|---|---|
| `--ground` | `#fbf7f0` | Page (warm snow white) |
| `--surface` | `#ffffff` | Doors, cards, panels |
| `--ink` | `#1d2b24` | Text |
| `--ink-muted` | `#4e5b55` | Secondary text |
| `--evergreen` | `#1f5c43` | Header band, primary buttons, links, focus ring |
| `--evergreen-tint` | `#e8f2ec` | Task-button icon wells, selected door |
| `--gold` | `#e0a82e` | Door frames, highlights (non-text) |
| `--gold-soft` | `#fdf1d2` | Seasonal banner, door hover |
| `--ready` / `--ready-tint` | `#14532d` / `#dff0e5` | "Ready to use" |
| `--stop` / `--stop-tint` | `#9b1c1c` / `#fde2e2` | "Stop · ask the shift lead" |
| `--fixing` / `--fixing-tint` | `#7a4a00` / `#fff1d6` | "Being fixed · station open" |
| `--nocard` / `--nocard-tint` | `#5b4a2e` / `#f4efe6` | "No card yet" |
| `--unsorted` / `--unsorted-tint` | `#4a5563` / `#eef0f3` | "Not sorted yet" |

Every status pairs a **word**, a **shape** (check circle, octagon, triangle, empty circle, diamond) and a colour.

**Measured contrast** (WCAG 2 formula, 14 Dec 2026, from the tokens in `src/index.css`):

| Pair | Ratio |
|---|---|
| ink on ground · on gold-soft | 13.82 · 13.13 |
| ink-muted on ground · on surface | 6.66 · 7.11 |
| white on evergreen (header, primary buttons) | 7.86 |
| evergreen on ground (links) · on evergreen-tint | 7.36 · 6.87 |
| ready / stop / fixing / no card / unsorted on their tints | 7.69 / 6.66 / 6.70 / 7.44 / 6.64 |
| white on stop (Stop door tag) | 8.15 |
| gold door frame on white (non-text) | 2.14. Decorative only: doors are identified by their number, name and status text, not the frame |

## Typography

- **Nunito** (700, 800): headings, buttons, door names. Rounded and friendly.
- **Atkinson Hyperlegible** (400, 700): body text, labels, card steps. Designed for low-vision legibility.
- **Lexend** (600, 700): door numbers, revision codes (`Rev C`), large numerals.
- All self-hosted with @fontsource. No runtime fetch.
- Base 18 px. Scale 14 / 16 / 18 / 22 / 28 / 34. A **Larger text** switch raises the base to 21 px, and the layout reflows.

## Layout

- 8 px grid. Spacing 8 / 12 / 16 / 24 / 32 / 48.
- **Header band** (evergreen, faint static snowflake pattern): app name, hall, role picker ("I'm a…"), Larger text, Demo menu.
- **Home:** a greeting with the date and "10 days to Christmas Eve", then 3 role task buttons in a row (stacked on a phone), then the advent board: 5 × 2 doors on desktop, 3 columns on a tablet, 2 on a phone. A status legend sits under the board.
- **Station page:** a breadcrumb back to the hall. Card on the left, "What happens next" on the right (stacked under 900 px). One primary action, 56 px tall. History and the linked Hollow page sit in a collapsible "More about this card" below.
- **Guided flows:** a single column, max 640 px, with "Step 1 of 3". Back and Cancel are always visible.
- No horizontal scroll at 390 px.

## Elevation & Depth

Doors and cards sit on white with a soft shadow (`0 2px 0 rgba(29,43,36,.06), 0 6px 16px rgba(29,43,36,.08)`). The printed card has a slightly stronger "paper" shadow. Dialogs are used only for confirming an irreversible step.

## Shapes

Radius 14 px for doors, cards and task buttons. 10 px for inputs and buttons. Status tags are gift-tag pills with a notch and a punched hole. Doors have a 3 px gold frame. A Stop door has a cranberry frame and a stop tint. A dashed frame means no card yet or not sorted. Targets are at least 48 px. Primary actions are 56 px.

## Components

shadcn/ui (Base UI) primitives restyled to the tokens. Domain components: `Greeting`, `TaskButtons` (per role), `AdventBoard` + `StationDoor`, `StatusTag`, `StationPage`, `NextStep` (one primary action per role and state, in plain words), `BenchCard` and `StopCard` (print), `GuidedFlow` (stepper), `HandoverList`, `HallReport`, `LargerTextToggle`.

Plain-language labels (the proposal term is kept in small text where it matters):

| State | Label on screen | Proposal term |
|---|---|---|
| VERIFIED | Ready to use | Verified · Rev X |
| STOP_CARD | Stop · ask the shift lead | Stop Card |
| PULLED_OPEN | Being fixed · station open | Pulled |
| NO_CARD | No card yet | — |
| UNCLASSIFIED | Not sorted yet | Unclassified |

Task buttons by role:
- Technician: "Put up a new card", "Check a card", "Fix a card that was taken down".
- Shift lead: "Something looks wrong", "Do the handover", "Print a card".
- Quality: "Sort a station (safety or plain)", "Check a card".
- Hall admin: "See the hall report", "Check a card".

Motion: door hover lifts 2 px over 150 ms. A success state shows a small gold sparkle (one SVG, 400 ms). Snow is static. All motion is off under `prefers-reduced-motion`.

## Do's and Don'ts

- Do keep Stop unmistakable: cranberry, an octagon and the word "Stop" on its own line. Never put a festive ornament on a Stop door.
- Do use plain words. One action per screen.
- Do mark synthetic data and the footer disclaimer.
- Don't use emoji or Unicode glyphs as icons (lucide or inline SVG only). No animated snow, no gradients on text, no sound. Never let gold carry text.
- QA checks: 4.5:1 text contrast, every journey by keyboard, Larger text reflows without clipping, 390 px without horizontal scroll.
