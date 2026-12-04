#!/usr/bin/env python3
"""Check the structure of a produced way-of-<expert> skill.

Usage: python3 check.py <skill_dir>

Prints one line per check: PASS, WARN, FAIL or INFO, the check id, and a message.
FAIL means a broken structure. WARN means a small skill (a count below its aim, or an
empty part): a thin record is never a reason to invent an item. INFO reports a measure
that has no limit yet.
Exit code: 0 when no check fails, 1 when any check fails, 2 on a usage error
or a missing folder.

Python 3.8, standard library only.
"""
import fnmatch
import re
import sys
from collections import namedtuple
from pathlib import Path

Result = namedtuple("Result", ["id", "status", "message"])

TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "way-of" / "SKILL.template.md"

# The labels of the old form. They appear nowhere in SKILL.md, cases.md or a job guide.
OLD_LABELS = ("seen in the work", "only stated", "pattern in the work")
# The line kinds of the old form, each with the line that replaces it.
OLD_LINES = [
    ("Their way", "- Do:"), ("Why", "- In their words:"),
    ("Rule", "- Choose:"), ("Example", "- The work shows:"),
]
# An evidence line, also as a sub-line indented by two spaces.
EVIDENCE = re.compile(r"^(?:  )?- (?:The work shows|In their words):")
WORK_SHOWS = re.compile(r"^(?:  )?- The work shows:")
SOURCE_AT_END = re.compile(r"\([^()]+\)$")
ABSOLUTE = re.compile(r"\b(always|never|every week)\b", re.I)
QUOTED = re.compile(r'"[^"]*"|\u201c[^\u201d]*\u201d')
JOB_HEADINGS = [
    "The job", "Method", "Ask first", "Steps", "Never",
    "Look and sound", "Why and when", "Finished format", "Based on",
]
# A profile move or choice that a job guide holds: one line that points to its home in the guide.
POINTER = re.compile(r'^- In the job guide: `(jobs/[\w.-]+\.md)`, (?:step (\d+)|key choice "([^"]+)"|"(Never)")\s*$')
# The text after an evidence label, anywhere in a line.
EVIDENCE_TEXT = re.compile(r"(?:The work shows|In their words):\s*(.*)$")
# The text of an evidence line, or of a misreading, which holds its evidence inside the line.
EVIDENCE_ITEM = re.compile(r"^(?:\s*- (?:The work shows|In their words):|- (?:People think|An AI assumes)\b.*?The work shows:)\s*(.*)$")
SENTENCE_END = re.compile(r"(?<=[.!?])[\"'\u2019\u201d\]]*\s+(?=[\"'\u2018\u201c\[(]?[A-Z0-9\u00a3$])")
# An evidence sentence shorter than this is too short to be one finding, such as "Not ever."
MIN_SENTENCE_WORDS = 4
CHECKS_PER_JOB = (4, 10)
# Word caps for a built skill. The maintainer sets them after the first build under the one-home rules
# shows the real size. Until then this is None, and check W1 only reports the word counts.
# To set caps, give a dict of file name to the most words, such as
# {"SKILL.md": 2500, "jobs/*.md": 3000}; a pattern matches with fnmatch, from the skill folder.
WORD_CAPS = None
WHY_SENTENCE = "This is the least certain part: it is inferred from outcomes."
SOURCE_HEADINGS = [
    "Research date", "Seen in the work", "Only stated",
    "Dropped practices", "Test result", "Limits",
]
README_HEADINGS = [
    "What this skill does", "How to use it", "One worked example",
    "How it was tested", "Limits", "Install", "Add another job",
]
CASE_LINES = ["Kind", "Situation", "What they did", "What followed", "Use it for", "Source"]
# The three tests of a job, each with the results it can have. "not run" is last.
TEST_LINES = [
    ("True to the evidence", ("pass", "fail", "not run")),
    ("Close to the real work", ("closer", "no difference shown", "further", "not run")),
    ("Usable piece", ("pass", "fail", "cannot tell", "not run")),
]
TESTED = ("pass", "closer", "pass")
JOB_STATUSES = ("tested", "usable, with named caveats", "not proven", "untested")
# The results that leave "usable, with named caveats" open. That label also needs, by both judges
# of test 2, the skill's total strictly above the plain AI's, and in test 3, counting serious faults
# only, the skill's serious losses no more than the plain piece's unshared serious faults, with no
# serious loss "made up" or "changed". The test lines
# record neither the totals nor the losses, so this check cannot tell that label from "not proven"
# here: it accepts either one when test 1 passes, test 2 is "closer" or "no difference shown", and
# test 3 is "pass" or "fail" (all three passing gives "tested").
CAVEATS_OPEN = (("pass",), ("closer", "no difference shown"), ("pass", "fail"))
RESEARCH_FILES = ["log.md", "brief.md", "prior.md", "work-set.md", "differences.md"]


# --- helpers ---------------------------------------------------------------

def read(path):
    """Return the file's text, or "" when it does not exist. Bytes that are not UTF-8 are replaced."""
    try:
        return path.read_bytes().decode("utf-8", errors="replace")
    except OSError:
        return ""


def not_utf8(path):
    """True when the file exists and is not valid UTF-8."""
    try:
        path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        return True
    except OSError:
        pass
    return False


FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
CLOSING_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*$")


def fence_flags(text):
    """Yield (line, fenced) for each line; fenced is True for fence lines and the code between them.

    A fence opened with N backticks or tildes closes only on a line that holds nothing but
    at least N of the same character. A shorter or different fence inside it is content.
    """
    fence = None
    for line in text.split("\n"):
        if fence is None:
            m = FENCE.match(line)
            if m:
                fence = m.group(1)
            yield line, fence is not None
        else:
            m = CLOSING_FENCE.match(line)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                fence = None
            yield line, True


def plain_lines(text):
    """Return the lines of text that are outside fenced code blocks."""
    return [line for line, fenced in fence_flags(text) if not fenced]


def sections(text, level="##"):
    """Return (ordered headings, dict of heading to body) for one heading level.

    The body of a heading runs to the next heading of the same or a higher level.
    A heading line inside a fenced code block is not a heading.
    Only the first section with a given heading is kept in the dict.
    """
    marker = re.compile(r"^(#+) (.*)$")
    headings, bodies = [], {}
    current, lines = None, []
    for line, fenced in fence_flags(text):
        m = None if fenced else marker.match(line)
        if m and len(m.group(1)) <= len(level):
            if current is not None and current not in bodies:
                bodies[current] = "\n".join(lines)
            current, lines = None, []
            if len(m.group(1)) == len(level):
                current = m.group(2).strip()
                headings.append(current)
            continue
        if current is not None:
            lines.append(line)
    if current is not None and current not in bodies:
        bodies[current] = "\n".join(lines)
    return headings, bodies


def items(body):
    """Return the bullet items ("- ...") of a body, outside fenced code."""
    return [line for line in plain_lines(body) if line.startswith("- ")]


def evidence_problems(text):
    """Return (problems, warnings) for the evidence lines, label strings and old line kinds of one file."""
    lines = plain_lines(text)
    problems = []
    labels = sorted(set("({})".format(l) for l in OLD_LABELS if "({})".format(l) in text.lower()))
    if labels:
        problems.append("label string {} found; drop it and give the evidence as '- The work shows:' or "
                        "'- In their words:' evidence lines".format(", ".join(labels)))
    for old, new in OLD_LINES:
        if any(re.match(r"\s*- {}:".format(old), line) for line in lines):
            problems.append("'- {}:' is a line of the old form; write it as a '{}' line".format(old, new))
    evidence = [line for line in lines if EVIDENCE.match(line)]
    bad = [line.strip()[:60] for line in evidence if not SOURCE_AT_END.search(line.rstrip())]
    if bad:
        problems.append("{} evidence line(s) do not end with a source in round brackets, first: '{}'; "
                        "end each with its source, such as (work, year)".format(len(bad), bad[0]))
    warnings = []
    absolute = [line.strip()[:60] for line in evidence
                if WORK_SHOWS.match(line) and ABSOLUTE.search(QUOTED.sub("", SOURCE_AT_END.sub("", line.rstrip())))]
    if absolute:
        warnings.append("{} 'The work shows' line(s) say always, never or every week, first: '{}'; "
                        "give the count out of the pieces studied and the exception instead".format(
                            len(absolute), absolute[0]))
    return problems, warnings


def items_without_evidence(body, pointers=False):
    """Return the bullet items of a body that have no evidence sub-line before the next item.

    With pointers=True, a pointer to a job guide needs none: its evidence lives in the guide.
    """
    missing, current, found = [], None, False
    for line in plain_lines(body):
        if line.startswith("- "):
            if current is not None and not found:
                missing.append(current)
            current, found = line, pointers and bool(POINTER.match(line))
        elif current is not None and EVIDENCE.match(line) and line.startswith("  "):
            found = True
    if current is not None and not found:
        missing.append(current)
    return missing


def in_order(wanted, headings):
    """True when every wanted heading appears in headings, in the given order."""
    pos = -1
    for heading in wanted:
        try:
            pos = headings.index(heading, pos + 1)
        except ValueError:
            return False
    return True


def table_rows(body):
    """Return the data rows of the first markdown table in body, as lists of cells."""
    rows = []
    for line in plain_lines(body):
        line = line.strip()
        if not line.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        rows.append(cells)
    # Drop the header row and the separator row.
    return [r for r in rows[2:] if any(r)]


def job_files(skill_dir):
    """Return the job guides in jobs/, ignoring *-examples.md and *-checks.md."""
    folder = skill_dir / "jobs"
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.glob("*.md")
                  if not p.name.endswith(("-examples.md", "-checks.md")) and not p.name.startswith("."))


def files_in_jobs(skill_dir):
    """Return every file in jobs/, including *-examples.md, but not hidden files such as .DS_Store."""
    folder = skill_dir / "jobs"
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.glob("*") if p.is_file() and not p.name.startswith("."))


def jobs_table(skill_dir):
    """Return the Jobs table rows of SKILL.md as (name, file, status) tuples."""
    _, body = sections(read(skill_dir / "SKILL.md"))
    rows = []
    for cells in table_rows(body.get("Jobs", "")):
        cells = cells + [""] * (3 - len(cells))
        rows.append((cells[0], cells[1].strip("`"), cells[2]))
    return rows


def skill_sections(skill_dir):
    return sections(read(skill_dir / "SKILL.md"))[1]


def ok(check_id, message):
    return Result(check_id, "PASS", message)


def warn(check_id, message):
    return Result(check_id, "WARN", message)


def fail(check_id, message):
    return Result(check_id, "FAIL", message)


def problems_result(check_id, problems, passed):
    if problems:
        return fail(check_id, "; ".join(problems))
    return ok(check_id, passed)


# --- the checks ------------------------------------------------------------

def frontmatter(text):
    """Return the frontmatter fields as a dict of strings, or None when there is no frontmatter.

    Handles a leading byte-order mark, a closing '---' at end of file, quoted values,
    and values continued on indented lines (plain, folded '>' or literal '|').
    """
    parsed = _frontmatter(text)
    return None if parsed is None else parsed[0]


def _frontmatter(text):
    """Return (fields, plain), where plain is the set of keys whose value is neither quoted nor a block."""
    text = text.lstrip("\ufeff").replace("\r\n", "\n")
    m = re.match(r"---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    if not m:
        return None
    fields = {}
    plain = set()
    key, style, parts = None, None, []

    def finish():
        if key is None:
            return
        value = ("\n" if style == "|" else " ").join(parts).strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        elif style is None:
            plain.add(key)
        fields[key] = value

    for line in m.group(1).split("\n"):
        if key is not None and (line[:1] in (" ", "\t") or not line.strip()):
            if line.strip():
                parts.append(line.strip())
            continue
        field = re.match(r"([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not field:
            continue
        finish()
        key, value = field.group(1), field.group(2).strip()
        style = value[0] if value[:1] in (">", "|") else None
        parts = [] if style or not value else [value]
    finish()
    return fields, plain


def check_f1(skill_dir):
    path = skill_dir / "SKILL.md"
    if not_utf8(path):
        return fail("F1", "SKILL.md is not valid UTF-8 text. Save it as UTF-8.")
    parsed = _frontmatter(read(path))
    if parsed is None:
        return fail("F1", "SKILL.md has no frontmatter. Add a '---' block with name and description at the top.")
    fields, plain = parsed
    name = fields.get("name", "")
    description = fields.get("description", "")
    problems = []
    if name != skill_dir.name:
        problems.append("name '{}' differs from the folder name '{}'; make them equal".format(name, skill_dir.name))
    if not name.startswith("way-of-"):
        problems.append("name '{}' does not start with 'way-of-'; rename it".format(name))
    if not description:
        problems.append("description is missing; add one")
    elif len(description) > 1024:
        problems.append("description has {} characters; cut it to 1024 or fewer".format(len(description)))
    if "description" in plain and ": " in description:
        problems.append("description holds a colon followed by a space; reword it or quote the whole value")
    if "<" in description or ">" in description:
        problems.append("description holds an angle bracket ('<' or '>'); reword it without one")
    return problems_result("F1", problems, "frontmatter name and description are valid")


def check_f2(skill_dir):
    count = len(read(skill_dir / "SKILL.md").splitlines())
    if count > 300:
        return fail("F2", "SKILL.md has {} lines. Cut it to 300 or fewer; move detail to jobs/ or cases.md.".format(count))
    return ok("F2", "SKILL.md has {} lines".format(count))


def check_f3(skill_dir):
    files = [skill_dir / name for name in ("SKILL.md", "cases.md", "sources.md", "README.md")] + files_in_jobs(skill_dir)
    local = re.compile(r"/Users/|/home/|/tmp/|/private/var/|/var/folders/|\b[A-Za-z]:\\")
    link = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*://\S+")
    found = []
    not_text = []
    for path in files:
        if path.name != "SKILL.md" and not_utf8(path):
            not_text.append(str(path.relative_to(skill_dir)))
        for number, line in enumerate(read(path).split("\n"), 1):
            if "file://" in line.lower() or local.search(link.sub("", line)):
                found.append("{}:{}".format(path.relative_to(skill_dir), number))
    problems = []
    if not_text:
        problems.append("not valid UTF-8 text: {}. Save these files as UTF-8".format(", ".join(not_text)))
    if found:
        problems.append("local file path in {}. Remove it or replace it with a web link".format(", ".join(found)))
    if problems:
        return fail("F3", "; ".join(problems) + ".")
    return ok("F3", "no local file paths")


def check_f4(skill_dir):
    found = []
    for path in sorted(skill_dir.rglob("*")):
        rel = path.relative_to(skill_dir)
        if not path.is_file() or rel.parts[0] == "research" or any(part.startswith(".") for part in rel.parts):
            continue
        if any("{{" in line for line in plain_lines(read(path))):
            found.append(str(rel))
    if found:
        return fail("F4", "unfilled '{{' placeholder in " + ", ".join(found) + ". Fill every placeholder.")
    return ok("F4", "no unfilled placeholders outside fenced code")


def _normalize(body):
    return "\n".join(line.rstrip() for line in body.strip().split("\n"))


def check_r1(skill_dir):
    template = read(TEMPLATE)
    if not template:
        return fail("R1", "template not found at {}. Restore the tradecraft templates.".format(TEMPLATE))
    _, template_body = sections(template)
    produced = skill_sections(skill_dir)
    problems = []
    for heading in ("How to work", "What the user sees"):
        if heading not in produced:
            problems.append("section '## {}' is missing; copy it from the template".format(heading))
            continue
        pieces = re.split(r"\{\{.*?\}\}", _normalize(template_body.get(heading, "")))
        pattern = r"[^\n]+?".join(re.escape(piece) for piece in pieces)
        if not re.fullmatch(pattern, _normalize(produced[heading])):
            problems.append(
                "section '## {}' differs from the template; copy the template text and fill only its placeholders".format(heading)
            )
    return problems_result("R1", problems, "fixed run-time text matches the template")


def check_p1(skill_dir):
    body = skill_sections(skill_dir).get("Moves")
    if body is None:
        return fail("P1", "section '## Moves' is missing. Add it with at least one '###' move.")
    headings, moves = sections(body, "###")
    if not headings:
        return warn("P1", "0 moves; the aim is 5. Add moves only if the record holds them.")
    problems = []
    for heading in headings:
        lines = plain_lines(moves.get(heading, ""))
        pointer = any(POINTER.match(line) for line in lines)
        for key in ("When",) if pointer else ("When", "Do"):
            if not any(line.startswith("- {}:".format(key)) for line in lines):
                problems.append("move '{}' has no '- {}:' line".format(heading, key))
        if not pointer and not any(EVIDENCE.match(line) for line in lines):
            problems.append("move '{}' has no evidence line ('- The work shows:' or '- In their words:'), and no "
                            "'- In the job guide:' line".format(heading))
    if problems:
        return fail("P1", "; ".join(problems) + ". Add the missing parts.")
    if len(headings) < 5:
        return warn("P1", "{} moves; the aim is 5. Add moves only if the record holds them.".format(len(headings)))
    return ok("P1", "{} moves".format(len(headings)))


def check_p2(skill_dir):
    body = skill_sections(skill_dir).get("Choices")
    if body is None:
        return fail("P2", "section '## Choices' is missing. Add it, also when the record holds no choice.")
    missing = items_without_evidence(body, pointers=True)
    if missing:
        return fail("P2", "{} item(s) in '## Choices' have no evidence sub-line, first: '{}'. Give each an indented "
                          "'- The work shows:' or '- In their words:' line.".format(len(missing), missing[0][:60]))
    count = len(items(body))
    if count < 5:
        return warn("P2", "{} choices; the aim is 5. Add choices only if the record holds them.".format(count))
    return ok("P2", "{} choices, each with evidence".format(count))


def check_p3(skill_dir):
    problems, warnings = evidence_problems(read(skill_dir / "SKILL.md"))
    if problems:
        return fail("P3", "; ".join(problems) + ".")
    if warnings:
        return warn("P3", "; ".join(warnings) + ".")
    return ok("P3", "every evidence line in SKILL.md ends with its source, with no old label or line")


def _count_section(check_id, heading, aim, skill_dir):
    body = skill_sections(skill_dir).get(heading)
    if body is None:
        return fail(check_id, "section '## {}' is missing. Add it.".format(heading))
    count = len(items(body))
    if count < aim:
        return warn(check_id, "'## {}' has {} item(s); the aim is {}. Add items only if the record holds them.".format(
            heading, count, aim))
    return ok(check_id, "'## {}' has {} items".format(heading, count))


def check_p4(skill_dir):
    return _count_section("P4", "Common misreadings", 2, skill_dir)


def _case_entries(skill_dir):
    """Return a dict of case id to the body of its '## <id> ·' entry in cases.md."""
    headings, bodies = sections(read(skill_dir / "cases.md"))
    entries = {}
    for heading in headings:
        m = re.match(r"(\S+) ·", heading)
        if m:
            entries[m.group(1)] = bodies[heading]
    return entries


def check_p5(skill_dir):
    body = skill_sections(skill_dir).get("Cases")
    if body is None:
        return fail("P5", "section '## Cases' is missing in SKILL.md. Add it, also when the record holds no case.")
    rows = table_rows(body)
    entries = _case_entries(skill_dir)
    missing = [row[0] for row in rows if row[0] not in entries]
    if missing:
        return fail("P5", "case(s) {} have no '## <id> ·' entry in cases.md. Add the entries or remove the rows.".format(
            ", ".join(missing)))
    if len(rows) < 8:
        return warn("P5", "{} cases; the aim is 8. Add cases only if the record holds them.".format(len(rows)))
    return ok("P5", "{} cases, each with an entry in cases.md".format(len(rows)))


def check_p6(skill_dir):
    if not (skill_dir / "cases.md").is_file():
        return fail("P6", "cases.md is missing. Add it, also when the record holds no case.")
    entries = _case_entries(skill_dir)
    if not entries:
        return warn("P6", "0 cases; the aim is 8. Add cases only if the record holds them.")
    problems = []
    kinds = []
    for case_id, body in entries.items():
        lines = plain_lines(body)
        for key in CASE_LINES:
            if not any(line.startswith("- {}:".format(key)) for line in lines):
                problems.append("{} has no '- {}:' line".format(case_id, key))
        for line in lines:
            if line.startswith("- Kind:"):
                kinds.append(line[len("- Kind:"):].strip().lower())
            if line.startswith("- Source:") and any(label in line.lower() for label in OLD_LABELS):
                problems.append("{} has a label on its Source line; give only the work, year and link".format(case_id))
    labels = [l for l in OLD_LABELS if "({})".format(l) in read(skill_dir / "cases.md").lower()]
    if labels:
        problems.append("cases.md holds the label string ({}); drop it: labels gave way to the evidence lines "
                        "('- The work shows:', '- In their words:'), and a case gives a fact known only from an "
                        "account as that account".format(labels[0]))
    if problems:
        return fail("P6", "; ".join(problems) + ". Add or fix the lines.")
    other = len([k for k in kinds if k != "success"])
    if other * 4 < len(entries):
        return warn("P6", "{} of {} cases are not a success; the aim is a quarter. Add failures, reversals or regrets if the record holds them.".format(
            other, len(entries)))
    return ok("P6", "{} cases, {} not a success".format(len(entries), other))


def check_p7(skill_dir):
    return _count_section("P7", "Unsettled", 2, skill_dir)


def check_p8(skill_dir):
    rows = jobs_table(skill_dir)
    listed = [row[1] for row in rows]
    present = ["jobs/" + p.name for p in job_files(skill_dir)]
    problems = []
    for name, file, status in rows:
        if status not in JOB_STATUSES:
            problems.append('job \'{}\' has Status \'{}\'; use "tested", "usable, with named caveats", '
                            '"not proven" or "untested"'.format(name, status))
    for file in listed:
        if file not in present:
            problems.append("'{}' is in the Jobs table but not in jobs/".format(file))
    for file in present:
        if file not in listed:
            problems.append("'{}' is in jobs/ but not in the Jobs table".format(file))
    if len(set(listed)) != len(listed):
        problems.append("the Jobs table lists a file twice")
    return problems_result("P8", problems, "Jobs table matches jobs/")


def _for_each_job(check_id, skill_dir, check_one, passed):
    files = job_files(skill_dir)
    problems = []
    warnings = []
    for path in files:
        problem, warning = check_one(read(path))
        if problem:
            problems.append("{}: {}".format(path.name, problem))
        if warning:
            warnings.append("{}: {}".format(path.name, warning))
    if problems:
        return fail(check_id, "; ".join(problems))
    if warnings:
        return warn(check_id, "; ".join(warnings))
    return ok(check_id, passed)


def _j1_one(text):
    headings, bodies = sections(text)
    if not in_order(JOB_HEADINGS, headings):
        return "the '##' headings are not " + ", ".join(JOB_HEADINGS) + " in that order; fix them", None
    problems = []
    if not any(line.startswith("Test:") for line in plain_lines(bodies["Method"])):
        problems.append("'## Method' has no line that starts 'Test:'")
    if not items(bodies["Never"]):
        problems.append("'## Never' has no item")
    if "Worked example" not in sections(bodies["Finished format"], "###")[0]:
        problems.append("'## Finished format' has no '### Worked example'")
    if not bodies["Why and when"].strip().startswith(WHY_SENTENCE):
        problems.append("'## Why and when' does not open with '{}'".format(WHY_SENTENCE))
    if problems:
        return "; ".join(problems) + "; add the missing parts", None
    return None, None


def check_j1(skill_dir):
    return _for_each_job("J1", skill_dir, _j1_one, "job files have the nine headings and their parts")


def _j2_one(text):
    body = sections(text)[1].get("Ask first", "")
    count = len([line for line in plain_lines(body) if re.match(r"\d+\. ", line)])
    if count > 5:
        return "'## Ask first' has {} numbered questions; keep 5 or fewer".format(count), None
    return None, None


def check_j2(skill_dir):
    return _for_each_job("J2", skill_dir, _j2_one, "each job asks at most 5 questions")


def _j3_one(text):
    lines = [line for line in plain_lines(text) if line.strip()]
    points = [i for i, line in enumerate(lines) if line.startswith("**Key choice:")]
    if len(points) > 5:
        return "{} key choices; keep 5 or fewer: merge or drop the weakest".format(len(points)), None
    for i in points:
        following = lines[i + 1:i + 4]
        if (len(following) < 3 or not following[0].startswith("- Choose:") or not following[1].startswith("- Default:")
                or not EVIDENCE.match(following[2])):
            return ("key choice '{}' is not followed by a '- Choose:' line, a '- Default:' line and one evidence line "
                    "or more; add them, in that order".format(lines[i])), None
    if len(points) < 3:
        return None, ("{} key choices; the aim is 3 to 5. Fewer is right only when the record shows fewer; "
                      "never invent one".format(len(points)))
    return None, None


def check_j3(skill_dir):
    return _for_each_job("J3", skill_dir, _j3_one, "each job has key choices with a choice, a default and evidence")


def _j4_one(text):
    problems, warnings = evidence_problems(text)
    missing = items_without_evidence(sections(text)[1].get("Never", ""))
    if missing:
        problems.append("{} item(s) under '## Never' have no evidence sub-line, first: '{}'; give each an indented "
                        "'- The work shows:' or '- In their words:' line".format(len(missing), missing[0][:60]))
    return "; ".join(problems) or None, "; ".join(warnings) or None


def check_j4(skill_dir):
    return _for_each_job("J4", skill_dir, _j4_one, "each job guide's evidence lines end with a source, and each never-item has evidence")


def check_j5(skill_dir):
    low, high = CHECKS_PER_JOB
    problems = []
    guides = {p.name for p in job_files(skill_dir)}
    for checks in sorted((skill_dir / "jobs").glob("*-checks.md")):
        if checks.name[:-len("-checks.md")] + ".md" not in guides:
            problems.append("jobs/{} has no job guide; remove it or name the guide after it".format(checks.name))
    for path in job_files(skill_dir):
        checks = path.with_name(path.stem + "-checks.md")
        rel = "jobs/" + checks.name
        if not checks.is_file():
            problems.append("{} is missing; write the job's {} to {} yes-or-no checks there".format(rel, low, high))
            continue
        lines = plain_lines(read(checks))
        count = len([line for line in lines if re.match(r"\d+\. ", line)])
        if not low <= count <= high:
            problems.append("{} has {} numbered checks; write {} to {}".format(rel, count, low, high))
        if any(EVIDENCE_TEXT.search(line) for line in lines):
            problems.append("{} holds an evidence line; keep the evidence at its step or key choice in the "
                            "job guide".format(rel))
    if problems:
        return fail("J5", "; ".join(problems) + ".")
    return ok("J5", "each job has a check file of {} to {} checks with no evidence".format(low, high))


def check_l1(skill_dir):
    words = re.compile(r"\b(style|method|judgment|strategy) level\b|\bfour levels of expertise\b", re.I)
    found = []
    for path in [skill_dir / "SKILL.md"] + files_in_jobs(skill_dir):
        m = words.search(read(path))
        if m:
            found.append("'{}' in {}".format(m.group(0), path.relative_to(skill_dir)))
    if found:
        return fail("L1", "builder-internal level words: {}. Rewrite them in plain words.".format(", ".join(found)))
    return ok("L1", "no builder-internal level words")


def check_s1(skill_dir):
    headings = sections(read(skill_dir / "sources.md"))[0]
    if not in_order(SOURCE_HEADINGS, headings):
        return fail("S1", "sources.md needs the headings " + ", ".join(SOURCE_HEADINGS) + ", in that order.")
    return ok("S1", "sources.md has the six headings in order")


def check_s2(skill_dir):
    bodies = sections(read(skill_dir / "sources.md"))[1]
    seen = len(items(bodies.get("Seen in the work", "")))
    total = seen + len(items(bodies.get("Only stated", "")))
    if total == 0:
        return fail("S2", "sources.md lists no source. A skill with no source has nothing to stand on.")
    if seen < 5 or total < 10:
        return warn("S2", "{} sources seen in the work (aim 5), {} in all (aim 10). Add sources only if they exist.".format(
            seen, total))
    return ok("S2", "{} sources seen in the work, {} in all".format(seen, total))


def _test_result(lines, key, allowed):
    """Return the result recorded on the '- <key>:' line, or None when it is missing or not an allowed word."""
    line = next((l for l in lines if l.startswith("- {}:".format(key))), None)
    if line is None:
        return None
    rest = line[len(key) + 3:].strip()
    for value in sorted(allowed, key=len, reverse=True):
        if rest == value or rest.startswith(value + "."):
            return value
    return None


def check_s3(skill_dir):
    body = sections(read(skill_dir / "sources.md"))[1].get("Test result")
    if body is None:
        return fail("S3", "sources.md has no '## Test result'. Add it with a '###' block per job.")
    _, blocks = sections(body, "###")
    problems = []
    for name, _, status in jobs_table(skill_dir):
        if name not in blocks:
            problems.append("no '### {}' block".format(name))
            continue
        lines = plain_lines(blocks[name])
        results = []
        for key, allowed in TEST_LINES:
            value = _test_result(lines, key, allowed)
            if value is None:
                problems.append("'### {}' needs '- {}: {}'".format(name, key, ", ".join(allowed[:-1]) + " or " + allowed[-1]))
            results.append(value)
        if None in results:
            continue
        if tuple(results) == TESTED:
            expected = ("tested",)
        elif all(value == "not run" for value in results):
            expected = ("untested",)
        elif all(value in open_ for value, open_ in zip(results, CAVEATS_OPEN)):
            expected = ("usable, with named caveats", "not proven")
        else:
            expected = ("not proven",)
        if status not in expected:
            problems.append("job '{}' has Status '{}' but its test result gives '{}'; "
                            "set the Status by the test result".format(name, status, "' or '".join(expected)))
    if problems:
        return fail("S3", "; ".join(problems) + ". Fix the test result in sources.md.")
    return ok("S3", "test result recorded for every job, and each Status matches it")


def check_h1(skill_dir):
    headings = sections(read(skill_dir / "README.md"))[0]
    missing = [h for h in README_HEADINGS if h not in headings]
    if missing:
        return fail("H1", "README.md lacks '## " + "', '## ".join(missing) + "'. Add them.")
    return ok("H1", "README.md has the seven headings")


def check_x1(skill_dir):
    research = skill_dir / "research"
    if not research.is_dir():
        return ok("X1", "no research/ folder (a run-time copy); skipped")
    missing = [name for name in RESEARCH_FILES if not (research / name).is_file()]
    baseline = research / "baseline"
    tasks = list(baseline.glob("task-*")) if baseline.is_dir() else []
    problems = []
    if missing:
        problems.append("research/ lacks " + ", ".join(missing))
    if len(tasks) < 2:
        problems.append("research/baseline/ has {} 'task-' file(s); it needs at least 2".format(len(tasks)))
    if problems:
        return fail("X1", "; ".join(problems) + ". Restore the build notes.")
    return ok("X1", "research/ holds the build notes")


def check_c1(skill_dir):
    text = read(skill_dir / "SKILL.md")
    paths = re.findall(r"(?<![\w./-])(jobs/[\w.-]+\.md|cases\.md|sources\.md)", text)
    missing = sorted(set(p for p in paths if not (skill_dir / p).is_file()))
    if missing:
        return fail("C1", "SKILL.md names missing file(s): {}. Create them or fix the paths.".format(", ".join(missing)))
    wrong = []
    for line in plain_lines(text):
        m = POINTER.match(line)
        if not m:
            if line.startswith("- In the job guide:"):
                wrong.append("'{}' is not of the form: `jobs/<job>.md`, step <number>, key choice \"<question>\" "
                             "or \"Never\"".format(line[:60]))
            continue
        path, step, question, never = m.groups()
        guide = read(skill_dir / path)
        found = (re.search(r"^### Step {}:".format(step), guide, re.M) if step else
                 "**Key choice: {}**".format(question) in guide if question else
                 "Never" in sections(guide)[0])
        if not found:
            wrong.append("{} has no {}".format(path, "step " + step if step else
                                               "key choice '{}'".format(question) if question else "'## Never'"))
    if wrong:
        return fail("C1", "pointer(s) to a job guide do not match it: {}. Fix the pointers.".format("; ".join(wrong)))
    return ok("C1", "every path named in SKILL.md exists, and every pointer matches its job guide")


def evidence_sentences(text):
    """Yield (normalized sentence, line number) for each sentence of evidence in one file.

    Evidence is the text of an evidence line, or of a misreading after "The work shows:",
    outside fenced code, without the source in brackets at its end.
    """
    for number, (line, fenced) in enumerate(fence_flags(text), 1):
        m = None if fenced else EVIDENCE_ITEM.match(line)
        if not m:
            continue
        body = SOURCE_AT_END.sub("", m.group(1).rstrip()).strip()
        for sentence in SENTENCE_END.split(body):
            words = re.sub(r"[\"'\u2018\u2019\u201c\u201d\[\]]", "", sentence).lower().split()
            normal = " ".join(words).rstrip(".,;:!?")
            if len(words) >= MIN_SENTENCE_WORDS:
                yield normal, number


def check_e1(skill_dir):
    places = {}
    for path in [skill_dir / "SKILL.md"] + job_files(skill_dir):
        rel = str(path.relative_to(skill_dir))
        for sentence, number in evidence_sentences(read(path)):
            places.setdefault(sentence, []).append("{}:{}".format(rel, number))
    repeated = [(s, where) for s, where in places.items() if len(where) > 1]
    if repeated:
        sentence, where = repeated[0]
        return fail("E1", "{} evidence sentence(s) appear more than once, first: '{}' in {}. Write each evidence "
                          "sentence once, at the item where the agent acts on it, and refer to that item "
                          "elsewhere.".format(len(repeated), sentence[:60], ", ".join(where)))
    return ok("E1", "every evidence sentence appears once")


def check_w1(skill_dir):
    files = [skill_dir / name for name in ("SKILL.md", "cases.md", "sources.md", "README.md")] + files_in_jobs(skill_dir)
    counts = [(str(path.relative_to(skill_dir)), len(read(path).split())) for path in files if path.is_file()]
    listed = ", ".join("{} {}".format(rel, count) for rel, count in counts)
    if WORD_CAPS is None:
        return Result("W1", "INFO", "words per file (no caps set yet): " + listed)
    over = []
    for rel, count in counts:
        caps = [cap for pattern, cap in WORD_CAPS.items() if fnmatch.fnmatch(rel, pattern)]
        if caps and count > min(caps):
            over.append("{} has {} words, cap {}".format(rel, count, min(caps)))
    if over:
        return fail("W1", "; ".join(over) + ". Cut repeats and words that carry no load, not evidence.")
    return ok("W1", "every file is within its word cap: " + listed)


CHECKS = [
    check_f1, check_f2, check_f3, check_f4,
    check_r1,
    check_p1, check_p2, check_p3, check_p4, check_p5, check_p6, check_p7, check_p8,
    check_j1, check_j2, check_j3, check_j4, check_j5,
    check_l1,
    check_s1, check_s2, check_s3,
    check_h1,
    check_x1,
    check_c1,
    check_e1,
    check_w1,
]


def run_checks(skill_dir):
    skill_dir = Path(skill_dir).resolve()
    return [check(skill_dir) for check in CHECKS]


def main(argv):
    if len(argv) != 2:
        print("usage: python3 check.py <skill_dir>", file=sys.stderr)
        return 2
    skill_dir = Path(argv[1])
    if not skill_dir.is_dir():
        print("error: folder not found: {}".format(skill_dir), file=sys.stderr)
        return 2
    results = run_checks(skill_dir.resolve())
    for r in results:
        print("{}  {}  {}".format(r.status, r.id, r.message))
    return 1 if any(r.status == "FAIL" for r in results) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
