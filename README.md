<div align="center">

# tradecraft

**Name an expert whose work you admire. tradecraft studies what they actually do and builds a skill that does one real job their way, then tests it against plain Claude.**

It works from the expert's real work, keeps only what plain Claude would not do anyway, and hands you a tested skill you can use in your own name.

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/gloriamu0001/tradecraft)](https://github.com/gloriamu0001/tradecraft/releases/latest)
![Built for Claude Code](https://img.shields.io/badge/built%20for-Claude%20Code-D97757)
[![Security scan](https://github.com/gloriamu0001/tradecraft/actions/workflows/scan.yml/badge.svg)](https://github.com/gloriamu0001/tradecraft/actions/workflows/scan.yml)

[Landing page](https://gloriamu0001.github.io/tradecraft/) · [The showcase](#the-showcase-simon-willison) · [Install](#install) · [Never used a terminal? Start here](docs/getting-started.md)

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

## How a build runs

You have one conversation with tradecraft at the start. After that it works on its own, and asks again only if it cannot read a key source.

| Step | What happens | Model |
| --- | --- | --- |
| 1. Align | It writes down what it already believes, scans the record and counts the real examples of each job. You choose the job | Opus |
| 2. Research | It collects every reachable example with its evidence, sets two or three aside for the tests, does the job twice with no skill, and condenses the notes | Opus to read, Sonnet to fetch pages |
| 3. Extract | It sorts every finding against the runs with no skill and writes the job guide and the profile | Fable, Anthropic's strongest reasoning model, set to think hard |
| 4. Package | It fills the templates, checks the structure and traces every statement to the evidence | Opus |
| 5. Test and hand over | Fresh agents run the three tests. One round of fixes. It labels the job and writes the hand-over | Opus and Sonnet as the two judges |

**What a build needs.** Claude Code, with helper agents and web search allowed, and a plan that includes Opus, Sonnet and Fable. A build uses tens to hundreds of millions of tokens, depending on how much public work the expert has. tradecraft warns you on its first screen that a build is long and uses a lot of your plan, before you commit. To use fewer tokens, start Claude Code on a cheaper model and tell tradecraft at the start which models to use for its helpers. It keeps its test agents on the stronger models, so the test results stay trustworthy.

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
- **Not endorsed.** `way-of-simon-willison` is built from Simon Willison's public work. He did not make it, review it or endorse it. The same holds for any skill you build about a real person.

## Privacy and security

tradecraft collects no data and has no server. During a build it searches the web for the expert's public work, and every helper is told to send none of your personal data. See [privacy](docs/privacy.md) and [security](SECURITY.md).

## License

[CC BY-NC-SA 4.0](LICENSE). You may use, share and adapt tradecraft for non-commercial purposes, with credit, and you must share adaptations under the same license.

**Third-party material.** `skills/way-of-simon-willison/jobs/build-a-single-page-tool-examples.md` quotes Simon Willison's own prompts and tool code as examples. The code comes from [simonw/tools](https://github.com/simonw/tools) under the Apache License 2.0 and stays under that license. The prompts remain his. The CC BY-NC-SA license above does not cover them.

## Contributing

Reports of real builds help most: who you built, what it cost and what went wrong. See [CONTRIBUTING](CONTRIBUTING.md) and the [changelog](CHANGELOG.md).
