# Sources: Lauren Tan

## Research date

2026-12-19

## Seen in the work

- pstack plugin, the skills and playbooks that shipped under Lauren Tan's name: 57 SKILL.md files, 22 poteto-mode playbooks, 2 agent files and the benny automation, May to December 2026, https://github.com/cursor/plugins/tree/main/pstack (studied at commit 37a77f7 of 2026-12-18; MIT licence)
- pstack commit history: 179 commits touching `pstack/`, 173 of them by Lauren Tan, 2026-05-22 to 2026-12-03, with their messages and diffs, https://github.com/cursor/plugins/commits/main/pstack
- Three skills of pstack (figure-it-out, blast-radius, correct) were set aside unread for the tests and are not a source of this skill.

## Only stated

- pstack README and guide (pages 01 to 10) and the poteto-help references, 2026, https://github.com/cursor/plugins/blob/main/pstack/docs/guide/README.md
- "The Complete Guide to pstack", Pt. 1 (2026-08-31) and Pt. 2 (2026-09-09), X articles by Lauren Tan, read in a third-party mirror, https://archive.codenewsletter.ai/2094457600259842065 and https://archive.codenewsletter.ai/2097732320606507506
- The post on the Cursor Compile London talk turned livestream, 2026-09-21, read in a third-party mirror, https://archive.codenewsletter.ai/2102050467505430555
- AI Engineer talk "All Code Is Slop, Except Mine" (title written with a bracketed "Except Mine"), 2026-11-14, third-party transcript, https://sozai.app/transcript/all-code-is-slop-lauren-tan-spacexsi/
- Talk with the host Colin, 2026, third-party transcript, https://sozai.app/transcript/spacex-ai-engineer-lauren-tan-part-1/
- Livestream of October 2026 (date inferred from a listing), third-party transcript, https://sozai.app/transcript/lauren-tan-30-ai-agents-ship-prs/
- YC Lightcone episode "The Rise Of AI Coworkers", 2026, third-party transcript, https://sozai.app/transcript/rise-of-ai-coworkers/
- Interviews on poteto.fyi, 2026, read in short excerpts only, https://poteto.fyi/en/interviews/why-ai-agents-are-turning-into-bots-lauren-tan-and-matt-palmer/
- React Compiler v1.0 post, co-authored, 2025-10-07, https://react.dev/blog/2025/10/07/react-compiler-1
- Arjun Iyer, "agentic verification" article (sponsored), The New Stack, 2026, https://thenewstack.io/agentic-verification-distributed-systems/
- Grant Harvey, "pstack explained", The Neuron, 2026-09-10, used only to find originals and for one reported test, https://www.theneuron.ai/explainer-articles/pstack-explained-lauren-tans-system-for-trustworthy-ai-agents/

## Dropped practices

- Subagent pipelines inside helper skills: the investigators and synthesizer of why, the three reviewers of reflect and the five phases of architect were deleted in commits bf0c7cd (2026-11-14) and 2f87c85 (2026-11-16).
- The Orchestrate playbook and its orch command-line tool: added 2026-08-02, made agentic in c742dd6 (2026-10-27), deleted in 2f87c85 (2026-11-16).
- Graphite for stacked pull requests: dropped in ce649c0 (2026-10-13).
- `/goal` for autopilot runs: dropped in 23e4138 (2026-10-02) for `/loop 1h`.
- A rule that stopped an autonomous run after two iterations without progress: dropped in b64f02a (June 2026).
- A plan-checker script for multi-PR plans: deleted in 2f87c85 (2026-11-16).
- Frontmatter keys that Cursor ignores (mode, reminder): added 0dda29e (2026-07-09), dropped b93e811 (2026-10-13).
- `skip: <reason>` lines, the "hardest tasks" model tier and the rule to use fast mode only when urgent were dropped from poteto-mode during 2026; the build notes hold the commits.

## Test result

### Write a skill for a coding agent
- True to the evidence: pass. A fresh agent traced 175 statements in the skill's files and 16 were corrected; a second fresh agent re-traced the corrected lines and one clause was removed. In the six job answers and the one answer with no record, the first checker listed 6 sentences about Lauren Tan and the second 5; neither found one that went beyond the files in a way a reader would act on. The share rests on few sentences, all in one answer, because the job answers kept her out of the piece.
- Close to the real work: closer. On three skills of hers that were set aside unread, the first judge scored the skill's pieces 21 and the plain AI's 15 of 36; the second judge 22 and 14. The average lead of 7 is above a tenth of the highest total. One judge per model scored all three tasks. This measured the skill before the fix round.
- Usable piece: pass. It passed after one fix round. In the first run the skill's pieces had two serious faults of their own: a reason saying a check already ran in CI, which the user never said, and a user's command changed from memory. Two instruction sentences were added to the job guide; they hold no statement about Lauren Tan and were not re-traced. In the rerun of the skill's three pieces, against the same plain pieces, the judge found no serious fault of the skill's own and would use each piece as it is or after a small edit.

tested

## Limits

- Lauren Tan's own agent sessions and internal codebases are private, and the pull request pages on GitHub could not be read from this build (only the squash-commit messages), so how she runs agents day to day is seen only through what she says and through the skills themselves.
- Many pstack commits name "Cursor Agent" as co-author. The skill describes what shipped under her name, not what she typed by hand.
- No drafts or recordings of her writing a skill were found, so the order of the steps in the job guide is this skill's own method; the history shows how finished skills were revised.
- The commits that cut text say the cuts were checked against agent behaviour, but no eval data is in the repository.
- Her output numbers (pull requests a month, revert rate) are her own reports, and nobody has checked them independently.
- Her talks were read in third-party transcripts with visible errors, and her X articles in a third-party mirror; X itself, her LinkedIn and the videos could not be read.
- The build departed from tradecraft's method in three places: the evidence file is the four note files joined (they were already written one row per finding); the builder checked the Fable 5.2 extraction only through the trace, not by its own read; and the stand-in users answered from the task alone for the three set-aside tasks, so those pieces were written with few facts from the user.
