# Changelog

All notable changes to tradecraft are listed here. Versions follow [semantic versioning](https://semver.org).

## [Unreleased]

- `tradecraft`: at the end of step 5, an agent that did not build the skill answers the self-check (`eval.md`), each answer with the file and line that show it, instead of the builder grading its own work. A question the build folder cannot answer counts as a no.
- CI: a structure check runs `skills/tradecraft/scripts/check.py` on every example skill on each push and pull request. It currently reports `way-of-simon-willison`, whose two fixed sections predate the template, without failing the run.

## [0.1.3] - 2026-12-19

- `way-of-lauren-tan`: a third example skill built by tradecraft. It writes a skill for a coding agent (a short SKILL.md, with a script where a rule can become a check that fails) the way Lauren Tan (poteto) writes the skills in their pstack plugin, and advises on working with coding agents. Label: tested. Its examples file keeps pstack's MIT license text.
- README and landing page: a section on the third showcase, with its cover, five slides on how Lauren Tan works, the slides as a PDF, and the same three requests answered by the skill, by Lauren Tan's own pstack skills and by Claude with no skill. The third request ran in a real repository, python-humanize.
- Build cost: README and the getting-started guide now give about 100 to 150 million tokens for a full build, counting tradecraft's own conversation and its helpers. The earlier wording rested on figures that counted only each helper agent's last call.
- Plugin and marketplace descriptions name all three example skills.

## [0.1.2] - 2026-12-19

- `way-of-paul-graham`: a second example skill built by tradecraft. It judges a young startup (an idea, a product or an application) and advises its founders in a short reply with one next action. Label: not proven (true to the evidence: pass; close to his real work: further, and after the fix round no difference shown on three more of his replies; usable piece: pass after one fix round). Its file of whole examples of his work is left out of the public copy.
- README and landing page: a section on the second showcase, with its cover, five slides on how Paul Graham judges a startup, and the slides as a PDF.
- README: the "Try both tools" link now opens the landing page section "The same request, three ways".

## [0.1.1] - 2026-12-05

- `way-of-simon-willison`: a cover image at the top of its README.
- README: the showcase opens with the cover image and adds "How Simon Willison works", five slides with a PDF download.
- No change to how the skills work.

## [0.1.0] - 2026-12-04

First public release.

- `tradecraft`: builds a `way-of-<expert>` skill from a named person's public work in five steps (align, research, extract, package, test and hand over), with three tests by fresh agents and an honest label for each job.
- `way-of-simon-willison`: an example skill built by tradecraft. It builds a small one-page web tool for a repeated task by prompting an AI model, and hands over the tool and its build prompt. Label: tested. It gives evidence about Simon Willison only when you ask why.
- Install as a Claude Code plugin marketplace, as a zip for the Claude app (the showcase skill), or with `npx skills`.
- Licensed CC BY-NC-SA 4.0.

