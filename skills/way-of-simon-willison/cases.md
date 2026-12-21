# Cases: Simon Willison

## C01 · 2024 · A refusal overridden: the haiku tool drops its proxy
- Kind: reversal
- Situation: His haiku tool, which turns a camera photo into a poem, sent its requests to the model through a proxy server of his own. In August 2024 he wanted the page to call the model's API directly, with the user's own key. The options: keep the proxy, or call from the browser.
- What they did: Pasted the tool's code into Claude and asked it to call the API directly with a new request header. Claude refused. He answered with a reason, and got the change.
- Their own words: "No, I have a new recommendation from Anthropic that says it's OK to do this for my private internal tools"
- What followed: The tool has called the API directly since 22 August 2024, with the key kept in the browser. The key choice on calling a model, in the job guide, holds what his later tools do.
- Use it for: whether a small tool needs a server to hold an API key; what to do when a model refuses a reasonable request.
- Source: build transcript for haiku, 2024, https://gist.github.com/simonw/6ff7bc0d47575a53463abc3482608f74 ; blog post, 2024, https://simonwillison.net/2024/Aug/23/anthropic-dangerous-direct-browser-access/ (evidence E24-016, E24-315, RT-032, RT-034, W-168)

## C02 · 2024 · A clock-change tool cut down to one state
- Kind: reversal
- Situation: He asked Claude for a page that detects the visitor's time zone and says when the clocks next change. After his bug report, "It's not showing the clock change tonight any more", the options were another patch or a narrower tool.
- What they did: Asked for the narrow tool in his next build message.
- Their own words: "Build a much simpler version of this which is hard coded to California and only works in California and makes that clear with the page title"
- What followed: The tool was first committed on 2 November 2024 as california-clock-change. Its clock-change logic failed again later (C03).
- Use it for: when to narrow a tool instead of fixing the general version.
- Source: build transcript for california-clock-change, 2024, https://gist.github.com/simonw/9510723176f5b44ac1ebc495c95a4bc7 (evidence E24-210 to E24-213, E24-314)

## C03 · 2025 to 2026 · The clock-change bug that came back
- Kind: failure
- Situation: The california-clock-change tool showed wrong daylight-saving information.
- What they did: Had a model fix it on 10 March 2025, with the prompt "Check the DST display logic". The bug came back. On 8 March 2026 he had a coding agent fix it again, and this time asked for tests inside the page.
- Their own words: "Add automated tests to the file- they should be displayable in a closed details/summary"
- What followed: The tool now carries its tests in the file. The record does not show whether the bug has returned since.
- Use it for: why a fix that was never run against the failing case does not count; where to keep tests for a one-file tool.
- Source: colophon commits for california-clock-change, 10 March 2025 and 8 March 2026, https://tools.simonwillison.net/colophon (evidence E24-215, E24-216, W-219)

## C04 · 2025 · A sort feature removed by hand
- Kind: reversal
- Situation: While building json-string-extractor in a Claude chat on 5 October 2025, he asked in a follow-up for the found strings to be sorted by length.
- What they did: Removed the sorting himself, without a model, and said so in the commit message. The message is quoted in the job guide, step 6.
- What followed: The tool was committed without the feature.
- Use it for: whether to keep an option that works but that the task does not need.
- Source: build transcript for json-string-extractor, 2025, https://claude.ai/share/234625d7-31e2-45b4-b3c8-f29ed50cdea1 ; commit message (evidence E25B-129, E25B-130, E25B-131)

## C05 · 2025 · A run-time prompt tuned by two complaints
- Kind: success
- Situation: On 29 November 2025 he built omit-needless-words, a page that sends pasted text to a model and marks the words that could go. The model had written the page's prompt, and its first version marked little.
- What they did: Asked for a bolder prompt in plain words. When the result marked too much, he pasted one over-marked sentence back. He did not edit the prompt's text himself.
- Their own words: "Modify the prompt to be more aggressive, this tool shouldn't only remove single words, it should look for slightly bigger opportunities to shorten text too - like three or four pointless words at once!"
- What followed: The prompt in the first commit lists "using" and "producing", the two words from his second complaint, among the words it must not mark. The next day the prompt became editable on the page.
- Use it for: how to improve a prompt that a tool sends; who writes that prompt.
- Source: coding-agent session for omit-needless-words, 2025, https://gistpreview.github.io/?7cef84e58eee12bc4600f6d07a6b2388 (evidence RT-043 to RT-046, E25B-223, RT-038)

## C06 · 2025 to 2026 · An example in a prompt leaks into published descriptions
- Kind: failure
- Situation: A script of his sends each tool's page to a model with a short fixed prompt and publishes the answer as the tool's description. In December 2025 he added example openings to that prompt.
- What they did: Wrote into the prompt: Instead of starting with something like "This Bugzilla Bug Viewer is a web application for..." start with "View Mozilla Bugzilla bug reports..." or similar.
- What followed: The descriptions of llm-cliche-highlighter, sqlite-query-explainer and link-temp came to begin with "View Mozilla Bugzilla bug reports", which is wrong for all three. The leaked text was still on the colophon page in December 2026. The prompt version of 14 October 2026 uses a made-up name, "AppX", in its example.
- Use it for: how to put an example into a prompt that runs many times.
- Source: write_docs.py in https://github.com/simonw/tools , versions of 12 December 2025 and 14 October 2026; colophon page (evidence W-142, W-144, W-145)

## C07 · 2026 · Hallucinated annotations published, then labelled
- Kind: failure
- Situation: In March 2026 he had Claude build a page that walks through the binary of Turbo Pascal 3.02A with annotations.
- What they did: Before publishing on 20 March 2026 he ran a second model over the material to look for obvious hallucinations; it found none. A Hacker News reader then showed that instructions described on the page are not in the binary.
- Their own words: "Turns out it's hallucinated slop"
- What followed: On 24 March 2026 he added a warning at the top of the tool and kept the page up. The warning is quoted under the move "Label model-written text that nobody has checked".
- Use it for: whether a second model's review can stand in for a person who knows the subject.
- Source: blog post, 2026, https://simonwillison.net/2026/Mar/20/turbo-pascal/ ; build transcript, https://claude.ai/share/260d2eed-8d4a-4b9f-8a75-727c3ec4274e (evidence W-225, W-226, W-227, W-228, E26-150 to E26-155)

## C08 · 2026 · A sanitizer that broke the pictures
- Kind: failure
- Situation: On 28 May 2026, the day he created markdown-svg-renderer, he judged it open to script injection and asked the coding agent for options.
- What they did: Took the fix that cleans the content with a sanitizer library. The sanitizer then stripped parts of the pictures the tool was made to show, and he said so on Hacker News on 14 August 2026.
- Their own words: "IMPORTANT UPDATE: This was my fault ... My vibe-coded tool for rendering those SVGs in a document was stripping some attributes."
- What followed: By 2 September 2026 the tool rendered each picture in a sandboxed frame with a content security policy, with a regression test in the repository.
- Use it for: cleaning untrusted content against shutting it in a frame; what a security fix can break.
- Source: colophon commits for markdown-svg-renderer, 28 May to 2 September 2026; Hacker News comment, 14 August 2026, https://news.ycombinator.com/item?id=49304101 (evidence W-179, W-229, W-230, W-231)

## C09 · 2025 · A tool rewritten from scratch in a newer model
- Kind: success
- Situation: rtf-to-html was built in April 2025 in ChatGPT through a run of bug reports, among them "still the same bug". In October 2025 he came back to it.
- What they did: Started again in Claude with the same two-step plan: first a page that shows what the clipboard holds, then the converter. He sent 14 follow-ups with pasted input, wrong output and screenshots.
- Their own words: "Tried a from scratch rewrite with Claude Sonnet 4.5 / Much better."
- What followed: The rewritten file replaced the old one.
- Use it for: when to stop patching and rebuild; whether a newer model is worth a fresh start.
- Source: build transcripts for rtf-to-html, 2025, https://chatgpt.com/share/680801ad-0804-8006-83fc-c2b209841a9c and https://claude.ai/share/5c12dd0e-713d-4f32-a6c1-d05dee353e4d ; commit message (evidence E25A-170 to E25A-173, E25A-244)

## C10 · 2025 · The accessibility he did not ask for
- Kind: regret
- Situation: In July 2025 he built a schedule page for a conference from his phone. One agent scraped the schedule; a chat app built the page from "Build an artifact with no react that turns the schedule into a nice mobile friendly webpage".
- What they did: Published it. Accessibility, search and a fix for 130MB of image downloads, which a Hacker News commenter had pointed out, came afterwards as separate agent changes.
- Their own words: "Next time I'll remember to specify accessibility as a requirement in the initial prompt."
- What followed: The record for the rest of that year does not show the lesson applied: accessibility is named in none of the 49 first build prompts known for July to December 2025.
- Use it for: what to put in the first prompt because it is costly to add later; the gap between a stated lesson and later practice.
- Source: blog post, 2025, https://simonwillison.net/2025/Jul/17/vibe-scraping/ ; colophon entry for open-sauce-2025 (evidence E25B-049 to E25B-054, E25B-350)

## C11 · 2026 · A GIF tool prompted from a phone
- Kind: success
- Situation: He wanted a page that shrinks animated GIFs with an existing command-line program. He typed the prompt on his phone into a coding agent that works in his tools repository.
- What they did: Opened the prompt with the file name, said what the page does, and told the agent which tool to test with and which GIF to test on. He left the choice of settings to the model.
- Their own words: "I didn't bother defining the collection of settings I wanted - in my experience Claude has good enough taste"
- What followed: The tool was first committed on 1 March 2026. Follow-ups asked for the build script, the compiled bundle and a credit to the wrapped program. Of one thing the agent added on its own he wrote: "I didn't ask for the GIF URL input and I'm not keen on it".
- Use it for: how much to specify to a coding agent; what to do with features nobody asked for.
- Source: chapter "GIF optimization tool" in Agentic Engineering Patterns, 2026, https://simonwillison.net/guides/agentic-engineering-patterns/ ; colophon entry for gif-optimizer (evidence W-073 to W-080, E26-120 to E26-123)
