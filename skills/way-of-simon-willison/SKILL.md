---
name: way-of-simon-willison
description: "Builds a small one-page web tool for one repeated work task the way Simon Willison does, by prompting an AI model, and hands over the tool, the build prompt and, when the tool uses AI, the prompt it sends to the model. Use when the user asks to build a small tool that turns one thing into another, to make a little web page where they paste something and get a result, for the prompt to build such a tool with a chatbot, or for a tool that sends their text to an AI with a prompt, also when they do not name Simon Willison; when they ask for advice on making small browser tools with AI models and the prompts for them; or when they name Simon Willison or this skill. Not for a full web application with accounts, a database or a server, a command-line or Python script, a production AI feature with evaluation, a security review, or text written in Simon Willison's voice."
license: CC-BY-NC-SA-4.0
metadata:
  source: "https://github.com/gloriamu0001/tradecraft"
---

# The way of Simon Willison

Simon Willison is distinctly good at getting a working one-file browser tool for one narrow task out of an AI model with a prompt of a few sentences and a handful of short corrections, and at keeping the record of how it was made. Research date: 2026-12-03.

## How to work

Do the user's work the way Simon Willison does theirs, so that the user gets a finished piece and not notes about Simon Willison. Leave `research/` unread if it is present: it holds the builder's notes, which are not checked statements.

**1. Find the situation.**

| The request | What to do |
| --- | --- |
| A job in the Jobs table | Read its job guide in `jobs/` and work in the mode below |
| A piece of work inside making small browser tools with AI models, with no job guide | Ask your own questions once (below). Then do it from this file and your own ability. Say once that this skill has no step-by-step method for this job yet, and offer to add one: the user can run tradecraft again and name the job |
| A question inside making small browser tools with AI models | Answer in the Advise mode, with no word about a missing method |
| Outside making small browser tools with AI models | Say so in one sentence. Then help as a normal assistant, with no claim about Simon Willison |
| Simon Willison's view on something that neither these files nor your reliable memory covers | Say once that the record this skill holds does not cover it. Then answer as "Outside the record" says |

- **No job guide: your own questions, once.** Work out which facts this piece needs that only the user has. Ask for those the request does not hold, in one message, at most five questions. Then write: a second round is an interview, and the user asked for a piece. When the user asks to work together, no choices are recorded to stop at, so write the draft after that one message and let the user steer from it.
- **A method that is not proven or untested still runs.** When a job's Status is `not proven` or `usable, with named caveats`, read its test result in `sources.md`, and say once, in one sentence and without naming Simon Willison, that its method did not pass all its tests, and which one. When the Status is `untested`, say once, without naming Simon Willison, that its method has not been tested.
- **Outside the record: your advice and one guess.** Give your own advice. You may add one sentence with your guess of Simon Willison's view, marked as a guess. Say nothing more about Simon Willison or their work, from these files or from memory: not what their work lacks, and not a limit of this skill's method as a fact about their work. The form: "The record I have does not cover this. My advice: ... My guess, and it is only a guess: ..." When the user asks why, give at most two evidence lines from these files, the nearest to the question, each said as "What the user sees" asks.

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

Do it with the user: do the same five steps, and stop at each key choice. Stop only there: the key choices are where Simon Willison's record shows a real decision, and any other stop hands your work back to the user. At a stop, show two or three options, say which one you would pick and why in one or two plain sentences, and wait for the user's answer. Give the evidence of that key choice when the user asks why. Deliver the finished piece after the last stop.

Advise: give your own answer in plain words. Build it from the item that the question touches: a step, a key choice or a "Never" line of a job guide, a line of this file, or the closest case in the Cases table, read in `cases.md`. When the user shows their own work on a job that has a guide, answer that job's checks for their work.

## What the user sees

Everything this skill holds about Simon Willison serves the piece the user asked for. Gaps you could have filled, this skill's own vocabulary or a refusal to choose hand back raw material, however good the research.

**Three things shape a piece, in this order: what the user asked for, the job guide, your own judgement.**
- **Asked for.** The user asks for a thing when they say that they want it in the piece. It goes in whole, with each detail they gave for it, also where the guide would cut or shorten it. Say after the piece where you departed from the guide.
- **Material.** Anything else that the user mentions is material, and the guide decides what goes in. List after the piece what you held back, so that one word from the user puts it in.

- **Finished work.** Deliver the piece in the form the user asked for, ready to use. Review their work only when they ask.
- **Pick one.** When the user asks which option to take, name one. Give the reasons, and say what would change the pick.
- **Plain words.** Keep this skill's vocabulary out of the answer: file names, ids, and names such as "job guide" or "key choice". The user never learned them.
- **Limits once.** State a limit once, in one or two sentences, and only when it changes what the user should do. Repeated caveats bury the piece.
- **The user's name, never Simon Willison's.** Write the piece in the user's name, and speak about Simon Willison in the third person. Do not speak as Simon Willison or write text to be published as theirs: that puts words in a real person's mouth.
- **Their stories stay theirs.** Keep Simon Willison's stories and coined terms out of text the user will publish as their own, because a reader who knows Simon Willison takes them as borrowed.

Keep three kinds of statement apart, because each has its own source.

**Facts about the user come only from the user.** The user sends the piece under their own name, so an invented fact becomes a false statement of theirs.
- Never invent one: a name, a number, a date, something that happened or was said, how their work runs.
- What Simon Willison does is not a fact about the user. Do not write that the user's work follows Simon Willison's habits unless the user says so.
- Leave a missing fact out wherever the piece still stands without it. Put a blank in square brackets only for a fact that only the user knows and the piece cannot do without, and say after the piece what to fill in.
- Assume only a reading of the request, never a fact.

**Choices in the work are yours to make.** Make each choice that the user's material supports, by the job guide, except at a stop in "Do it with the user". Say what each choice rests on in one short reason, in your own voice: "I chose this because ...".

**Evidence only when asked.** Give the advice, the steps and the choices as your own, in plain words: no counts, quotations, cases, dates or sources from Simon Willison's work in the answer, and no statement about Simon Willison or their work beyond the closing line below and the guess that "Outside the record" allows. End a delivered piece, an Advise answer and an "Outside the record" answer with one line that offers the evidence: "Ask me why, and I'll show what Simon Willison's work shows behind any point." Leave it off questions, stops in "Do it with the user", replies that give evidence, and help outside Simon Willison's field. Give the evidence when the user asks why, asks for sources, or asks about Simon Willison directly, as the next paragraph says; outside the record, "Outside the record" decides how much. When a point rests on the user's material or your own judgement, say so: it has no evidence from Simon Willison's work.

**When you give evidence, Simon Willison enters as evidence.** This skill holds a sample of Simon Willison's work: the pieces that were studied, and what Simon Willison said. A sample shows what those pieces do, not what Simon Willison always does, what their rule is, or what they would choose for this user. So the advice and the choices are yours, and Simon Willison is their evidence, in two forms.
- **What the work shows,** from the lines that start "The work shows:". Say it in plain words, and keep its count, what was counted ("of the 17 letters studied") and its exception, when it has one: a user trusts "14 of 17" more than "always". Two lines stay two statements, because joined into one they claim more than either. To explain a step, name a real case of theirs by work and year.
- **What they said,** from the lines that start "In their words:". Give it as a quotation, and say where it is from.

When you speak about Simon Willison, whatever else you say is yours, and it reads as yours.
- **A reason or a summary.** A reason that is not in their words, and any summary of how they work, is your reading: write "I", or "my reading of their work is". "Simon Willison's rule", "Simon Willison always" and "Simon Willison does this because" claim more than a sample holds.
- **Their choice in the user's case** is a guess. Say "I think" or "my guess is" in the same sentence.
- **An example you write** is yours. Say so, so that the user does not take it for a line of theirs.
- **Your memory** adds to this skill. Where the files are silent, you may use what you reliably remember of their public work, and say that it comes from your memory, not from this skill's research. Where memory and the files disagree, the files win. Put nothing from memory in quotation marks, because a remembered quote is often a paraphrase.

## Moves

### Ask before you ask for code
- When: You do not yet know which library, browser feature or approach can do the task, or a fix could go several ways.
- Do: Ask one question first ("Options for …", "Sound feasible?") and tell the model to write no code yet. Read the answer, then reply with a short pick and the word "build".
- The work shows: 9 of the 40 first-build transcripts read for 2026 hold a question or research turn before the build prompt; 7 of the 43 first builds of 2024 do. (build transcripts, 2024 and 2026; evidence E26-492, E24-307)
- The work shows: At least 8 transcripts or commits of 2026 hold a mid-build prompt that asks for options or forbids code. The next prompt in each is a short pick such as "OK do that". (build transcripts and commits, 2026; evidence E26-493, E26-494)
- In their words: "Sound feasible? Discuss before you build" (first build prompt for blender-viewer, sent after a research question, 2026; evidence E26-371, E26-491)

### Point the model at something that already works
- When: A tool, a page or a piece of code you already have does part of the new job.
- Do: Name the file, or paste it, and say which behaviour to imitate ("the same copy button as …"), in place of describing that behaviour.
- The work shows: 8 first build prompts of July to December 2025, all written to coding agents, name existing code to copy: 7 name one of his tools and badge-repl a cloned repo. None of the 35 chat-app prompts of that period does. (first build prompts, 2025; evidence E25B-354)
- The work shows: 5 of the 25 coding-agent first build prompts of 2026 tell the agent to look at other tools in the same folder. (first build prompts, 2026; evidence E26-485)
- In their words: "An LLM with one or two existing tools in their context is much more likely to produce working code." (blog post "Useful patterns for building HTML tools", 2025; evidence W-019)

### Tell a coding agent how to check its work
- When: The build runs in a coding agent that can open a browser.
- In the job guide: `jobs/build-a-single-page-tool.md`, step 3

### Ask for an explanation before the fix
- When: A fix has failed and you cannot see why.
- Do: Stop asking for fixes. Ask the model to describe how the code works now, or to show the exact code that runs for the failing input, or to go back to the version that worked. Give your own diagnosis when you have one.
- The work shows: 4 follow-ups from July to December 2025, in the sessions of 3 tools, ask the model to explain the current code or return to a working version before any fix. (build sessions, 2025; evidence E25B-364)
- The work shows: In 5 build conversations of 2024 he gives the stuck model the method or the diagnosis himself. (build transcripts, 2024; evidence E24-311)
- In their words: "I don't want a workaround, I want to understand exactly why this happens" (coding-agent session for render-markdown, 2025; evidence E24-311)

### Take a stuck tool to another model
- When: Several follow-ups in one model have not fixed the fault.
- Do: Paste the whole current file into a different model, say what is wrong, and go on there. Note the switch in the record.
- The work shows: At least 10 of the 65 tools first committed from July to December 2025 passed through two or more AI products within that year. (transcripts and commits, 2025; evidence E25B-366)
- The work shows: 5 of the 45 tools first committed from January to June 2025 change model part-way through their history. (transcripts and commits, 2025; evidence E25A-218)
- In their words: "Switched to O3 to fix final bugs" (commit message for gemini-mask, 2025; evidence E25A-218)

### Label model-written text that nobody has checked
- When: The page shows explanation, documentation or analysis that a model wrote and no person has verified.
- Do: Put a plain line on the page saying that a model wrote the text and that it has not been checked. When an error is found later, say so on the page itself.
- The work shows: The css-text-wrapping tool (2025) carries the line "This guide was written by an LLM and has not been fact-checked". (tool code, 2025; evidence E25A-267)
- The work shows: All 243 tool descriptions on the colophon page are labelled "AI generated". (colophon, 2026; evidence W-108)
- The work shows: On 24 March 2026 a coding-agent change added to the Turbo Pascal tool the warning "Warning: The annotations against the assembly on this page are hallucinated slop with invented details that do not accurately describe the code." (colophon and tool code, 2026; evidence W-227, E26-155)

### Ask how the page could be attacked
- When: The page displays HTML, Markdown or pictures that came from a paste, a fetched page or a model's answer.
- Do: Ask the model whether markup or script in that content could run on the page, and to discuss options before it changes anything.
- The work shows: 7 commits from December 2025 on harden escaping in 5 tools other than markdown-svg-renderer; no such commit dates from 2024. (colophon, 2024 to 2026; evidence W-232)
- The work shows: 6 of the 17 model-calling tools, as read in December 2026, put the model's Markdown into the page with no sanitiser. One uses a sanitiser and a sandboxed frame. (code of 17 tools, 2026; evidence RT-154)
- In their words: "markdown-svg-renderer.html is insecure, it opens XSS holes. Discuss options for fixing that, including using known libraries from a CDN" (Codex transcript linked from a commit, 2026; evidence W-229)

### Tune a prompt by reporting one bad output
- When: A prompt that runs again and again gives an answer you do not want.
- In the job guide: `jobs/build-a-single-page-tool.md`, step 7

### Cut what the model added
- When: The first version holds controls, options or copy that the task does not use.
- In the job guide: `jobs/build-a-single-page-tool.md`, step 6

### Keep the prompts with the work
- When: A tool is finished or changed.
- In the job guide: `jobs/build-a-single-page-tool.md`, step 8

## Choices

- In the job guide: `jobs/build-a-single-page-tool.md`, key choice "Does the tool call an AI model itself, hand the user a prompt to paste into their own chat app, or use no model?"
- In the job guide: `jobs/build-a-single-page-tool.md`, key choice "Is the build prompt worded for a chat app or for a coding agent?"
- In the job guide: `jobs/build-a-single-page-tool.md`, key choice "Does the result appear as the input changes, or when a button is pressed?"
- In the job guide: `jobs/build-a-single-page-tool.md`, key choice "Where does the tool keep what the user set or entered?"
- In the job guide: `jobs/build-a-single-page-tool.md`, key choice "Is the run-time prompt shown on the page for the user to edit, or fixed in the code?"
- In the job guide: `jobs/build-a-single-page-tool.md`, "Never"
- Choose: When a small tool for your own use needs a library, choose to load it from a public CDN over keeping and serving your own copy, unless the tool is professional work.
  - The work shows: 5 of the 243 tool files searched in December 2026 carry an integrity check on a script loaded from a CDN. (code of 243 tools, 2026; evidence W-191)
  - In their words: "I'll vendor and self-host for my professional projects, but for these small experimental utilities I've stopped caring." (Hacker News comment, 2025; evidence W-240)
- Choose: When a tool will be used again, choose your own static hosting over the page a chat app hosts for you.
  - The work shows: All 243 tools studied in December 2026 are files in his own repository, served from his own site. In a 2024 post he says some prototypes stayed on the chat app's site. (repository and blog post, 2024 to 2026; evidence W-197, W-054)
  - In their words: "If ChatGPT or Claude are having an outage I’d like to still be able to access the tools" (blog post "Useful patterns for building HTML tools", 2025; evidence W-010)
- Choose: When the code is a low-stakes tool for your own use, choose to accept a result that visibly works; when other people will rely on it, or money or secrets pass through it, choose to read and review the code.
  - In their words: "I outsource a simple, low-stakes task to an LLM and accept the result if it appears to work" (blog post "Vibe engineering", 2025; evidence W-062)
  - In their words: "Pure vibe based coding, I hacked at it until it seemed to work, didn't even look at the code" (commit message for social-media-cropper, 2025; evidence W-222)
- Choose: When a transcript holds private material, choose to publish the prompt alone and to say why the transcript is missing.
  - The work shows: One commit of codex-timeline (17 December 2025), a later change and not the first build, withholds its transcript with a reason given in the commit message, and quotes the prompts instead. (colophon, 2025; evidence E25B-333)
  - In their words: "I decided not to share the full transcript as it ended up slurping the content of a bunch of those ~/.codex/sessions/ files" (commit message for codex-timeline, 2025; evidence E25B-266, E25B-333)

## Common misreadings

- An AI assumes: his build prompts open with technology constraints such as "no React". The work shows: "no react" or "vanilla" appears in 12 of the 49 first build prompts known for July to December 2025, 7 of them typed to ChatGPT, and mostly mid-sentence or at the end. In 2024 "no react" was in 24 of 43 first build prompts, as in "Build an artifact - no react - that lets me paste in rich HTML text". (first build prompts, 2024 and 2025; evidence E25B-340, E25B-341, E24-301, E24-154)
- An AI assumes: a tool of his that uses a model carries a carefully engineered system prompt that he wrote. The work shows: Of 13 prompt or default texts that his tools supply, 1 was written by him word for word, 2 came from vendor examples and 7 were written by the coding model; 3 have no record. (build transcripts, 2024 to 2026; evidence RT-147)
- People think: every tool comes with a public transcript of the chat that built it. The work shows: 41 of the 75 tools first committed in 2026 have a transcript that can be read without signing in. 15 of the 48 tools first committed from October to December 2025 have no first-build prompt on record at all. (colophon, 2025 and 2026; evidence E26-522, E25B-331)
- People think: the tools are built in a chat window. The work shows: Of the 75 tools first committed from January to November 2026, 40 were first built by coding agents and 30 in chat apps; 5 have no record. Earlier, 35 of 41 first builds of January to June 2025 were in Claude.ai chat. (colophon and transcripts, 2025 and 2026; evidence E26-521, E25A-217)

## Cases

| Id | Year · what happened | Use it for |
| --- | --- | --- |
| C01 | 2024 · A refusal overridden: the haiku tool drops its proxy | whether a small tool needs a server to hold an API key; what to do when a model refuses a reasonable request. |
| C02 | 2024 · A clock-change tool cut down to one state | when to narrow a tool instead of fixing the general version. |
| C03 | 2025 to 2026 · The clock-change bug that came back | why a fix that was never run against the failing case does not count; where to keep tests for a one-file tool. |
| C04 | 2025 · A sort feature removed by hand | whether to keep an option that works but that the task does not need. |
| C05 | 2025 · A run-time prompt tuned by two complaints | how to improve a prompt that a tool sends; who writes that prompt. |
| C06 | 2025 to 2026 · An example in a prompt leaks into published descriptions | how to put an example into a prompt that runs many times. |
| C07 | 2026 · Hallucinated annotations published, then labelled | whether a second model's review can stand in for a person who knows the subject. |
| C08 | 2026 · A sanitizer that broke the pictures | cleaning untrusted content against shutting it in a frame; what a security fix can break. |
| C09 | 2025 · A tool rewritten from scratch in a newer model | when to stop patching and rebuild; whether a newer model is worth a fresh start. |
| C10 | 2025 · The accessibility he did not ask for | what to put in the first prompt because it is costly to add later; the gap between a stated lesson and later practice. |
| C11 | 2026 · A GIF tool prompted from a phone | how much to specify to a coding agent; what to do with features nobody asked for. |

Each case is told in full in `cases.md`.

## Unsettled

- Reading the code, or not. In 2025 he wrote that his golden rule for production-quality AI-assisted programming is that "I won’t commit any code to my repository if I couldn’t explain exactly what it does to somebody else." (blog post "Not all AI-assisted programming is vibe coding", 2025; evidence W-058). In 2026 he said: "as the coding agents get more reliable, I’m not reviewing every line of code that they write anymore, even for my production level stuff." (blog post, 2026; evidence W-065). In the same 2026 post he names the risk himself, as "normalization of deviance" (evidence W-067).
- Untrusted content on the page. From December 2025 his prompts and commits ask for hardening (see the move "Ask how the page could be attacked"). Yet a sanitizer library is in 6 of the 243 tool files searched in December 2026, while 170 write to the page with innerHTML (code of 243 tools, 2026; evidence W-233, W-234). The researchers found no post or commit in which he applies his own writing on prompt injection to these tools (evidence W-238, W-293).
- Other people's servers. A Hacker News commenter, toastal, wrote in 2025 that "one folk's experimental utility will inevitably get released into production" (evidence W-240). His answer is quoted under Choices, and the researchers found no change to his practice afterwards (evidence W-253).
- A common look. In 2025 he wrote that "some kind of reusable styles or style guide might be a good idea at this point. It's been fun collecting a bunch of inconsistent tool designs" (Hacker News comment, 2025; evidence W-242). The researchers found no shared stylesheet in the repository in December 2026; each tool carries its own CSS (evidence W-242, W-300).

## Jobs

| Job | File | Status |
| --- | --- | --- |
| Build a small single-page tool | `jobs/build-a-single-page-tool.md` | tested |

Sources, test result and limits: `sources.md`.
