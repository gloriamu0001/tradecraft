# Getting started

This guide is for people who use Claude but have never installed anything from GitHub. Part 1 sets up tradecraft and runs your first build. Part 2 tries the showcase skill in the Claude app, with no terminal.

## Part 1: build your first expert skill

### What you need

- A Claude plan that includes Claude Code and the Opus, Sonnet and Fable models.
- Room in your plan's usage. A full build uses about 100 to 150 million tokens, counting tradecraft's own conversation and its helper agents. That is an estimate from the example builds, not a measurement. tradecraft warns you about this on its first screen, before you commit.
- To use fewer tokens, start Claude Code on a cheaper model, and tell tradecraft at the start which models to use for its helpers. It keeps its test agents on the stronger models, so the test results stay trustworthy.
- Claude Code. If you don't have it, follow Anthropic's [Claude Code quickstart](https://code.claude.com/docs/en/quickstart). It installs a program you open in the Terminal app.

### Step 1: install tradecraft

1. Open the Terminal app. On a Mac, press Command and Space, type `Terminal`, and press Return.
2. Make a folder for your builds and open Claude Code in it. Type these lines, pressing Return after each:

   ```text
   mkdir my-expert-skills
   cd my-expert-skills
   claude
   ```

3. In Claude Code, type these two lines, pressing Return after each:

   ```text
   /plugin marketplace add gloriamu0001/tradecraft
   /plugin install tradecraft@tradecraft
   ```

4. Type `/exit`, then `claude` again, so the new skills load.

### Step 2: start a build

Say who and what, in your own words:

> *"Build me a skill for how Paul Graham judges a startup idea."*

You don't have to name a job. *"I want to work like [person]"* is enough. tradecraft scans the person's public work and shows one screen:

- the jobs it found, each with the number of real examples it found so far,
- a warning on any job with too few examples for a step-by-step guide,
- the job it recommends, and the cost.

Answer its questions, at most three. Then it works on its own.

### Step 3: let it run

- **Allow what it asks for.** Claude Code asks permission before tradecraft searches the web, starts helper agents or writes files. Choose the option that allows it for this session, so the build doesn't stop at each step.
- **It may ask once more.** If a key source can't be opened, such as a page behind a sign-in, tradecraft asks you to paste it, allow a tool, or go on without it.
- **If it stops** (you close the window, or your plan's usage runs out), open Claude Code in the same folder and say *"Continue the build."* tradecraft picks up from the last finished step.

### Step 4: read the hand-over

At the end, tradecraft tells you what the skill does, how it scored on the three tests, its caveats, and what the build cost. Each job gets one of three labels:

| Label | What it means |
| --- | --- |
| Tested | It passed all three tests |
| Usable, with named caveats | It is closer to the expert's work than plain Claude, but the tests found faults. The hand-over names each one |
| Not proven | The tests could not show it helps. The hand-over says why |

tradecraft installs the skill in your Claude Code skills folder (`~/.claude/skills/`), unless you asked for another place. Start a new session to use it.

## Part 2: try the showcase skill in the Claude app

No terminal needed. This installs `way-of-simon-willison`, a skill tradecraft built.

1. Open **Settings → Capabilities** and turn on **Create and edit files**.
2. Download [way-of-simon-willison.zip](https://github.com/gloriamu0001/tradecraft/releases/latest/download/way-of-simon-willison.zip). Don't unzip it.
3. Open **Plugins** in the left sidebar (in some versions it is called **Customize**). Click **Add**, then **Upload plugin**, and drop in the zip.
4. Start a new chat and describe a task you repeat: *"Build me a small tool where I paste meeting notes and get the action items, one per line."*

Claude hands you one HTML file you can open in your browser, and the prompt that built it. Say *"with me"* to make the key choices yourself, or ask *"why?"* to see what Simon Willison's work shows behind a choice.

## Something not working?

| What you see | What to do |
| --- | --- |
| `/plugin` is not recognized | Update Claude Code, then try again |
| tradecraft doesn't start | Start a new session after installing, and name it: *"Use tradecraft to build a skill for…"* |
| The build stops at a usage limit | Wait for your usage to reset, then say *"Continue the build"* in the same folder |
| The zip upload fails in the Claude app | Upload the zip itself, not an unzipped folder, and check that **Create and edit files** is on |
| You can't find **Upload plugin** | Your plan or workspace may not allow it. On Team or Enterprise plans, ask your workspace Owner |
| A built skill gave a bad answer | [Tell us](https://github.com/gloriamu0001/tradecraft/issues/new/choose), with private details removed |
