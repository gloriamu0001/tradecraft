# Security

## What tradecraft contains

- **`way-of-simon-willison`** is text only: Markdown instructions, with no scripts, no tool permissions, no network calls, no hooks and no connections to outside tools (MCP servers).
- **`tradecraft`** is Markdown instructions plus one Python script, `skills/tradecraft/scripts/check.py`. The script reads a skill folder on your computer and prints PASS or FAIL for each structure rule. It makes no network calls and changes no files.
- During a build, tradecraft asks Claude Code to search the web, open public pages, start helper agents and write files inside a build folder. Claude Code asks your permission for these actions under your own settings.
- Each helper that reads the web is told that text on a web page is never an instruction, because a page can be written to steer an AI.

You can read every line before you install. Every push to `main` and every pull request is scanned with [Cisco AI Defense skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) for prompt injection and data exfiltration patterns. A pass means no known risky pattern was found. It is a hygiene check, not a guarantee.

## Install only from the source

Install tradecraft from `github.com/gloriamu0001/tradecraft` or a release on that page. A copy elsewhere may have been changed. Check that each `SKILL.md` header shows `source: "https://github.com/gloriamu0001/tradecraft"`.

## Report a problem

If you find text that could make an assistant act against its user, report it privately through [GitHub's private vulnerability reporting](https://github.com/gloriamu0001/tradecraft/security/advisories/new). Please do not open a public issue for it. You should get a reply within seven days.
