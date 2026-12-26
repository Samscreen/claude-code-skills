# Testing with people

Read this for watching people use a program and learning from it: task-based sessions, writing
the tasks, think-aloud, how many people, the System Usability Scale (SUS), a cognitive
walkthrough when nobody can come, two evaluators who disagree, consent and recordings, and what
an AI review can stand in for.

Rating an interface against heuristics is `usability-review`'s. Tests a machine runs are
`gui-testing`'s. Finding out what a step in people's work is for is `studying-work`'s, in the
`human-factors` skill. Reports from people already using the program are `feedback-loop`'s. The
law on personal data is `privacy-and-compliance`'s, in the `security` skill.

## Rules

1. **Watch people do real tasks before trusting any opinion of the interface,** yours, theirs or
   an agent's.
2. **Several small rounds beat one large one.** Test with three to five people of one kind, fix
   what you saw, and test again (fact `uxp-five`).
3. **A task gives a goal and a reason to want it, never the steps or the words on the buttons**
   (fact `uxp-tasks`).
4. **Ask for think-aloud to find problems; leave it out when you time people.** Talking while
   working lowered task performance in one controlled study (fact `uxp-think-aloud-cost`).
5. **Watch without helping.** Count to ten before speaking, and answer a question with a
   question (fact `uxp-facilitate`).
6. **At least two people read each session,** apart, then compare. One evaluator's list isn't the
   interface's list (fact `uxp-evaluator-effect`).
7. **SUS compares; it doesn't diagnose.** Report the score, the number of people and what it's
   compared with, never one item's score (fact `uxp-sus-items`).
8. **An AI review or a walkthrough comes before people, not instead of them.** Each finding is a
   candidate until someone reproduces it.
9. **Ask for consent before the session, and for recording separately** (fact `uxp-consent`).

### Writing the tasks

Write five or so tasks from what the program is for, the risky and frequent ones first. Give each
a start state, an end state you can see, and the longest you'll wait.

| Weak | Why | Better |
|---|---|---|
| "Click Export, then choose CSV." | It gives the steps and the labels | "Your manager wants last week's results in a spreadsheet. Get them ready to send." |
| "Look around and tell me what you think." | No goal, only opinions | "Find out why Tuesday's job failed." |
| "How would you change the default folder?" | It asks for a prediction | "Make new files go to the Archive folder from now on." |

Try the script on one person first, with made-up data on a machine you can reset: our practice.

### Running a session

1. Say that you're testing the program, not the person, and that they may stop at any time.
2. Ask them to say what they're looking at, trying and expecting (fact `uxp-think-aloud`), and
   show it once on something unrelated.
3. Hand over one task at a time, in writing. Note what they do, where, and what they expected.
4. When they ask "Do I click here?", ask what they'd do if you weren't there.
5. Give SUS straight after the last task, before you discuss anything (fact `uxp-sus-items`).
6. Then ask about the moments you noted.

Record each finding with its task, place, how many of how many people, and a severity by
`usability-review`'s scale. "3 of 5 people" is a count, not 60% of users.

### How many people

The five-user figure is a model: the share found is 1 − (1 − L)ⁿ, where L is the chance that one
person meets one problem. At the average L of 31% (fact `uxp-five`), two people find 52%, three
67% and five 84%. That average came from a few projects of the early 1990s; at 20% it takes
nine people to reach 85%, and at 10% eighteen (fact `uxp-l-varies`).

The spread matters more than the mean. Faulkner drew random groups from 60 people who did one
task: some groups of five found 99% of the problems and others 55%; no group of ten found less
than about 80%, nor of twenty less than 95% (fact `uxp-faulkner`).

| You want | People |
|---|---|
| Problems to fix, one kind of user | 3 to 5 a round, several rounds |
| Problems to fix, several kinds of user | About 3 of each |
| Confidence that little was missed, before a release that's hard to undo | 10 or more |
| A SUS comparison of two versions | At least 12 (fact `uxp-sus-sample`) |
| A time or a success rate to publish | More than 30, usually (fact `uxp-l-varies`) |

For a program with four users, test with all four.

### Reading SUS

Ten statements, each rated 1 to 5. Odd items score the rating minus 1, even items 5 minus the
rating; add them and multiply by 2.5. The result runs from 0 to 100 and isn't a percentage. The
mean across 500 studies is 68, and an A starts above 80.3 (fact `uxt-sus-average`), so 70 is about
average, not "70% usable" and not a pass. Keep the wording and order, or the comparison is lost.

### When nobody can come: a cognitive walkthrough

Two or more people take one task and one kind of user, list the steps, and ask at each (fact
`uxp-walkthrough`):

1. Will users try to achieve the right result?
2. Will they notice the correct action is there?
3. Will they connect that action with the result they want?
4. After it, will they see that they're getting closer?

One "no" fails the step; write down why. It judges how easily a newcomer learns the program and
nothing else (fact `uxp-walkthrough-scope`). Don't use it to argue for removing an expert's
shortcut or option.

### What an AI review can and can't do

Three studies, each of one tool on a few apps:

- **Against people using the app:** precision of 0.61 to 0.66 and recall of 0.35 to 0.38 (fact
  `uxp-ai-users`). It missed most problems, and over a third of its findings were wrong.
- **Against experts' findings:** it found 21.2% of what they had, and about a quarter of what it
  reported was false (fact `uxp-ai-experts`).
- **The best result for it:** 73% and 77% of the issues, above five experts together, in a preprint
  whose list of issues included the AI's own finds. It also reported more things that weren't
  problems (fact `uxp-ai-best`).

So use it early, for candidates, over screens and states a session won't reach, and check each in
the running program. Don't use it to call an interface usable, to say how often a problem
happens, or as "five simulated users": a model's answers aren't sessions.

### Consent and recordings

Before the session, in plain words and on paper or by mail: what will happen, that taking part is
voluntary and can stop at any time, what's recorded, who sees it, where it's kept and when it's
deleted. Ask for audio, screen and face as separate choices, and give the person a copy (fact
`uxp-consent`). Then, as our practice:

- Record the screen and voice only, unless a face answers a question you have.
- Use made-up data, so no customer's details are in the recording.
- Name people P1, P2 in the notes. Keep the list of names apart, and delete it with the
  recordings on the date you promised.
- Tell an employee that how they do has no bearing on their job, and keep the recording from their
  manager.

## Mistakes

- **A survey instead of a session.** A score says how people felt, not where they stopped.
- **The task uses the button's name,** so it tests reading. Say the goal in the person's words.
- **Rescuing.** The moment after they get stuck is the finding.
- **Two evaluators disagree, so one must be wrong.** Low agreement is normal; keep both lists.
- **Twenty AI findings filed as twenty bugs.** Reproduce each first.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A usability claim with nobody watched | "Users like it", or a score, with no sessions behind it | `GAP` | Three to five sessions, or drop the claim |
| A sample figure without its assumption | "Five users find 85%" | `DRIFT` | Say it's a model's average, or cut it |
| Leading tasks | Tasks holding interface labels or steps | `GAP` | Rewrite as goals |
| A score alone | SUS with no number of people, or nothing to compare it with | `ADVISORY` | Add both |
| AI findings reported as users' | A model's list called usability testing, or its findings unreproduced | `GAP` | Label them, and reproduce each |
| Recording without consent | Recordings with no consent on file, or no deletion date | `BLOCKER` | Ask, or delete them |

## Why

**Small rounds.**

- **The reason:** problems found early hide others, and only a fixed version shows them.
  Faulkner's spread shows that one round of five can miss almost half.
- **Cost:** a rare problem may be missed in every round.
- **Choose differently** where a missed problem hurts someone or can't be fixed after release:
  test ten or more, and don't rely on sessions alone.

**Think-aloud.**

- **The reason:** it shows what people misread, not only that they stopped. Nielsen calls it
  perhaps the most valuable method (fact `uxp-think-aloud`).
- **Cost:** in a library-catalog study of 40 students, those who talked while working completed
  fewer tasks than those who talked afterward over a recording. Both found similar problems (fact
  `uxp-think-aloud-cost`).
- **Choose differently** for hard or timed work: record it, then have them talk through the replay.

**Two readers.**

- **The reason:** across eleven studies, two evaluators using the same method on the same system
  agreed on 5% to 65% of the problems, experienced ones included (fact `uxp-evaluator-effect`).
- **Cost:** twice the reading time.
- **Choose differently** alone: read the recordings again on another day, and say so in the report.

**People before models.**

- **The reason:** in the one study here that also watched people, both the AI and the experts
  missed problems that only the sessions showed (fact `uxp-ai-users`). Models change faster than
  the studies, so check the figures again.
- **Cost:** a few hours and a few volunteers per round.

## Facts

Each named elsewhere by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `uxp-five` | L averaged 31% over many projects; spend the budget on several small rounds | [NN/g: why five users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/) | "The typical value of L is 31%, averaged across a large number of projects we studied." and "Spend this budget on 3 studies with 5 users each!" | 2026-12-26 | 2027-12-26 |
| `uxp-l-varies` | The average is from the early 1990s; at 20% it takes 9 people, at 10% 18; numbers need more than 30 | [NN/g: five in qualitative studies](https://www.nngroup.com/articles/5-test-users-qual-quant/) | "an average across several projects run in the early 90s." and "you would need 9 users to find 85%" and "usually more than 30" | 2026-12-26 | 2027-12-26 |
| `uxp-faulkner` | Faulkner 2003: groups of 5 found 55% to 99%; 10, at least 80%; 20, at least 95% | [Behavior Research Methods](https://doi.org/10.3758/BF03195514) | Checked by hand, 2026-12-26: “Some of the randomly selected sets of 5 participants found 99% of the problems; other sets found only 55%.” | 2026-12-26 | 2027-12-26 |
| `uxp-tasks` | Tasks are goals: doing, not describing, and none of the interface's terms | [NN/g: task scenarios](https://www.nngroup.com/articles/task-scenarios-usability-testing/) | "best to ask the users to do the action, rather than asking them how they would do it." and "Task scenarios that include terms used in the interface also bias the users." | 2026-12-26 | 2027-12-26 |
| `uxp-think-aloud` | What think-aloud is, and Nielsen's view of it | [NN/g: thinking aloud](https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/) | "while continuously thinking out loud" and "may be the single most valuable usability engineering method" | 2026-12-26 | 2027-12-26 |
| `uxp-think-aloud-cost` | 40 students: talking while working finished 2.6 of 7 tasks, afterward 3.3; similar problems found | [van den Haak and others, 2003](https://doi.org/10.1080/0044929031000) | Checked by hand, 2026-12-26: “the requirement to think aloud while working had a negative effect on the task performance” | 2026-12-26 | 2027-12-26 |
| `uxp-facilitate` | Count to 10 silently; hand questions back | [NN/g: talking with users](https://www.nngroup.com/articles/talking-to-users/) | "count to 10" and "What would you do if you were really doing this on your own?" | 2026-12-26 | 2027-12-26 |
| `uxp-evaluator-effect` | Any two evaluators agreed on 5% to 65% of problems, in eleven studies | [Hertzum and Jacobsen, 2001](https://mortenhertzum.dk/publ/IJHCI2001.pdf) | Checked by hand, 2026-12-26: “ranges from 5% to 65%” | 2026-12-26 | 2027-12-26 |
| `uxp-walkthrough` | The four questions, asked at each step | [NN/g: cognitive walkthroughs](https://www.nngroup.com/articles/cognitive-walkthroughs/) | "Will users try to achieve the right result?" | 2026-12-26 | 2027-12-26 |
| `uxp-walkthrough-scope` | A walkthrough judges ease of learning only | [Wharton and others, 1993](https://www.colorado.edu/ics/sites/default/files/attached-files/93-07.pdf) | Checked by hand, 2026-12-26: “one attribute of usability, ease of learning” | 2026-12-26 | 2027-12-26 |
| `uxp-sus-items` | Brooke: single items mean nothing alone; given before any debriefing | [SUS, Brooke](https://digital.ahrq.gov/sites/default/files/docs/survey/systemusabilityscale%2528sus%2529_comp%255B1%255D.pdf) | Checked by hand, 2026-12-26: “scores for individual items are not meaningful on their own” | 2026-12-26 | 2027-12-26 |
| `uxp-sus-sample` | At 12 people SUS gave the right comparison over 90% of the time: Tullis and Stetson, as Lewis and Sauro report it | [Lewis and Sauro, 2009](https://measuringu.com/papers/Lewis_Sauro_HCII2009.pdf) | Checked by hand, 2026-12-26: no quote, our summary | 2026-12-26 | 2027-12-26 |
| `uxt-sus-average` | The mean SUS score across 500 studies is 68; above 80.3 is an A | [MeasuringU](https://measuringu.com/sus/) | "The average SUS score from all 500 studies is a 68." and "You'd need to score above an 80.3 to get an A (the top 10% of scores)" | 2026-11-10 | 2027-05-10 |
| `uxp-ai-users` | One AI tool on two iPhone apps, against user tests and an expert review | [Pourasad and Maalej, ICSE 2025](https://arxiv.org/abs/2411.00634) | "precision ranging from 0.61 and 0.66 and recall between 0.35 and 0.38" | 2026-12-26 | 2027-06-26 |
| `uxp-ai-experts` | One model against experts: 21.2% overlap; 27 of its 111 findings false | [Guerino and others, INTERACT 2025](https://arxiv.org/abs/2506.16345) | "only 21.2% of the issues identified by human experts" | 2026-12-26 | 2027-06-26 |
| `uxp-ai-best` | Preprint: 73% and 77% of issues, against five experts' 57% and 63% | [Zhong and others, 2025](https://arxiv.org/abs/2507.02306) | "73% and 77% of usability issues, which exceeded the performance of 5 experienced human evaluators (57% and 63%)" | 2026-12-26 | 2027-06-26 |
| `uxp-consent` | Consent: voluntary, how data is used, a separate choice for each recording | [NN/g: consent](https://www.nngroup.com/articles/informed-consent/) | "I consent to audio being recorded during the session for analysis purposes." | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [NN/g](https://www.nngroup.com/articles/) | Sample size, tasks, sessions, walkthroughs, consent | All rights reserved: our own words, short quotes |
| Papers by Faulkner, van den Haak, Hertzum and Jacobsen, Wharton, Brooke, Lewis and Sauro | Study figures, SUS | Copyright their authors or publishers: figures and short quotes |
| Three arXiv papers | AI reviews measured | Not checked: figures and short quotes |
| [MeasuringU](https://measuringu.com/sus/) | The SUS average and grades | No license seen: short quotes |
