# Step 4: Package

Look-up detail for writing the skill folder. `SKILL.md` holds the purpose and the pass condition. Packaging adds no finding: every statement you write here is already in the drafts and `research/evidence.md`.

## Copy the templates

From the tradecraft skill folder, into the build folder:

```bash
T="<tradecraft skill folder>/templates/way-of"
B="<build folder>"
mkdir -p "$B/jobs"
cp "$T/SKILL.template.md" "$B/SKILL.md"
cp "$T/cases.md" "$T/sources.md" "$T/README.md" "$B/"
cp "$T/jobs/job.md" "$B/jobs/<job-slug>.md"
cp "$T/jobs/job-checks.md" "$B/jobs/<job-slug>-checks.md"
cp "$T/jobs/job-examples.md" "$B/jobs/<job-slug>-examples.md"
```

- **Profile only:** copy no job file, and leave the Jobs table without a row.
- **Adding a job to a finished skill:** copy only the three job files. Keep `SKILL.md`, and add to it what the new research shows. A profile move or choice that the new guide now holds becomes a pointer line to it.

## Fill them

Fill every `{{placeholder}}` from the drafts. A placeholder that says when to leave its line out is guidance: follow it, and delete the line where it does not apply.

- **The two fixed sections** ("How to work" and "What the user sees"): fill `{{Expert}}` and `{{field}}`, each on one line, and change nothing else.
- **The first sentence of `SKILL.md`** says what this expert is distinctly good at, and gives the research date.
- **The description** says what the skill does and when to use it, in the words a user would type: each job as users ask for it, also without the expert's name, and the field as a user names it. It names the nearest requests that the skill does not do. With no job guide, it says that the skill advises on the field.
- **Each job** gets one row in the Jobs table, with Status `untested`, and one block in `sources.md` under "Test result" with the three test lines set to "not run". The block's title equals the job's name in the Jobs table, letter for letter.
- **Missing evidence** that the log records from step 2 goes under "Limits" in `sources.md`, with the user's answer.
- **`README.md`** is the hand-over. Write it for a reader who is not technical and has not seen the build. Step 5 writes its test section.
- **One home.** Each rule and each evidence sentence is written once, as `references/extract.md` says. Where the drafts repeat one, keep it at its home and refer to that item elsewhere.
- **Whole examples** go in the examples file only, each with its source, inside a fenced block. Copy the pieces that the draft guide lists, from their sources in `research/`. The fence keeps a `{{` or a heading inside a real piece from being read as part of the skill.

## The forms that something reads

The structure check, the skill at run time and the tests read these. Keep each one literal. A code such as F1 or P3 is the name that the structure check prints for one of its checks.

| Form | Read by |
| --- | --- |
| `name` equals the folder name and starts with `way-of-`. The description has at most 1,024 characters, no angle bracket, and no colon followed by a space unless the whole value is quoted | The host that loads the skill; check F1 |
| `SKILL.md` has at most 300 lines | It loads in every session; check F2 |
| No path from the user's computer, and no unfilled placeholder, in any file outside `research/` | Checks F3 and F4 |
| The two fixed sections equal the template | Check R1 |
| "Choices", "Common misreadings" and "Unsettled": one `- ` item for each entry. Every path that `SKILL.md` names exists | Checks P2, P4, P7 and C1 |
| A profile move or choice that a job guide holds: `- In the job guide: \`jobs/<job-slug>.md\`, step <number>` (a move keeps its `- When:` line), or `..., key choice "<question>"` or `..., "Never"` (a choice), with no evidence line. The step, key choice or "Never" list exists in that guide | Checks P1, P2 and C1 |
| "Ask first": at most five numbered questions | Check J2; the skill asks them in one message |
| A move: a `###` title, then `- When:`, `- Do:`, `- The work shows:`, and `- In their words:` where the record gives a quotation | Check P1 |
| An evidence line, `- The work shows:` or `- In their words:` (also as a sub-line indented two spaces), ends with its source in brackets. Each item of "Choices" starts `- Choose:` and has an evidence sub-line. Each misreading holds "The work shows:" | Check P3; the skill, which gives these lines as its evidence |
| The strings "(seen in the work)", "(only stated)" and "(pattern in the work)" appear nowhere in `SKILL.md`, `cases.md` or a job guide | Checks P3 and J4 |
| "always", "never" or "every week" outside quotation marks in a "The work shows" line | A warning from checks P3 and J4: the sentence rule of `references/extract.md` |
| A case: `## C01 · <year> · <title>` in `cases.md`, with the lines Kind, Situation, What they did, What followed, Use it for, Source; and one row in the Cases table. The Source line carries no label | Checks P5 and P6; the skill, when it advises |
| A job guide: the nine `##` headings of the template in order; a line that starts `Test:` under "Method"; one item or more under "Never"; `### Worked example`; the sentence that opens "Why and when" | Check J1; the skill, which finds each part by its name |
| A check file, `jobs/<job-slug>-checks.md`, for each job guide: four to ten numbered checks, and no evidence line | Check J5; the skill, which answers it before it delivers |
| Each evidence sentence appears once in `SKILL.md` and the job guides | Check E1 |
| `**Key choice: <question>**`, then `- Choose:`, then `- Default:`, then one evidence line or more; at most five in a guide | Check J3; the skill stops here when it works with the user |
| A step: `- Do:`, then evidence lines where the record holds any. Each item under "Never" has an evidence sub-line. Each evidence line ends with its source in brackets | Check J4; the test of the finished piece takes a loss for the expert's habit only from an item with a "The work shows" line |
| No name of a level ("style level" and the like) | Check L1 |
| `sources.md`: the six headings of the template in order; one `- ` item for each source; the three test lines; a Status that follows them | Checks S1 to S3, P8; the skill, when a job is not proven or usable, with named caveats |
| `README.md`: the seven headings of the template | Check H1 |
| `research/`: `log.md`, `brief.md`, `prior.md`, `work-set.md`, `differences.md`, and two task files in `baseline/` | Check X1; a resumed build |

## The structure check

```bash
python3 "<tradecraft skill folder>/scripts/check.py" "<build folder>"
```

- **FAIL** means a broken form. Fix it and run the check again.
- **WARN** means a part below its aim. Leave it when the record holds no more. Never invent an item to clear a warning.
- **INFO** (check W1) gives the words in each file. No word cap is set yet.

## The trace of every statement

A read-through misses small additions: an adjective that changes a fact about a person, or a source cited for something it does not show. So a fresh agent, which has seen nothing of this build, traces each statement.

- It runs on Opus 5.5, where the host lets you pick, as the Models paragraph of `SKILL.md` says. With no helper agents the trace cannot run: skip it, and leave test 1 at "not run".
- It reads every file of the skill outside `research/`, then looks for the support of each statement about the expert in `research/evidence.md`. It opens the note that a row points to only to confirm a count.
- It reads each evidence sentence alone, as the skill will repeat it to a user, and searches the other files and `research/evidence.md` for a piece that goes the other way. A sentence that is true only beside its neighbours, or that leaves out a counter-example the files hold, is a "no".
- It writes `research/trace.md`: one row for each statement, with the file, the row of `research/evidence.md` and the note that support it, "yes" or "no", and the fix.
- It opens each quote at its original source: the copy in `research/` or the web page that the row names. It reads only the passage that holds the quote, and checks it word for word. A row or a note can hold a misquote, so neither proves a quote. Its brief holds the web lines of `references/research.md`, word for word.
- A source may be cited only for what it shows.

Fix every "no", once: correct the statement to what the row and its source show, or remove the whole item. Never write a replacement that the evidence file does not hold, and never change a row or a note to fit a statement. Then run the structure check again.

A second fresh agent, with the same brief as the first trace, then re-traces only the lines the fix changed. For each line that it still finds unsupported, it names exactly what to remove, so that the lines left stay true when each is read alone. An example: an exception line together with the count it qualifies, so that no count is left without its exception.

- Remove exactly what it names, and write no new text.
- Run the structure check again.
- If it prints a FAIL, remove the whole item that fails, and record that removal too.
- Record each removal in `research/trace.md`.
- No further trace runs.

## When the step is complete

Check the pass condition in `SKILL.md` and add the log line for step 4.
