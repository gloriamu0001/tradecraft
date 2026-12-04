# way-of-{{expert-slug}}

{{One sentence: who the expert is and what this skill lets you do their way.}}

## What this skill does

{{Two or three sentences: the job it does the expert's way, and the advice it gives on anything else in their field. Say that it works in your name, makes its picks in its own voice, gives what the expert's work shows as the evidence, and speaks about the expert in the third person. When the skill has no job guide: say that research found fewer than five real examples of the job, so the skill advises and has no step-by-step guide yet.}}

## How to use it

Ask in your own words. The skill reads from your request which of three ways you want:

- Do it for me: "{{an example request for a finished piece}}"
- Work on it with me: "{{an example request with "with me", "together" or "let's"}}" {{What happens: the skill stops at each key choice of the job, by name, and you decide. When the job guide has fewer than three key choices: say that the record shows only that many real choices, so this way of working has little to offer for this job.}}
- Advise me: "{{an example question}}"

## One worked example

{{A short request, and a short version of what the skill delivered, with the decisions it listed.}}

## How it was tested

{{In plain words. The result: "tested", "usable, with named caveats", "not proven" or "untested". Then the three tests and what each found: whether every statement about the expert is in the evidence, with the measured share of statements in the test answers that went too far in a way a reader would act on, as the average of two checkers; whether the skill's work is closer to the expert's real work than the plain AI's; whether the finished piece is usable. For "not proven", the reason, stated plainly. One plain caveat for each fault of the skill's piece in the third test that is not serious, and, for "usable, with named caveats", one for each serious fault that only the skill's piece had: what can go wrong, and what you should check. Each defect the third test found, also when the test passed. Each trade-off the third test found: a place where the expert's habit costs something you may want.}}

## Limits

- {{A limit that changes what you should do}}

## Install

Copy the folder `way-of-{{expert-slug}}` into your skills folder without its `research` folder (on Claude Code: `~/.claude/skills/`). For a chat app that accepts skills, zip the same files and upload the zip. The `research` folder holds the build notes and full copies of sources. The skill never reads it, so it stays in the build folder, for the record. The skill needs nothing outside its folder.

Before you pass this skill on to anyone else, also leave out each file in `jobs/` whose name ends in `-examples.md`. Those files hold whole pieces of {{Expert}}'s work, kept for your own use.

## Add another job

Run tradecraft again and ask for another job by {{Expert}}. It reads the notes in the build folder's `research/`, so keep that folder. It reuses what this skill already holds about {{Expert}}, and adds one job guide in `jobs/`.
