> **Presentation example only.** User-provided historical report. Its project-specific facts, IDs, priorities (different from this skill), effort estimates and percentages are illustrative, not audit evidence or scoring authority. Some displayed percentages may not reconcile with the table; use the mandatory current report reference and recalculate from the current audit. Do not reproduce example content in a new audit.

# Problem-to-workflow coverage: Bench Guide v3.2 vs the Station Cards prototype

> **Status.** Written by an AI agent (Claude) on 15 December 2026. Not reviewed by the team. Derived only from the other three output documents: [workflows.md](workflows.md) (WF / MW workflows), [requirements-coverage.md](requirements-coverage.md) (BR requirements and their status) and [gap-analysis.md](gap-analysis.md) (GAP items and open questions Q-nn). No new browser testing was done for this file. Effort sizes are the author's estimates for discussion, not commitments.

> **Problem list.** The request listed "Moved returners starting over" twice. The fourth problem in [`business-statement.md`](../business-statement.md) (L68) is **Retiring know-how: we aim to PRESERVE it**, so that is used as Problem 4.

## The four problems

| # | Problem (BS line) | Promise | Root cause in BS | Can the app address the root cause? |
| --- | --- | --- | --- | --- |
| P1 | Wrong or stale bench cards (L27) | **SOLVE** | Nobody owns the cards; no route tells the bench a board revision changed (L41). | Partly. It can give each station a responsible role and record the change. It cannot appoint an owner (BS L156–L160). |
| P2 | Repeat interruptions (L43) | **REDUCE and MEASURE** only | Nobody plans October teaching (L52). | Barely. The app's only lever is turning sorted routine tally questions into card steps. Planning hours is organisational. |
| P3 | Moved returners starting over (L56) | **REDUCE** | ElfHR places by start date; nobody owns the placement rule (L66). | No. The pilot answers with paper (Walk, Change strip) and a spoken welcome. Placement stays out of scope (L176). |
| P4 | Retiring know-how (L68) | **PRESERVE** | No handover programme or successor list; paper carries only part (L75). | Partly. Bench card sessions and a full revision history keep what paper can carry. |

## 1. Coverage at a glance

### 1.1 Requirement status per problem

Each requirement `BR-nn` is assigned to the problem it mainly serves. BR-05 (bench card session → Draft) serves both P1 and P4 and is counted in both rows. Platform, privacy and governance requirements that serve all problems are in a separate "Cross-cutting" row.

| Problem | Fully | Partial | Not covered | Contradictory | Not verifiable | Total | **Delivery coverage*** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P1 Stale cards | 1 | 12 | 9 | 1 | 3 | 26 | **30%** |
| P2 Interruptions | 0 | 0 | 1 | 0 | 2 | 3 | **0%** |
| P3 Returners | 1 | 0 | 3 | 0 | 3 | 7 | **0%** |
| P4 Know-how | 1 | 1 | 3 | 0 | 0 | 5 | **13%** |
| Cross-cutting | 5 | 2 | 3 | 3 | 2 | 15 | **46%** |
| **All (distinct)** | **8** | **15** | **18** | **4** | **10** | **55** | **29%** |

\* *Delivery coverage* = (Fully + ½ × Partial) ÷ (requirements that can be checked), **leaving out "must not do" requirements** that are met just because nothing was built: BR-55 (P3, no Year 2 features) and BR-54 (P4, no readiness counts). Counting those as delivered would show P3 at 25% and P4 at 30%, which overstates what was built.

```mermaid
xychart-beta
    title "Delivery coverage by problem (%)"
    x-axis ["P1 Stale cards", "P2 Interruptions", "P3 Returners", "P4 Know-how", "Cross-cutting"]
    y-axis "Coverage %" 0 --> 100
    bar [30, 0, 0, 13, 46]
```

### 1.2 Heat map: required capability × state

Legend: 🟩 built and working · 🟨 partly built · 🟥 missing · 🟪 contradicts the statement · ⬜ outside the app / cannot be checked

| Capability | P1 | P2 | P3 | P4 | Workflow | BR | Gap |
| --- | :-: | :-: | :-: | :-: | --- | --- | --- |
| Bench card session → Draft card | 🟥 | | | 🟥 | MW-01 | BR-05 | GAP-21 |
| Station-run check makes a card current | 🟥 | | | | MW-02 | BR-06 | GAP-03 |
| "Revision seen" flags the card | 🟨 | | | | WF-02 / MW-03 | BR-14 | GAP-23, GAP-08 |
| Print blocked while out of date | 🟩 | | | | WF-05 | BR-14 | — |
| Stop Card on safety stations | 🟨 | | | | WF-03 | BR-17, BR-28 | GAP-01 |
| Stop Card wording, unclassified stations blocked | 🟪 | | | | MW-04 | BR-22, BR-23 | GAP-07 |
| Plain station stays open | 🟩 | | | | WF-02 | BR-18 | — |
| New revision in all languages | 🟨 | | | | WF-04 | BR-34 | GAP-15, GAP-16 |
| Card print: revision code, verified date, verifier role, safety line | 🟨 | | | | WF-05 | BR-10 to BR-13 | GAP-04 |
| Replace paper and close the request | 🟨 | | | | WF-05, WF-06 | BR-19 | GAP-17 |
| Pull a card, put it back, log unrecovered spares | 🟥 | | | | WF-09 / MW-05 | BR-15, BR-24, BR-25 | GAP-13, GAP-14 |
| Shift handover list | 🟨 | | 🟥 | | WF-10 / MW-06 | BR-16, BR-26 | GAP-13 |
| Responsible role per station | 🟨 | | | | WF-01 | BR-52 | GAP-20 |
| Hollow (wiki) link and flags | 🟥 | | | | MW-08 | BR-09 | GAP-19 |
| Periodic review (not in v3.2) | 🟨 | | | | WF-07 | — (EXT-03) | GAP-18 |
| Tally item → card step | | 🟥 | | | MW-09 | BR-20 | GAP-22 |
| S1 questions per newcomer | | ⬜ | | | — | BR-41 | GAP-22 |
| First-Hour Walk | | | 🟥 | | MW-07 | BR-29, BR-31 | GAP-09 |
| Change strip | 🟥 | | 🟥 | | MW-07 | BR-30, BR-31 | GAP-09 |
| Spoken returner welcome | | | ⬜ | | — | BR-33 | — |
| S3 tea-break slips | | | ⬜ | | — | BR-42 | — |
| Full text of every revision kept | | | | 🟥 | WF-04 history | BR-34 | GAP-05 |
| Role on every history event | 🟥 | | | 🟥 | WF-04 history | BR-34, BR-52 | GAP-05 |
| Verified-history share, session hours | | | | 🟥 | WF-11 / MW-11 | BR-43, BR-44 | GAP-10 |
| S2 verified coverage, days to verified card | 🟨 | | | | WF-11 / MW-11 | BR-39, BR-40 | GAP-10 |
| Personal login and role permissions | 🟥 | 🟥 | 🟥 | 🟥 | MW-10 | BR-46, BR-24 | GAP-06 |
| Roles only, no names stored | 🟨 | 🟨 | 🟨 | 🟨 | WF-08 | BR-47 | GAP-02 |
| Near-miss notes (excluded) | 🟪 | | | | WF-08 | BR-53 | GAP-02 |
| English-only print | 🟪 | | 🟪 | | WF-05 | BR-35 | GAP-11 |
| One Electronics hall | 🟪 | 🟪 | 🟪 | 🟪 | WF-01, WF-11 | BR-02 | GAP-12 |

### 1.3 Problem → workflow map

```mermaid
flowchart LR
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef bad fill:#e6d4f5,stroke:#6a1b9a,color:#000
    classDef prob fill:#dfe9f7,stroke:#1f4e8c,color:#000,font-weight:bold

    P1["P1 Stale cards<br/>SOLVE · 30%"]:::prob
    P2["P2 Interruptions<br/>REDUCE + MEASURE · 0%"]:::prob
    P3["P3 Returners<br/>REDUCE · 0%"]:::prob
    P4["P4 Know-how<br/>PRESERVE · 13%"]:::prob

    WF01["WF-01 Browse cards"]:::ok
    WF02["WF-02 Board change request"]:::part
    WF03["WF-03 Interim / Stop Card"]:::part
    WF04["WF-04 New revision"]:::part
    WF05["WF-05 Print + replace"]:::part
    WF06["WF-06 Request auto-close"]:::ok
    WF07["WF-07 Periodic review"]:::part
    WF08["WF-08 Near-miss notes"]:::bad
    WF09["WF-09 Ad-hoc correction"]:::part
    WF10["WF-10 Work queue + positions"]:::part
    WF11["WF-11 Hall report"]:::part

    MW01["MW-01 Bench session → Draft"]:::miss
    MW02["MW-02 Station-run check"]:::miss
    MW04["MW-04 Classify stations"]:::miss
    MW05["MW-05 Pull / put back"]:::miss
    MW06["MW-06 Shift handover"]:::miss
    MW07["MW-07 Walk + Change strip"]:::miss
    MW08["MW-08 Hollow link + flags"]:::miss
    MW09["MW-09 Tally → card steps"]:::miss
    MW10["MW-10 Login + roles"]:::miss
    MW11["MW-11 Weekly metrics"]:::miss

    P1 --> WF01 & WF02 & WF03 & WF04 & WF05 & WF06 & WF07 & WF09 & WF10
    P1 --> MW02 & MW04 & MW05 & MW06 & MW08 & MW10
    P1 -. "excluded by BS" .-> WF08
    P2 --> MW09
    P2 -. "indirect: cards answer routine questions" .-> WF01
    P3 --> MW07
    P3 -. "Change strip feeds" .-> MW06
    P4 --> MW01
    P4 --> WF04
    P1 & P4 --> WF11
    P1 & P2 & P3 & P4 --> MW11
```

## 2. Problem by problem

### P1 · Wrong or stale bench cards — SOLVE

**Verdict: partly covered (30%). The core loop exists, but the two safety guarantees the promise rests on are not enforced.** The prototype tracks a card from "out of date" to "current" and blocks printing a stale card. But a card can become current without anyone running the station (GAP-03), and a hazardous station can skip the Stop Card (GAP-01).

```mermaid
flowchart LR
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef bad fill:#e6d4f5,stroke:#6a1b9a,color:#000

    A["Bench session → Draft<br/>MW-01 · GAP-21"]:::miss --> B["Station-run check<br/>MW-02 · GAP-03"]:::miss
    B --> C["LIVE card, printed<br/>WF-05 · GAP-04"]:::part
    C --> D["Revision seen / card pulled<br/>WF-02, WF-09 · GAP-23, GAP-13"]:::part
    D --> E{"Safety station?"}
    E -- yes --> F["Stop Card on hook<br/>WF-03 · GAP-01, GAP-07"]:::part
    E -- no --> G["Plain station stays open<br/>WF-02"]:::ok
    F --> H["New revision<br/>WF-04 · GAP-15, GAP-16"]:::part
    G --> H
    H --> B
    C --> I["Handover vs Change strip<br/>MW-06 · GAP-13"]:::miss
    C --> J["Measure: S2 coverage,<br/>days to verified card<br/>WF-11 · GAP-10"]:::part
```

| Area | Existing workflow (state) | What works | What is missing or wrong | BR | Gap | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| Card creation | none | — | No new card, no Draft status | BR-05 | GAP-21 | P2 High |
| Making a card current | WF-04 → WF-05 | Tick-confirmed replacement; request closes by itself | No station-run check; verifier and date not recorded | BR-06, BR-07 | GAP-03 | **P1 Critical** |
| Change trigger | WF-02 | Board request flags every card, blocks print, raises bells | Board-level and anonymous; duplicates reset progress | BR-14 | GAP-23, GAP-08 | P3 Medium |
| Safety stations | WF-03 | Red prompt, printable interim card, tick to confirm | Step can be skipped; wording and language differ; no "unclassified" state | BR-17, BR-22, BR-23, BR-28 | GAP-01, GAP-07 | **P1 Critical** / P2 High |
| Plain stations | WF-02 | Stay open; only print is blocked | — | BR-18 | — | — |
| Card on paper | WF-05 | Print layout with code, revision and steps | No verified date, verifier role, safety line or large revision code; Ukrainian header | BR-10 to BR-13, BR-35 | GAP-04, GAP-11 | P2 High |
| Pull, put back, handover | WF-09, WF-10 | Free edit; per-position swap list | No pull action, reason, unrecovered spares, shift or night view | BR-15, BR-16, BR-24 to BR-26 | GAP-13, GAP-14 | P2 High |
| Who may act | none | — | Anyone does everything | BR-24, BR-46 | GAP-06 | **P1 Critical** |
| Ownership evidence | WF-01, WF-11 | Role per station; "Станцій з роллю"; "Відповідального не призначено" | Ownerless safety station still has a live card; history has no roles | BR-52 | GAP-20, GAP-05 | P3 Medium |
| Wiki | none | — | No Hollow link or flags | BR-08, BR-09 | GAP-19 | P3 Medium |
| Measures | WF-11 | Mean days from request to paper | No S2 coverage, median, baseline or weekly snapshot | BR-39, BR-40 | GAP-10 | P2 High |
| Extra, not in v3.2 | WF-07, WF-08 | Periodic review works | Overdue card stays current; near-miss notes are excluded and leak names | BR-53 | GAP-18, GAP-02 | P3 / **P1** |

Not verifiable for P1: the agreed check text (BR-07), the wiki rule (BR-08) and the pilot stop rules (BR-27).

### P2 · Repeat interruptions — REDUCE and MEASURE only

**Verdict: not covered (0%).** No workflow in the prototype touches the tally. The only indirect help is that existing cards may answer routine questions (WF-01), and nothing measures that. The statement itself makes this claim conditional: "If routine demand turns out small, we drop this claim" (BS L54).

```mermaid
flowchart LR
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef out fill:#eeeeee,stroke:#777,color:#000

    T["Halvard's paper tally<br/>~1,100 marks"]:::out --> S["Sort: routine vs supervised<br/>with Halvard present<br/>(launch precondition, BR-51)"]:::out
    S --> M["Routine item → card step<br/>MW-09 · BR-20 · GAP-22"]:::miss
    M --> C["Card answers the question<br/>WF-01 (exists, indirect)"]:::part
    S --> O["S1 questions per newcomer<br/>neutral observer, after Council<br/>BR-41"]:::out
```

| Area | Existing workflow (state) | What is missing | BR | Gap | Priority |
| --- | --- | --- | --- | --- | --- |
| Reduce | WF-01 cards (indirect only) | No way to record that a step came from a tally item | BR-20 | GAP-22 | P2 High (after tally is sorted) |
| Keep skills at the bench | — | Content rule only ("no card says 'joint should be shiny'") | BR-21 | — | Not verifiable |
| Measure | — | S1 is an observer's paper tally, outside the app | BR-41 | GAP-22 | Not verifiable |

**Planning note.** Most of P2 is not app work: sorting the tally and getting Council review for S1 come first. The app work is small (a "from tally" tag on a step), and it should wait for the sorted tally so that no per-person counts are built (BS L101, L182).

### P3 · Moved returners starting over — REDUCE

**Verdict: not covered (0%).** Both pilot deliverables for returners, the **First-Hour Walk** and the **Change strip**, are missing. The prototype correctly stores nothing about elves, so the spoken welcome (BR-33) and the Year 2 exclusions (BR-55) are not contradicted.

```mermaid
flowchart LR
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef bad fill:#e6d4f5,stroke:#6a1b9a,color:#000
    classDef out fill:#eeeeee,stroke:#777,color:#000

    V["Verified card revisions<br/>(needs MW-02 first)"]:::miss --> W["First-Hour Walk<br/>MW-07 · BR-29 · GAP-09"]:::miss
    V --> CS["Change strip: this hall,<br/>since last season<br/>MW-07 · BR-30 · GAP-09"]:::miss
    W --> PR["Printed for every arrival,<br/>incl. late starters, nothing logged<br/>BR-31"]:::miss
    CS --> PR
    PR --> L["English only<br/>BR-35 · GAP-11"]:::bad
    PR --> SW["Spoken welcome during walk<br/>BR-33"]:::out
    SW --> S3["S3 tea-break slips<br/>BR-42"]:::out
    N["No elf records in app<br/>BR-55 Year 2 kept out"]:::ok
```

| Area | Existing workflow (state) | What is missing | BR | Gap | Priority |
| --- | --- | --- | --- | --- | --- |
| First-Hour Walk | none | Generate from verified revisions, ordered stations, role to find | BR-29, BR-31, BR-32 | GAP-09 | P2 High |
| Change strip | none | List of hall card changes since a season start date | BR-30, BR-31 | GAP-09 | P2 High |
| Language | WF-05 prints UK/EN/PL | English-only print with an English template | BR-35 | GAP-11 | P2 High |
| Welcome and S3 | outside the app | — | BR-33, BR-42 | — | Not verifiable |
| Year 2 | correctly absent | — | BR-55 | — | Fully covered |

**Dependency.** The Walk and the Change strip are built "from verified revisions" (BS L109). They depend on P1's station-run check (GAP-03) and on keeping full revision text (GAP-05). Without these, the strip cannot say what changed.

### P4 · Retiring know-how — PRESERVE

**Verdict: partly covered (13%).** A change history exists (WF-04 history), but it keeps events, not knowledge: saving revision 2 of K-021 overwrote revision 1's steps, and no event says which role wrote or verified it. Bench card sessions, the main capture route, are missing.

```mermaid
flowchart LR
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000

    BS["Bench card session<br/>Jan–Aug, 20–30 min, pencil notes<br/>MW-01 · BR-05 · GAP-21"]:::miss --> D["Draft card"]:::miss
    D --> V["Verified revision<br/>MW-02 · GAP-03"]:::miss
    V --> H["Revision history<br/>WF-04 history · BR-34 · GAP-05<br/>events only, text overwritten, no role"]:::part
    H --> M1["Verified-history share<br/>BR-43 · GAP-10"]:::miss
    BS --> M2["Session hours, hall total<br/>BR-44 · GAP-10"]:::miss
    X["No per-person readiness counts<br/>BR-54"]:::ok
```

| Area | Existing workflow (state) | What works | What is missing | BR | Gap | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| Capture | none | — | Bench session, Draft, hall-level session time | BR-05, BR-44 | GAP-21 | P2 High |
| Keep | WF-04 history | Event log with time, revision, request | Immutable revision text; role per event | BR-34 | GAP-05 | P2 High |
| Measure | WF-11 | — | Verified-history share; session hours | BR-43, BR-44 | GAP-10 | P2 High |
| Guard | correctly absent | No individual readiness counts | — | BR-54 | — | Fully covered |

### Cross-cutting (all problems)

| Requirement | State | BR | Gap | Priority |
| --- | --- | --- | --- | --- |
| One app, no AI, local, synthetic data, no core systems, no export | 🟩 | BR-01, BR-03, BR-48, BR-49 | — | — |
| Reports hall level only | 🟩 | BR-36 | — | — |
| One Electronics hall | 🟪 six halls | BR-02 | GAP-12 | P3 Medium |
| English-only print | 🟪 | BR-35 | GAP-11 | P2 High |
| No near-miss notes | 🟪 built | BR-53 | GAP-02 | **P1 Critical** |
| Roles only, never names | 🟨 free-text notes stored a name | BR-47 | GAP-02 | **P1 Critical** |
| Personal login; technicians and leads as users | 🟥 / 🟨 | BR-46, BR-04 | GAP-06 | **P1 Critical** |
| Small-cell suppression, weekly snapshots | 🟥 | BR-37, BR-38 | GAP-10 | P2 High |
| Usability and checks | — | — | GAP-15, GAP-24, GAP-25 | P3 / P4 |

## 3. Gap → problem index

| Gap | Title (short) | P1 | P2 | P3 | P4 | Priority |
| --- | --- | :-: | :-: | :-: | :-: | --- |
| GAP-01 | Stop Card can be skipped | ● | | | | P1 |
| GAP-02 | Near-miss notes built, leak names | ● | | | | P1 |
| GAP-03 | No station-run check | ● | | ○ | ○ | P1 |
| GAP-06 | No login or roles | ● | ● | ● | ● | P1 |
| GAP-04 | Card print content | ● | | | | P2 |
| GAP-05 | History loses text and roles | ○ | | ○ | ● | P2 |
| GAP-07 | Stop Card wording and classification | ● | | | | P2 |
| GAP-09 | Walk and Change strip | ○ | | ● | | P2 |
| GAP-10 | Report metrics and suppression | ● | ○ | | ● | P2 |
| GAP-11 | English-only print | ● | | ● | | P2 |
| GAP-13 | Pull, put back, handover | ● | | | | P2 |
| GAP-21 | Bench session and Draft | ○ | | | ● | P2 |
| GAP-22 | Tally intake | | ● | | | P2 |
| GAP-08 | Duplicate requests reset progress | ● | | | | P3 |
| GAP-12 | Six halls, not one | ● | ● | ● | ● | P3 |
| GAP-15 | Form loses input | ● | | | ○ | P3 |
| GAP-18 | Periodic review rules | ● | | | | P3 |
| GAP-19 | Hollow link and flags | ● | | | ○ | P3 |
| GAP-20 | Ownerless stations | ● | | | | P3 |
| GAP-23 | Change trigger board-level, anonymous | ● | | | | P3 |
| GAP-25 | Paper, accessibility, browsers unchecked | ● | | ● | | P3 |
| GAP-14 | Ad-hoc edit has no reason | ● | | | ○ | P4 |
| GAP-16 | No-change revision accepted | ● | | | ○ | P4 |
| GAP-17 | Replace without printing | ● | | | | P4 |
| GAP-24 | Breadcrumb link, favicon | ● | | | | P4 |

● main problem affected · ○ also affected (dependency)

## 4. Work plan

### 4.1 Work packages

| WP | Work package | Closes | Problems | Depends on | Open questions to settle first | Effort (est.) |
| --- | --- | --- | --- | --- | --- | --- |
| WP-0 | **Scope decisions**: one hall, print language, near-miss notes in or out | GAP-12, GAP-11 (decision), GAP-02 (decision) | All | — | Q-07, Q-11, Q-12 | Team meeting |
| WP-1 | **Roles in the demo**: role switcher (technician / shift lead / Quality); permission checks | GAP-06 | All | WP-0 | Q-01 | M |
| WP-2 | **Safety loop**: mandatory Stop Card on safety stations; classification with "unclassified = blocked"; exact English wording; ownerless safety station treated as unchecked | GAP-01, GAP-07, GAP-20 | P1 | WP-1 | Q-05, Q-08 | M |
| WP-3 | **Verification**: "awaiting verification" status; station-run check records role and date | GAP-03 | P1 → P3, P4 | WP-1 | Q-03 | S–M |
| WP-4 | **Honest card and history**: immutable revisions with full text; role on every event; print template (revision code, verified date and role, safety line, English) | GAP-04, GAP-05, GAP-11 | P1, P4 | WP-3 | Q-04 | M |
| WP-5 | **Floor paper**: Change strip, First-Hour Walk, pull / put back with unrecovered spares, shift handover list | GAP-09, GAP-13, GAP-14 | P1, P3 | WP-3, WP-4 | Q-09 | L |
| WP-6 | **Capture**: new card / Draft from a bench session; hall-level session time; optional Hollow link and flags | GAP-21, GAP-19 | P4, P1 | WP-3 | — | M |
| WP-7 | **Measures**: S2 coverage with baseline, median days to verified card, verified-history share, session hours, suppression under 5, weekly snapshot | GAP-10 | P1, P4 | WP-3, WP-4, WP-6 | Q-10 | M |
| WP-8 | **Request integrity and tidy-up**: duplicate requests, input kept on error, no-change revisions, print-before-replace warning, breadcrumb | GAP-08, GAP-15, GAP-16, GAP-17, GAP-24, GAP-23 | P1 | WP-1 | Q-01, Q-02 | S |
| WP-9 | **Tally tag** (only after the tally is sorted) | GAP-22 | P2 | Tally sorted (BR-51) | — | S |
| WP-10 | **Checks**: paper test print, keyboard-only run, second browser | GAP-25 | P1, P3 | WP-4, WP-5 | — | S |
| — | Periodic review: keep or drop | GAP-18 | P1 | WP-0 | Q-06 | S |

Effort: S = under half a day, M = about a day, L = more than a day, for one person on this single-file app. These are estimates to discuss.

### 4.2 Sequence

```mermaid
flowchart LR
    classDef dec fill:#dfe9f7,stroke:#1f4e8c,color:#000
    classDef crit fill:#f8d0d0,stroke:#c62828,color:#000
    classDef high fill:#fff3c4,stroke:#b58900,color:#000
    classDef low fill:#eeeeee,stroke:#777,color:#000

    WP0["WP-0 Scope decisions<br/>Q-07 Q-11 Q-12"]:::dec --> WP1["WP-1 Roles"]:::crit
    WP1 --> WP2["WP-2 Safety loop<br/>P1"]:::crit
    WP1 --> WP3["WP-3 Verification<br/>P1"]:::crit
    WP1 --> WP8["WP-8 Integrity + tidy<br/>P1"]:::low
    WP3 --> WP4["WP-4 Card + history<br/>P1 P4"]:::high
    WP3 --> WP6["WP-6 Capture<br/>P4"]:::high
    WP4 --> WP5["WP-5 Floor paper<br/>P1 P3"]:::high
    WP4 --> WP7["WP-7 Measures<br/>P1 P4"]:::high
    WP6 --> WP7
    WP5 --> WP10["WP-10 Checks"]:::low
    TS["Tally sorted<br/>(outside app)"]:::dec --> WP9["WP-9 Tally tag<br/>P2"]:::low
```

### 4.3 Expected coverage after each step

Rough projection: each requirement this file links to a work package is assumed to move to *Fully Covered*. Organisational and "not verifiable" items are not counted.

| After | P1 | P2 | P3 | P4 |
| --- | ---: | ---: | ---: | ---: |
| Today | 30% | 0% | 0% | 13% |
| WP-0 to WP-3 (safety loop) | ~55% | 0% | 0% | 13% |
| + WP-4, WP-5 (card, history, floor paper) | ~85% | 0% | ~100%* | ~25% |
| + WP-6, WP-7 (capture, measures) | ~95% | 0% | ~100%* | ~100% |
| + WP-9 (after tally sorted) | ~95% | ~100%* | ~100%* | ~100% |

\* Of the requirements the app can carry. P2 and P3 also depend on paper and process work outside the app (tally sorting, S1 observer, S3 slips, spoken welcome), which no app work can show as covered.

## 5. What this means

- **P1 is the only problem with real workflow coverage**, and it is the one the statement promises to SOLVE. It still fails its own safety test: a card can become current without the station being run, and a safety station can skip the Stop Card. WP-1 to WP-3 come before anything else.
- **P3 and P4 depend on P1's verification**: the Walk, the Change strip and the revision history are all "built from verified revisions". Building them before WP-3 would print unverified content.
- **P2 is mostly not app work.** The honest demo position is "measured by the sorted tally, not yet reduced by the app".
- **The prototype also does things v3.2 rules out** (six halls, three languages, near-miss notes). WP-0 is a team decision that costs no code and removes most contradictions.
