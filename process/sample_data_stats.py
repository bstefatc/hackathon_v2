#!/usr/bin/env python3
"""Recompute figures from the organisers' synthetic CSVs in sample_data/.

stdlib only, Python 3.9 compatible.  Usage: python3 process/sample_data_stats.py [sample_data_dir]
Every figure prints numerator / denominator and the definition used.
Per-hall counts below 5 are printed as "<5".
"""
import csv
import os
import re
import sys
from collections import Counter
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "sample_data")


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def d(s):
    y, m, dd = s.split("-")
    return date(int(y), int(m), int(dd))


def pct(n, den):
    return "%d/%d = %.1f%%" % (n, den, 100.0 * n / den) if den else "%d/0 = n/a" % n


def sup(n):
    """Small-cell suppression for per-hall breakdowns."""
    return "<5" if n < 5 else str(n)


def sup_pct(n, den):
    return "<5" if (n < 5 or den < 5) else "%.1f%%" % (100.0 * n / den)


def head(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)


# Hall normalisation. Assumption: "Wrapping" and "A&W" are Assembly & Wrapping;
# "Repair" and "Hall 6 - Repair" are Repair & Refurbish; "Hall 4 - Books" is Books & Games.
HALL_MAP = {
    "Woodcraft": "Woodcraft", "WOOD": "Woodcraft", "Woodcraft Hall": "Woodcraft", "Hall 1 - Woodcraft": "Woodcraft",
    "Textiles": "Textiles", "TEX": "Textiles", "Textile Hall": "Textiles", "Hall 2 - Textiles": "Textiles",
    "Electronics": "Electronics", "ELEC": "Electronics", "Electronics Hall": "Electronics", "Hall 3 - Electronics": "Electronics",
    "Books & Games": "Books & Games", "B&G": "Books & Games", "Books and Games": "Books & Games", "Hall 4 - Books": "Books & Games",
    "Assembly & Wrapping": "Assembly & Wrapping", "A&W": "Assembly & Wrapping",
    "Assembly and Wrapping": "Assembly & Wrapping", "Wrapping": "Assembly & Wrapping",
    "Repair & Refurbish": "Repair & Refurbish", "R&R": "Repair & Refurbish", "Repair": "Repair & Refurbish",
    "Hall 6 - Repair": "Repair & Refurbish",
}
SIX_HALLS = ["Woodcraft", "Textiles", "Electronics", "Books & Games", "Assembly & Wrapping", "Repair & Refurbish"]


def nh(x):
    return HALL_MAP.get(x, x)


LANG_MAP = {"EN": "English", "DE": "German", "ES": "Spanish", "FR": "French", "PT": "Portuguese",
            "SV": "Swedish", "RO": "Romanian", "PL": "Polish", "UK": "Ukrainian", "IT": "Italian", "FI": "Finnish"}
DEPT_MAP = {"WS": "Workshops", "Workshop": "Workshops", "LO": "Letters Office", "Letters": "Letters Office",
            "FR": "Family Relations", "Inventory": "Inventory and Procurement"}
# Not collapsed (ambiguous): Logistics vs Depot & Hubs, Family Help Desk vs Family Relations, Quality, IT, Other.


STD_START = date(2025, 10, 6)


def section_a():
    A = load("elfhr_seasonal_extract.csv")
    head("A. elfhr_seasonal_extract.csv  (%d rows, %d distinct elf_key)" % (len(A), len(set(r["elf_key"] for r in A))))
    print("seasons_worked blanks: %d; non-integer: %d" % (
        sum(1 for r in A if r["seasons_worked"] == ""), sum(1 for r in A if not r["seasons_worked"].isdigit())))
    new = [r for r in A if r["seasons_worked"] == "1"]
    ret = [r for r in A if r["seasons_worked"] != "1"]
    print("\nA1 Newcomers. Definition: seasons_worked == 1 (no blanks in this column).")
    print("   %s" % pct(len(new), len(A)))
    print("   check: newcomers with a previous_hall_or_team = %d; returners with blank previous hall = %d"
          % (sum(1 for r in new if r["previous_hall_or_team"]), sum(1 for r in ret if not r["previous_hall_or_team"])))

    print("\nA2 Language of newcomers. Definition: preferred_language after expanding codes (EN->English, DE->German...)")
    print("   Raw codes present: %s" % sorted(set(LANG_MAP) & set(r["preferred_language"] for r in A)))
    lang = Counter(LANG_MAP.get(r["preferred_language"], r["preferred_language"]) for r in new)
    other = sum(v for k, v in lang.items() if k not in ("English", "German"))
    print("   neither English nor German (codes expanded): %s" % pct(other, len(new)))
    raw = Counter(r["preferred_language"] for r in new)
    other_raw = sum(v for k, v in raw.items() if k not in ("English", "German"))
    print("   ALTERNATIVE, raw strings only (EN/DE codes counted as 'other'): %s" % pct(other_raw, len(new)))
    print("   top languages (newcomers, expanded): " + ", ".join("%s %d" % kv for kv in lang.most_common(12)))
    allret_other = Counter(LANG_MAP.get(r["preferred_language"], r["preferred_language"]) for r in ret)
    print("   returners neither EN nor DE: %s" % pct(sum(v for k, v in allret_other.items() if k not in ("English", "German")), len(ret)))

    print("\nA3 Early leaving (newcomers)")
    print("   left_early distribution, all rows: %s" % dict(Counter(r["left_early"] for r in A)))
    print("   left_early distribution, newcomers: %s" % dict(Counter(r["left_early"] for r in new)))
    cutoff = date(2025, 12, 23)
    ends = Counter(r["contract_end"] for r in A)
    print("   contract_end: %d distinct dates, min %s max %s; on 2025-12-23: %d; before: %d; after: %d (2026-01-15: %d)" % (
        len(ends), min(ends), max(ends), ends["2025-12-23"],
        sum(v for k, v in ends.items() if d(k) < cutoff), sum(v for k, v in ends.items() if d(k) > cutoff), ends["2026-01-15"]))
    ny = [r for r in new if r["left_early"] in ("Y", "yes")]
    print("   newcomers left_early in {Y, yes} (yes = spelling variant, %d of them): %s" % (
        sum(1 for r in new if r["left_early"] == "yes"), pct(len(ny), len(new))))
    print("      only the literal 'Y': %s" % pct(sum(1 for r in new if r["left_early"] == "Y"), len(new)))
    nb = [r for r in new if r["left_early"] == ""]
    nb_early = [r for r in nb if d(r["contract_end"]) < cutoff]
    print("   newcomers left_early blank: %d; of which contract_end < 2025-12-23: %d" % (len(nb), len(nb_early)))
    print("   combined (flag Y/yes + blank-but-early-end): %s" % pct(len(ny) + len(nb_early), len(new)))
    print("   ALTERNATIVE, literal 'Y' + blank-early: %s" % pct(sum(1 for r in new if r["left_early"] == "Y") + len(nb_early), len(new)))
    nn = [r for r in new if r["left_early"] == "N"]
    print("   consistency: newcomers flagged N with contract_end < 12-23: %d; flagged Y/yes with contract_end >= 12-23: %d" % (
        sum(1 for r in nn if d(r["contract_end"]) < cutoff), sum(1 for r in ny if d(r["contract_end"]) >= cutoff)))
    print("   ANY newcomer with contract_end < 2025-12-23, regardless of flag: %s" % pct(
        sum(1 for r in new if d(r["contract_end"]) < cutoff), len(new)))
    neg = sum(1 for r in A if d(r["contract_end"]) < d(r["contract_start"]))
    print("   contract_end before contract_start (data error): %d" % neg)
    for label, grp in (("newcomers", new), ("returners", ret), ("all", A)):
        le = [r for r in grp if (d(r["contract_end"]) - d(r["contract_start"])).days <= 21]
        print("   'first three weeks' measurable: contract length <= 21 days, %s: %s" % (label, pct(len(le), len(grp))))
    le_new = [r for r in new if (d(r["contract_end"]) - d(r["contract_start"])).days <= 21]
    print("      of those newcomers, flag: %s" % dict(Counter(r["left_early"] for r in le_new)))
    print("      NOTE: this is contract length, not a measure of attendance; actual leave date is not in the data.")
    print("      newcomers with early end (<12-23), length buckets (days): <=7 %d, 8-21 %d, 22-42 %d, >42 %d" % tuple(
        sum(1 for r in new if d(r["contract_end"]) < cutoff and lo <= (d(r["contract_end"]) - d(r["contract_start"])).days <= hi)
        for lo, hi in ((-9999, 7), (8, 21), (22, 42), (43, 9999))))

    print("\nA4 Returners and previous hall. Returner = seasons_worked > 1.")
    print("   returners: %s" % pct(len(ret), len(A)))
    rb = [r for r in ret if r["previous_hall_or_team"] == ""]
    print("   returners with blank previous_hall_or_team: %s" % pct(len(rb), len(ret)))
    rp = [r for r in ret if r["previous_hall_or_team"] != ""]
    same_raw = sum(1 for r in rp if r["previous_hall_or_team"] == r["hall_or_team"])
    same_n = sum(1 for r in rp if nh(r["previous_hall_or_team"]) == nh(r["hall_or_team"]))
    print("   among returners WITH a previous hall (n=%d):" % len(rp))
    print("      same hall, RAW string equality: %s   <- under-counts: 'Woodcraft' != 'WOOD'" % pct(same_raw, len(rp)))
    print("      same hall, NORMALISED names:     %s   <- preferred" % pct(same_n, len(rp)))
    print("      ALTERNATIVE denominator, all returners (blank prev counted as not-same): %s (normalised)" % pct(same_n, len(ret)))
    six = [r for r in rp if nh(r["hall_or_team"]) in SIX_HALLS and nh(r["previous_hall_or_team"]) in SIX_HALLS]
    six_same = sum(1 for r in six if nh(r["previous_hall_or_team"]) == nh(r["hall_or_team"]))
    print("      restricted to both halls among the six production halls: %s" % pct(six_same, len(six)))
    print("   Normalisation map (variant -> canonical):")
    for k in sorted(HALL_MAP, key=lambda x: (HALL_MAP[x], x)):
        if k != HALL_MAP[k]:
            print("      %-24s -> %s" % (k, HALL_MAP[k]))
    print("      (Hub n, Seasonal Pool A-E, Central Depot etc. have no variants and are left as-is.)")

    print("\nA5 Hall-name spellings")
    cur = set(r["hall_or_team"] for r in A)
    prev = set(r["previous_hall_or_team"] for r in A if r["previous_hall_or_team"])
    both = cur | prev
    print("   distinct hall_or_team: %d -> %d canonical" % (len(cur), len(set(map(nh, cur)))))
    print("   distinct previous_hall_or_team (non-blank): %d -> %d canonical" % (len(prev), len(set(map(nh, prev)))))
    print("   distinct across both columns: %d -> %d canonical; only in previous: %s" % (
        len(both), len(set(map(nh, both))), sorted(prev - cur)))
    print("   variants of the six halls only: %d spellings -> 6 halls" % len([x for x in both if nh(x) in SIX_HALLS]))
    print("   department spellings (%d distinct) -> %d with conservative map" % (
        len(set(r["department"] for r in A)), len(set(DEPT_MAP.get(r["department"], r["department"]) for r in A))))

    print("\nA6 Late start and course")
    print("   LITERAL 'start after 1 Oct': %s  (useless: nobody starts before 2025-10-06)" % pct(
        sum(1 for r in A if d(r["contract_start"]) > date(2025, 10, 1)), len(A)))
    late = [r for r in A if d(r["contract_start"]) > STD_START]
    print("   Definition used: late starter = contract_start after the standard cohort start %s -> %s" % (STD_START, pct(len(late), len(A))))
    print("   late starters by seasons_worked: first-season (1) %d, returners (>1) %d" % (
        sum(r["seasons_worked"] == "1" for r in late), sum(int(r["seasons_worked"]) > 1 for r in late)))
    print("   contract_start distribution: %s" % dict(sorted(Counter(r["contract_start"] for r in A).items())))
    print("   NOTE: 2025-10-06 is the modal start (%d elves); later cohorts start on Mondays 13 Oct - 3 Nov." % sum(1 for r in A if d(r["contract_start"]) == STD_START))
    print("   course_attended: %s" % dict(Counter(r["course_attended"] for r in A)))
    ct = Counter((r["contract_start"] > "2025-10-06", r["course_attended"]) for r in A)
    print("   crosstab (late_start, course): %s" % dict(ct))
    print("   late start -> 1-day course: %s" % pct(sum(1 for r in late if r["course_attended"].startswith("1-day")), len(late)))
    print("   1-day course among on-time starters: %d" % sum(1 for r in A if r not in late and r["course_attended"].startswith("1-day")))
    print("   late starters by start date: %s" % dict(sorted(Counter(r["contract_start"] for r in late).items())))
    oc = Counter(r["onboarding_completed"] for r in A)
    print("   onboarding_completed: %s" % dict(oc))
    print("   Y share of all rows: %s ; Y share of rows with a value: %s" % (
        pct(oc["Y"], len(A)), pct(oc["Y"], oc["Y"] + oc["N"])))
    for lab, grp in (("late", late), ("on-time", [r for r in A if r not in late]),
                     ("newcomer", new), ("returner", ret)):
        c = Counter(r["onboarding_completed"] for r in grp)
        print("      %-9s Y %s, N %s, blank %s" % (lab, pct(c["Y"], len(grp)), pct(c["N"], len(grp)), pct(c[""], len(grp))))

    print("\nA7 Per-hall breakdown of newcomers (six halls, normalised hall_or_team; cells <5 shown as <5)")
    print("   %-22s %9s %12s %12s %10s %10s" % ("hall", "newcomers", "left early*", "late start", "1-day", "returners"))
    for h in SIX_HALLS:
        hn = [r for r in new if nh(r["hall_or_team"]) == h]
        hr = [r for r in ret if nh(r["hall_or_team"]) == h]
        le = sum(1 for r in hn if r["left_early"] in ("Y", "yes") or (r["left_early"] == "" and d(r["contract_end"]) < cutoff))
        ls = sum(1 for r in hn if d(r["contract_start"]) > STD_START)
        one = sum(1 for r in hn if r["course_attended"].startswith("1-day"))
        w3 = sum(1 for r in hn if (d(r["contract_end"]) - d(r["contract_start"])).days <= 21)
        print("   %-22s %9s %12s %12s %10s %10s   contract <=21 days: %s" % (h, sup(len(hn)), sup(le) + " (" + sup_pct(le, len(hn)) + ")",
              sup(ls), sup(one), sup(len(hr)), sup(w3) + " (" + sup_pct(w3, len(hn)) + ")"))
    print("   * left early = flag Y/yes, or blank flag with contract_end before 2025-12-23")
    flagged = [r for r in new if r["left_early"] in ("Y", "yes") or (r["left_early"] == "" and d(r["contract_end"]) < cutoff)]
    short = [r for r in new if (d(r["contract_end"]) - d(r["contract_start"])).days <= 21]
    print("   Check against a three-week window: newcomers whose contract_end is within 21 days of contract_start: %d;"
          " left early (definition above): %d; in both: %d" % (len(short), len(flagged), len(set(map(id, short)) & set(map(id, flagged)))))
    print("   (contract_end is the contract's end date, not a recorded last day worked)")
    print("   Returners whose previous hall differs from current, by current hall (six halls, normalised):")
    for h in SIX_HALLS:
        hr = [r for r in rp if nh(r["hall_or_team"]) == h]
        diff = sum(1 for r in hr if nh(r["previous_hall_or_team"]) != h)
        print("      %-22s returners with prev hall %s, of which different hall %s (%s)" % (h, sup(len(hr)), sup(diff), sup_pct(diff, len(hr))))
    nonsix = [r for r in rp if nh(r["hall_or_team"]) not in SIX_HALLS]
    print("   (returners-with-prev-hall in non-six units, not broken out: %d)" % len(nonsix))
    return A


def section_b():
    B = load("exit_survey.csv")
    head("B. exit_survey.csv  (%d rows)" % len(B))
    print("columns: %s" % list(B[0].keys()))
    sc = Counter(r["prepared_score"] for r in B)
    print("\nB1 prepared_score distribution: %s" % dict(sorted(sc.items())))
    print("   score 4-5: %s" % pct(sc["4"] + sc["5"], len(B)))
    print("   seasons_worked blank: %d; distribution of 1 vs >1 vs blank below" % sum(1 for r in B if r["seasons_worked"] == ""))
    groups = {"first-season (==1)": [r for r in B if r["seasons_worked"] == "1"],
              "returning (>1)": [r for r in B if r["seasons_worked"].isdigit() and int(r["seasons_worked"]) > 1],
              "unknown (blank)": [r for r in B if r["seasons_worked"] == ""]}
    for k, g in groups.items():
        c = Counter(r["prepared_score"] for r in g)
        print("   %-18s n=%d  4-5: %s  mean=%.2f  dist=%s" % (
            k, len(g), pct(c["4"] + c["5"], len(g)), sum(int(r["prepared_score"]) for r in g) / float(len(g)), dict(sorted(c.items()))))

    print("\nB2 what_helped / what_was_missing (raw strings; '', '-', 'n/a', 'nothing', 'ok' are non-answers)")
    for col in ("what_helped", "what_was_missing"):
        print("   %s:" % col)
        for k, v in Counter(r[col] for r in B).most_common():
            print("      %4d  %r" % (v, k))
    key = "I know the job, but not this hall"
    kk = Counter(("first" if r["seasons_worked"] == "1" else "blank" if r["seasons_worked"] == "" else "returning")
                 for r in B if r["what_was_missing"] == key)
    print("   '%s' by seasons group: %s  (claim 'only returners': %s)" % (key, dict(kk), "yes" if kk["first"] == 0 and kk["blank"] == 0 else "NO (see counts)"))
    for key2 in ("the same 3 days again - I've done it before", "being put back in my old hall",
                 "I started late and only got one day", "which board revision is which", "how to log rejects in FORGE"):
        kk = Counter(("first" if r["seasons_worked"] == "1" else "blank" if r["seasons_worked"] == "" else "returning")
                     for r in B if r["what_was_missing"] == key2)
        print("   %r by group: %s" % (key2, dict(kk)))
    for key2 in ("being back in my old hall", "my previous seasons", "asking the same veteran 100 times"):
        kk = Counter(("first" if r["seasons_worked"] == "1" else "blank" if r["seasons_worked"] == "" else "returning")
                     for r in B if r["what_helped"] == key2)
        print("   what_helped %r by group: %s" % (key2, dict(kk)))
    scw = Counter(r["prepared_score"] for r in B if r["what_was_missing"] == "I know the job, but not this hall")
    print("   score distribution of the 'not this hall' respondents: %s" % dict(sorted(scw.items())))

    print("\nB3 department spellings: %d distinct: %s" % (
        len(set(r["department"] for r in B)), dict(Counter(r["department"] for r in B).most_common())))
    print("   collapse with conservative map %s -> %d" % (DEPT_MAP, len(set(DEPT_MAP.get(r["department"], r["department"]) for r in B))))

    print("\nB4 Join to ElfHR")
    A = load("elfhr_seasonal_extract.csv")
    shared = sorted(set(B[0].keys()) & set(A[0].keys()))
    print("   shared column names: %s" % shared)
    print("   survey has no elf_key/name/hall; shared fields are department (different spellings) and seasons_worked (blank in %d)." % sum(1 for r in B if r["seasons_worked"] == ""))
    print("   => no record-level join; only aggregate comparison by department x seasons_worked is possible.")
    print("   survey rows (%d) vs ElfHR rows (%d); response_id prefix: %s" % (len(B), len(A), Counter(r["response_id"][:4] for r in B)))
    print("   no hall column in survey, so survey cannot be cut by hall.")


NEW_HALL_MARKERS = [
    r"new to this hall",
    r"returning elf,? first season in",
    r"normally works in",
]
SHADOW_MARKERS = [r"new elf, shadowing", r"first week on the station", r"veteran was with another new elf"]


def section_c():
    C = load("workplace_incident_log.csv")
    head("C. workplace_incident_log.csv  (%d rows)" % len(C))
    print("\nC1 Counts by hall (normalised)")
    hc = Counter(nh(r["hall"]) for r in C)
    for k, v in hc.most_common():
        print("   %-22s %s" % (k, sup(v)))
    print("   distinct raw hall spellings: %d -> %d canonical" % (len(set(r["hall"] for r in C)), len(hc)))
    el = [r for r in C if nh(r["hall"]) == "Electronics"]
    heat_eq = ("soldering station", "hot air rework")
    heat_txt = re.compile(r"\b(burn|iron|hot tip|fume|spark|smoke|solder)", re.I)
    equipment = Counter(r["equipment"] for r in el)
    print("   Electronics: %s incidents; equipment counts: %s" % (
        sup(len(el)), {k: sup(v) for k, v in equipment.items()}))
    a = sum(1 for r in el if r["equipment"] == "soldering station")
    b = sum(1 for r in el if r["equipment"] in heat_eq)
    c = sum(1 for r in el if r["equipment"] in heat_eq or heat_txt.search(r["description"]))

    def electronics_share(n):
        # A total and its complement can also reveal a suppressed equipment count.
        if len(el) - n < 5:
            return "suppressed (complement <5)"
        return sup(n) if n < 5 else pct(n, len(el))

    print("   equipment == soldering station: %s" % electronics_share(a))
    print("   equipment in {soldering station, hot air rework}: %s" % electronics_share(b))
    print("   equipment in heat set OR description matches /%s/i: %s" % (heat_txt.pattern, electronics_share(c)))
    non_heat = Counter((r["equipment"], r["description"].split(".")[0]) for r in el
                       if not (r["equipment"] in heat_eq or heat_txt.search(r["description"])))
    print("   non-heat Electronics incidents: %s" % {k: sup(v) for k, v in non_heat.items()})

    print("\nC2 Mentions of card / laminated / revision / whiteboard")
    rx = re.compile(r"card|laminat|revision|\brev\b|whiteboard", re.I)
    hits = [r for r in C if any(rx.search(r[k]) for k in ("description", "equipment"))]
    print("   regex: /%s/i over description and equipment -> %d rows" % (rx.pattern, len(hits)))
    print("   Note: the log has no 'cause' or 'training' field; descriptions are 94 distinct short phrases.")

    print("\nC3 weeks_since_start blank: %s" % pct(sum(1 for r in C if r["weeks_since_start"] == ""), len(C)))
    ws = Counter(r["weeks_since_start"] for r in C)
    print("   distribution: %s" % dict(sorted(ws.items(), key=lambda kv: (kv[0] == "", int(kv[0]) if kv[0] else 0))))
    print("   blanks among newcomers (seasons==1): %d, among returners: %d" % (
        sum(1 for r in C if r["weeks_since_start"] == "" and r["seasons_worked"] == "1"),
        sum(1 for r in C if r["weeks_since_start"] == "" and r["seasons_worked"] != "1")))
    wk = [int(r["weeks_since_start"]) for r in C if r["weeks_since_start"] != ""]
    zero_dates = [r["date"] for r in C if r["weeks_since_start"] == "0"]
    if zero_dates:
        print("   zero-based weeks_since_start: week 0 incident dates %s to %s" % (min(zero_dates), max(zero_dates)))
    for end in (1, 2, 3):
        n = sum(0 <= w <= end for w in wk)
        print("   weeks 0-%d (first %d weeks): %s of rows with a value; %s of all rows" % (
            end, end + 1, pct(n, len(wk)), pct(n, len(C))))

    print("\nC4 SAG-09 test: 'roughly two thirds of incidents involve returners in a hall new to them'")
    ret = [r for r in C if int(r["seasons_worked"]) > 1]
    new = [r for r in C if r["seasons_worked"] == "1"]
    print("   returners (seasons_worked > 1): %s ; first-season: %s" % (pct(len(ret), len(C)), pct(len(new), len(C))))
    rxn = re.compile("|".join(NEW_HALL_MARKERS), re.I)
    print("   'new to hall' markers (regex over description, case-insens.): /%s/" % rxn.pattern)
    rn = [r for r in ret if rxn.search(r["description"])]
    print("   returners with marker: %s   <- of returner incidents" % pct(len(rn), len(ret)))
    print("   returner + new-to-hall as share of ALL incidents: %s" % pct(len(rn), len(C)))
    print("   marker breakdown among returners: %s" % {m: sum(1 for r in ret if re.search(m, r["description"], re.I)) for m in NEW_HALL_MARKERS})
    narrow = re.compile(r"new to this hall", re.I)
    print("   ALTERNATIVE narrow marker 'new to this hall' only: %s of returners, %s of all" % (
        pct(sum(1 for r in ret if narrow.search(r["description"])), len(ret)),
        pct(sum(1 for r in C if narrow.search(r["description"]) and int(r["seasons_worked"]) > 1), len(C))))
    mism = [r for r in new if rxn.search(r["description"])]
    print("   rows with a new-to-hall marker but seasons_worked == 1 (inconsistent): %d" % len(mism))
    sh = re.compile("|".join(SHADOW_MARKERS), re.I)
    print("   rows mentioning /%s/: %s (by group: first-season %d, returner %d)" % (
        sh.pattern, pct(sum(1 for r in C if sh.search(r["description"])), len(C)),
        sum(1 for r in new if sh.search(r["description"])), sum(1 for r in ret if sh.search(r["description"]))))
    none_marker = sum(1 for r in C if not rxn.search(r["description"]) and not sh.search(r["description"]))
    print("   rows with no context marker of either kind: %s" % pct(none_marker, len(C)))
    print("   ALTERNATIVE broad: returner whose description names a different hall ('Normally works in' / 'usually') already included above.")
    print("   returner incidents by seasons_worked: %s" % dict(sorted(Counter(int(r["seasons_worked"]) for r in ret).items())))
    sv = Counter(r["severity"] for r in C)
    print("   severity, all: %s" % dict(sv.most_common()))
    for lab, g in (("first-season", new), ("returner", ret), ("returner+new-to-hall", rn)):
        print("   severity, %-22s n=%d: %s" % (lab, len(g), dict(Counter(r["severity"] for r in g).most_common())))
    print("   incidents by hall x group (six halls; <5 suppressed):")
    for h in SIX_HALLS:
        hh = [r for r in C if nh(r["hall"]) == h]
        print("      %-22s total %s, first-season %s, returner %s, ret+new-to-hall %s" % (
            h, sup(len(hh)), sup(sum(1 for r in hh if r["seasons_worked"] == "1")),
            sup(sum(1 for r in hh if int(r["seasons_worked"]) > 1)), sup(sum(1 for r in hh if r in rn))))
    top = Counter(r["equipment"] for r in C if r["severity"] in ("lost time", "serious"))
    print("   equipment in lost-time/serious incidents: %s" % dict(top.most_common(6)))


STALE_PAT = re.compile(r"building 2|toybox|2019|2020|2021|\bLISTA\b|forum archived|closed in", re.I)


def section_d():
    D = load("onboarding_course_slides.csv")
    head("D. onboarding_course_slides.csv  (%d rows)" % len(D))
    yrs = Counter(r["last_revised"][:4] for r in D)
    print("\nD1 last_revised year: %s ; min %s max %s" % (dict(sorted(yrs.items())), min(r["last_revised"] for r in D), max(r["last_revised"] for r in D)))
    print("   all within 2021-2022: %s" % ("yes" if set(yrs) <= {"2021", "2022"} else "NO"))
    print("\nD2 Slides naming a specific hall/workshop")
    names = ["Woodcraft", "Electronics", "Textiles", "Textile", "Books", "Games", "Assembly", "Wrapping", "Repair", "Refurbish",
             "Solder", "Lathe", "Hall 1", "Hall 2", "Hall 3", "Hall 4", "Hall 5", "Hall 6"]
    rx = re.compile("|".join(names), re.I)
    hits = [r for r in D if rx.search(" ".join((r["title"], r["slide_text"], r["speaker_notes"])))]
    print("   regex /%s/i over title+text+notes -> %d slides" % (rx.pattern, len(hits)))
    for r in hits:
        print("      day %s slide %s: %s | %s" % (r["day"], r["slide_no"], r["title"], r["slide_text"]))
    gen = [r for r in D if re.search(r"\bhalls?\b", " ".join((r["title"], r["slide_text"], r["speaker_notes"])), re.I)]
    print("   slides mentioning generic 'hall(s)' (not a named hall): %d" % len(gen))
    for r in gen:
        print("      day %s slide %s [%s]: %s | %s | notes: %s" % (r["day"], r["slide_no"], r["section"], r["title"], r["slide_text"], r["speaker_notes"]))
    print("\nD3 Stale / outdated references")
    for r in D:
        blob = " | ".join((r["title"], r["slide_text"], r["speaker_notes"]))
        if re.search(r"building 2|toybox|forum archived|closed in|numbers from season|2019|v2 \(|not on the hall floor|oldest first|rosters now|LISTA|no longer", blob, re.I):
            print("   day %s slide %s [%s] %s\n        text: %s\n        notes: %s" % (r["day"], r["slide_no"], r["section"], r["title"], r["slide_text"], r["speaker_notes"]))
    print("   Notes with '?' (uncertainty flagged by author): %s" % [(r["day"], r["slide_no"]) for r in D if "?" in r["speaker_notes"]])
    placeholder = [r for r in D if r["slide_text"].rstrip(".!") == r["title"].rstrip(".!") or r["slide_text"] == r["title"] + "."]
    print("   placeholder slides (slide_text just repeats the title): %s" % pct(len(placeholder), len(D)))
    print("\nD4 Slides per day / section")
    print("   per day: %s" % dict(sorted(Counter(r["day"] for r in D).items())))
    order = []
    for r in D:
        k = (r["day"], r["section"])
        if k not in order:
            order.append(k)
    cs = Counter((r["day"], r["section"]) for r in D)
    for k in order:
        print("   day %s  %-24s %d" % (k[0], k[1], cs[k]))
    print("   safety video slide: %s" % [r["slide_text"] for r in D if r["slide_no"] == "55"])
    print("   slides per day mentioning 'safety': %s" % dict(Counter(r["day"] for r in D if re.search("safety", r["section"], re.I))))


def section_e():
    X = load("hollow_page_index.csv")
    T = load("hollow_page_texts.csv")
    head("E. hollow_page_index.csv (%d rows, %d distinct page_id) + hollow_page_texts.csv (%d rows)" % (
        len(X), len(set(r["page_id"] for r in X)), len(T)))
    print("\nE1 Owner values")
    pat = Counter(("blank" if r["owner"] == "" else "(deactivated user)" if r["owner"] == "(deactivated user)"
                   else "uNNNNN" if re.fullmatch(r"u\d+", r["owner"]) else "other:" + r["owner"]) for r in X)
    print("   owner patterns: %s" % dict(pat))
    blank = pat["blank"]
    deact = pat["(deactivated user)"]
    print("   blank %s ; deactivated %s ; combined ownerless %s" % (pct(blank, len(X)), pct(deact, len(X)), pct(blank + deact, len(X))))
    print("   author blank: %d ; author==owner: %d ; owner differs from author (non-blank): %d" % (
        sum(1 for r in X if r["author"] == ""), sum(1 for r in X if r["author"] == r["owner"]),
        sum(1 for r in X if r["owner"] not in ("", "(deactivated user)") and r["author"] != r["owner"])))
    print("   distinct active owners: %d" % len(set(r["owner"] for r in X if re.fullmatch(r"u\d+", r["owner"]))))

    def ownerless(r):
        return r["owner"] in ("", "(deactivated user)")

    views = sorted(X, key=lambda r: (-int(r["views_last_season"]), r["page_id"]))
    total = sum(int(r["views_last_season"]) for r in X)
    n10 = len(X) // 10
    top = views[:n10]
    tv = sum(int(r["views_last_season"]) for r in top)
    print("\nE2 View concentration. Total views_last_season = %d; pages with 0 views: %s" % (total, pct(sum(1 for r in X if r["views_last_season"] == "0"), len(X))))
    print("   top 10%% of pages (%d pages, ties broken by page_id; views at cut-off = %d): %s of views" % (
        n10, int(top[-1]["views_last_season"]), pct(tv, total)))
    for p in (1, 5, 20, 50):
        k = len(X) * p // 100
        print("   top %d%% (%d pages): %s" % (p, k, pct(sum(int(r["views_last_season"]) for r in views[:k]), total)))
    tied = sum(1 for r in X if r["views_last_season"] == top[-1]["views_last_season"])
    print("   pages tied at the cut-off value: %d" % tied)

    print("\nE3 Stale among most-viewed. last_edited range %s .. %s; created range %s .. %s" % (
        min(r["last_edited"] for r in X), max(r["last_edited"] for r in X), min(r["created"] for r in X), max(r["created"] for r in X)))
    print("   last_edited by year: %s" % dict(sorted(Counter(r["last_edited"][:4] for r in X).items())))
    print("   Reference date = 2025-12-31 (end of the data; last season = 2025). Most popular = top 10%% by views (%d pages)." % n10)
    for label, cut in (("not edited since before 2024-01-01 (>= 2 years)", "2024-01-01"),
                       ("not edited since before 2023-01-01 (>= 3 years)", "2023-01-01"),
                       ("not edited since before 2022-12-31", "2022-12-31"),
                       ("not edited since before 2025-01-01 (not touched in 2025)", "2025-01-01")):
        st = [r for r in top if r["last_edited"] < cut]
        print("   stale = %-52s %s ; of those ownerless: %s" % (label, pct(len(st), len(top)), pct(sum(1 for r in st if ownerless(r)), len(st))))
    st = [r for r in top if r["last_edited"] < "2024-01-01"]
    print("   PRIMARY definition: stale = last_edited < 2024-01-01; most popular = top 10%.")
    print("      stale & popular: %s ; stale & popular & ownerless: %s" % (pct(len(st), len(top)), pct(sum(1 for r in st if ownerless(r)), len(top))))
    print("      share of ALL views held by stale popular pages: %s" % pct(sum(int(r["views_last_season"]) for r in st), total))
    allst = [r for r in X if r["last_edited"] < "2024-01-01"]
    print("      all pages stale (all views): %s ; ownerless among all pages: %s ; ownerless among top 10%%: %s" % (
        pct(len(allst), len(X)), pct(sum(1 for r in X if ownerless(r)), len(X)), pct(sum(1 for r in top if ownerless(r)), len(top))))
    print("   top-10%% pages by space: %s" % dict(Counter(r["space"] for r in top).most_common()))
    print("   by hall space (all pages): %s" % {s: sup(sum(1 for r in X if r["space"] == s)) for s in SIX_HALLS})

    print("\nE4 hollow_page_texts (%d pages)" % len(T))
    idx = dict((r["page_id"], r) for r in X)
    print("   page_ids in texts but missing from index: %s" % sorted(r["page_id"] for r in T if r["page_id"] not in idx))

    def show(pid):
        t = next((r for r in T if r["page_id"] == pid), None)
        i = idx.get(pid)
        print("   %s | %s | %s" % (pid, t["title"] if t else "?", t["text"] if t else "(not in texts)"))
        if i:
            print("        index: space=%s owner=%r created=%s last_edited=%s views=%s" % (
                i["space"], i["owner"], i["created"], i["last_edited"], i["views_last_season"]))
        else:
            print("        index: NOT PRESENT")

    print("\n   -- FORGE reject logging (HOL-90000/90001/90002 + HOL-01534)")
    for p in ("HOL-90000", "HOL-90001", "HOL-90002", "HOL-01534"):
        show(p)
    print("   other pages mentioning FORGE: %s" % [r["page_id"] for r in T if "FORGE" in (r["title"] + r["text"]) and r["page_id"] not in ("HOL-90000", "HOL-90001", "HOL-90002", "HOL-01534")])
    print("\n   -- board revisions: rev D")
    revs = [r for r in T if re.search(r"\brev\b|board revisions", r["title"] + " " + r["text"], re.I)]
    for r in revs:
        show(r["page_id"])
    print("   texts claiming 'rev D has two dots' : %d ; 'Rev D boards are no longer used': %d" % (
        sum(1 for r in T if "rev D has two dots" in r["text"]), sum(1 for r in T if "Rev D boards are no longer used" in r["text"])))
    print("\n   -- lathe guard")
    for r in T:
        if "lathe guard" in r["title"].lower():
            show(r["page_id"])
    print("\n   -- soldering station: pages whose text is only 'See Halvard.'")
    seeh = [r for r in T if re.fullmatch(r"see halvard\.?", r["text"].strip(), re.I)]
    print("   exact 'See Halvard.' pages: %d" % len(seeh))
    for r in seeh:
        show(r["page_id"])
    print("   texts mentioning Halvard in any form: %d" % sum(1 for r in T if "halvard" in r["text"].lower()))
    print("\n   -- HOL-02691 (soldering iron settings)")
    show("HOL-02691")
    print("   soldering-related pages in texts: %s" % [(r["page_id"], r["title"]) for r in T if "solder" in r["title"].lower()])
    print("\n   -- Building 2 / other time-bound references in page texts")
    for r in T:
        if re.search(r"building 2|moved to the stores|cupboard", r["text"], re.I):
            show(r["page_id"])
    print("\n   -- text boilerplate classes (count of pages by text type)")
    cls = Counter()
    for r in T:
        t = r["text"]
        cls["Old page - do not use" if t.startswith("Old page") else "See the newer page" if t.startswith("See the newer") else
            "being updated" if "being updated" in t else "TODO" if t == "TODO" else "Contents moved" if t.startswith("Contents moved")
            else "Ask your team lead" if t == "Ask your team lead." else "generic Step 1..3" if t.startswith("Step 1: log in") else
            "Information correct as of YYYY" if t.startswith("Information correct as of") else "See Halvard" if t == "See Halvard." else "specific/other"] += 1
    for k, v in cls.most_common():
        print("      %-32s %d" % (k, v))
    print("   Pages whose text is a pointer/placeholder (all classes except specific/other): %s" % pct(len(T) - cls["specific/other"], len(T)))
    print("\n   index rows for pages in texts: ownerless %d/%d ; edited before 2024 %d/%d ; mean views %.0f vs index mean %.0f" % (
        sum(1 for r in T if r["page_id"] in idx and ownerless(idx[r["page_id"]])), sum(1 for r in T if r["page_id"] in idx),
        sum(1 for r in T if r["page_id"] in idx and idx[r["page_id"]]["last_edited"] < "2024-01-01"), sum(1 for r in T if r["page_id"] in idx),
        sum(int(idx[r["page_id"]]["views_last_season"]) for r in T if r["page_id"] in idx) / float(max(1, sum(1 for r in T if r["page_id"] in idx))),
        total / float(len(X))))


if __name__ == "__main__":
    print("sample_data_stats.py  data dir: %s  (synthetic organiser data; python %s)" % (os.path.abspath(DATA), sys.version.split()[0]))
    section_a()
    section_b()
    section_c()
    section_d()
    section_e()
