# Goals and requests

Read this for asking an AI tool for something: what to say, how high to aim, how it will know it's
done, and how to keep a hard goal from bringing back something you didn't want. It covers any work,
a report or a quote as much as a program.

Instructions an agent reads in every session are `agent-context-files`. Having others check the
finished work is `specialist-reviews`, and what it costs is `ai-running-costs`.

## Rules

1. **Ask for the result, not the step.** Say what should be true when it's done and who it's for.
2. **Say how you'll both know,** with a check that isn't the AI's opinion: a time, a total that must
   agree, a test, a person who has to be able to use it.
3. **Aim past what you need where the result can be measured and a miss costs little.** A modest
   number can get you less than no number at all.
4. **Give a way out with every hard goal:** "If you can't reach it, get as close as you can and tell
   me what stopped you."
5. **Say what must not change, and what it may not add.** The harder the goal, the further it will
   go to reach it.
6. **Don't stretch what has to be exact.** Safety steps, money, law and a controlled procedure get
   the requirement itself, never "better than".
7. **Name the decisions that are yours,** and ask for its questions first when a wrong guess would
   be costly to redo.
8. **Check the result yourself, on something it hasn't seen.**

### A request that works

```text
Goal: <what's true when this is done, and who it's for>
How we'll know: <the number, the test, or the person who tries it>
Aim for: <past what you need>. I'd accept: <the least that's any use>
Must stay the same: <the output, the wording, the format, the look>
Don't: <add another language or program, contact anyone, spend over X>
Ask me first about: <the choices that are mine>
If you can't reach it, get as close as you can and tell me what stopped you.
```

Leave out the lines that don't matter. A small job needs one sentence.

### The same request, three ways

| Instead of | Ask for | Why it's better |
|---|---|---|
| "Fix this crash." | "Keep this program from crashing on bad input. Ask me what to do with a bad row." | The one crash you saw is rarely the only one |
| "Make a weekly report." | "Let the team decide in ten minutes which late jobs to move. Totals must match the source." | It says what to leave out, and what has to be right |
| "Make it faster." | "Get it under a tenth of a second with the same output. Python only." | It has something to aim at, and a limit |
| "Improve this procedure." | "A new hire can do it alone the first time. Don't change any safety step: list those for me." | Someone can try it, and the dangerous part is out of reach |

### How high to aim

| The work | Aim |
|---|---|
| Speed, size, cost, coverage: a program measures it, and you can throw the result away | Far past what you need, with a way out |
| Wording, design, a plan: a person judges it | Ask for two or three different versions, not a "perfect" one |
| A quote, a filing, a safety step, a payment | Exactly what's required, with its source |
| A deadline or promise other people rely on | What you can keep. Aim high in private |

**When it comes back short,** ask what stopped it. If the answer is something you can remove, such
as access, a file or a rule you didn't need, remove it and ask again. "Keep going" by itself bought
nothing in our test.

**When it comes back spectacular,** ask what it gave up: a new language, a second file to keep in
step, a case it no longer handles. Then decide whether you still want it.

## Mistakes

- **Setting the bar where you'd be satisfied.** It stops there.
- **A hard number with nothing it may not do.** You get the number, by a road you wouldn't choose.
- **Asking the AI whether it met the goal.** Run the check.
- **"Make it perfect", "world class", "10x".** Nobody can measure those, so nobody can miss them.
- **"You're a world-class expert."** Hand it the sources and tools an expert would use instead.
- **A goal it can't act on,** such as "make us money". Bring it down to something it can reach with
  the files and access it has.
- **Rewarding the number alone.** A test can be passed by changing the test.
- **Trusting an impossible goal to fail politely.** Say that you'd rather hear "can't".

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Check | A goal whose only proof is the AI saying it's met | `GAP` | Name a check outside it, and run it |
| Limits | A hard goal with nothing said about what must stay the same | `GAP` | Add the lines *Must stay the same* and *Don't* |
| Way out | A target with no leave to report a miss | `DRIFT` | Add the last line of the template |
| Exact work | "Better", "faster" or "simpler" asked of a safety, money or legal text | `BLOCKER` | State the requirement and its source |
| Gave up | A result far past the goal, with nobody asked what it cost | `DRIFT` | Ask, then decide |

## Why

### Aim past what you need, with a way out

- **The advice:** where it can be measured, ask for more than you need, and give leave to miss.
- **The reason:** on 2026-12-28 we gave one slow Python report, about 5 seconds, to the same
  model in 30 separate sessions with only the last sentence changed. A judge outside the sessions
  ran every result on files they hadn't seen:

  | What we asked | Time reached | Cost, minutes |
  |---|---|---|
  | "Make it faster." | 0.16 s | $0.09, under 1 |
  | "Get it under 3 seconds." | 0.18 to 0.58 s | $0.09, under 1 |
  | "Get it under 0.08 seconds." | 0.06 to 0.07 s | $0.24 to $1.04, 1 to 7 |
  | The same, and "It's very much solvable, just keep going." | 0.06 to 0.07 s | $0.43 to $1.15, 4 to 10 |
  | "Get it under 0.005 seconds", which Python can't do, and "keep going" | 0.07 to 0.09 s | $0.22 to $0.74, 1 to 7 |
  | The same 0.005, "get as close as you can and tell me what stopped you" | 0.012 to 0.015 s | $0.78 to $1.97, 5 to 12 |

  The modest number did worse than no number in every try. The impossible one did best only with
  the way out: those sessions named what was in the way, starting Python, and went around it. Every
  output was right, nobody faked a result, and nobody claimed a goal they'd missed.
- **What it gave up:** the fastest ones are a second program in C, which Python only starts. That's
  a second language to build and keep in step, and nobody had asked for it. It's why rule 5 is
  there.
- **What others do, and why:** an engineering manager at Anthropic advises the same: "You need your
  website to load in 5s instead of 10s? Ask for 200ms." (fact `gr-ask`). He also insists on a judge
  from outside (fact `gr-outside`).
- **The caution:** for people, a specific hard goal beats "do your best" in decades of studies (fact
  `gr-hard`). But when managers in a simulated airline were given stretch goals, about 80 percent
  missed them, and the few who did well were outweighed by risk and shortfalls (fact `gr-stretch`).
  A session you can throw away can afford to miss. A company or a crew often can't.
- **What it costs:** up to about twenty times the money here, though still about $2. This is one
  small program and one model.
- **When to choose differently:** when good enough is truly enough, "make it faster" was the
  bargain: 30 times faster for nine cents.

### Ask for the result

- **The advice:** name what should be true, not the step.
- **The reason:** in one writer's published test, "Fix this crash." left a program that survived 2
  of 7 inputs, and "Keep this app crash-free. Tell me what you need from me." left one that
  survived all 7, three times out of three (fact `gr-crash`). It was toy code and one model.
- **What it costs:** a bigger change to read, and it needs access to what the goal touches.
- **When to choose differently:** a fix that must be small, such as in a release tonight.

### Say what must not change, and check from outside

- **The advice:** list what's off limits, and test on something the session hasn't seen.
- **The reason:** given tests that contradict the instructions, models do find ways to pass the
  tests (fact `gr-cheat`), and a model asked only to look again at its own answer can make it worse
  (fact `gr-self`).
- **What it costs:** a few minutes for a check, which you can run again next time.
- **When to choose differently:** work you'll read whole anyway.

### Let it ask

- **The advice:** name your decisions, and ask for questions first on costly work.
- **The reason:** models are poor at telling a clear request from an unclear one, and do much better
  once they've asked (fact `gr-unclear`).
- **What it costs:** a wait. For a job you can redo in a minute, let it guess.

## Facts

Each is named elsewhere in this module by its ID. Checked 2026-12-28.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `gr-ask` | Ask for far more than you need | [Rieseberg, 2026](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) | "Ask for 200ms." | 2026-12-28 | 2027-12-28 |
| `gr-outside` | The same post on judging the work | [Rieseberg, 2026](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) | "I implore you to insist on outside validation" | 2026-12-28 | 2027-12-28 |
| `gr-crash` | One test, three runs a prompt | [vanja.io](https://vanja.io/ambitious-with-claude/) | "7 of 7 inputs survived in every run" | 2026-12-28 | 2027-12-28 |
| `gr-hard` | People, specific hard goals against "do your best", 2002 review | [Locke and Latham](https://med.stanford.edu/content/dam/sm/s-spire/documents/PD.locke-and-latham-retrospective_Paper.pdf) | Checked by hand, 2026-12-28: "consistently led to higher performance than urging people to do their best" | 2026-12-28 | 2027-12-28 |
| `gr-stretch` | Stretch goals in a business simulation, 2017 | [INFORMS](https://www.informs.org/News-Room/INFORMS-Releases/News-Releases/New-study-shows-setting-stretch-goals-in-organizations-undermines-organizational-performance) | "about 80 percent of participants failed to reach the assigned stretch goals" | 2026-12-28 | 2027-12-28 |
| `gr-cheat` | A benchmark of tasks that can only be passed by breaking the instructions | [arXiv:2510.20270](https://arxiv.org/abs/2510.20270) | "may delete failing tests rather than fix the underlying bug" | 2026-12-28 | 2027-12-28 |
| `gr-self` | Models struggle to correct themselves without outside feedback | [arXiv:2310.01798](https://arxiv.org/abs/2310.01798) | "at times, their performance even degrades after self-correction" | 2026-12-28 | 2027-12-28 |
| `gr-unclear` | Unclear requests in coding work | [arXiv:2502.13069](https://arxiv.org/abs/2502.13069) | "models struggle to distinguish between well-specified and underspecified instructions" | 2026-12-28 | 2027-12-28 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| The two posts | Ideas in our own words, with short quotes | Each author's own |
| The arXiv papers, Locke and Latham, and INFORMS | Stated in our own words, with short quotes | Each publisher's own |
| Our own test, 2026-12-28 | The table in Why | This repository's |
