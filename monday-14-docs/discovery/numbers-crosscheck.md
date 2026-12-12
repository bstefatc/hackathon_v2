# Numbers and dates cross-check (organiser files)

Status: mechanical cross-check, not a decision record. Evidence labels: source values are **FACT** (as stated in the cited file); the arithmetic and the "consistent?" verdicts are **AI INTERPRETATION**.

Files compared: [S-001: brief.md] (inputs/raw/organisers/brief.md), [S-002: company.md], [S-003: welcome.md], [S-004: hackathon-slides-2026-12-10.md] (slide numbers as in that file), [S-022: numbers.md] (inputs/raw/knowledge-base/numbers.md).

Headline: 23 rows checked. 17 are consistent (some with notes). 6 are flagged NO: rows 3, 5 and 11 are arithmetic gaps the source files do not reconcile; rows 7 and 10 are wording or definition mismatches; row 16 is single-source and cannot be cross-checked. Row 3 and row 5 contradict S-022's own verdicts.

## 1. Figures that appear in 2+ files

| # | Figure | Where it appears | Values given | Consistent? | Note |
|---|---|---|---|---|---|
| 1 | Seasonal elves | [S-001: brief.md §3 table total, §5]; [S-002: company.md §2]; [S-004: slide 1, slide 3]; [S-022: numbers.md row "Seasonal elves, Season 2025"] | ~9,500 everywhere | yes | Brief §3 sub-table adds up: 5,900 + 1,400 + 1,100 + 800 + 300 = 9,500. |
| 2 | New / returning share | [S-001: brief.md §5]; [S-002: company.md §2]; [S-004: slide 1]; [S-022: numbers.md row "New / returning"]; [S-001: brief.md §2] | ~40% / ~60% (S-001 §2: "about four in ten" new *next* season, a forecast) | yes (as percentages) | Percentages agree; absolute counts do not (row 3). §2 is a Season 2027 forecast, not Season 2025 data. |
| 3 | New and returning head count | [S-001: brief.md §1 and §3 quote]; [S-002: company.md §7 "4,000 new elves"]; [S-022: numbers.md row "First-time / returning elves"] | ~4,000 new / ~5,500 returning | **NO** | Arithmetic on 9,500: 40% = **3,800** (not 4,000; gap +200, +5.3%). 60% = **5,700** (not 5,500; gap -200, -3.5%). Implied shares of the given counts: 4,000/9,500 = **42.1%**, 5,500/9,500 = **57.9%**. The counts sum to 9,500, the percentages to 100%, but they do not agree with each other. "~40%" would need to mean about 42% to fit 4,000. S-022 calls this "consistent" (its note gives 42% / 58%). That verdict is too generous: the gap is larger than rounding "~40%" to the nearest percent (39.5% to 40.5% gives 3,753 to 3,848). |
| 4 | Prepared "well" | [S-001: brief.md §1, §5]; [S-002: company.md §8]; [S-003: welcome.md, intro]; [S-004: slide 1]; [S-022: numbers.md row "Prepared well"] | 38% (S-004 says "38% of elves"; the others say "38% told us" or "exit survey") | yes | Same value everywhere. Denominator is not stated on the slide, and S-022 notes it is exit-survey respondents among finishers. Exit survey ~2,500 responses ([S-001: brief.md §6]) is 26% of 9,500; the response rate is unknown. Wording difference only. |
| 5 | Onboarding completion | [S-001: brief.md §5]; [S-022: numbers.md row "Onboarding completion"]; [S-022: numbers.md row "Late starters"] | 98% (all three days); about 900 late starters on a one-day course | **NO** | Arithmetic on 9,500: 2% = **190** elves who do not complete. If the ~900 late starters (single source: S-022 row "Late starters", not in any organiser file) are in the denominator and did not attend all three days, completion is at most 1 - 900/9,500 = **90.5%**. Either the 98% excludes late starters, or the one-day course counts as completion. S-022 flags the same clash as "team's observation" but does not do the arithmetic. |
| 6 | Permanent elves | [S-001: brief.md §5]; [S-002: company.md §2]; [S-004: slide 3]; [S-022: numbers.md row "Permanent elves"] | ~14,000 | yes | |
| 7 | Total elves | [S-004: slide 3 "~23,500 elves"]; [S-002: company.md §1 "twenty-three thousand elves"]; [S-004 Notes section]; [S-022: numbers.md row "Permanent elves"] | ~23,500 (slide 3, slide notes); "twenty-three thousand" (S-002 §1) | **NO (minor, wording)** | 14,000 + 9,500 = 23,500, exact. "Twenty-three thousand" truncates 23,500. Rounded to the nearest thousand it is 24,000. Harmless in a quote, but not the same number. |
| 8 | Registered children and households | [S-002: company.md §2]; [S-004: slide 3]; [S-022: numbers.md row "Other company figures"] | 52M children, 31M households | yes | |
| 9 | Countries and delivery regions | [S-002: company.md §2]; [S-004: slide 3]; [S-022: numbers.md row "Other company figures"] | 46 countries, 9 regions | yes | Not to be confused with the 7 regional hubs (row 17). |
| 10 | Gifts wrong, damaged or missing | [S-002: company.md §1, §2, §8]; [S-004: slide 3]; [S-022: numbers.md row "Gifts wrong"] | ~1.4 million | yes (count) / **NO (definition)** | Count agrees everywhere. Definition differs: company §1 says "went to the wrong child or didn't arrive at all" (no "damaged"); company §2, §8 and slide 3 say "wrong, damaged or missing". Flagged as wording. |
| 11 | "2.1%" rate attached to 1.4M | [S-002: company.md §2]; [S-022: numbers.md row "Gifts wrong"] | 2.1% | **NO** | 1.4M / ~68M wish items = **2.06%** (matches 2.1%). 1.4M / ~50M gifts delivered (company §2, the denominator the rest of the file uses for "delivered on the Night") = **2.8%**. The company file does not state a denominator. S-022 repeats 2.1% without checking it. |
| 12 | Overtime hours, 1-15 December | [S-001: brief.md §5 (no year)]; [S-002: company.md §8, labelled "Season 2025"]; [S-022: numbers.md row "Overtime hours"] | 410,000 | yes (value) | Year is stated only in S-002 §8. 1 to 15 December = 15 days, which S-022 also gives. |
| 13 | Workplace incidents | [S-001: brief.md §5 "reported last season"]; [S-001: brief.md §6 "~190 rows"]; [S-022: numbers.md rows "Workplace incidents" and "Synthetic sample sizes"] | ~190 | yes | Note: the synthetic incident log in S-001 §6 is the same size as the full reported count in S-001 §5. Worth confirming whether the sample is the full extract. |
| 14 | Pages in The Hollow | [S-001: brief.md §3, §5, §6 "~9,000 index rows"]; [S-002: company.md §5]; [S-022: numbers.md row "Pages in The Hollow"] | ~9,000 | yes | S-001 §6 also has "text of ~200 pages", a different count, not a conflict. |
| 15 | Course slides | [S-001: brief.md §6]; [S-022: numbers.md row "Course slides"] | ~120 | yes | Only two files. "Slides" here means course-material slides, not the 7-slide hackathon deck in S-004. |
| 16 | Late starters | [S-022: numbers.md row "Late starters" only] | about 900 | **NO (cannot cross-check)** | Single-source. Not in S-001, S-002, S-003 or S-004. Its implication for the 98% figure is row 5. |
| 17 | Hubs and halls | [S-001: brief.md §3 (six halls, 7 hubs)]; [S-002: company.md §3, §4, §5, §9 (six halls, 7 hubs)]; [S-022: numbers.md rows "Seasonal elves by place of work", "Overtime hours"] | six production halls; 7 regional hubs | yes | |
| 18 | Spend approval threshold | [S-001: brief.md §7 "over €50,000 needs the CFO's approval"]; [S-002: company.md §6 "over €50,000 needs Edwin Ledgerwood's approval; over €500,000 needs Santa's"]; [S-022: numbers.md row "Budget" mention] | €50,000 | yes | S-002 adds a €500,000 tier that S-001 does not mention. Not a conflict. |
| 19 | Seasonal elves outside the halls | [S-001: brief.md §3 table]; [S-022: numbers.md row "Seasonal elves outside the production halls"] | 9,500 - 5,900 = 3,600 | yes (derived) | S-022 says "our arithmetic", which checks out. |
| 20 | Wish items | [S-002: company.md §2 ~68M]; [S-002: company.md §8 67.8M]; [S-022: numbers.md row "Wish items"] | ~68M / 67.8M | yes | 68M / 52M children = 1.31 per child, matching "1.3 per child". |
| 21 | Company figures repeated in S-022 | [S-002: company.md §2, §8]; [S-022: numbers.md row "Other company figures"] | 50M gifts; 45% / 55%; ~18,000 SKUs; ~340 suppliers; EUR 2.4bn; 11%; 6M changes; 214 SKUs; 1.9M contacts; 35%; 3.2M gifts | yes | S-022 repeats these accurately. |
| 22 | Exit survey and sample sizes | [S-001: brief.md §6]; [S-022: numbers.md row "Synthetic sample sizes"] | ~3,000 ElfHR elves; ~2,500 exit-survey responses; ~190 incident rows; ~9,000 index rows; ~200 page texts | yes | Sample sizes, not populations (S-022 says so). |
| 23 | Share of seasonal elves new each year (company wording) | [S-002: company.md §2 "~40% are new each year"]; [S-022: numbers.md row "New / returning"] | ~40% | yes | Repeats row 2. |

Rows 3, 5 and 11 are the material flags. Row 10's definition mismatch and row 7's truncation are wording only.

## 2. Team checker run (knowledge base)

Command: `cd C:\Users\maksy\AppData\Local\Temp\claude\s\633187393158\scratchpad\kb` then `python -I process/check.py`. The script takes no arguments (it reads its own location). Exit code 0.

Output, verbatim:

```
260 findings, 7 absorbed IDs, 45 markdown files checked, 0 errors
```

- Errors: 0. Warnings: 0. First 20 issues: none reported.
- Full output saved at C:\Users\maksy\AppData\Local\Temp\claude\s\633187393158\scratchpad\check_out.txt.
- Scope note: the checker validates citation IDs, links, anchors, and table rules. It does not check figures, arithmetic, or whether a row supports its sentence. None of the flags in section 1 would be caught by it.

## 3. Dates and deadlines (organiser files)

| Date | Event / deadline | Source | Note |
|---|---|---|---|
| Wed 9 Dec, 20:00 Kyiv | Registration closes | [S-004: slide 5] | Only in S-004. |
| Thu 10 Dec, 12:00 Kyiv | All resources provisioned | [S-004: slide 5] | Only in S-004. |
| Thu 10 Dec | Discover phase begins (Thu 10 to Fri 11) | [S-004: slide 5] | |
| 10 Dec | Wish cut-off for families | [S-002: company.md §3] | Same date as the hackathon's 10 Dec start, different event. Not an error. |
| Mon 14 Dec, 18:00 Kyiv | **Gate 1**: business statement and technical solution overview due in pod repo. Miss it and the pod is disqualified | [S-004: slides 4, 5, 6] | Consistent across three slides. S-001 §10 names Gate 1 but gives no date. |
| Tue 15 to Wed 16 Dec | Build and test | [S-004: slide 5] | |
| 15 Dec | Production freeze (halls stop new items) | [S-002: company.md §3] | |
| 15 Dec | End of overtime window (1-15 Dec) | [S-001: brief.md §5]; [S-002: company.md §8] | |
| Thu 17 Dec | **Gate 2**: release candidate, evidence pack, 5-min demo, 3-min Q&A, retro and awards | [S-004: slide 5] | Only in S-004. |
| 1 Dec | Season freeze: no change to LISTA, FORGE, StockKeeper, Compass without sign-off | [S-002: company.md §6] | |
| 1 Dec to 15 Jan | Parent contacts period | [S-002: company.md §8] | |
| 23 Dec | Seasonal contracts end; exit survey; seasonal elves leave the halls | [S-001: brief.md §2, §3 step 5, §7] | Consistent across three sections. |
| 24 Dec | The Night | [S-002: company.md §2, §3, §9] | Not in S-001 or S-004 by date. |
| 18 to 22 Dec | Gifts move to 7 hubs | [S-002: company.md §3] | |
| 20 Dec, 23:59 Kyiv | Chat closes | [S-003: welcome.md] | Only in S-003. Three days after Gate 2 (17 Dec). Not a conflict; noted. |
| January | Season retrospective | [S-001: brief.md §2]; [S-002: company.md §3 "January–February"] | |
| 26 Dec to 15 Jan | Complaints, replacements, returns | [S-002: company.md §3] | |
| First week of October | Classroom onboarding (3 days) | [S-001: brief.md §3, §5, §7] | Same in S-001 §3 and §5. |
| May to September | Hiring for next season | [S-001: brief.md §3 step 1]; [S-002: company.md §3 "March–August"] | Ranges differ slightly; not a conflict. |
| 1 September | Wish season opens | [S-002: company.md §3] | |
| 15 November | Catalogue freeze | [S-002: company.md §3] | |
| February | Season 2027 budget decided | [S-001: brief.md §2] | |
| March | One of two LISTA experts retires | [S-001: brief.md §2]; [S-002: company.md §5] | Consistent. |
| May | Season 2027 recruitment starts | [S-001: brief.md §2] | |

Dates-level flags:

- **[S-004: slide 5] title says "10–17 December: one week, three gates"**. The body shows two labelled gates (Gate 1 on 14 Dec, Gate 2 on 17 Dec). The period is eight days, not one week. Either a third gate is missing from the slide, or "three gates" is wrong. Only the organisers can resolve this.
- **Gate 1 is Mon 14 Dec, 18:00 Kyiv.** Today is Sat 12 Dec (weekday checked). Two days remain.
- Weekdays checked: Wed 9, Thu 10, Fri 11, Mon 14, Tue 15, Wed 16, Thu 17 Dec 2026 all match slide 5.
- S-001 §5 gives the overtime window as "1 to 15 December" without a year. S-002 §8 labels it Season 2025. Year inferred.

## 4. Open items

- Row 3: the counts (4,000 / 5,500) and the percentages (40% / 60%) disagree. Ask the organisers which is the source of record (ElfHR extract).
- Row 5: the 98% completion rate needs a denominator statement. Without it, late starters cannot be placed.
- Row 11: the 2.1% denominator needs stating. S-002 must say whether it is wish items or gifts delivered.
- Row 16: the 900 late-starter figure needs a source outside the interview notes.
- Slide 5 "three gates" wording: confirm with the organisers.

Not done: no inputs/raw/ edits, no commits, and nothing written outside discovery/numbers-crosscheck.md except the scratchpad checker output.
