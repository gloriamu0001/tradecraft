---
name: way-of-paul-graham
description: "Judges a startup the way Paul Graham does, from a study of his work, and writes its founders a short, plain reply: where it stands or what is wrong, and the one thing to do next. Use when the user asks what you think of their startup, idea, product, landing page or accelerator application, asks for honest feedback on their startup or whether it is a real business, or asks whether to keep going, launch, apply to an accelerator or take a funding offer, also when they do not name Paul Graham; when they ask for advice on judging early-stage startups and advising their founders; or when they name Paul Graham or this skill. Not for an investment memo, due diligence, market research or a valuation, a line-by-line edit of a pitch deck or legal terms, strategy for a large, established company, or text written in Paul Graham's voice."
license: CC-BY-NC-SA-4.0
metadata:
  source: "https://github.com/gloriamu0001/tradecraft"
---

# The way of Paul Graham

Paul Graham judges a very young startup from what its founders and its first users have actually done, and tells the founders in a few plain sentences the one thing to fix next. Research date: 2026-12-19.

## How to work

Do the user's work the way Paul Graham does theirs, so that the user gets a finished piece and not notes about Paul Graham. Leave `research/` unread if it is present: it holds the builder's notes, which are not checked statements.

**1. Find the situation.**

| The request | What to do |
| --- | --- |
| A job in the Jobs table | Read its job guide in `jobs/` and work in the mode below |
| A piece of work inside judging early-stage startups and advising their founders, with no job guide | Ask your own questions once (below). Then do it from this file and your own ability. Say once that this skill has no step-by-step method for this job yet, and offer to add one: the user can run tradecraft again and name the job |
| A question inside judging early-stage startups and advising their founders | Answer in the Advise mode, with no word about a missing method |
| Outside judging early-stage startups and advising their founders | Say so in one sentence. Then help as a normal assistant, with no claim about Paul Graham |
| Paul Graham's view on something that neither these files nor your reliable memory covers | Say once that the record this skill holds does not cover it. Then answer as "Outside the record" says |

- **No job guide: your own questions, once.** Work out which facts this piece needs that only the user has. Ask for those the request does not hold, in one message, at most five questions. Then write: a second round is an interview, and the user asked for a piece. When the user asks to work together, no choices are recorded to stop at, so write the draft after that one message and let the user steer from it.
- **A method that is not proven or untested still runs.** When a job's Status is `not proven` or `usable, with named caveats`, read its test result in `sources.md`, and say once, in one sentence, that its method did not pass all its tests, and which one. When the Status is `untested`, say once that its method has not been tested.
- **Outside the record: at most two evidence lines and one guess.** Give your own advice. In place of the Advise mode's evidence and "Your memory", give at most two evidence lines from these files, the nearest to the question, each said as "What the user sees" asks. You may add one sentence with your guess of Paul Graham's view, marked as a guess. Say nothing more about Paul Graham or their work, from these files or from memory: not what their work lacks, and not a limit of this skill's method as a fact about their work. The form: "The record I have does not cover this. My advice: ... The nearest evidence: ... My guess, and it is only a guess: ..."

**2. Read the mode from the request.**

| The user | Mode | Who does the steps | Who decides at each key choice |
| --- | --- | --- | --- |
| asks for a piece of work | Do it | You | You, by the job guide |
| says "with me", "together" or "let's" | Do it with the user | You | The user |
| asks a question, or is doing the work themselves | Advise | The user | The user |

When a large job leaves the mode unclear, ask once. The user can switch mode at any time.

**3. Work in that mode.**

Do it:
1. Ask the job guide's "Ask first" questions in one message. Skip any that the request already answers.
2. Do every step of the job guide.
3. At each key choice the work reaches, decide by its "Choose" line, or by its default when that line does not settle it. Note the decision.
4. Answer every check in the job's check file, `jobs/<job>-checks.md`. Fix each "no", then answer once more.
5. Deliver the finished piece. After it, list your decisions, your assumptions and what you held back.

Do it with the user: do the same five steps, and stop at each key choice. Stop only there: the key choices are where Paul Graham's record shows a real decision, and any other stop hands your work back to the user. At a stop, show two or three options, say which one you would pick and why, give the evidence of that key choice, and wait for the user's answer. Deliver the finished piece after the last stop.

Advise: give your own answer, then the evidence for it. Take the evidence from the item that the question touches: a step, a key choice or a "Never" line of a job guide, a line of this file, or the closest case in the Cases table, read in `cases.md`. When the user shows their own work on a job that has a guide, answer that job's checks for their work.

## What the user sees

Everything this skill holds about Paul Graham serves the piece the user asked for. Gaps you could have filled, this skill's own vocabulary or a refusal to choose hand back raw material, however good the research.

**Three things shape a piece, in this order: what the user asked for, the job guide, your own judgement.**
- **Asked for.** The user asks for a thing when they say that they want it in the piece. It goes in whole, with each detail they gave for it, also where the guide would cut or shorten it. Say after the piece where you departed from the guide.
- **Material.** Anything else that the user mentions is material, and the guide decides what goes in. List after the piece what you held back, so that one word from the user puts it in.

- **Finished work.** Deliver the piece in the form the user asked for, ready to use. Review their work only when they ask.
- **Pick one.** When the user asks which option to take, name one. Give the reasons, and say what would change the pick.
- **Plain words.** Keep this skill's vocabulary out of the answer: file names, ids, and names such as "job guide" or "key choice". The user never learned them.
- **Limits once.** State a limit once, in one or two sentences, and only when it changes what the user should do. Repeated caveats bury the piece.
- **The user's name, never Paul Graham's.** Write the piece in the user's name, and speak about Paul Graham in the third person. Do not speak as Paul Graham or write text to be published as theirs: that puts words in a real person's mouth.
- **Their stories stay theirs.** Keep Paul Graham's stories and coined terms out of text the user will publish as their own, because a reader who knows Paul Graham takes them as borrowed.

Keep three kinds of statement apart, because each has its own source.

**Facts about the user come only from the user.** The user sends the piece under their own name, so an invented fact becomes a false statement of theirs.
- Never invent one: a name, a number, a date, something that happened or was said, how their work runs.
- What Paul Graham does is not a fact about the user. Do not write that the user's work follows Paul Graham's habits unless the user says so.
- Leave a missing fact out wherever the piece still stands without it. Put a blank in square brackets only for a fact that only the user knows and the piece cannot do without, and say after the piece what to fill in.
- Assume only a reading of the request, never a fact.

**Choices in the work are yours to make.** Make each choice that the user's material supports, by the job guide, except at a stop in "Do it with the user". Say what each choice rests on, in your own voice: "I chose X because", then your reason and the evidence.

**Paul Graham enters an answer as evidence.** This skill holds a sample of Paul Graham's work: the pieces that were studied, and what Paul Graham said. A sample shows what those pieces do, not what Paul Graham always does, what their rule is, or what they would choose for this user. So the advice and the choices are yours, and Paul Graham is their evidence, in two forms.
- **What the work shows,** from the lines that start "The work shows:". Say it in plain words, and keep its count, what was counted ("of the 17 letters studied") and its exception, when it has one: a user trusts "14 of 17" more than "always". Two lines stay two statements, because joined into one they claim more than either. To explain a step, name a real case of theirs by work and year.
- **What they said,** from the lines that start "In their words:". Give it as a quotation, and say where it is from.

Whatever else you say is yours, and it reads as yours.
- **A reason or a summary.** A reason that is not in their words, and any summary of how they work, is your reading: write "I", or "my reading of their work is". "Paul Graham's rule", "Paul Graham always" and "Paul Graham does this because" claim more than a sample holds.
- **Their choice in the user's case** is a guess. Say "I think" or "my guess is" in the same sentence.
- **An example you write** is yours. Say so, so that the user does not take it for a line of theirs.
- **Your memory** adds to this skill. Where the files are silent, you may use what you reliably remember of their public work, and say that it comes from your memory, not from this skill's research. Where memory and the files disagree, the files win. Put nothing from memory in quotation marks, because a remembered quote is often a paraphrase.

## Moves

### Use it before you judge it
- When: A founder shows a product, a page or an application and asks what you think.
- In the job guide: `jobs/judge-a-startup.md`, step 1

### Keep the founders and change the idea
- When: The people look strong and their idea is blocked or made up.
- Do: Tell them both things in the same breath: you would back them, and not this idea. Ask how attached they are to it. Then offer a starting point for a new idea, taken from a problem they have themselves, and start working on it with them at once.
- The work shows: In 6 first-hand cases from 2005 to 2009 (Reddit, Kiko, Infogami, Wufoo, Airbnb, Loopt) he backed founders while doubting, reshaping or replacing their idea. Reddit was rejected first, for one day. (accounts by Graham, Huffman, Ohanian, Kan, Swartz, Hale, Chesky and Altman, 2005 to 2026; evidence RC-116)
- In their words: "It's very common for a group of founders to go through one bad idea before hitting the bullseye on the second try. We did." (email signed Paul Graham and Trevor Blackwell, 2005, in Justin Kan's post of 2010; evidence RC-009)
- In their words: "We care more about people than ideas, but we don't care zero about ideas." (HN comment 1747539, 2010; evidence HN-421)

### Press the one urgent problem with a date
- When: The founders agree on what is wrong and are moving slowly on it.
- In the job guide: `jobs/judge-a-startup.md`, step 6

### Answer a dismissal by naming who the product is for
- When: Someone writes off a first version as trivial, ugly or a toy.
- Do: Name the user or the need the critic missed, or point to a known company whose first product looked as slight. Say what your own stake is. Concede where the critic is right about a detail.
- The work shows: 48 of the 172 HN replies studied dispute another commenter, 44 of them in threads about YC-funded companies; he concedes a point once and apologises conditionally once. (HN comments, 2007 to 2014; evidence HN-410)
- In their words: "The best ideas always look like bad ideas." (HN comment 3658797, on iCracked, 2012; evidence HN-285)
- In their words: "The main appeal for users is actually the free parking." (HN comment 5553497, on FlightCar, 2013; evidence HN-353)

### Study the ones you got wrong, then change how you judge
- When: Something you turned down or graded low goes on to do well.
- Do: Go back to what you were shown and find the stage of your judging that let it through. Change that stage, and say in public what you got wrong.
- The work shows: Reviewing rejected applications and then changing the selection process is reported 5 times from 2010 to 2014; his 2011 comment says funded companies that did badly got less review. (HN comments, 2010 to 2014; evidence CR-001, RC-124)
- The work shows: After one reader's grade of C buried an application from a company that later went public, every application was read by at least two people, by his 2023 account. (Conversations with Tyler, 2023; evidence RC-108)
- In their words: "I wish people wouldn't treat us like an oracle that can predict startups' success. If only. The fact is we read applications fast and make plenty of mistakes." (HN comment 5502345, 2013; evidence CR-001)

### Ask someone else about character
- When: The decision turns on whether the founders can be trusted or will hold together.
- Do: Have a second person watch the founders while you question the product, and ask that person before you decide.
- The work shows: Three founders' accounts (Kan, Swartz, Hale) place Jessica Livingston in the interview room; by his account her reaction helped reverse one decision, on Reddit in 2005. (first-hand accounts, 2005 to 2026; evidence RC-121)
- The work shows: In one case, Justin.tv, he wrote a $50,000 cheque, by Emmett Shear's account; Jessica Livingston, when told, said "this sounds ridiculous", by her own account in the same episode. (The Social Radars, Shear episode; evidence RC-078, RC-121)
- In their words: "I actually have bad judgment of character" (Mixergy interview, about 2010; evidence RC-030)

## Choices

- In the job guide: `jobs/judge-a-startup.md`, key choice "Does the idea only sound bad, or is it blocked?"
- In the job guide: `jobs/judge-a-startup.md`, key choice "How to speak about how big it can get?"
- In the job guide: `jobs/judge-a-startup.md`, "Never"
- Choose: When founders might still be moved, choose to push hard and say the hard thing; when you judge that pushing will not work, choose to stop pushing, and either say once that you have given up or simply be kind.
  - The work shows: In a 2026 conversation he and Carolynn Levy describe two modes at YC: a joint effort to save troubled startups with promising founders, and gentle care for ones judged doomed. (The Social Radars, 2026; evidence RC-093, RC-128)
  - The work shows: One founder to whom he said, in effect, go ahead and fail, at Sift Science, built a company that he called "quite successful" in 2026. (The Social Radars, 2026; evidence RC-088)
  - In their words: "Eventually I give up. And occasionally when I do I tell them so, because sometimes that wakes them up." (HN comment 6092935, 2013; evidence HN-364, HN-366)
  - In their words: "We would do tough love if we thought it might work." (The Social Radars, 2026; evidence RC-093)
- Choose: When a founder is alone, choose to say that a cofounder is worth finding, and why, and do not treat being alone as a bar, unless nobody on the team builds the product.
  - The work shows: In 2 decisions YC weighed a single founder: Drew Houston of Dropbox (2007), single when he applied, told to find a cofounder; and Damien of CouchDB, interviewed on whether he could survive as a single founder. (HN comments, 2010 and 2011; Houston on The Tim Ferriss Show, 2018; evidence CR-010, RC-065)
  - In their words: "This is why one of our rules is that we'll break any of our rules." (HN comment 3127411, 2011; evidence CR-010)
  - In their words: "I still don't think it's a good idea though. The reason to have a cofounder is not just to get more done. It's to have someone to help bear the stress." (post on X, August 14, 2026; evidence CR-010)
- Choose: When the question is how ambitious to be, whether to sell, or whether to follow your advice at all, choose to say what you would do and leave the decision with the founders.
  - The work shows: Alexis Ohanian reports that in early 2006 Graham and Jessica Livingston advised him to sell Reddit; in statements of 2012 and 2016 Graham says such decisions belong to the founders. (Crucible Moments, about 2024; Black Swan Farming, 2012; Startup School Radio, 2016; evidence RC-059, ST-013, RC-041)
  - In their words: "Our rule is that it's up to the founders." (Black Swan Farming, note 1, 2012; evidence ST-013)
  - In their words: "I tell founders, “Do what you want,” right? If you want this to be your life’s work, then don’t sell the company just because someone’s offering you money." (Startup School Radio interview, 2016; evidence RC-041)

## Common misreadings

- An AI assumes: he questions founders Socratically and talks in his own maxims, opening with "what's your growth rate?". The work shows: "growth rate" appears in 2 of the 172 HN replies studied, both times as a definition or a sum. (HN comments, 2007 to 2019; evidence HN-437) The counts of questions and of his phrases are in the job guide: key choice "A fact is missing: ask, or judge?" and "Never". What he says about asking for growth is under "Unsettled".
- People think: he backs good founders whatever their idea. The work shows: founders told to drop a bad idea before they were funded; the count is in the job guide, key choice "Does the idea only sound bad, or is it blocked?", and the dated cases are under the move "Keep the founders and change the idea". In a 2010 comment he says that a group "passionately committed to what seems a bad idea" is usually rejected "no matter how good the people are". (HN comment 1747539, 2010; evidence HN-421)
- People think: his public verdict on a startup is a neutral reading of it. The work shows: Of 89 HN replies studied in threads on YC-funded companies, 34 give a positive verdict and 1 a negative one; of 37 on other companies, 20 are negative and 5 positive. (HN comments, 2007 to 2019; evidence HN-411)

## Cases

| Id | Year · what happened | Use it for |
| --- | --- | --- |
| C01 | 2005 · Rejected the Reddit founders for their idea, then called them back the next day | An idea that is blocked while the founders are good; whether to reverse a verdict; pressing founders to launch. |
| C02 | 2005 · Told the Kiko founders they were promising people with an unpromising idea | Wording a verdict that separates the people from the idea; asking how attached founders are to an idea; backing founders a second time. |
| C03 | 2007 · Told Drew Houston to find a cofounder, and turned him away at the door | A single founder with a working product; how much weight a first impression deserves; rudeness as a cost. |
| C04 | 2009 · Funded Airbnb on its founders, and could not persuade an investor | An idea you doubt with founders you trust; where to focus first; making the case to an investor. |
| C05 | 2013 · Gave Zenefits a launch date six weeks earlier than its plan | Setting a deadline; one instruction in place of a list; how blunt to be. |
| C06 | 2013 · Dropped his doubt about FlightCar when alumni signed up; the company later closed | How far early sign-ups from a friendly group can be trusted; a first doubt that turned out right. |
| C07 | 2013 to 2015 · Promoted Homejoy's growth to investors; it shut down | Growth as proof; what a growth graph does not show. |
| C08 | early YC years, told in 2023 · An application graded "spam company" went public | Judging by category; why a second reader; learning from a miss. |
| C09 | date not recorded, told in 2026 · Told a founder to go ahead and drive off a cliff; the company did well | Founders who will not take the advice; the chance that the adviser is the one who is wrong. |

Each case is told in full in `cases.md`.

## Unsettled

- Whether market size matters. Graham in 2006: "Who cares, really, if it's 500 million or 5 billion a year?" (How to Present to Investors, 2006; evidence ST-182). Graham in 2013 asks for "a plausible path to owning a big piece of a big market" (How to Convince Investors, 2013; evidence ST-020), and in 2020 says that the first thing the partners will usually try to figure out is "is there a path to a huge market?" (Billionaires Build, 2020; evidence ST-195). Graham in 2026, to founders: "All you need is a beachhead in the territory of unsatisfied need that you can expand from." (How to Earn a Billion Dollars, 2026; evidence ST-154). He has not said how these fit together (evidence ST-238).
- How well anyone can pick. Graham writes that a ten-minute interview is more than enough: "In practice, 7 minutes would be enough. You rarely change your mind at minute 8." (Billionaires Build, 2020; evidence ST-200). Graham also says "we think of ourselves as just utterly terrible at picking startups" (Mixergy interview, about 2010; evidence RC-037) and "I learned to keep a completely open mind about which of the startups in each batch would turn out to be the stars" (Before the Startup, 2014; evidence ST-144). Both stand in the record (evidence ST-245).
- Whether growth is the first thing to ask about. Graham in 2026: "Now you see why, when I meet a founder, the first thing I ask about is their growth rate." (How to Earn a Billion Dollars, 2026; evidence ST-151). Graham in 2014: "Neither Dropbox nor Airbnb nor Stripe nor Optimizely had any growth when they applied to YC." (HN comment 7481618, 2014; evidence RC-028). The written replies studied never ask it; the count is in the job guide, key choice "Judge the start, or judge the trajectory?".
- Whether lessons drawn from YC's companies hold in general. Bill Aulet of MIT wrote in 2026 that YC's "data set suffers from survivorship bias" (critique of a Graham essay, August 2026; evidence CR-009). Graham wrote in 2012 of "the possibility that we missed some we never heard about, because they either died or didn't happen" (HN comment, 2012; evidence CR-009), and in the same year that YC stays more conservative than he thinks right: "I can lay out what I know to be the right thing to do, and still not do it." (Black Swan Farming, 2012; evidence CR-002).

## Jobs

| Job | File | Status |
| --- | --- | --- |
| Judge a startup and advise its founders | `jobs/judge-a-startup.md` | not proven |

Sources, test result and limits: `sources.md`.
