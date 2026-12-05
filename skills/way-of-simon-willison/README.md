# way-of-simon-willison

<img src="https://raw.githubusercontent.com/gloriamu0001/tradecraft/main/docs/showcase/simon-willison-cover.png" alt="Paper cut-out of Simon Willison beside small browser-window tools, while a pelican rides a bicycle past. Text: way-of-simon-willison, built by tradecraft. Stamp: Tested." width="100%">

Simon Willison lists 246 small browser tools on his tools site, "built mostly with the help of LLMs"; this skill builds a small one-page tool for your own repeated task his way.

## What this skill does

You describe one chore you do again and again, with a real example of what goes in and what should come out. The skill hands you a finished tool (one HTML file you open in your browser), the build prompt that made it, so you can rebuild or change the tool in any AI chat app, and, when the task needs an AI model while the tool runs, the prompt the tool sends to that model. It also advises on making small browser tools with AI models. It works in your name, makes its picks in its own voice, gives what Simon Willison's work shows as the evidence for them when you ask why, and speaks about him in the third person.

## How to use it

Ask in your own words. The skill reads from your request which of three ways you want:

- Do it for me: "Build me a small tool where I paste our weekly order export and get a list of what each shop needs, ready to paste into an email."
- Work on it with me: "Let's build a little page together that turns my meeting notes into a task list." The skill stops at each of the job's five key decisions (whether the tool calls an AI model, how the build prompt is worded, live result or button, what the page remembers, whether the AI prompt can be edited on the page), shows two or three options with its pick, and you decide.
- Advise me: "Should my tool call the AI itself, or just give me a prompt to paste into ChatGPT?"

## One worked example

A bakery owner with three shops asked for a way to turn the week's customer comments into themes with real quotes for the managers, with no API key and only ChatGPT in the browser. The skill delivered:

- a one-file page, `comment-summary-prompt.html`, where the comments are pasted, an editable prompt sits below with a "Reset prompt" link, and one button copies prompt and comments together for ChatGPT;
- the build prompt: a few standing style lines, a first prompt of a few sentences with the four sample comments pasted under it, and three one-line follow-ups that fixed what running it showed;
- the prompt the page gives to the AI, the same text as on the page.

Its listed decisions: no model call from the page, because there is no API key; the prompt shown and editable; nothing kept between visits. It held back a count per shop and a button that opens ChatGPT, and it reminded the owner to check each quote against the export.

## How it was tested

Fresh AI agents that had not seen the build tested the skill three ways, and it passed all three: every statement about Simon Willison is in the evidence; its work is closer to his real work than plain Claude's; and its finished pieces are usable as they are.

Trade-offs of working his way, found in the tests:
- **The build prompt is the real sequence of messages, not one tidy prompt,** so rebuilding takes several messages. Ask for the follow-ups to be folded into one prompt if you prefer.
- **A line naming the AI model that wrote the tool sits among the prompts.** Leave it out when you paste.
- **A tool that calls an AI offers a fixed list of model names.** When a model is retired, send a one-line follow-up that updates the list.

## Limits

- The standing style lines (Helvetica, 16px boxes, works on a phone) are defaults the skill adds. Delete any you don't want before you paste them.
- Most of Simon Willison's newest coding-agent sessions are private, so his 2026 practice is seen partly through prompts quoted in his commit messages.
- The skill is for low-stakes tools for your own use or a small team. A tool that many people rely on, or that touches money or private records, needs review by someone who can read the code.
- When the tool calls an AI model with your API key, the key stays in your browser, and anyone who uses your computer's browser could find it if you tick "Remember".

## Install

Install it with the tradecraft plugin in Claude Code, or upload `way-of-simon-willison.zip` from the tradecraft releases page in the Claude app. The skill needs nothing outside its folder.

The published copy leaves out the build notes (`research/`). **License note:** `jobs/build-a-single-page-tool-examples.md` quotes Simon Willison's own prompts and tool code. The code comes from github.com/simonw/tools under the Apache License 2.0 and stays under that license, not under this skill's license. The prompts remain his. If you pass the skill on, keep this note with it.

## Add another job

The build notes are not published, so this copy cannot grow a second job. To build a skill for another of his jobs, or for another expert, run tradecraft.
