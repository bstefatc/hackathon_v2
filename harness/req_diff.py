"""Record what the spec was written from, and find what has changed in the inputs since.

The baseline (output/inputs-baseline.json) holds every requirement row's text, the text of every
other section of the requirement file (docs/requirements.md), and a SHA-256 for every other input file. /entry
writes it at the spec gate; `/entry change` diffs against it. Stdlib only, Python 3.9-safe.

    python3 harness/req_diff.py ids                  # REQ IDs in docs/requirements.md, one line
    python3 harness/req_diff.py snapshot             # write the baseline from the inputs as they are now
    python3 harness/req_diff.py snapshot --at REV    # ... from a git revision of the input repo
    python3 harness/req_diff.py diff                 # write output/changes/change-<n>.md
    python3 harness/req_diff.py diff --since REV     # ... against a git revision instead of the baseline
    python3 harness/req_diff.py check-spec           # every current REQ ID has a spec section

REV is a git revision of the repository that holds the inputs, optionally followed by `:DIR`, the
input root's path inside the repo at that revision (default: where it is now, `docs`). The
inputs are the paths in verify.INPUT_PATHS under that root. Example: `--at 89916e8:docs`.

Exit codes: 0 done (diff: changes found; check-spec: complete), 1 check-spec found gaps,
2 cannot run, 3 diff found no changes. Prints one status line.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from req_ids import ID, ID_RE, id_key  # noqa: E402
from verify import INPUT_PATHS, INPUT_ROOT, REQUIREMENT_FILES  # noqa: E402  (one place names the inputs)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT = os.path.join(ROOT, "output")
BASELINE = os.path.join(OUTPUT, "inputs-baseline.json")
CHANGES = os.path.join(OUTPUT, "changes")
SPEC = os.path.join(OUTPUT, "spec", "requirements.md")
ROW_RE = re.compile(r"^\|\s*(" + ID + r")\s*\|", re.M)
IGNORED = {".DS_Store"}


def die(msg):
    print("req_diff: cannot run: " + msg)
    sys.exit(2)


# --- reading the inputs, from disk or from git ---------------------------------------------

class Disk:
    label = "files"

    def files(self):
        out = []
        for top in INPUT_PATHS:
            path = os.path.join(INPUT_ROOT, top)
            if os.path.isfile(path):
                out.append(top)
                continue
            for dirpath, dirnames, filenames in os.walk(path):
                dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
                for f in sorted(filenames):
                    if f not in IGNORED:
                        out.append(os.path.relpath(os.path.join(dirpath, f), INPUT_ROOT))
        return out

    def read(self, rel):
        with open(os.path.join(INPUT_ROOT, rel), "rb") as fh:
            return fh.read()


class Git:
    def __init__(self, spec):
        rev, _, sub = spec.partition(":")
        top = git(["rev-parse", "--show-toplevel"], INPUT_ROOT if os.path.isdir(INPUT_ROOT) else ROOT).decode().strip()
        if not sub:
            sub = os.path.relpath(os.path.realpath(INPUT_ROOT), os.path.realpath(top))
        self.top, self.rev, self.sub = top, rev, sub.strip("/")
        self.label = "git {}:{}".format(rev, self.sub)

    def files(self):
        paths = ["{}/{}".format(self.sub, p) for p in INPUT_PATHS]
        names = git(["ls-tree", "-r", "--name-only", self.rev, "--"] + paths, self.top).decode().splitlines()
        return [os.path.relpath(n, self.sub) for n in names if os.path.basename(n) not in IGNORED]

    def read(self, rel):
        return git(["show", "{}:{}/{}".format(self.rev, self.sub, rel)], self.top)


def git(args, cwd):
    try:
        return subprocess.run(["git"] + args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              check=True).stdout
    except FileNotFoundError:
        die("git not found")
    except subprocess.CalledProcessError as exc:
        die("git {}: {}".format(" ".join(args), exc.stderr.decode().strip()))


def sections(text):
    """Split a requirement file's non-row text by `## ` heading: {heading: text}."""
    out, head, buf = {}, "(preamble)", []
    for line in text.splitlines():
        if line.startswith("## "):
            out[head] = "\n".join(buf).strip()
            head, buf = line[3:].strip(), []
        elif not ROW_RE.match(line):
            buf.append(line)
    out[head] = "\n".join(buf).strip()
    return {k: v for k, v in out.items() if v}


def read_inputs(src):
    """{"rows": {id: row}, "sections": {"file § heading": text}, "files": {rel: sha256}}."""
    names = src.files()
    missing = [r for r in REQUIREMENT_FILES if r not in names]
    if missing:
        die("no {} in {}".format(", ".join(missing), src.label if src.label != "files" else INPUT_ROOT))
    rows, secs, files = {}, {}, {}
    for rel in names:
        data = src.read(rel)
        if rel in REQUIREMENT_FILES:
            text = data.decode("utf-8")
            for line in text.splitlines():
                m = ROW_RE.match(line)
                if m:
                    rows[m.group(1)] = line.strip()
            for head, body in sections(text).items():
                secs["{} § {}".format(rel, head)] = body
        else:
            files[rel] = hashlib.sha256(data).hexdigest()
    return {"rows": rows, "sections": secs, "files": files}


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# --- commands ------------------------------------------------------------------------------

def cmd_ids(_):
    print(" ".join(sorted(read_inputs(Disk())["rows"], key=id_key)))
    return 0


def cmd_snapshot(args):
    src = Git(args.at) if args.at else Disk()
    data = read_inputs(src)
    data = dict({"taken": now(), "input": INPUT_ROOT, "source": src.label}, **data)
    os.makedirs(OUTPUT, exist_ok=True)
    with open(BASELINE, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1, sort_keys=True)
    print("req_diff: baseline written from {}: {} REQ rows, {} sections, {} files".format(
        src.label, len(data["rows"]), len(data["sections"]), len(data["files"])))
    return 0


def compare(old, new):
    out = {}
    for kind in ("rows", "sections", "files"):
        o, n = old.get(kind, {}), new[kind]
        out[kind] = {
            "added": sorted((k for k in n if k not in o), key=id_key if kind == "rows" else None),
            "changed": sorted((k for k in n if k in o and n[k] != o[k]), key=id_key if kind == "rows" else None),
            "removed": sorted((k for k in o if k not in n), key=id_key if kind == "rows" else None),
        }
    return out


def quote(text):
    return "\n".join("> " + l if l else ">" for l in text.splitlines())


def cmd_diff(args):
    if args.since:
        src = Git(args.since)
        old, base_label = read_inputs(src), src.label
    elif os.path.exists(BASELINE):
        with open(BASELINE, encoding="utf-8") as fh:
            old = json.load(fh)
        base_label = "output/inputs-baseline.json ({}, taken {})".format(old.get("source"), old.get("taken"))
    else:
        die("no output/inputs-baseline.json: pass --since REV[:DIR], or run `snapshot --at REV` first")
    new = read_inputs(Disk())
    d = compare(old, new)
    counts = {k: {s: len(v) for s, v in d[k].items()} for k in d}
    total = sum(sum(c.values()) for c in counts.values())
    summary = "rows +{added} ~{changed} -{removed}".format(**counts["rows"]) + \
        ", sections +{added} ~{changed} -{removed}".format(**counts["sections"]) + \
        ", files +{added} ~{changed} -{removed}".format(**counts["files"])
    if not total:
        print("req_diff: no changes since {}".format(base_label))
        return 3

    os.makedirs(CHANGES, exist_ok=True)
    taken = [re.search(r"change-(\d+)\.md$", p) for p in glob.glob(os.path.join(CHANGES, "change-*.md"))]
    n = 1 + max([int(m.group(1)) for m in taken if m] or [0])
    r = d["rows"]
    lines = [
        "# Change {}".format(n), "",
        "- Baseline: {}".format(base_label),
        "- Inputs now: `{}` under `{}`, read {}".format(", ".join(INPUT_PATHS), INPUT_ROOT, now()),
        "- REQ IDs added: {}".format(", ".join(r["added"]) or "none"),
        "- REQ IDs changed: {}".format(", ".join(r["changed"]) or "none"),
        "- REQ IDs removed: {}".format(", ".join(r["removed"]) or "none"),
        "- Totals: {}".format(summary), "",
        "Every requirement row below is quoted whole: `Was` from the baseline, `Now` from the input",
        "file. Sections and files are listed by name: read their current text under `docs/`.", "",
    ]
    for state, title in (("added", "Added REQ IDs"), ("changed", "Changed REQ IDs"), ("removed", "Removed REQ IDs")):
        if r[state]:
            lines += ["## " + title, ""]
            for i in r[state]:
                lines += ["### " + i, ""]
                if state != "added":
                    lines += ["Was:", "", quote(old["rows"][i]), ""]
                if state != "removed":
                    lines += ["Now:", "", quote(new["rows"][i]), ""]
    s, f = d["sections"], d["files"]
    if any(s.values()):
        lines += ["## Requirement-file sections (text outside the REQ rows)", ""]
        lines += ["- {} ({})".format(k, state) for state in ("added", "changed", "removed") for k in s[state]]
        lines += [""]
    if any(f.values()):
        lines += ["## Other input files", ""]
        lines += ["- `{}` ({})".format(k, state) for state in ("added", "changed", "removed") for k in f[state]]
        lines += [""]
    path = os.path.join(CHANGES, "change-{}.md".format(n))
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print("req_diff: change {} written to {}: {}".format(n, os.path.relpath(path, ROOT), summary))
    return 0


def spec_sections():
    """`## ID` sections of output/spec/requirements.md: {ID: body}."""
    text = open(SPEC, encoding="utf-8").read()
    parts = re.split(r"^##\s+(" + ID + r")\b.*$", text, flags=re.M)
    return {parts[i]: parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def spec_gaps():
    """(current IDs, spec sections, gaps) for the spec gate; harness/gates.py reuses it."""
    ids = set(read_inputs(Disk())["rows"])
    spec = spec_sections()
    gaps = []
    for i in sorted(ids, key=id_key):
        body = spec.get(i)
        if body is None:
            gaps.append(i + " no section")
        elif not re.search(r"skipped|removed", body, re.I):
            low = body.lower()
            if "acceptance" not in low:
                gaps.append(i + " no acceptance criteria")
            if "edge case" not in low:
                gaps.append(i + " no edge cases")
    for i in sorted(set(spec) - ids, key=id_key):
        if not re.search(r"removed", spec[i], re.I):
            gaps.append(i + " not in the inputs but not marked removed")
    return ids, spec, gaps


def cmd_check_spec(_):
    """Every REQ ID in the inputs has a `## ID` spec section; a section that isn't skipped or
    removed names acceptance criteria and edge cases. Spec sections for IDs no longer in the
    inputs must say `removed`."""
    if not os.path.exists(SPEC):
        die("no output/spec/requirements.md")
    ids, _, gaps = spec_gaps()
    if gaps:
        print("req_diff: spec RED: " + "; ".join(gaps))
        return 1
    print("req_diff: spec GREEN: {} REQ IDs have sections".format(len(ids)))
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("ids")
    s = sub.add_parser("snapshot")
    s.add_argument("--at", metavar="REV[:DIR]")
    d = sub.add_parser("diff")
    d.add_argument("--since", metavar="REV[:DIR]")
    sub.add_parser("check-spec")
    args = p.parse_args()
    if not args.cmd:
        p.print_help()
        return 2
    if not os.path.isdir(INPUT_ROOT) and args.cmd != "snapshot":
        die("input folder {} not found (set HARNESS_INPUT)".format(INPUT_ROOT))
    return {"ids": cmd_ids, "snapshot": cmd_snapshot, "diff": cmd_diff, "check-spec": cmd_check_spec}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
