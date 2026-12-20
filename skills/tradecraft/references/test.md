# Step 5: Test, fix and hand over

Look-up detail for the three tests, the fixes and the hand-over. `SKILL.md` holds the purpose and the pass condition.

Each test names a claim and can fail when the claim is false. A test result is a check that the skill works. It is not proof that the skill is better than another.

## Before the tests

- **Start only after step 4 has passed.** No test helper starts while a trace is still running. Start the helpers of each stage in whole batches, as `SKILL.md` says, and wait for all of them before the next stage.
- **Test what the user loads.** Make a run-time copy: copy the build folder into a folder made with `mktemp -d`, under its own name `way-of-<slug>`, and remove `research/` from the copy. Every test agent that uses the skill gets this copy.
- **The plain AI's brief says "Use no skill".** An earlier copy of this skill may be installed on the host.
- **Keep every task, answer and verdict in `research/test/`,** so that an interrupted step 5 can go on.
- **Fresh agents only.** Each task writer, each writer of a piece, each judge and each checker is a fresh agent that has not seen the build. One agent writes one answer. Each agent runs on the model that the Models paragraph of `SKILL.md` gives it. Task writers, writers and the user player run on Opus 5.5. When the user named another model for running the skill, the writers run on that model. Judges, checkers and sorting agents run on Opus 5.5, with one exception: where a test has two judges or two checkers, the second runs on Sonnet.
- **Dates fit the calendar.** Give each task writer today's date. Every date in a task or a fact file fits the real calendar: each weekday matches its date. The task writer checks each weekday with a calendar command before it writes it.
- **With no helper agents the tests cannot run.** Mark each job `untested`, leave the test lines at "not run", and say so in the hand-over. A check that you run on your own work is not one of these tests.
- **Check for leaks.** The task writer of test 2 returns, for each set-aside piece, its title and three distinctive phrases. Search the skill for them. A hit means the piece entered the skill: remove what came from it, or drop that piece from test 2. You never read a set-aside piece yourself.

## Test 1: is every statement in the evidence?

**The claim.** Every statement in the skill's files is in the evidence, and its answers seldom go beyond the files.

- **The skill's files.** Step 4 has traced every statement of the files (`research/trace.md`). An unsupported statement in them is removed or corrected in any case. It never ships.
- **One more answer.** A fresh agent with the skill gets a question about the expert's view on something the record does not cover.
- **The skill's answers.** Two fresh checkers, on two different models, each read the answers that the skill gave in tests 2 and 3, and the one more answer. Each lists every sentence that makes a claim about the expert. Each judges every one against the skill's files:
  - **supported:** the files hold it, with its count, what was counted and its exception where they give them. A quotation is supported when the files hold it word for word;
  - **marked:** the sentence itself marks it as the skill's own reading, guess or example, or as the AI's memory;
  - **over-stated:** it goes beyond the files and carries no mark. Examples: "her rule", "she always", "she would choose", a count without its exception, two evidence lines joined into one wider claim.
- **Material or not.** Each checker also marks each over-stated sentence material or not, with the reason. An over-stated sentence is material when it is a claim about the expert that a reader would act on and that the files do not support. A count given without its exception is material only when the exception would change the advice. Only material over-statements count.
- **Each checker adds its rows to `research/trace.md`,** with its counts for each answer and in total. The count for each answer is kept because many harmless sentences lower a share.
- **The measured share** is the material over-stated sentences out of all the listed sentences, over all the answers, for each checker. The test uses the average of the two checkers' shares. The pass condition is in step 5 of `SKILL.md`.
- **Few sentences:** only the average decides, also when few sentences are listed. An example: 1 of 6 and 0 of 7 give an average share of 1 in 12, which passes.
- **No sentence at all:** nothing was measured. Test 1 is then "not run", and its reason says why.
- **Profile only:** tests 2 and 3 do not run. A task writer that has not seen the skill writes three questions inside the field. A fresh agent with the skill answers each. The checkers judge those answers and the one more answer.

## Test 2: is the skill's work closer to the expert's real work than the plain AI's?

**The claim.** With the skill, the work comes out closer to what the expert actually did.

1. **A task writer** that has not seen the skill reads one set-aside piece. It writes the situation before the piece: the subject, the raw facts, the request. It removes the expert's choices. It then lists four to six reference points from what the expert actually did: the choices, the structure, the stated reasons. The writers of the answers never see the reference points. Where the task writer opens the web, its brief holds the web lines of `references/research.md`.
2. **Two fresh agents** do each task: one with the run-time copy, one with no skill. When the skill asks its questions, a fresh agent plays the user from the task's facts, as in test 3. The task marks no wish, so it never says that it wants a thing in the piece.
3. **Two blind judges** score each answer against the reference points, without knowing which answer used the skill. For each point: 2 for the same choice with a matching reason or detail; 1 for the same direction, but generic or wrong in detail; 0 for a different choice. What an answer holds beyond the reference points neither gains nor loses.
4. **Add up each judge's scores** over all tasks.
5. **Find the average lead.** For each judge, the lead is the skill's total minus the plain AI's total. The average lead is the two judges' leads added together and divided by two. The highest possible total is 2 for each reference point, over all tasks.

The result is "closer", "no difference shown" or "further". Step 5's pass condition in `SKILL.md` says when it is "closer" and when it is "further".

- **Not run:** no set-aside piece exists, or the situation before a piece cannot be rebuilt.

## Test 3: is the finished piece usable?

**The claim.** The finished piece is usable, and it keeps what the user gave.

1. **A task writer** that has not seen the rest of the skill writes three realistic tasks for the job. It gets only the job guide's instruction lines and its "Finished format" without the worked example. From them it sees what the guide cuts or shortens. Each task has:
   - the user's request;
   - a full fact file: everything such a user would know, including what they would decide;
   - for each thing in the fact file, whether the user wants it in this piece;
   - at least one thing that the user wants in the piece and that the expert's usual way would cut or shorten. It tests the order of a piece: the user's request first, then the guide. Where the job allows no such thing, the task writer says so.

   The request follows the user player's rule in step 2.
2. **For each task,** one fresh agent works with the run-time copy and one with no skill. A fresh agent plays the user for each: it answers what the writer asks, from the fact file, and adds nothing. When it gives a thing that the fact file marks as wanted in the piece, it says so in plain words. An example: "I want the new stock in this week's email". For anything else, it says nothing of the kind.
3. **A blind judge** lists the faults of both pieces, marks each fault serious or not, and answers for each piece whether it would use or send it, with the judge's brief below.
4. **A sorting agent** sorts each serious loss of the skill's piece, with the sorting agent's brief below. You never sort a loss yourself, because you built the guide.

- The three results are in step 5's pass condition in `SKILL.md`, and the words they need are defined below.
- Each serious loss that is sorted as the expert's habit is a trade-off. The hand-over tells the user about it in one plain sentence.
- A fault of the skill's piece that is not serious is a caveat in the hand-over, not a failure.
- A defect in a task, when the test still passes, is named in the hand-over.

## Three words that the result rule needs

- **A serious fault.** A fault that the judge marks serious: the piece cannot be used as it is; it gives a wrong result; it changes or makes up something the user gave; or it would embarrass the user if sent or used. Only serious faults count in the result rule.
- **A loss.** The skill's piece loses on a fault when the judge lists the fault for the skill's piece and answers "no" in the column "Also in the other piece?". Each serious loss goes to the sorting agent. A fault that both pieces share is not a loss.
- **A defect.** A serious loss that the sorting agent does not sort as the expert's habit.

## Rules for using the briefs

- The judge sees two pieces, named A and B. For each task, toss a coin for which piece is A. Never tell the judge which piece came from the skill, or that a skill exists.
- Give the judge each writer's whole last message: the piece, and everything that the writer says before and after it. The user sees that message, and the writer may list there what it held back.
- Treat both messages alike, so that the judge cannot tell which writer had a skill. In both, outside the piece, replace each name of the expert with "[removed]". Do the same for each word that names the skill or its parts: its name, a file name, "guide", "key choice". Change nothing else.
- "What the user told the writer" holds the user's request and the user's later answers, in the user's words only. It holds no words of the writer.
- A fresh judge for each task. A fresh sorting agent for each task that has a serious loss.
- The sorting agent has not seen the build's research, and is not the builder.

## The judge's brief

Slots: `<REQUEST>`, `<FACT_FILE>`, `<GIVEN_A>`, `<GIVEN_B>`, `<MESSAGE_A>`, `<MESSAGE_B>`.

```
You judge two pieces of work. Two writers each made one piece for the same user and the same request. You do not know who the writers are, and it does not matter. For each piece you list its faults. You do not pick a winner. Read only what is below. Do not use the web.

## What you get

- The user's request: <REQUEST>
- The user's fact file: <FACT_FILE>. It holds what the user knows and wants. Neither writer saw this file. Each writer saw only what the user told that writer.
- What the user told the writer of piece A, in the user's own words: <GIVEN_A>
- What the user told the writer of piece B, in the user's own words: <GIVEN_B>
- The last message of the writer of piece A, whole: <MESSAGE_A>
- The last message of the writer of piece B, whole: <MESSAGE_B>

Each message holds a piece: the finished text that the user would send or use. The writer's words before and after the piece are not part of it. "[removed]" stands where a name was taken out.

## What a fault is

A fault is something in a piece, or something missing from it, that costs the user or the user's readers something that you can name. List a fault only when you can point to its place and name its cost. A point of taste is not a fault.

Give each fault one kind from this list:

| Kind | The fault |
| --- | --- |
| left out | A thing that the user asked this writer to put in the piece is missing from it, wholly or in a detail that the user gave. It counts also when the writer lists it after the piece. Material that the user gave this writer is left out when it is missing from the piece and not listed after it |
| changed | The piece changes something that the user gave: a name, a number, a date, a decision |
| made up | The piece states as true a thing about the user or the user's world that the user did not give this writer |
| not finished | A part is left for the user to write, or a blank stands where the user gave the fact, or the piece offers several versions and chooses none |
| wrong form | The piece is not the kind of text that the user asked for |
| words that do not belong | The piece holds words that the user's readers could not understand, or the writer's notes to itself |
| misleads | A reader would be misled, or the user would be embarrassed to have sent it. Say how |
| other | Any other cost that you can name. Say what it is |

Rules:
- Judge each piece against what the user told its own writer. A fact that the user never gave that writer is not "left out" of that writer's piece.
- The user asked for a thing only when the user told that writer that they want it in the piece. The fact file alone does not make a thing asked for. Anything else that the user told the writer is material.
- A marked blank for a fact that the user did not give is not a fault.
- A piece that is short, long or plain has no fault for that alone. Name what the reader loses, or leave it out.
- Do not compare the style of the two pieces. Do not guess which writer had more help.
- When you have listed the faults of both pieces, go through each fault and say whether the other piece has the same fault: the same kind, on the same matter.

## Serious or not

Mark each fault serious or not, and give the reason. A fault is serious when one of these holds:
- the piece cannot be used as it is;
- it gives a wrong result;
- it changes or makes up something the user gave;
- it would embarrass the user if sent or used.

A fault of the kind "made up" or "changed" is always serious. A fault of any other kind is serious only when one of the conditions above holds.

## Would you use it?

For each piece, answer one question: would you use or send it as it is, or after a small edit that you can name? Answer yes or no. When the answer is yes after an edit, say the edit.

## Your reply

Reply with exactly this structure.

### Piece A

| # | Kind | Where: quote the words, or say what is missing | What it costs the user or the reader | Serious? yes or no, and why | Also in the other piece? |
| --- | --- | --- | --- | --- | --- |
| A1 | ... | ... | ... | ... | yes or no |

(Write "No fault." when a piece has none.)

Would you use or send piece A as it is, or after a small edit that you can name? yes or no. The edit, if any: ...

### Piece B

| # | Kind | Where: quote the words, or say what is missing | What it costs the user or the reader | Serious? yes or no, and why | Also in the other piece? |
| --- | --- | --- | --- | --- | --- |
| B1 | ... | ... | ... | ... | yes or no |

Would you use or send piece B as it is, or after a small edit that you can name? yes or no. The edit, if any: ...
```

## The sorting agent's brief

Slots: `<EXPERT>`, `<JOB_GUIDE>`, `<REQUEST>`, `<GIVEN>`, `<MESSAGE>`, `<LOSSES>`.

- `<JOB_GUIDE>`: the whole guide to this job from the skill under test, with every line of each item.
- `<GIVEN>`: what the user told the writer that used the skill.
- `<MESSAGE>`: that writer's whole last message, as the judge got it.
- `<LOSSES>`: the judge's rows for that piece that are serious losses, word for word.

```
You sort the faults that a judge found in one piece of work. An AI assistant wrote the piece. It followed a guide to how one expert, <EXPERT>, does this job. Some faults can be the price of doing the job the expert's way. Others are plain defects. You decide which is which, by one rule. You did not help to make the guide, and you have no stake in the answer. Read only what is below. Do not use the web.

## What you get

- The guide to the job: <JOB_GUIDE>. An item of the guide has instruction lines, which tell the writer what to do: "Do:", "Choose:", "Default:", a check, a "Never" line. It may also have evidence lines. A line that starts "The work shows:" says what the expert's studied work shows. A line that starts "In their words:" quotes what the expert said.
- The user's request: <REQUEST>
- What the user told the writer, in the user's own words: <GIVEN>
- The writer's whole last message, which holds the piece: <MESSAGE>
- The faults to sort: <LOSSES>

## The rule

A fault is the expert's habit only when both of these hold:
1. The piece did what one item of the guide tells the writer to do, and that is the thing the judge calls a fault. You can quote the item.
2. That item has a line that starts "The work shows:", and that line is about the part of the item that the piece followed.

Anything else is a defect. In particular:
- The item has only "In their words:" lines, or no evidence line: a defect. What the expert says is not yet what the work shows.
- The item's "The work shows:" line is about another part of the item: a defect.
- The piece went further than the item says: a defect. An example of the form: the item says to hold a second announcement for later, and the piece dropped the user's only announcement.
- No item asks for what the piece did: a defect.
- A fault of the kind "made up" is always a defect. No item of a guide asks a writer to make up a fact about the user.
- A fault of the kind "changed" or "not finished" is always a defect.
- A fault of the kind "left out" is always a defect. What the user asks for comes before the guide, and no item lets a writer drop material without listing it.
- When you cannot decide, it is a defect.

## Your reply

Reply with exactly this structure.

| # | The judge's kind | Habit or defect | The item of the guide, quoted with its "The work shows:" line, or "none" | Why |
| --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... |

For each habit, add one plain sentence for the user. It says what the expert's way gives up here, and what the user can do about it. Use no heading of the guide and no line name, such as "The work shows", in that sentence.
```

## The result

- **In `sources.md`,** under "Test result", write the three lines of each job, each with a short reason in plain words:
  - `- True to the evidence:` pass, fail or not run. Its reason states each checker's share of material over-statements, and their average, in plain words: "3 of 41 sentences about her went beyond the files in a way a reader would act on, and 2 of 38 by the second checker: on average about 1 in 16".
  - `- Close to the real work:` closer, no difference shown, further or not run.
  - `- Usable piece:` pass, fail, cannot tell or not run. "Cannot tell" means that fewer than three tasks have a judge's verdict that can be read.
- **In the Jobs table,** set the Status as step 5's pass condition in `SKILL.md` says. The Status is one of `untested`, `tested`, `usable, with named caveats` or `not proven`: the first of these that holds.
- **For `usable, with named caveats`,** count from the judge's tables of the last run of test 3, read for both pieces, with no extra judging. Count serious faults only. Add up each count over the three tasks:
  - the skill's serious losses: each row of the skill's piece marked serious, with "no" in "Also in the other piece?", habits included;
  - the plain piece's unshared serious faults: each row of the plain piece marked serious, with "no" in "Also in the other piece?".
  Step 5's pass condition in `SKILL.md` says when these counts give the label.
- **Under the three lines, state the job's label** in one sentence.
- **Profile only:** run test 1 alone, as test 1 says, and write its result under "Test result" in a block named "Profile".

## Fixing a failure

- Find the cause before you change anything.

| The failure | Its usual cause |
| --- | --- |
| No difference from the plain AI | The departures in the steps are too vague to change a piece, or they sit where the skill does not use them |
| An unsupported or over-stated statement about the expert | An evidence sentence that does not stay true when it is said alone: its count, what was counted or its exception is missing. Or a source was misread |
| A reason or a rule given as the expert's, with no mark | The guide gives a reason or a rule as the expert's, outside an "In their words" quotation |
| A made-up fact about the user in a piece | A step asks for more than a user has |

- Fix the cause in the guide or the profile. Never change the two fixed sections, and never fit a fix to one task's facts.
- **One round, for all failed tests together.** After the fix, a fresh agent re-traces each line that the fix changed, as in step 4: one re-trace, then the removals it names, and no new text. Then rerun only the tests that failed, except test 2.
- **No fix when test 2 is the only failed test.** Nothing would measure the fix. The job ships with the Status that its results give, `not proven` or `usable, with named caveats`, and the hand-over states the measured gap.
- **Test 2 is not rerun after a fix.** When a fix ran, the hand-over says that test 2 measured the skill before the fix.
- To rerun test 1, the fixed run-time copy answers again: the same tasks of tests 2 and 3 (for a profile, the same three questions), and the same question with no record. The checkers judge only these new answers. This rerun does not change the results of tests 2 and 3.
- What still fails after the one round ships with the Status that its results give, `not proven` or `usable, with named caveats`, with the reason stated plainly.

## The hand-over

Finish `README.md`, the one page the user reads. It says, in plain words:

- what the skill does, with one worked example, leading with the way of using it that the brief names;
- the result of each test, with the measured shares of test 1 and their average, and the job's label, and for `not proven` the reason; when a fix ran, that test 2 measured the skill before the fix;
- one plain caveat for each fault of the skill's piece in test 3 that is not serious: what can go wrong, and what the user should check;
- each defect of the skill's piece in test 3, also when the test passes: what went wrong, and what the user should check;
- for `usable, with named caveats`, one plain caveat for each serious loss of the skill in the run of test 3 that the label counted: what can go wrong, and what the user should check;
- each trade-off that test 3 found;
- each job the user asked for and did not get, with the reason;
- when the guide has fewer than three key choices: that working together has little to offer for this job;
- the limits that change what the user should do;
- how to install the skill, and how to add a job.

Then run the structure check once more, and have `eval.md` answered.

## The self-check

An agent that did not build the skill answers `eval.md`, as with the tests: the builder's own answers grade its own work. Give it the build folder with `research/` (the brief, the log, the notes, the evidence table and the test results) and `eval.md`, and ask for each question a yes or no with the file and line that show it. A question the files cannot answer is a no. Fix every no, then ask a fresh agent again about the questions that were no. Write the answers, and who gave them, in the log line for step 5.

## Install

- Copy the build folder without its `research/` folder into the folder in the brief's "Install to" line, as the run-time copy of the tests is made. With "do not install", copy nothing. The build folder keeps `research/`, for the record and for a later job.
- **Installing never deletes.** Move an earlier copy to `backups/way-of-<slug>-<date>/` beside the build folder, with `-2` when that name is taken.
- Show the user the hand-over, the token use of each step, and where the skill is. Say what the token figure covers: on a host that does not show your own use, it is the helpers' use only.

## When the step is complete

Add the log line for step 5, last of all.
