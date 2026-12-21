<div align="center">

# tradecraft

> *Everyone knows someone who does one job better than anyone else.*

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/gloriamu0001/tradecraft)](https://github.com/gloriamu0001/tradecraft/releases/latest)
![Built for Claude Code](https://img.shields.io/badge/built%20for-Claude%20Code-D97757)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-standard-green)](https://agentskills.io)

**Turn the way someone does their best work into a skill your AI can use.**

Point tradecraft at the work of someone you admire: a niche expert, a senior colleague, your own team.<br>
It studies what they actually do and builds a short skill that does that job their way, for you.

[See it work](#see-it-work) · [Install](#install) · [What it captures](#what-it-captures) · [How it works](#how-it-works) · [Never used a terminal? Start here](docs/getting-started.md)

<img src="docs/social-preview.png" alt="tradecraft: build an AI skill that does one job the way a particular person does it" width="100%">

</div>

---

Your best reviewer leaves feedback nobody else can match.<br>
A newsletter you love has a format you'd like to borrow.<br>
A senior engineer writes agent instructions that just work.

Ask an AI to "do it the way they would" and you get the generic version, because it doesn't know them. **tradecraft reads their real work and writes down the choices that make it theirs**: what goes in, what never does, and the shape of the finished piece. The result is a skill you install once and use every time you do that job.

## See it work

Lauren Tan (poteto) writes skills for coding agents. tradecraft read 57 of her public skills and 22 playbooks and built `way-of-lauren-tan`. Then we asked it, and plain Claude, for the same thing:

> *"Write me a skill that stops our coding agents making the same mistakes over and over in our repo."*

| | Plain Claude | With `way-of-lauren-tan` |
| --- | --- | --- |
| Length | 1,330 words | 590 words |
| When it runs | Loads itself on any matching task | Only when you call it: `/make-it-stick` |
| Who decides | Lists the repeat mistakes and asks you to pick | Works through the top ones itself, one PR each |
| Its reply | A long walk-through | Six lines: what it picked, what it cut, how to try it |

That is how Lauren writes her own skills: short, called by name, and deciding instead of asking. Two blind judges compared both answers with the skill she actually wrote, and the tradecraft version came closer.

## Install

**Claude Code**

```text
/plugin marketplace add gloriamu0001/tradecraft
/plugin install tradecraft@tradecraft
```

Then start a new session and say what you want, for example:

> *"Build me a skill that writes our incident reviews the way Thora does. Her reviews are in ./reviews."*<br>
> *"Build me a skill that writes product teardowns the way Taylor Arndt does."*

**Codex, Cursor, GitHub Copilot, Gemini CLI and other agents** (needs [Node.js](https://nodejs.org)):

```bash
npx skills add gloriamu0001/tradecraft --skill tradecraft
```

New to Claude Code? The [getting-started guide](docs/getting-started.md) walks through every step.

## What it captures

| | What goes in the skill |
| --- | --- |
| **The moves** | Five to twelve concrete choices about the finished piece: what goes in, what never does, its shape and order |
| **The judgement calls** | How they decide when the work could go either way |
| **The hand-over** | A fixed short reply: you get the finished piece and a few lines, never a lecture |
| **The evidence** | Every move traces to a piece of their work, kept in a sources file for anyone who asks |

**Only the difference.** Anything plain Claude would do anyway is left out, so the skill stays short (under 1,500 words) and every line earns its place.

## How it works

1. **Tell it whose work and which job.** It picks the job itself if you don't, and asks you nothing more unless the material is thin.
2. **It notes what Claude already does**, so it can keep only what's new.
3. **It reads the real work.** What someone does counts for more than what they say about it.
4. **It writes the skill**: the moves, the judgement calls, the short reply.
5. **Fresh agents check it** on pieces of their work the builder never saw, against plain Claude and against Claude given only the name.
6. **It installs the skill** and tells you how it did in a few lines.

A build takes about 1.5 million tokens, check included, and logs what it really used. Give it new work later and it updates the skill instead of starting over.

## Tested on real work

In blind tests, judges compared each skill's answers with what the person really wrote, on pieces the builder never saw:

- **Lauren Tan's agent skills:** closest to her real work, ahead of plain Claude and of Claude given her name.
- **Taylor Arndt's product teardowns:** closest to the real posts, ahead of both.
- **Adam Johnson's Django tip posts:** the judges picked the skill's answer 6 times out of 6.

It shines where Claude knows the person least: niche experts, colleagues and teams. For the most famous names, Claude already knows a lot, and tradecraft tells you so and builds a shorter skill.

## Good to know

- **Built for Claude Code** with helper agents allowed. The skills it builds run anywhere skills run, including the Claude app.
- **Their work, your piece.** A skill does the job the person's way and hands the work to you. It never speaks as them.
- **Use what you may.** Public work, or files you have the right to use. People whose work a skill is built from did not make or endorse it.
- **Private by design.** No server, no data collected. Files you give it stay on your computer. See [privacy](docs/privacy.md) and [security](SECURITY.md).

## License

[CC BY-NC-SA 4.0](LICENSE): use, share and adapt tradecraft for non-commercial purposes, with credit, and share adaptations under the same license.

## Contributing

Built something with tradecraft? Tell us whose work, what job, and how it went. See [CONTRIBUTING](CONTRIBUTING.md) and the [changelog](CHANGELOG.md).
