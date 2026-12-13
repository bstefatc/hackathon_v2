# Self-check: `deliverables/01-business-statement.md` v0.2 (run 2026-12-12)

- Moved out of the deliverable (was Appendix F in v0.1; critique F-12, F-17). Run by script and by reading, by the AI PM lead. **Not a human review.** Approver: PENDING.
- v0.1's self-check claimed "No mismatch was found" in 20 rows; an independent reviewer found one (E-053 cited for "nobody writes it down"; correct row E-054). v0.2 no longer uses that claim in the body; the readiness sentence was cut in the trim. That statement is withdrawn here.

## 1. Script results

| Check | Result |
|---|---|
| Distinct E-IDs cited in the BS | **74** (49 in the main body); **0 missing** from `evidence/evidence-register.md` |
| Distinct A-IDs cited in the BS | **17**; **0 missing** from `evidence/assumptions-register.md` (register now A-001..A-062) |
| Derived-only rows (S-020, no transcript) cited | 11 (E-140, E-151, E-153, E-155, E-159, E-160, E-161, E-163, E-169, E-174, E-175): **all carry "D"** in the BS |
| Quoted strings in the BS checked against `inputs/raw/transcripts/` (normalised quotes and whitespace; ellipsis splits the quote) | **26 verbatim** (incl. the fixed A8 phrase). 7 quoted strings are not quotes but labels/terms ("Bench Answers", "ask a person", "different in this hall", "must be shown", the M3 item wording, "is this right?", the legend's "the person said it"). 1 quote is from a derived row, not a transcript: "counted in hours" (E-161, marked D). 1 paraphrase in quotes was found and fixed (A8: "by markings" → "by the markings") |
| Main-body word count (everything before "Appendix A"; tokens containing a letter or digit) | **2,623** (raw `wc -w` 2,897 counts table pipes). Executive summary **177** words (≤180). Appendices ≈1,085 |

## 2. Ten quotes verified verbatim (by eye, with location)

| # | Quote in BS | Transcript location | Result |
|---|---|---|---|
| 1 | "Six of them at my elbow last October, so my own setup work got done in the gaps" | before-round-1.md L328 (HAL-1 T04) | Verbatim (tail omitted). Now labelled "one recollection, not a record" (N-26) |
| 2 | "Most urgent for me is Electronics… the setup technicians there are old hands" | before-round-1.md L566 (BRA-1 T05) | Verbatim with ellipsis |
| 3 | "Mostly they pick me, because I'm quicker than reading" | before-round-1.md L320 (HAL-1 T02) | Verbatim; relabelled CUSTOMER OPINION |
| 4 | "the veteran wins" | before-round-1.md L494 (MIR-1 T03) | Verbatim |
| 5 | "Nobody keeps a list of the cards, so it's down to who remembers" | 11-december-open-questions-2.md L95 (HAL-6 T02) | Verbatim |
| 6 | "a card that's out of date looks exactly like one that's right" | before-round-1.md L436 (HAL-1 T20) | Verbatim (capital A added) |
| 7 | "a change from one day to the next can point at a single person … I'd say no to it" | before-round-1.md L304 (EIR-1 T07) | Verbatim with ellipsis; newly added (F-03) |
| 8 | "is empty when the cards go wrong, which is when the new elves arrive" | 11-december-card-ownership-split.md L41 (BRA-6 T01) | Verbatim |
| 9 | "Show me the output I lose and what I get back" | 11-december-open-questions.md L82 (BRA-5) | Verbatim |
| 10 | "if somebody keeps the card honest" | round-2.md L257 (Q56) | Verbatim |
| 11 | "hall-level measures are fine under the agreement" | 11-december-card-ownership-split.md L87 (EIR-8 T01) | Verbatim |
| 12 | "Nobody gets hurt so that someone can be useful a week sooner" | before-round-1.md L52 (SAN-1 T03) | Verbatim |

## 3. Twenty-five citations: claim vs register row

| # | Citation | Claim in BS | Row supports it? |
|---|---|---|---|
| 1 | E-003 | ~1,100 marks; ~25 questions ≈ 70% | Yes |
| 2 | E-004, E-005 | No names/minutes; no routine vs supervised category | Yes |
| 3 | E-008 | Six learners at his elbow | Yes (recollection) |
| 4 | E-009 | "about two weeks with me close by" | Yes (CUSTOMER OPINION, recalled) |
| 5 | E-010 | No terminals, phones in lockers; stale card looks right | Yes |
| 6 | E-011 | Near miss unlogged | Yes |
| 7 | E-012 | Fewer questions may mean "gone quiet" | Yes |
| 8 | E-019 | Three piles | Yes (round-1 T45, T57) |
| 9 | E-026 | 38%, finishers only | Yes |
| 10 | E-032 | 9 of 14, Elf People / ElfHR figure | Yes (now the only source cited) |
| 11 | E-046 | "the veteran wins"; no device | Yes |
| 12 | E-052 | Returner needed help anew in a new hall | Yes |
| 13 | E-082 | Eira: shift-after-shift comparison can identify | Yes |
| 14 | E-112 | Bram judges halls on overtime and output vs plan (M4 baseline source) | Yes |
| 15 | E-129 | Tove not told cards are Quality's; wants notice if a wrong card hurts someone | Yes |
| 16 | E-163 (D) | Oct–Dec veteran time "no" | Yes (derived only, marked D) |
| 17 | E-174 (D) | Pip needs a design/owner before saying yes | Yes (derived only) |
| 18 | E-224 | Council route/turnaround unknown | Yes |
| 19 | E-226 | No payer/approver under €50,000 known to Bram | Yes |
| 20 | E-235 | Santa set no bar | Yes |
| 21 | E-237 | Card may carry "which revision is which, by the markings" | Yes |
| 22 | E-247 | No list of cards | Yes |
| 23 | E-256 | Jan–Aug hours "exist, but they aren't free"; October gap | Yes |
| 24 | E-257 | Bram cannot say who signs off a revision | Yes |
| 25 | E-115 | Observation effect (Bram: tally must not become a number held against a hall) | **Partial**: supports the risk of a tally becoming a target, not observation effect on elves; acceptable as a pointer, flagged |

## 4. Numbers

Every number in the main body is on the safe-to-quote list (`discovery/constraints-and-numbers.md` (b)) or labelled: ~9,500 and ~40% (N-01, N-04); ~1,100 / ~25 / ~70% (N-24, with limit; "marks, all questions"); 9 of 14 (N-23, now sourced to Elf People/ElfHR only); ~190 (N-11, reported only); 38% (N-08, finishers only); €50,000 (N-15); 35–50 person-days (N-29, "pod estimate, unreviewed, excludes veteran hours"). Sensitivity-box values (1–3 min; 1/3–1/2; 18–55 h; 6–28 h; 3–14 h; 43–193 h) are ASSUMPTION A-056/A-057 or arithmetic on them, inside a box labelled "ALL ASSUMPTION". 410,000 (N-10) appears only in Appendix B, with period (1–15 Dec, Season 2025) and the "a claim" limit. Not used: 45%, 14%, 58%, "two thirds", Bram's 30%, 98%, ~900 (late starters referenced without the figure).

## 5. Privacy

- No individual's personal plans, age or eligibility appear in the BS. The 9-of-14 figure is cited to E-032 (Saga, ElfHR) only; E-013 is no longer cited in the BS or in A-010; A-041's redacted row no longer describes its subject. Mira's season history was removed from the body (F-21).
- Still carrying the Halvard attribution of the 9-of-14 figure (not owned by this pass; listed for follow-up in the revision log): `discovery/synthesis.md`, `discovery/option-assessment.md` L113/L204, `discovery/constraints-and-numbers.md` N-23, `discovery/assumptions-candidates.md` A-010, `discovery/consistency-check.md`. `evidence/evidence-register.md` E-013 is an imported 1:1 row and E-206 itself clears HAL-13 as hall-level fact.

## 6. Known residual issues

- The season of the ~1,100 tally is unconfirmed ("last season" as said in Dec 2026). The M1 baseline is pinned to the Season 2026 tally.
- Header Approver/Date approved are PENDING; Gate A needs a human signature before the Gate-1 push (F-18).
