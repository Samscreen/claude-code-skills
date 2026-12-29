# Sociology

Read this for why a group behaves as it does: a rule everyone ignores, two shifts that don't talk,
near misses nobody reports, a survey result to trust or doubt, a "generation" blamed for something,
or a famous experiment about obedience or conformity.

`human-factors` takes what one habit or workaround is for before a redesign removes it,
`studying-work` there how to watch and interview, `making-a-case` persuading one person, and
`small-data-statistics` in `data` the arithmetic. These are averages about groups. They don't
diagnose a colleague.

## Rules

1. **Look at the group before the personality.** Behavior follows what peers do, who has standing
   and what gets noticed.
2. **Ask through six lenses, cheapest first.** *Count:* who, how often, against whom, and what's
   missing from the count? *Norm:* what do people think everyone else does, and are they right?
   *Status:* who loses standing by doing it, or by saying so? *Network:* who hears it from whom?
   *Institution:* what is measured, paid, punished or written down? *Rival story:* name two other
   explanations, and what you'd see if each were true.
3. **Expect pressure to work on some people, not all.** A 2023 repeat of Asch's line test found a
   33% error rate (fact `soc-asch`). Paying for right answers cut it to 25%, not to zero.
4. **Ask who didn't answer.** US phone surveys fell to about 6% response (fact `soc-response`). A
   bad sample is worse than a low rate: in one opt-in online poll, 12% of adults under 30 claimed a
   license to run a nuclear submarine (fact `soc-optin`).
5. **Treat a correlation as a question.** The best study of who moves up in income found friendships
   across class lines among the strongest predictors (fact `soc-mobility`), and its authors say
   other explanations remain (fact `soc-rival`).
6. **Watch the line move.** NASA had a written requirement that the shuttle's tank shed no debris.
   The first flight broke it and needed over 300 tiles replaced, and over 22 years the breach became
   normal (fact `soc-drift`). The sociologist Diane Vaughan named this the normalization of
   deviance. Ask which written rule here is broken every week, and what you'd have said about it
   five years ago.
7. **Make it safe to say.** Psychological safety is a shared belief that the team is safe for
   interpersonal risk (fact `soc-safety`), not niceness. It goes with learning and performance
   across 136 samples. In hospitals the evidence on hard safety outcomes is thin.
8. **Change one thing where people can see it, and measure with a comparison group.** Fixing places
   and solving problems with a neighborhood cut crime modestly. Aggressive order policing didn't
   (fact `soc-windows`), though its supporters point to some trials.

## A worked example

A warehouse's day shift filed 41 near-miss reports last year, and nights filed 3. The manager says
nights is careless, or younger.

- **Count:** nights has half as many people as days and moves half as many pallets, so expect about
  20. First-aid injuries: days 5, nights 6. Counts that small prove little, but nothing says nights
  is safer. It's quieter.
- **Norm:** "nobody files those." **Status:** the last person who filed was teased, and the lead
  laughed. **Network:** the safety committee meets in the morning, so no night worker has ever sat
  on it. **Institution:** nights has a bonus for zero reports.
- **Rival stories:** different work (compare by task), or forms locked in the office at night (go
  and look). Age predicts nothing these don't.
- **Do:** drop the bonus, move a meeting to the night shift, have the lead file the first report,
  and tell the shift what was fixed. **Measure** reports and injuries for six months, and expect
  reports to rise. A manager who reads that as failure ends it.

## Mistakes

- **"The Stanford prison experiment proves roles make people cruel."** The guards had been told how
  to treat the prisoners (fact `soc-prison`). Its author rejected the criticism. Some researchers
  now read it as people following a leader who made cruelty sound necessary. That's contested too.
- **"65% obeyed Milgram, blindly."** Over 21 versions the rate was 43.6% (fact `soc-milgram`), and
  doubt that the shocks were real raised it (fact `soc-doubt`).
- **"Thirty-eight witnesses watched and did nothing."** The record doesn't support it (fact
  `soc-genovese`). Each person helps less in a crowd, and on street cameras someone stepped in at 9
  of 10 public conflicts (fact `soc-cameras`).
- **"70% of change efforts fail."** No valid evidence supports the number (fact `soc-seventy`).
  Nobody has shown most succeed either.
- **"People can only keep 150 relationships."** Redone, the sum gives anything from 2 to 520 (fact
  `soc-dunbar`).
- **"Gen Z wants…"** Evidence for generations is scant (fact `soc-generations`), and age, period and
  birth year can't be pulled apart. Ask the person. Decisions by age group can also break the law.
- **"Weak ties get you the job."** Moderately weak ones did best on LinkedIn (fact `soc-ties`). In
  less digital trades, close contacts did better.
- **An AI tool that explains a team from one person's account.** Ask it for two rival stories and
  the count that would separate them.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Few or no reports of trouble | A reward for zero, or a cost to the one who reports | `BLOCKER` | Rules 2 and 7 |
| A survey result | No response rate, or volunteers only | `GAP` | Rule 4 |
| "People here are…" | A trait offered with no count and no rival | `GAP` | Rule 2 |
| A policy by age or generation | Any | `GAP` | Ask the person; take legal advice |
| A famous study cited | No replication or date | `DRIFT` | Mistakes |

## Why

### Six lenses rather than one theory

- **The advice:** count first, and name rivals before you act.
- **The reason:** the first story told is usually about character, and it suggests a talking-to. The
  night shift needed a bonus removed.
- **What it costs:** an afternoon of counting and asking.
- **When to choose differently:** harassment, discrimination, threats or a person in distress go to
  HR, a lawyer or a clinician at once, not to a theory of norms.

### Famous studies, checked first

- **The reason:** several were damaged when others opened the records or ran them again. Asch's
  pressure and the pull of moderately weak ties held. Many first samples were American students, so
  expect other sizes in your place.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `soc-asch` | Asch, repeated | [Franzen, Mader, 2023](https://doi.org/10.1371/journal.pone.0294325) | "We find an average error rate of 33%" | 2026-12-29 | 2029-12-29 |
| `soc-response` | Phone response rates | [Pew Research Center, 2019](https://www.pewresearch.org/methods/2019/02/27/response-rates-in-telephone-surveys-have-resumed-their-decline/) | "response rates fell to 7% and 6%, respectively" | 2026-12-29 | 2027-12-29 |
| `soc-optin` | Volunteers online | [Pew Research Center, 2024](https://www.pewresearch.org/short-reads/2024/03/05/online-opt-in-polls-can-produce-misleading-results-especially-for-young-people-and-hispanic-adults/) | "12% of adults under 30 claimed" | 2026-12-29 | 2027-12-29 |
| `soc-mobility` | Friendship across class | [Chetty and others, 2022](https://doi.org/10.1038/s41586-022-04996-4) | "among the strongest predictors of upward income mobility identified to date" | 2026-12-29 | 2028-12-29 |
| `soc-rival` | And other explanations | [Chetty and others, 2022](https://doi.org/10.1038/s41586-022-04996-4) | "many alternative explanations for the correlation between EC and mobility" | 2026-12-29 | 2028-12-29 |
| `soc-drift` | Normal by repetition | [Columbia board, vol. 1, 2003](https://govinfo.library.unt.edu/caib/news/report/pdf/vol1/full/caib_report_volume1.pdf) | "Despite the design requirement that the External Tank" | 2026-12-29 | 2029-12-29 |
| `soc-safety` | What the term means | [Edmondson, 1999](https://doi.org/10.2307/2666999) | "the team is safe for interpersonal risk taking" | 2026-12-29 | 2029-12-29 |
| `soc-windows` | Policing disorder, 30 tests | [Braga and others, 2019](https://doi.org/10.1002/cl2.1050) | "aggressive order maintenance strategies did not" | 2026-12-29 | 2028-12-29 |
| `soc-prison` | Guards were instructed | [Le Texier, 2019](https://doi.org/10.31234/osf.io/mjhnp) | "the guards received precise instructions regarding the treatment of the prisoners" | 2026-12-29 | 2029-12-29 |
| `soc-milgram` | Milgram, all versions | [Haslam and others, 2014](https://doi.org/10.1371/journal.pone.0093927) | "overall rate 43.6%" | 2026-12-29 | 2029-12-29 |
| `soc-doubt` | Doubt raised obedience | [Perry and others, 2019](https://doi.org/10.1177/0190272519861952) | "subject skepticism inflated their obedience" | 2026-12-29 | 2029-12-29 |
| `soc-genovese` | The 38 witnesses | [Manning and others, 2007](https://doi.org/10.1037/0003-066X.62.6.555) | "there is no evidence for the presence of 38 witnesses" | 2026-12-29 | 2029-12-29 |
| `soc-cameras` | Someone usually helps | [Philpot and others, 2020](https://doi.org/10.1037/amp0000469) | "in 9 of 10 public conflicts, at least 1 bystander" | 2026-12-29 | 2029-12-29 |
| `soc-seventy` | No basis for 70% | [Hughes, 2011](https://doi.org/10.1080/14697017.2011.630506) | "there is no valid and reliable empirical evidence to support such a narrative" | 2026-12-29 | 2029-12-29 |
| `soc-dunbar` | No one number | [Lindenfors and others, 2021](https://doi.org/10.1098/rsbl.2021.0158) | "specifying any one number is futile" | 2026-12-29 | 2029-12-29 |
| `soc-generations` | Generations: scant evidence | [Rudolph and others, 2021](https://doi.org/10.1007/s10869-020-09715-2) | "at best, scant" | 2026-12-29 | 2028-12-29 |
| `soc-ties` | An inverted U | [Rajkumar and others, 2022](https://doi.org/10.1126/science.abl4476) | "an inverted U-shaped relationship between tie strength and job transmission" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| The studies, by DOI | What was tested; about half read as abstracts only | Copyrighted or CC BY, short quotes |
| Pew Research Center | How surveys go wrong | Copyrighted, short quotes |
| Columbia Accident Investigation Board | Drift | US government work |

Trust between Americans, neighborhood diversity and disorder policing are contested among scholars.
Give each side its best case when asked, and don't take a political one. The psychological safety
sample count is from Frazier and others (2017). The worked example is this module's own.
