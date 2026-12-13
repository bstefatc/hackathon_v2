"""Profile of the organisers' sample data in sample_data/ (brief section 6).

Usage:  python -I process/sample_data_profile.py [path-to-sample_data]

Prints, for each of the six CSV files, every column with its distinct count, blank count
and most common values, then a few raw cross-tabulations, then every figure published in
knowledge/numbers.md ("Figures from the organisers' sample data", IDs SD-01 to SD-73), each on
lines that start with its ID. The last line, starting "CALC-power", is a power calculation on
SD-45's counts; it is not a count from the files and is not published in numbers.md.
Standard library only, no network, no writes, and the output is the same on every run.

Read this before quoting a figure from the output:

- The files are synthetic, anonymised samples (brief section 6). A share computed here is a
  share of the sample (about 3,000 of about 9,500 seasonal elves, 2,500 survey responses,
  190 incident rows), not a count for NPE. Nothing here scales a sample share up to NPE.
- The raw sections merge no spellings. Department, hall and language names come in several
  variants ("Workshops", "Workshop", "WS"; "Woodcraft", "WOOD", "Hall 1 - Woodcraft"; "EN",
  "English"). The SD section applies the alias tables below and prints every
  alias-dependent figure on raw strings and at each confidence tier.
- Alias tiers: CERTAIN = the same words up to "&"/"and", singular/plural, a "Hall" suffix,
  or a "Hall N - <full name>" prefix matching the company section 9 hall order. LIKELY = an
  abbreviation or initials, supported by the role mix or the department cross-tab but by
  no canonical source. GUESS = a truncation or a non-company name whose reading a person
  should check. "All aliases" means CERTAIN + LIKELY + GUESS.
- "Prepared well" is not defined in the survey file. The share of prepared_score 4 or 5 is
  one possible reading, and the output says so.
- Several tables near the top are classifications, not aliases, each one agent's judgment of
  13 December 2026, not reviewed by the team: what a Hollow text holds (TEXT_CLASS), which
  exit-survey phrases are about returners (RETURNER_PHRASES), about not knowing what to do in
  the hall (IN_HALL_PHRASES) or about people (PEOPLE_HELPED), which phrases a classroom could
  cover (CLASSROOM), which incident causes are a skipped control (SKIPPED_CONTROL_CAUSES), and
  what each slide's speaker note records (SLIDE_NOTES). The Hollow title families
  (TITLE_FAMILIES) are a normalising rule, also a judgment. The choice of the three survey
  phrases and the three Hollow topics that stand for the bench questions (BENCH_PHRASES,
  QUIET_PHRASES, BENCH_TOPICS, used by SD-43 to SD-50) is a judgment of the same kind, and so are
  the tables of SD-53 to SD-72 (IRON_TIP_BURN_CAUSES, SYSTEM_TOPICS, the arrival types of arrival()).
  Every one is listed in full here, so a reader can check each figure against its table.
"""

from __future__ import annotations

import collections
import csv
import datetime as dt
import re
import sys
from pathlib import Path
from statistics import NormalDist

FILES = [
    "elfhr_seasonal_extract.csv",
    "exit_survey.csv",
    "workplace_incident_log.csv",
    "hollow_page_index.csv",
    "hollow_page_texts.csv",
    "onboarding_course_slides.csv",
]

# ---------------------------------------------------------------------------------------
# ALIAS TABLES. Keys are raw strings exactly as delivered; values are canonical names.
# Anything not listed keeps its raw string.
# ---------------------------------------------------------------------------------------

SIX_HALLS = ["Woodcraft", "Textiles", "Electronics", "Books & Games", "Assembly & Wrapping", "Repair & Refurbish"]

# Halls: used for elfhr hall_or_team, elfhr previous_hall_or_team and incident log hall.
HALL_CERTAIN = {
    "Woodcraft Hall": "Woodcraft",  # certain: "Hall" suffix
    "Hall 1 - Woodcraft": "Woodcraft",  # certain: Hall 1 is first in company section 9
    "Textile Hall": "Textiles",  # certain: singular plus "Hall" suffix
    "Hall 2 - Textiles": "Textiles",  # certain: Hall 2 is second in company section 9
    "Electronics Hall": "Electronics",  # certain: "Hall" suffix
    "Hall 3 - Electronics": "Electronics",  # certain: Hall 3 is third in company section 9
    "Books and Games": "Books & Games",  # certain: "and" for "&"
    "Assembly and Wrapping": "Assembly & Wrapping",  # certain: "and" for "&"
}
HALL_LIKELY = {
    "WOOD": "Woodcraft",  # likely: abbreviation; all rows carry a Workshops-family department
    "TEX": "Textiles",  # likely: abbreviation
    "ELEC": "Electronics",  # likely: abbreviation
    "B&G": "Books & Games",  # likely: initials
    "A&W": "Assembly & Wrapping",  # likely: initials
    "R&R": "Repair & Refurbish",  # likely: initials
}
HALL_GUESS = {
    "Wrapping": "Assembly & Wrapping",  # guess: truncation; same role mix and equipment, but could be a separate wrapping line
    "Repair": "Repair & Refurbish",  # guess: truncation; roles Sorter, Repair elf, Tester match
    "Hall 4 - Books": "Books & Games",  # guess: truncated name; Hall 4 fits company section 9 order
    "Hall 6 - Repair": "Repair & Refurbish",  # guess: truncated name; Hall 6 fits company section 9 order
}
# Left unplaced on purpose: "Seasonal Pool A" to "E" (all Family Relations, role Support agent) are
# kept as five distinct teams. SD-05 prints the effect of collapsing them into one.

# Departments: used for elfhr department and exit_survey department.
DEPARTMENT_CERTAIN = {
    "Workshop": "Workshops",  # certain: singular
    "Letters": "Letters Office",  # certain: truncation of a unique name
}
DEPARTMENT_LIKELY = {
    "WS": "Workshops",  # likely: abbreviation; every ElfHR row sits in one of the six halls
    "LO": "Letters Office",  # likely: initials; every ElfHR row sits in a Letters Office team
    "FR": "Family Relations",  # likely: initials (FR is also a language code; tables are per column)
    "Family Help Desk": "Family Relations",  # likely: the name of Family Relations' helpdesk system (company section 5)
    "Inventory": "Inventory and Procurement",  # likely: company section 5 uses "Inventory" as an owner name
}
DEPARTMENT_GUESS = {
    "Production": "Workshops",  # guess: not a company section 4 department; all ElfHR rows sit in the six halls
    "Logistics": "Depot & Hubs",  # guess: not a company section 4 department; all ElfHR rows sit in the Depot or hubs
}
# Units of brief section 3. Department after aliasing -> unit. "Other", IT, Quality and Facilities are
# grouped at unit level only: their department value contradicts their team on some rows.
DEPARTMENT_UNIT = {
    "Workshops": "Halls",
    "Inventory and Procurement": "Depot+hubs",
    "Depot & Hubs": "Depot+hubs",  # certain at unit level; which company section 4 department is unknown
    "Letters Office": "Letters Office",
    "Family Relations": "Family Relations",
    "Other": "Other departments",
    "IT": "Other departments",
    "Quality": "Other departments",
    "Facilities": "Other departments",
}

# Languages: elfhr preferred_language. ISO 639-1 codes -> English names.
LANGUAGE_CERTAIN = {
    "EN": "English", "DE": "German", "ES": "Spanish", "FR": "French", "PT": "Portuguese",
    "PL": "Polish", "RO": "Romanian", "SV": "Swedish", "IT": "Italian", "FI": "Finnish",
}
LANGUAGE_GUESS = {
    "UK": "Ukrainian",  # guess: ISO 639-1 "uk" is Ukrainian; "UK" could mean United Kingdom, i.e. English. Printed both ways
}

# Hollow owner: blank and "(deactivated user)" are merged into "no owner" (likely; reported separately too).
NO_OWNER = {"", "(deactivated user)"}

# Hollow title -> topic normaliser (likely). Titles are template-generated; the verb in "How to <verb>"
# is combined with topics at random ("How to calibrate ElfHR passwords"), so it is dropped.
TITLE_PREFIXES = ["Copy of ", "DRAFT ", "FAQ - ", "Onboarding: ", "Policy: ", "Process: "]
TITLE_VERBS = ["calibrate", "check", "clean", "find", "label", "log", "order", "print", "report", "request", "reset", "set up"]
TITLE_SUFFIXES = [" (old)", " v2", " checklist", " troubleshooting", ": user guide"]
# After prefixes, verb and suffix are stripped, each title family below is collapsed into one topic (the
# part after the family's prefix is a date, a year or a station name, not a subject). Any other title is
# case-folded and loses a leading "the ", "a " or "an " (except "The Hollow search", a system name).
TITLE_FAMILIES = [  # (match, family): match is ("prefix", text) or ("prefix+suffix", text, suffix)
    (("prefix", "Meeting notes "), "meeting notes"),  # dated titles, e.g. "Meeting notes 2013-06-09"
    (("prefix", "Rota "), "rota"),  # one title per year
    (("prefix+suffix", "Season ", " retrospective"), "season retrospective"),  # one title per year
    (("prefix", "Station setup: "), "station setup"),  # one title per station
]
NOT_HOWTO_TOPICS = {"team page", "contacts list", "meeting notes", "rota", "season retrospective", "station setup"}

# ---------------------------------------------------------------------------------------
# CLASSIFICATION TABLES (judgments, not aliases).
# ---------------------------------------------------------------------------------------

# What each distinct Hollow text holds. "Information correct as of YYYY" and "Attendees: see list..."
# are matched by prefix below.
TEXT_CLASS = {
    "Open FORGE, go to Orders > Rejects, choose the reason code and press F9.": "instruction",
    "Rejects are logged on the paper sheet at the end of the line. The hall clerk types them into FORGE on Fridays.": "instruction",
    "Since 2021 rejects are logged in the hall spreadsheet, not FORGE.": "instruction",
    "Rev D boards are no longer used.": "instruction",
    "Glowbot boards: rev C has a blue dot, rev D has two dots.": "instruction",
    "Guards were upgraded in 2020. Old instructions do not apply.": "instruction",  # a warning; counted as instruction
    "Use the swap sheet on the hall noticeboard.": "instruction",
    "Ask your hall lead. Swaps are entered in ElfHR.": "instruction",  # part pointer, part instruction
    "Report to the Safety Office in Building 2.": "instruction",
    "Set the iron to 320C. Use the wet sponge.": "instruction",
    "Battery trays moved to the stores cage in 2023.": "instruction",
    "Spare battery trays are in cupboard E-14.": "instruction",
    "Ask your team lead.": "pointer to a person",
    "See Halvard.": "pointer to a person",  # page text only; says nothing about the person
    "Contents moved to the team spreadsheet.": "pointer elsewhere",
    "See the newer page.": "pointer elsewhere",
    "Step 1: log in. Step 2: open the menu. Step 3: follow the instructions on screen.": "placeholder",  # boilerplate, no content
    "This page is being updated.": "placeholder",
    "TODO": "placeholder",
    "Old page - do not use.": "stale marker",
    "Action: write down station setups before the veterans retire. Owner: TBD.": "meeting or retrospective note",
    "Went well: the Night. Didn't go well: October onboarding, too many new elves at once.": "meeting or retrospective note",
}
# Which instruction texts give a different answer on the same subject is derived, not listed: the subject
# of a text is topic(title) of the rows that carry it, and a subject with two or more distinct instruction
# texts is a "competing set" (SD-39).

# Exit survey what_was_missing: non-answers, the returner phrases, the "what to do in the hall" phrases,
# and whether a classroom could cover each phrase.
SURVEY_NON_ANSWERS = {"", "-", "nothing"}
RETURNER_PHRASES = ["the same 3 days again - I've done it before", "being put back in my old hall", "I know the job, but not this hall"]
IN_HALL_PHRASES = ["anything about my actual job", "how to use my station", "the hall's own rules", "a map of the hall",
                   "where things are kept (battery trays!)", "I felt I was in the way the first week",
                   "who to ask when the veteran is busy"]
CLASSROOM = {
    "training in my language": "coverable as sequenced",
    "how to log rejects in FORGE": "coverable as sequenced",  # borderline: depends on the hall's route
    "safety for my machine, not a video": "only if the hall is known before the course",
    "anything about my actual job": "only if the hall is known before the course",
    "a map of the hall": "only if the hall is known before the course",
    "the hall's own rules": "only if the hall is known before the course",
    "being put back in my old hall": "not coverable",
    "I know the job, but not this hall": "not coverable",
    "the same 3 days again - I've done it before": "not coverable",
    "I started late and only got one day": "not coverable",
    "how to use my station": "not coverable",
    "where things are kept (battery trays!)": "not coverable",
    "which board revision is which": "not coverable",  # borderline: changes during the season
    "can't look anything up on the floor (no phones, no screens)": "not coverable",
    "the Hollow pages were out of date": "not coverable",
    "more time with the veteran": "not coverable",
    "who to ask when the veteran is busy": "not coverable",
    "I felt I was in the way the first week": "not coverable",
    "more breaks": "not coverable",
}
PEOPLE_HELPED = ["my buddy at the station", "the old hands in my hall", "the people", "my team lead",
                 "asking the same veteran 100 times", "a returner translated for me"]

# Incident log: trailing remarks (exact strings or prefixes after the first ". ").
UNFAMILIAR_HALL_REMARKS = ["Experienced elf, new to this hall", "Normally works in ", "Returning elf, first season in "]
SUPERVISION_REMARKS = ["New elf, shadowing", "Veteran was with another new elf"]
OTHER_REMARKS = ["First week on the station"]  # all first season; counted by SD-30 separately
# Incident causes (the part of description before the first ". ") that name a control the elf did not
# use (judgment). The broad search below also matches two causes that are not a skipped control.
SKIPPED_CONTROL_CAUSES = [
    "Guard left open, sleeve caught",
    "Hand slipped near chuck, guard not used",
    "Chip in eye, guard not lowered",
    "Fume exposure, extractor not switched on",
    "Spark in eye, no goggles",
    "Burn - iron left out of holder",
]
CONTROL_NOT_SKIPPED = ["Did not know guard interlock had to be reset", "Blade guard set too high"]
CONTROL_WORDS = re.compile(r"guard|goggles|extractor|out of holder", re.IGNORECASE)

# What each speaker note records about its slide, read by hand (slide_no -> class; reason in the comment).
SLIDE_NOTES = {
    1: "no change",  # stage direction
    8: "no change",  # stage direction
    24: "changed or doubted",  # "Numbers from Season 2021 - update if you have newer ones."
    26: "changed or doubted",  # "Cut-off date: check with Letters Office." (the slide says 15 December; company section 3 gives 10 December)
    42: "no change",  # cites "Charter v2 (2019)"; says nothing about a change
    46: "no change",  # stage direction
    55: "no change",  # how the video is shown
    56: "changed or doubted",  # "Building 2 closed in 2023? Check."
    57: "no change",  # defers to the hall's own rules; nothing on the slide changed
    79: "changed or doubted",  # "Rosters now go to halls as PDFs."
    85: "no change",  # stage direction
    86: "qualifies",  # "Search results show oldest first - scroll.": a workaround, not a changed fact
    102: "changed or doubted",  # "Forum archived 2023?"
    103: "qualifies",  # "Some spaces haven't been updated in years.": the slide's fact stands, its use is doubted
    105: "changed or doubted",  # "Toybox = GIFTBOOK now."
    107: "no change",  # defers to the halls
}

# Returner bands of seasons_worked used by SD-04 and SD-05 (a choice; no source defines bands).
SEASONS_BANDS = [("2-3", lambda s: 2 <= s <= 3), ("4-6", lambda s: 4 <= s <= 6), ("7-9", lambda s: 7 <= s <= 9), ("10+", lambda s: s >= 10)]

SEASON_START = dt.date(2025, 10, 6)  # Monday of the first contract_start; week 0 of the season
SEASON_END = dt.date(2025, 12, 23)  # brief sections 2 and 3: seasonal contracts end on 23 December


# ---------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------

def load(folder: Path, name: str) -> list[dict[str, str]]:
    with open(folder / name, newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def blank(value: str | None) -> bool:
    return value is None or value.strip() == ""


def pct(part: int, whole: int) -> str:
    return f"{part}/{whole} = {100 * part / whole:.1f}%" if whole else f"{part}/0"


def ordered(counter: collections.Counter) -> list[tuple]:
    return sorted(counter.items(), key=lambda item: (-item[1], str(item[0])))


def day(value: str) -> dt.date:
    return dt.date.fromisoformat(value)


def hall(value: str, tier: str = "all") -> str:
    """Canonical hall at a tier: raw, certain, likely (certain + likely) or all."""
    if tier == "raw":
        return value
    tables = {"certain": [HALL_CERTAIN], "likely": [HALL_CERTAIN, HALL_LIKELY],
              "all": [HALL_CERTAIN, HALL_LIKELY, HALL_GUESS]}[tier]
    for table in tables:
        if value in table:
            return table[value]
    return value


def department(value: str, tier: str = "all") -> str:
    """Canonical department at a tier: raw, certain, likely (certain + likely) or all."""
    tables = {"raw": [], "certain": [DEPARTMENT_CERTAIN], "likely": [DEPARTMENT_CERTAIN, DEPARTMENT_LIKELY],
              "all": [DEPARTMENT_CERTAIN, DEPARTMENT_LIKELY, DEPARTMENT_GUESS]}[tier]
    for table in tables:
        if value in table:
            return table[value]
    return value


def tier_needed(value: str, certain: dict, likely: dict, guess: dict) -> str:
    """Which alias tier a raw value needs: none, certain, likely or guess."""
    for name, table in (("certain", certain), ("likely", likely), ("guess", guess)):
        if value in table:
            return name
    return "none"


def unit(row: dict[str, str], tier: str = "all") -> str:
    return DEPARTMENT_UNIT.get(department(row["department"], tier), "UNPLACED " + row["department"])


def place(row: dict[str, str]) -> str:
    """Six halls by name (all aliases); everything else by unit."""
    name = hall(row["hall_or_team"])
    return name if name in SIX_HALLS else unit(row)


def language(value: str, uk: str = LANGUAGE_GUESS["UK"]) -> str:
    if value in LANGUAGE_CERTAIN:
        return LANGUAGE_CERTAIN[value]
    if value in LANGUAGE_GUESS:
        return uk  # the guess table's reading by default; SD-14 also prints the other reading
    return value


def family(text: str) -> str | None:
    for match, name in TITLE_FAMILIES:
        if match[0] == "prefix" and text.startswith(match[1]):
            return name
        if match[0] == "prefix+suffix" and text.startswith(match[1]) and text.endswith(match[2]):
            return name
    return None


def topic(title: str, families: bool = True) -> str:
    text = title
    for prefix in ("Copy of ", "DRAFT "):
        if text.startswith(prefix):
            text = text[len(prefix):]
    for prefix in TITLE_PREFIXES[2:]:
        if text.startswith(prefix):
            text = text[len(prefix):]
            break
    if text.startswith("How to "):
        rest = text[len("How to "):]
        for verb in sorted(TITLE_VERBS, key=len, reverse=True):
            if rest.startswith(verb + " "):
                text = rest[len(verb) + 1:]
                break
    for suffix in TITLE_SUFFIXES:
        if text.endswith(suffix):
            text = text[: -len(suffix)]
            break
    if families and family(text):
        return family(text)
    lowered = text.lower()
    if lowered != "the hollow search":
        for article in ("the ", "a ", "an "):
            if lowered.startswith(article):
                lowered = lowered[len(article):]
                break
    return lowered


def text_class(text: str) -> str:
    if text.startswith("Information correct as of "):
        return "stale marker"
    if text.startswith("Attendees: see list."):
        return "meeting or retrospective note"
    return TEXT_CLASS.get(text, "UNCLASSIFIED")


def remark(description: str) -> str:
    parts = description.split(". ", 1)
    return parts[1] if len(parts) > 1 else ""


def first(row: dict[str, str]) -> bool:
    return row["seasons_worked"].strip() == "1"


def returner(row: dict[str, str]) -> bool:
    value = row["seasons_worked"].strip()
    return value != "" and int(value) > 1


def flag_yes(row: dict[str, str]) -> bool:
    return row["left_early"].strip().lower() in ("y", "yes")


def ended_early(row: dict[str, str]) -> bool:
    return day(row["contract_end"]) < SEASON_END


def season_week(date: str) -> int:
    return (day(date) - SEASON_START).days // 7


# ---------------------------------------------------------------------------------------
# Raw sections (no alias merging)
# ---------------------------------------------------------------------------------------

def profile(name: str, rows: list[dict[str, str]], top: int = 12, list_all_up_to: int = 45) -> None:
    print(f"\n## {name}: {len(rows)} rows")
    for column in rows[0].keys():
        values = [row[column] for row in rows]
        blanks = sum(1 for value in values if blank(value))
        counts = collections.Counter(value for value in values if not blank(value))
        line = f"- {column}: {len(counts)} distinct, {pct(blanks, len(rows))} blank"
        ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
        if len(counts) <= list_all_up_to:
            line += " | " + "; ".join(f"{key!r}: {count}" for key, count in ranked)
        else:
            keys = sorted(counts)
            line += f" | min {keys[0][:40]!r}, max {keys[-1][:40]!r} | most common: "
            line += "; ".join(f"{key[:60]!r}: {count}" for key, count in ranked[:top])
        print(line)


def seasons_band(row: dict[str, str]) -> str:
    value = row["seasons_worked"].strip()
    if not value:
        return "blank"
    return "first season" if value == "1" else "returner"


def workforce(hr: list[dict[str, str]]) -> None:
    print("\n## Cross-tabs: ElfHR seasonal extract (raw strings)")
    total = len(hr)
    firsts = [row for row in hr if row["seasons_worked"] == "1"]
    returners = [row for row in hr if row["seasons_worked"] != "1"]
    print(f"- first season: {pct(len(firsts), total)}; returners: {pct(len(returners), total)}")
    with_previous = [row for row in returners if not blank(row["previous_hall_or_team"])]
    same = sum(1 for row in with_previous if row["previous_hall_or_team"] == row["hall_or_team"])
    print(f"- returners with a previous hall recorded: {pct(len(with_previous), len(returners))}")
    print(f"- of those, current hall string equals previous hall string: {pct(same, len(with_previous))}"
          " (RAW STRINGS: spelling variants of one hall count as different)")
    print(f"- first-season rows that carry a previous hall: {sum(1 for row in firsts if not blank(row['previous_hall_or_team']))}")
    late = [row for row in hr if row["course_attended"].startswith("1-day")]
    print(f"- one-day course (late start): {pct(len(late), total)}; of them first season: {pct(sum(1 for row in late if row['seasons_worked'] == '1'), len(late))}")
    print(f"- contract_start values: {ordered(collections.Counter(row['contract_start'] for row in hr))}")
    filled = [row for row in hr if not blank(row["left_early"])]
    print(f"- left_early filled in: {pct(len(filled), total)}; yes among filled: {pct(sum(map(flag_yes, filled)), len(filled))}")
    for label, group in (("first season", firsts), ("returners", returners), ("one-day course", late)):
        group_filled = [row for row in group if not blank(row["left_early"])]
        print(f"  - {label}: left early {pct(sum(map(flag_yes, group_filled)), len(group_filled))} of rows with the field filled")
    print(f"- early leavers (flag) by month of contract_end: {sorted(collections.Counter(row['contract_end'][:7] for row in hr if flag_yes(row)).items())}")
    print(f"- onboarding_completed: {ordered(collections.Counter(row['onboarding_completed'] or '(blank)' for row in hr))}")
    print(f"- preferred_language among first season: {ordered(collections.Counter(row['preferred_language'] for row in firsts))}")


def survey_raw(ex: list[dict[str, str]]) -> None:
    print("\n## Cross-tabs: exit survey (raw strings)")
    scores = collections.Counter(row["prepared_score"] for row in ex)
    print(f"- prepared_score 4 or 5 (one reading of 'prepared well'): {pct(scores['4'] + scores['5'], len(ex))}")
    for band in ("first season", "returner", "blank"):
        group = [row for row in ex if seasons_band(row) == band]
        counts = collections.Counter(row["prepared_score"] for row in group)
        print(f"- {band}: {len(group)} responses, scores {sorted(counts.items())}, 4 or 5: {pct(counts['4'] + counts['5'], len(group))}")
    for column in ("what_was_missing", "what_helped"):
        for band in ("first season", "returner"):
            counts = collections.Counter(row[column].strip() or "(blank)" for row in ex if seasons_band(row) == band)
            print(f"- {column}, {band}: {ordered(counts)}")


def incidents_raw(inc: list[dict[str, str]]) -> None:
    print("\n## Cross-tabs: workplace incident log (raw strings)")
    total = len(inc)
    print(f"- seasons_worked = 1: {pct(sum(1 for row in inc if row['seasons_worked'] == '1'), total)}")
    known_weeks = [row for row in inc if not blank(row["weeks_since_start"])]
    print(f"- weeks_since_start 0 to 3: {pct(sum(1 for row in known_weeks if int(row['weeks_since_start']) <= 3), len(known_weeks))} of rows with the field filled ({total - len(known_weeks)} blank)")
    print(f"- severity by band: {ordered(collections.Counter((row['severity'], seasons_band(row)) for row in inc))}")
    print(f"- incidents by month: {sorted(collections.Counter(row['date'][:7] for row in inc).items())}")
    remarks: collections.Counter = collections.Counter()
    for row in inc:
        text = remark(row["description"])
        text = re.sub(r"^Normally works in .*", "Normally works in [another hall]", text)
        text = re.sub(r"^Returning elf, first season in .*", "Returning elf, first season in [hall] (usually [hall])", text)
        remarks[text or "(none)"] += 1
    print(f"- trailing remark in description: {ordered(remarks)}")
    print(f"- description mentions 'new to this hall': {sum(1 for row in inc if 'new to this hall' in row['description'].lower())}")


def hollow_raw(index: list[dict[str, str]], texts: list[dict[str, str]]) -> None:
    print("\n## Cross-tabs: The Hollow (raw strings)")
    total = len(index)
    views = sorted((int(row["views_last_season"]) for row in index), reverse=True)
    print(f"- pages with 0 views last season: {pct(sum(1 for view in views if view == 0), total)}; with 2 or fewer: {pct(sum(1 for view in views if view <= 2), total)}")
    print(f"- share of all views on the 10 most viewed pages: {pct(sum(views[:10]), sum(views))}; on the 100 most viewed: {pct(sum(views[:100]), sum(views))}")
    print(f"- owner blank: {pct(sum(1 for row in index if blank(row['owner'])), total)}; owner '(deactivated user)': {pct(sum(1 for row in index if row['owner'] == '(deactivated user)'), total)}")
    print(f"- last_edited by year: {sorted(collections.Counter(row['last_edited'][:4] for row in index).items())}")
    titles = collections.Counter(row["title"] for row in index)
    print(f"- distinct titles: {len(titles)}; pages whose exact title is shared with another page: {pct(sum(count for count in titles.values() if count > 1), total)}")
    index_ids = {row["page_id"] for row in index}
    missing = [row["page_id"] for row in texts if row["page_id"] not in index_ids]
    print(f"- page texts: {len(texts)} rows, {len({row['text'] for row in texts})} distinct texts; page_ids absent from the index: {missing}")
    print(f"- text values by frequency: {ordered(collections.Counter(row['text'] for row in texts))}")
    by_title: dict[str, set[str]] = collections.defaultdict(set)
    for row in texts:
        by_title[row["title"]].add(row["text"])
    print("- exact titles that carry more than one distinct text:")
    for title in sorted(by_title):
        if len(by_title[title]) > 1:
            print(f"  - {title!r}: {sorted(by_title[title])}")


def slides_raw(deck: list[dict[str, str]]) -> None:
    print("\n## Cross-tabs: onboarding course slides (raw strings)")
    print(f"- slides by day and section: {sorted(collections.Counter((row['day'], row['section']) for row in deck).items())}")
    print(f"- last_revised by year: {sorted(collections.Counter(row['last_revised'][:4] for row in deck).items())}")
    print("- slides with speaker notes:")
    for row in deck:
        if not blank(row["speaker_notes"]):
            print(f"  - day {row['day']} slide {row['slide_no']} [{row['section']}] {row['title']!r}: {row['slide_text']!r} | notes: {row['speaker_notes']!r}")


# ---------------------------------------------------------------------------------------
# SD figures (published in knowledge/numbers.md)
# ---------------------------------------------------------------------------------------

def sd(label: str, text: str) -> None:
    print(f"{label} {text}")


def sd_workforce(hr: list[dict[str, str]], data: dict[str, list[dict[str, str]]]) -> None:
    print("\n## SD figures: sample sizes and ElfHR seasonal extract")
    sd("SD-01", "rows per file: " + "; ".join(f"{name} {len(data[name])}" for name in FILES))
    total = len(hr)
    firsts = [row for row in hr if first(row)]
    rets = [row for row in hr if returner(row)]
    sd("SD-02", f"first season (seasons_worked = 1): {pct(len(firsts), total)}; returners (> 1): {pct(len(rets), total)}")

    units = collections.Counter(unit(row) for row in hr)
    sd("SD-03", "unit mix (department, all department aliases): " + "; ".join(f"{name} {pct(count, total)}" for name, count in ordered(units)))
    team_unit = {}
    for row in hr:
        team_unit.setdefault(hall(row["hall_or_team"]), set()).add(unit(row))
    split = sorted(name for name, found in team_unit.items() if len(found) > 1)
    needed = collections.Counter(tier_needed(row["department"], DEPARTMENT_CERTAIN, DEPARTMENT_LIKELY, DEPARTMENT_GUESS) for row in hr)
    sd("SD-03", f"  rows placed by a certain alias {needed['certain']}, by a likely alias {needed['likely']}, by a guess alias {needed['guess']} (Production {sum(1 for row in hr if row['department'] == 'Production')}, Logistics {sum(1 for row in hr if row['department'] == 'Logistics')}); no alias needed {needed['none']}")
    for tier in ("raw", "certain", "likely"):
        sd("SD-03", f"  unit mix at tier {tier}: " + "; ".join(f"{name} {count}" for name, count in ordered(collections.Counter(unit(row, tier) for row in hr)) if not name.startswith("UNPLACED")) + f"; unplaced {sum(1 for row in hr if unit(row, tier).startswith('UNPLACED'))}")
    sd("SD-03", f"  check: hall_or_team values (after all HALL_* aliases) whose rows fall in more than one department unit: {split if split else 'none'}")
    for guess in DEPARTMENT_GUESS:
        sd("SD-03", f"  where the guess rows sit, department {guess!r}: hall_or_team after HALL_* aliases {ordered(collections.Counter(hall(row['hall_or_team']) for row in hr if row['department'] == guess))}")
    print("  department raw values per unit: " + "; ".join(
        f"{name}: {sorted(collections.Counter(row['department'] for row in hr if unit(row) == name).items())}" for name in sorted(units)))

    with_prev = [row for row in rets if not blank(row["previous_hall_or_team"])]
    blank_prev = len(rets) - len(with_prev)
    sd("SD-04", f"returners with previous_hall_or_team blank: {pct(blank_prev, len(rets))}; first-season rows with a previous hall: {sum(1 for row in firsts if not blank(row['previous_hall_or_team']))}")
    for label, group in SEASONS_BANDS:
        band = [row for row in rets if group(int(row["seasons_worked"]))]
        sd("SD-04", f"  previous hall filled, seasons {label}: {pct(sum(1 for row in band if not blank(row['previous_hall_or_team'])), len(band))}")
    for name in sorted(units):
        group = [row for row in rets if unit(row) == name]
        sd("SD-04", f"  previous hall filled, unit {name}: {pct(sum(1 for row in group if not blank(row['previous_hall_or_team'])), len(group))}")

    for tier in ("raw", "certain", "likely", "all"):
        same = sum(1 for row in with_prev if hall(row["hall_or_team"], tier) == hall(row["previous_hall_or_team"], tier))
        sd("SD-05", f"same hall or team as previous, {tier}: {pct(same, len(with_prev))} of returners with a previous hall; {pct(same, len(rets))} of all returners")
    pool = lambda value: "Seasonal Pool" if value.startswith("Seasonal Pool") else hall(value)
    same_pool = sum(1 for row in with_prev if pool(row["hall_or_team"]) == pool(row["previous_hall_or_team"]))
    sd("SD-05", f"  sensitivity, all aliases and Seasonal Pool A-E as one team: {pct(same_pool, len(with_prev))}")
    matched = [row for row in with_prev if hall(row["hall_or_team"]) == hall(row["previous_hall_or_team"])]
    via_alias = sum(1 for row in matched if hall(row["hall_or_team"], "certain") != hall(row["previous_hall_or_team"], "certain"))
    sd("SD-05", f"  same-hall matches that need a likely or guess alias: {via_alias} of {len(matched)}")
    sd("SD-05", f"  upper bound if every blank previous hall were the same hall: {pct(len(matched) + blank_prev, len(rets))}")
    for label, group in SEASONS_BANDS:
        band = [row for row in with_prev if group(int(row["seasons_worked"]))]
        sd("SD-05", f"  same hall, seasons {label}: {pct(sum(1 for row in band if hall(row['hall_or_team']) == hall(row['previous_hall_or_team'])), len(band))}")
    for name in sorted(units):
        group = [row for row in with_prev if unit(row) == name]
        sd("SD-05", f"  same hall or team, current unit {name}: {pct(sum(1 for row in group if hall(row['hall_or_team']) == hall(row['previous_hall_or_team'])), len(group))}")

    hall_rets = [row for row in with_prev if hall(row["hall_or_team"]) in SIX_HALLS]
    moved = sum(1 for row in hall_rets if hall(row["hall_or_team"]) != hall(row["previous_hall_or_team"]))
    sd("SD-06", f"returners now in one of the six halls, with a previous hall, now in a different hall or team (all aliases): {pct(moved, len(hall_rets))}")
    for tier in ("certain", "likely"):
        group = [row for row in with_prev if hall(row["hall_or_team"], tier) in SIX_HALLS]
        sd("SD-06", f"  same at tier {tier} (only rows whose current hall that tier places): {pct(sum(1 for row in group if hall(row['hall_or_team'], tier) != hall(row['previous_hall_or_team'], tier)), len(group))}")
    for name in SIX_HALLS:
        group = [row for row in hall_rets if hall(row["hall_or_team"]) == name]
        same = sum(1 for row in group if hall(row["previous_hall_or_team"]) == name)
        sd("SD-06", f"  current hall {name}: same {pct(same, len(group))}; from elsewhere {len(group) - same}")
    unit_moves = [row for row in with_prev if unit(row) != "Halls" and hall(row["previous_hall_or_team"]) in SIX_HALLS]
    into_halls = [row for row in with_prev if unit(row) == "Halls" and hall(row["previous_hall_or_team"]) not in SIX_HALLS]
    sd("SD-06", f"  returners with a previous hall in the six halls now outside them: {len(unit_moves)}; returners now in a hall whose previous place was outside the six halls: {len(into_halls)}")

    late = [row for row in hr if row["course_attended"] == "1-day (late start)"]
    agree = all((row["course_attended"] == "1-day (late start)") == (day(row["contract_start"]) > SEASON_START) for row in hr)
    sd("SD-07", f"late starters (course_attended '1-day (late start)'): {pct(len(late), total)}; same rows as contract_start after 2025-10-06: {agree}")
    sd("SD-07", f"  of them first season {pct(sum(map(first, late)), len(late))}; returners {pct(sum(map(returner, late)), len(late))}")
    starts = collections.Counter(row["contract_start"] for row in late)
    starts_first = collections.Counter(row["contract_start"] for row in late if first(row))
    sd("SD-07", "  by contract_start (all / first season): " + "; ".join(f"{key} {starts[key]} / {starts_first[key]}" for key in sorted(starts)))
    end_of_month = sum(count for key, count in starts.items() if key >= "2025-10-27")
    sd("SD-07", f"  started 27 Oct or 3 Nov: {pct(end_of_month, len(late))}")
    for name in sorted({place(row) for row in hr}):
        group = [row for row in hr if place(row) == name]
        sd("SD-07", f"  late-starter share, {name}: {pct(sum(1 for row in group if row in late), len(group))}")

    three = [row for row in hr if row["course_attended"] == "3-day"]
    yes = lambda rows: sum(1 for row in rows if row["onboarding_completed"] == "Y")
    filled = [row for row in hr if not blank(row["onboarding_completed"])]
    sd("SD-08", f"onboarding_completed Y among 3-day rows: {pct(yes(three), len(three))}; among non-blank rows: {pct(yes(filled), len(filled))}; among all rows: {pct(yes(hr), total)}")
    blanks = [row for row in hr if blank(row["onboarding_completed"])]
    sd("SD-08", f"  blank onboarding_completed: {len(blanks)}, of which late starters {sum(1 for row in blanks if row in late)}; late starters Y {yes(late)}, N {sum(1 for row in late if row['onboarding_completed'] == 'N')}")

    within21 = [row for row in firsts if (day(row["contract_end"]) - day(row["contract_start"])).days <= 21]
    early_first = [row for row in firsts if ended_early(row)]
    sd("SD-09", f"first season, contract_end within 21 days of contract_start: {pct(len(within21), len(firsts))}; first season with contract_end before 2025-12-23: {pct(len(early_first), len(firsts))}")
    sd("SD-09", f"  same rows: {set(map(id, within21)) == set(map(id, early_first))}; their length contract_end - contract_start, days: {min((day(r['contract_end']) - day(r['contract_start'])).days for r in early_first)} to {max((day(r['contract_end']) - day(r['contract_start'])).days for r in early_first)}; under 21 days (strictly): {pct(sum(1 for row in firsts if (day(row['contract_end']) - day(row['contract_start'])).days < 21), len(firsts))}")
    sd("SD-09", f"  of the {len(within21)}, left_early blank: {sum(1 for row in within21 if blank(row['left_early']))}")
    early_ret = [row for row in rets if ended_early(row)]
    sd("SD-09", f"  returners with contract_end before 2025-12-23: {pct(len(early_ret), len(rets))}")

    def flag_line(rows: list[dict[str, str]]) -> str:
        yes_n = sum(map(flag_yes, rows))
        nonblank = [row for row in rows if not blank(row["left_early"])]
        blank_n = len(rows) - len(nonblank)
        return (f"blanks excluded {pct(yes_n, len(nonblank))}; blank = N {pct(yes_n, len(rows))}; "
                f"blank = Y {pct(yes_n + blank_n, len(rows))}")
    sd("SD-10", f"left_early blank: {pct(sum(1 for row in hr if blank(row['left_early'])), total)}; Y and yes merged")
    sd("SD-10", f"  first season, flag only: {flag_line(firsts)}")
    sd("SD-10", f"  all rows, flag only: {flag_line(hr)}")
    early_all = [row for row in hr if ended_early(row)]
    sd("SD-10", f"  contract_end before 2025-12-23 with a blank flag: {pct(sum(1 for row in early_all if blank(row['left_early'])), len(early_all))}")
    contradict = sum(1 for row in hr if flag_yes(row) and not ended_early(row))
    sd("SD-10", f"  flag Y but contract_end on or after 2025-12-23: {contradict}; flag N but contract_end before: {sum(1 for row in hr if row['left_early'] == 'N' and ended_early(row))}")

    for label, rows in (("1-day", [row for row in firsts if row in late]), ("3-day", [row for row in firsts if row not in late])):
        sd("SD-11", f"first season, {label}: contract_end before 2025-12-23 {pct(sum(map(ended_early, rows)), len(rows))}")

    same_rows = [row for row in with_prev if hall(row["hall_or_team"]) == hall(row["previous_hall_or_team"])]
    moved_rows = [row for row in with_prev if hall(row["hall_or_team"]) != hall(row["previous_hall_or_team"])]
    none_rows = [row for row in rets if blank(row["previous_hall_or_team"])]
    sd("SD-12", "returners, contract_end before 2025-12-23 (all aliases): " + "; ".join(
        f"{label} {pct(sum(map(ended_early, rows)), len(rows))}" for label, rows in (("same hall", same_rows), ("moved", moved_rows), ("no previous hall", none_rows))))
    c_same = [row for row in with_prev if hall(row["hall_or_team"], "certain") == hall(row["previous_hall_or_team"], "certain")]
    c_moved = [row for row in with_prev if hall(row["hall_or_team"], "certain") != hall(row["previous_hall_or_team"], "certain")]
    sd("SD-12", "  same, certain hall aliases only: " + "; ".join(
        f"{label} {pct(sum(map(ended_early, rows)), len(rows))}" for label, rows in (("same hall", c_same), ("moved", c_moved))))
    sd("SD-12", "  same, left_early flag, blanks excluded: " + "; ".join(
        f"{label} {pct(sum(map(flag_yes, rows)), sum(1 for row in rows if not blank(row['left_early'])))}" for label, rows in (("same hall", same_rows), ("moved", moved_rows))))

    for name in sorted({place(row) for row in firsts}):
        group = [row for row in firsts if place(row) == name]
        sd("SD-13", f"first season, contract_end before 2025-12-23, {name}: {pct(sum(map(ended_early, group)), len(group))}")

    for uk in ("Ukrainian", "English"):
        other = sum(1 for row in firsts if language(row["preferred_language"], uk) not in ("English", "German"))
        sd("SD-14", f"first season, preferred_language neither English nor German (UK = {uk}): {pct(other, len(firsts))}")
    raw_other = sum(1 for row in firsts if row["preferred_language"] not in ("English", "German"))
    sd("SD-14", f"  same on raw strings (EN and DE count as other languages): {pct(raw_other, len(firsts))}")
    langs = collections.Counter(language(row["preferred_language"]) for row in firsts)
    others = {name: count for name, count in langs.items() if name not in ("English", "German")}
    biggest = max(others.items(), key=lambda item: (item[1], item[0]))
    sd("SD-14", f"  languages other than English and German among first season: {len(others)}; largest {biggest[0]} {pct(biggest[1], len(firsts))}")
    sd("SD-14", f"  all rows: {pct(sum(1 for row in hr if language(row['preferred_language']) not in ('English', 'German')), total)}; returners: {pct(sum(1 for row in rets if language(row['preferred_language']) not in ('English', 'German')), len(rets))}")


def sd_survey(ex: list[dict[str, str]], hr: list[dict[str, str]]) -> None:
    print("\n## SD figures: exit survey")
    total = len(ex)
    scores = collections.Counter(row["prepared_score"] for row in ex)
    sd("SD-15", f"prepared_score distribution: {sorted(scores.items())}; 4 or 5: {pct(scores['4'] + scores['5'], total)}; 5 only: {pct(scores['5'], total)}")
    good = lambda rows: sum(1 for row in rows if row["prepared_score"] in ("4", "5"))
    firsts = [row for row in ex if first(row)]
    rets = [row for row in ex if returner(row)]
    blanks = [row for row in ex if blank(row["seasons_worked"])]
    sd("SD-16", f"score 4 or 5: first season {pct(good(firsts), len(firsts))}; returners {pct(good(rets), len(rets))}; seasons blank {pct(good(blanks), len(blanks))}")
    low = lambda rows: sum(1 for row in rows if row["prepared_score"] in ("1", "2"))
    sd("SD-16", f"  score 1 or 2: first season {pct(low(firsts), len(firsts))}; returners {pct(low(rets), len(rets))}")
    needed = collections.Counter(tier_needed(row["department"], DEPARTMENT_CERTAIN, DEPARTMENT_LIKELY, DEPARTMENT_GUESS) for row in ex)
    sd("SD-17", f"rows placed by a certain alias {needed['certain']}, by a likely alias {needed['likely']}, by a guess alias {needed['guess']} (Production {sum(1 for row in ex if row['department'] == 'Production')}, Logistics {sum(1 for row in ex if row['department'] == 'Logistics')}); no alias needed {needed['none']}")
    halls_certain = [row for row in ex if unit(row, "certain") == "Halls"]
    sd("SD-17", f"  Halls at tier certain (Workshops and Workshop only): score 4 or 5 {pct(good(halls_certain), len(halls_certain))}")
    for name in sorted({unit(row) for row in ex}):
        group = [row for row in ex if unit(row) == name]
        sd("SD-17", f"score 4 or 5, unit {name} (department aliases): {pct(good(group), len(group))}")
    filled = len(firsts) + len(rets)
    finishers = [row for row in hr if not ended_early(row)]
    sd("SD-18", f"first-season share of respondents with seasons filled: {pct(len(firsts), filled)}; of all respondents if every blank were first season: {pct(len(firsts) + len(blanks), total)}")
    sd("SD-18", f"  ElfHR first-season share of rows with contract_end on or after 2025-12-23: {pct(sum(map(first, finishers)), len(finishers))}; contract_end of those rows: {sorted(collections.Counter(row['contract_end'] for row in finishers).items())}")

    missing = collections.Counter(row["what_was_missing"].strip() for row in ex)
    substantive = sum(count for phrase, count in missing.items() if phrase not in SURVEY_NON_ANSWERS)
    sd("SD-19", f"what_was_missing non-answers: '-' {missing['-']}, blank {missing['']}, 'nothing' {missing['nothing']}; substantive {substantive}")
    ret_total = sum(missing[phrase] for phrase in RETURNER_PHRASES)
    sd("SD-19", "  returner phrases: " + "; ".join(f"{phrase!r} {missing[phrase]}" for phrase in RETURNER_PHRASES) + f"; together {pct(ret_total, substantive)} of substantive")
    for phrase in RETURNER_PHRASES:
        sd("SD-19", f"  {phrase!r}: first season {sum(1 for row in firsts if row['what_was_missing'] == phrase)}, returners {sum(1 for row in rets if row['what_was_missing'] == phrase)}, seasons blank {sum(1 for row in blanks if row['what_was_missing'] == phrase)}")
    hall_total = sum(missing[phrase] for phrase in IN_HALL_PHRASES)
    sd("SD-20", "  'what to do in the hall' phrases: " + "; ".join(f"{phrase!r} {missing[phrase]}" for phrase in IN_HALL_PHRASES) + f"; together {pct(hall_total, substantive)} of substantive")
    in_hall_rows = [row for row in ex if row["what_was_missing"] in IN_HALL_PHRASES]
    sd("SD-20", f"  first-season share of those rows with seasons filled: {pct(sum(map(first, in_hall_rows)), sum(1 for row in in_hall_rows if not blank(row['seasons_worked'])))}")
    unclassified = sorted(phrase for phrase in missing if phrase not in SURVEY_NON_ANSWERS and phrase not in CLASSROOM)
    groups = collections.Counter()
    for phrase, count in missing.items():
        if phrase not in SURVEY_NON_ANSWERS:
            groups[CLASSROOM.get(phrase, "UNCLASSIFIED")] += count
    sd("SD-21", "what_was_missing by classroom coverage (judgment): " + "; ".join(f"{name} {pct(count, substantive)}" for name, count in ordered(groups)) + f"; unclassified phrases: {unclassified if unclassified else 'none'}")
    for name in ("coverable as sequenced", "only if the hall is known before the course"):
        sd("SD-21", f"  {name}: " + "; ".join(f"{phrase!r} {missing[phrase]}" for phrase, group in CLASSROOM.items() if group == name))
    forge, boards = missing["how to log rejects in FORGE"], missing["which board revision is which"]
    sd("SD-21", f"  borderline: FORGE moved to not coverable gives coverable {pct(groups['coverable as sequenced'] - forge, substantive)}; board revisions moved to coverable gives {pct(groups['coverable as sequenced'] + boards, substantive)}")

    helped = collections.Counter(row["what_helped"].strip() for row in ex)
    named = {phrase: count for phrase, count in helped.items() if phrase not in ("", "-", "n/a", "ok")}
    named_rows = sum(named.values())
    sd("SD-22", f"what_helped: {len(named)} phrases other than blank, '-', 'n/a', 'ok' ('nothing really' {helped['nothing really']} kept as an answer), {named_rows} rows; smallest {min(named.values())}, largest {max(named.values())} answers each")
    people = sum(helped[phrase] for phrase in PEOPLE_HELPED)
    sd("SD-22", f"  six phrases about people together: {pct(people, named_rows)} of rows with a phrase; {pct(people, total)} of all rows; " + "; ".join(f"{phrase!r} {helped[phrase]}" for phrase in PEOPLE_HELPED))
    shares = []
    for phrase in sorted(named):
        rows = [row for row in ex if row["what_helped"] == phrase and not blank(row["seasons_worked"])]
        shares.append(100 * sum(map(first, rows)) / len(rows))
    sd("SD-22", f"  first-season share of each phrase (seasons filled) ranges {min(shares):.1f}% to {max(shares):.1f}%; base {100 * len(firsts) / filled:.1f}%")


def sd_incidents(inc: list[dict[str, str]], hr: list[dict[str, str]]) -> None:
    print("\n## SD figures: workplace incident log")
    total = len(inc)
    halls = collections.Counter(hall(row["hall"]) for row in inc)
    sd("SD-23", "incidents by hall (all aliases): " + "; ".join(f"{name} {pct(count, total)}" for name, count in ordered(halls)))
    needed = collections.Counter(tier_needed(row["hall"], HALL_CERTAIN, HALL_LIKELY, HALL_GUESS) for row in inc)
    sd("SD-23", f"  rows placed by a certain alias {needed['certain']}, by a likely alias {needed['likely']}, by a guess alias {needed['guess']}; no alias needed {needed['none']}")
    sd("SD-23", "  raw strings: " + "; ".join(f"{name} {count}" for name, count in ordered(collections.Counter(row["hall"] for row in inc))))
    sd("SD-23", f"  raw hall strings: {len(collections.Counter(row['hall'] for row in inc))}; rows outside the six halls after aliasing: {sum(count for name, count in halls.items() if name not in SIX_HALLS)}")
    sd("SD-23", f"  dates {min(row['date'] for row in inc)} to {max(row['date'] for row in inc)}")
    firsts = [row for row in inc if first(row)]
    rets = [row for row in inc if returner(row)]
    sd("SD-24", f"incidents with seasons_worked = 1: {pct(len(firsts), total)}; returners: {pct(len(rets), total)}")
    filled = [row for row in inc if not blank(row["weeks_since_start"])]
    exact = sum(1 for row in filled if int(row["weeks_since_start"]) == season_week(row["date"]))
    diffs = collections.Counter(int(row["weeks_since_start"]) - season_week(row["date"]) for row in filled)
    sd("SD-25", f"weeks_since_start equals whole weeks since 2025-10-06 by date: {pct(exact, len(filled))}; differences (field minus calendar week): {sorted(diffs.items())}")
    sd("SD-25", f"  weeks_since_start blank: {pct(total - len(filled), total)}")
    in_weeks = lambda rows, top: sum(1 for row in rows if not blank(row["weeks_since_start"]) and int(row["weeks_since_start"]) <= top)
    by_date = lambda rows, top: sum(1 for row in rows if season_week(row["date"]) <= top)
    for top in (3, 2):
        sd("SD-26", f"calendar weeks 0 to {top} by date (whole weeks since 2025-10-06; no blanks): {pct(by_date(inc, top), total)}; on the weeks_since_start field instead: {pct(in_weeks(inc, top), len(filled))} of filled")
    for label, rows in (("first season", firsts), ("returners", rets)):
        sd("SD-26", f"  calendar weeks 0 to 3 by date, {label}: {pct(by_date(rows, 3), len(rows))}")
    sd("SD-26", f"  by month {sorted(collections.Counter(row['date'][:7] for row in inc).items())}")

    hall_elves = [row for row in hr if hall(row["hall_or_team"]) in SIX_HALLS]
    weekly = []
    for week in range(12):
        start = SEASON_START + dt.timedelta(days=7 * week)
        end = start + dt.timedelta(days=6)
        active = sum(1 for row in hall_elves if day(row["contract_start"]) <= end and day(row["contract_end"]) >= start)
        count = sum(1 for row in inc if season_week(row["date"]) == week)
        weekly.append((week, count, active))
    early = [item for item in weekly if item[0] <= 3]
    later = [item for item in weekly if item[0] > 3]
    e_inc, e_wk = sum(item[1] for item in early), sum(item[2] for item in early)
    l_inc, l_wk = sum(item[1] for item in later), sum(item[2] for item in later)
    sd("SD-27", "incidents / active ElfHR-sample hall elves by calendar week: " + "; ".join(f"w{w} {c}/{a}" for w, c, a in weekly))
    sd("SD-27", f"  weeks 0-3 {e_inc}/{e_wk} sample elf-weeks; weeks 4-11 {l_inc}/{l_wk}; ratio of the two indices {(e_inc / e_wk) / (l_inc / l_wk):.1f}")

    unfamiliar = [row for row in inc if any(remark(row["description"]).startswith(prefix) for prefix in UNFAMILIAR_HALL_REMARKS)]
    sd("SD-28", f"remark names a returner in an unfamiliar hall: {pct(len(unfamiliar), total)}; of returner incidents {pct(len(unfamiliar), len(rets))}; all returners: {all(map(returner, unfamiliar))}")
    sd("SD-28", f"  rows with no trailing remark: {sum(1 for row in inc if not remark(row['description']))}")
    cause = lambda row: row["description"].split(". ", 1)[0]
    control = [row for row in inc if cause(row) in SKIPPED_CONTROL_CAUSES]
    broad = [row for row in inc if CONTROL_WORDS.search(row["description"])]
    lathe = [row for row in inc if row["equipment"] == "lathe"]
    sd("SD-29", f"cause is a skipped control (SKIPPED_CONTROL_CAUSES): {pct(len(control), total)}; by cause {ordered(collections.Counter(map(cause, control)))}")
    sd("SD-29", f"  by equipment: {ordered(collections.Counter(row['equipment'] for row in control))}; first season {sum(map(first, control))}, returners {sum(map(returner, control))}; lathe {sum(1 for row in control if row['equipment'] == 'lathe')}/{len(lathe)}")
    sd("SD-29", f"  broad search (guard, goggles, extractor, out of holder anywhere): {pct(len(broad), total)}; the difference is {ordered(collections.Counter((cause(row), row['equipment']) for row in broad if row not in control))}; unlisted causes in the broad set: {sorted({cause(row) for row in broad} - set(SKIPPED_CONTROL_CAUSES) - set(CONTROL_NOT_SKIPPED)) or 'none'}")
    supervision = [row for row in inc if remark(row["description"]) in SUPERVISION_REMARKS]
    sd("SD-30", f"remark 'New elf, shadowing' or 'Veteran was with another new elf': {pct(len(supervision), len(firsts))} of first-season incidents; rows outside first season: {sum(1 for row in supervision if not first(row))}")
    sd("SD-30", "  " + "; ".join(f"{text!r} {sum(1 for row in supervision if remark(row['description']) == text)}" for text in SUPERVISION_REMARKS))
    for text in OTHER_REMARKS:
        rows = [row for row in inc if remark(row["description"]) == text]
        sd("SD-30", f"  not counted above: remark {text!r} {len(rows)} rows; first season {sum(map(first, rows))}; weeks_since_start {sorted(collections.Counter(row['weeks_since_start'] or '(blank)' for row in rows).items())}")
    known = set(SUPERVISION_REMARKS) | set(OTHER_REMARKS)
    unlisted = [row for row in inc if remark(row["description"]) and remark(row["description"]) not in known
                and not any(remark(row["description"]).startswith(prefix) for prefix in UNFAMILIAR_HALL_REMARKS)]
    sd("SD-30", f"  remarks in no list: {len(unlisted)}")
    near = [row for row in inc if row["description"].startswith("Near miss")]
    sd("SD-31", f"rows starting 'Near miss': {len(near)}; equipment {sorted({row['equipment'] for row in near})}; severity {sorted({row['severity'] for row in near})}")
    sd("SD-31", f"  severity: {ordered(collections.Counter(row['severity'] for row in inc))}")


def sd_slides(deck: list[dict[str, str]], inc: list[dict[str, str]]) -> None:
    print("\n## SD figures: onboarding course slides")
    sd("SD-32", f"slides {len(deck)}; by day {sorted(collections.Counter(row['day'] for row in deck).items())}; by section {ordered(collections.Counter(row['section'] for row in deck))}")
    sd("SD-32", f"  last_revised {min(row['last_revised'] for row in deck)} to {max(row['last_revised'] for row in deck)}; by year {sorted(collections.Counter(row['last_revised'][:4] for row in deck).items())}")
    title_only = sum(1 for row in deck if row["slide_text"].strip().rstrip(".") == row["title"].strip().rstrip("."))
    notes = [row for row in deck if not blank(row["speaker_notes"])]
    sd("SD-33", f"slide_text is only the title: {pct(title_only, len(deck))}; speaker notes: {pct(len(notes), len(deck))}")
    unread = sorted(int(row["slide_no"]) for row in notes if int(row["slide_no"]) not in SLIDE_NOTES)
    for name in ("changed or doubted", "qualifies", "no change"):
        group = [row for row in notes if SLIDE_NOTES.get(int(row["slide_no"])) == name]
        sd("SD-33", f"  speaker note {name} (SLIDE_NOTES, judgment): {len(group)}: {', '.join('s' + row['slide_no'] for row in group)}")
    sd("SD-33", f"  slides with notes missing from SLIDE_NOTES: {unread or 'none'}")
    terms = sorted({row["equipment"] for row in inc} | {"guard", "goggles", "extractor", "interlock", "FORGE", "revision", "station"})
    hits = [(row["slide_no"], term) for row in deck for term in terms
            if re.search(r"\b" + re.escape(term) + r"(e?s)?\b", " ".join((row["title"], row["slide_text"], row["speaker_notes"])), re.IGNORECASE)]
    sd("SD-34", f"slides naming any of the {len(terms)} terms (the 21 incident equipment values, guard, goggles, extractor, interlock, FORGE, revision, station): {len({slide for slide, _ in hits})}/{len(deck)} {hits}")
    safety = [row for row in deck if row["section"] == "Safety"]
    sd("SD-34", f"  Safety section: {pct(len(safety), len(deck))}; title-only among them {sum(1 for row in safety if row['slide_text'].strip().rstrip('.') == row['title'].strip().rstrip('.'))}")


def sd_hollow(index: list[dict[str, str]], texts: list[dict[str, str]]) -> None:
    print("\n## SD figures: The Hollow")
    total = len(index)
    blank_owner = sum(1 for row in index if row["owner"] == "")
    deactivated = sum(1 for row in index if row["owner"] == "(deactivated user)")
    no_owner = sum(1 for row in index if row["owner"] in NO_OWNER)
    sd("SD-35", f"no owner (blank or '(deactivated user)'): {pct(no_owner, total)}; blank only {blank_owner}; deactivated only {deactivated}")
    for ref in ("2025-10-01", "2025-12-13", "2025-12-28"):
        reference = day(ref)
        cutoff = reference.replace(year=reference.year - 3)
        old = sum(1 for row in index if day(row["last_edited"]) < cutoff)
        sd("SD-36", f"last_edited more than three years before {ref}: {pct(old, total)}")
    sd("SD-36", f"  latest last_edited in the index: {max(row['last_edited'] for row in index)}")
    views = sorted(((int(row["views_last_season"]), row["page_id"]) for row in index), key=lambda item: (-item[0], item[1]))
    all_views = sum(view for view, _ in views)
    sd("SD-37", f"views on the 10 most viewed pages: {pct(sum(view for view, _ in views[:10]), all_views)}; on the 100 most viewed: {pct(sum(view for view, _ in views[:100]), all_views)}; pages with 0 views: {pct(sum(1 for view, _ in views if view == 0), total)}")
    top = views[0]
    top_row = next(row for row in index if row["page_id"] == top[1])
    sd("SD-37", f"  most viewed: {top[1]} {top[0]} views, space {top_row['space']}, owner {top_row['owner'] or '(blank)'}, title {top_row['title']!r}")

    by_id = {row["page_id"]: row for row in index}
    texted = [row for row in texts if row["page_id"] in by_id]
    texted_views = sum(int(by_id[row["page_id"]]["views_last_season"]) for row in texted)
    top20 = {page for _, page in views[:20]}
    sd("SD-38", f"text rows whose page_id is in the index: {len(texted)}/{len(texts)}; not in the index: {sorted(row['page_id'] for row in texts if row['page_id'] not in by_id)}")
    sd("SD-38", f"  20 most viewed pages with a text: {sum(1 for row in texts if row['page_id'] in top20)}/20; views on texted pages {pct(texted_views, all_views)}; texted pages with 0 views {sum(1 for row in texted if by_id[row['page_id']]['views_last_season'] == '0')}")

    classes = collections.Counter(text_class(row["text"]) for row in texts)
    distinct = collections.Counter(text_class(text) for text in {row["text"] for row in texts})
    sd("SD-39", "text rows by class (judgment): " + "; ".join(f"{name} {count} rows / {distinct[name]} texts" for name, count in ordered(classes)))
    instruction_texts = sorted(text for text in {row["text"] for row in texts} if text_class(text) == "instruction")
    subjects = collections.defaultdict(set)
    for row in texts:
        if text_class(row["text"]) == "instruction":
            subjects[topic(row["title"])].add(row["text"])
    competing = {name: members for name, members in subjects.items() if len(members) > 1}
    in_set = set().union(*competing.values()) if competing else set()
    sd("SD-39", f"  instruction texts with another instruction text on the same subject (topic of the title): {len(in_set)} of {len(instruction_texts)}; subjects: " + "; ".join(f"{name!r} {len(members)}" for name, members in sorted(competing.items())))
    sd("SD-39", f"  instruction texts alone on their subject: " + "; ".join(f"{text!r} ({', '.join(sorted(name for name, members in subjects.items() if text in members))})" for text in instruction_texts if text not in in_set))

    topics = collections.Counter(topic(row["title"]) for row in index)
    howto = {name: count for name, count in topics.items() if name not in NOT_HOWTO_TOPICS}
    n_spaces = len({row["space"] for row in index})
    spaces = collections.defaultdict(set)
    variants = collections.defaultdict(set)
    for row in index:
        spaces[topic(row["title"])].add(row["space"])
        variants[topic(row["title"])].add(row["title"])
    no_families = len({topic(row["title"], families=False) for row in index})
    sd("SD-40", f"distinct raw titles {len({row['title'] for row in index})}; topics after TITLE_PREFIXES, TITLE_VERBS, TITLE_SUFFIXES, the article rule and TITLE_FAMILIES {len(topics)}; without TITLE_FAMILIES {no_families}")
    sd("SD-40", "  the topics that are not how-to topics: " + "; ".join(f"{name!r} {topics[name]} pages, {len(variants[name])} raw titles" for name in sorted(NOT_HOWTO_TOPICS)))
    sd("SD-40", f"  how-to topics {len(howto)} with {sum(howto.values())} pages, {min(howto.values())} to {max(howto.values())} pages each; smallest {min(howto, key=lambda n: (howto[n], n))!r}, largest {max(howto, key=lambda n: (howto[n], n))!r}")
    sd("SD-40", f"  raw title variants per how-to topic: {min(len(variants[name]) for name in howto)} to {max(len(variants[name]) for name in howto)}; how-to topics present in all {n_spaces} spaces: {sum(1 for name in howto if len(spaces[name]) == n_spaces)} of {len(howto)}")

    setup = [row for row in index if row["title"].startswith("Station setup: ")]
    stations = collections.Counter(row["title"][len("Station setup: "):] for row in setup)
    setup_ids = {row["page_id"] for row in setup}
    setup_texts = [row for row in texts if row["page_id"] in setup_ids]
    sd("SD-41", f"station-setup pages: {pct(len(setup), total)} for {len(stations)} stations ({min(stations.values())} to {max(stations.values())} copies each); spaces, all stations together {len({row['space'] for row in setup})}")
    sd("SD-41", "  spaces per station: " + "; ".join(f"{name} {len({row['space'] for row in setup if row['title'] == 'Station setup: ' + name})}" for name in sorted(stations)))
    sd("SD-41", f"  with a text: {len(setup_texts)}; their classes: {ordered(collections.Counter(text_class(row['text']) for row in setup_texts))}")

    forge = [row for row in texts if row["title"].startswith("How to log a reject in FORGE")]
    sd("SD-42", f"text rows titled 'How to log a reject in FORGE...': {len(forge)}; distinct texts {len({row['text'] for row in forge})}; in the index {sum(1 for row in forge if row['page_id'] in by_id)}")
    for row in sorted(forge, key=lambda item: item["page_id"]):
        sd("SD-42", f"  {row['page_id']} {row['title']!r} in index: {row['page_id'] in by_id}: {row['text']!r}")


# The three what_was_missing phrases that SD-43 to SD-48 count (raw strings; picking these three is a
# judgment: they are the survey phrases closest to the three bench questions of HAL-03 and HAL-19).
BENCH_PHRASES = ["which board revision is which", "how to log rejects in FORGE", "where things are kept (battery trays!)"]
TRAYS_AND_REJECTS = BENCH_PHRASES[1:]
QUIET_PHRASES = ["who to ask when the veteran is busy", "I felt I was in the way the first week"]
# Hollow topics (topic() of the title) that SD-49 and SD-50 count.
BENCH_TOPICS = ["battery trays", "board revisions", "reject in forge"]


def survey_cut(row: dict[str, str]) -> str:
    """Hall departments (Workshops, Workshop, WS: DEPARTMENT_CERTAIN + DEPARTMENT_LIKELY), Production
    (placed in Workshops only by DEPARTMENT_GUESS) or outside (every other department)."""
    if department(row["department"], "likely") == "Workshops":
        return "hall departments"
    if department(row["department"], "all") == "Workshops":
        return "Production"
    return "outside"


def sd_bench_phrases(ex: list[dict[str, str]]) -> None:
    print("\n## SD figures: the three bench phrases in the exit survey")
    total = len(ex)
    missing = collections.Counter(row["what_was_missing"].strip() for row in ex)
    substantive = sum(count for phrase, count in missing.items() if phrase not in SURVEY_NON_ANSWERS)
    count = lambda rows, phrases=BENCH_PHRASES: sum(1 for row in rows if row["what_was_missing"].strip() in phrases)
    per_phrase = lambda rows: "; ".join(f"{phrase!r} {count(rows, [phrase])}" for phrase in BENCH_PHRASES)
    sd("SD-43", f"all respondents: {per_phrase(ex)}; together {pct(count(ex), total)}; of substantive answers (as SD-19) {pct(count(ex), substantive)}")
    nonblank = {phrase: n for phrase, n in missing.items() if phrase != ""}
    least = min(nonblank, key=lambda phrase: (nonblank[phrase], phrase))
    sd("SD-43", f"  distinct non-blank strings {len(nonblank)} (substantive phrases {sum(1 for phrase in nonblank if phrase not in SURVEY_NON_ANSWERS)}); least frequent {least!r} {nonblank[least]}")

    hall_rows = [row for row in ex if survey_cut(row) == "hall departments"]
    with_prod = [row for row in ex if survey_cut(row) in ("hall departments", "Production")]
    outside = [row for row in ex if survey_cut(row) == "outside"]
    raw_ws = [row for row in ex if row["department"] == "Workshops"]
    sd("SD-44", f"department raw values in the hall departments: {ordered(collections.Counter(row['department'] for row in hall_rows))}; Production {len(with_prod) - len(hall_rows)}")
    for label, rows in (("hall departments", hall_rows), ("hall departments with Production (guess)", with_prod),
                        ("outside the hall departments and Production", outside), ("raw 'Workshops' only", raw_ws)):
        sd("SD-44", f"  all seasons, {label}: {pct(count(rows), len(rows))}; {per_phrase(rows)}")
    sd("SD-44", "  share of each phrase from outside the hall departments and Production: " + "; ".join(
        f"{phrase!r} {count(outside, [phrase])}/{count(ex, [phrase])}" for phrase in BENCH_PHRASES))

    firsts = lambda rows: [row for row in rows if first(row)]
    rets = lambda rows: [row for row in rows if returner(row)]
    for label, rows in (("hall departments", hall_rows), ("outside the hall departments and Production", outside)):
        group = firsts(rows)
        sd("SD-45", f"first season, {label}: {per_phrase(group)} of {len(group)}; all three {pct(count(group), len(group))}; trays + rejects {pct(count(group, TRAYS_AND_REJECTS), len(group))}")
    trays = BENCH_PHRASES[2]
    sd("SD-45", f"  first season, hall departments, trays by raw department: {ordered(collections.Counter(row['department'] for row in firsts(hall_rows) if row['what_was_missing'].strip() == trays))}")

    for label, rows in (("hall departments with Production (guess)", with_prod), ("all departments", ex), ("raw 'Workshops' only", raw_ws)):
        group = firsts(rows)
        sd("SD-46", f"first season, {label}: all three {pct(count(group), len(group))}; trays + rejects {pct(count(group, TRAYS_AND_REJECTS), len(group))}; trays {count(group, [trays])}")

    sd("SD-47", f"seasons_worked blank, in neither group: {sum(1 for row in ex if blank(row['seasons_worked']))}")
    for label, rows in (("all departments", ex), ("hall departments", hall_rows)):
        group = rets(rows)
        sd("SD-47", f"  returners, {label}: all three {pct(count(group), len(group))}; trays + rejects {pct(count(group, TRAYS_AND_REJECTS), len(group))}")
    for label, group in (("first season", firsts(ex)), ("returners", rets(ex))):
        base = [row for row in group if row["what_was_missing"].strip() not in SURVEY_NON_ANSWERS
                and row["what_was_missing"].strip() not in RETURNER_PHRASES]
        sd("SD-47", f"  {label}, all departments, of substantive answers other than RETURNER_PHRASES: all three {pct(count(base), len(base))}")

    group = firsts(hall_rows)
    sd("SD-48", f"first season, hall departments: " + " + ".join(repr(phrase) for phrase in QUIET_PHRASES) + f" {pct(count(group, QUIET_PHRASES), len(group))} (" + "; ".join(f"{count(group, [phrase])}" for phrase in QUIET_PHRASES) + ")")
    for phrase in ("the Hollow pages were out of date", "can't look anything up on the floor (no phones, no screens)"):
        sd("SD-48", f"  all respondents, {phrase!r}: {pct(missing[phrase], total)}; first season, hall departments {pct(count(group, [phrase]), len(group))}")


def sd_hollow_bench(index: list[dict[str, str]], texts: list[dict[str, str]]) -> None:
    print("\n## SD figures: The Hollow pages on the three bench questions")
    by_id = {row["page_id"]: row for row in index}
    pages = {name: [row for row in index if topic(row["title"]) == name] for name in BENCH_TOPICS}
    for name in BENCH_TOPICS:
        rows = pages[name]
        sd("SD-49", f"topic {name!r}: {len(rows)} pages; no owner (NO_OWNER) {pct(sum(1 for row in rows if row['owner'] in NO_OWNER), len(rows))} (blank {sum(1 for row in rows if row['owner'] == '')}, deactivated {sum(1 for row in rows if row['owner'] == '(deactivated user)')})")
    sd("SD-49", f"  the three topics together: {sum(len(rows) for rows in pages.values())} pages")
    for name in BENCH_TOPICS:
        rows = sorted((row for row in texts if topic(row["title"]) == name and text_class(row["text"]) == "instruction"), key=lambda row: row["page_id"])
        owned = [row["page_id"] for row in rows if row["page_id"] in by_id and by_id[row["page_id"]]["owner"] not in NO_OWNER]
        unowned = [row["page_id"] for row in rows if row["page_id"] in by_id and by_id[row["page_id"]]["owner"] in NO_OWNER]
        unindexed = [row["page_id"] for row in rows if row["page_id"] not in by_id]
        sd("SD-50", f"instruction text rows (TEXT_CLASS), topic {name!r}: {len(rows)}; owner on record {len(owned)} {owned}; no owner {len(unowned)} {unowned}; not in the index {len(unindexed)} {unindexed}")


def sd_electronics(hr: list[dict[str, str]], inc: list[dict[str, str]]) -> None:
    print("\n## SD figures: Electronics")
    for tier in ("all", "likely", "certain", "raw"):
        rows = [row for row in hr if hall(row["hall_or_team"], tier) in SIX_HALLS]
        sd("SD-51", f"ElfHR rows in the six halls, hall_or_team at tier {tier}: Electronics {pct(sum(1 for row in rows if hall(row['hall_or_team'], tier) == 'Electronics'), len(rows))}")
    sd("SD-51", f"  raw strings placed in Electronics: {ordered(collections.Counter(row['hall_or_team'] for row in hr if hall(row['hall_or_team']) == 'Electronics'))}")
    for tier in ("all", "raw"):
        rows = [row for row in inc if hall(row["hall"], tier) == "Electronics"]
        sd("SD-52", f"incidents in Electronics, hall at tier {tier}: soldering station {pct(sum(1 for row in rows if row['equipment'] == 'soldering station'), len(rows))}; by equipment {ordered(collections.Counter(row['equipment'] for row in rows))}")
    sd("SD-52", f"  soldering station rows in the whole log by hall (all aliases): {ordered(collections.Counter(hall(row['hall']) for row in inc if row['equipment'] == 'soldering station'))}")


# ---------------------------------------------------------------------------------------
# SD-53 to SD-72 (added 13 December 2026). Tables used only by these figures; each is a judgment
# like the tables near the top. Rule for every group of elves or incidents below: no cell under 10
# is printed for one hall; where the natural grain has one, cells are merged and the line says so.
# ---------------------------------------------------------------------------------------

LATE_START_PHRASE = "I started late and only got one day"
VETERAN_TIME_PHRASE = "more time with the veteran"
# Incident causes (description before the first ". ") grouped as a burn from the iron tip (judgment).
IRON_TIP_BURN_CAUSES = ["Touched hot tip while changing board", "Burn to fingers from iron tip"]
# Hollow topics (topic() of the title) for work outside the six halls (judgment). Four name a system whose
# company section 5 owner is not Workshops: Wishlist app (Letters Office), GIFTBOOK (Merchandising), Compass
# (Sleigh Operations), StockKeeper (Inventory). "hub transfer" names no section 5 system; it is placed here
# because the 7 regional hubs keep stock outside StockKeeper. Left out: "lista login", "elfhr passwords",
# "ticket", "the hollow search". A system owner is not the elves who use it.
SYSTEM_TOPICS = ["wishlist app import", "giftbook items", "hub transfer", "compass manifests", "stockkeeper counts"]
RETIRE_TEXT = "before the veterans retire"  # substring of one meeting-note text (TEXT_CLASS)
SOLDER_SLIDE_TERMS = re.compile(r"\b(solder\w*|iron|irons|extractors?|fumes?)\b", re.IGNORECASE)  # whole words
SMALL = 10  # smallest cell printed for one hall


def arrival(row: dict[str, str]) -> str:
    """Five non-overlapping arrival types for an ElfHR row (all HALL_* aliases for the previous hall)."""
    if row["course_attended"] != "3-day":
        return "one-day course"
    if first(row):
        return "first season, 3-day"
    if blank(row["previous_hall_or_team"]):
        return "returner, 3-day, previous hall blank"
    if hall(row["previous_hall_or_team"]) == hall(row["hall_or_team"]):
        return "returner, 3-day, back in the same hall"
    return "returner, 3-day, from another hall or team"


ARRIVAL_TYPES = ["first season, 3-day", "returner, 3-day, back in the same hall", "returner, 3-day, from another hall or team",
                 "returner, 3-day, previous hall blank", "one-day course"]


def sd_hub(data: dict[str, list[dict[str, str]]]) -> None:
    print("\n## SD figures: SD-53 to SD-73")
    hr, ex, inc = data["elfhr_seasonal_extract.csv"], data["exit_survey.csv"], data["workplace_incident_log.csv"]
    index, texts, deck = data["hollow_page_index.csv"], data["hollow_page_texts.csv"], data["onboarding_course_slides.csv"]
    phrase = lambda row: row["what_was_missing"].strip()
    count = lambda rows, phrases: sum(1 for row in rows if phrase(row) in phrases)
    s_first = [row for row in ex if first(row)]
    s_ret = [row for row in ex if returner(row)]
    s_blank = [row for row in ex if blank(row["seasons_worked"])]
    substantive = sum(1 for row in ex if phrase(row) not in SURVEY_NON_ANSWERS)

    # Exit survey
    n = count(ex, [LATE_START_PHRASE])
    sd("SD-53", f"what_was_missing {LATE_START_PHRASE!r}: {pct(n, len(ex))} of all respondents; {pct(n, substantive)} of substantive (as SD-19); first season {pct(count(s_first, [LATE_START_PHRASE]), len(s_first))}, returners {pct(count(s_ret, [LATE_START_PHRASE]), len(s_ret))}, seasons blank {count(s_blank, [LATE_START_PHRASE])}")
    vet = [row for row in ex if phrase(row) == VETERAN_TIME_PHRASE]
    sd("SD-54", f"what_was_missing {VETERAN_TIME_PHRASE!r}: {pct(len(vet), len(ex))}; first season {pct(count(s_first, [VETERAN_TIME_PHRASE]), len(s_first))}; returners {pct(count(s_ret, [VETERAN_TIME_PHRASE]), len(s_ret))}; seasons blank {count(s_blank, [VETERAN_TIME_PHRASE])}")
    scores = [int(row["prepared_score"]) for row in vet if row["prepared_score"].strip().isdigit()]
    all_scores = [int(row["prepared_score"]) for row in ex if row["prepared_score"].strip().isdigit()]
    sd("SD-54", f"  prepared_score of those rows: {sorted(collections.Counter(scores).items())}; mean {sum(scores) / len(scores):.2f} over {len(scores)} rows with a score, against {sum(all_scores) / len(all_scores):.2f} over all {len(all_scores)} rows with a score")
    same3, placed = RETURNER_PHRASES[0], RETURNER_PHRASES[1:]
    sd("SD-55", f"{same3!r}: returners {pct(count(s_ret, [same3]), len(s_ret))}; first season {pct(count(s_first, [same3]), len(s_first))}")
    sd("SD-55", f"  {placed[0]!r} + {placed[1]!r}: returners {pct(count(s_ret, placed), len(s_ret))} ({count(s_ret, placed[:1])} + {count(s_ret, placed[1:])}); first season {pct(count(s_first, placed), len(s_first))}")
    sd("SD-55", f"  {placed[1]!r}, all returners: {pct(count(s_ret, placed[1:]), len(s_ret))}")
    # Production is kept inside the hall departments here: printing the certain + likely cut as well would
    # give the Production cell (under 10) by subtraction.
    for label, cuts in (("hall departments with Production (all DEPARTMENT_* tiers)", ("hall departments", "Production")),
                        ("outside the hall departments and Production", ("outside",))):
        group = [row for row in s_ret if survey_cut(row) in cuts]
        sd("SD-55", f"  {placed[1]!r}, returners, {label}: {pct(count(group, placed[1:]), len(group))}")
    sd("SD-56", f"IN_HALL_PHRASES (SD-20's seven): first season {pct(count(s_first, IN_HALL_PHRASES), len(s_first))}; returners {pct(count(s_ret, IN_HALL_PHRASES), len(s_ret))}; seasons blank {count(s_blank, IN_HALL_PHRASES)}")
    sd("SD-56", f"  returners giving one of RETURNER_PHRASES (one phrase per row): {pct(count(s_ret, RETURNER_PHRASES), len(s_ret))}")
    good = lambda rows: sum(1 for row in rows if row["prepared_score"] in ("4", "5"))
    merged = lambda row: "Family Relations + Other departments" if unit(row) in ("Family Relations", "Other departments") else unit(row)
    parts = []
    for name in ("Halls", "Depot+hubs", "Letters Office", "Family Relations + Other departments"):
        group = [row for row in s_first if merged(row) == name]
        parts.append(f"{name} {pct(good(group), len(group))}")
    sd("SD-57", "first season, prepared_score 4 or 5, by unit (all DEPARTMENT_* tiers; Other departments merged with Family Relations): " + "; ".join(parts) + f"; together {good(s_first)}/{len(s_first)}")
    smallest = min(good([row for row in s_first if merged(row) == name]) for name in ("Halls", "Depot+hubs", "Letters Office", "Family Relations + Other departments"))
    sd("SD-57", f"  smallest numerator printed: {smallest}")

    # ElfHR
    rets = [row for row in hr if returner(row)]
    sd("SD-58", f"returners (seasons_worked > 1) by course_attended: {ordered(collections.Counter(row['course_attended'] for row in rets))}; 3-day {pct(sum(1 for row in rets if row['course_attended'] == '3-day'), len(rets))}")
    late = [row for row in hr if row["course_attended"] == "1-day (late start)"]
    weeks = sorted({row["contract_start"] for row in late})
    halls_late = [row for row in late if place(row) in SIX_HALLS]
    sd("SD-59", "late starters in the six halls together, by contract_start: " + "; ".join(f"{week} {sum(1 for row in halls_late if row['contract_start'] == week)}" for week in weeks))
    band = lambda row: "13 or 20 Oct" if row["contract_start"] < "2025-10-27" else "27 Oct or 3 Nov"
    group_of = {"Books & Games": "Books & Games + Repair & Refurbish", "Repair & Refurbish": "Books & Games + Repair & Refurbish",
                "Family Relations": "Family Relations + Other departments", "Other departments": "Family Relations + Other departments"}
    cells = collections.Counter((group_of.get(place(row), place(row)), band(row)) for row in late)
    names = sorted({name for name, _ in cells})
    sd("SD-59", "  late starters by place (halls all aliases, other units by department; two pairs merged) and start band: " + "; ".join(f"{name} {cells[(name, '13 or 20 Oct')]} / {cells[(name, '27 Oct or 3 Nov')]}" for name in names))
    sd("SD-59", f"  late starters in the six halls: {len(halls_late)}; smallest cell printed: {min(cells.values())}; per hall and single start week some cells are under {SMALL}: {min(collections.Counter((place(row), row['contract_start']) for row in halls_late).values()) < SMALL}, so that grain is not printed")
    arrivals = {name: collections.Counter(arrival(row) for row in hr if hall(row["hall_or_team"]) == name) for name in SIX_HALLS}
    for name in SIX_HALLS:
        sd("SD-60", f"{name}: {sum(arrivals[name].values())} = " + " + ".join(f"{arrivals[name][kind]} {kind}" for kind in ARRIVAL_TYPES))
    sd("SD-60", f"  smallest cell: {min(min(arrivals[name][kind] for kind in ARRIVAL_TYPES) for name in SIX_HALLS)}")
    h_first = [row for row in hr if first(row)]
    parts, largest = [], 0
    for name in SIX_HALLS:
        group = [row for row in h_first if hall(row["hall_or_team"]) == name]
        langs = collections.Counter(language(row["preferred_language"]) for row in group)
        other = {key: value for key, value in langs.items() if key not in ("English", "German")}
        largest = max(largest, max(other.values()))
        parts.append(f"{name} {pct(sum(other.values()), len(group))}, {len(other)} languages")
    sd("SD-61", "first season, preferred_language neither English nor German, hall at tier all, UK = Ukrainian: " + "; ".join(parts) + f"; any single other language with {SMALL} or more rows in one hall: {largest >= SMALL}")
    # The sensitivities are printed for the six halls together: per hall they would give the UK cell, or the
    # language mix of the guess-alias rows, by subtraction.
    in_halls = lambda tier: [row for row in h_first if hall(row["hall_or_team"], tier) in SIX_HALLS]
    for uk in ("Ukrainian", "English"):
        rows = in_halls("all")
        sd("SD-61", f"  six halls together, UK = {uk}: {pct(sum(1 for row in rows if language(row['preferred_language'], uk) not in ('English', 'German')), len(rows))}")
    moved = [name for name in SIX_HALLS if sum(1 for row in h_first if hall(row["hall_or_team"], "likely") == name) != sum(1 for row in h_first if hall(row["hall_or_team"]) == name)]
    sd("SD-61", f"  halls whose first-season rows depend partly on a guess alias: {moved}")
    ended = [row for row in hr if ended_early(row)]
    week_of = lambda row: (day(row["contract_end"]) - day(row["contract_start"])).days // 7
    sd("SD-62", f"contract_end before 2025-12-23: {len(ended)} rows; whole weeks from own contract_start 0 to 2 {pct(sum(1 for row in ended if week_of(row) <= 2), len(ended))}; week 3 {sum(1 for row in ended if week_of(row) == 3)}; weeks 4 to {max(map(week_of, ended))} {sum(1 for row in ended if week_of(row) >= 4)}")
    later = [row for row in ended if week_of(row) >= 4]
    early2 = [row for row in ended if week_of(row) <= 2]
    sd("SD-62", f"  weeks 0 to 2: first season {sum(map(first, early2))}, returners {sum(map(returner, early2))}; weeks 4 and later: all returners {all(map(returner, later))}")

    # Incident log
    halls_inc = collections.Counter(hall(row["hall"]) for row in inc)
    cells = collections.Counter((hall(row["hall"]), row["equipment"]) for row in inc)
    shown = {}
    for name in SIX_HALLS:
        big = sorted(((equip, n) for (h, equip), n in cells.items() if h == name and n >= SMALL), key=lambda item: (-item[1], item[0]))
        while big and 0 < halls_inc[name] - sum(n for _, n in big) < SMALL:
            big.pop()  # drop the smallest shown cell until the rest of the hall is 0 or at least SMALL
        shown[name] = big
    sd("SD-63", "incidents by hall (all aliases) and equipment, cells of 10 or more whose hall remainder is also 10 or more: " + "; ".join(
        f"{name}: " + (", ".join(f"{equip} {n}" for equip, n in shown[name]) + ", " if shown[name] else "") + f"other equipment {halls_inc[name] - sum(n for _, n in shown[name])}" for name in SIX_HALLS))
    dropped = sorted((name, equip, n) for (name, equip), n in cells.items() if n >= SMALL and (equip, n) not in shown.get(name, []))
    sd("SD-63", f"  cells of 10 or more folded into their hall's remainder so that no remainder is under 10: {[(name, equip) for name, equip, _ in dropped]}")
    sd("SD-63", f"  shown equipment cells together {pct(sum(n for name in SIX_HALLS for _, n in shown[name]), len(inc))}")
    pair = lambda name: "Books & Games + Repair & Refurbish" if name in ("Books & Games", "Repair & Refurbish") else name
    order = ["Woodcraft", "Electronics", "Assembly & Wrapping", "Textiles", "Books & Games + Repair & Refurbish"]
    weekband = collections.Counter((pair(hall(row["hall"])), season_week(row["date"]) <= 3) for row in inc)
    sd("SD-64", "incidents by hall (all aliases; Books & Games and Repair & Refurbish merged) and calendar week of the season (as SD-26), weeks 0-3 / 4-11: " + "; ".join(f"{name} {weekband[(name, True)]}/{weekband[(name, False)]}" for name in order) + f"; smallest cell {min(weekband.values())}; latest week {max(season_week(row['date']) for row in inc)}")
    severe = lambda row: row["severity"] in ("lost time", "serious")
    sev = {name: sum(1 for row in inc if hall(row["hall"]) == name and severe(row)) for name in SIX_HALLS}
    big = [name for name in SIX_HALLS if sev[name] >= SMALL]
    sd("SD-65", f"incidents with severity 'lost time' or 'serious': {pct(sum(map(severe, inc)), len(inc))}; by hall (all aliases), halls with {SMALL} or more: " + "; ".join(f"{name} {sev[name]}/{halls_inc[name]}" for name in big) + f"; halls under {SMALL} (count not printed): {[name for name in SIX_HALLS if name not in big]}")
    cause = lambda row: row["description"].split(". ", 1)[0]
    solder = [row for row in inc if row["equipment"] == "soldering station"]
    tip = sum(1 for row in solder if cause(row) in IRON_TIP_BURN_CAUSES)
    skipped = sum(1 for row in solder if cause(row) in SKIPPED_CONTROL_CAUSES)
    sd("SD-66", f"soldering-station incidents {len(solder)}: burn from the iron tip (IRON_TIP_BURN_CAUSES) {pct(tip, len(solder))}; skipped control (SKIPPED_CONTROL_CAUSES) {pct(skipped, len(solder))}; other causes {len(solder) - tip - skipped}")

    # Slides and The Hollow
    hits = [row["slide_no"] for row in deck if SOLDER_SLIDE_TERMS.search(" ".join((row["title"], row["slide_text"], row["speaker_notes"])))]
    sd("SD-67", f"slides whose title, slide_text or speaker_notes contain the whole word solder*, iron, irons, extractor(s) or fume(s): {len(hits)}/{len(deck)} {hits}")
    by_id = {row["page_id"]: row for row in index}
    for label, rows in (("topic 'soldering station'", [row for row in index if topic(row["title"]) == "soldering station"]),
                        ("title 'Station setup: Solder bench 1-12'", [row for row in index if row["title"] == "Station setup: Solder bench 1-12"])):
        ids = {row["page_id"] for row in rows}
        with_text = sorted((row["page_id"], text_class(row["text"])) for row in texts if row["page_id"] in ids)
        sd("SD-68", f"{label}: {len(rows)} pages; no owner (NO_OWNER) {pct(sum(1 for row in rows if row['owner'] in NO_OWNER), len(rows))}; views_last_season {sum(int(row['views_last_season']) for row in rows)}; text rows {len(with_text)} by class {ordered(collections.Counter(kind for _, kind in with_text))}; instruction rows {[page for page, kind in with_text if kind == 'instruction']}")
    sd("SD-68", f"  index titles containing 'soldering' (any case): {sum(1 for row in index if 'soldering' in row['title'].lower())}; all of them in topic 'soldering station': {all(topic(row['title']) == 'soldering station' for row in index if 'soldering' in row['title'].lower())}")
    retire = sorted((row for row in texts if RETIRE_TEXT in row["text"]), key=lambda row: row["page_id"])
    sd("SD-69", f"text rows containing {RETIRE_TEXT!r}: {len(retire)}/{len(texts)}; distinct texts {len({row['text'] for row in retire})}; class {sorted({text_class(row['text']) for row in retire})}; rows " + "; ".join(f"{row['page_id']} {row['title']!r} last_edited {by_id[row['page_id']]['last_edited'] if row['page_id'] in by_id else '(not in index)'}" for row in retire))
    topics = collections.Counter(topic(row["title"]) for row in index)
    howto = sorted(name for name in topics if name not in NOT_HOWTO_TOPICS)
    stations = sorted({row["title"][len("Station setup: "):] for row in index if row["title"].startswith("Station setup: ")})
    subject = lambda title: ("station: " + title[len("Station setup: "):]) if title.startswith("Station setup: ") else topic(title)
    covered = sorted({subject(row["title"]) for row in texts if text_class(row["text"]) == "instruction"})
    universe = set(howto) | {"station: " + name for name in stations}
    sd("SD-70", f"subjects with at least one instruction text row: {len([name for name in covered if name in universe])} of {len(universe)} ({len(howto)} how-to topics + {len(stations)} station-setup titles); subjects {covered}; outside the {len(universe)}: {[name for name in covered if name not in universe] or 'none'}; stations among them {sum(1 for name in covered if name.startswith('station: '))}")
    sys_rows = [row for row in index if topic(row["title"]) in SYSTEM_TOPICS]
    n_spaces = len({row["space"] for row in index})
    all_views = sum(int(row["views_last_season"]) for row in index)
    sd("SD-71", "SYSTEM_TOPICS pages: " + "; ".join(f"{name!r} {topics[name]}" for name in SYSTEM_TOPICS) + f"; together {pct(len(sys_rows), len(index))}; no owner (NO_OWNER) {pct(sum(1 for row in sys_rows if row['owner'] in NO_OWNER), len(sys_rows))}; views {pct(sum(int(row['views_last_season']) for row in sys_rows), all_views)}; topics in all {n_spaces} spaces {sum(1 for name in SYSTEM_TOPICS if len({row['space'] for row in sys_rows if topic(row['title']) == name}) == n_spaces)} of {len(SYSTEM_TOPICS)}")
    sys_texts = [row for row in texts if topic(row["title"]) in SYSTEM_TOPICS]
    sd("SD-71", f"  text rows in these topics {len(sys_texts)}, by class (TEXT_CLASS): {ordered(collections.Counter(text_class(row['text']) for row in sys_texts))}")
    shares = []
    for name in sorted(topics):
        rows = [row for row in index if topic(row["title"]) == name]
        shares.append((name, sum(1 for row in rows if row["owner"] in NO_OWNER), len(rows)))
    low = min(shares, key=lambda item: (item[1] / item[2], item[0]))
    high = max(shares, key=lambda item: (item[1] / item[2], item[0]))
    sd("SD-72", f"no owner (NO_OWNER) per topic, all {len(shares)} topics (SD-40): lowest {low[0]!r} {pct(low[1], low[2])}; highest {high[0]!r} {pct(high[1], high[2])}; together {sum(item[1] for item in shares)}/{sum(item[2] for item in shares)}")
    sd("SD-72", "  " + "; ".join(f"{name!r} {no}/{pages}" for name, no, pages in shares))
    qualifier = re.compile(r"\b(but|unless|except|only if|only when)\b", re.IGNORECASE)
    q_rows = [row for row in texts if qualifier.search(row["text"])]
    sd("SD-73", f"text rows holding a qualifier word (but, unless, except, only if, only when; whole words, any case): {len(q_rows)}/{len(texts)}; distinct texts {len({row['text'] for row in q_rows})}/{len({row['text'] for row in texts})}")


def calc_power(ex: list[dict[str, str]]) -> None:
    """Not an SD figure and not published: a power calculation on counts from SD-45.

    Two seasons of n respondents each, n = the first-season hall-department count (480). Season 1
    share p1 = the SD-45 share; season 2 share p2 = p1 * (1 - fall). Normal approximation with an
    unpooled standard error, two-sided alpha 0.05:
        se = sqrt(p1 * (1 - p1) / n + p2 * (1 - p2) / n)
        power = Phi(|p1 - p2| / se - z) + Phi(-|p1 - p2| / se - z),  z = Phi^-1(1 - alpha / 2)
    """
    normal = NormalDist()
    z = normal.inv_cdf(1 - 0.05 / 2)
    group = [row for row in ex if first(row) and survey_cut(row) == "hall departments"]
    n = len(group)
    count = lambda phrases: sum(1 for row in group if row["what_was_missing"].strip() in phrases)
    parts = []
    for label, phrases, fall in (("trays + rejects, halved", TRAYS_AND_REJECTS, 1 / 2),
                                 ("all three, one third lower", BENCH_PHRASES, 1 / 3),
                                 ("trays alone, halved", BENCH_PHRASES[2:], 1 / 2)):
        p1 = count(phrases) / n
        p2 = p1 * (1 - fall)
        se = (p1 * (1 - p1) / n + p2 * (1 - p2) / n) ** 0.5
        power = normal.cdf(abs(p1 - p2) / se - z) + normal.cdf(-abs(p1 - p2) / se - z)
        parts.append(f"{label} {count(phrases)}/{n} = {100 * p1:.1f}% to {100 * p2:.1f}%: power {power:.2f}")
    print(f"CALC-power n = {n} in each season, two-sided alpha 0.05, normal approximation, unpooled SE, true fall equal to the target (not an SD figure): " + "; ".join(parts))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "sample_data"
    data = {name: load(folder, name) for name in FILES}
    print(f"# Profile of {folder.name}/ (synthetic samples; see the module docstring)")
    for name in FILES:
        profile(name, data[name])
    workforce(data["elfhr_seasonal_extract.csv"])
    survey_raw(data["exit_survey.csv"])
    incidents_raw(data["workplace_incident_log.csv"])
    hollow_raw(data["hollow_page_index.csv"], data["hollow_page_texts.csv"])
    slides_raw(data["onboarding_course_slides.csv"])
    sd_workforce(data["elfhr_seasonal_extract.csv"], data)
    sd_survey(data["exit_survey.csv"], data["elfhr_seasonal_extract.csv"])
    sd_incidents(data["workplace_incident_log.csv"], data["elfhr_seasonal_extract.csv"])
    sd_slides(data["onboarding_course_slides.csv"], data["workplace_incident_log.csv"])
    sd_hollow(data["hollow_page_index.csv"], data["hollow_page_texts.csv"])
    sd_bench_phrases(data["exit_survey.csv"])
    sd_hollow_bench(data["hollow_page_index.csv"], data["hollow_page_texts.csv"])
    sd_electronics(data["elfhr_seasonal_extract.csv"], data["workplace_incident_log.csv"])
    sd_hub(data)
    calc_power(data["exit_survey.csv"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
