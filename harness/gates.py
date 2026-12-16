"""Scripted phase gates for /entry: each subcommand checks the files one phase wrote.

Stdlib only, Python 3.9-safe (runs under the system python3). The orchestrator runs these instead
of judging a gate by reading; it still reads a DONE_WITH_CONCERNS report before the gate.

    python3 harness/gates.py spec [--change N]     # spec phase (step 2, C2)
    python3 harness/gates.py plan [--change N]     # plan phase (step 3, C3)
    python3 harness/gates.py review FILE           # a review or re-check file (step 5, C5)
    python3 harness/gates.py deliver [--change N]  # deliver phase (step 6, C6)

spec: `req_diff.py check-spec` passes; every skipped section names a D-n that DECISIONS.md holds;
      domain.md exists; ux.md has a Tokens section naming every token in output/spec/tokens.json
      and at least one `## Screen:` section. With --change: the change file ends with `## Impact`,
      which names every ID the change file lists, and each of those IDs' sections has `**Change:** N`.
plan: every `### S<k>` (or, with --change, `### C<N>.<k>`) slice has a `**REQ IDs:**` line and a
      tests list; every ID that must be built (not skipped or removed; with --change, every Impact
      ID) is in a slice's REQ IDs and in that slice's tests; the first full-run slice is the
      skeleton; every ux.md `## Screen:` section has a row in a `| Screen |` table.
review: the first line is `open: H=<n> M=<n> L=<n>` and matches the `F-<k>` finding headings under the
      High, Medium and Low headings (## or ###); every such finding has a Basis line.
      Exit 0: no open High or Medium. Exit 1: prints the open High and Medium IDs to fix.
deliver: app/README.md has the documentation skill's sections; traceability.md gives every current
      REQ ID one status out of done / partial / missing / blocked / skipped; REPORT.md exists with no
      `pending` row (with --change: a `## Change N` section); the last verify run is green.

Exit codes: 0 green, 1 red (gaps listed; for review: findings to fix), 2 cannot run or, for
review, a malformed file. Prints one status line.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import req_diff  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
SPEC_DIR = os.path.join(OUT, "spec")
ID_RE = req_diff.ID_RE
README_SECTIONS = ("quick start", "demo roles", "tests", "configuration", "architecture", "api", "troubleshooting")
STATUSES = ("done", "partial", "missing", "blocked", "skipped")


def read(rel):
    path = os.path.join(ROOT, rel)
    return open(path, encoding="utf-8").read() if os.path.exists(path) else None


def section(text, heading_re):
    """Body of the first heading matching heading_re, up to the next heading of the same or higher level."""
    m = re.search(heading_re, text, re.M)
    if not m:
        return None
    level = len(re.match(r"#+", m.group(0)).group(0))
    rest = text[m.end():]
    end = re.search(r"^#{1,%d}\s" % level, rest, re.M)
    return rest[:end.start()] if end else rest


def id_sort(ids):
    return sorted(ids, key=req_diff.id_key)


def finish(name, gaps, ok_note):
    if gaps:
        print("gates: {} RED: {}".format(name, "; ".join(gaps)))
        return 1
    print("gates: {} GREEN: {}".format(name, ok_note))
    return 0


def status_of(body):
    m = re.search(r"Status:\**\s*(\w+)", body)
    return m.group(1).lower() if m else ""


def change_ids(n):
    """IDs listed in the change file (added, changed, removed), and the IDs its Impact section names."""
    text = read("output/changes/change-{}.md".format(n))
    if text is None:
        return None, None
    head, _, impact = text.partition("\n## Impact")
    listed = set(re.findall(r"^###\s+(" + req_diff.ID + r")\b", head, re.M))
    return listed, (set(ID_RE.findall(impact)) if impact else None)


# --- spec ----------------------------------------------------------------------------------

def gate_spec(args):
    if not os.path.exists(req_diff.SPEC):
        print("gates: spec RED: output/spec/requirements.md not found")
        return 1
    ids, spec, gaps = req_diff.spec_gaps()
    decisions = read("output/DECISIONS.md") or ""
    for i, body in sorted(spec.items()):
        if status_of(body) == "skipped":
            dn = re.findall(r"\bD-(\d+)\b", body)
            if not dn:
                gaps.append(i + " skipped without a D-n")
            for n in dn:
                if not re.search(r"^[\s|*-]*D-%s\b" % n, decisions, re.M):
                    gaps.append("{} cites D-{}, which DECISIONS.md does not hold".format(i, n))
    if not (read("output/spec/domain.md") or "").strip():
        gaps.append("domain.md missing or empty")
    ux = read("output/spec/ux.md")
    if not (ux or "").strip():
        gaps.append("ux.md missing or empty")
    else:
        tokens_section = section(ux, r"^##\s+Tokens\b.*$")
        if tokens_section is None:
            gaps.append("ux.md has no `## Tokens` section")
        tokens = read("output/spec/tokens.json")
        if tokens and tokens_section is not None:
            absent = [t for t in json.loads(tokens)["tokens"] if t not in tokens_section]
            if absent:
                gaps.append("ux.md Tokens leaves out prototype tokens: " + ", ".join(absent))
        if not re.search(r"^##\s+Screen:", ux, re.M):
            gaps.append("ux.md has no `## Screen:` sections")
    if args.change:
        listed, impact = change_ids(args.change)
        if listed is None:
            gaps.append("output/changes/change-{}.md not found".format(args.change))
        elif impact is None:
            gaps.append("change file has no `## Impact` section")
        else:
            missing = listed - impact
            if missing:
                gaps.append("Impact leaves out " + ", ".join(id_sort(missing)))
            unmarked = [i for i in id_sort(impact & set(spec))
                        if not re.search(r"\*\*Change:\*\*\s*%s\b" % args.change, spec[i])]
            if unmarked:
                gaps.append("no `**Change:** {}` line in ".format(args.change) + ", ".join(unmarked))
    return finish("spec", gaps, "{} REQ IDs have sections; domain.md and ux.md complete".format(len(ids)))


# --- plan ----------------------------------------------------------------------------------

def slices(text, pattern):
    """{name: (title, body)} for `### <name> <title>` headings whose name matches pattern."""
    out = {}
    heads = list(re.finditer(r"^###\s+(%s)\b(.*)$" % pattern, text, re.M))
    for k, m in enumerate(heads):
        end = heads[k + 1].start() if k + 1 < len(heads) else len(text)
        body = text[m.end():end]
        stop = re.search(r"^#{1,3}\s", body, re.M)
        out[m.group(1)] = (m.group(2).strip(), body[:stop.start()] if stop else body)
    return out


def slice_parts(body):
    """(IDs on the REQ IDs line, text of the tests lists) of one slice."""
    req = re.search(r"^\*\*REQ IDs:\*\*(.*)$", body, re.M)
    tests = re.search(r"^\*\*(?:New )?[Tt]ests\b", body, re.M)
    return (set(ID_RE.findall(req.group(1))) if req else None,
            body[tests.start():] if tests else None)


def ux_screens():
    """Names of the `## Screen: <name> (...)` sections; screens that are not built have none."""
    return re.findall(r"^##\s+Screen:\s*([^(\n]+?)\s*(?:\(|$)", read("output/spec/ux.md") or "", re.M)


def screen_rows(plan):
    """First-column cells of every table whose header starts with `| Screen |`."""
    rows, in_table = [], False
    for line in plan.splitlines():
        if re.match(r"^\|\s*Screen\s*\|", line, re.I):
            in_table = True
            continue
        if in_table and line.startswith("|"):
            cell = line.strip("|").split("|")[0].strip()
            if cell and not set(cell) <= set("-: "):
                rows.append(cell.lower())
        else:
            in_table = False
    return rows


def gate_plan(args):
    plan = read("output/plan.md")
    if plan is None:
        print("gates: plan RED: output/plan.md not found")
        return 1
    if not os.path.exists(req_diff.SPEC):
        print("gates: plan RED: output/spec/requirements.md not found")
        return 1
    spec = req_diff.spec_sections()
    gaps = []
    if args.change:
        body = section(plan, r"^##\s+Change %s\b.*$" % args.change)
        if body is None:
            print("gates: plan RED: no `## Change {}` section in plan.md".format(args.change))
            return 1
        found = slices("\n" + body, r"C%s\.\d+" % args.change)
        _, impact = change_ids(args.change)
        if not impact:
            gaps.append("change file has no Impact IDs")
        required = set(impact or ())
    else:
        found = slices(plan, r"S\d+")
        required = {i for i, b in spec.items() if status_of(b) not in ("skipped", "removed")}
        if found:
            first_name = sorted(found, key=lambda s: int(s[1:]))[0]
            if "skeleton" not in found[first_name][0].lower():
                gaps.append("first slice {} is not the skeleton".format(first_name))
    if not found:
        gaps.append("no slices")
    covered_slice, covered_test = set(), set()
    for name, (_, body) in found.items():
        req, tests = slice_parts(body)
        if req is None:
            gaps.append(name + " has no **REQ IDs:** line")
            continue
        if tests is None:
            gaps.append(name + " has no tests list")
            continue
        covered_slice |= req
        covered_test |= req & set(ID_RE.findall(tests))
    no_slice = required - covered_slice
    no_test = (required & covered_slice) - covered_test
    if no_slice:
        gaps.append("no slice for " + ", ".join(id_sort(no_slice)))
    if no_test:
        gaps.append("no planned test names " + ", ".join(id_sort(no_test)))
    rows = screen_rows(plan)
    unchecked = [s for s in ux_screens() if not any(s.lower() in r for r in rows)]
    if unchecked:
        gaps.append("no screen-check row for " + ", ".join(unchecked))
    return finish("plan", gaps, "{} slices; {} IDs mapped to a slice and a test; {} screens checked".format(
        len(found), len(required), len(ux_screens())))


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

def gate_deliver(args):
    gaps = []
    readme = read("app/README.md")
    if readme is None:
        gaps.append("app/README.md not found")
    else:
        heads = [h.lower() for h in re.findall(r"^##\s+(.+)$", readme, re.M)]
        absent = [s for s in README_SECTIONS if not any(s in h for h in heads)]
        if absent:
            gaps.append("README has no section for " + ", ".join(absent))
    trace = read("output/traceability.md")
    if trace is None:
        gaps.append("output/traceability.md not found")
    else:
        current = set(req_diff.read_inputs(req_diff.Disk())["rows"])
        rows = {}
        for line in trace.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if line.startswith("|") and cells and ID_RE.fullmatch(cells[0]):
                rows.setdefault(cells[0], []).append([c.lower() for c in cells[1:]])
        missing = current - set(rows)
        if missing:
            gaps.append("traceability has no row for " + ", ".join(id_sort(missing)))
        bad = [i for i in id_sort(set(rows) & current)
               if sum(1 for c in rows[i][0] if c in STATUSES) != 1]
        if bad:
            gaps.append("no single status cell (done/partial/missing/blocked/skipped) for " + ", ".join(bad))
        dup = [i for i in id_sort(rows) if len(rows[i]) > 1]
        if dup:
            gaps.append("more than one row for " + ", ".join(dup))
    report = read("output/REPORT.md")
    if report is None:
        gaps.append("output/REPORT.md not found")
    else:
        pending = [l.split("|")[1].strip() for l in report.splitlines()
                   if l.startswith("|") and re.search(r"\bpending\b", l, re.I) and l.count("|") > 2]
        if pending:
            gaps.append("REPORT.md rows still pending: " + ", ".join(pending))
        if args.change and not re.search(r"^##\s+Change %s\b" % args.change, report, re.M):
            gaps.append("REPORT.md has no `## Change {}` section".format(args.change))
    test_report = read("output/test-report.md") or ""
    if "status: **green**" not in test_report:
        gaps.append("the last verify run (output/test-report.md) is not green")
    return finish("deliver", gaps, "README sections, traceability for every REQ ID, final report, verify green")


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd")
    for name in ("spec", "plan", "deliver"):
        sub.add_parser(name).add_argument("--change", type=int, metavar="N")
    sub.add_parser("review").add_argument("file")
    args = p.parse_args()
    if not args.cmd:
        p.print_help()
        return 2
    if not os.path.isdir(req_diff.INPUT_ROOT):
        print("gates: cannot run: input folder {} not found (set HARNESS_INPUT)".format(req_diff.INPUT_ROOT))
        return 2
    return {"spec": gate_spec, "plan": gate_plan, "review": gate_review, "deliver": gate_deliver}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
