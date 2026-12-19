<div align="center">

# tradecraft

**Name an expert whose work you admire. tradecraft studies what they actually do and builds a skill that does one real job their way, then tests it against plain Claude.**

It works from the expert's real work, keeps only what plain Claude would not do anyway, and hands you a tested skill you can use in your own name.

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/gloriamu0001/tradecraft)](https://github.com/gloriamu0001/tradecraft/releases/latest)
![Built for Claude Code](https://img.shields.io/badge/built%20for-Claude%20Code-D97757)
[![Security scan](https://github.com/gloriamu0001/tradecraft/actions/workflows/scan.yml/badge.svg)](https://github.com/gloriamu0001/tradecraft/actions/workflows/scan.yml)

[Landing page](https://gloriamu0001.github.io/tradecraft/) · [The showcases](#the-showcase-simon-willison) · [Install](#install) · [Never used a terminal? Start here](docs/getting-started.md)

<img src="docs/social-preview.png" alt="tradecraft: build an AI skill that does one job the way a named expert does it" width="100%">

</div>

---

## Why tradecraft

Most "think like an expert" prompts copy what experts say about their work. What they say is seldom what they do. tradecraft works from the evidence of what they do: their finished work, the drafts behind it, and the decisions they made. It keeps only what plain Claude would not do anyway. Then it tests the result.

- **Built from the work.** Every statement about the expert traces to a source.
- **Only the difference.** Before research, tradecraft does the job twice with no skill. Anything plain Claude already does is left out.
- **Finished work.** The skill hands you the piece you asked for, in your name, ready to use.
- **An honest label.** Fresh AI agents test every built skill three ways. Each job gets one of three labels: tested, usable with named caveats, or not proven.

## What you get

**tradecraft is the skill.** You name a person. It picks one job with you, researches their public work, writes a new skill that does that job their way, tests it and installs it. It runs in Claude Code: the terminal app, or the Code tab of the Claude desktop app.

**[`way-of-simon-willison`](skills/way-of-simon-willison/SKILL.md) is an example of what tradecraft produces.** It is included so you can try a built skill before you run a build. It builds a small one-page web tool for a task you repeat, the way Simon Willison does, and hands you the tool and the prompt that made it. It runs in Claude Code and in the Claude app.

**[`way-of-paul-graham`](skills/way-of-paul-graham/SKILL.md) is a second example.** It judges your startup (an idea, a product or an application) and writes you a few plain sentences: where it stands or what is wrong, and the one thing to do next, the way Paul Graham's feedback to founders does. Its label is "not proven": see [A second showcase: Paul Graham](#a-second-showcase-paul-graham).

**[`way-of-lauren-tan`](skills/way-of-lauren-tan/SKILL.md) is a third example.** It writes a skill for your coding agent, for one engineering task the agent keeps getting wrong, the way Lauren Tan (poteto) writes the skills in their pstack plugin: short, loaded only when named, with rules turned into checks that fail and proof by a run. Label: tested. See [A third showcase: Lauren Tan](#a-third-showcase-lauren-tan).

## How a build runs

You have one conversation with tradecraft at the start. After that it works on its own, and asks again only if it cannot read a key source.

| Step | What happens | Model |
| --- | --- | --- |
| 1. Align | It writes down what it already believes, scans the record and counts the real examples of each job. You choose the job | Opus |
| 2. Research | It collects every reachable example with its evidence, sets two or three aside for the tests, does the job twice with no skill, and condenses the notes | Opus to read, Sonnet to fetch pages |
| 3. Extract | It sorts every finding against the runs with no skill and writes the job guide and the profile | Fable, Anthropic's strongest reasoning model, set to think hard |
| 4. Package | It fills the templates, checks the structure and traces every statement to the evidence | Opus |
| 5. Test and hand over | Fresh agents run the three tests. One round of fixes. It labels the job and writes the hand-over | Opus and Sonnet as the two judges |

**What a build needs.** Claude Code, with helper agents and web search allowed, and a plan that includes Opus, Sonnet and Fable. A full build uses about 100 to 150 million tokens, counting tradecraft's own conversation and its helper agents. That is an estimate from the example builds, not a measurement: the host they ran on does not report a build's total, and an earlier figure that counted only each helper's last call was far too low. tradecraft warns you on its first screen that a build is long and uses a lot of your plan, before you commit. To use fewer tokens, start Claude Code on a cheaper model and tell tradecraft at the start which models to use for its helpers. It keeps its test agents on the stronger models, so the test results stay trustworthy.

## The showcase: Simon Willison

<img src="docs/showcase/simon-willison-cover.png" alt="Paper cut-out of Simon Willison beside small browser-window tools, while a pelican rides a bicycle past. Text: way-of-simon-willison, built by tradecraft. Stamp: Tested." width="100%">

Simon Willison builds small one-page web tools with AI and publishes how he made each one. tradecraft studied that record and built [`way-of-simon-willison`](skills/way-of-simon-willison/SKILL.md). Its job: build a small one-page tool for one task you repeat, and hand over the tool and the prompt that made it.

### How Simon Willison works

Five slides on how Simon Willison works, drawn from his public work: how he writes, his working steps, his decisions and the bets behind them. The skill's job, building small one-page tools, is one part of that. [Download the slides (PDF)](https://gloriamu0001.github.io/tradecraft/showcase/simon-willison-way-of-working.pdf).

<details>
<summary><b>See the five slides</b></summary>

<img src="docs/showcase/slide-1.jpg" alt="Slide 1. Simon Willison: testing new AI models and building software with coding agents." width="100%">

<img src="docs/showcase/slide-2.jpg" alt="Slide 2. Style: plain posts that show the test, its cost and its flaw." width="100%">

<img src="docs/showcase/slide-3.jpg" alt="Slide 3. Method: same tests for every model; proof before code is shared." width="100%">

<img src="docs/showcase/slide-4.jpg" alt="Slide 4. Judgment: trust own runs, compare cost per task, require proof." width="100%">

<img src="docs/showcase/slide-5.jpg" alt="Slide 5. Strategy: publish the full record so others can reuse it." width="100%">

</details>

### The three tests

Fresh AI agents that had not seen the build tested the skill three ways, and it passed all three:

- Is every statement about Simon Willison in the evidence?
- Is its work closer to his real work than plain Claude's?
- Is the finished piece usable?

### The same request, three ways

We gave the same requests to three contestants, all on Claude Opus: tradecraft's skill, another open-source expert skill of Simon Willison, and Claude with no skill. Two requests asked for advice. A third asked tradecraft's skill and Claude with no skill to build a quote tool.

**tradecraft's skill gave advice that follows how Simon Willison actually works.** Keep the build prompt to a few plain sentences and give the AI no role. Decide first whether the tool needs AI at all. Let the page update as you paste, instead of adding a button. The other expert skill repeated his best-known public ideas, many of them from memory. Claude with no skill gave sound but generic advice.

Open each answer to read it in full:

#### General tips for building with AI

> I'm not a programmer, but I want to build small things with AI for my own work (I write online and do consulting). What are your most useful tips for building things with AI?

<details>
<summary><b>tradecraft's skill</b></summary>

Here's what I'd tell anyone who isn't a programmer and wants small, useful tools for their own work.

**1. Pick one chore you repeat, and keep the tool to that.** The best first tools are tiny: you paste something in and get something back that's ready to use. For writing and consulting, that could be rough meeting notes turned into a follow-up email draft, a draft checked against your style rules, or tracked hours turned into an invoice table. Those are my own examples, not a list you have to follow. If a tool tries to do three jobs, it usually does none of them well.

**2. Ask for a one-page web tool.** Ask the AI for "one HTML file I can download." It's a single file that opens in your browser with nothing to install, and it keeps working when the chat app is down. Save it on your own computer rather than relying on the copy inside the chat.

**3. Ask the way you'd say it out loud.** Use a few sentences: what you paste in, what the page shows, and the exact label of each button. Here's an example I wrote:

> Build a tool where I paste in my rough meeting notes and it shows them as a tidy bullet list below, with a "Copy" button whose label changes to "Copied". No React, one HTML file I can download.

You don't need a long spec, numbered rules, or "You are an expert…" at the start.

**4. Paste a real example.** Include one real sample of your input, with private names changed. It works better than any description you could write.

**5. If you're not sure it can be done, ask before it builds.** "Is this feasible? What are the options? Don't write code yet." Then pick one and say "build it."

**6. Try it on your real example before you trust it.** It isn't working until you've run it.

**7. Fix one thing at a time.** Send short follow-ups, one change each. When something breaks, paste the exact error message or the wrong output. Don't describe it. If two fixes fail, stop patching. Ask it to explain how the code works now, ask for a fresh rewrite, or paste the whole file into a different AI.

**8. Cut what you didn't ask for.** AI tends to add settings panels and extra features. Ask it to remove them. Simpler tools break less.

**9. Use AI inside the tool only when the task needs judgement.** Reformatting, counting and extracting work better with plain rules and no AI. For summarising or rewording, the easiest option is a page that combines your text with a ready-made prompt. You click Copy and paste the result into ChatGPT or Claude, so you don't need an API key (a paid account with an AI provider that lets a tool use the AI directly). Keep that prompt visible and editable on the page. To improve it, paste one bad result and say what was wrong with it.

**10. Keep your prompts.** Save the prompt and follow-ups that built each tool next to the file. To change a tool later, give the AI the file plus your change in a sentence or two.

**11. Know where "good enough" stops.** For low-stakes tools that only you use, "it visibly works" is fine. If clients will rely on it, or money or confidential client material goes through it, have someone who reads code look at it. Also check whether your client agreements allow pasting their material into an AI at all.

If you tell me one chore you repeat, with a real example, I'll build the tool and give you the prompts that made it.

Ask me why, and I'll show what Simon Willison's work shows behind any point.

</details>

<details>
<summary><b>Another expert skill</b></summary>

*This is a perspective distilled from Simon Willison's public words and actions. It isn't the man himself.*

Here's what I'd tell someone in your position, roughly in order of how much it matters.

**1. Start with tiny, single-page tools that only affect you.** Most of what I build with AI is small throwaway utilities. I built about 110 of them in 2025, and plenty are a single HTML page that runs in the browser. Examples would be a word counter that flags your filler phrases, a tool that turns a client call transcript into a tidy summary template, or a headline length checker. If it breaks, nobody gets hurt. My rule is "For low stakes projects and prototypes why not just let it rip?" From memory: ask for "a single HTML file, no build step, no server." That keeps things simple enough that you never have to install anything.

**2. Build the thing you think isn't worth building.** Code is so cheap now that the old maths is wrong. Whenever your instinct says "don't build that, it's not worth the time," send the prompt anyway. The worst case is five minutes lost.

**3. Judge the output, not the code.** You can't read the code, and that's fine. You can check whether it works. Run it on real inputs and compare the result with what you'd get by hand. Ask the AI to show you it working with a few examples. I want proof, not prose. Also, these tools multiply what you already know. You're an expert in writing and consulting, so build tools whose output you can judge in those areas.

Even experts get caught out. In 2024 I filed a bug report against GitHub, and it turned out Claude had written the wrong code in my own tests. Python and SQLite are my bread and butter. I said at the time: "I should know better than most people that you have to check everything these things do, and it had caught me out."

**4. Draw a hard line at other people's data.** Client information, payments, logins and anything shared with other people is where you stop vibe coding. Either learn enough to answer for it or hire someone. I said it in 2026: "I can plumb my house if I watch enough YouTube videos on plumbing. I would rather hire a plumber."

**5. Watch out for the lethal trifecta.** Sooner or later you'll be tempted to connect an AI assistant to your email or client files. Danger comes when one system has three things at once:

- **Private data**: your inbox, your files.
- **Untrusted content**: emails or web pages from strangers.
- **A way to send data out**: replying, posting, fetching links.

A stranger can hide instructions in an email, and the AI may follow them. No filter reliably stops that, and in security 95% is a failing grade. If you set something like this up, take away one of the three.

**6. Don't let it speak for you.** You write online, so this one is yours. My policy is that if text expresses opinions or uses "I," then I wrote it. AI can tidy up, summarise or draft documentation. It shouldn't invent your opinions or your reasons. Passing on unreviewed AI output to readers or clients is rude, and your credibility is the asset you can't rebuild cheaply.

**7. Write down what worked.** Every time a prompt produces something useful, save it, ideally in a short public post. My write-ups of things I've learned mostly take under 10 minutes. After a year you'll have your own library of recipes that you, your readers and future AI tools can reuse. As a writer, you'll also find these posts make good content.

**A caveat about me:** I've been programming for over 25 years, and my prompts lean on that heavily. I can often tell from the feel of something that it's wrong before I could tell you why. You won't have that instinct yet, so be more suspicious than I am. Some critics argue my "expertise amplifies" framing blames users for the tools' failures. They have a point. If something keeps going wrong, it may be the tool and not you.

</details>

<details>
<summary><b>Claude with no skill</b></summary>

Here's what tends to matter most for non-programmers building tools for their own work:

**Start with the right kind of project**

- **Automate something you already do by hand.** The best first projects come from your own annoyances: reformatting drafts, turning client notes into a summary template, tracking invoices, pulling quotes from transcripts. You already know what "correct" looks like, so you can tell when the AI gets it wrong.
- **Start embarrassingly small.** "A page where I paste a transcript and get the 5 best pull quotes" beats "a full client portal." Get one small thing working, then add to it.
- **Prefer things that run on your own computer or in one web page.** A single HTML file you open in your browser, or a small script, has no servers, logins, or monthly bills. Things that handle client data online, take payments, or need user accounts are where non-programmers get into trouble. Put those off until later, or get help with them.

**Describe what you want like a client brief**

You already write briefs for a living, and the same skill applies here:

- **Say what goes in and what comes out.** For example: "I'll paste a messy Zoom transcript. I want a table with columns for speaker, topic, and any action items with dates."
- **Give a real example.** Paste an actual sample input (with private details removed) and show what a good result would look like. This helps more than anything else.
- **Say who it's for and how you'll use it.** "Just me, on my Mac, a few times a week" leads to a much simpler build than "my clients will use this."
- **Ask the AI to ask *you* questions first.** "Before building anything, ask me whatever you need to know." This catches misunderstandings early.

**Work in small loops**

- **Build one step at a time, and test after each.** Don't ask for ten features at once. Add one, try it, then move on.
- **When something breaks, paste the exact error message** or describe exactly what happened ("I clicked Save and nothing happened"). "It doesn't work" gives the AI nothing to go on.
- **If it keeps going in circles, start a fresh conversation.** Write a short summary of what works and what doesn't, and begin again. Long, tangled conversations make the AI worse.
- **Keep copies of working versions.** Before a big change, save a copy (`tool-v3-working.html`). Then you can always go back.

**Stay in control**

- **Ask it to explain in plain English.** "What does this do, step by step? What could go wrong?" You don't have to understand the code, but you should understand what it does.
- **Be careful with anything that deletes, sends, or publishes.** Test on copies of your files. Have it show you a preview before it emails anyone or overwrites anything.
- **Watch your private data.** Don't paste client confidential info, passwords, or API keys into tools carelessly, and don't let a tool you built upload client data anywhere unless you understand where it goes.
- **Check the output, especially facts.** For writing work, AI can confidently invent quotes, stats, and sources. Use it for structure and drafting, and verify anything factual yourself.

**Ideas that suit your work**

- A **"voice checker"**: paste a draft and get it flagged against your own style rules (banned words, sentence length, your usual tone).
- A **transcript-to-deliverable tool**: client call notes become a formatted summary and next steps in your template.
- A **content repurposer**: one long post becomes a newsletter blurb, social posts, and an outline, all in your format.
- A **simple tracker**: one page for clients, invoices, or article pitches that saves to a file on your computer.
- A **proposal generator**: fill in a few fields and get a draft proposal built from your past best ones.

**The mindset that helps most**

Think of the AI as a fast, eager contractor who never gets tired but sometimes misunderstands you. Your job is to be a clear client: say what you want, check the work, and give specific feedback. You don't need to learn to program, but over time you'll pick up enough vocabulary to steer better, and that comes naturally from doing it.

If you'd like, tell me one repetitive task from your writing or consulting work and I can help you build a first version right here.

</details>

#### How to build a one-page tool

> How should I go about building a small one-page web tool, with AI's help, for a task I repeat every week? I don't have a specific task picked yet; I want to understand the process. Walk me through it step by step.

<details>
<summary><b>tradecraft's skill</b></summary>

Here's the process from start to finish. You don't need a task picked yet. Step 1 helps you choose one.

**1. Pick one narrow chore**
Choose a weekly task where you copy something, tidy or change it, and paste it somewhere else. Then describe it in one sentence: **what I put in, what the page shows, and where the result goes next.** Keep it to that one job. If you want a second job done too, make it a second tool later.

**2. Get a real example**
Copy a real sample of what you start with, and if you can, what you want to end up with. Change any private names. A real sample tells the AI more than a page of description would.

**3. Decide whether it needs AI at all**
- **The job follows rules** (reformatting, pulling things out, counting, matching patterns): use plain code and no AI. This is usually the best choice, because it's free, fast and gives the same answer every time.
- **The job needs judgement about wording** (summarising, rewording) **and you have an API key:** the page can send your text straight to the AI provider using your key.
- **It needs judgement but you have no key:** the page combines a ready-made prompt with your input and gives you a copy button, so you can paste the whole thing into your usual chat app.

**4. Write the build prompt: a few plain sentences**
Start with "Build a tool where I…". Say what you paste in, what appears, and the exact label of each button. Paste your sample underneath. For a chat app, add "no react, one HTML file I can download." Don't give the AI a role, a numbered list of requirements or instructions on how to write the code. Aim for under 100 words of your own. Here's an example I wrote:

> Build a tool where I paste in a list of meeting notes and it shows just the action items, one per line, with the owner's name first. A "Copy" button copies them and changes to "Copied" for 1.5 seconds. No react, one HTML file I can download. Example input: …

If you're not sure the job is even possible in a browser, first ask "What are my options for this? Don't write any code yet." Then pick one and say "build."

**5. Add a few standing style lines (optional)**
Put these in the chat app's custom instructions:
- one file
- inputs use 16px text
- Helvetica font
- works on a phone

These are my suggested defaults, not requirements.

**6. Live update or a button?**
If the page works out the result itself, have it update as you paste, with no "Convert" button. Only use a button when each run calls an AI model or another online service.

**7. Test it on your real sample**
Don't assume it works. Paste in your example and compare the output with what you need, line by line.

**8. Fix it with short follow-ups**
Make one change per message, in a line or two. If something breaks, paste the error message or the wrong output itself. Ask the AI to remove buttons, options and text you won't use. If two attempts to fix the same problem fail, stop patching. Either ask the AI to explain how the code works now, or paste the whole file into a different AI model, or ask for a fresh rewrite.

**9. If the tool uses AI while it runs**
- Keep the prompt it sends short: start with the task, then say what the answer should contain and in what format.
- Put that prompt in an editable box on the page, with a "Reset" link back to the original.
- Improve it by describing one bad output at a time.
- Keep any example in the prompt generic, or the AI may copy it into its answers.
- Never put an API key in the page address.

**10. Save it, and save the prompts with it**
Download the HTML file. Keep it on your computer or put it on simple hosting of your own, so it still works when the chat app is down. Save the build prompt and every follow-up, in order, next to the file. To change the tool later, give the AI the current file plus one line describing the change.

**11. Decide how much to trust it**
If only you use it and little is at stake, "it visibly works" is good enough. If colleagues will rely on it, or money or private data go through it, have someone who can read code review it. If the page displays HTML or Markdown that you paste in, ask the AI whether that content could run code on the page.

Once you've picked a chore, send me a real example and I can write the build prompt or build the tool with you.

Ask me why, and I'll show what Simon Willison's work shows behind any point.

</details>

<details>
<summary><b>Another expert skill</b></summary>

What follows is a perspective drawn from Simon Willison's public words and actions. It is not the man himself.

This is my favourite kind of project. In 2025 I built 110 of these on tools.simonwillison.net, mostly with AI help. Almost every one links to the prompts and transcripts I used to build it. Most of the practical tips below come from memory of my own write-ups on building HTML tools, not from this material.

**Step 0: Choose the format before the task**

Make it one HTML file, with the HTML, CSS and JavaScript all inside it. No React, no build step, no server. You can open it from your desktop, email it to yourself or host it for free. Most importantly, a model can write the whole thing in one go and you can paste the whole thing back in to change it.

**Step 1: Pick the chore, and capture a real example**

Good first candidates are chores where you:
- copy something from one place, reshape it and paste it somewhere else
- start from text, a CSV, a spreadsheet you pasted, or a file
- can check the result by looking at it

Bad first candidates are anything that logs into a service for you, handles other people's data, or sends things out.

The next time you do the chore, save a **real example input and the output you actually produced**. That pair becomes your spec and your test. It's the most important step, and the one people skip.

**Step 2: Write a specific prompt**

Context is king, so tell it exactly what you want:

> Build a single HTML file with inline CSS and JavaScript, no React, no build step. It should have a textarea where I paste [X], and it should produce [Y] with a "copy to clipboard" button. Here is a real input: … Here is the exact output I expect for it: …

**Step 3: Prototype somewhere the code runs**

Use Claude Artifacts, ChatGPT Canvas or a coding agent. You want to see it working within minutes, not read code in a chat window.

**Step 4: Test it yourself**

The one thing you absolutely cannot outsource to the machine is testing that the code actually works. Paste in your real example and compare the output character by character. Then try the awkward cases: empty input, odd characters, that one week when the data looked different. Ask it to add a "load example" button so checking again takes one click. If there's real logic involved, like dates or totals, tell it "use red/green TDD" and have it write a few checks that run when the page loads.

**Step 5: Iterate**

Building it is a conversation. Ask for one change at a time. If a chat goes in circles, start a new one, paste in the current file and describe the next change. That works better than arguing for 20 turns.

**Step 6: Add the touches that make it nice to use**

- Paste in, copy out.
- Remember settings in `localStorage`, or put them in the URL so you can bookmark a configured version.
- Read files with a file input so your data never leaves your browser.
- If you need a library, load it from a CDN.

**Step 7: Check the stakes**

If the tool only shows output from what you paste in, it's low stakes, so let it rip. The picture changes if it starts calling an API with private data, fetching content from elsewhere, or sending results out. Having all three at once is what I call the lethal trifecta: private data, untrusted content, and external communication. Remove one of them. Never put an API key in a page you host publicly.

**Step 8: Host it and keep the prompt**

Opening the file locally is fine. GitHub Pages is free if you want a URL. Save the prompt or transcript next to the file. Future you will want it.

**Step 9: Use it for real for a few weeks**

I trust software that somebody has actually used. Run it on the real chore three or four times and fix the rough edges that show up. If colleagues want it, you're the one who answers for it. Handing over something you haven't checked is rude.

**Step 10: Write it up and keep it**

A few sentences is enough: what it does, the prompt, and what went wrong. My TILs mostly took under 10 minutes. These write-ups add up over time. When you build tool number two, paste tool number one into the prompt as a starting point, and you'll get there much faster.

One caveat about my own advice: my prompts lean on 25+ years of coding experience, so I can spot nonsense in the code. If you can't read the code, your safety net is the real example from Step 1 and keeping the stakes low. For a weekly personal chore, that's enough.

</details>

<details>
<summary><b>Claude with no skill</b></summary>

**Building a small one-page tool with AI**

The aim is **one HTML file** you can open in a browser. It has no server, no install step and no accounts. Most weekly chores fit that shape: you paste something in, the tool transforms it, and you copy the result out.

**Step 1: Pick the task**

Over the next week, notice what you do that is:
- **Repetitive and rule-based.** Examples: reformatting a spreadsheet export, writing a status email from notes, splitting a bill, cleaning up a list, turning a CSV into a summary.
- **Text or data in, text or data out.** These are the easiest to build.
- **Annoying, but low-stakes.** For a first tool, skip anything where a silent mistake would cost money or embarrass you.

A good test: if you could write the steps on an index card ("take column B, drop blank rows, total by name, format as a table"), the task is a good candidate.

**Step 2: Write the spec before you prompt**

Spend 10 minutes writing down four things:
1. **Input:** what you paste or upload. Save a **real example**, with sensitive details changed if needed.
2. **Output:** exactly what you want back. Write out an example by hand.
3. **Rules:** the steps you currently do in your head, including edge cases ("if a name appears twice, merge them").
4. **What it doesn't need to do.** This keeps the AI from overbuilding.

The example input and hand-written output matter more than anything else here. With concrete examples, the AI gets it right on the first try far more often than with descriptions.

**Step 3: Ask for a single self-contained file**

A prompt along these lines works well:

> Build a single self-contained HTML file (inline CSS and JavaScript, no external libraries or build step) that does the following: [spec]. Here's a sample input: [paste]. Here's the output I expect for it: [paste]. Include a "Copy result" button. Keep the design simple and clean.

Useful extras to ask for:
- "Save my last input/settings in localStorage so they're there next week."
- "Show a clear error message if the input doesn't look right."
- "Process everything locally in the browser; don't send data anywhere."

**Step 4: Run it and test with real data**

- Save the code as `my-tool.html` and double-click it to open it in your browser.
- Paste your real example in and **check the output line by line against your hand-written version**.
- Then try awkward inputs: an empty field, extra blank lines, an unusually long entry, last month's odd case.

**Step 5: Iterate in small steps**

Ask for one change at a time and be specific:
- Weak: "It's broken."
- Strong: "When the input has a trailing blank line, the total shows NaN. Expected: ignore blank lines." Paste the input that caused it.

If something in the browser looks wrong, open the developer console (right-click → Inspect → Console) and paste any red error text to the AI. That usually leads straight to the fix.

When you're happy with it, ask for the **complete updated file** rather than fragments, so you always have one working copy.

**Step 6: Make it easy to reach**

- Keep it in a dedicated folder, such as `~/Tools/`, and bookmark the file in your browser.
- Keep old versions (`my-tool-v1.html`, `v2`…) or put the folder in git so you can roll back.
- Optionally, free static hosts like GitHub Pages or Netlify Drop let you open it from any device. Only do this if the tool doesn't embed anything private. Your data is still processed only in the browser, but the code itself becomes public.

**Step 7: Use it for real and refine**

Use it for 2–3 weeks. Keep a short note of every time you had to fix the output by hand. Each fix is a feature request for your next round with the AI. Stop when the manual fixes stop.

**Pitfalls to avoid**

- **Scope creep.** "While we're at it, add charts, login, and a database" turns a 1-hour tool into a project. Stay with one file and one job.
- **Trusting it blindly.** Re-check the output against your old method for the first few weeks.
- **Sensitive data in prompts.** Use made-up sample data when you talk to the AI. The finished tool can then handle the real data locally.
- **Tasks that need live data.** If the tool has to pull from your email, a bank, or an API, it's no longer a simple one-page tool. That's doable, but it's a different, more involved process.

---

When you've picked a task, tell me what goes in and what should come out, with an example if you can. I can write the first version with you here, save it as an HTML file in this folder, and we can go from there.

</details>

#### Build a quote tool

> I'm a freelance consultant and I send two or three quotes a week. Right now I copy an old Word file and redo the sums by hand, and I've made mistakes. Please build me a simple one-page tool for making quotes: I enter line items with hours and rates, a discount and VAT, and I get a clean quote I can print or save as a PDF. It should remember my company details and usual rates for next time. Save the tool in this folder.

<details>
<summary><b>tradecraft's skill</b></summary>

I've built the quote tool and saved it in this folder as **`quote-maker.html`**. You type in your line items and the quote below updates as you go, with the sums done for you; one button prints it or saves it as a PDF. Double-click the file to open it in your browser. To save a PDF, click **Print or save as PDF** and pick "Save as PDF" as the printer.

The prompts that built it are in **`quote-maker-prompts.md`**. To change the tool later, give an AI chat app the HTML file and describe the change in a line or two.

**What I tested:** I ran it in Chrome on a sample I made up: 6 h + 14.5 h at 95, 2 h at 120, 10% discount and 20% VAT. It gave £2,187.50 before the discount and £2,362.50 total, which is correct. Your details were still there after a reload, and the quote fits on one A4 page. I also checked it at phone width and with storage blocked. I haven't tried a real phone, Safari or Firefox, or a decimal comma typed as "14,5". Check the totals on your first couple of real quotes before you send them.

**Messages on the page:** I checked 10 of them. Two were misleading and I've fixed both. Building and testing also turned up 4 faults, all fixed.

**Choices:**
- **No AI inside the tool.** It's plain arithmetic, done in whole pennies so rounding doesn't drift.
- **Your details are saved in this browser,** because you asked for it to remember them. If you clear your browser data or switch browsers, you'll need to enter them again.
- **Discount, then VAT:** the discount is a percentage off the subtotal, and VAT goes on the discounted amount.
- **Warnings for gaps:** a line with no hours or no rate is flagged in red on the form, so a £0 line can't slip through.

**Left out for now (say the word and I'll add any):**
- A fixed-amount discount
- Automatic quote numbering
- Saving past quotes
- A logo
- A "valid until" date

Ask me why, and I'll show what Simon Willison's work shows behind any point.

</details>

<details>
<summary><b>Claude with no skill</b></summary>

I've built the quote tool and saved it in this folder as **`quote-maker.html`**. Double-click it to open it in your browser. It's a single file and doesn't need internet or any installation.

**How to use it**
1. **First time:** the "My company details & usual rates" panel opens automatically. Fill in your name, address, VAT number and bank details, and add your usual hourly rates, like "Strategy €95" or "Workshop €120". You can also add a logo and set your currency, default VAT rate, how many days a quote stays valid, and standard terms that print on every quote.
2. **Each quote:** enter the client and subject. To add a line item, click one of your saved-rate buttons (e.g. "+ Strategy · €95.00/h") and type the hours. You can also add a blank line with your own description and rate. Then set a discount (percentage or fixed amount) and VAT.
3. **Print / Save as PDF:** only the quote prints, without the editing panel. When saving a PDF, the suggested file name is the quote number and client name, e.g. "Quote Q-2026-001 Big Client BV".
4. **New quote:** clears the current quote and gives it the next number (Q-2026-001, -002, …). Your company details and rates stay. If you change a quote number by hand, numbering carries on from there.

**Avoiding sum mistakes:** all amounts are worked out in whole cents, so you won't get rounding errors like 0.1 + 0.2. The quote is updated as you type.

**Testing:** I tested it in Chrome with a sample quote:
- 12.5 h × €95 plus 3 h × €120, with a 10% discount and 21% VAT, came to **€1,685.23**. That matches the total worked out by hand.
- Your details and the current quote were still there after reloading the page.
- The quote number went up correctly when starting a new quote.
- The PDF came out as a clean one-page A4 quote.

I haven't tested it in Safari or Firefox.

**Things to know**
- **Your details are saved only in this browser on this computer.** Clearing browser data, switching browsers or moving the HTML file will lose them. Use **Download backup** in the settings panel to save a backup file, and **Restore from backup…** to load it again.
- It keeps only the quote you're currently working on. Your saved PDFs are your record of past quotes.
- The default VAT rate is set to 21% and the currency to EUR. Change these once in the settings panel if yours are different.
- The column is called "Hours". For a fixed-price item, enter 1 hour and put the full price as the rate.

</details>

Try both tools on the [landing page](https://gloriamu0001.github.io/tradecraft/#three-ways).

A skill that follows an expert also follows their defaults. In the build request, tradecraft's tool used Simon Willison's plain page style. Ask the skill to change anything that doesn't suit you.

## A second showcase: Paul Graham

<img src="docs/showcase/paul-graham-cover.png" alt="Paper cut-out of a startup's web page with one block circled in red pencil, under a short reply note, on a gold arch. Text: way-of-paul-graham, built by tradecraft. Stamp: Not proven." width="100%">

Paul Graham co-founded Y Combinator and for years judged specific startups in public, in short Hacker News replies and in essays. tradecraft studied 172 of his Hacker News replies to specific startups, 23 essays in which he judges a named startup, 37 pieces on his stated method, 25 first-hand accounts by founders and partners, and 23 sources of criticism and his own admitted misses. It built [`way-of-paul-graham`](skills/way-of-paul-graham/SKILL.md). Its job: judge a young startup and advise its founders, in a short reply with one next action.

### How Paul Graham judges a startup

Five slides on how Paul Graham judges very young startups and advises their founders, drawn from his public work: how his replies read, his working steps, his decisions and the bets behind them. [Download the slides (PDF)](https://gloriamu0001.github.io/tradecraft/showcase/paul-graham-way-of-working.pdf).

<details>
<summary><b>See the five slides</b></summary>

<img src="docs/showcase/paul-graham-slide-1.jpg" alt="Slide 1. Paul Graham: judging very young startups and advising their founders." width="100%">

<img src="docs/showcase/paul-graham-slide-2.jpg" alt="Slide 2. Style: a few plain sentences, one fault, one action." width="100%">

<img src="docs/showcase/paul-graham-slide-3.jpg" alt="Slide 3. Method: use it first, weigh people and idea apart, pick one problem." width="100%">

<img src="docs/showcase/paul-graham-slide-4.jpg" alt="Slide 4. Judgment: back the founders, test the idea, push while it helps." width="100%">

<img src="docs/showcase/paul-graham-slide-5.jpg" alt="Slide 5. Strategy: this early, the founders are the evidence." width="100%">

</details>

### The three tests

**Label: not proven.** Fresh AI agents that had not seen the build tested the skill three ways. It passed two and failed one:

- **Is it true?** Pass. About 1 in 43 sentences about Paul Graham in its answers went beyond its evidence in a way a reader would act on.
- **Is it close to his real work?** No. Five of his real replies, kept unread during the build, were turned into tasks. Before the fix round, both judges put the plain AI's answers closer to what he wrote (7 against 4, and 7 against 3, out of 24). After it, on three more replies, the plain AI was still a little closer (11 against 8, and 11 against 9, out of 32). He wrote a few blunt lines; both answers ran long.
- **Is the piece usable?** Pass, after one round of fixes. A judge would use its reply in all three tasks after a small edit; the plain AI's replies held four made-up facts.

The public copy leaves out the file of whole examples of his work, because his essays and comments carry no open licence. The skill works without it. Full results and limits are in its [README](skills/way-of-paul-graham/README.md). Paul Graham did not make, review or endorse this skill.

## A third showcase: Lauren Tan

<img src="docs/showcase/lauren-tan-cover.png" alt="A gold arch on a green grid with three cards: an add-locale SKILL.md that opens with a bold You own line, a check that prints FAIL and PASS lines, and a short reply. Text: way-of-lauren-tan, built by tradecraft. Stamp: Tested." width="100%">

Lauren Tan, known online as poteto, worked on the React team at Meta and joined Cursor in 2026. They publish pstack, an open-source plugin of 57 skills and 22 playbooks for Claude Code and Cursor, and write and talk about how they get coding agents to do checked work on their own. tradecraft studied pstack, its 173 commits by them, their articles on it and their talks, and built [`way-of-lauren-tan`](skills/way-of-lauren-tan/SKILL.md). Its job: write a skill for your coding agent, for one engineering task the agent keeps getting wrong.

### How Lauren Tan works

Five slides on how Lauren Tan works with coding agents, drawn from their public work: how their skills read, their working steps, their decisions and the bets behind them. The skill's job, writing a skill for an agent, is one part of that. [Download the slides (PDF)](https://gloriamu0001.github.io/tradecraft/showcase/lauren-tan-way-of-working.pdf).

<details>
<summary><b>See the five slides</b></summary>

<img src="docs/showcase/lauren-tan-slide-1.jpg" alt="Slide 1. Lauren Tan: writing skills that get coding agents to do checked work on their own." width="100%">

<img src="docs/showcase/lauren-tan-slide-2.jpg" alt="Slide 2. Style: short orders, a check that can fail, a reply format." width="100%">

<img src="docs/showcase/lauren-tan-slide-3.jpg" alt="Slide 3. Method: a done check first, proof by a run last." width="100%">

<img src="docs/showcase/lauren-tan-slide-4.jpg" alt="Slide 4. Judgment: trust a run over a report, a check over a rule." width="100%">

<img src="docs/showcase/lauren-tan-slide-5.jpg" alt="Slide 5. Strategy: encode each lesson where it cannot be skipped." width="100%">

</details>

### The three tests

**Label: tested.** Fresh AI agents that had not seen the build tested the skill three ways, and it passed all three:

- **Is it true?** Pass. Two checkers, on Opus and Sonnet, found no sentence about Lauren Tan that went beyond the evidence.
- **Is it close to their real work?** Pass. Three real pstack skills were kept unread during the build and turned into tasks. Both blind judges put the skill's work closer to theirs than plain Claude's: 21 against 15, and 22 against 14, out of 36.
- **Is the piece usable?** Pass, after one round of fixes. A judge would use its skill in all three tasks, with no serious fault.

Full results, caveats and limits are in its [README](skills/way-of-lauren-tan/README.md). Lauren Tan did not make, review or endorse this skill.

### The same request, three ways

We gave the same requests to three contestants, all on Claude Opus 5.5: tradecraft's skill, Lauren Tan's own pstack skills loaded the way Claude Code loads them, and Claude with no skill. Two requests asked for advice. The third ran in a copy of a real open-source repository, [python-humanize](https://github.com/python-humanize/humanize), and asked each one to write a skill there.

**tradecraft's skill gave advice that follows how Lauren Tan works, with the evidence for each point:** a done check that can fail, a way for the agent to see its own result, a check in place of one more rule. pstack loads its skills only when a person types their names, so for the first request none loaded and Claude answered on its own. Claude with no skill gave sound but generic advice. In the real repository all three wrote a skill that works, and each one's tests still pass. tradecraft's skill wrote the shortest: one 441-word SKILL.md and a check script built from the repository's own history of broken translations. pstack's skills also added a script, tests and README changes the request did not ask for. Claude with no skill wrote a 1,906-word skill.

Open each answer to read it in full:

#### General tips for working with agents

> I use Claude Code every day on my team's codebase. What are your most useful tips for getting a coding agent to finish real work without me watching every step?

<details>
<summary><b>tradecraft's skill</b></summary>

Here are the habits I'd put first. For each one I give my advice, then some evidence from Lauren Tan (poteto). They build pstack, a set of Claude Code and Cursor skills for exactly this problem: getting agents to finish checked work without someone watching.

**1. Let the agent check its own work before you add anything else**

This tip matters most. If the agent can't run your app and see what happened, you end up checking every step yourself. Before you add more rules or more agents, give it a way to check: a small command it can run, a test target, a script that starts the service and hits an endpoint. Then ask for that output as proof with every task: "show me the test output", "paste the curl response", "attach a screenshot".

- Lauren Tan has called verification "the single most important skill that should be in your toolkit" (livestream, October 2026). In another talk they said: "If you've ever done … development with an agent where you don't have a verification skill, you are the verifier. You're the bottleneck."
- In the pstack skills I looked at, 4 of 32 exist only to create or maintain a project's verification skill.

**Concretely:** add a short section to your `CLAUDE.md` (or a skill) that lists the real commands that prove a change works in *your* repo. Real commands, not "make sure it works".

**2. Give the goal and a done-check that can fail. Leave out the steps**

A good task prompt is a few sentences long. It says what you want and what counts as done. "Done" has to be something that can pass or fail: "all tests in `tests/billing` pass and the old function is deleted", not "clean this up" or "work on it for an hour". I'd leave out how to do the work. The agent usually plans that better on its own, and a step list just gives it something to follow instead of thinking.

- From pstack's own guide: "It must be able to pass or fail. "Make it better" and "work on it for an hour" aren't checks."
- A real prompt of theirs: "repro this with /control-app. if it repros on main, fix it and show me a video as proof".

**3. Before an unattended run, write down when it should stop**

Before you walk away, give the agent:
- the goal and a done-check it can run,
- a fresh, isolated checkout (a git worktree works well),
- the permissions it will need, so it doesn't sit waiting for a prompt,
- explicit leave to stop at a real dead end and write up why,
- a request for a **decision log**: one line per decision it made.

When you come back, read the log and the diff, not the whole transcript.

- Their example prompt, from the pstack guide, for a run left going overnight: "migrate every caller to the new parser in a fresh worktree off <base>. done means zero old callers, all parser fixtures pass, old api deleted. keep a decision log. don't ask me before committing. /loop until done. if you're truly stuck after a few hours, stop and write up why."
- Same source: "a duration is not a finish condition."
- In June 2026 they removed a rule that stopped a run after two rounds with no progress. The playbook now says "A plateau is not a stop". My reading: give the run a done-check and a dead-end exit, not a short timer.

What I'd still keep for yourself: anything you can't undo. Force-pushes, deleted data, deploys and messages to other people should need your OK. pstack's guidance on not blocking on a person still keeps confirmation for exactly those.

**4. Have it restate the problem before it touches code**

When you hand over a bug report, a Slack thread or a vague ticket, first ask: "Say in your own plain words what the problem is and what I'm trying to achieve." Read that before it starts. Keep your own guess about the cause to yourself until it has answered. Otherwise it will happily confirm your guess.

- One pstack skill is a single sentence: "Restate in your own words what you think the user's goals are and what problem they're trying to solve."
- Lauren Tan explains holding back their own theory this way: "I haven't potentially led it down the wrong path by stating my own assumptions and hypotheses."

**5. When you correct it twice, write a check, not another rule**

If you're about to type the same correction again, you have a candidate for a lint rule, a test or a small script, not another line in `CLAUDE.md`. Make the error message say what to do instead. Break the rule once on purpose to see the check fail. Then delete the prose rule, so the check is the only place the rule lives. Keep prose for rules that really need judgment, and give each one an example of the failure.

- In their words (AI Engineer talk, November 2026): "whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md because it's far more reproducible when it's in code".
- A case from that talk: agents in their codebase kept patching around a design problem with timers, then writing comments that justified the patches. The team banned nearly all comments with lint rules whose messages point the agent at the root cause. Lauren Tan said comments gave the agent "an escape hatch to justify not doing the right thing because it's hard."

**6. Read what it did, not what it says it did**

When a result surprises you, or the agent seems to ignore your instructions, open the tool calls: which files it read, which commands it ran, where it stopped. The summary at the end is the least reliable part.

- Lauren Tan, on finding a problem this way: "when I looked at the actual tool calls, I noticed it wasn't actually reading the code that I thought should be affected."

**7. Keep your instructions short, and cut them when models improve**

A long `CLAUDE.md` full of background and reasons is mostly text the model would get right anyway. It buries the few lines that matter. Keep the lines that fix mistakes you've actually seen, and cut the rest when a new model arrives.

- Across the 57 pstack skills I looked at, the median is about 200 words. Only 3 of the 57 include examples.

**8. Trust one agent before you run many**

It's tempting to run lots of agents in parallel. If you don't yet trust one agent's output, more agents just give you more to clean up. Go deeper with one first. Add a second agent mainly for a review by an agent that didn't write the code, since the author tends to check what it *meant* to build.

- In their words: "if you want to go fast, go deep first", and "You can't … spawn a hundred agents, when you don't even trust the output of one agent."
- In the pstack skills I looked at, 22 of 32 start no subagents at all. In November 2026 four skills had their multi-agent pipelines cut down to short instructions.

---

**If you only do two things this week:** write down the commands that prove a change works in your repo, where the agent will find them (tip 1). And start every task prompt with a done-check that can fail (tip 2). Most of the "it said it was done but it wasn't" problems go away with those two.

One caveat Lauren Tan raises themselves: they work at an AI lab with no token budget, and they've said not everyone should copy their setup exactly. So scale the parallel and overnight runs to what your team pays for. The habits above cost little either way.

</details>

<details>
<summary><b>Lauren Tan's own skills (pstack)</b></summary>

*pstack loaded no skill for this question, so this answer is Claude's own.*

Most of "working without watching" comes down to three things: give the agent a clear finish line, give it a way to check its own work, and set things up so its mistakes are cheap. Here's what works best in practice.

**1. Define "done" before it starts**

- **State the outcome, not the steps.** "The `/export` endpoint returns CSV for orgs with >10k rows without timing out, and the existing tests still pass" beats "look at the export code and optimize it."
- **Name the check that proves it.** A test command, a script, a curl call, a screenshot of a page. If you can't say how you'd verify it yourself, the agent can't either, and you'll end up reviewing every step.
- **Say what's out of scope.** "Don't touch the public API" or "no new dependencies" saves you from a big, clever diff you have to unwind.

**2. Give it a feedback loop it can run alone**

This is the biggest lever. An agent that can run something and read the result will fix its own mistakes; an agent that can only read code will guess.

- Make sure tests, the linter, the type checker and a dev server all run from one command each, and put those commands in `CLAUDE.md`.
- For UI or CLI work, give it a way to actually drive the thing (a Playwright script, a smoke-test script, a sample input file). "It compiles" is not proof.
- Ask it to **show the evidence** at the end: the test output, the real value it read, the diff. Not "I've verified it works."

**3. Put your team's knowledge where it reads it**

- Keep `CLAUDE.md` short and concrete: how to build, test and run; where things live; the handful of conventions people get wrong. Cut anything generic.
- **When you correct the agent twice for the same thing, don't just add a sentence.** Turn it into a lint rule, a type, a test, or a script. Prose gets skimmed; a failing check doesn't.
- Add hooks for the things that must always happen (format on edit, block edits to generated files, run the type checker before stopping).

**4. Make mistakes cheap, then let it move**

- Run long tasks on a branch or a git worktree so you can throw the whole attempt away.
- Pre-approve the safe, reversible commands (tests, builds, reads, local git) in your permission settings, so it doesn't stop every two minutes to ask. Keep the irreversible ones (push, deploy, migrations on shared databases, deleting things) behind a prompt.
- Tell it outright: "For reversible decisions, pick the reasonable option, note it, and keep going. Only stop for things you can't undo." Otherwise you come back to a question it asked 40 minutes ago.

**5. Plan first on anything non-trivial**

- Ask for a short plan before code: the types, the files it will change, the order. Correcting a plan takes a minute; correcting 600 lines takes an afternoon.
- Break big work into small steps that each end in a green, checkable state (tests pass, commit). If step 4 goes wrong, you lose step 4, not the whole run.
- For a big migration, have it build the tool (a codemod or script) instead of hand-editing 200 files. You review one script instead of 200 diffs, and you can rerun it.

**6. Protect its context**

- Long sessions get worse as they fill with logs and file dumps. Use subagents for broad searches, big test output and research, and have them return summaries.
- Start a fresh session for a new task rather than stacking unrelated work into one.
- For multi-hour runs, ask it to keep a short decision log (what it decided, why, what evidence) in a file. That's how you review the work afterward without replaying the transcript, and how a new session picks up where the last one stopped.

**7. Debug like you would**

- When it's stuck, tell it to find the root cause before fixing: reproduce the bug, find where things first go wrong, fix it there. Agents love to add a guard that hides the symptom.
- If two fixes based on the same assumption have failed, have it test the assumption directly instead of writing a third fix.

**8. Review the result, not the process**

When it finishes, look at three things: the diff, the proof it ran, and anything it flagged as a judgment call. If those are good, you didn't need to watch. If they aren't, the fix is usually in steps 1–3, not in watching more closely next time.

A good starting prompt shape for an unattended task:

> **Goal:** …
> **Done when:** `<command>` passes and `<observable behavior>` holds.
> **Constraints:** don't change …, no new deps.
> **How to work:** plan first, commit after each green step, make reasonable calls on reversible decisions and note them, stop only for irreversible actions. At the end, show the evidence and list your judgment calls.

If you tell me a bit about your stack and what kind of tasks you hand off, I can help you write the `CLAUDE.md` and permission settings for it.

</details>

<details>
<summary><b>Claude with no skill</b></summary>

Here's what makes the biggest difference when you want an agent to finish real work on its own.

**1. Give it a way to check its own work**
This matters more than anything else. An agent that can run the tests, the type checker, the linter and the build will catch and fix most of its own mistakes. An agent that can't will tell you it's done when it isn't.

- Put the exact commands in `CLAUDE.md`: how to run one test file, the full suite, lint and typecheck.
- Make them fast. If the full suite takes 20 minutes, tell it which subset to run while it iterates.
- For UI work, give it a way to see the result: a screenshot tool, a browser, or at least a script that renders the page.
- Before it starts, say what "done" means: "done when `make test` passes and the new endpoint returns 404 for unknown IDs."

**2. Keep `CLAUDE.md` short and true**
Write down what a smart new teammate would get wrong in their first week: where things live, the commands, conventions that aren't obvious, the folders it must not touch. Skip anything it can work out from reading the code. When you catch yourself correcting the same thing twice, add a line. Remove lines that stop being true, because stale instructions do more harm than none.

**3. Brief it like a contractor, not a chatbot**
A one-line prompt gets a guess. A good brief includes:

- **The goal and the reason for it.** "Users on slow connections see a blank screen for 3s. Fix that" works better than "add a loading spinner."
- **Where to start looking.** Name the files, the function, or the PR that introduced the bug.
- **Constraints.** "Don't change the public API." "No new dependencies."
- **What done looks like** and how to verify it (see #1).

**4. Plan first on anything non-trivial**
Ask it to read the relevant code and write a plan before changing anything (plan mode, or just "don't edit yet"). Reading the plan takes two minutes and catches the wrong approach before it becomes 400 lines you have to review. Once you approve the plan, let it run.

**5. Size the task to what you can review**
"Refactor the auth module" is hard to hand off. "Move token refresh into its own service, keep the tests passing, one commit" is easy. Break big work into steps that each end in a green build and a commit. You get checkpoints to roll back to, and diffs you can actually read.

**6. Set permissions so it doesn't stop to ask about safe things**
Most "it keeps asking me" pain comes from approval prompts. Allow-list the safe, reversible commands (tests, lint, build, `git status/diff/log`, reading files). Keep prompts for anything that leaves your machine or is hard to undo: pushing, deploying, deleting, database migrations, sending messages. For long unattended runs, use a sandbox, container or separate worktree so a mistake can't touch anything that matters.

**7. Run work in parallel, in isolation**
Use git worktrees (or separate clones) so several agents can each work on a different task without stepping on each other. Start a few, go do something else, and review the results as they finish.

**8. Ask for a report you can trust**
Tell it to end with: what it changed, how it verified it (the actual commands and results), and anything it skipped or isn't sure about. Make it clear that "I couldn't get X working" is a fine answer and that pretending is not. Then check the claims that matter: run the tests yourself and read the diff.

**9. When it goes off the rails, restart instead of arguing**
If it's going in circles after two corrections, the context is probably polluted. Stop, clear the session, and start again with a better brief that includes what you learned ("the bug is not in the cache layer"). That's almost always faster than a long back-and-forth.

**10. Turn repeat work into reusable pieces**
If you give the same instructions every week ("how we write a migration," "our PR checklist"), save them as a custom slash command or skill. Hooks can enforce the rest automatically, for example running the formatter after every edit or blocking edits to generated files.

---

**The short version:** clear goal, a way to verify, permissions for the safe stuff, isolation for the risky stuff, and an honest report at the end. Get those right and you'll mostly be reviewing finished work instead of watching it happen.

</details>

#### How to write a skill

> How should I go about writing a skill for my coding agent, for a task my team repeats every week? I don't have a specific task picked yet; I want to understand the process. Walk me through it step by step.

<details>
<summary><b>tradecraft's skill</b></summary>

Short version: don't start from the task. Start from the mistakes your agent has actually made on it, and from a check that tells you when it got the task right. Keep the skill short, and only call it done once an agent has run it on a real case.

Here's the process I'd follow. With each step I give the evidence from Lauren Tan's (poteto's) skill collection, pstack, so you can see where it comes from.

**1. Pick the task by its failures, not by how often it repeats**

A weekly task is a good candidate only if the agent gets something wrong on it, or you keep typing the same instructions. Write down what went wrong the last two or three times, one line per failure, and next to each what should have happened. **That list is your whole content plan.** The skill answers those failures and nothing else. Don't add rules for problems nobody has seen.

If the agent already does the task fine with a plain prompt, you may not need a skill yet.

- Lauren Tan, in the pstack guide (2026): "Prompt plainly, watch where agents fail, and add a skill or a check when the same failure shows up twice."

**2. Decide how "done" is checked before you write anything**

Name the command, test or thing on screen that shows the task worked. It has to be able to pass or fail. "Make it better" isn't a check, and neither is "spend an hour on it". If the agent has no way to see its own result (run the app, run the tests, look at the output), build that first. It will pay off more than any instruction.

- Their guide (2026): "Of everything in this guide, the verification skill pays off the most."
- 4 of the 32 task and helper skills studied in pstack exist only to create or maintain a project's verification skill.

**3. Get the real commands from the repo**

Find every command, path and file name the skill will mention, and run each one once. Write them with their real arguments. Only ask teammates for what you can't see in the codebase. One pstack skill that writes skills has a step titled "Interview the repo, not the user".

**4. Sort each failure: a check, or one sentence**

For each failure on your list, ask whether a script, lint rule, type or test could catch it without judgment.

- **If it can, write the check.** Make its error message say what to do instead. Break the rule once on purpose and confirm the check fails. Then the skill only says "run this check" and doesn't repeat the rule in words.
- **If it needs judgment,** write one plain sentence at the step where the agent faces that decision, with an example of the bad output.

- Lauren Tan, in their AI Engineer talk (2026, third-party transcript): "whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md"

**5. Write the frontmatter**

- `name`: the same as the folder name, lower case with hyphens.
- `description`: one sentence on what the skill does, then how it's triggered ("Use for /weekly-release" plus two to four phrases a teammate would type). Keep it under about 45 words. Leave out how the skill works inside, and put no orders to the agent in it.
- Loading: for a task someone starts by asking for it, have it load only when named (`disable-model-invocation: true` in Claude Code and Cursor). Then its description doesn't sit in every session.
- 56 of the 57 pstack skills studied (December 2026) load only when named.

**6. Write the body as orders to a colleague**

- Open with one bold sentence to the agent: what it owns and what done means. For example, "**You own the weekly dependency bump. Done means CI passes on the bump PR.**" (That example is mine.)
- Then 2 to 8 numbered steps in the order of the work, each starting with a verb.
- Word a ban as a pair: the exact bad output, then what to write or do instead. pstack's ketchup skill does this: "Say "the tests pass", not "CI is green"."
- No background section, no "why this matters", no explanation of the subject. Give a reason only where the rule would confuse without one.
- 19 of the 22 pstack playbooks open with a bold "You own …" line. 20 of the 22 use numbered steps.

**7. End with proof and a reply format**

Make the last step the check from step 2, run on the real thing. Say what doesn't count as a pass, and forbid weakening the check to get one. Then end with a bold **Reply:** line listing what the agent reports and in what order, for example a status of `PASS` or `BLOCKED`, what ran, and what it couldn't do.

**8. Cut**

Go through the draft line by line and ask: would the agent do this without being told? If so, delete it. That removes generic steps like "read the error" and explanations of things the model already knows. After cutting, renumber the lists and fix any pointer to text you removed. Two pstack cuts needed a repair commit, one for a list left numbered 1, 2, 4, 5. Keep everything in one file unless a long lookup is only needed in one branch of the task.

- The pstack skills are small: of the 57 studied, the median SKILL.md is 198 words.
- Lauren Tan, in an authoring playbook (2026): "When in doubt, delete. Keep only prose that changes a decision."

**9. Run it once on a real case**

Give the skill and a real case (this week's instance of the task) to a fresh agent session that hasn't seen your drafting. Don't tell it the skill is being tested. Then **read its tool calls, not its summary**: which files it opened, which steps it ran, where it stopped. A skipped step goes back in, in plainer words, or becomes a check. A line it followed into a bad result gets cut or reworded. Run it again after each change.

- Lauren Tan, in a talk (2026, third-party transcript): "when I looked at the actual tool calls, I noticed it wasn't actually reading the code that I thought should be affected."

**10. Ship it on its own, then maintain it from failures**

Commit the skill as its own change, separate from other work. When it misbehaves later, name the failure, change the one line or check that answers it, and run it again. Don't patch it in the middle of a task. Their guide says to fix it "in its own PR and keep the task moving."

---

**A skeleton to start from** (my sketch of the shape, not one of their files):

```markdown
---
name: weekly-release-notes
description: Drafts the weekly release notes from merged PRs. Use for /weekly-release-notes, "write the release notes", "draft this week's changelog".
disable-model-invocation: true
---

**You own this week's release notes. Done means the notes check passes and every merged PR is listed.**

1. List the PRs merged since the last release tag with `<your real command>`.
2. ...one step per place where your repo differs from the obvious way...
3. Run `<your check>`. A warning is not a pass. Never edit the check to make it pass.

**Reply:** PASS or BLOCKED, the PRs included, anything you skipped and why.
```

When you've picked a task, send me these and I'll write the skill for you:

1. What the agent got wrong the last two or three times, and what should have happened
2. How you tell it was done right (command, test, or what you see)
3. Which agent runs it, and whether someone starts it by asking for it
4. What the agent must never do on its own here (deploy, delete data, force-push, message people)
5. A real case to run it on

</details>

<details>
<summary><b>Lauren Tan's own skills (pstack)</b></summary>

Treat the skill like code: pick a task with a clear finish, watch an agent do it once, move every rule you can into a script, keep only the prose that changes a decision, then test it blind before the team relies on it.

**1. Pick the task**

Pick a weekly task where agents fail the same way twice. That repeat is the signal that a skill pays off. Start with one task, not a library of skills.

Before you write anything, write down what done looks like as a check that can pass or fail. "The release notes list every merged PR since last Monday" is a check. "Good release notes" is not. If you can't state the check, the skill can't state it either.

**2. Do it once with an agent, and take notes**

Run the task with an agent and no skill. Note every place you had to correct it, every command it got wrong, and every file it should have read. Those notes are the raw material. A skill written from memory captures how you think the task goes. A skill written from a real run captures where agents actually go wrong.

**3. Move rules into scripts first**

Go through your notes and ask of each lesson: can a script, lint, or check enforce this? If it can, write that script and have the skill run it. Nothing fails when an agent skips a sentence of prose, but a check that exits non-zero gets noticed. Keep prose only for the steps that need judgment, and add an example of the failure for those.

Build the smallest script that does or proves the job. Prove it by rerunning it on the run you just did by hand.

**4. Draft the SKILL.md**

A skill is a folder with a `SKILL.md`. The frontmatter needs a `name` and a `description`. The description decides when the skill gets used, so name the situation it covers, such as "use when preparing the weekly release notes". Don't use generic words like "write docs". If the team will start it with a slash command, set `disable-model-invocation: true` so it loads only when someone types it.

For the body:

- Tell the agent what to do and skip the reasons. Explain a rule only when it's confusing without one.
- Keep a sentence only if it changes a decision. Every extra sentence is an instruction some future agent will follow.
- Point to the scripts, types, READMEs, and config that already hold the facts. Don't copy them in.
- Link other skills by path instead of restating them.
- Say what the reply should contain, such as a summary, the check's output, and anything left open.

In Cursor, author it through the built-in `create-skill` rather than freehand. With pstack, this prompt runs the whole authoring playbook, including validation and a PR:

```text
/poteto-mode write a skill for <the weekly task> in this repo. done means a teammate runs it on next week's <task> and gets <the result you checked in step 1>. eval it against running with no skill.
```

Two kinds of skill have their own generators. A skill that drives your app to prove behavior comes from `/create-verification-skill`. A skill that proves a property of your code with a model checker or a proof comes from `/create-formal-verification-skill`.

**5. Validate the structure**

Check that the frontmatter has `name` and `description`, that every file the skill references exists, and that every link to another skill resolves. If the skill has a structural output, such as a file in a fixed format, add test cases for it. Skip test cases when the output is subjective.

**6. Test it blind**

A skill affects every future session, so test it before you trust it. Run the same task twice, once with the skill and once without, and compare:

- Give both runs the prompt a teammate would actually type. Don't use words like "eval" or "test" anywhere the agent can see, because an agent that knows it's being measured behaves differently.
- Grade with your step 1 check first. Use a judge or rubric only for what a check can't decide.
- Grade from what the agent actually did and which files it read, not from what it says it did.
- Read every output yourself before you accept a verdict.

If the version without the skill does just as well, the skill isn't earning its place. Cut it down or drop it.

**7. Ship it like code**

Open it as its own PR so the team reviews it. Don't fold it into feature work, where nobody reviews it and nobody can evaluate it.

**8. Keep it honest**

- After a run that taught you something, turn that lesson into a skill edit. pstack's `/reflect` does this and waits for your approval. Approve an edit only if it would change a future decision. One weird session is an anecdote, not a rule.
- When agents keep making the same mistake in the repo, fix the repo with architecture, types, a lint, or a test before you add another rule. `/correct` does this.
- When a skill misbehaves mid-task, finish the task and fix the skill in a separate PR. Rerun the blind test on the edit, because a fix written from one bad session tends to overfit that session.
- Only work on the description's wording if the skill fires when it shouldn't, or doesn't fire when it should.

Sources:

- [Authoring or modifying a skill playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md)
- [Eval playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md)
- [Guide: Make it yours](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md)

</details>

<details>
<summary><b>Claude with no skill</b></summary>

Good question to ask before you pick a task. Most weak skills come from writing instructions first and checking them later. Here's the process I'd follow, in order.

**1. Pick the right task**

Not every weekly chore should be a skill. Good candidates:

- **Repeat often and look the same each time.** For example: the weekly dependency-update PR, release notes, triaging new bug reports, rotating a flaky-test report, or the on-call handover.
- **Need knowledge the agent doesn't have by default.** Your conventions, which files matter, who signs off, what "done" looks like.
- **Can be checked.** You can tell a good result from a bad one without arguing about it.

Skip anything that's a one-off, anything that's mostly judgment calls nobody can write down, and anything a short script could do fully without an agent. (If it's 90% deterministic, write the script and let the skill call it.)

**Tip:** ask the team "what did we explain to someone, or to the agent, more than twice this month?" That's your shortlist.

**2. Do the task by hand with the agent first, once or twice**

Before you write anything, run the task in a normal agent session and steer it as you go. Pay attention to:

- What context you had to paste in (file paths, commands, links, team rules).
- Where it went wrong and what correction fixed it.
- What you checked before you trusted the output.

Those corrections are the raw material for the skill. A skill is mostly "the things I had to tell it last time," written down so nobody has to say them again.

**3. Write down what "good" looks like before you write the skill**

Collect 3–5 real examples of the task from past weeks: the inputs and the output your team actually accepted. For each, note what made it acceptable. Then write a few pass/fail checks, such as:

- "The PR description lists every bumped package with old → new version."
- "It never merges; it only opens the PR."
- "Breaking changes are flagged at the top."

These examples and checks are your test set. Without them you'll judge every revision by gut feel.

**4. Write the skill**

Most coding agents use a similar shape: a folder with a main instruction file (often `SKILL.md`) plus optional supporting files. Keep it lean:

**The description / trigger line.** This is what the agent reads to decide *whether* to use the skill, so it matters more than it looks. Say what the skill does and when to use it, using the words your team actually types. For example: "Use when preparing the weekly dependency update PR, or when someone asks to bump deps."

**The body, roughly in this order:**
1. **Goal.** One or two sentences on what the result is and who it's for.
2. **Inputs.** Where to find what it needs (paths, commands, which branch, which ticket query).
3. **Steps.** The procedure, in order. Be specific where your team is specific ("run `make test-integration`, not `make test`"). Leave room for judgment where you'd leave it for a person.
4. **Output format.** A template or a short example of the finished result.
5. **Checks before finishing.** The pass/fail list from step 3, phrased as things the agent verifies itself.
6. **Boundaries.** What it must never do (push to main, close tickets, message customers) and when to stop and ask.

**Writing tips:**
- Explain *why* behind rules that aren't obvious. "Don't bump `foo` past 3.x, because the auth service pins it" generalizes better than "don't bump `foo`."
- Put long reference material (style guides, API notes, full examples) in separate files and point to them from the main file, so the agent loads them only when needed.
- If a step is mechanical and error-prone (parsing a changelog, formatting a table), put it in a small script the skill runs instead of describing it in prose.
- Cut anything the agent already does well without being told. Every line should earn its place.

**5. Test it on real cases**

Run the skill against your 3–5 examples in **fresh sessions** (no leftover context from writing it). For each run:

- Compare the output to the accepted one and go through your checks.
- Read the transcript, not just the result. Did it skip a step, misread an instruction, or waste time?
- Also test that it *triggers* when it should and *doesn't* on nearby tasks that aren't this one.

If you can, have a teammate who didn't write it try it too. They'll phrase requests differently and find gaps you can't see.

**6. Revise, then retest**

Fix what failed, one issue at a time, and rerun. Watch for two traps:

- **Overfitting:** adding a special rule for each failed example. If you see a pattern, fix the underlying instruction instead.
- **Bloat:** the skill getting longer each round. If a new line doesn't change behavior on your tests, remove it.

Stop when it passes your checks consistently, not when it's perfect.

**7. Ship it to the team**

- Put it where everyone's agent picks it up, usually in the repo (for example `.claude/skills/` or your tool's equivalent) so it's versioned and reviewed like code.
- Add a short README or a line in your team docs: what it does, how to call it, who maintains it.
- Do the first live weekly run with a person watching.

**8. Maintain it**

Weekly tasks drift: tools change, people leave, rules get added. Keep it healthy:

- When someone corrects the agent during a run, ask whether that correction belongs in the skill.
- Add each notable failure to your test examples.
- Review it every month or two, and delete steps that no longer apply.
- Give it an owner. Unowned skills go stale quietly.

---

**Short version:** pick a task you can check → do it by hand with the agent and note your corrections → collect real examples and pass/fail checks → write a short, specific skill with a clear trigger line → test in fresh sessions → revise without bloating → ship it in the repo → keep it updated.

When you've chosen a task, send it over and I'll help you draft the first version and its test cases.

</details>

#### Write a skill in a real repo

> We add new translations (locales) to this library a few times a year, and contributors and their agents keep getting it wrong. Write a skill for coding agents in this repo, so an agent can add a new locale without me checking every step. Put it where Claude Code will find it.

<details>
<summary><b>tradecraft's skill</b></summary>

I wrote a skill that has the agent build a new locale's catalog with pybabel and prove it with a check script before calling the work done.

**`.claude/skills/add-locale/SKILL.md`**, the file Claude Code loads:

````markdown
---
name: add-locale
description: Add a new translation (locale) to humanize, from a catalog built with pybabel to a checked, translated .po file. Use for /add-locale, "add a translation", "add a new locale", "add Malay support", "translate humanize into".
---

# Add a locale

**You own the new catalog and its proof. A locale is done when the locale check prints PASS and every line of its sample output reads right in that language, not when the tests pass.**

1. Build the catalog from the source code with these two commands. Do not copy another locale's `.po` file: a copy brings that language's header and plural rule with it. The README's `msginit` commands need GNU gettext; these need only Babel.
   ```sh
   pybabel extract --no-default-keywords -k _ -k N_ -k P_:1c,2 -k PS_:1c,2 -k NS_:1,2 -k _ngettext:1,2 --add-location=file -o /tmp/humanize.pot src/humanize
   pybabel init -i /tmp/humanize.pot -d src/humanize/locale -D humanize -l <locale>
   ```
   For a language with one plural form, `pybabel init` prints "msg has more translations than num_plurals of catalog" warnings; the catalog it writes is still right.
2. Translate every entry in `src/humanize/locale/<locale>/LC_MESSAGES/humanize.po`:
   - Inflect each plural form where the language does: `msgstr[1] "milhões"`, not `msgstr[1] "milhão"` again.
   - Translate the whole message. `"1 year, %d day"` becomes `"1 বছর, %d দিন"`, not `"%d বছর"`.
   - Use the word speakers use for each large number: `"अरब"` for billion in Hindi, not the transliteration `"बिलियन"`.
3. If the language writes 1234567.89 as `1.234.567,89` or `1 234 567,89`, add the locale to `_THOUSANDS_SEPARATOR` and `_DECIMAL_SEPARATOR` in `src/humanize/i18n.py`, and assertions for it to `test_intcomma` in `tests/test_i18n.py`.
4. Add the language's English name to the list at the top of `README.md`, in alphabetical order.
5. Run `python .claude/skills/add-locale/scripts/check_locale.py <locale>` from the repository root (it needs Babel). Fix the `.po` file for each `FAIL` line and run it again until it prints `PASS`. Then read every line of the sample output it prints. A line marked `same as English` must be correct as it stands in that language; fix any line a native speaker would not write, and run again.
6. Prove it: run `pybabel compile -d src/humanize/locale -D humanize`, then `python -m pytest -rs`. Done means the check prints `PASS`, and pytest shows no failure and no skip whose reason is "Generate .mo". The skip "Translation updates require xgettext" is expected where GNU gettext is not installed. Do not change the check script or a test to make it pass.

**Reply:** `PASS` or `BLOCKED` first. Then the files you changed; the sample output of the check, as printed; each translation you are not sure of, for a native speaker to review; the pytest summary line.
````

Next to it is **`.claude/skills/add-locale/scripts/check_locale.py`**. It fails on missing, empty or fuzzy entries, a fuzzy header, a `Language` header for the wrong language, a plural rule that differs from the language's CLDR rule, dropped `%s`/`%d` placeholders, and non-ASCII digits. After a PASS it prints sample output. I kept the script out of this message because it's about 230 lines.

**Where the rules come from.** You didn't list the failures, so I took them from the git history: #552 and #565 (pt_PT), #551 (hi_IN), #471, #472 and #528 (empty and fuzzy entries), #461 (fa_IR with a German header), and Hungarian and zh_HK missing from the README list.

**What I ran**
- I ran every command in the skill on a scratch `ms_MY` locale and deleted it afterwards. With every entry empty, the full test suite still passed (894 tests), which is why the skill needs the check. The check failed on it with 89 problems.
- I broke a filled-in catalog in 8 ways, and each one produced its own FAIL line.
- Before I fixed them, 4 of the script's 17 messages were wrong. One example: the samples were coming from an installed humanize, not this checkout.
- **Not run:**
  - A fresh agent on a real locale, because I couldn't start one here. To try it, ask: "Add a Malay (ms_MY) translation."
  - ruff, black and mypy, which aren't installed here. Run `prek run --all-files`; it will lint the new script.

**Choices**
- The skill loads on its own, because contributors won't know to type `/add-locale`.
- Only fr_FR and ta_IN pass the check today, so use it for new locales only.
- Things I left out:
  - Fixing existing locales. de_DE translates "1 year, 1 month" as "ein Monat".
  - Requiring a test for each new locale.
  - A pointer in CONTRIBUTING for agents other than Claude Code.

Land this as its own PR. If an agent still gets a locale wrong, tell me what it did and I'll change the line or check that covers it.

</details>

<details>
<summary><b>Lauren Tan's own skills (pstack)</b></summary>

I added the skill at `.claude/skills/add-locale/SKILL.md`, which is where Claude Code looks for project skills. The skill is short because most of its rules now run as code: a script creates and checks the catalog, and new tests guard every locale in CI.

I wrote the checks from this repo's own history. Every locale fix in the log was a mistake that a check could catch or flag, so I replayed the old broken catalogs from git against the new checks:

| Past mistake | PR | Caught by |
| --- | --- | --- |
| `pt_PT` used Brazil's plural rule `(n > 1)` | #552 | `check` and a new CI test fail |
| `fa_IR` header said `Language: de` (copied from German) | #461 | `check` and a new CI test fail |
| Korean entries left `#, fuzzy`, so gettext ignored them | #528 | `check` fails (29 entries) |
| Chinese strings left empty, so English showed | #472 | `check` fails |
| `pt_PT` used `milhão` for every plural form | #565 | `check` prints it for review |
| `.po` files had line numbers | #517 | `check` fails |
| A language missing from the README list | | New CI test fails. It found two: Hungarian and the Hong Kong (Traditional Chinese) catalog were never listed |

**What changed**

- **`scripts/locales.py new <locale>`** writes the new catalog. It extracts every message from the source in the same order as `update-translations.sh` (I checked: the body matches `ta_IN` exactly). It also writes the right headers and takes the plural rule from CLDR, so nobody types `Plural-Forms` by hand anymore.
- **`scripts/locales.py check <locale>`** fails on everything in the table above. It also fails on wrong placeholders, decimal and thousands separators that differ from CLDR, a missing README entry, no tests for the locale, or a leftover `humanize.pot`. It then compiles the catalog and prints real humanize output: `naturaltime`, `intword` from a thousand up to a googol, ordinals, sizes and so on. For each `msgstr[n]`, it lists which numbers use that form. That output is what a reviewer reads.
- **`tests/test_locales.py`** runs in normal CI. For every locale it checks the README list, the `Language` header, placeholders and plural rules. Eight older catalogs (`bn_BD`, `fa_IR`, `he_IL`, `ko_KR`, `lv`, `tlh`, `zh_CN`, `zh_HK`) have plural rules that disagree with CLDR. They sit in a frozen `LEGACY_PLURAL_FORMS` list, so they're skipped instead of failing. If one of them gets fixed, the test asks for it to be removed from the list.
- **The skill** walks an agent through the steps, then covers the things code can't judge. Scale-word plurals have a singular-looking `msgid_plural`. Billion means 10⁹. Ordinal suffixes go right after the digits. Machine translation has to be disclosed. It ends with a table that maps each rule to what enforces it.
- **README:** the old `msginit` steps now point to the script and the skill. I added Hungarian and Traditional Chinese to the language list.
- **`requirements-mypy.txt`:** added `babel`, because the new script imports it.

**Choices I made without asking you**

- I built the tools on Babel, not GNU gettext. Babel is already in the tox deps, and gettext often isn't installed (it isn't here). CI's "Translation catalogs up to date" job still runs `update-translations.sh` as the final check.
- New locales get the CLDR plural rule. Romance languages are the exception: they get the two-form rule (dropping CLDR's "exact millions" form), which every Romance catalog here already uses.
- `check` fails on empty or fuzzy entries only for the locale you name. If CI did this for every locale, adding a new English phrase would break every catalog at once.

**Verified:** I added a throwaway `sw_KE` locale end to end with the script, passed `check`, ran the full suite (1006 passed), then removed it. Without it, the suite has 1001 passed and 10 skipped (8 of the skips are the legacy plural rules). The other 2 are existing tests that need GNU gettext.

**Not verified:** ruff, black and mypy aren't installed here, so I haven't run lint or type checks on the new files. I wrote them to the repo's ruff settings and typed them for strict mypy. I also couldn't run `msgmerge`, so whether the CI catalogs job leaves a new catalog unchanged will first show up on a real PR. Nothing is committed.

</details>

<details>
<summary><b>Claude with no skill</b></summary>

I added a skill at `.claude/skills/add-locale/`. Claude Code picks it up from there on its own. It is a step-by-step guide plus a helper script, and the script does the checking you would otherwise do by hand. I tested it by adding a full Czech locale with it, start to finish, then deleted the Czech files. So the only new thing in the repo is `.claude/`, and nothing is committed.

**What's in it**

- `SKILL.md` lists exactly which files a locale PR may change: the new `.po`, a line in the README list, and the separator tables in `i18n.py` only when needed. It then walks through the steps and says how humanize uses each message, which is where people go wrong:
  - `%d` has to stay in every plural form; leaving it out causes a `TypeError` at runtime.
  - The big-number words need real plural forms. This is the `pt_PT` "milhão/milhões" fix.
  - `%s ago` gets a phrase in its plain dictionary form, so case-inflecting languages need a construction that works with that form.
  - `%d Bytes` is used for every count except 1, not as a normal plural.
  - How the ordinal contexts work.

  It also includes a table of correct `Plural-Forms` rules. A wrong rule is behind the earlier `pt_PT` fix.
- `scripts/locale_tool.py` has four commands:
  - `new` creates the catalog with every message, in the order and layout CI expects. It refuses a plural rule that doesn't match CLDR's plural data, which babel ships with.
  - `check` catches:
    - missing or reordered placeholders
    - the wrong number of plural forms
    - empty or fuzzy entries
    - header placeholders
    - catalogs that are out of date with the source
    - any layout that CI's `msgmerge` step would rewrite (`--fix` repairs the layout)
  - After the checks, `check` compiles the catalog in a temporary folder and prints real humanize output for every message. The agent has to read that output, because grammar is the one thing the checks can't judge.
  - `selftest` confirms the layout code still matches the committed catalogs.

  The script needs only babel, which the tox environments already install, not GNU gettext.

**Verification**

- `selftest` reproduces all 38 existing catalogs byte for byte.
- Running `check` on existing catalogs and on deliberately broken copies gave the expected errors.
- In the Czech trial, the full test suite passed with the new locale compiled: 894 passed, 2 skipped. Both skips are `test_update_translations`, because gettext isn't installed here.
- The preview caught a real grammar mistake in my own draft ("před sekunda"). The skill now uses that as its example.

**Not tested here**

- GNU gettext isn't installed in this environment, so I couldn't run `msgfmt --check` or `scripts/update-translations.sh` against a new catalog. The skill tells agents to run both when gettext is available, and CI runs them anyway.
- ruff, black and mypy aren't installed either, so the script hasn't been linted. I kept to your ruff settings by hand. If the pre-commit hooks reformat it on the first commit, that's harmless.

**Choices I made for you**

- **Every entry must be translated.** Unit symbols like `kB` must be copied rather than left empty. Many existing catalogs leave them empty, but for new locales I'd rather force a decision.
- **New locales get their separators.** If CLDR says the locale writes numbers differently, the agent adds it to the separator tables in `i18n.py`, with a test. This is how `de_DE`, `fr_FR` and `tr_TR` are set up. `ru_RU` and `es_ES` aren't in the tables, so if you'd rather not do this, step 6 is easy to drop.
- **The report must say whether a native speaker has reviewed the translation.** A catalog that passes every check can still be bad Czech.

**Existing problems I found but didn't change**

- `zh_HK` has a catalog but isn't in the README's language list.
- The separator tables look up the exact name passed to `activate()`. So `activate("fr")` loads the French text but keeps `1,234.5`.
- The README's "add a new locale" steps use `msginit -i humanize.pot`, but that file only exists after you run the update script. `msginit` output also isn't the layout CI accepts, so you may want the README to point to the skill instead.

</details>

Read every file each one wrote in the real repository on the [landing page](https://gloriamu0001.github.io/tradecraft/#three-ways-lt).

## Install

### Claude Code: the builder and the showcase skill

```text
/plugin marketplace add gloriamu0001/tradecraft
/plugin install tradecraft@tradecraft
```

Then start a new session and say, for example: *"Build me a skill that works the way Paul Graham judges startup ideas."* New to Claude Code? The [getting-started guide](docs/getting-started.md) walks through every step.

### Claude app (claude.ai, Claude Desktop): the showcase skill only

A build needs Claude Code. The skill it built also runs in the Claude app.

1. Turn on **Settings → Capabilities → Create and edit files**. Skills need it.
2. Download [way-of-simon-willison.zip](https://github.com/gloriamu0001/tradecraft/releases/latest/download/way-of-simon-willison.zip). Don't unzip it.
3. Open **Plugins** in the sidebar, click **Add → Upload plugin**, and drop in the zip.
4. In a new chat, ask: *"Build me a small tool where I paste meeting notes and get the action items."*

### Any agent: Codex, Cursor, GitHub Copilot, Gemini CLI and more

Needs [Node.js](https://nodejs.org).

```bash
npx skills add gloriamu0001/tradecraft --list                          # see the skills
npx skills add gloriamu0001/tradecraft --skill way-of-simon-willison   # one skill
```

tradecraft itself relies on Claude Code's helper agents, so a build may not run in other agents.

## Use it

- **Build an expert skill:** "Build a skill for how [person] does [job]." tradecraft shows one screen with the jobs it found and the cost, and asks at most three questions.
- **Use a built skill:** ask for the job ("Build me a tool that…"), say "with me" to decide each key choice yourself, or ask a question to get advice.
- **Add a job later:** run tradecraft again on the same person and name the new job. It keeps the profile.

## Limits

- **Costly.** A build uses a large share of a plan's usage.
- **Public work only.** tradecraft uses what you can lawfully open. Paywalled or private material stays out unless you supply your own copy.
- **Not endorsed.** `way-of-simon-willison`, `way-of-paul-graham` and `way-of-lauren-tan` are built from the public work of Simon Willison, Paul Graham and Lauren Tan. None of them made, reviewed or endorsed these skills. The same holds for any skill you build about a real person.

## Privacy and security

tradecraft collects no data and has no server. During a build it searches the web for the expert's public work, and every helper is told to send none of your personal data. See [privacy](docs/privacy.md) and [security](SECURITY.md).

## License

[CC BY-NC-SA 4.0](LICENSE). You may use, share and adapt tradecraft for non-commercial purposes, with credit, and you must share adaptations under the same license.

**Third-party material.** `skills/way-of-simon-willison/jobs/build-a-single-page-tool-examples.md` quotes Simon Willison's own prompts and tool code as examples. The code comes from [simonw/tools](https://github.com/simonw/tools) under the Apache License 2.0 and stays under that license. The prompts remain his. The CC BY-NC-SA license above does not cover them. `skills/way-of-lauren-tan/jobs/write-an-agent-skill-examples.md` quotes skills and playbooks from Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack), under the MIT License, whose full text is at the end of that file. They stay under that license, and the CC BY-NC-SA license above does not cover them.

## Contributing

Reports of real builds help most: who you built, what it cost and what went wrong. See [CONTRIBUTING](CONTRIBUTING.md) and the [changelog](CHANGELOG.md).
