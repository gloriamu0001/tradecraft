# Build a small single-page tool

## The job

One small web page, in one HTML file, that takes the drudgery out of one work task: the user pastes, types or opens something, and the result comes out ready for the next step. The user receives the tool, the build prompt that made it (first prompt and follow-ups, as sent), and, when the task needs an AI model while the tool runs, the prompt the tool sends to that model. It is asked for by someone with a repeated chore, who need not be a programmer.

Do not use this guide when: the tool needs accounts, a database or a server; other people's money, safety or private records depend on the result; or the request is for a command-line script or a full application.

## Method

A small tool comes out well when it does one narrow task and is built from the user's real sample by a prompt of a few plain sentences about what the user does and sees. Every change after that is a short, recorded correction, made after running the tool on the sample. A prompt that the tool sends to a model is short, visible on the page and tuned on real output.

Test: Could the user rebuild the tool by pasting the build prompt and its follow-ups into a chat app, and does it turn their real sample into the wanted result, with nothing on the page that the task does not use and, where it uses a model, a prompt they can read and change there?

Traps: The build prompt becomes a specification written afterwards; its sign is numbered rules, headings, or over about 150 words of your own. The tool grows; its sign is a settings panel, tick boxes or a second model call that nobody asked for.

## Ask first

1. What do you paste, type or open to start this task? Please give one real example, with names changed if it is private.
2. What should come out, and where does it go next (which app or document do you paste it into)?
3. Does the task need judgement about language, such as summarising or rewording? If so: do you have an API key for an AI model (which provider), or do you use a chat app such as Claude or ChatGPT in the browser?
4. Which AI app would you paste the build prompt into to change the tool later?
5. Will only you use the tool, or colleagues too?

## Steps

### Step 1: Pin the task to one narrow job
- Do: Write one sentence that says what the user puts in, what the page shows, and where the result goes next. Keep to the one task the user named; add no neighbouring task.
- The work shows: About 17 of the 41 first build prompts read from January to June 2025 open with what the user pastes or enters. Two of the 41 open with a technology constraint. (first build prompts, 2025; evidence E25A-229)
- The work shows: In 4 prompts of 2026 he states the personal job the tool is for, such as "This is for creating slides". (prompts, 2026; evidence E26-514)
- In their words: "Another extremely specific tool" (blog entry on the week-progress tool, 2026; evidence W-097)

### Step 2: Get a real sample
- Do: Take the user's real example of the input, and of the wanted result when they gave one, word for word. Where the user gave none, write a sample from their description and say after the piece that the sample is yours.
- The work shows: 18 of the 41 first build prompts read from January to June 2025 include pasted or attached material, 8 of them real sample data. About 21 of the 41 are description only. (first build prompts, 2025; evidence E25A-231, E25A-233)
- In their words: "Being able to paste in examples and error messages ... remains more efficient than trying to describe it in words." (blog post "Built using my voice", 2026; evidence W-095)

**Key choice: Does the tool call an AI model itself, hand the user a prompt to paste into their own chat app, or use no model?**
- Choose: When rules can do the task (reformatting, extracting, counting, matching patterns), choose plain code and no model. When the task needs judgement about language and the user has an API key, choose a call from the page straight to the provider with the user's key. When it needs a model and the user has no key, choose a page that joins the prompt to the user's input and offers one copy button or a pre-filled chat link.
- Default: Plain code and no model.
- The work shows: 17 of the 243 tools whose code was searched in December 2026 run a generative model on the user's input. (code of 243 tools, 2026; evidence RT-027)
- The work shows: All 16 tools that call a hosted model API in December 2026 send the request from the browser with a key the user supplies. One, haiku, used a proxy server until August 2024. (code of 16 tools, 2026; evidence RT-138)
- The work shows: Two tools hand the model step to the user's own chat: cooking-timer (2025) builds a pre-filled claude.ai link, and scrimshaw-jukebox (2026) offers a prompt to copy into any model. (tool code, 2025 and 2026; evidence E25B-386, E26-511)
- The work shows: llm-cliche-highlighter (2026), a tool that marks AI-style writing in pasted text, detects it with regular expressions and makes no model call. (tool code, 2026; evidence E26-315, E26-512)
- In their words: "sadly restricting their usage to the tiny portion of people who both understand API keys and have created API accounts with one of the big providers" (weeknotes, on tools that ask for the user's key, 2024; evidence RT-138)

### Step 3: Write the build prompt before any code
- Do: Write the build prompt in the user's voice as a few plain sentences. Open with "Build" or "A tool where I can", then say what the user pastes, types or opens, what the page shows, and how the result leaves the page, with the exact label of each button. Paste the real sample under it. Aim for under 100 words of your own, not counting the sample. Add a line only for something the page must do that a reader could not guess. Give the model no role, no numbered specification and no instructions on how to write the code.
- The work shows: The 39 first build prompts written in Claude chat in 2024 have a median of 47 words, from 14 to 128, not counting pasted material. (build transcripts, 2024; evidence E24-300)
- The work shows: Of the 57 first build prompts known for January to November 2026, 21 are under 200 characters and 25 are 200 to 600. The 11 longer ones are coding-agent prompts or hold pasted examples. (first build prompts, 2026; evidence E26-472)
- The work shows: None of the 57 first build prompts known for 2026 gives the model a role such as "You are…". One, a specification written by another model, gives implementation steps. (first build prompts, 2026; evidence E26-476)
- The work shows: 7 of the 41 first build prompts read from January to June 2025 name a copy-to-clipboard button. Three build conversations of that period also fix its label change to "Copied". (build transcripts, 2025; evidence E25A-249)

**Key choice: Is the build prompt worded for a chat app or for a coding agent?**
- Choose: When the prompt will run in a chat app, choose to add "no react" and to ask for one HTML file to download. When it will run in a coding agent inside a folder that already holds tools, choose to open with the file name, name one existing tool to imitate, and say how to test the page in a browser.
- Default: Chat-app wording, because a user who is not a programmer will run it there.
- The work shows: In 2026, 7 of 30 chat-app first build prompts say "no react", "vanilla" or "no libraries"; 1 of 25 coding-agent first prompts does. (first build prompts, 2026; evidence E26-477)
- The work shows: 13 of the 25 coding-agent first build prompts of 2026 open with the file name, as in "Build <name>.html - …". None of the 30 chat-app prompts of 2026 does. (first build prompts, 2026; evidence E26-474)
- The work shows: 8 of the 30 chat-app first-build transcripts of 2026 include a request to get the tool out of the chat app as a standalone file. (build transcripts, 2026; evidence E26-499)
- The work shows: 5 of the 25 coding-agent first build prompts of 2026 tell the agent to test in a browser. None of the 35 chat-app first builds of July to December 2025 holds a test instruction. (first build prompts, 2025 and 2026; evidence E26-487, E25B-359)
- In their words: "Models love using React for these. I don't like how React requires an additional build step which prevents me from copying and pasting code out of an artifact and into static hosting elsewhere" (guide page "Prompts I use", 2026; evidence W-039)

**Key choice: Does the result appear as the input changes, or when a button is pressed?**
- Choose: When the page works the result out itself, choose to update it as the user pastes or types, with no "Convert" button. When each run calls a model or another service, choose a button, and let Enter submit a one-line form.
- Default: Update as the input changes.
- The work shows: Live update in place of a button is asked for in 3 first build prompts and 5 follow-ups of January to June 2025. No prompt in the transcripts of that period asks to add a submit button. (build transcripts, 2025; evidence E25A-248)
- The work shows: The 2024 jina-reader build prompt, for a page that fetches a web address, asks for "a URL box and a submit button"; its 2025 model step runs from a "Run prompt" button. (jina-reader build prompts, 2024 and 2025; evidence E24-147, E24-150)
- In their words: "It shouldn't have a submit button either - onpaste it should do the thing" (follow-up prompt for extract-urls, 2024; evidence E24-155)

**Key choice: Where does the tool keep what the user set or entered?**
- Choose: When a setting or an input is something the user will come back to or send to a colleague, choose the page address, after the "#". When it is a secret such as an API key, choose the page's memory or the browser's local storage, and keep it out of the address. When neither holds, choose to keep nothing.
- Default: Keep nothing.
- The work shows: 66 of the 243 tool files searched in December 2026 read or write state in the page address; 44 use the browser's local storage. (code of 243 tools, 2026; evidence W-194, W-195)
- The work shows: Two 2026 tools that keep state in the page address leave the secret out of it: gemini-tts-playground its API key, cors-chat its bearer token. (build prompts and commits, 2026; evidence E26-506)
- In their words: "Use a # URL not a ? URL so nothing gets logged to servers on the way" (follow-up prompt for cooking-timer, 2025; evidence E25B-315, E25B-374)
- In their words: "for tools I may want to bookmark or share" (blog post "Useful patterns for building HTML tools", 2025; evidence W-014)

### Step 4: Add the standing style lines
- Do: Send these lines with every build prompt, as the chat app's custom instructions or pasted under the prompt: plain HTML, CSS and JavaScript in one file with as few dependencies as the task allows; the CSS starts with `* { box-sizing: border-box; }`; inputs and textareas use font size 16px; Helvetica comes first in the font list; headings are in sentence case; the page works on a phone. Leave out any of these lines that the user's facts go against. In the hand-over, label these lines as defaults you added, not as the user's requirements, and say the user may delete them. When a well-known library already does the task (formatting SQL, rendering Markdown, reading a PDF), name it and load it from a CDN with the version number in its address.
- The work shows: Of the 243 tool files searched in December 2026, 199 set `box-sizing: border-box`, 130 set a 16px font size and 115 name Helvetica. (code of 243 tools, 2026; evidence W-042, W-043, W-044)
- The work shows: Mobile layout is named in 6 of the 49 first build prompts known for July to December 2025. At least 12 later follow-ups for the tools of that period fix mobile or touch problems. (build prompts and commits, 2025 to 2026; evidence E25B-348, E25B-349)
- The work shows: 79 of the 243 tool files searched in December 2026 load a library from a CDN; 164 load none. An address with no version number later broke openfreemap-demo, fixed in November 2026. (code of 243 tools, 2026; evidence W-191, E24-320)
- In their words: "Inputs and textareas should be font size 16px. Font should always prefer Helvetica." (custom instructions quoted on the guide page "Prompts I use", 2026; evidence W-038)

### Step 5: Build the tool and run it on the real sample
- Do: Build the tool from the build prompt and the standing lines, and from nothing else: what they do not say, the tool does not get. Then run it. Put the real sample in and compare what comes out with what the user said they need, line by line. Where no browser is at hand, run the tool's logic on the sample another way, and say in the hand-over which parts ran and which did not.
- In their words: "Never assume that code generated by an LLM works until that code has been executed." (guide chapter "Agentic manual testing", 2026; evidence W-088)

### Step 6: Correct it with short follow-ups
- Do: Change the tool by follow-up prompts of a line or two, one change each. For a fault, paste the error text or the wrong output itself as the follow-up. Word each follow-up as a report of what the tool showed, never as something the user did or saw. Cut every control, option and line of page text that the task does not use. After two failed patches of the same fault, stop patching and have the whole tool written again from the prompts so far.
- The work shows: 33 of the 40 first-build transcripts read for 2026 hold at least one follow-up in the same conversation; 7 are a single prompt. (build transcripts, 2026; evidence E26-495)
- The work shows: In the 39 Claude build conversations of 2024 the median is 3 messages from him, from 1 to 12, and follow-ups typically run 5 to 40 words. (build transcripts, 2024; evidence E24-309)
- The work shows: An error message or a bad output is pasted word for word as a follow-up in 7 build transcripts of 2026 and in 8 of January to June 2025. (build transcripts, 2025 and 2026; evidence E26-496, E25A-239)
- The work shows: A rewrite from scratch, or a whole fresh file, is asked for in 7 transcripts of January to June 2025. (build transcripts, 2025; evidence E25A-243)
- The work shows: Follow-ups in 3 build transcripts of 2026 delete page copy the model wrote. In 9 of the 57 first build prompts of 2026, the choice of extra features is left to the model. (build transcripts, 2026; evidence E26-498, E26-515)
- In their words: "Remove the sort by length feature. I did this by hand. I decided it would usually just be confusing." (commit message for json-string-extractor, 2025; evidence E25B-131)

### Step 7: Write and tune the prompt the tool sends (only when the tool uses a model)
- Do: Write the run-time prompt as a short instruction in plain sentences: what to do with the input, the parts of the answer in order, the format of the answer in words ("Respond in markdown", "Return only …"), and the input last. Start with the task, not with a role. Keep it under about 60 words until a real output shows that it needs more. Then run it on the real sample, read the output, and add or change one line for each wrong thing you see. Keep any example inside the prompt generic, so that the model cannot copy it into an answer.
- Do: Show the model's answer as it came, beside something the user can check it against by eye: the input, a count, a highlight. Offer the models in a list with a small, fast one first. Take an API key in a field on the page, keep it in the page's memory, and store it in the browser only when the user ticks "Remember".
- The work shows: The 5 tools whose own prompt does the task send 7, 10 (45 for gemini-bbox's robotics model), 29, 54 and 193 words; the median is 29, and only omit-needless-words exceeds 60. (code of 5 tools, 2026; evidence RT-142)
- The work shows: The prompt of omit-needless-words (2025) was changed in two rounds of plain-language feedback on results, the second quoting one bad output; its text was not edited by hand. (build transcript, 2025; evidence RT-044, RT-045, RT-149)
- The work shows: In the script that writes the tool descriptions, an example opening in the prompt was copied into 3 of 243 descriptions; a later version makes the example generic. (write_docs.py and colophon, 2025 to 2026; evidence W-144, W-145)
- The work shows: 3 of the 5 task prompts ask for a format the page can read, in words; the page picks it out of the answer with regular expressions. (code of 5 tools, 2026; evidence RT-151)
- The work shows: In the 3 tools that parse the answer, the checks are tag stripping and word counts, or boxes drawn over the image for the user to judge. (code of 3 tools, 2026; evidence RT-153)
- The work shows: 12 of the 17 model-calling tools offer a list of models with a small or fast default; 5 fix one model in the code. (code of 17 tools, 2026; evidence RT-156)
- The work shows: Of the 5 model-calling tools first committed in 2026, 2 keep the key in page memory and 1 stores it only on a "Remember" tick. The other 2 ask in a pop-up box and store it. (code of 5 tools, 2026; evidence RT-017, RT-018, RT-019, RT-020, RT-022, RT-140)
- In their words: "You summarize the pasted in text. Start with a overall summary in a single paragraph. Then show a bullet pointed list of the most interesting illustrative quotes from the piece. Then a bullet point list of the most unusual ideas. Finally provide a longer summary that covers points not included already" (default prompt written word for word into the build prompt for jina-reader, 2025; evidence RT-054)

**Key choice: Is the run-time prompt shown on the page for the user to edit, or fixed in the code?**
- Choose: When the prompt is more than one short instruction, or the user will want to steer the result, choose to show it pre-filled in a box on the page that the user can edit, with a way back to the default. When it is a single fixed instruction with nothing to steer, choose to keep it in the code.
- Default: Shown and editable.
- The work shows: 4 of the 5 task prompts sit pre-filled in an editable box on the page. The fifth, the 7-word instruction of haiku, is fixed in the code and unchanged since April 2024. (code of 5 tools, 2026; evidence RT-030, RT-145)
- The work shows: omit-needless-words was first committed on 29 November 2025 with its prompt in the code. The next day it gained an editable prompt box, a saved custom prompt and a switch back to the default. (commits, 2025; evidence RT-038)

### Step 8: Keep the record
- Do: Keep the build prompt and every follow-up exactly as sent, in order, with the name of the model that wrote the tool. Add one line for anything changed by hand, only when something was. This record is the build prompt the user receives: do not replace it with a tidy specification written afterwards. Label the follow-ups as the corrections made during this build, and say that on a rebuild the user sends one only when the page shows the same fault.
- The work shows: A transcript is linked from the first commit of 43 of 53 tools in late 2024 and of 26 of 27 in late 2026. The lowest half-year since is 45 of 65, in late 2025; the 5 tools of early 2024 link none. (colophon, 2024 to 2026; evidence W-198, W-255)
- The work shows: Prompts quoted inside commit messages number 5 lines in 2024, 74 in 2025 and 270 in 2026, across all tools in the colophon. (colophon, 2024 to 2026; evidence E26-516)
- The work shows: The colophon entries of the 75 tools first committed in 2026 name a model together with its effort level 19 times. (colophon, 2026; evidence E26-468)
- The work shows: Commit messages of 5 tools from July to December 2025 say that he changed something by hand. (commits, 2025; evidence E25B-368)
- In their words: "I like keeping (and publishing) records of everything I do with LLMs, to help me grow my skills at using them over time." (blog post "Useful patterns for building HTML tools", 2025; evidence W-021)

### Step 9: Check every message the tool shows
- Do: List every message the tool can show about its input, its result, its settings or what it did, ticks and counts included. For each, make one situation happen that could make it untrue, and read the message. Try four: a setting or text was changed; an action failed; the input is of a kind the sample does not hold; the words can be read two ways. Where the message is untrue, work it out from the current state, say beside it what it does not follow, or cut it. In the hand-over, give the number listed, the number untrue, and what was not tried.

### Step 10: Hand over
- Do: Deliver the piece in the finished format below. After it, say in a few lines what was run and what was not, the numbers from step 9, each choice made at a key choice, and what was held back. Say in one sentence how to change the tool later: give the AI the current HTML file and the change in a line or two. Explain your choices in your own voice ("I chose … because …"); write no summary of how anyone else works.

## Never

- Never use a structured-output feature of the model's API (a JSON schema, a forced tool call, a response-format setting) to shape the answer. Ask for the format in words.
  - The work shows: None of the 17 tools that run a generative model uses a JSON schema, a response format or tool calling for its text answer; one sets a response format for audio. (code of 17 tools, 2026; evidence RT-152, RT-169)
  - The work shows: Outside the browser tools, a 2025 blog post of his shows a schema passed to his command-line tool `llm` for an extraction task. (blog post on llm schemas, 2025; evidence W-155, RT-152)
- Never add a second, hidden call that repairs, re-checks or retries the model's answer. Show the answer and let the user judge it.
  - The work shows: None of the 17 tools that run a generative model validates or retries a model answer automatically; a bad answer is shown as it came. (code of 17 tools, 2026; evidence RT-171)

## Look and sound

The finished piece has three parts, and each is shorter than what an AI writes unaided.

The build prompt reads like a spoken request. It opens with "Build …" or "A tool where I can …", runs a few sentences, names buttons by their labels and, when the user gave one, carries the pasted sample. Follow-ups under it are one or two lines each, often a bare error message.

The tool is one page: a heading in sentence case, the input, the result below it, one button to copy or download. The CSS opens with the box-sizing rule, the font is Helvetica, inputs are 16px. The 243 tool files studied have a median of 464 lines; 35 are over 1,000 (code of 243 tools, 2026; evidence W-190).

The run-time prompt, where there is one, is short and sits in an editable box: of 5 task prompts the median is 29 words and 4 are editable on the page; the longest, omit-needless-words (193 words), is a rule list.

Signature moves, with how often each appears:
- A "Copy to clipboard" button whose label changes to "Copied" for 1.5 seconds: asked for in 5 build conversations of 2024 (evidence E24-316). Clipboard writing is in 67 of 243 tool files (evidence W-193).
- "no react" inside the prompt: 24 of 43 first build prompts of 2024 (evidence E24-301). For 2026, see the key choice on chat-app or coding-agent wording.
- An opening "A tool where I can…" or "A tool for…": 10 of 49 first build prompts of July to December 2025 (evidence E25B-337).
- Token use or cost shown back to the user: 9 of the 17 model-calling tools (evidence RT-161).
- Typos left in the prompt as sent: at least 12 transcripts of January to June 2025 (evidence E25A-268).

Real lines:
- "Build a SQLite pretty-printer tool - I can paste SQL into a textarea and a textarea below updates with that SQL pretty-printed" (build prompt for sql-pretty-printer, 2025; evidence E25A-046)
- "A tool where I can enter up to four percentages and then click a checkbox next to any for "ignore this" and it displays recalculated percentages" (build prompt for percentage-recalculator, 2025; evidence E25B-076)
- "Build week-progress.html - a custom progress bar for a given week, which lets you set the end of the week as a day and time in your timezone (according to your browser) and then shows a prominent progress bar of the percentage through the current week you are" (build prompt for week-progress, 2026; evidence E26-460)
- "get rid of lines between queries" (follow-up for sql-pretty-printer, 2025; evidence E25A-048)
- "Uncaught Error: TypeError: control is null" (follow-up for sql-pretty-printer, the whole message, 2025; evidence E25A-048)
- "Return a haiku inspired by this image" (run-time prompt of haiku, 2024; evidence RT-029)

Whole real examples are in `jobs/build-a-single-page-tool-examples.md`. Read them before you write, when that file is present.

## Why and when

This is the least certain part: it is inferred from outcomes.

My reading is that the approach pays off because each tool is cheap enough to be worth making for a single chore, and small enough to be thrown away and made again. Simon Willison has said as much: "Pretty wild how we can build tiny custom tools like this in a similar time that it would take to search for and select a tool that already exists!" (tweet, 2024; evidence E24-330), and "A few hundred lines means the maintainability of the code doesn’t matter too much" (blog post "Useful patterns for building HTML tools", 2025; evidence W-007). The record holds these outcomes: 246 tools listed on his site's index in December 2026 (evidence S-002); his own statement that "some of them get tweaked once or twice a month, others are one-and-done abandoned." (Hacker News comment, 2025; evidence W-224); and the word "fix" in 85 commits across 65 of the tools (colophon, 2024 to 2026; evidence W-205).

He has said when he would not work this way. He calls the collection "an experiment in prompt-driven development with very low stakes." (README of the tools repository; evidence W-110), and said in 2026: "If you’re building software for other people, vibe coding is grossly irresponsible" (blog post, 2026; evidence W-068). My inference from these: a tool that many colleagues will rely on, or that touches money or private records, needs review by someone who can read the code, and this guide does not give that.

## Finished format

In this order:

1. One sentence: what the tool does.
2. The tool: one HTML file in a single code block, named `<task>.html`, with at most three sentences on how to save and open it. A few hundred lines at most.
3. The build prompt: the standing style lines, the first prompt and each follow-up, in order, each in its own block, exactly as sent, then one line naming the model that wrote the tool and, only when something was changed by hand, one line saying what.
4. Only when the tool uses a model: the run-time prompt in its own block, the same text that the page holds.
5. A few lines: what was run and what was not, the message check (listed, untrue, not tried), the choices made, what was held back.

Outside the code blocks, keep the text under about 250 words. Write no manual.

### Worked example

Input: "I run three bakery shops. Every Monday I export last week's customer comments from our feedback form: one comment per line, with the shop name in front. I want a summary for my message to the shop managers: the main themes, with real quotes. I don't have any API key; I use ChatGPT in the browser. I'm the only one who will use it. Example lines:
Mill Lane | Sourdough sold out by 10 again, third Saturday running
Station | Lovely staff, and the oat flat white is great
Harbour | Queue out the door at 8 and only one till open
Mill Lane | Please bring back the cardamom buns"

Output:

This page joins your week's comments to a prompt and copies both, ready to paste into ChatGPT.

**The tool.** Save the block below as `comment-summary-prompt.html` with a plain-text editor, then double-click the file to open it in your browser.

````html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Comment summary prompt</title>
<style>
* {
  box-sizing: border-box;
}
body {
  font-family: Helvetica, Arial, sans-serif;
  max-width: 700px;
  margin: 0 auto;
  padding: 1rem;
  line-height: 1.4;
}
label {
  display: block;
  font-weight: bold;
  margin: 1rem 0 0.25rem;
}
textarea {
  width: 100%;
  font-family: inherit;
  font-size: 16px;
  padding: 0.5rem;
}
button {
  font-size: 16px;
  padding: 0.6rem 1rem;
  margin: 1rem 1rem 0 0;
}
#fallback {
  display: none;
}
</style>
</head>
<body>
<h1>Comment summary prompt</h1>
<label for="comments">This week's comments, one per line</label>
<textarea id="comments" rows="10" placeholder="Mill Lane | Sourdough sold out by 10 again"></textarea>
<label for="prompt-box">Prompt</label>
<textarea id="prompt-box" rows="9"></textarea>
<button id="copy" type="button">Copy prompt and comments</button>
<a href="#" id="reset">Reset prompt</a>
<div id="fallback">
  <p>The copy did not work. Select all of the text below and copy it.</p>
  <textarea id="fallback-text" rows="12" readonly></textarea>
</div>
<script type="module">
const DEFAULT_PROMPT = `These are this week's customer comments for our three bakery shops, one per line, each starting with the shop name. Group them into themes, biggest first. For each theme give a one-line summary, the number of comments, and one or two comments copied word for word with their shop name. Put each quote under the theme it is about. Then list anything only one shop got. Say only what the comments say. Plain text, no tables.

Comments:`;

const comments = document.getElementById('comments');
const promptBox = document.getElementById('prompt-box');
const copyButton = document.getElementById('copy');
const fallback = document.getElementById('fallback');
const fallbackText = document.getElementById('fallback-text');
const buttonLabel = copyButton.textContent;
let timer;

promptBox.value = DEFAULT_PROMPT;

function flash(text) {
  copyButton.textContent = text;
  clearTimeout(timer);
  timer = setTimeout(() => {
    copyButton.textContent = buttonLabel;
  }, 1500);
}

function hideFallback() {
  fallback.style.display = 'none';
}

comments.addEventListener('input', hideFallback);
promptBox.addEventListener('input', hideFallback);

document.getElementById('reset').addEventListener('click', (event) => {
  event.preventDefault();
  promptBox.value = DEFAULT_PROMPT;
  hideFallback();
});

copyButton.addEventListener('click', async () => {
  if (!comments.value.trim()) {
    flash('Paste the comments first');
    return;
  }
  if (!promptBox.value.trim()) {
    flash('The prompt is empty');
    return;
  }
  const text = promptBox.value.trim() + '\n\n' + comments.value.trim() + '\n';
  try {
    await navigator.clipboard.writeText(text);
    hideFallback();
    flash('Copied');
  } catch (error) {
    clearTimeout(timer);
    copyButton.textContent = buttonLabel;
    fallbackText.value = text;
    fallback.style.display = 'block';
  }
});
</script>
</body>
</html>
````

**The build prompt.** These are the prompts that built the tool, in order. To rebuild it, paste the first prompt into a chat app; send a follow-up only if the page shows the fault it names. To change the tool, give the chat app the HTML file and your change in a line or two.

Standing lines, sent with every prompt. These are defaults I added, not your requirements; delete any you do not want:

```text
Plain HTML, CSS and JavaScript in one file, as few dependencies as possible. CSS starts with * { box-sizing: border-box; }. Inputs and textareas use font size 16px. Prefer Helvetica. Sentence case for headings. It must work on a phone.
```

First prompt:

```text
Build a tool where I paste in this week's customer comments, one per line, each starting with the shop name, like this:

Mill Lane | Sourdough sold out by 10 again, third Saturday running
Station | Lovely staff, and the oat flat white is great
Harbour | Queue out the door at 8 and only one till open
Mill Lane | Please bring back the cardamom buns

Below that is a box holding the prompt for the AI, filled in and editable, with a "Reset prompt" link. One button, "Copy prompt and comments", copies the prompt then the comments, and its label changes to "Copied" for 1.5s. The prompt should ask for themes, biggest first, each with a count and one or two comments quoted word for word with the shop name. No react, one HTML file I can download, called comment-summary-prompt.html.
```

Follow-up 1:

```text
With the comments box empty the button still says "Copied". It should copy nothing and say "Paste the comments first". Same if the prompt box is empty: "The prompt is empty".
```

Follow-up 2:

```text
On the four sample comments the prompt put "Queue out the door at 8 and only one till open" under a theme called "Stock", and it ended with three tips for the managers. Each quote should sit under the theme it is about, and I want no advice. Also list anything only one shop got.
```

Follow-up 3:

```text
When the copy fails nothing happens at all. Show the text in a box under the button with "The copy did not work. Select all of the text below and copy it." Hide that box again as soon as I edit anything.
```

Written by: Claude Opus 5.5.

**The prompt the tool gives to the AI.** It stands in the "Prompt" box, where you can edit it; "Reset prompt" brings this text back.

```text
These are this week's customer comments for our three bakery shops, one per line, each starting with the shop name. Group them into themes, biggest first. For each theme give a one-line summary, the number of comments, and one or two comments copied word for word with their shop name. Put each quote under the theme it is about. Then list anything only one shop got. Say only what the comments say. Plain text, no tables.

Comments:
```

**What I ran, and what I chose.**
- Ran: the page's joining logic and the prompt, both on your four sample lines. Not run: the page in a phone browser.
- Messages checked: 4 listed. 1 was untrue at first ("Copied" with an empty box; follow-up 1 fixed it). A failed copy showed nothing; follow-up 3 added a message. Not tried: a comment that runs over two lines.
- Choices: you have no API key, so the page copies the prompt for your own ChatGPT and calls no model. The prompt is shown and editable. The page keeps nothing between visits.
- Held back: a count of comments per shop, and a button that opens ChatGPT.
- ChatGPT can still misquote: check each quote against your export before you send the message.

## Based on

- 243 tools on tools.simonwillison.net and their colophon entries (682 commits), first committed March 2024 to November 2026; three further tools were set aside unread for testing
- Build transcripts and prompts quoted in commits: 94 transcripts for the 2024 tools, 61 for January to June 2025, 94 for July to December 2025, 40 first-build transcripts for 2026
- The code of the 21 tools that send user input to a model, read in December 2026
- Blog posts and guide pages: "Useful patterns for building HTML tools" (2025), "Here’s how I use LLMs to help me write code" (2025), "Prompts I use" and "Agentic manual testing" in Agentic Engineering Patterns (2026), "Built using my voice" (2026)
- Not read: coding-agent session links behind a sign-in (11 on 2024 tools, 1 on January to June 2025, 19 on July to December 2025, 66 on 2026 tools)
- Cases: C01, C02, C03, C04, C05, C06, C09
