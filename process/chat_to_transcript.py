"""Turn raw page captures of chat conversations into one markdown transcript file.

Usage: python raw_to_md.py manifest.json out.md
manifest.json: {"title": ..., "intro": ..., "sessions": [{"key","heading","url","raw","date"}]}
The words of every message are copied unchanged; only layout is added.
"""
import json, re, sys, pathlib

man = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
out = [f"# {man['title']}", "", man["intro"], ""]
out.append("Contents:")
for i, s in enumerate(man["sessions"], 1):
    out.append(f"{i}. {s['heading']} (session `{s['key']}`)")
out += ["", "---", ""]

TIME = re.compile(r"\n(\d\d:\d\d)\n([A-Z]{2,3})\n")
stats = []
for i, s in enumerate(man["sessions"], 1):
    raw = pathlib.Path(s["raw"]).read_text(encoding="utf-8").replace("\r\n", "\n")
    body = raw[len("How this chat works"):]
    end = body.rfind("\nMessage to North Pole Enterprises")
    tail = body[end:].strip().split("\n") if end != -1 else []
    if end != -1:
        body = body[:end]
    chunks = body.split("\nCC\nCandy Cane Crew:\n")[1:]
    out.append(f"## {i}. {s['heading']}")
    out.append("")
    out.append(f"- Session `{s['key']}`, {s['date']}. Conversation: {s['url']}")
    out.append(f"- Answer `T01` is the reply to `Q1` below. Times are Kyiv time as the chat shows them.")
    if tail:
        out.append(f"- Chat counter at capture: {tail[1] if len(tail) > 1 else ''}")
    out.append("")
    n = 0
    for c in chunks:
        m = TIME.search("\n" + c)
        if not m:
            raise SystemExit(f"{s['key']}: cannot find the question time in chunk: {c[:80]!r}")
        q = ("\n" + c)[: m.start()].strip("\n")
        qtime = m.group(1)
        rest = ("\n" + c)[m.end():]
        m2 = re.search(r"\n(\d\d:\d\d)\s*$", rest)
        if not m2:
            raise SystemExit(f"{s['key']}: cannot find the answer time in chunk: {rest[-80:]!r}")
        ans = rest[: m2.start()].strip("\n")
        atime = m2.group(1)
        n += 1
        qlines = q.split("\n")
        out.append(f"**Q{n} (CCC, {qtime}):** " + "  \n".join(qlines))
        out.append("")
        for line in ans.split("\n"):
            out.append(("> " + line) if line else ">")
        out.append(">")
        out.append(f"> ({atime})")
        out.append("")
    stats.append((s["key"], n))
    out += ["---", ""]

pathlib.Path(sys.argv[2]).write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8", newline="\n")
for k, n in stats:
    print(k, n, "answers")
