"""Fill in the `## Budget` section of output/REPORT.md from the run's own record.

Stdlib only, Python 3.9-safe (runs under the system python3). /entry runs it at close.

    python3 harness/budget.py

It reads `output/log.md` (one line per gate: `<phase> | <agent> | <status> | note`), the start
time that harness/preflight.py wrote to `output/logs/env.md`, and each agent's `tier:` (or else
`model:`) from the front matter of `.agents/skills/entry/roles/<agent>.md`, or for an agent of an
older log, `.claude/agents/<agent>.md`. It writes, replacing any earlier Budget section:
elapsed wall time, dispatches per agent and tier, red and blocked gates, fix attempts, and
how often the escalation role (`builder-escalation`, `builder-opus` in older logs) was dispatched. An interactive run cannot see its own spend; a
headless run prints `total_cost_usd` (HARNESS.md, Budget), which goes into the section by hand.

Exit codes: 0 written, 2 cannot run. Prints one status line.
"""
import os
import re
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "output", "log.md")
ENV = os.path.join(ROOT, "output", "logs", "env.md")
REPORT = os.path.join(ROOT, "output", "REPORT.md")
ROLE_DIRS = (os.path.join(ROOT, ".agents", "skills", "entry", "roles"), os.path.join(ROOT, ".claude", "agents"))
ESCALATIONS = ("builder-escalation", "builder-opus")


def tier_of(agent):
    for folder in ROLE_DIRS:
        path = os.path.join(folder, agent + ".md")
        if not os.path.exists(path):
            continue
        front = re.match(r"---\n(.*?)^---", open(path, encoding="utf-8").read(), re.M | re.S)
        for key in ("tier", "model"):
            m = re.search(r"^%s:\s*[\"']?([^\s\"']+)" % key, front.group(1), re.M) if front else None
            if m:
                return m.group(1)
    return "-"


def entries():
    out = []
    for line in open(LOG, encoding="utf-8").read().splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) >= 3 and not line.startswith("`") and cells[2] in ("green", "red", "blocked", "skipped"):
            out.append({"phase": cells[0], "agent": cells[1], "status": cells[2],
                        "note": "|".join(cells[3:]).strip()})
    return out


def started():
    if not os.path.exists(ENV):
        return None
    m = re.search(r"^Started:\s*(\S+)", open(ENV, encoding="utf-8").read(), re.M)
    if not m:
        return None
    try:
        return datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def section(rows):
    now = datetime.now(timezone.utc)
    start = started()
    if start:
        mins = int((now - start).total_seconds() // 60)
        elapsed = "{} h {:02d} min, pauses included (from {} to {})".format(
            mins // 60, mins % 60, start.strftime("%Y-%m-%d %H:%M"), now.strftime("%Y-%m-%d %H:%M UTC"))
    else:
        elapsed = "unknown (no `Started:` line in output/logs/env.md)"
    dispatched = [r for r in rows if r["agent"] != "orchestrator"]
    per_agent = {}
    for r in dispatched:
        per_agent[r["agent"]] = per_agent.get(r["agent"], 0) + 1
    fixes = [r for r in dispatched if "fix" in r["phase"]]
    escalated = [r for r in dispatched if r["agent"] in ESCALATIONS]
    red = [r for r in rows if r["status"] == "red"]
    blocked = [r for r in rows if r["status"] == "blocked"]
    lines = ["## Budget", "",
             "Written by `harness/budget.py` at close. The run has no spend cap; these are the measures.", "",
             "| Measure | Value |", "| --- | --- |",
             "| Wall time | {} |".format(elapsed),
             "| Dispatches | {} |".format(len(dispatched)),
             "| Red gates (each one cost a retry or a fix) | {} |".format(len(red)),
             "| Blocked | {} |".format(len(blocked)),
             "| Fix dispatches | {} |".format(len(fixes)),
             "| Escalation fired | {} |".format(
                 "yes, {} time(s): {}".format(len(escalated), ", ".join(r["phase"] for r in escalated))
                 if escalated else "no"),
             "| Spend | not visible to an interactive run; a headless run's `total_cost_usd` goes here |",
             "", "| Agent | Tier | Dispatches |", "| --- | --- | ---: |"]
    for agent in sorted(per_agent):
        lines.append("| {} | {} | {} |".format(agent, tier_of(agent), per_agent[agent]))
    return "\n".join(lines) + "\n", len(dispatched), len(escalated), elapsed


def main():
    if not os.path.exists(LOG) or not os.path.exists(REPORT):
        print("budget: cannot run: output/log.md or output/REPORT.md not found")
        return 2
    text, n, escalated, elapsed = section(entries())
    report = open(REPORT, encoding="utf-8").read()
    m = re.search(r"^## Budget\b.*?(?=^## |\Z)", report, re.M | re.S)
    report = report[:m.start()] + text + ("\n" + report[m.end():] if m.end() < len(report) else "") if m \
        else report.rstrip("\n") + "\n\n" + text
    with open(REPORT, "w", encoding="utf-8") as fh:
        fh.write(report)
    print("budget: written to output/REPORT.md | {} dispatches | escalations {} | {}".format(n, escalated, elapsed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
