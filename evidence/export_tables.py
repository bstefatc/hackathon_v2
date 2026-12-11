"""Export the workbook's four Excel tables or check their committed CSV copies."""

import argparse
import csv
import io
import re
from pathlib import Path

from openpyxl import load_workbook


DIRECTORY = Path(__file__).resolve().parent
TABLES = {
    "stakeholders": ("Stakeholder map", "StakeholdersTable"),
    "findings": ("Evidence", "EvidenceTable"),
    "review-questions": ("Review questions", "QuestionsTable"),
    "sources": ("Sources", "SourcesTable"),
}


def read_tables():
    workbook = load_workbook(DIRECTORY / "stakeholder-evidence.xlsx", data_only=False)
    try:
        tables = {}
        for filename, (sheet_name, table_name) in TABLES.items():
            sheet = workbook[sheet_name]
            table = sheet.tables[table_name]
            rows = [[cell.value for cell in row] for row in sheet[table.ref]]
            # The spreadsheet computes the last column from the Evidence table.
            if filename == "stakeholders":
                if rows[0][-1] != "Findings":
                    raise ValueError("Expected the derived Findings column on Stakeholder map")
                rows = [row[:-1] for row in rows]
            if any(value is None or str(value).strip() == "" for row in rows for value in row):
                raise ValueError(f"Empty required cell in {table_name}")
            tables[filename] = rows
        return tables
    finally:
        workbook.close()


def index(rows, key):
    records = [dict(zip(rows[0], row, strict=True)) for row in rows[1:]]
    indexed = {row[key]: row for row in records}
    if len(indexed) != len(records):
        raise ValueError(f"Duplicate {key}")
    return indexed


def validate(tables):
    people = index(tables["stakeholders"], "Stakeholder")
    findings = index(tables["findings"], "Finding ID")
    sources = index(tables["sources"], "Session")
    questions = index(tables["review-questions"], "Check ID")
    for key, finding in findings.items():
        if not re.fullmatch(r"[A-Z]{3}-[0-9]{2,}", key):
            raise ValueError(f"Invalid finding ID {key}")
        if finding["Stakeholder"] not in people or finding["Session"] not in sources:
            raise ValueError(f"Unknown stakeholder or session in {key}")
        limit = int(sources[finding["Session"]]["Last answer"])
        for turn in finding["Answer turns"].split(", "):
            if not re.fullmatch(r"T[0-9]{2,}", turn) or not 1 <= int(turn[1:]) <= limit:
                raise ValueError(f"Invalid answer {turn} in {key}")
    for key, row in people.items():
        for ref in row["Start with"].split(", "):
            if ref not in findings or findings[ref]["Stakeholder"] != key:
                raise ValueError(f"{key} points to another speaker or unknown finding {ref}")
    for key, row in questions.items():
        for ref in row["Finding IDs"].split(", "):
            if ref not in findings:
                raise ValueError(f"Unknown finding {ref} in {key}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify CSVs without writing them")
    args = parser.parse_args()
    tables = read_tables()
    validate(tables)
    for name, rows in tables.items():
        path = DIRECTORY / f"{name}.csv"
        buffer = io.StringIO(newline="")
        csv.writer(buffer, lineterminator="\n").writerows(rows)
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != buffer.getvalue():
                raise SystemExit(f"{path.name} differs from the workbook. Run without --check to export.")
        else:
            with path.open("w", encoding="utf-8", newline="") as file:
                file.write(buffer.getvalue())
    print(f"Verified {len(tables['findings']) - 1} findings in {len(tables['sources']) - 1} sessions.")


if __name__ == "__main__":
    main()
