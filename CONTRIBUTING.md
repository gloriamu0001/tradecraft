# Contributing to tradecraft

Thank you for helping. The most useful contributions are reports of real builds.

## Report a build

Built a skill with tradecraft? [Open a "A build went wrong" issue](https://github.com/gloriamu0001/tradecraft/issues/new?template=build-problem.yml) if something failed, or share the result in [Discussions](https://github.com/gloriamu0001/tradecraft/discussions) if it worked. Include the expert and the job, the app and model, the label each job got, and what the build cost in time and tokens. Remove anything private.

## Report a bad answer from a built skill

A `way-of-<expert>` skill invented something about the expert, missed the point, or handed back a piece you could not use? [Open a "bad answer" issue](https://github.com/gloriamu0001/tradecraft/issues/new?template=bad-answer.yml) with your request, the reply and what a good reply would have done.

## Suggest a change to tradecraft

1. Open an issue first, so we can agree on the problem before anyone writes text.
2. Follow the house style: one instruction per sentence, active voice, plain words, US spelling, no "you are an expert" personas, no invented numbers.
3. Keep the forms that `scripts/check.py` reads. Run `python3 skills/tradecraft/scripts/check.py <a built skill folder>` before and after your change.
4. Keep the frontmatter `name`, `license` and `metadata.source` lines as they are.
5. Show evidence: a build, or a part of one, run with the current text and with your change.

## Releases and versions

The version lives in `.claude-plugin/plugin.json`. Installed copies update only when it changes.

- Every push to `main` that changes a file in `skills/` releases a new version automatically: the patch number goes up (0.1.0 to 0.1.1), the release gets fresh zips, and `CHANGELOG.md` gets an entry.
- Before you push, write what changed under `## [Unreleased]` in `CHANGELOG.md`. Those lines become the release notes.
- For a bigger change, set the new version in `plugin.json` yourself in the same push. The workflow releases that version as set.
- After you push, wait for the Release run on the Actions tab to finish, then run `git pull`.

## License of contributions

By contributing, you agree that your contribution is licensed under [CC BY-NC-SA 4.0](LICENSE), like the rest of tradecraft.

## Conduct

Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).
