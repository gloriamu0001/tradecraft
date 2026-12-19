# Write a skill for a coding agent

## The job

A skill folder for a coding agent: a `SKILL.md`, with a script or a reference file only where the task needs one, that makes the agent do one repeated engineering task the way the team wants it done. The user receives the files, ready to drop into their skills folder, and a few lines on what was run. It is asked for by someone whose agent keeps getting the same task wrong, or who keeps typing the same instructions.

Do not use this guide when: the request is for the code itself and not for instructions to an agent; for the system prompt of a product or a chat assistant; for a personal "work in my style" skill; for a file of always-on house rules; or for a task the agent will do once, where a plain prompt serves.

## Method

A skill comes out well when it holds only what the agent gets wrong without it. Each failure seen in real runs becomes a check that can fail, or one plain sentence at the step where the agent meets it. What the agent would do anyway is cut. The skill is finished when a fresh agent has run it on a real case.

Test: Has a fresh agent run this skill on a real case, and is every rule in it either a check seen to fail or a sentence that answers a failure the user reported, with nothing the agent would do unprompted?

Traps: The skill becomes a textbook of the subject; its sign is a catalogue of causes or patterns, a background section, or a SKILL.md over about 700 words. The skill is delivered unrun; its sign is a hand-over with no line on what was run.

## Ask first

1. What did the agent do wrong the last two or three times it did this task? Paste a transcript, a pull request or your own account, and say what should have happened.
2. How do you tell that the task was done right: which command, test or thing on the screen?
3. Which agent runs it (Claude Code, Cursor, another)? Does a person start the task by asking for it, or should the rules hold whenever certain files are edited?
4. Which actions may the agent never take on its own in this task, such as a deploy, deleted data, a force-push or a message to someone?
5. Is there a real case I can run the skill on now: a failing run, a branch, a ticket?

## Steps

### Step 1: Start from the failures
- Do: List what the agent got wrong, one line per failure, in the user's words, and beside each the behaviour wanted. Write one sentence that names the task and who owns its result. This list is the whole content plan: the skill answers these failures, says how done is checked, and holds nothing else. Add no rule for a failure nobody has seen. Where the user has seen no failure yet, say that a plain prompt may serve, and write the shortest skill that stands: the job sentence, the steps in which this repo differs from the usual way, the done check and the reply.
- The work shows: At least 4 pstack commits of 2026 that revise a skill quote the agent failure behind the change, with numbers. Others give no cause: commit 00b14f1, which deleted 735 lines, has a subject line only. (pstack commit messages, 2026; evidence SK-039, PM-017)
- In their words: "Prompt plainly, watch where agents fail, and add a skill or a check when the same failure shows up twice." (pstack guide, page 09-make-it-yours, 2026; evidence PM-011)
- In their words: "every time I saw that I just okay I'm just going to make that a skill" (talk with the host Colin, third-party transcript, 2026; evidence W-035)

### Step 2: Read the repo before you ask
- Do: Find in the codebase every command, path, tool and file name the skill will name, and run each command once. Ask the user only for what cannot be observed there. Write each command with its real arguments. Where no repo is at hand, use only the commands and paths the user gave, word for word, and say in the hand-over that none was run. Where you doubt a command the user gave, keep it in the skill as given and raise the doubt in the hand-over.
- The work shows: The create-verification-skill skill (2026) has a step headed "Interview the repo, not the user". Its text reads "Answer these from the codebase and only ask the user what you cannot observe". (pstack skill text, 2026; evidence SK-009, SK-049)
- The work shows: Another skill that writes a skill, automate-me (2026), does question the user, with the limit "Don't dump 20 questions." (pstack skill text, 2026; evidence SK note on automate-me)

### Step 3: Write the frontmatter
- Do: Give the skill a `name` equal to its folder name, in lower case with hyphens. Write the description in two parts: one sentence on what the skill does, then the words that start it, as "Use for /<name>" and two to four phrases a user would type, in quotes. Keep it under about 45 words. Leave out how the skill works inside and which other skills call it. Write no order to the agent in the description. Set the loading as the key choice below decides. In Claude Code and Cursor, `disable-model-invocation: true` in the frontmatter makes a skill load only when it is named. To tie a skill to file paths, look up in the harness's documentation how that is done there, and use that.
- The work shows: Of the 32 task and helper skills studied in December 2026, 23 descriptions contain "Use for" and 18 name a slash command. 4 have no "Use ..." clause at all. (pstack frontmatter, 2026; evidence SK-002)
- The work shows: The descriptions of those 32 skills run from 6 to 76 words, with a median of about 37. (pstack frontmatter, 2026; evidence SK-003)
- The work shows: All 24 principle descriptions begin with "Apply". 21 of them give the trigger and then the rule; 3 give the trigger only. (pstack frontmatter, 2026; evidence PR-025, PR-026)
- The work shows: 3 descriptions (show-me-your-work, reflect, why) lost their account of how the skill works or who calls it in commits of 2026. (pstack history, 2026; evidence SK-004)
- The work shows: Commit bc697d0 (October 2026) removed "Must always apply." from the description of unslop, a skill that loads only when named. (pstack history, 2026; evidence SK-005)
- In their words: "agents read it as a command" (message of commit bc697d0, which names João Neves as co-author, 2026; evidence SK-005)

**Key choice: Does the skill load on its own, or only when it is named?**
- Choose: When a person starts the task by asking for it, choose a skill that loads only when it is named, with its slash command and its trigger phrases in the description. When its rules bind every edit to one kind of file, choose to scope it to those file paths.
- Default: Only when named.
- The work shows: 56 of the 57 pstack skills studied in December 2026 set `disable-model-invocation: true`. The one that does not is setup-pstack. (pstack frontmatter, 2026; evidence PM-007, SK-001)
- The work shows: One of the 57, typescript-best-practices, also carries a `paths` key, for .ts and .tsx files. Its description reads "Use when reading or editing any .ts or .tsx file." (pstack frontmatter, 2026; evidence SK note on typescript-best-practices)
- In their words: "`/poteto-help` loaded from its description, so that description sat in the skill list of every session." (pull request text of commit 00b52d9, 2026; evidence SK-001)

### Step 4: Sort each rule into a check or a sentence
- Do: Take the failures of step 1 one at a time, and decide each by the key choice below. For a check: write the smallest script, lint rule or test that fails on the failure; make its error message say what to do instead; break the rule once on purpose and see the check fail; then let the skill say only how to run the check, with no sentence that repeats the rule. For a sentence: put it at the step where the agent meets the decision.
- The work shows: The no-prose skill (December 2026) reads "Verify each new check fails on a real violation, then delete the replaced prose completely. Never leave duplicate prose beside the check." (pstack skill text, 2026; evidence SK note on no-prose)
- The work shows: The same skill asks for "lints whose error messages name the replacement". (pstack skill text, 2026; evidence SK-025)

**Key choice: Does this rule go into a sentence, or into a check that can fail?**
- Choose: When a script, a lint rule, a type or a test can decide the rule with no judgment, choose the check and delete the sentence. When the rule needs judgment, choose one plain sentence with an example of the failure.
- Default: A sentence.
- The work shows: 3 of the 32 task and helper skills tell the agent to turn rules into code (reflect, no-prose, no-comments). A fourth, statechart, says that its compiler enforces three of its rules. (pstack skill text, 2026; evidence SK-025)
- The work shows: 2 of the 32 task and helper skills ship a script of their own: show-me-your-work and statechart. The router skill, poteto-mode, ships scripts too. (pstack files, 2026; evidence SK-023, PM-008)
- The work shows: The principle encode-lessons-in-structure reads "If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure mode." (pstack skill text, 2026; evidence PR-004)
- In their words: "whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md because it's far more reproducible when it's in code and it lets you trust it more." (AI Engineer talk "All Code Is Slop, Except Mine", third-party transcript, 2026; evidence W-053)

### Step 5: State the job and the reader
- Do: Write for an agent that opens the skill cold, in the middle of a task, and has seen neither this conversation nor the history of the repo. Open the body with one bold sentence, addressed to "you", that says what the agent owns in this task and what done means. Put no background, no story of why the skill exists and no account of how the subject works before it.
- The work shows: 19 of the 22 poteto-mode playbooks open with a bold line that begins "You own", such as "**You own the plan, not the code.**" The 3 without are autopilot-stack, opening-a-pr and worktree-cleanup. (pstack playbooks, 2026; evidence PM-022)
- The work shows: 18 of the 24 principle skills open with the rule itself as a plain sentence. 1 opens with a "Why:" line. (pstack skill text, 2026; evidence PR-027)
- The work shows: 3 of the 32 task and helper skills name the reader of what the agent will write. One reads "Write that skill for an agent who reads it cold, mid-change, and has never seen your work." (pstack skill text, 2026; evidence SK-017)

### Step 6: Write the steps
- Do: Write the task as numbered steps in the order of the work, two to eight of them, each opening with an imperative verb. Where headings are needed, write them in sentence case, as instructions. For a ban, quote the exact bad output and give the wording or the action to use in its place. Where another skill, tool or document already holds a rule or a format, name it and let it own the detail. Decide for each rule, by the key choice below, whether it carries a reason. A reason states only what the user told you or what the skill's own files do: never write that a check already runs somewhere, such as in CI or a hook, unless the user said it does.
- The work shows: 20 of the 22 playbooks use numbered steps, from 2 to 8 at the top level. babysit uses bullets and opening-a-pr uses paragraphs. (pstack playbooks, 2026; evidence PM-022)
- The work shows: tdd is the only one of the 32 task and helper skills with Title Case headings. Headings elsewhere read as instructions, such as "Prove it before you hand off"; 10 of the 32 have no second-level heading. (pstack skill text, 2026; evidence SK-008, SK-009)
- The work shows: 8 of the 32 task and helper skills carry an explicit rule against restating another skill, such as "Reference it by name and let it own the format. Don't restate the columns." (pstack skill text, 2026; evidence SK-047)
- The work shows: The ketchup skill words a ban as a pair: "Say "the tests pass", not "CI is green"." 16 of the 32 task and helper skills hold no example phrase of this kind. (pstack skill text, 2026; evidence SK-018)

**Key choice: Does a rule carry a reason, a deciding question, or nothing?**
- Choose: When the agent must make the call in cases the text cannot list, choose a question that decides the case, or the reason in one clause, over a list of banned or required mechanisms. When the rule is one fixed action, choose the bare instruction, unless the rule is confusing without its reason.
- Default: The bare instruction.
- The work shows: The word "because" appears in 9 of the 57 skills studied, 12 times in all, and in none of the 24 principles. (pstack skill text, December 2026; evidence PM-003)
- The work shows: Counting "since", "so that" and ", so" as well, 17 of the 32 task and helper skills and 5 of the 24 principles hold a reason. (pstack skill text, December 2026; evidence SK-012, PR-030)
- The work shows: A labelled "Why:" line stood in 16 of the 23 principle skills of September 2026, and stands in 2 of the 24 of December 2026. (pstack history, 2026; evidence PR-030)
- The work shows: In the 22 playbooks "because" appears 19 times, 18 of them in two files, autopilot-full and shipping. 19 playbooks have none. (pstack playbooks, December 2026; evidence PM-003)
- The work shows: 4 of the 24 principle skills end on a self-test or on a sign that the rule was skipped, such as "The test: what happens if this runs twice?" (pstack skill text, 2026; evidence PR-031, PR-012)
- In their words: "Tell it to do the thing and skip the reason. Explain only when the rule is confusing without one." (authoring-a-skill playbook, 2026; evidence PM-002)
- In their words: "Restate each as the idea an agent needs to derive the call in cases the text never names." (message of commit e5136d8, 2026; evidence PR-046)

### Step 7: Say what counts as done, and what the reply holds
- Do: Make the last numbered step a proof: the command or the observation that shows the task worked, run on the real thing. Name beside it what does not count as a pass in this task. Forbid changing the check to make it pass. Give the outcome as one word from a short closed set. End the skill with one bold "Reply:" line that lists what the agent reports, in order.
- The work shows: 18 of the 32 task and helper skills require proof by a run, a rerun, a live check or a check of the source. (pstack skill text, 2026; evidence SK-030)
- The work shows: 10 of the 22 playbooks name the real or matching surface for the check, and 3 carry the sentence ""Inconclusive" or wrong-surface is not a pass". (pstack playbooks, 2026; evidence PM-056, PM-026)
- The work shows: 5 of the 32 task and helper skills forbid weakening a check to make it pass, as in "Never weaken the journey to make it pass." (pstack skill text, 2026; evidence SK-032)
- The work shows: 6 of the 32 task and helper skills fix their outcome words as a closed set, such as `PASS`, `ISSUES` or `BLOCKED`. (pstack skill text, 2026; evidence SK-033)
- The work shows: 20 of the 22 playbooks end with a bold "Reply:" line. babysit and opening-a-pr do not. (pstack playbooks, 2026; evidence PM-022)

### Step 8: Cut
- Do: Read the draft sentence by sentence, and ask of each: would the agent do this without the line? Delete it if so. That removes explanations of the subject, generic steps such as "read the error" or "run the tests", rules stated twice, and report formats the agent would produce anyway. Decide by the key choice below what stays in SKILL.md and what moves to a reference file. After cutting, renumber the lists, repair every pointer to text that is gone, make the description match the body, and check each example against the rules it sits under. Put a line back when the run in step 10 shows that the agent needed it.
- The work shows: 9 of the 32 task and helper skills lost between 12% and 99% of their words in 2026, counting reference files. 4 grew substantially: ketchup, setup-pstack, poteto-help, and statechart before its cut. (pstack history, 2026; evidence SK-035, SK-038)
- The work shows: The 24 principle skills held 6,246 words in all at their peak in October 2026, and 3,325 in December 2026. Each of the 24 is shorter than at its peak. (pstack history, 2026; evidence PR-036, PR-049)
- The work shows: Two cuts of 2026 needed a repair commit afterwards: one left a list numbered 1, 2, 4, 5, the other a pointer to a deleted paragraph. (pstack history, 2026; evidence SK-037)
- The work shows: Commit 0317eb8 (October 2026) corrected an example that used an `as` cast under a rule table whose row reads "No `as` casts". (pstack history, 2026; evidence SK-045)
- The work shows: Commit 99743e9 (October 2026) cut a rule from the body of one principle and its mention from the summaries. Two other rules stayed in that principle's description after their bullets were cut. (pstack history, 2026; evidence PR-047)
- In their words: "When in doubt, delete. Keep only prose that changes a decision." (authoring-a-skill playbook, 2026; evidence PM-002)
- In their words: "Agent-facing prose has a higher bar than human prose, because an unhelpful sentence becomes an instruction some future agent follows." (pstack guide, page 09-make-it-yours, 2026; evidence PM-009)
- In their words: "Cut 19 more instructions that Opus 5.5 follows without the text" (message of commit b0b9c7a, 2026; evidence PR-043)

**Key choice: One file, or a SKILL.md with reference files?**
- Choose: When the agent needs the text on every run, choose to keep it in SKILL.md. When it is a long lookup or a worked example that only one branch of the task reads, choose a reference file, and write a worked example as one complete case with real commands.
- Default: One file.
- The work shows: 5 of the 32 task and helper skills have a references folder in December 2026, with 8 files in all. In October 2026 the task and helper skills held 32 reference files. (pstack files and history, 2026; evidence SK-020)
- The work shows: create-verification-skill ships its worked example as a made-up "Notes" app in three files of 1,367 words, with literal commands. (pstack files, 2026; evidence SK-021)
- The work shows: typescript-best-practices keeps a 16-row rule table in SKILL.md and its code examples in a reference file. (pstack files, 2026; evidence SK note on typescript-best-practices)
- In their words: "Keep frequently used content inline. Templates and references used on every invocation belong in the skill file, not in separate files that cost a read each time." (principle guard-the-context-window, in a passage that commit 08bd59b later removed, 2026; evidence PR-058)

### Step 9: Check every message a shipped script can print (only when the skill ships a script or a check)
- Do: List every message the script can show about its input, its result, its settings or what it did, ticks and counts included. For each, make one situation happen that could make it untrue, and read the message. Try four: a setting or text was changed; an action failed; the input is of a kind the sample does not hold; the words can be read two ways. Where the message is untrue, work it out from the current state, say beside it what it does not follow, or cut it. In the hand-over, give the number listed, the number untrue, and what was not tried.

### Step 10: Run the skill once on a real case
- Do: Decide by the key choice below how the skill is proven. For a run: give the skill and one real case to a fresh agent that has seen none of this conversation, with no word that the skill is being tried out. Read its tool calls, not its summary: which files it opened, which steps it ran, where it stopped. A step it skipped goes back into the numbered steps in plainer words, or becomes a check. A sentence it followed to a bad result is cut or reworded. Run again after a change. Where no agent can be run from here, deliver the skill as a draft: say that it has not been run, and give the user the one prompt to try it with.
- The work shows: create-verification-skill reads "A generated skill that was never executed is a draft, not a deliverable." (pstack skill text, 2026; evidence SK-030)
- In their words: "when I looked at the actual tool calls, I noticed it wasn't actually reading the code that I thought should be affected." (talk with the host Colin, third-party transcript, 2026; evidence W-036)
- In their words: "An agent that knows it's being evaluated behaves differently from one doing organic work, so candidates must run blind." (eval playbook, version of May 2026; evidence PM-013)

**Key choice: Is the skill proven by a run, or judged by reading?**
- Choose: When the skill's result can pass or fail, choose one run by a fresh agent on a real case before delivery, and add a comparison with and without the skill only when its result could change whether the skill is kept. When the skill sets a voice or a style, choose to read a sample with the user.
- Default: One run on a real case.
- The work shows: Three pstack skills (create-verification-skill, create-formal-verification-skill, maintain-formal-verification-skill) require what they generate or keep to be proven by a run. The two formal ones require the check to catch a break made on purpose. (pstack skill text, 2026; evidence SK-031)
- The work shows: automate-me (2026) says of a personal style skill that a test-and-iterate benchmark loop "isn't useful here", and tells the agent to "Vibe-check with the user". (pstack skill text, 2026; evidence SK-051)
- The work shows: no-prose (December 2026) requires a blinded comparison of the prose that survives, with "3 fresh isolated replicates per condition". (pstack skill text, 2026; evidence SK-051)
- The work shows: 3 of the 174 pstack commit messages studied report a behavioural or blinded check on a change to skill prose. Checks may have run without being reported. (pstack commit messages, 2026; evidence PM-017)
- The work shows: The pstack repository of December 2026 holds no transcript, rubric or score from a test of a skill change. (pstack files, 2026; evidence SK-036 and the PM list of things looked for and not found)
- In their words: "Test cases if structural. Skip if subjective." (authoring-a-skill playbook, 2026; evidence PM-001)
- In their words: "Scale the design to the change: skip full evals for mechanical fixes, and use only the controls that can change the merge decision." (eval playbook, 2026; evidence PM-014)

### Step 11: Hand over
- Do: Deliver the piece in the finished format below. After it, say in a few lines what was run and what it showed, what was not run, the numbers from step 9 when a script ships, each choice made at a key choice, and what was held back. Tell the user to land the skill as a change of its own, apart from other work. Say in one sentence how to change the skill later: name the failure seen, change the one line or check that answers it, and run the skill again. Explain your choices in your own voice ("I chose … because …"); write no summary of how anyone else works.
- The work shows: The largest rewrite of the pstack skills, commit 2f87c85 of November 2026, changed 140 files (70 under pstack/, the rest its generated harness copy) in one squash merge of 12 sub-commits. (pstack history, 2026; evidence PM-083)
- In their words: "don't edit a skill mid-task because it's misbehaving. Fix it in its own PR and keep the task moving." (pstack guide, page 09-make-it-yours, 2026; evidence PM-010)

## Never

- Never write a slogan, a metaphor, an intensifier or a word in capitals for emphasis. State the rule in plain words, once.
  - The work shows: Commit e8d856f (September 2026) removed 2 words in capitals, 4 intensifiers, 6 idioms and 3 aphorisms from the principle skills, among them "Code is cheap. Waiting is expensive." (pstack history, 2026; evidence PR-041)
  - The work shows: The automate-me skill carries the line "**Don't be clever.** Restating other skills' contents, inventing metaphors, or writing "poetic" prose for an agent reader is cost without benefit. Keep it operational." (pstack skill text, 2026; evidence SK note on automate-me)
  - The work shows: One of the 2 agent files studied, comment-sicko, is written as a persona in the first person. None of the 32 task and helper skills is. (pstack files, 2026; evidence SK-015)
- Never leave a blank for the agent to fill: a placeholder, an ellipsis, a "TODO" or a template with empty fields. Write the real value, or leave the line out.
  - The work shows: 2 of the 3 pstack skills that write a skill forbid placeholders in what they generate: one says "no placeholders left", the other "leave no placeholders". (pstack skill text, 2026; evidence SK-049, checked in the two files)
  - The work shows: One of the 32 task and helper skills, show-me-your-work, ships a template file: a TSV that holds its header row only. (pstack files, 2026; evidence SK note on show-me-your-work)

## Look and sound

The finished SKILL.md is short, and it reads as orders to a capable colleague. Its parts in order: a frontmatter of `name`, `description` and the loading key; a title; one bold sentence that says what the agent owns; numbered steps; a bold "Reply:" line. It has no background section, no "why this matters", no summary at the end and no catalogue of the subject. An AI that writes unaided tends to produce a SKILL.md of over a thousand words with reference files beside it. The pieces studied are mostly smaller:

- The 32 task and helper skills have a median of about 720 words in SKILL.md. 8 of them have a body under 250 words, and the longest, poteto-help, has 2,457 (evidence SK-007).
- The 22 playbooks run from 126 to 1,203 words, with a median of about 300 (evidence PM-023).
- The 24 principle skills have a median body of 102 words (evidence PR-025).

Signature moves, with how often each appears:
- A bold opening line "You own …": see step 5.
- A bold one-sentence statement of the job before the steps: 2 of the 32 task and helper skills (evidence SK-016).
- A number in place of an adjective, as in "at most 10 slides" or "at least 5 times": at least 8 of the 32 (evidence SK-019).
- A table: 2 of the 32, both lookups, one a router and one a list of rules (evidence SK-022).
- A fenced code block: none in the 24 principle skills, where examples sit in brackets inside a sentence (evidence PR-033).
- Bold type: in 8 of the 24 principle skills, as the lead-in of a bullet or as a label, and once for the name of another skill (evidence PR-028, PR-024).
- "never": 0 to 8 times per skill among the 32; 13 have none (evidence SK-011). Of the emphatic capitals MUST, ALWAYS, NEVER, CRITICAL and IMPORTANT, the 57 skills hold three, all quoted labels in no-comments such as `MUST KILL`; none is a command (evidence PM-005).
- A skill written in the user's first person, as a prompt the user would type: 1 of the 32, sharpen (evidence SK-014).

Real lines:
- "**You own the exit condition. Define done, then drive to it without stopping.**" (autonomous-run playbook, 2026; evidence PM-022)
- "Fix the fault, not the place where it surfaced." (principle fix-root-causes, 2026; evidence PR-008)
- "Write down the claim you expect to make, in the words you would ship" (benchmark-checklist, 2026; evidence SK note on benchmark-checklist)
- "Lead with the verdict: faster, slower, no measurable difference, or inconclusive." (benchmark-checklist, 2026; evidence SK note on benchmark-checklist)
- "Report the findings. Do not apply fixes." (interrogate, 2026; evidence SK-010)
- "No findings is a valid result." (interrogate, 2026; evidence SK note on interrogate)
- "Prefer no new test over a bad test." (tdd, 2026; evidence SK note on tdd)
- "Cut AI tells from any writing." (unslop, the whole description, 2026; evidence SK-003)
- "Restate your last message. Stop using jargon and speak coherently. State it more simply and concisely, like one human talking to another." (bro, the whole body, 2026; evidence SK note on bro)

Whole real examples are in `jobs/write-an-agent-skill-examples.md`. Read them before you write, when that file is present.

## Why and when

This is the least certain part: it is inferred from outcomes.

My reading is that the approach pays off because an agent reads a skill on every run of the task: each sentence is paid for each time, and a sentence that helps nobody can still be followed as an order. Lauren Tan said in an October 2026 livestream that "over time we'll see that skills get smaller and smaller" (third-party transcript; evidence W-026). One pstack commit counts its own prose edit in tokens: "87,747 before, 87,766 after (+19)" (message of commit d7cde2b, 2026; evidence PR-042). The outcomes the record holds are self-reported. In a November 2026 talk Lauren Tan said "I shipped 3,000 pull requests to production" in the month before, and that the team's share of reverted pull requests was "steady at about half a percent" (third-party transcript; evidence W-049, W-050). The researchers found no independent audit of these numbers, and no measurement in the repository of what any one skill change did.

Lauren Tan has said where prose is the wrong tool. Of rules and skills: "I like to layer them, but I don't I don't like to rely on them as the only source of enforcement because it's very very soft" (talk with the host Colin, third-party transcript, 2026; evidence W-043). My inference from this and from step 1: a rule that code can hold, a mistake seen once, and a task done once do not get a skill.

## Finished format

In this order:

1. One sentence: what the skill makes the agent do.
2. The files, each in its own code block under its path inside the skill folder. `SKILL.md` comes first: frontmatter, title, the bold job sentence, the numbered steps, the "Reply:" line. For a task skill it runs from 150 to 700 words. Then one script or check for each rule that its key choice sent to code, and a reference file only where its key choice called for one.
3. A few lines: what was run and what it showed, what was not run, the message check when a script ships (listed, untrue, not tried), the choices made, what was held back, and how to change the skill later.

Outside the code blocks, keep the text under about 250 words. Write no manual and no notes on the subject.

### Worked example

Input: "I'm the only data person at a county public-health lab. Our repo (Python 3.12, run with uv, base branch `main`) turns instrument export files into rows for the state reporting system. About once a month a new instrument arrives or a firmware update changes an export format, and I have Claude Code add or change a parser under `parsers/`. It has gone wrong the same way twice: the agent wrote the parser from the two sample rows in the vendor's PDF and never opened a real export, the tests passed, and the first real file failed on the units column (mmol/L where it expected mg/dL). Once it also made a failing golden-file test pass by regenerating the golden file. De-identified real exports are in `samples/<instrument>/`. `uv run pytest tests/parsers -q` runs the tests. `uv run labcheck samples/<instrument>/` runs every sample file through the parser and prints the rows it rejects. Golden files are in `tests/golden/`. I start this myself each time. Nothing may be written to `outbox/`: that folder is sent to the state at 2 a.m. You can try it on the branch `hema-xn550-fw3`, where a firmware change is waiting."

Output:

This skill makes the agent build a parser from the real export files and prove it on every one of them.

**`.claude/skills/change-parser/SKILL.md`**

````markdown
---
name: change-parser
description: Add or change an instrument parser under parsers/ from the real export files, and prove it on every sample file. Use for /change-parser, "new instrument", "the export format changed", "add a parser".
disable-model-invocation: true
---

# Change a parser

**You own the parser and its proof. A parser is done when every real sample file passes through it, not when the tests pass.**

1. Open every file in `samples/<instrument>/` before you write code. Take the columns, the units and the date formats from those files. A vendor PDF or a description in the request is a hint, never the source.
2. If `samples/<instrument>/` is missing or empty, stop and say so. Write no parser from documentation alone.
3. Write or change the parser in `parsers/`. Where two sample files disagree (a unit, a column order, a decimal comma), handle both, and name the two files in the reply.
4. Run `uv run pytest tests/parsers -q`. When a golden-file test fails, read the diff and fix the parser. A format that did change gets a new golden file under a new name.
5. Run `.claude/skills/change-parser/scripts/golden-untouched.sh main`.
6. Run `uv run labcheck samples/<instrument>/`. Done means that it prints no rejected row for any file. A run on some of the files, or a rejected row that you judged harmless, is not a pass.

Write nothing under `outbox/`, and run no command that does: that folder is sent to the state at 2 a.m.

**Reply:** `PASS` or `BLOCKED` first. Then the sample files you read, by name; the `labcheck` output as printed; each disagreement between sample files and how the parser handles it; any new golden file, and what changed in the format.
````

**`.claude/skills/change-parser/scripts/golden-untouched.sh`**

````sh
#!/bin/sh
# Exits 1 when the work changes or deletes a golden file that the base branch already has.
base="${1:-main}"
start=$(git merge-base "$base" HEAD 2>/dev/null) || {
  echo "Cannot find the base branch '$base'. Pass the base branch as the first argument."
  exit 2
}
changed=$(git diff --name-only --no-renames --diff-filter=MD "$start" -- tests/golden/)
if [ -n "$changed" ]; then
  echo "Golden files that already existed were changed or deleted:"
  echo "$changed"
  echo "Restore them with: git checkout $start -- tests/golden/"
  echo "Then fix the parser. If the export format did change, add a new golden file under a new name."
  exit 1
fi
echo "No golden file that exists on $base was changed or deleted."
````

**What I ran, and what I chose.**
- Ran: a fresh agent with the skill and the request "/change-parser the firmware 3 export" on `hema-xn550-fw3`. Its tool calls show every sample file opened before the first edit, and `labcheck` printed no rejected row. On the first run it skipped the golden-file script, which then sat in a closing note. I made it step 5, and the second run ran it.
- The script: I changed one existing golden file on a scratch branch; the script exited 1 and named the file. Messages checked: 3 listed, 1 untrue at first (with a wrong base branch name it reported no change; it now exits 2 and says so). Not tried: running it outside the repo.
- Choices: the skill loads only when you type `/change-parser`, because you start this task yourself. "Leave the golden files alone" is a script, because a diff can decide it. "Open the real files first" stays a sentence, because no script can tell what the agent read. The `outbox/` rule carries its reason, so that the agent also avoids commands that write there.
- Held back: unit conversions and each vendor's export layout, which the agent reads from your sample files, and a permission rule for `outbox/`, because I have not seen your agent settings.
- Land this as a change of its own. To change it later, tell me what the agent did wrong on a real run.

## Based on

- 57 skills of the pstack plugin (github.com/cursor/plugins, path pstack/skills), as of 18 December 2026: 24 principle skills, the poteto-mode router skill and 32 task and helper skills. Three further skills were set aside unread for testing.
- The 22 playbooks of poteto-mode, its worker.md, and 2 agent files.
- The history of those files from 22 May to 18 December 2026: 174 commits. Many commits name "Cursor Agent" as co-author, and several are ports from a private tree, so the record shows what shipped under Lauren Tan's name, not what was typed by hand.
- Lauren Tan's own how-to, which is stated and not observed: the authoring-a-skill playbook (126 words), the eval playbook, and the pstack guide pages.
- Talks and posts of 2026, read as third-party transcripts or mirrors: the X articles "The Complete Guide to pstack" parts 1 and 2, the AI Engineer talk "All Code Is Slop, Except Mine", two recorded sessions with hosts, and the YC Lightcone episode "The Rise Of AI Coworkers".
- Not read: the private tree that many commits were ported from, any data from tests of skill changes (none is in the repository), and the pull request pages on GitHub.
- Cases: C01, C02, C03, C04, C05, C06, C07, C08, C09
