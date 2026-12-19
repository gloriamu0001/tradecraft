# Cases: Lauren Tan

Commits are in the repository github.com/cursor/plugins, under the path `pstack/`. Many of them name "Cursor Agent" as co-author: each case tells what shipped under Lauren Tan's name.

## C01 · 2026 · Sharpen: an agent's rewrite replaced by the original prompt
- Kind: reversal
- Situation: On 13 October 2026 three prompt-rewriting skills (/deeper, /higher, /wider) were folded into one, /sharpen. Its text of 133 words told the agent to deepen the task in place, and ended "then do the work. Don't hand back a rewritten prompt." The options were to keep that version or to go back to the prompt the skill had started from.
- What they did: Commit 75fabac (18 October) removed the sentence that forbade a rewritten prompt. Commit 88d4751 (19 October) put back what its message calls "the original prompt", written in the user's first person ("I want a deeper version of this task, not a bigger one."), and set its four asks as a numbered list. The record does not say who first wrote that prompt.
- Their own words: "Adds "do four things" so a complete sentence introduces the list. Every other word is unchanged." (message of commit 88d4751)
- What followed: The skill had 118 words after the restore and has 144 since 14 November 2026, when one paragraph on prototypes was added. On 23 November a second skill, reframe, was rewritten "as a meta-prompt like sharpen" and restored to its earlier body within the same pull request.
- Use it for: whether to keep the words a person wrote over an agent's paraphrase of them; a skill written as the user's own prompt.
- Source: pstack history, commits 79afd75, 75fabac, 88d4751, bf0c7cd and 2dd5c0c, 2026, github.com/cursor/plugins (evidence SK-040, SK-014)

## C02 · 2026 · Ketchup: a word cap that made the model drop items
- Kind: failure
- Situation: The ketchup skill, which catches a user up on what changed in a chat, was added on 10 October 2026 with 349 words. On 13 October commit c86f349 set a cap: "Keep the whole reply well under 150 words, counting the words inside visuals and tables."
- What they did: Four days later commit 16541c6 named what the cap had done to the model's replies and removed its effect: each item waiting on the user gets its own bullet, and the reply may "grow with the item count". Commit bc14437 then said outright that the skill never cuts items to stay under a word count.
- Their own words: "The 150-word cap and the two-line action item made the model fold a set of PRs into a count and send the rest of the calls to a linked file." (message of commit 16541c6)
- What followed: The skill grew from 349 to 1,197 words in 7 commits over 8 days. Its limits are now set part by part, such as "Keep what happened under 100 words" and "Give each item about 30 words".
- Use it for: what a hard limit in a skill can cost; how to revise a skill from one named failure; when a skill should grow.
- Source: pstack history, commits 978ca6e, c86f349, 16541c6 and bc14437, 2026, github.com/cursor/plugins (evidence SK-038, SK note on ketchup)

## C03 · 2026 · Four skills cut from pipelines to short briefs
- Kind: reversal
- Situation: By November 2026 four pstack helper skills had grown into small pipelines. The why skill held 7,884 words with its 12 reference files, and ran investigators and a synthesizer. reflect ran three reviewers and a synthesizer. architect had five phases. how had explorers, a complexity gate and two prompt templates.
- What they did: Commit bf0c7cd (14 November) cut why to one paragraph, 89 words with its frontmatter, and how from 1,047 to 183 words. Commit 2f87c85 (16 November) cut reflect from 3,107 to 226 words and architect from 2,228 to 113.
- Their own words: "The investigators, the synthesizer, the model routing, the output format, and the files under references/ are deleted." (message of commit bf0c7cd, on why)
- What followed: The router skill no longer runs how; six playbooks now tell the agent to trace the code itself. Fan-out to several agents stays in arena, swarm and interrogate, and in other skills such as automate-me, recall and maintain-verification-skill: 10 of the 32 task and helper skills spawn subagents (evidence SK-027). The commit messages say what was cut and not why, and the repository holds no measurement of the skills' results before or after.
- Use it for: when to delete subagents, routing and reference files from a skill; how short a skill can be.
- Source: pstack history, commits bf0c7cd and 2f87c85, 2026, github.com/cursor/plugins (evidence SK-035, SK-029, PM-105, PM-106)

## C04 · 2026 · Four principles restated as reasoning, then shortened
- Kind: reversal
- Situation: Four principle skills told the agent which mechanisms to use or to avoid. One listed Jest matchers that a test must not rely on; another said "Do not add guards (adding a nil check to silence a crash is a symptom fix)".
- What they did: Commit e5136d8 (14 October 2026) replaced each mechanism with a way to decide. The matcher list became "Judge each test against two imagined edits": break the behaviour, then change the internals. The ban on guards became a question: "Ask whether the state that triggered the symptom is legitimate." The principle skills grew from 5,093 to 5,539 words in that commit.
- Their own words: "each banned or prescribed specific mechanisms (matcher names, nil-check guards, an actor census, PID locks)." (message of commit e5136d8)
- What followed: A month later commit 2f87c85 replaced the bodies of 14 principle skills "with shorter texts that keep each rule and its test". The principle skills fell from 5,147 to 3,325 words, and the files with a labelled "Why:" line from 9 to 2. The deciding tests stayed; most of the reason prose went.
- Use it for: whether a rule should carry a reason, a deciding question or nothing; what to do with a list of banned mechanisms.
- Source: pstack history, commits e5136d8 and 2f87c85, 2026, github.com/cursor/plugins (evidence PR-046, PR-049, PM-003)

## C05 · 2026 · Cuts checked against behaviour in seven skills
- Kind: success
- Situation: In early October 2026 the principle skills were at their longest, 6,246 words in all. The question was which lines an agent needed, and which it followed anyway.
- What they did: Commit 08bd59b (11 October), "cut unneeded sections from seven skills", changed 11 files with 2 lines added and 178 deleted. It removed "restated rules, generic search steps, evidence checklists, and return-format blocks". In four principle skills it removed the headline rule from the body.
- Their own words: "Each cut was checked against the skill's behavior before and after removal, and cuts that changed behavior were kept out." (message of commit 08bd59b)
- What followed: The principle exhaust-the-design-space has had a body of 20 words since then; its rule stands in its description. In 5 of the 24 principle skills the main rule now appears only in the description. The commit does not say how the check was run, and its results are not in the repository.
- Use it for: which lines of a skill can go; how to tell that a cut was safe.
- Source: pstack history, commit 08bd59b, 2026, github.com/cursor/plugins (evidence PR-045, PR-035, PM-020)

## C06 · 2026 · A cut that left a list numbered 1, 2, 4, 5
- Kind: failure
- Situation: Commit 99743e9 (15 October 2026) cut "marginal sections from four skills", the swarm skill among them.
- What they did: Eight days later commit e73df47 repaired what the cut had left behind in swarm: the numbering of one list, and a mention of "the table" in a later phase whose introducing sentence was gone.
- Their own words: "#634 cut Phase A item 3 and left the list numbered 1, 2, 4, 5" (message of commit e73df47)
- What followed: The same kind of repair appears once more in the record. A pass in September 2026 removed a paragraph that another file still pointed to, and the paragraph was put back with the note "The chooser is a rule, not a restatement, and no other file states it." (message of commit e8d856f).
- Use it for: what to check after cutting a skill.
- Source: pstack history, commits 99743e9, e73df47 and e8d856f, 2026, github.com/cursor/plugins (evidence SK-037)

## C07 · 2026 · A help skill made to load only when typed
- Kind: success
- Situation: The poteto-help skill was added on 4 October 2026 and loaded from its description, so the description was in the skill list of every session. An earlier pull request had measured that description at 72 tokens.
- What they did: Commit 00b52d9 (5 October) made the skill typed-only, and its pull request text reports a count from before and after the change.
- Their own words: "In the Cursor CLI, with the skill installed in a scratch project, the old skill loaded on 5 of 7 runs of pstack help questions. The new skill loaded on 0 of 7." (pull request text of commit 00b52d9)
- What followed: The loading of the other skills is counted at the job guide's key choice on loading.
- Use it for: whether a skill should load from its description; how to measure that.
- Source: pstack history, commit 00b52d9, 2026, github.com/cursor/plugins (evidence SK-001, SK-046)

## C08 · 2026 · Skill names: the failing check first, then the fix
- Kind: success
- Situation: Two pstack skills carried display names in their frontmatter, "Make Bot UI" and "Poteto Mode". Cursor runs a skill by its folder name and Claude Code lists it by its `name`, so a skill named `Poteto Mode` appeared there as `/pstack:Poteto Mode`, which was read as an unknown command.
- What they did: Commit a968159 (17 October 2026) did not add a sentence to a guide. It made the generator fail on any skill whose name differs from its folder, ran that check in CI, and let it fail on the two skills before the next commit renamed them.
- Their own words: "The generator now fails on any pstack skill that breaks that rule. CI runs it with --check. This commit fails on `make-bot-ui` and `poteto-mode`; the next commit renames them." (message of commit a968159)
- What followed: All 57 skills studied in December 2026 have a `name` and a `description` in their frontmatter.
- Use it for: moving a rule out of prose into a check; the order of check and fix.
- Source: pstack history, commit a968159, 2026, github.com/cursor/plugins (evidence SK-006, PM-007, PM-108)

## C09 · 2026 · Adversarial review rebuilt around runs, then played down
- Kind: reversal
- Situation: The interrogate skill shipped in May 2026 as a review of a change by several models. Its reviewers sorted findings into four buckets by a rubric, and with its 4 reference files it held 3,143 words in mid-October 2026, and 2,959 after a cut on 15 October.
- What they did: Commit ab1f702 (27 October 2026) cut it from 2,959 to 384 words and changed what counts as a finding: "adversaries prove each finding with a run, and the lead keeps only findings a rerun confirms." The reviewer and rubric files were dropped.
- Their own words: "adversarial review is that was like quite hot like many months ago. I've actually kind of uh withdrawn a little bit from that because I find that when you do that, I mean, it's still valuable, but I think you run the risk of overfitting" (YC Lightcone episode "The Rise Of AI Coworkers", third-party transcript, November 2026)
- What followed: interrogate is still in pstack in December 2026. Its brief to the adversaries tells them to leave out anything they did not run, and allows an empty result.
- Use it for: whether to add a review step; what a reviewing agent's finding is worth without a run.
- Source: pstack history, commit ab1f702, 2026, github.com/cursor/plugins; YC Lightcone, "The Rise Of AI Coworkers", 2026, https://www.youtube.com/watch?v=y1-9yeYLJUo, read as a third-party transcript (evidence W-101, SK note on interrogate)

## C10 · 2026 · Timers justified in comments
- Kind: failure
- Situation: Lauren Tan told this in a talk of November 2026; no other account was found. At Cursor, agents met a clash with the chosen architecture, patched around it with timers, and wrote comments that justified the patches. In the talk's words, "our choice of architecture actually made both the client and the agent performance much worse."
- What they did: By that account, the team decided "to just ban 99% of comments" in the Grok Bot codebase, and wrote lint rules whose error messages tell the agent to fix the root cause.
- Their own words: "it gives an agent the an escape hatch to justify not doing the right thing because it's hard." (AI Engineer talk "All Code Is Slop, Except Mine", third-party transcript, 2026)
- What followed: pstack has shipped a no-comments skill and a comment-removing agent since August 2026. The talk gives no numbers for the effect of the ban.
- Use it for: what agents do with a place to write justifications; turning a failure into a ban.
- Source: AI Engineer talk "All Code Is Slop, Except Mine", AI Engineer, 2026, https://www.youtube.com/watch?v=O_zcc6Xl12g, read as a third-party transcript (evidence W-057, W-058)

## C11 · 2026 · Orchestrate: added, rebuilt on the harness's tools, deleted
- Kind: reversal
- Situation: The Orchestrate playbook was added on 2 August 2026 for large programmes of work. It came with a coordinator command-line tool of its own.
- What they did: Commit c742dd6 (27 October 2026) rewrote the playbook to use the coordinator agent's own tools and deleted the scripts, 6,390 changed lines in 16 files. Commit 2f87c85 (16 November) deleted the playbook.
- Their own words: "It no longer calls the orch CLI, so the orch scripts and their test entry are removed." (message of commit c742dd6)
- What followed: The playbook lasted three and a half months. The set of playbooks went from 23 to 22.
- Use it for: custom tooling against what the harness already offers; when to delete a playbook.
- Source: pstack history, commits 99559f2, c742dd6 and 2f87c85, 2026, github.com/cursor/plugins (evidence PM-102, PM-029)
