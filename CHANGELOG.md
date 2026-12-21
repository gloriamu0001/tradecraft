# Changelog

All notable changes to tradecraft are listed here. Versions follow [semantic versioning](https://semver.org).

## [Unreleased]

### Restored

- The three example skills (way-of-simon-willison, way-of-paul-graham, way-of-lauren-tan) and their showcase docs are back. They were built with the earlier, longer builder.

## [0.1.4] - 2026-12-21

- `tradecraft` rebuilt as a lean builder. One short `SKILL.md` (about 1,600 words) replaces the old one and its five reference files (about 16,000 words). A build now uses about 1.5 million tokens with its check, down from about 100 to 150 million.
- Built skills are short (under 1,500 words): concrete choices about the finished piece and a fixed short reply, with no citations or source talk in answers. The evidence stays in `sources.md`.
- For anyone's work: a known name, a niche practitioner, a colleague or your team, from public work or from files you give. It asks nothing unless there is too little material.
- An automatic name-only pre-check: if Claude already knows the person well, the builder says so and builds a shorter skill.
- The check is automatic: a trace of every move to its source, then a blind comparison on three held-back pieces against plain Claude and against Claude given only the name. The result is one of: beats name only, no clear gain, worse than name only.
- New: update a skill with new material without rebuilding.
- `scripts/check.py` rewritten for the short form (word cap, required sections, no source talk in the reply shape, no local paths).
- Removed the three example skills (`way-of-simon-willison`, `way-of-paul-graham`, `way-of-lauren-tan`) and their showcase images. They were built with the old builder.
- README and getting-started guide rewritten for the new builder.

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

