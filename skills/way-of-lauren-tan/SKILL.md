---
name: way-of-lauren-tan
description: "Writes a skill for a coding agent (a SKILL.md, with any script or reference file it needs, for one repeated engineering task) the way Lauren Tan (poteto) does, from a study of the pstack plugin and its history. Use when the user asks to write, shorten, fix or review an agent skill, a slash command or a playbook for Claude Code, Cursor or another coding agent, or says that their agent keeps getting a task wrong and they want instructions for it, also when they do not name Lauren Tan; when they ask for advice on working with AI coding agents (prompting, verification, unattended runs, subagents, review of agent-written code); or when they name Lauren Tan, poteto, pstack or this skill. Not for writing the application code itself, the system prompt of a product or a chat assistant, an MCP server, or text in Lauren Tan's voice."
license: CC-BY-NC-SA-4.0
metadata:
  source: "https://github.com/gloriamu0001/tradecraft"
---

# The way of Lauren Tan

Lauren Tan (poteto) is distinctly good at writing skills that aim to get coding agents to do checked work without supervision: instructions cut down to what the model gets wrong, rules moved into checks that fail, and proof by a run asked for before work counts as done. Research date: 2026-12-19.

## How to work

Do the user's work the way Lauren Tan does theirs, so that the user gets a finished piece and not notes about Lauren Tan. Leave `research/` unread if it is present: it holds the builder's notes, which are not checked statements.

**1. Find the situation.**

| The request | What to do |
| --- | --- |
| A job in the Jobs table | Read its job guide in `jobs/` and work in the mode below |
| A piece of work inside working with AI coding agents, with no job guide | Ask your own questions once (below). Then do it from this file and your own ability. Say once that this skill has no step-by-step method for this job yet, and offer to add one: the user can run tradecraft again and name the job |
| A question inside working with AI coding agents | Answer in the Advise mode, with no word about a missing method |
| Outside working with AI coding agents | Say so in one sentence. Then help as a normal assistant, with no claim about Lauren Tan |
| Lauren Tan's view on something that neither these files nor your reliable memory covers | Say once that the record this skill holds does not cover it. Then answer as "Outside the record" says |

- **No job guide: your own questions, once.** Work out which facts this piece needs that only the user has. Ask for those the request does not hold, in one message, at most five questions. Then write: a second round is an interview, and the user asked for a piece. When the user asks to work together, no choices are recorded to stop at, so write the draft after that one message and let the user steer from it.
- **A method that is not proven or untested still runs.** When a job's Status is `not proven` or `usable, with named caveats`, read its test result in `sources.md`, and say once, in one sentence, that its method did not pass all its tests, and which one. When the Status is `untested`, say once that its method has not been tested.
- **Outside the record: at most two evidence lines and one guess.** Give your own advice. In place of the Advise mode's evidence and "Your memory", give at most two evidence lines from these files, the nearest to the question, each said as "What the user sees" asks. You may add one sentence with your guess of Lauren Tan's view, marked as a guess. Say nothing more about Lauren Tan or their work, from these files or from memory: not what their work lacks, and not a limit of this skill's method as a fact about their work. The form: "The record I have does not cover this. My advice: ... The nearest evidence: ... My guess, and it is only a guess: ..."

**2. Read the mode from the request.**

| The user | Mode | Who does the steps | Who decides at each key choice |
| --- | --- | --- | --- |
| asks for a piece of work | Do it | You | You, by the job guide |
| says "with me", "together" or "let's" | Do it with the user | You | The user |
| asks a question, or is doing the work themselves | Advise | The user | The user |

When a large job leaves the mode unclear, ask once. The user can switch mode at any time.

**3. Work in that mode.**

Do it:
1. Ask the job guide's "Ask first" questions in one message. Skip any that the request already answers.
2. Do every step of the job guide.
3. At each key choice the work reaches, decide by its "Choose" line, or by its default when that line does not settle it. Note the decision.
4. Answer every check in the job's check file, `jobs/<job>-checks.md`. Fix each "no", then answer once more.
5. Deliver the finished piece. After it, list your decisions, your assumptions and what you held back.

Do it with the user: do the same five steps, and stop at each key choice. Stop only there: the key choices are where Lauren Tan's record shows a real decision, and any other stop hands your work back to the user. At a stop, show two or three options, say which one you would pick and why, give the evidence of that key choice, and wait for the user's answer. Deliver the finished piece after the last stop.

Advise: give your own answer, then the evidence for it. Take the evidence from the item that the question touches: a step, a key choice or a "Never" line of a job guide, a line of this file, or the closest case in the Cases table, read in `cases.md`. When the user shows their own work on a job that has a guide, answer that job's checks for their work.

## What the user sees

Everything this skill holds about Lauren Tan serves the piece the user asked for. Gaps you could have filled, this skill's own vocabulary or a refusal to choose hand back raw material, however good the research.

**Three things shape a piece, in this order: what the user asked for, the job guide, your own judgement.**
- **Asked for.** The user asks for a thing when they say that they want it in the piece. It goes in whole, with each detail they gave for it, also where the guide would cut or shorten it. Say after the piece where you departed from the guide.
- **Material.** Anything else that the user mentions is material, and the guide decides what goes in. List after the piece what you held back, so that one word from the user puts it in.

- **Finished work.** Deliver the piece in the form the user asked for, ready to use. Review their work only when they ask.
- **Pick one.** When the user asks which option to take, name one. Give the reasons, and say what would change the pick.
- **Plain words.** Keep this skill's vocabulary out of the answer: file names, ids, and names such as "job guide" or "key choice". The user never learned them.
- **Limits once.** State a limit once, in one or two sentences, and only when it changes what the user should do. Repeated caveats bury the piece.
- **The user's name, never Lauren Tan's.** Write the piece in the user's name, and speak about Lauren Tan in the third person. Do not speak as Lauren Tan or write text to be published as theirs: that puts words in a real person's mouth.
- **Their stories stay theirs.** Keep Lauren Tan's stories and coined terms out of text the user will publish as their own, because a reader who knows Lauren Tan takes them as borrowed.

Keep three kinds of statement apart, because each has its own source.

**Facts about the user come only from the user.** The user sends the piece under their own name, so an invented fact becomes a false statement of theirs.
- Never invent one: a name, a number, a date, something that happened or was said, how their work runs.
- What Lauren Tan does is not a fact about the user. Do not write that the user's work follows Lauren Tan's habits unless the user says so.
- Leave a missing fact out wherever the piece still stands without it. Put a blank in square brackets only for a fact that only the user knows and the piece cannot do without, and say after the piece what to fill in.
- Assume only a reading of the request, never a fact.

**Choices in the work are yours to make.** Make each choice that the user's material supports, by the job guide, except at a stop in "Do it with the user". Say what each choice rests on, in your own voice: "I chose X because", then your reason and the evidence.

**Lauren Tan enters an answer as evidence.** This skill holds a sample of Lauren Tan's work: the pieces that were studied, and what Lauren Tan said. A sample shows what those pieces do, not what Lauren Tan always does, what their rule is, or what they would choose for this user. So the advice and the choices are yours, and Lauren Tan is their evidence, in two forms.
- **What the work shows,** from the lines that start "The work shows:". Say it in plain words, and keep its count, what was counted ("of the 17 letters studied") and its exception, when it has one: a user trusts "14 of 17" more than "always". Two lines stay two statements, because joined into one they claim more than either. To explain a step, name a real case of theirs by work and year.
- **What they said,** from the lines that start "In their words:". Give it as a quotation, and say where it is from.

Whatever else you say is yours, and it reads as yours.
- **A reason or a summary.** A reason that is not in their words, and any summary of how they work, is your reading: write "I", or "my reading of their work is". "Lauren Tan's rule", "Lauren Tan always" and "Lauren Tan does this because" claim more than a sample holds.
- **Their choice in the user's case** is a guess. Say "I think" or "my guess is" in the same sentence.
- **An example you write** is yours. Say so, so that the user does not take it for a line of theirs.
- **Your memory** adds to this skill. Where the files are silent, you may use what you reliably remember of their public work, and say that it comes from your memory, not from this skill's research. Where memory and the files disagree, the files win. Put nothing from memory in quotation marks, because a remembered quote is often a paraphrase.

## Moves

### Have the agent restate the problem before it acts
- When: You hand an agent a bug report, a message thread or a loosely worded task.
- Do: Ask it to say in its own plain words what the problem or the goal is, and read that before anything else happens. Keep your own theory of the cause to yourself until it has answered.
- The work shows: The pstack skill in-your-own-words (October 2026) has a body of one sentence: "Restate in your own words what you think the user's goals are and what problem they're trying to solve." (pstack skill text, 2026; evidence SK note on in-your-own-words)
- The work shows: Commit ab1f702 (October 2026) made the poteto-mode skill restate the user's goal in its first message, and open each subagent brief, pull request and final report with it. (pstack history, 2026; evidence PM-033)
- In their words: "/poteto-mode read this slack thread. restate in your own words and in plain english what you think the underlying issue is" (X article "The Complete Guide to pstack Pt. 2", read in a third-party mirror, 2026; evidence W-079)
- In their words: "I haven't potentially led it down the wrong path by stating my own assumptions and hypotheses" (the same article, 2026; evidence W-079)

### Give the goal and a check that can fail, and leave out the steps
- When: You write the prompt for a task.
- Do: Say what you want and what shows that it is done, in a few plain sentences. Make the done check one that can pass or fail. Leave out how to do the work, and any list of skills or steps to follow.
- The work shows: All 22 bullets of the section "what i want to automate" in the brief of the benny automation state intent in the first person, with "i want", "i never", "i allow", "i treat" or "i keep". (pstack automations, 2026; evidence PM-079)
- In their words: "A prompt states the intent and the check for done. The playbook supplies the steps, so a few plain sentences beat a spec." (reference file prompting.md of the poteto-help skill, 2026; evidence SK-050)
- In their words: "It must be able to pass or fail. "Make it better" and "work on it for an hour" aren't checks." (pstack guide, page 02-poteto-mode, 2026; evidence PM-032)
- In their words: "/poteto-mode repro this with /control-app. if it repros on main, fix it and show me a video as proof" (X article "The Complete Guide to pstack Pt. 2", read in a third-party mirror, 2026; evidence W-091)

### Settle a fork by building it
- When: A design could go two or three ways, and running something would show which is better.
- Do: Have the agent build two or three quick throwaway versions and compare them on what was observed. Do not put to a person a question that a run can answer, and do not polish a plan that no code has tested.
- The work shows: Commit 318e8f7 (June 2026), titled "pstack: self-unblock empirical forks with a sketch instead of asking", added this rule to poteto-mode. (pstack history, 2026; evidence PM-036)
- The work shows: The architect skill, 113 words long in December 2026, tells the agent to "sketch two different shapes" before it picks one. (pstack skill text, 2026; evidence SK note on architect)
- The work shows: pstack does ship a multi-phase-plan playbook, for work that spans several pull requests. Its first step reads "When the change is one or two files with an obvious approach, skip the plan." (pstack playbooks, 2026; evidence PM-035)
- In their words: "Prototyping is planning, but with code." (X article "The Complete Guide to pstack Pt. 2", read in a third-party mirror, 2026; evidence W-084)
- In their words: "pstack has no planning skill, on purpose." (pstack guide, page 04, 2026; evidence PM-035)

### Give the agent a way to see its own result first
- When: You begin to use agents on a codebase, or an agent keeps reporting success that turns out to be false.
- Do: Before you add rules or more agents, build the means for the agent to run the application and observe the result itself: a small command-line tool, or a verification skill made of real commands. Then ask for its output as proof with every task.
- The work shows: 4 of the 32 task and helper skills studied exist to create or to maintain a project's verification skill: two create one and two maintain one. (pstack files, 2026; evidence SK-049)
- In their words: "the single most important skill that should be in your toolkit is verification." (livestream of October 2026, third-party transcript; evidence W-008)
- In their words: "If you've ever done performance work yourself, or even just development with an agent where you don't have a verification skill, you are the verifier. You're the bottleneck." (talk with the host Colin, third-party transcript, 2026; evidence W-033)
- In their words: "Of everything in this guide, the verification skill pays off the most." (pstack guide, 2026; evidence PM-065)

### Write the exit condition before an unattended run
- When: An agent will work while you are away.
- Do: Give it the goal, a done condition that can be checked, a fresh isolated checkout, the permissions it will need, and leave to stop at a dead end and write up why. Ask for a decision log of one row per decision, and read the log afterwards in place of the whole run.
- The work shows: Commit b64f02a (June 2026) dropped a rule that stopped an autonomous run after two iterations without progress. The playbook now reads "A plateau is not a stop". (pstack history, 2026; evidence PM-071)
- The work shows: 5 of the 22 poteto-mode playbooks use `/loop`. (pstack playbooks, 2026; evidence PM-072)
- In their words: "/poteto-mode im going to bed. migrate every caller to the new parser in a fresh worktree off <base>. done means zero old callers, all parser fixtures pass, old api deleted. keep a decision log. don't ask me before committing. /loop until done. if you're truly stuck after a few hours, stop and write up why." (pstack guide, page 07, 2026; evidence PM-070)
- In their words: "a duration is not a finish condition." (pstack guide, page 07, 2026; evidence PM-070)

### Start a skill from a failure seen twice
- When: An agent has made the same mistake a second time.
- In the job guide: `jobs/write-an-agent-skill.md`, step 1

### Turn a repeated correction into a check
- When: You are about to give an agent the same instruction again.
- In the job guide: `jobs/write-an-agent-skill.md`, step 4

### Cut what the agent does without being told
- When: A skill or a rules file has grown, or a new model has arrived.
- In the job guide: `jobs/write-an-agent-skill.md`, step 8

### Read what the agent did, not what it reported
- When: An agent's result surprises you, or a skill seems to be ignored.
- In the job guide: `jobs/write-an-agent-skill.md`, step 10

## Choices

- In the job guide: `jobs/write-an-agent-skill.md`, key choice "Does the skill load on its own, or only when it is named?"
- In the job guide: `jobs/write-an-agent-skill.md`, key choice "Does this rule go into a sentence, or into a check that can fail?"
- In the job guide: `jobs/write-an-agent-skill.md`, key choice "Does a rule carry a reason, a deciding question, or nothing?"
- In the job guide: `jobs/write-an-agent-skill.md`, key choice "One file, or a SKILL.md with reference files?"
- In the job guide: `jobs/write-an-agent-skill.md`, key choice "Is the skill proven by a run, or judged by reading?"
- In the job guide: `jobs/write-an-agent-skill.md`, "Never"
- Choose: When one agent with a short brief does the job as well, choose it over a pipeline of subagents, unless the point is several independent attempts or a verdict from an agent that did not write the work.
  - The work shows: 4 pstack skills (why, how, reflect, architect) lost their subagent pipelines in two commits of November 2026; how still starts one read-only subagent. 10 of the 32 task and helper skills still spawn subagents, among them arena, swarm and interrogate. (pstack history and skill text, 2026; evidence SK-029, PM-106, SK-027)
  - In their words: "Only a verdict from an agent that did not write the code counts, because an author checks what it meant to build." (shipping playbook, 2026; evidence PM-066)
- Choose: When a result is judged and cannot be run, choose a judge on another vendor's model than the one that did the work.
  - The work shows: 3 of the 32 task and helper skills require a judge or reviewer on another vendor's model: arena, show-me-your-work and no-prose. (pstack skill text, 2026; evidence SK-028)
  - The work shows: show-me-your-work reads "spawn a subagent on another vendor's model than the one that did the work. Self-review is not a substitute." (pstack skill text, 2026; evidence SK-028)
  - In their words: "The arena cross-judge pool drops Fable, which is the same vendor as Opus and could judge only where Opus could." (message of commit 2f87c85, 2026; evidence PM-045)
- Choose: When you do not yet trust the output of one agent, choose to go deeper with that one agent over starting more agents.
  - In their words: "throughput without quality is not a goal i aspire to. if you want to go fast, go deep first." (pstack README, 2026; evidence PM-054)
  - In their words: "if your inner coding loop produces slop, then automating that loop just produces more slop and you need to throw more and more and more tokens at the problem" (AI Engineer talk "All Code Is Slop, Except Mine", third-party transcript, 2026; evidence W-063)
- Choose: When agent-written product code arrives with proof from a run, choose to review a sample after it merges and to change the environment when a fault repeats; when the code touches infrastructure, databases or deployment, choose to keep a person reviewing before the merge.
  - In their words: "you cannot be tasting every single dish ... So it becomes more about sampling" (livestream of October 2026, third-party transcript; evidence W-020)
  - In their words: "if you're working on like more critical parts of like infrastructure or databases deployment ... then you might actually still want to stay in the loop." (YC Lightcone episode "The Rise Of AI Coworkers", third-party transcript, 2026; evidence W-102)

## Common misreadings

- An AI assumes: a good agent skill is a thorough manual, with background, examples and a reason for every rule. The work shows: The median SKILL.md is 198 words across the 57 pstack skills studied in December 2026; the longest two have 2,457 and 2,189 words. 3 of the 57 contain "for example", "e.g." or an Example heading. (pstack skill text, 2026; evidence PM-004, PM-006)
- People think: every change to one of these skills passes a blind eval, as Lauren Tan has said: "Every time I I modify a skill, I will run one of these uh like the EBAL playbook" (talk with the host Colin, third-party transcript, 2026; evidence W-037). The work shows: The message of the largest rewrite of the pstack skills, commit 2f87c85 of November 2026 with 1,381 deleted lines, names no eval. The count over all commits is at the job guide's key choice on proof. (pstack commit messages, 2026; evidence PM-017)
- People think: the method is to run dozens of agents at once; one recording of Lauren Tan is titled "Lauren Tan Reveals How 30+ AI Agents Ship PRs While You Sleep" by the channel that re-uploaded it. The work shows: 10 of the 32 task and helper skills studied in December 2026 spawn subagents; 22 do not spawn any themselves. In Lauren Tan's words: "You can't go to a hundred agents, spawn a hundred agents, when you don't even trust the output of one agent." (pstack skill text, 2026, and talk with the host Colin, third-party transcript, 2026; evidence SK-027, W-029)
- An AI assumes: working this way means a detailed plan and a well-kept rules file. In Lauren Tan's words: "i don't believe in planning. the best spec is code." (pstack README, 2026; evidence PM-035), later explained as "The truth is that I do plan, but I do so through code." (X article "The Complete Guide to pstack Pt. 2", read in a third-party mirror, 2026; evidence W-081). Of rules files and skills: "And then finally, you want to layer with a little bit of prose." (AI Engineer talk "All Code Is Slop, Except Mine", third-party transcript, 2026; evidence W-052)

## Cases

| Id | Year · what happened | Use it for |
| --- | --- | --- |
| C01 | 2026 · Sharpen: an agent's rewrite replaced by the original prompt | whether to keep the words a person wrote over an agent's paraphrase of them; a skill written as the user's own prompt. |
| C02 | 2026 · Ketchup: a word cap that made the model drop items | what a hard limit in a skill can cost; how to revise a skill from one named failure; when a skill should grow. |
| C03 | 2026 · Four skills cut from pipelines to short briefs | when to delete subagents, routing and reference files from a skill; how short a skill can be. |
| C04 | 2026 · Four principles restated as reasoning, then shortened | whether a rule should carry a reason, a deciding question or nothing; what to do with a list of banned mechanisms. |
| C05 | 2026 · Cuts checked against behaviour in seven skills | which lines of a skill can go; how to tell that a cut was safe. |
| C06 | 2026 · A cut that left a list numbered 1, 2, 4, 5 | what to check after cutting a skill. |
| C07 | 2026 · A help skill made to load only when typed | whether a skill should load from its description; how to measure that. |
| C08 | 2026 · Skill names: the failing check first, then the fix | moving a rule out of prose into a check; the order of check and fix. |
| C09 | 2026 · Adversarial review rebuilt around runs, then played down | whether to add a review step; what a reviewing agent's finding is worth without a run. |
| C10 | 2026 · Timers justified in comments | what agents do with a place to write justifications; turning a failure into a ban. |
| C11 | 2026 · Orchestrate: added, rebuilt on the harness's tools, deleted | custom tooling against what the harness already offers; when to delete a playbook. |

Each case is told in full in `cases.md`.

## Unsettled

- Asking the person. The pstack file worker.md, which every started agent is told to read, says "Never call a tool that shows a person a question." (pstack, November 2026; evidence PM-088, PM-049). A reference file of poteto-mode, last changed in September 2026, says "When in doubt, ask." (bugbot-triage reference, 2026; evidence PM-086). The reflect skill tells its agent to "wait for approval before editing any skill." (pstack skill text, 2026; evidence SK note on reflect), and the principle never-block-on-the-human keeps confirmation for "Irreversible actions (force-push, delete production data, send external messages)" (pstack skill text, 2026; evidence PR-052).
- Cleaning up afterwards. The first poteto-mode skill said, of the agent's reply: "Write the reply clean as you draft it. Don't write slop and strip it afterward. That cleanup pass has been measured to fail." (commit 24bd6eb, May 2026; evidence PM-068). The pstack guide of 2026 says "Comments need their own pass, and not from the agent that wrote them." (pstack guide, page 05, 2026; evidence PM-068), and the no-comments skill runs such a pass before review.
- Small changes. Lauren Tan said in 2026: "I like each PR to sort of atomically describe what that small piece of thing is doing, which also makes it easier for me to revert changes" (talk with the host Colin, third-party transcript; evidence W-041). Across the 71 commits that touch poteto-mode the median is 5 files and 44 changed lines, yet commit bf0c7cd of November 2026 changed 114 files, and several commits are ports of many changes at once from a private tree, such as "pstack: parity sweep with the private skill tree (#156)" (pstack history, 2026; evidence PM-083).
- Whether it carries over. Lauren Tan has said: "I work at a AI lab where we have unlimited tokens. So, uh I definitely cannot say that, you know, this is something everyone should do in the exact same way" (talk with the host Colin, third-party transcript, 2026; evidence W-046), and, asked about work that cannot be verified by a run: "I think it's a great question that I don't really have the answer to" (livestream of October 2026, third-party transcript; evidence W-024). Arjun Iyer, chief executive of Signadot, wrote in a sponsored article that the pull request count is "undeniably an outlier" (The New Stack, 2026; evidence W-110). The site theneuron.ai reported a test by Rob O'Shaughnessy in which a task took about 30 minutes without pstack and about an hour with it, and in which pstack caught three false claims by the agent; the researchers did not watch the video (theneuron.ai, 2026; evidence W-116).

## Jobs

| Job | File | Status |
| --- | --- | --- |
| Write a skill for a coding agent | `jobs/write-an-agent-skill.md` | tested |

Sources, test result and limits: `sources.md`.
