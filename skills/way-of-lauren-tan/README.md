# way-of-lauren-tan

Lauren Tan (poteto), who works on React Compiler and wrote the pstack plugin of skills for coding agents, ships agent skills that are mostly short, nearly all load only when named, and many ask for proof by a run; this skill writes a skill for your coding agent their way.

## What this skill does

You describe one engineering task your coding agent keeps getting wrong, or one set of instructions you keep typing. The skill hands you a finished skill folder for Claude Code, Cursor or another agent: a short `SKILL.md`, with a script only where a rule can become a check that fails, and a few lines on what was run and what you should try. It also advises on working with AI coding agents: prompting, verification, unattended runs, subagents and review. It works in your name, makes its picks in its own voice, gives what Lauren Tan's work shows as the evidence when you ask why, and speaks about them in the third person.

## How to use it

Ask in your own words. The skill reads from your request which of three ways you want:

- Do it for me: "Our agent keeps writing Room migrations that drop data. Write a skill for Claude Code so it does them right."
- Work on it with me: "Let's write a skill together for how our agent bumps Terraform providers." The skill stops at each of the job's five key decisions (whether the skill loads on its own or only when named, whether a rule goes into a sentence or into a check that can fail, whether a rule carries a reason, one file or several, and whether the skill is proven by a run or judged by reading), shows two or three options with its pick, and you decide.
- Advise me: "Should our rules file get longer every time the agent makes a mistake?"

## One worked example

A data person at a county public-health lab asked for a skill for adding or changing instrument parsers, after the agent twice wrote a parser from a vendor PDF and once regenerated a golden file to make a test pass. The skill delivered a `change-parser` skill that loads only when typed, with six numbered steps (open every real sample file first, stop when there are none, run the tests, run every sample through the lab's checker) and a small script that fails when a golden file was changed. Its listed decisions: load only by name, because the user starts it each time; turn "never touch golden files" into a script that fails, rather than a sentence; prove the skill on the waiting firmware branch.

## How it was tested

The label is **tested**: it passed all three of tradecraft's tests, the third one after one round of fixes. Fresh AI agents that had not seen the build ran them.

- **Is it true?** A separate agent traced 175 statements about Lauren Tan to the research and 16 were corrected; a second agent re-checked the corrections. In the skill's test answers, the two checkers found no sentence about them that went beyond the files (0 of 6, and 0 of 5). Those numbers are small because the skill keeps them out of the finished piece unless you ask why.
- **Is it close to their real work?** Three of their skills were set aside unread and turned into tasks. Two blind judges scored the skill's work against what they actually wrote: 21 against 15, and 22 against 14, of 36, for the skill over plain Claude. This was measured before the fix round.
- **Is the piece usable?** In the first run the skill's pieces had two serious faults that plain Claude's did not: one stated that a check already ran in CI when the user had not said so, and one changed a command the user gave, from memory. The job guide now tells the agent to keep the user's commands as given and to claim no check runs anywhere unless the user said so. In the rerun the judge would use all three pieces, and none had a serious fault of its own.

Caveats from the rerun (not serious, but check them):
- **A rule can lose its reason.** When you ask for a reason on every rule, check that each rule has one; one piece left one rule bare.
- **Versions you mention can be left out.** Check that your tool versions (for example Terraform 1.9 or dbt-core 1.8) made it into the skill if they matter.
- **"Only when named" is a Claude Code and Cursor setting.** The skill sets `disable-model-invocation: true`; other agents, such as Codex, may ignore it.
- **The skill's own recipes can be thin.** One piece gave a table-rebuild recipe without re-creating indexes. Read the steps against your own codebase.

Build cost: an estimate, not a measurement. The whole build most likely used 100 to 150 million tokens, counting the builder's own conversation and its 57 helper agents; 150 million is the upper bound. The host on which it ran keeps no record of its total. The build log adds up the helpers' completion notices to about 6.4 million, but a completion notice gives only the size of a helper's last call, not its total. In three earlier test builds whose totals the host did measure, the real total was 19 to 23 times that logged figure; the range above applies the same factor.

## Limits

- The skill could not run the skill it writes on your repository. Run it once yourself on a real case, as the hand-over suggests, before you rely on it.
- Lauren Tan's own agent sessions and codebases are private. The skill rests on the pstack skills and their history, their talks (read in third-party transcripts) and their posts (read in a mirror).
- Many pstack commits name an AI agent as co-author, so the skill describes what shipped under their name, not what they typed by hand.

## Install

Copy the folder `way-of-lauren-tan` into your skills folder without its `research` folder (on Claude Code: `~/.claude/skills/`). For a chat app that accepts skills, zip the same files and upload the zip. The `research` folder holds the build notes and full copies of sources. The skill never reads it, so it stays in the build folder, for the record. The skill needs nothing outside its folder.

Before you pass this skill on to anyone else, also leave out each file in `jobs/` whose name ends in `-examples.md`. Those files hold whole pieces of Lauren Tan's work, kept for your own use.

## Add another job

Run tradecraft again and ask for another job by Lauren Tan. It reads the notes in the build folder's `research/`, so keep that folder. It reuses what this skill already holds about Lauren Tan, and adds one job guide in `jobs/`.
