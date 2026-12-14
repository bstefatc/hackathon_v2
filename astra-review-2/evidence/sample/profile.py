"""Reproduce the six synthetic sample notes. Run with Python 3, optionally passing a CSV folder."""
import csv
import sys
from collections import Counter
from pathlib import Path

folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3] / "sample_data"


def read(stem, key):
    with (folder / (stem + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    print(stem, len(rows), "rows,", len({r[key] for r in rows if r[key]}), "distinct keys")
    return rows


hr = read("elfhr_seasonal_extract", "elf_key")
print("course x completion", Counter((r["course_attended"], r["onboarding_completed"]) for r in hr))
print("season 1", sum(r["seasons_worked"] == "1" for r in hr))
print("missing previous hall among >1", sum(int(r["seasons_worked"]) > 1 and not r["previous_hall_or_team"] for r in hr))
print("blank exit flag", sum(not r["left_early"] for r in hr))

survey = read("exit_survey", "response_id")
for group, values in [
    ("all", survey),
    ("season 1", [r for r in survey if r["seasons_worked"] == "1"]),
    ("season >1", [r for r in survey if int(r["seasons_worked"] or 0) > 1]),
    ("unknown", [r for r in survey if not r["seasons_worked"]]),
]:
    print(group, "scores 4-5", sum(r["prepared_score"] in {"4", "5"} for r in values), "/", len(values))
for label in ("where things are kept (battery trays!)", "who to ask when the veteran is busy", "more time with the veteran"):
    print(label, sum(r["what_was_missing"] == label for r in survey))

index = read("hollow_page_index", "page_id")
views = sorted(int(r["views_last_season"]) for r in index)
print("blank owners", sum(not r["owner"] for r in index), "distinct titles", len({r["title"] for r in index}))
print("zero views", views.count(0), "top 90 views", sum(views[-90:]), "/", sum(views))

texts = read("hollow_page_texts", "page_id")
ids = {r["page_id"] for r in index}
print("indexed IDs", sum(r["page_id"] in ids for r in texts), "distinct texts", len({r["text"] for r in texts}))

slides = read("onboarding_course_slides", "slide_no")
print("sections", Counter(r["section"] for r in slides), "latest", max(r["last_revised"] for r in slides))
for term in ("electronics", "station", "bench"):
    print(term, sum(any(term in r[k].casefold() for k in ("title", "slide_text", "speaker_notes")) for r in slides))

incidents = read("workplace_incident_log", "incident_id")
print("range", min(r["date"] for r in incidents), max(r["date"] for r in incidents))
print("season 1", sum(r["seasons_worked"] == "1" for r in incidents))
print("weeks missing", sum(not r["weeks_since_start"] for r in incidents))
print("weeks 0-3", sum(r["weeks_since_start"] in {"0", "1", "2", "3"} for r in incidents))
