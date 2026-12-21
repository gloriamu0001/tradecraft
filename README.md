<div align="center">

# tradecraft

**Name someone whose work you want to match: a practitioner, a colleague, your own team. tradecraft studies what they actually do and builds a short skill that does one real job their way, then checks it against plain Claude.**

It helps most where Claude knows the person least. Give it their public work, or a folder of their files.

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/gloriamu0001/tradecraft)](https://github.com/gloriamu0001/tradecraft/releases/latest)
![Built for Claude Code](https://img.shields.io/badge/built%20for-Claude%20Code-D97757)
[![Security scan](https://github.com/gloriamu0001/tradecraft/actions/workflows/scan.yml/badge.svg)](https://github.com/gloriamu0001/tradecraft/actions/workflows/scan.yml)

[Install](#install) · [Never used a terminal? Start here](docs/getting-started.md)

<img src="docs/social-preview.png" alt="tradecraft: build an AI skill that does one job the way a particular person does it" width="100%">

</div>

---

## Why tradecraft

Asking Claude to "write it the way X would" works when Claude already knows X well. For everyone else (a niche expert, a senior colleague, the way your team writes its reviews) it guesses, and it falls back to the generic template. tradecraft reads the person's real work and writes down only the concrete choices plain Claude would not make: what goes into the piece, what never does, and its shape.

- **Built from the work.** What someone does beats what they say about it. Every move in the skill traces to a piece of their work.
- **Only the difference.** Anything plain Claude already does is left out, so the skill stays short (under 1,500 words).
- **Easy answers.** A built skill hands over the finished piece with a few lines: no citations and no talk about sources. The evidence is in a file for anyone who asks.
- **Checked, not assumed.** Fresh agents check every move against its source and compare the skill with plain Claude and with Claude given only the name, on real pieces the builder never saw.

## How a build runs

Tell tradecraft whose work and which job, and point it at the work. It asks nothing more unless there is too little material to build from.

| Step | What happens |
| --- | --- |
| 1. Pick the job | If you named the job, it uses it. Otherwise it picks the job with the most real examples and tells you in a line |
| 2. What Claude already does | Before reading, it writes down what plain Claude, and Claude given only the name, would do. If Claude already knows the person well, it builds a shorter skill with only what is missing |
| 3. Read the work | It reads the real examples itself and sets three aside, unread, for the check |
| 4. Write the skill | One short `SKILL.md` of concrete moves and a fixed short reply, plus `sources.md` |
| 5. Check | One agent traces every move to its source and removes what it cannot confirm. Then the skill, Claude given only the name, and plain Claude each do the three set-aside jobs, and a blind judge compares them with the real pieces |
| 6. Hand over | It installs the skill and tells you the result in a few lines: **beats name only**, **no clear gain**, or **worse than name only** |

**What a build needs.** Claude Code, with helper agents allowed (and web access if the work is online). A build uses about 1.5 million tokens, including its check. Each build logs what it really used.

**Update a skill later.** Give tradecraft new pieces of the person's work. It reads only those, changes only the moves they affect, and rechecks the changed lines.

## What the tests showed (December 2026)

| Who | Skill vs name only vs plain Claude (closeness to the real work) | Build cost |
| --- | --- | --- |
| A made-up expert (incident reviews), so nothing could leak | 12 vs 5 vs 6 of 15, one judge; the skill was picked 3 of 3 times | about 1.3M tokens |
| A niche developer's tip posts | 13 vs 11 vs 6.5 of 15, two judges; the skill was picked 6 of 6 times | about 1.5M tokens |
| A very well-known developer's HTML tools | 36.5 vs 40 vs 39.5 of 60, two judges: no gain, because Claude already knows his work. The skill's messages were the easiest to read | about 1.3M tokens |

The skills were tested on a few tasks with model judges, so treat these as early results, not proof.

## Install

### Claude Code

```text
/plugin marketplace add gloriamu0001/tradecraft
/plugin install tradecraft@tradecraft
```

Then start a new session and say, for example: *"Build me a skill that writes our incident reviews the way Thora does. Her reviews are in ./reviews."* New to Claude Code? The [getting-started guide](docs/getting-started.md) walks through every step.

### Any agent: Codex, Cursor, GitHub Copilot, Gemini CLI and more

Needs [Node.js](https://nodejs.org).

```bash
npx skills add gloriamu0001/tradecraft --skill tradecraft
```

tradecraft relies on helper agents for its check, so a build may not run fully in other agents. A skill it builds runs anywhere skills run, including the Claude app.

## Limits

- **Early.** Tested on three people and a few tasks each.
- **Little gain for the famous.** For someone Claude already knows well, naming them does almost as well. tradecraft says so and builds a shorter skill.
- **Lawful material only.** It uses what you can lawfully open, or files you provide.
- **Not endorsed.** A skill about a real person is built from their work. They did not make, review or endorse it.

## Privacy and security

tradecraft collects no data and has no server. When the work is online it reads public pages, and every helper is told to send none of your personal data. Files you give it stay on your computer. See [privacy](docs/privacy.md) and [security](SECURITY.md).

## License

[CC BY-NC-SA 4.0](LICENSE). You may use, share and adapt tradecraft for non-commercial purposes, with credit, and you must share adaptations under the same license.

## Contributing

Reports of real builds help most: whose work, what it cost and what went wrong. See [CONTRIBUTING](CONTRIBUTING.md) and the [changelog](CHANGELOG.md).
