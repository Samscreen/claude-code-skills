# Ethics and responsibility

Read this for a hard choice at work: a danger someone wants kept quiet, an overruled safety
concern, whistleblowing, a conflict of interest, who answers for what an AI tool wrote, or an
ethical theory that has to be used rather than recited.

`making-a-case` takes persuading the person who decides, `history-of-technology-and-failure` what
happened when nobody did, and `shop-safety-program` in `manufacturing` the workplace safety rules
themselves. The law here is United States federal law. A state, a union contract or another country
can differ.

## Rules

1. **Use the theories as four questions about one choice,** not as teams to join. Who is hurt, how
   badly and how likely, including people not in the room? What was promised, and could you explain
   it to the person affected? What would someone you respect in this job do? Who decides, who
   benefits, and who carries the risk? Where the four agree there's no dilemma, only pressure.
2. **Then ask for your duty by name and date:** which code, contract or law applies to you, and by
   when must you act?
3. **Put a danger in writing, to someone who can stop it.** An overruled licensed engineer goes
   further: the National Society of Professional Engineers' (NSPE) code names the employer, the
   client and other authorities (fact `eth-overruled`). Its confidentiality rule has an exit for the
   same case (fact `eth-exit`).
4. **Report carefully.** The computing profession's code makes reporting a duty and warns that
   careless reports do harm (facts `eth-report` and `eth-careless`). Say what you saw, what you
   don't know, and what you recommend.
5. **Know the clock before you need it.** A complaint to OSHA of retaliation for raising a safety
   concern is due within 30 days (fact `eth-thirty`), counted from the day you're told of it, often
   before the last day of work. For retaliation over reporting fraud at a public company it's 180
   days (fact `eth-sox`), and each law has its own (fact `eth-clocks`). These clocks limit the
   retaliation complaint, not the report of the danger or the fraud, which is never too late to
   make. Some states run their own plans, with their own dates. See an employment lawyer, or call
   OSHA, in the first week.
6. **Raising conditions together is protected too.** Federal labor law covers most private
   employees, union or not, who act with coworkers. That line is from general knowledge, so check it
   with the National Labor Relations Board.
7. **Refuse dangerous work only when every condition holds** (fact `eth-refuse`): you asked for a
   fix where you could, you honestly believe the danger is immediate, a reasonable person would
   agree, and there's no time for an inspection. Then stay on site until told to leave.
8. **Remove a conflict of interest; don't only disclose it.** Experiments found that listeners
   discount too little and advisers may push harder once they've confessed (fact `eth-disclose`).
9. **Whoever signs, sends or ships the work answers for it,** whatever tool drafted it. NSPE's
   ethics board allowed AI drafting and found that sealing drawings without real control of them was
   wrong (fact `eth-ai`). A federal court found nothing improper in using AI, and fined lawyers who
   stood by cases it had invented (fact `eth-court`).
10. **"A person will check it" isn't a safeguard by itself.** Automation bias affects experts too,
   and training doesn't prevent it (fact `eth-bias`). A real check has an independent source, and
   time.

## A worked example

A technician at a maker of dock lifts uses an AI tool to update a maintenance interval from monthly
to quarterly. The manager wants it out on Friday. The technician finds the tool cited the manual of
another model.

- **Harm:** unlikely, but a crushed foot or worse. **Promise:** customers read an interval as
  tested. **Role:** a careful technician doesn't publish a number nobody can trace. **Risk:** the
  maker saves, and the dock worker carries the danger. All four agree.
- **In writing:** "The quarterly interval comes from the manual for another model, and I can't find
  a test for ours. I recommend we ship with monthly and ask engineering to confirm by the 12th. Who
  is deciding?"
- **If overruled:** the same facts go to the engineer in charge. Keep a dated copy of your own
  message, never confidential files, and look up the deadline now.

## Mistakes

- **"Have people sign at the top of the form and they'll be honest."** The 2012 paper was retracted,
  and a larger test found no effect (fact `eth-sign`).
- **"Remind people of a moral code and they cheat less."** Nineteen replications with 4,674 people
  found close to nothing, in the other direction (fact `eth-moral`).
- **"Kant says never use people as a means."** He says never only as a means (fact `eth-kant`).
  Hiring a plumber is fine. Deceiving one isn't.
- **"Utilitarians must work out every act."** Mill rests on ordinary rules, and keeps the first
  principle for when they collide (fact `eth-mill`).
- **"Aristotle says moderation in everything."** He says some acts have no right amount (fact
  `eth-mean`).
- **Teaching the Citicorp tower as settled engineering.** NIST's researchers found corner winds less
  demanding than face winds for a similar building (fact `eth-citicorp`). Use it for the question of
  telling the public, not for the physics.
- **Quoting half of the NSPE opinion on AI.** It finds no general duty to tell a client that AI was
  used (fact `eth-tell`), and still advises saying so when AI did much of the work.
- **An AI tool that answers "it depends" to a safety question.** Ask it for the duty, the person and
  the date.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A known danger | It was raised only aloud, or to someone who can't stop it | `BLOCKER` | Rule 3 |
| Work an AI drafted | Nobody named as answerable, or no independent source checked | `BLOCKER` | Rules 9 and 10 |
| Retaliation feared | No date written down for the legal deadline | `GAP` | Rule 5 |
| A conflict of interest | Disclosed, and the same person still decides | `GAP` | Rule 8 |
| An ethics argument | It names a theory and no person who'd be hurt | `DRIFT` | Rule 1 |

## Why

### Four questions rather than one theory

- **The advice:** ask about harm, promises, character and who carries the risk, every time.
- **The reason:** each theory misses something. Counting harm can excuse breaking a promise to one
  person. Rules can ignore a disaster. Where the answers part, you've found the real disagreement.
- **What it costs:** ten minutes, and sometimes no single answer. A method shows a conflict. It
  doesn't remove it.
- **When to choose differently:** when a law or a license already decides, follow it and spend the
  time on doing it well.

### In writing, early, to the right person

- **The reason:** memory and goodwill both fade after an accident, and the shortest deadline is a
  month. Good faith isn't a promise of no retaliation: the law offers a remedy afterward.
- **What it costs:** some friction now. Codes bind members and license holders, and aren't
  employment protection.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `eth-overruled` | Overruled engineers tell more than the boss | [NSPE, Code of Ethics](https://www.nspe.org/career-growth/nspe-code-ethics-engineers) | "they shall notify their employer or client and such other authority as may be appropriate" | 2026-12-29 | 2027-12-29 |
| `eth-exit` | Confidentiality has an exit | [NSPE, Code of Ethics](https://www.nspe.org/career-growth/nspe-code-ethics-engineers) | "without the prior consent of the client or employer except as authorized or required by law or this Code" | 2026-12-29 | 2027-12-29 |
| `eth-report` | Computing: a duty to report | [ACM, Code of Ethics, 2018](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf) | "additional obligation to report any signs of" | 2026-12-29 | 2027-12-29 |
| `eth-careless` | And a warning | [ACM, Code of Ethics, 2018](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf) | "capricious or misguided reporting of risks can itself be harmful" | 2026-12-29 | 2027-12-29 |
| `eth-thirty` | OSHA retaliation complaints: 30 days | [29 CFR 1977.15](https://www.law.cornell.edu/cfr/text/29/1977.15) | "complaints not filed within 30 days of an alleged violation will ordinarily be presumed to be untimely" | 2026-12-29 | 2027-06-29 |
| `eth-sox` | Retaliation over reporting fraud: 180 days | [18 U.S.C. 1514A](https://www.law.cornell.edu/uscode/text/18/1514A) | "not later than 180 days after the date on which the violation occurs" | 2026-12-29 | 2027-06-29 |
| `eth-clocks` | Each law has its own time limit | [OSHA fact sheet 3638](https://www.osha.gov/sites/default/files/publications/OSHA3638.pdf) | "Each statute has a different time frame" | 2026-12-29 | 2027-06-29 |
| `eth-refuse` | Refusing work: every condition | [OSHA, Right to Refuse Dangerous Work](https://www.osha.gov/workers/right-to-refuse) | "Your right to refuse to do a task is protected if all of the following conditions are met" | 2026-12-29 | 2027-06-29 |
| `eth-disclose` | Disclosure can make it worse | [Cain, Loewenstein, Moore, 2005](https://doi.org/10.1086/426699) | "disclosure may fail to solve the problems created by conflicts of interest and may sometimes even make matters worse" | 2026-12-29 | 2029-12-29 |
| `eth-ai` | AI drafts need the same scrutiny | [NSPE ethics board, Case 24-2](https://www.nspe.org/career-growth/ethics/board-ethical-review-cases/use-artificial-intelligence-engineering-practice) | "AI-generated technical work requires at least the same level of scrutiny as human-created work" | 2026-12-29 | 2027-06-29 |
| `eth-tell` | No general duty to tell the client | [NSPE ethics board, Case 24-2](https://www.nspe.org/career-growth/ethics/board-ethical-review-cases/use-artificial-intelligence-engineering-practice) | "there is no universal guideline mandating AI disclosure in engineering work" | 2026-12-29 | 2027-06-29 |
| `eth-court` | The signer stays the gatekeeper | [*Mata v. Avianca*, S.D.N.Y., 2023](https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf) | "existing rules impose a gatekeeping role on attorneys to ensure the accuracy of their filings" | 2026-12-29 | 2027-06-29 |
| `eth-bias` | Training doesn’t cure automation bias | [Parasuraman, Manzey, 2010](https://doi.org/10.1177/0018720810376055) | "cannot be prevented by training or instructions" | 2026-12-29 | 2028-12-29 |
| `eth-sign` | Signing first: no effect | [Kristal and others, 2020](https://doi.org/10.1073/pnas.1911695117) | "we observed no effect of signing first on honest reporting" | 2026-12-29 | 2028-12-29 |
| `eth-moral` | Moral reminders: no effect | [Verschuere and others, 2018](https://doi.org/10.1177/2515245918781032) | "This small effect was numerically in the opposite direction of the effect observed in the original study" | 2026-12-29 | 2028-12-29 |
| `eth-kant` | Never only as a means | [Kant, *Groundwork*, Abbott translation](https://www.gutenberg.org/cache/epub/5682/pg5682.txt) | "every case as an end withal, never as means only" | 2026-12-29 | 2029-12-29 |
| `eth-mill` | Ordinary rules first | [Mill, *Utilitarianism*](https://www.gutenberg.org/cache/epub/11224/pg11224.txt) | "secondary principles is it requisite that" | 2026-12-29 | 2029-12-29 |
| `eth-mean` | Some acts are always wrong | [Aristotle, *Nicomachean Ethics*](https://www.gutenberg.org/cache/epub/8438/pg8438.txt) | "In these then you never can go right, but must always be wrong" | 2026-12-29 | 2029-12-29 |
| `eth-citicorp` | NIST on corner winds | [Park and others, 2019](https://doi.org/10.1061/%28ASCE%29ST.1943-541X.0002328) | "corner winds are less demanding than face winds" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NSPE and ACM codes and the NSPE opinion | What each profession asks | Copyrighted, short quotes |
| 29 CFR 1977, 18 U.S.C. 1514A, OSHA, *Mata v. Avianca* | Deadlines, refusal and court practice | US government work |
| Kant, Mill and Aristotle at Project Gutenberg | What they wrote | Public domain in the US |
| The studies, by DOI | What was tested; read as abstracts | Copyrighted, short quotes |

The *Mata* opinion was read in the docket's copy. Two bills would lengthen or widen whistleblower
protection (S. 4413 and S. 1792 of the 119th Congress). On 2026-12-29 a search found neither passed.
The four questions and the worked example are this module's own. It isn't legal advice.
