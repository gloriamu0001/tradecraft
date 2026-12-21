# Getting started

This guide is for people who use Claude but have never installed anything from GitHub. It sets up tradecraft and runs your first build.

## Part 1: build your first expert skill

### What you need

- A Claude plan that includes Claude Code and the Opus and Sonnet models.
- Room in your plan's usage. A build uses about 1.5 million tokens, including its check.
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

Say whose work, which job, and where the work is, in your own words:

> *"Build me a skill that writes our incident reviews the way Thora does. Her reviews are in ./reviews."*

> *"Build me a skill for writing Django tip posts the way Adam Johnson does on adamj.eu."*

If you don't name a job, tradecraft picks the one with the most real examples and tells you. It asks you nothing more, unless there is too little material: then it asks once for more.

### Step 3: let it run

- **Allow what it asks for.** Claude Code asks permission before tradecraft reads the web, starts helper agents or writes files. Choose the option that allows it for this session, so the build doesn't stop at each step.
- **It takes a while.** A build reads the work, writes the skill, then checks it with fresh agents.

### Step 4: read the hand-over

At the end, tradecraft tells you in a few lines what the skill does, what the build cost, and how it did on three real pieces it never saw:

| Result | What it means |
| --- | --- |
| Beats name only | The skill came closer to the real work than Claude told only the person's name, and than plain Claude |
| No clear gain | Claude given the name did about as well. The skill may still give shorter, cleaner answers |
| Worse than name only | Don't rely on the skill |

tradecraft installs the skill in your Claude Code skills folder (`~/.claude/skills/`), unless you asked for another place. Start a new session to use it.

## Something not working?

| What you see | What to do |
| --- | --- |
| `/plugin` is not recognized | Update Claude Code, then try again |
| tradecraft doesn't start | Start a new session after installing, and name it: *"Use tradecraft to build a skill for…"* |
| The build stops at a usage limit | Wait for your usage to reset, then say *"Continue the build"* in the same folder |
| A built skill gave a bad answer | [Tell us](https://github.com/gloriamu0001/tradecraft/issues/new/choose), with private details removed |
