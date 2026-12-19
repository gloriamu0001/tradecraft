# way-of-paul-graham

Paul Graham is an essayist at paulgraham.com and a co-founder of Y Combinator, the startup investor; this skill judges your startup and advises you on it his way.

## What this skill does

You show it your startup: the idea, the product or page, or an application, and what you are about to decide. It gives you back a few plain sentences: where the startup stands or what is wrong, what that rests on, and the one thing to do next, with a size, a model to aim at or a date. It also advises on anything else about judging early-stage startups and advising their founders. It works in your name, makes its picks in its own voice, gives what Paul Graham's work shows as the evidence for them when you ask why, and speaks about him in the third person.

## How to use it

Ask in your own words. The skill reads from your request which of three ways you want:

- Do it for me: "Here's our landing page and our numbers so far. Is this a real business, and what should we do next?"
- Work on it with me: "Let's go through my accelerator application together and work out what's wrong with it." The skill stops at each of the job's five key decisions (judge the startup as a starting point or by its trajectory; whether the idea only sounds bad or is really blocked; ask you a missing fact or judge on what is there; a verdict on the whole venture or one fault and its fix; how to speak about how big it can get), shows two or three options with its pick, and you decide.
- Advise me: "Should I drop out of school to start my startup?"

## One worked example

Two sisters who run a lunch-delivery subscription in Leeds asked whether it is a real business and whether to spend £11,500 of their £14,000 on an ordering app, and to open in two more cities. They have 38 subscribers, 31 of them in two office buildings where nearly everyone renews, and 2 left of the 9 who came through Instagram ads.

The skill answered in one short paragraph: yes, but the business they have is two buildings, not Leeds; neither an app nor a new city gives them more of what works; don't spend the money replacing WhatsApp messages their customers already send; just get a third building, by asking their regulars who they know next door, and have ten subscribers there by the end of next month.

Its listed decisions: a verdict on the whole business, because they asked whether it is one; judged by what their subscribers did, as a business seven months old. It held back pricing, the Instagram ads and what investors look for.

## How it was tested

Fresh AI agents that had not seen the build tested the skill three ways. Label: **not proven**, because it did not pass the second test.

- **Is it true?** Pass. Every statement in the skill's files was traced to the research; 16 that went too far were corrected or removed. In the skill's answers, about 1 sentence in 43 about Paul Graham went beyond the files in a way a reader would act on (1 of 44 and 1 of 43, by two checkers).
- **Is it close to his real work?** No. Two of his real Hacker News replies were turned into tasks. Both judges put the plain assistant's answers closer to what he actually wrote (7 against 4, and 7 against 3, out of 24). In one, he complained that a founder's site was painful to read, and the skill waved the look aside; in the other he simply wrote as a happy user. This was measured before the fix below. After the fix it was run again on three more of his replies, kept unread: the plain assistant was still a little closer (11 against 8, and 11 against 9, out of 32). He wrote a few blunt lines; both answers ran long.
- **Is the piece usable?** Pass, after one fix round. At first the skill once added a detail about users that the founder never gave, and once described a funding cap the wrong way round. After the fix, a judge would use the skill's reply in all three tasks after a small edit, while the plain assistant's replies held four made-up facts.

Caveats from the last test run, none serious:
- When you ask for several things at once, the reply covers them all and runs longer than the skill's usual few sentences. Check that the one main action is still clear.
- It can leave out a figure you gave (a patient count, a monthly revenue number) even when it uses it in its sums. Check that the numbers you care about are in the reply.
- A plan with dates can rest on one meeting or one person over a holiday. Ask for a fallback if you need one.
- After the reply it sometimes quotes Paul Graham's work in its notes without being asked. You can ignore or delete those notes.

## Limits

- What Paul Graham has done since 2014 is known here only from what he says, chiefly two essays of 2026. The replies studied are mostly from 2007 to 2013.
- Nobody knows how the startups he answered on Hacker News turned out, so the record shows how he judged, not whether he judged right. His own cases include misses both ways: Dropbox and Airbnb doubted, FlightCar and Homejoy backed and later closed.
- His public verdicts lean towards companies Y Combinator funded, so they are not a neutral sample.
- The skill judges very young companies. It does not write investment memos, due diligence, market research or valuations, or edit pitch decks or legal terms line by line.
- Some sources could not be read: paywalled newspaper pieces and two paid books. They bear on criticism of him, not on the method.

## Install

Copy the folder `way-of-paul-graham` into your skills folder without its `research` folder (on Claude Code: `~/.claude/skills/`). For a chat app that accepts skills, zip the same files and upload the zip. The `research` folder holds the build notes and full copies of sources. The skill never reads it, so it stays in the build folder, for the record. The skill needs nothing outside its folder.

Before you pass this skill on to anyone else, also leave out each file in `jobs/` whose name ends in `-examples.md`. Those files hold whole pieces of Paul Graham's work, kept for your own use.

## Add another job

Run tradecraft again and ask for another job by Paul Graham. It reads the notes in the build folder's `research/`, so keep that folder. It reuses what this skill already holds about Paul Graham, and adds one job guide in `jobs/`.
