#!/usr/bin/env python3
"""Structure check for a way-of skill built by tradecraft.

Usage: python3 check.py <skill folder>

Prints one line per check: PASS, WARN or FAIL. Exits 1 if any FAIL.
"""
import re
import sys
from pathlib import Path

MAX_WORDS = 1500
REQUIRED = ["Ask first", "Moves", "Off the main job", "Reply"]
# Words that must not appear in the reply template the user sees.
REPLY_BANNED = [
    r"\bsources?\b", r"\bevidence\b", r"\bcit(e|es|ed|ation|ations)\b",
    r"\bthe record\b", r"behind any point", r"ask me why", r"run tradecraft",
]
# Lines that caused faults in earlier builds, banned anywhere in SKILL.md.
SKILL_BANNED = [r"run tradecraft again", r"behind any point"]
USER_PATH = re.compile(r"(/Users/[^/\s]+|/home/[^/\s]+|[A-Za-z]:\\\\Users\\\\)")
TEXT_SUFFIXES = {".md", ".txt", ".py", ".js", ".json", ".yaml", ".yml", ".html", ".sh"}


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip().strip('"')
    return fields, text[m.end():]


def sections(body):
    """Map each '## ' heading to its text."""
    out, name, buf = {}, None, []
    for line in body.splitlines():
        if line.startswith("## "):
            if name is not None:
                out[name] = "\n".join(buf)
            name, buf = line[3:].strip(), []
        elif name is not None:
            buf.append(line)
    if name is not None:
        out[name] = "\n".join(buf)
    return out


def check(folder):
    folder = Path(folder)
    results = []

    def add(level, rule, msg):
        results.append((level, rule, msg))

    skill = folder / "SKILL.md"
    if not skill.is_file():
        add("FAIL", "S1", "SKILL.md is missing")
        return results
    text = skill.read_text(encoding="utf-8")
    fm, body = frontmatter(text)

    # S1 frontmatter
    if fm is None:
        add("FAIL", "S1", "SKILL.md has no frontmatter")
    else:
        name = fm.get("name", "")
        if not re.fullmatch(r"way-of-[a-z0-9]+(-[a-z0-9]+)*", name):
            add("FAIL", "S1", f"name must be way-of-<slug>, got {name!r}")
        elif name != folder.resolve().name:
            add("WARN", "S1", f"name {name!r} differs from the folder name {folder.resolve().name!r}")
        if not fm.get("description"):
            add("FAIL", "S1", "description is missing")
        elif len(fm["description"]) > 1024:
            add("FAIL", "S1", "description is longer than 1024 characters")
    if "{{" in text:
        add("FAIL", "S1", "SKILL.md still holds a {{placeholder}}")

    # S2 length
    words = len(re.findall(r"\S+", body))
    if words > MAX_WORDS:
        add("FAIL", "S2", f"SKILL.md has {words} words, more than {MAX_WORDS}")
    else:
        add("PASS", "S2", f"SKILL.md has {words} words")

    # S3 sections
    secs = sections(body)
    missing = [h for h in REQUIRED if h not in secs]
    if missing:
        add("FAIL", "S3", "missing sections: " + ", ".join(missing))
    else:
        add("PASS", "S3", "all required sections present")

    # S4 moves count
    if "Moves" in secs:
        n = len(re.findall(r"^\s*[-*] ", secs["Moves"], re.M))
        if n < 5:
            add("WARN", "S4", f"Moves has {n} items; aim for 5 to 12")
        elif n > 12:
            add("WARN", "S4", f"Moves has {n} items; aim for 5 to 12")
        else:
            add("PASS", "S4", f"Moves has {n} items")

    # S5 reply template
    if "Reply" in secs:
        blocks = re.findall(r"```[^\n]*\n(.*?)```", secs["Reply"], re.S)
        if not blocks:
            add("FAIL", "S5", "Reply has no fenced reply template")
        else:
            tpl = "\n".join(blocks)
            hits = [p for p in REPLY_BANNED if re.search(p, tpl, re.I)]
            if hits:
                add("FAIL", "S5", "reply template talks about sources: " + ", ".join(hits))
            else:
                add("PASS", "S5", "reply template has no source talk")
            if re.search(r"<the (whole |full )?[\w ]*file\b[^>]*>|<the (whole |full )?(piece|tool|html)[^>]*>", tpl, re.I):
                add("FAIL", "S5", "reply template pastes the piece again; name the saved file instead")
            tw = len(re.findall(r"\S+", tpl))
            if tw > 150:
                add("WARN", "S5", f"reply template has {tw} words; aim for at most about 150")

    # S6 lines that caused faults before
    for p in SKILL_BANNED:
        if re.search(p, text, re.I):
            add("FAIL", "S6", f"SKILL.md contains a banned line: {p}")

    # S7 sources file
    src = folder / "sources.md"
    if not src.is_file() or not src.read_text(encoding="utf-8").strip():
        add("FAIL", "S7", "sources.md is missing or empty")
    else:
        s = src.read_text(encoding="utf-8")
        if "{{" in s:
            add("FAIL", "S7", "sources.md still holds a {{placeholder}}")
        elif not re.search(r"https?://|\b[\w-]+\.(md|txt|pdf|html|docx?)\b", s):
            add("WARN", "S7", "sources.md names no URL or file")
        else:
            add("PASS", "S7", "sources.md present")

    # S8 no paths from the user's computer
    for f in sorted(folder.rglob("*")):
        if not f.is_file() or f.suffix not in TEXT_SUFFIXES:
            continue
        if "research" in f.relative_to(folder).parts:
            continue
        m = USER_PATH.search(f.read_text(encoding="utf-8", errors="replace"))
        if m:
            add("FAIL", "S8", f"{f.relative_to(folder)} holds a path from a computer: {m.group(0)}")

    return results


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    results = check(argv[1])
    for level, rule, msg in results:
        print(f"{level} {rule}: {msg}")
    return 1 if any(r[0] == "FAIL" for r in results) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
