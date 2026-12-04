# Step 1: Align

Look-up detail for the first conversation with the user. `SKILL.md` holds the purpose and the pass condition.

## The build folder

- **Default:** `tradecraft-builds/way-of-<slug>/` in the folder you were started in. The slug is the person's name in lowercase with hyphens.
- **The user names a folder:** build in `<that folder>/way-of-<slug>/`.
- **Never inside a folder that a host loads skills from.** An unfinished skill there would be loaded with its working notes.
- The working notes go in `research/` inside the build folder. Start `research/log.md` now, with one heading for the job.

## A build folder that is not empty

- **An interrupted build.** Read `research/brief.md` and the log, and go on from the first step with no line under the last job's heading. With no brief, start again at the scan.
- **Another job for a finished skill.** Move the first job's own files (`brief.md`, `work-set.md`, `differences.md`, `baseline/`, `draft/`, `test/`) into `research/done/<first-job-slug>/`. Keep `prior.md`, `notes/` and `evidence.md`. Start a new heading in the log. Run every step for the new job; in step 1 show the screen again only when the user named no job.
- **The build folder is gone and the skill is installed.** The installed copy holds no `research/`, so it cannot serve as the build folder. Build fresh, as below, unless the user names where the build folder is.
- **A fresh build over an earlier copy.** Move the earlier copy to `backups/way-of-<slug>-<date>/` beside the build folder first.

## Before the scan

Write `research/prior.md`: what you already believe about this person and how they work, from memory, in half a page. Write it before any search, because a search changes what you believe and you can no longer tell the two apart. Step 3 sorts every finding against this file.

## The scan

A short look at the record, enough to give the user a real choice. It is not the research.

- **Find the right person.** When the name fits several people, do not pick one silently. The first screen says whom you found, and the first question asks which one is meant.
- **List the jobs this person visibly does:** kinds of work with a finished piece, such as "gives conference talks" or "reviews a startup's pitch".
- **Count the real examples of each job.** A real example is a finished piece of the person's own work of that kind, or a draft or recording that shows them doing it. A page where they or anyone else talks about the work is not one.
  - **Count a piece only when you opened it,** or when an index page of the person's own site lists it. It must open without payment and without a login, or be in what the user handed you. A book on sale is a work the user could supply. Say so; do not count it.
  - **Search for the job the user named by its name as well.** A short scan finds less than the web holds, and that job decides the build.
  - **Every number is a floor: what you found so far.** Write it as that: "I found 12 so far". A short scan cannot show that nothing more exists, and the user chooses a job by these numbers. Never write "about" in front of a number.
  - **A job you widen or merge is counted the same way.**
- **Use what the user supplies** (books, transcripts, files) beside what you find. Material the user gives counts like any other source.
- **Note where the making shows:** drafts, versions, recordings, corrections of other people's work.
- Write what you found to `research/notes/scan.md`, with each web address.

Every person gets the same path, whatever the user says about how public they are. Search for the person, use what the search returns, a lot or nothing, add what the user supplies, and say on the screen what you found.

## The one screen

Show the user one screen, in plain words that someone outside the expert's field can read. Explain a term of the field the first time it appears, or replace it.

It holds, in an order that suits the reader:

- **Whom you looked at,** in one sentence.
- **The jobs you could build a guide for,** five at most. A job that the user did not name is listed only with five or more found: a side job you only glimpsed is a guess, and the screen holds no guesses. A job the user named is always on the screen. For each: the number found so far, and one sentence on what the skill would do.
- **The warning on each job with fewer than eight found,** also when the user named it. A guide needs five that hold up in research, and step 2 sets two or three aside for the tests. Say only what is true, in words like these: "I found 3 so far. A guide needs 5 that hold up in research. Research looks further; if it ends with fewer than 5, you get the profile without the guide."
- **What is not possible in itself,** and why, in a line or two: a job that leaves no finished piece to study, or speaking as the person. Never "too few examples": your count is a floor, and the warning covers it.
- **Your recommendation,** with its reason in one or two sentences.
- **The cost note,** in these words: "This is a long build with many searches. Expect about three hours and heavy use of your plan. I will report the actual use at the end."
- **At most three questions,** last.

### Choosing the recommendation

When the user named a job and you found five real examples of it or more, recommend that job. Otherwise compare the jobs on these points, in this order:

1. **How much of the making the record shows:** drafts, versions, recordings, corrections. A job whose making is visible can be built more truly.
2. **How far the expert's way differs from what a capable assistant does anyway,** as far as the scan can tell.
3. **Only then, the size of the record.** A large record alone is never the reason.

The order keeps the recommendation the same when the scan runs again. When the second job is close, name it.

## The questions

Ask only what the request has not answered, in one message:

1. Which job? The user may say "your recommendation".
2. How will they use it: have it done, work on it together, or get advice?
3. Do they hold material of their own, such as books, transcripts or files?

When several people share the name, "which person" takes the place of one of these.

## Defaults

When the user says "just do it", or does not answer a question:

- Job: your recommendation.
- Intended use: have it done.
- The user's material: none.
- Install to: the host's personal skills folder (`~/.claude/skills/` on Claude Code). Write "do not install" when the user says so, or when the user named a build folder and did not ask to install.

Say which defaults you took. Never spend a question on where to install: take it from what the user said.

## The brief

Write `research/brief.md` when the user has answered. Every later step and a resumed build read it.

```
# Brief

- Expert: <full name, with what tells this person from others of the name>
- Job: <the job in plain words, or "profile only">
- Intended use: <have it done | work on it together | advise> (the hand-over leads with this way of using the skill)
- User's material: <"none", or what it is and where it is>
- Build folder: <full path>
- Install to: <full path, or "do not install">
```

When the user asks for two jobs, write the brief for the one you recommend, and add a line "Also asked for:" with the other. Build one job guide at a time. The hand-over says what became of the other job.

## The build log

`research/log.md` holds one heading for each job and, under it, one line for each finished step, and any "Missing evidence" lines from step 2 (`references/research.md`). A resumed build starts at the first step with no line.

```
## <job name>
- Step 1 (align): complete. <date>. Tokens: <number, or "not shown by this host">.
```

Write the line as the last act of a step, after its pass condition holds. Then tell the user that research starts.
