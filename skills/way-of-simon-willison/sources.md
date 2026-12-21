# Sources: Simon Willison

## Research date

2026-12-03

## Seen in the work

- The tools on tools.simonwillison.net: 243 of the 246 listed, first committed March 2024 to November 2026, with their code, 2024 to 2026, https://tools.simonwillison.net/ and https://github.com/simonw/tools
- The colophon page: the commit history of each tool, with prompts quoted in commit messages and links to transcripts, 2024 to 2026, https://tools.simonwillison.net/colophon
- Build transcripts exported to gists and shared chats: 94 for the 2024 tools, 61 for January to June 2025, 94 for July to December 2025, 40 first-build transcripts for 2026, https://gist.github.com/simonw and claude.ai or chatgpt.com share links named in the colophon
- The code of the 21 tools that send user input to a model, read in December 2026, https://github.com/simonw/tools
- write_docs.py, the script that writes the tool descriptions, versions of December 2025 and October 2026, https://github.com/simonw/tools
- The README of the tools repository, https://github.com/simonw/tools
- Commit messages and Hacker News comments in which he reports a fault in his own tools, 2024 to 2026, https://news.ycombinator.com/

## Only stated

- "Useful patterns for building HTML tools", 2025, https://simonwillison.net/2025/Dec/10/html-tools/
- "Here’s how I use LLMs to help me write code", 2025, https://simonwillison.net/2025/Mar/11/using-llms-for-code/
- "Not all AI-assisted programming is vibe coding", 2025, https://simonwillison.net/2025/Mar/19/vibe-coding/
- "Vibe engineering", 2025, https://simonwillison.net/2025/Oct/7/vibe-engineering/
- "Everything I built with Claude Artifacts this week", 2024, https://simonwillison.net/2024/Oct/21/claude-artifacts/
- Agentic Engineering Patterns, chapters "Prompts I use", "Agentic manual testing" and "GIF optimization tool", 2026, https://simonwillison.net/guides/agentic-engineering-patterns/
- "Built using my voice", 2026, https://simonwillison.net/2026/Oct/9/built-using-my-voice/
- Blog post on vibe coding and agentic engineering, 2026, https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/
- Weeknotes, 2024, https://simonwillison.net/2024/Sep/6/weeknotes/
- Blog post on schemas in `llm`, 2025, https://simonwillison.net/2025/Feb/28/llm-schemas/
- Blog post on the Turbo Pascal tool, 2026, https://simonwillison.net/2026/Mar/20/turbo-pascal/
- Blog post on direct browser access to the Anthropic API, 2024, https://simonwillison.net/2024/Aug/23/anthropic-dangerous-direct-browser-access/
- Blog post on the week-progress tool, 2026, https://simonwillison.net/2026/Nov/30/week-progress/
- Blog post on the Open Sauce schedule ("vibe scraping"), 2025, https://simonwillison.net/2025/Jul/17/vibe-scraping/
- His Hacker News comments on the tools collection, 2025 and 2026, https://news.ycombinator.com/
- A Hacker News comment by toastal on experimental tools in production, 2025, https://news.ycombinator.com/

## Dropped practices

- His own proxy server in front of a model API: last seen 22 August 2024, in the haiku tool.
- Hand-finishing a tool with issue-numbered commits: seen January to June 2024 only.
- Building or editing a tool by piping its file through his command-line tool `llm`: last seen May 2025, in annotated-presentations; in none of the 94 transcripts read for July to December 2025.
- Starting a new chat with the whole current file pasted in, for each change: in about 30 of 78 transcripts of the 2024 tools and about 16 of 61 of January to June 2025; later changes in the record go through coding agents.
- Exporting chat transcripts to gists: 69 links in July to December 2024, 4 in July to December 2025.
- Chat share links as the main record: 39 in January to June 2025, 10 in July to December 2026; prompts quoted in commits and coding-agent session links took their place.
- "no react" in first-commit prompts quoted in the colophon: 6 of 23 in January to June 2026, none of 23 in July to December 2026; in coding-agent first build prompts of 2026, 1 of 25. It is still typed to chat apps, so the job guide keeps it there.
- A long blog post for each tool: by 2026 most tools get a one-paragraph entry.
- Reviewing every line a model writes: he said in May 2026 that he no longer does; this is his statement, not a count.

## Test result

### Build a small single-page tool
- True to the evidence: pass. Every statement in the files was traced to the evidence.
- Close to the real work: closer. On three of his tools set aside unread, two blind judges scored the skill's work closer to what he actually did than the plain AI's.
- Usable piece: pass. In three realistic tasks, the skill's piece could be used with no serious fault.

The job is tested: it passed all three tests.

Status: tested.

## Limits

- Missing evidence: claude.ai/code session links in the colophon (11 on 2024 tools, 1 on January to June 2025, 19 on July to December 2025, 66 on 2026 tools) open only a sign-in page and could not be opened (a signed-in account got "This session couldn't be found"). The person who ran the build chose to go on without them and list the gap. So the newest practice is seen partly through prompts quoted in commit messages.
- Missing evidence: 5 Codex cloud share links ("unavailable"), 1 Gemini share ("Link doesn't exist"), 3 claude.site artifact pages that show no prompt, 1 claude.ai/share link behind a sign-in and 1 Copilot Workspace link with a placeholder ID. The person who ran the build chose to go on without them and list the gap.
- Counts from tool code describe the files as they stood in December 2026, not as first committed.
- Three tools (json-to-yaml, rich-text-to-markdown, html-table-extractor) were set aside unread for the tests, and so was the worked example of the post "Useful patterns for building HTML tools".
- The two "Never" items of the job guide rest on the 17 tools that run a generative model.
- The test of usable pieces, after one round of fixes, still found defects: check the hand-over notes on the build prompt (the standing style lines, and follow-ups that describe faults of this build) before you rely on them.
- The examples file holds each tool's code as it stood on 4 December 2026, which may hold later changes than the first build.
