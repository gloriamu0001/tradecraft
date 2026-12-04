# Step 3: Extract

Look-up detail for turning the record into a job guide and a profile. `SKILL.md` holds the purpose and the pass condition. Extraction sorts; it does not sum up.

**What you read:** `research/evidence.md`, `research/prior.md`, the two unaided runs and this file. The evidence file holds every finding of the notes, one row each. Open a note or a raw source only to check a quote or a count that you rely on, and read only the passage that the row points to.

## Sort every finding

Write `research/differences.md`: one line for each finding, with one of four words.

| Word | The finding | What happens to it |
| --- | --- | --- |
| overturns | contradicts `research/prior.md` or what the unaided runs did | Kept in full. A candidate for "Common misreadings" |
| deepens | makes something the AI does vaguely concrete: a number, an order, a condition | Kept in full |
| adds | is absent from the prior and from the unaided runs | Kept in full |
| confirms | is what the unaided runs already did | One line at most |

- **Check the runs, not your impression.** Open `research/baseline/output-1.md` and `output-2.md` and look for the thing itself.
- **Few findings that are not "confirms" is a sign,** usually of research that read accounts of the work and not the work. Go back to the real examples before you write a thin guide.

## Instruction lines and evidence lines

Every item of the job guide and the profile holds two kinds of line, in the forms of `templates/way-of/`.

- **An instruction line** (`- When:`, `- Do:`, `- Choose:`, `- Default:`, a check, a "Never" line) tells the AI what to do. It holds no statement about the expert: no "she", no count, no reason given as theirs. The skill decides by the job guide, and the expert enters only as evidence.
- **An evidence line** (`- The work shows:`, `- In their words:`) ends with its source in brackets. `In their words:` holds a quotation, word for word. A statement by someone other than the expert names its speaker.

### The sentence rule

A built skill repeats its evidence lines to a user one at a time. A sentence that needs its neighbours to be true becomes "always" or "never" when it is repeated. So each "The work shows" sentence:

1. **Stays true when it is read alone and repeated aloud,** to someone who has never seen the files.
2. **Names what was counted, and out of how many:** "14 of the 17 letters studied", "in the one draft supplied".
3. **Carries its own exception.** Before a sentence says all, none, no or N of N, search every file of the build and `research/evidence.md` for a piece that goes the other way: in another kind of source, with a date limit, or with a limit of the object ("as the whole email"). Put what you find in the same sentence or the next, with its count.
4. **Is written once,** in the item that is its home (below). Every other place refers to that item.
5. **Is short:** about 30 words at most. Split a longer one.
6. **Gives no reason.** A reason in the expert's own words goes to `In their words:`. A reason that you inferred becomes the method's own reason in an instruction line, or it goes out.

Weak: "His talks have no slides." Usable: "None of the 12 talks studied from 2020 to 2024 uses slides. Two talks from 2018 do."

In prose passages ("Look and sound", "Why and when", "Unsettled"), a sentence about the work follows the same rule, and a statement that someone made names its speaker and its source.

## One home for each item

Write each rule and each evidence line once, where the agent acts on it. Elsewhere, refer to it in a few words. Two wordings of one rule come to disagree, and the agent then cannot tell which one binds.

| Item | Its one home | Elsewhere |
| --- | --- | --- |
| A rule for one stage of a job | That step's `- Do:` line, with its evidence lines | Not restated in "Never", the check file or the profile |
| A decision of a job | Its key choice, with its evidence lines | The profile's Choices point to it |
| What to keep out of the whole piece, which no step rules out | One item under "Never", with its evidence lines | One check asks for the whole list |
| The job's method and its test | "Method", with no evidence line | The check file asks the test as its first check |
| A check before delivery | The check file, with no evidence line | The check names its step or key choice in a few words |
| A move or a choice of the expert that no job guide holds | The profile, with its evidence lines | — |
| A move or a choice that a job guide holds | That guide | In the profile, a move keeps its title and `- When:` line and gets `- In the job guide: \`jobs/<job-slug>.md\`, step <number>`. A choice is that one line, ending `key choice "<question>"` or `"Never"` |
| An evidence sentence | The item it supports | Nowhere else. A worked example names the case by work and year |
| A dated event, told in full | `cases.md` | An item names the case by work and year, or the Cases table by its id |

`scripts/check.py` fails a skill in which one evidence sentence appears twice, word for word. It cannot see a finding repeated in other words, so look for those yourself: a reworded repeat is still a second home.

## The job guide

Build it from the working set. The set-aside pieces stay unread.

### Steps (how they make it)

- Lay the working pieces side by side and find the stages they share, in order. Finished work shows the order of a piece, not always the order of making. Use drafts and recordings for the order of making where the record has them.
- For each stage, write what to do on the `- Do:` line, then where the pieces depart from the usual way on `- The work shows:` lines. A departure is concrete when another person could do it and you could check that they did. Weak: "keeps it practical". Usable: "Do: Open with a live demo before the first slide." and "The work shows: 11 of the 12 talks studied open with a live demo before the first slide."
- A stage with no departure has its `- Do:` line only. It stays in the guide, because the skill needs every stage to finish the piece.
- **A piece that the user operates,** such as a tool or a page: the last step before the hand-over gets this line, with no evidence line. It is the home of this rule, so no check restates it.
  > - Do: List every message the tool can show about its input, its result, its settings or what it did, ticks and counts included. For each, make one situation happen that could make it untrue, and read the message. Try four: a setting or text was changed; an action failed; the input is of a kind the sample does not hold; the words can be read two ways. Where the message is untrue, work it out from the current state, say beside it what it does not follow, or cut it. In the hand-over, give the number listed, the number untrue, and what was not tried.

### Key choices (how they decide)

A key choice is a point where the expert's pieces go different ways, and where the way they go changes the piece.

- Find the fact that predicts which way the pieces go. That fact is the "When" of the decision. Weak: "decides case by case". Usable: "Choose: When the audience has not used the tool, choose one task shown from start to end over a comparison."
- Write the decision as `- Choose: When ..., choose ..., unless ...`, and the pieces behind it on evidence lines. Add "unless" only where the record shows the exception.
- Give a default for the case that the `Choose:` line does not settle.
- Aim for three to five. Keep only choices with the support that step 3's pass condition in `SKILL.md` names. A guide with one or two real choices is right when the record shows no more.
- A choice that the user's own situation creates, and the expert never faced, is not a key choice.

### Method

Write it last, at the top of the guide, from the steps and key choices, in at most about 150 words. The reader sees first what matters most.

- **The claim:** what makes this job come out well, in one to three sentences. It is this skill's own method, because the expert's reasons are uncertain. It names no count and says nothing about the expert.
- **Test:** one question that the finished piece must answer yes to. It names the decisive choices, so that a step such as "confirm the file name" does not weigh as much as they do.
- **Traps:** the one or two ways the job most often goes wrong, each with its sign.

### Never

What the expert rejects in the whole piece, written as an instruction, with its evidence lines. Two sources count: their corrections of other people's work, and things the unaided runs added that no working piece holds. A rejection that belongs to one stage goes in that step, not here.

### The check file

Four to ten yes-or-no checks, one condition each, so that the agent answers every one on every run and fixes every "no". Build them from:

- the method's test: the first check asks whether the piece passes it, without restating it;
- the key choices and the traps;
- one check that the piece holds nothing on the "Never" list;
- the facts that only the user gives, and the finished format.

A check names the step or key choice it checks in a few words. It holds no evidence line: the evidence stays at that step or key choice.

### Absences

An absence belongs in the guide only when the plain runs did the thing, so that leaving it out is a difference. Its evidence line follows the sentence rule like any other. Where the expert once did it and stopped, say when, and list it under "Dropped practices" in `sources.md`.

### Look and sound (how the work looks)

- Describe the pattern of the finished piece: its parts in order, its length, its rhythm. Mark where it differs from the unaided runs.
- Give real lines for each part, with their source.
- List the few signature moves with how often each appears, such as "in 2 of 12". A move listed without its frequency gets used in every piece, and the result is a caricature.
- In the draft job guide, list the whole pieces from the working set that go in `jobs/<job-slug>-examples.md`, each with the path of its copy in `research/`. Step 4 copies them from their sources, so you do not read them through.

### Why and when

What the approach is for, and when the expert would not do this job. Both are inferred from outcomes and from what the expert says, so write them as that. Give the outcomes the record holds, and say what it does not hold.

### Ask first

List the facts that the steps need and that only the user has. Ask at most five questions, and none that a user may be unable to answer. Where a step needs a fact that users often lack, write into the step what to do without it.

### The worked example

Write one realistic request with its facts, and the finished piece in the guide's format. Use an invented user in another line of work than the expert's, so that the example shows the method and not the expert's subject.

## The profile

Build it from the wider record. It serves advice, and any job without a guide. It holds only what no job guide holds: a move or a choice that a guide holds is one pointer line, as "One home for each item" says.

| Part | What it holds | Aim |
| --- | --- | --- |
| Moves | What the expert does first in a kind of situation, as `When:` and `Do:`: an action someone could copy. Evidence lines give one dated event, and their reason where the record gives one | 5 |
| Choices | A `- Choose:` item in the template's form, with evidence sub-lines and the support that step 3's pass condition names | 5 |
| Common misreadings | Where the popular picture, or your own `research/prior.md`, is wrong, with what the work shows | 2 |
| Cases | Dated events: the situation, what they did, what followed. Aim for a quarter that are failures, reversals or regrets | 8 |
| Unsettled | Tensions the expert has not resolved. State both sides and reconcile nothing | 2 |

- **A choice that fits one event only is a case.**
- **An aim is not a floor.** Write what the record holds.

### The field

Name the expert's field in a few plain words, as a user would: as wide as the profile's moves and choices reach, and no wider. A request is inside the field when at least two of the profile's moves or choices apply to it. This rule is a first attempt and has not been tested on a real expert.

## The drafts

Write the job guide to `research/draft/job-<job-slug>.md`, its checks to `research/draft/job-<job-slug>-checks.md` and the profile to `research/draft/profile.md`, in the template's forms. Then check the pass condition in `SKILL.md` and add the log line for step 3.
