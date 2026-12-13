---
title: "What the completion flag counts"
description: "Attendance by course length and gaps in exit and placement data."
template: document
ingested: 2026-12-13
source: "../../../sample_data/elfhr_seasonal_extract.csv"
---
**Draft by Codex · 13 December 2026 · AI review complete · Team review and Gate A approval pending**

# S-101 · What the completion flag counts

## Summary

**FACT** Elf People’s synthetic extract contains 3,000 distinct employee keys, 1,237 with one season (41.2%). The brief estimates 40% new among approximately 9,500 seasonal staff. [S-101: elfhr_seasonal_extract.csv, elf_key and seasons_worked] [S-001: brief.md, §§5–6]

## Key points

- **FACT** Of 2,563 three-day records, 2,511 show completion (98.0%) and 52 do not. Of 437 one-day records, 84 show completion, 84 show noncompletion and 269 are blank. [S-101: elfhr_seasonal_extract.csv, course_attended × onboarding_completed]
- **FACT** Of 1,763 records with more than one season, 626 lack a previous assignment. Across all rows 518 lack an early-exit flag. [S-101: elfhr_seasonal_extract.csv, seasons_worked, previous_hall_or_team, left_early]

## Asks and obligations

**FACT** The sample sets no deadlines. Any use that could identify or assess individuals requires the Works Council and Elf People. [S-001: brief.md, §§7–8]

## Unclear in the source

**AI INTERPRETATION** The three-day subgroup reproduces the brief’s rounded 98%. The late-start flags leave the official reporting denominator unresolved. Readiness and the time needed to work independently remain UNKNOWN — needs separate observation under Council rules. [S-001: brief.md, §§5, 7–9] [S-101: elfhr_seasonal_extract.csv, header and course_attended × onboarding_completed]
