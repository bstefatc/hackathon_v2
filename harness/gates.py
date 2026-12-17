"""Scripted phase gates for /entry: each subcommand checks the files one phase wrote.

Stdlib only, Python 3.9-safe (runs under the system python3). The orchestrator runs these instead
of judging a gate by reading; it still reads a DONE_WITH_CONCERNS report before the gate.

    python3 harness/gates.py spec [--ids US-1.1,US-1.2]
    python3 harness/gates.py plan [--ids ...]
    python3 harness/gates.py review FILE              # a review or re-check file
    python3 harness/gates.py deliver [--ids ...]

The targets are the stories (or requirement IDs, harness/req_ids.py) of this run: --ids, or without
it output/targets.txt, one ID per line. A target is skipped when its section in
output/spec/requirements.md says `Status: skipped`.

spec: every target has a `## <ID>` section, with acceptance criteria and edge cases unless its
      Status is skipped or removed; a skipped target cites a D-n listed under `## Active` in
      output/DECISIONS.md; domain.md and ux.md are not empty; ux.md has a `## Screen: <name>`
      section or a line that starts with `No UI changes` and does not narrow it (`to the shell`,
      `except ...`). When it has screens and
      output/spec/tokens.json exists, its `## Tokens` section names every token.
plan: at least one `### S<k>` slice; every slice has a `**Stories:**` line with its IDs (`**IDs:**`
      and `**REQ IDs:**` also work), a `**Tests ...:**` block and an `**Existing tests:**` block, which is
      `None` alone or one `- <test file>::<test name> — <reason>` line per existing test it may
      change, retag or delete (a quoted title may follow the file without `::`); every target that
      is not skipped is on a slice's Stories line and in that slice's tests. A block may be divided
      by suite: `**Tests:**`, then `**Backend:**`, `**Frontend:**`. Every ux.md screen has a row,
      under the same name, in a `| Screen |` table.
review: the first line is `open: H=<n> M=<n> L=<n>` and matches the `F-<k>` finding headings under the
      High, Medium and Low headings (## or ###); every such finding has a Basis line.
      Exit 0: no open High or Medium. Exit 1: prints the open High and Medium IDs to fix.
deliver: app/README.md has a `##` heading for each of quick start, tests, configuration,
      architecture, api and troubleshooting; output/traceability.md has exactly one row per target in
      `| Story | Requirements | Implementation | Dev Tests | QA Tests | Status | Notes |`, with
      Requirements filled in and Status done, partial, missing, blocked or skipped; REPORT.md has no
      table row whose Status (any cell, in a table without that column) is pending;
      output/test-report.md is green and has a passing test for every target that is not skipped,
      so a green report of an earlier run does not pass.
Exit codes: 0 green, 1 red (gaps listed; for review: findings to fix), 2 cannot run (no targets, a
bad ID, bad arguments) or, for review, a malformed file. Prints one status line.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from req_ids import ID_RE, id_key  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGETS = "output/targets.txt"
SPEC = "output/spec/requirements.md"
DOMAIN = "output/spec/domain.md"
UX = "output/spec/ux.md"
TOKENS = "output/spec/tokens.json"
PLAN = "output/plan.md"
README = "app/README.md"
TRACE = "output/traceability.md"
REPORT = "output/REPORT.md"
TEST_REPORT = "output/test-report.md"
DECISIONS = "output/DECISIONS.md"


def read(rel):
    """Text of a file, None when it is missing; a relative path is taken from the repo root."""
    path = os.path.join(ROOT, rel)
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def read_doc(rel):
    """read(), with the `#` lines inside code fences indented, so that only real headings look like headings."""
    text = read(rel)
    return text and re.sub(r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1", lambda m: re.sub(r"^#", " #", m.group(0), flags=re.M),
                           text, flags=re.M | re.S)


def section(text, heading_re):
    """Body of the first heading matching heading_re, up to the next heading of the same or higher level."""
    m = re.search(heading_re, text, re.M)
    if not m:
        return None
    level = len(re.match(r"#+", m.group(0)).group(0))
    rest = text[m.end():]
    end = re.search(r"^#{1,%d}\s" % level, rest, re.M)
    return rest[:end.start()] if end else rest


def finish(name, gaps, ok_note):
    if gaps:
        print("gates: {} RED: {}".format(name, "; ".join(gaps)))
        return 1
    print("gates: {} GREEN: {}".format(name, ok_note))
    return 0


class CannotRun(Exception):
    pass


def targets(args):
    """This run's target IDs in sorted order: --ids when given, else output/targets.txt."""
    if args.ids is not None:
        source, text = "--ids", args.ids.replace(",", "\n")
    else:
        source, text = TARGETS, read(TARGETS)
        if text is None:
            raise CannotRun("no --ids and no " + TARGETS)
    ids = {line.strip() for line in text.splitlines() if line.strip()}
    bad = sorted(i for i in ids if not ID_RE.fullmatch(i))
    if bad:
        raise CannotRun("bad IDs in {}: {}".format(source, ", ".join(bad)))
    if not ids:
        raise CannotRun("no IDs in " + source)
    return sorted(ids, key=id_key)


def spec_sections():
    """{ID: body} of the `## <ID>` sections of the working spec; None when there is no spec."""
    text = read_doc(SPEC)
    if text is None:
        return None
    out = {}
    for m in re.finditer(r"^##[ \t]+(" + ID_RE.pattern + r").*$", text, re.M):
        end = re.search(r"^#{1,2}\s", text[m.end():], re.M)
        out[m.group(1)] = text[m.end():m.end() + end.start()] if end else text[m.end():]
    return out


def status_of(body):
    """The word after `Status:` in any markup; one that opens a line or is bold wins over one in running text."""
    m = (re.search(r"(?:^[ \t>*_-]*|\*\*)Status(?::[*_]*|[*_]+:)[\s*_`]*([A-Za-z]+)", body, re.M | re.I)
         or re.search(r"\bStatus:\s*([A-Za-z]+)", body))
    return m.group(1).lower() if m else ""


def skipped(spec):
    return {i for i, body in (spec or {}).items() if status_of(body) == "skipped"}


# --- spec ----------------------------------------------------------------------------------

def active_decisions():
    """Numbers of the D-n rows under `## Active`; a row may be plain text, a bullet or a table row."""
    active = section(read_doc(DECISIONS) or "", r"^##\s+Active\b.*$") or ""
    return set(re.findall(r"^[\s|*`#-]*D-(\d+)\b", active, re.M))


NO_UI = re.compile(r"^[\s#>*_-]*No UI changes\b(?![ \t*_`,;:(—–-]*"
                   r"(?:to|on|in(?! this)|except|but|other|beyond|besides|apart|outside)\b)", re.M | re.I)


def ux_gaps():
    ux = read_doc(UX)
    if not (ux or "").strip():
        return [UX + " is missing or empty"]
    if not re.search(r"^##\s+Screen:", ux, re.M):
        if NO_UI.search(ux):
            return []  # nothing to draw, so no tokens to list either
        return [UX + " has no `## Screen:` section and no `No UI changes` line"]
    tokens = read(TOKENS)
    if tokens is None:
        return []
    try:
        names = list(json.loads(tokens)["tokens"])
    except (ValueError, KeyError, TypeError):
        raise CannotRun(TOKENS + " is not what design_tokens.py writes")
    listed = section(ux, r"^##\s+Tokens\b.*$")
    if listed is None:
        return [UX + " has no `## Tokens` section"]
    absent = [t for t in names if not re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(t), listed)]
    return ["{} `## Tokens` leaves out {}".format(UX, ", ".join(absent))] if absent else []


def gate_spec(args):
    ids, spec, gaps = targets(args), spec_sections(), []
    if spec is None:
        gaps.append(SPEC + " not found")
    active = active_decisions()
    for i in ids if spec is not None else ():
        body = spec.get(i)
        if body is None:
            gaps.append(i + " has no section")
        elif status_of(body) == "skipped":
            cited = re.findall(r"\bD-(\d+)\b", body)
            if not active & set(cited):
                gaps.append("{} is skipped without a decision from `## Active` in {} (cites {})".format(
                    i, DECISIONS, ", ".join("D-" + n for n in cited) or "none"))
        elif status_of(body) != "removed":
            gaps += ["{} has no {}".format(i, what) for what, word in
                     (("acceptance criteria", "acceptance"), ("edge cases", "edge case")) if word not in body.lower()]
    if not (read(DOMAIN) or "").strip():
        gaps.append(DOMAIN + " is missing or empty")
    gaps += ux_gaps()
    return finish("spec", gaps, "{} targets have sections; domain.md and ux.md complete".format(len(ids)))


# --- plan ----------------------------------------------------------------------------------

EXISTING_TESTS = "**Existing tests:** is neither `None` alone nor a list of `- <test file>::<test name> — <reason>` lines"
# A test file, a test in it, then a spaced dash and the reason. A pytest name starts with `test_` or `Test`; a Vitest
# title follows `::` or `>`, or is quoted. So "any test that fails" and `test_*` name no test.
AUTHORIZED_CHANGE = re.compile(r"""(?: `?[^\s:`]+\.py`?\s*(?:::)?\s*`?(?![^\s`]*\*)(?:test_|Test[A-Z])
                                     | `?[^\s:`]+\.(?!py\b)\w+`?(?:\s*(?:::|>)\s*(?![*—–-])\S | \s+["“'`]\w[^"”'`]*["”'`]) )
                                   .*?\s[—–-]\s+\S""", re.X)
SUITE = re.compile(r"(?:back-?end|front-?end|unit|integration|e2e|screen checks|pytest|vitest|playwright)\b")


def slices(plan):
    """[(name, [(label, text)])] of the `### S<k>` headings; a field is a line that starts with `**Label:**`.

    When the Stories line is a bullet, the other fields are bullets at the margin too. A suite name right after a
    `**Tests:**` or `**Existing tests:**` line that has nothing under it divides that block: its text gets the
    block's label, and so do the suites after it. Anywhere else a suite name is a field, such as build steps.
    """
    out = []
    for m in re.finditer(r"^###\s+(S\d+)\b.*$", plan, re.M):
        end = re.search(r"^#{1,3}\s", plan[m.end():], re.M)
        body = plan[m.end():m.end() + end.start()] if end else plan[m.end():]
        bullet = r"[-*][ \t]+" if re.search(r"^[-*][ \t]+\*\*(?:Stories|IDs|REQ IDs)\b", body, re.M | re.I) else ""
        parts = re.split(r"^" + bullet + r"\*\*([^*\n]+)\*\*:?", body, flags=re.M)
        fields, divided = [], None
        for label, text in zip(parts[1::2], parts[2::2]):
            label = label.strip().rstrip(":").lower()
            if not SUITE.match(label):
                divided = None
            elif not divided and fields and "tests" in fields[-1][0] and not fields[-1][1].strip():
                divided = fields.pop()[0]
            if divided:
                label, text = divided, re.sub(r"\A[ \t]*(?:`[^`\n]*`|\([^)\n]*\))?:?[ \t]*$", "", text, flags=re.M)
            fields.append((label, text))
        out.append((m.group(1), fields))
    return out


def authorizes(text):
    """True for `None` alone, or for a list whose every item names a test file, a test and a reason."""
    text = re.sub(r"\n[ \t]*(?:-{3,}|\*{3,}|_{3,})\s*$", "", text)  # a rule between slices
    intro, *items = re.split(r"^[ \t]*(?:[-*]|\d+\.)[ \t]+", text, flags=re.M)
    if not items:
        return bool(re.fullmatch(r"None\.?", intro.strip(" \t\n`"), re.I))
    # A paragraph after an item is outside the list, so it would authorize something the list does not name.
    return not intro.strip() and all(
        not re.search(r"\n[ \t]*\n", i.strip()) and AUTHORIZED_CHANGE.match(" ".join(i.replace("**", "").split()))
        for i in items)


def screen_name(text):
    """`Halls` for `**Halls** (`/halls`; santa)`."""
    return re.sub(r"[*`]", "", text).partition("(")[0].strip().lower()


def ux_screens():
    return [s.partition("(")[0].strip() for s in re.findall(r"^##\s+Screen:(.*)$", read_doc(UX) or "", re.M)]


def screen_rows(plan):
    """First-column names of every table whose header starts with `| Screen |`."""
    rows, in_table = set(), False
    for line in plan.splitlines():
        if re.match(r"^\|\s*Screen\s*\|", line, re.I):
            in_table = True
        elif in_table and line.startswith("|"):
            rows.add(screen_name(line.split("|")[1]))
        else:
            in_table = False
    return rows


def gate_plan(args):
    ids, plan, spec = targets(args), read_doc(PLAN), spec_sections()
    for rel, text in ((PLAN, plan), (SPEC, spec)):
        if text is None:
            return finish("plan", [rel + " not found"], "")
    required = [i for i in ids if i not in skipped(spec)]
    found, gaps = slices(plan), []
    if not found:
        gaps.append("no `### S<k>` slices")
    in_slice, in_test = set(), set()
    for name, fields in found:
        stories, tests, existing = set(), None, []
        for label, text in fields:
            if label in ("stories", "ids", "req ids"):
                stories |= set(ID_RE.findall(text.partition("\n")[0]))
            elif re.match(r"(?:new )?tests\b", label):
                tests = (tests or "") + text
            elif label == "existing tests":
                existing.append(text)
        if not stories:
            gaps.append(name + " has no **Stories:** line with an ID")
        if tests is None:
            gaps.append(name + " has no **Tests:** block")
        if not existing:
            gaps.append(name + " has no **Existing tests:** block")
        elif not all(authorizes(text) for text in existing):
            gaps.append("{} {}".format(name, EXISTING_TESTS))
        in_slice |= stories
        in_test |= stories & set(ID_RE.findall(tests or ""))
    no_slice = [i for i in required if i not in in_slice]
    no_test = [i for i in required if i in in_slice and i not in in_test]
    if no_slice:
        gaps.append("no slice for " + ", ".join(no_slice))
    if no_test:
        gaps.append("no test in its own slice names " + ", ".join(no_test))
    rows, screens = screen_rows(plan), ux_screens()
    unchecked = [s for s in screens if screen_name(s) not in rows]
    if unchecked:
        gaps.append("no `| Screen |` table row for " + ", ".join(unchecked))
    return finish("plan", gaps, "{} slices; {} targets mapped to a slice and a test; {} screens checked".format(
        len(found), len(required), len(screens)))


# --- review --------------------------------------------------------------------------------

def gate_review(args):
    text = read(args.file)  # a relative path is taken from the repo root
    if text is None:
        print("gates: review MALFORMED: {} not found".format(args.file))
        return 2
    problems = []
    first = text.lstrip().splitlines()[0] if text.strip() else ""
    m = re.match(r"open:\s*H=(\d+)\s+M=(\d+)\s+L=(\d+)\s*$", first)
    if not m:
        problems.append("first line is not `open: H=<n> M=<n> L=<n>`")
    found, seen = {}, set()
    for sev in ("High", "Medium", "Low"):
        body = section(text, r"^#{2,3}\s+%s\b.*$" % sev) or ""
        heads = list(re.finditer(r"^(?:#{3,5}\s+|\*\*)(F-\d+)\b.*$", body, re.M))
        found[sev] = []
        for k, h in enumerate(heads):
            fid = h.group(1)
            if fid in seen:
                problems.append(fid + " listed twice")
            seen.add(fid)
            found[sev].append(fid)
            chunk = body[h.end():heads[k + 1].start() if k + 1 < len(heads) else len(body)]
            if not re.search(r"basis\b", h.group(0) + chunk, re.I):
                problems.append(fid + " has no Basis")
    if m:
        for sev, n in zip(("High", "Medium", "Low"), m.groups()):
            if int(n) != len(found[sev]):
                problems.append("first line says {}={} but {} {} findings are listed".format(
                    sev[0], n, len(found[sev]), sev))
    if problems:
        print("gates: review MALFORMED: " + "; ".join(problems))
        return 2
    fix = found["High"] + found["Medium"]
    counts = "open H={} M={} L={}".format(*(len(found[s]) for s in ("High", "Medium", "Low")))
    if fix:
        print("gates: review FIX: {}; fix {}".format(counts, ",".join(fix)))
        return 1
    print("gates: review GREEN: {}; no High or Medium open".format(counts))
    return 0


# --- deliver -------------------------------------------------------------------------------

README_SECTIONS = ("quick start", "tests", "configuration", "architecture", "api", "troubleshooting")
TRACE_COLUMNS = ("Story", "Requirements", "Implementation", "Dev Tests", "QA Tests", "Status", "Notes")
STATUSES = ("done", "partial", "missing", "blocked", "skipped")


def table_rows(text):
    """Cells of every table line, without links, bold and code marks; an escaped `\\|` stays inside its cell."""
    return [[re.sub(r"\[([^\]]*)\]\([^)]*\)|[*`]", r"\1", c).strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
            for line in text.splitlines() if line.lstrip().startswith("|")]


def readme_gaps(readme):
    heads = [h.lower() for h in re.findall(r"^##\s+(.+)$", readme, re.M)]
    absent = [s for s in README_SECTIONS if not any(re.search(r"\b%s\b" % s, h) for h in heads)]
    return ["{} has no section for {}".format(README, ", ".join(absent))] if absent else []


def trace_gaps(trace, ids):
    """One valid row per target; rows of other stories and of older ID schemes are not checked."""
    rows, gaps = {}, []
    for cells in table_rows(trace):
        rows.setdefault(cells[0] if cells else "", []).append(cells)
    missing = [i for i in ids if i not in rows]
    if missing:
        gaps.append("no row in {} for {}".format(TRACE, ", ".join(missing)))
    for i in ids:
        if i not in rows:
            continue
        row = dict(zip(TRACE_COLUMNS, rows[i][0]))
        if len(rows[i]) > 1:
            gaps.append("{}: {} has {} rows".format(TRACE, i, len(rows[i])))
        elif len(rows[i][0]) != len(TRACE_COLUMNS):
            gaps.append("{}: {} has {} cells, not {}".format(TRACE, i, len(rows[i][0]), len(TRACE_COLUMNS)))
        else:
            if row["Status"].lower() not in STATUSES:
                gaps.append("{}: {} has status `{}`, not {}".format(TRACE, i, row["Status"], "/".join(STATUSES)))
            if not row["Requirements"].strip("—–- "):
                gaps.append("{}: {} has no Requirements".format(TRACE, i))
    return gaps


def report_gaps(report):
    """Rows whose status is pending; a table without a status, state or result column is checked in every cell."""
    pending, columns = [], None
    for line in report.splitlines():
        if not line.lstrip().startswith("|"):
            columns = None  # the table, if any, ended
            continue
        cells = table_rows(line)[0]
        if columns is None:
            columns = [k for k, c in enumerate(cells) if re.search(r"\b(?:status|state|result)\b", c, re.I)]
        if any(re.search(r"\bpending\b", c, re.I) for k, c in enumerate(cells) if k in columns or not columns):
            pending.append(cells[0])
    return ["{} rows still pending: {}".format(REPORT, ", ".join(pending))] if pending else []


def coverage_gaps(tests, required):
    """The report of the last verify run is green and covers this run's targets, not an earlier run's."""
    status = re.search(r"^status: \*\*(\w+)\*\*", tests, re.M)
    if not status or status.group(1) != "green":
        return [TEST_REPORT + " is not green"]
    passing = {cells[0] for cells in table_rows(section(tests, r"^## Coverage by ID\b.*$") or "")
               if any(c.isdigit() and int(c) for c in cells[1:4])}  # pytest, Vitest, Playwright
    untested = [i for i in required if i not in passing]
    return ["no passing test in {} for {}".format(TEST_REPORT, ", ".join(untested))] if untested else []


def gate_deliver(args):
    ids, gaps = targets(args), []
    built = [i for i in ids if i not in skipped(spec_sections())]
    for rel, check in ((README, readme_gaps), (TRACE, lambda text: trace_gaps(text, ids)), (REPORT, report_gaps),
                       (TEST_REPORT, lambda text: coverage_gaps(text, built))):
        text = read_doc(rel)
        gaps += [rel + " not found"] if text is None else check(text)
    return finish("deliver", gaps, "README sections, {} traceability rows, final report, verify green".format(len(ids)))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd")
    for name in ("spec", "plan", "deliver"):
        sub.add_parser(name).add_argument("--ids", metavar="CSV", help="this run's targets; default: output/targets.txt")
    sub.add_parser("review").add_argument("file")
    args = p.parse_args()
    if not args.cmd:
        p.print_help()
        return 2
    try:
        return {"spec": gate_spec, "plan": gate_plan, "review": gate_review, "deliver": gate_deliver}[args.cmd](args)
    except CannotRun as exc:
        print("gates: {} cannot run: {}".format(args.cmd, exc))
        return 2


if __name__ == "__main__":
    sys.exit(main())
