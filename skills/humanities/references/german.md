# German

Read this for learning or using German: a plan for four semesters or their equal, word order,
gender, cases, tenses, writing to an Austrian or Swiss reader, exams, and checking German an AI tool
wrote.

`technical-german` takes manuals, drawings and machine labels. The level aimed at is B1, what four
college semesters reach with steady work, with B2 as a stretch.

## Rules

1. **Find the verb.** It's second in a statement, first in a yes/no question or an order, and last
   in a dependent clause (fact `ger-order`). What fills the first place is free. The verb's place
   isn't.
2. **Read to the last word before you translate.** In a main clause a separable prefix goes to the
   end: *Ich rufe dich morgen an* (fact `ger-prefix`). In a dependent clause it rejoins the verb:
   *wenn ich dich anrufe*.
3. **Learn each noun with its article and plural.** Some endings decide the gender, most only lean,
   and more than half of common nouns carry no reliable signal. The table below has the counts.
4. **For the nine two-way prepositions, ask whether the place changes.** *An, auf, hinter, in,
   neben, über, unter, vor, zwischen* take the accusative for a move to a place and the dative
   inside one: *Ich laufe im Park* is dative, though you're moving (fact `ger-twoway`).
5. **Choose the past tense by register, not by time.** The Perfekt mostly means the same as the
   simple past (fact `ger-perfekt`). Speech uses the Perfekt, the south even more, with *haben*,
   *sein* and the modals usually in the simple past.
6. **Use *würde* plus an infinitive for "would",** except *wäre, hätte, könnte, müsste, sollte,
   dürfte, möchte, wüsste*. The same forms are polite (fact `ger-would`). **Reported speech in news
   and formal writing uses another set, the Konjunktiv I** (fact `ger-reported`): *Sie sagt, sie sei
   krank*, she says she's ill, with no promise that it's true.
7. **Start with *Sie* for adults you don't know** and let the other person offer *du*. Where a
   company uses *du* with everyone, follow what you're given.
8. **Write by the 2024 rules.** An extended *zu* clause now needs its comma (fact `ger-comma`): *Er
   versucht, den Zug zu erreichen*. **No comma where *zu* belongs to the verb itself,** after *sein,
   haben, brauchen, scheinen* or *pflegen* (fact `ger-nocomma`): *Der Antrag ist bis Freitag
   einzureichen*. The rules describe the gender colon and star without adopting them (fact
   `ger-colon`).
9. **Write for the country.** Standard German in Switzerland has no ß (fact `ger-swiss`). Austria
   says *Jänner*, and Switzerland says *Velo*. Germany and Austria write 3,14 and 1.000. Swiss
   federal style keeps the comma for measurements, uses a point for money, and groups thousands with
   a space, not a point.
10. **Space the practice.** Spreading it beats cramming (fact `ger-spacing`). Test an old set each
    month before adding a new one.

| Ending, counted over 5,946 common nouns | Gender | How sure |
|---|---|---|
| -heit, -keit, -schaft, -tät; -ung; -ion | feminine | 100%; 98.9%; 94.7% |
| -ismus; -ling; -or | masculine | 100%; 94.4%; 91.9% |
| -chen (*Kuchen* and *Knochen* aren't diminutives) | neuter | 93.9% |
| -e; -er; -nis; -um; -el | f; m; n; n; m | 84%; 76%; 67%; 61%; 53% |

## Four semesters

| Semester | Learn | Why now |
|---|---|---|
| 1, to A1 | Verb second, questions, articles, accusative, modals, separable verbs, times and prices | Everything later hangs on the verb and the article |
| 2, to A2 | Dative, two-way prepositions, Perfekt, *weil, dass, wenn, als* | You can say what happened and why |
| 3, into B1 | Adjective endings, simple past for reading, relative clauses, *würde*, genitive | Endings need firm cases first |
| 4, to B1 | Passive, *zu* clauses, past subjunctive, noun-heavy style, exam tasks | The German of notices, contracts and manuals |

**A week:** four hours of class or a tutor, four 30-minute sessions of recall, two hours of easy
listening and reading, one page written and corrected, one conversation.

**How far it goes.** Germany's integration course gives 600 lesson units, about 450 clock hours
(fact `ger-units`), and 59% of its test takers reached B1 in early 2026 (fact `ger-pass`). Sixty
teaching weeks at 4 hours of class and 6 at home is 600 hours, of which 240 are taught: B1 is fair,
B2 isn't. The US State Department's 36 weeks (fact `ger-weeks`) is full-time training to a
professional level, not an evening learner's clock.

## Mistakes

| Mistake | Fix |
|---|---|
| *Heute ich gehe…* | *Heute gehe ich…* |
| *…weil ich habe keine Zeit* in writing | *…weil ich keine Zeit habe* |
| *Ich bin kalt* | *Mir ist kalt* |
| *Ich habe gegangen* | *Ich bin gegangen*: *sein* for a change of place or state |
| *wenn* for one past event | *als* |
| *halb acht* read as half past eight | It's half past seven |

- **False friends that cost money or fingers:** *aktuell* is current, *eventuell* possibly,
  *bekommen* to get, *Gift* poison, *Billion* a trillion, *Milliarde* a billion, and *übersehen* to
  overlook, never to oversee.
- **"German gender is random," and "there's a rule for every noun."** Both are wrong. The endings
  cover 44% of common nouns and are right on about 85% of those.
- **What to check in an AI tool's German:** a switch between *du*, *ihr* and *Sie* in one letter; ß
  or *Januar* for a Swiss or Austrian reader; the gender of loanwords and new compounds; a missing
  comma before a *zu* clause, or one added where rule 8 forbids it; *in 2026* in formal text for
  *2026* or *im Jahr 2026*; and a grammar rule with no source. Models also judge dialect writers
  worse (fact `ger-dialect`), so don't let one grade people by their German.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A letter or notice in German | Mixed *du* and *Sie*, or the wrong country's spelling | `GAP` | Rules 7 and 9 |
| Anything legal, medical or for safety | No qualified German reader | `BLOCKER` | Get one before it goes out |
| A study plan | Nouns without articles, or no spaced review | `DRIFT` | Rules 3 and 10 |
| An exam booked | The office's own list of accepted certificates wasn't read | `GAP` | Ask the office first |

## Why

### The article with every noun

- **The advice:** learn *der Tisch, die Tische*, never *Tisch*.
- **The reason:** the endings of adjectives, pronouns and cases all hang on the gender. A guess is
  repeated through the sentence. Textbooks often list strong and weak endings side by side as
  equals: -en is offered as a sign of masculine, and -en nouns are 73% neuter, because infinitives
  used as nouns are.
- **What it costs:** slower lists in the first month.
- **When to choose differently:** for -ung, -heit, -keit, -schaft and -tät, trust the ending and
  spend the time on the rest.

### B1 as the goal

- **The reason:** the hours don't reach further for most people, and a plan that promises fluency is
  dropped. The integration course's learners live in Germany and still only 59% of those tested got
  there.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ger-order` | Verb last in a dependent clause | [Grimm Grammar, word order](https://coerll.utexas.edu/gg/gr/con_06.html) | "The finite verb of the dependent clause will be in the clause-final position." | 2026-12-29 | 2029-12-29 |
| `ger-prefix` | The prefix goes to the end | [Grimm Grammar, separable verbs](https://coerll.utexas.edu/gg/gr/v_04.html) | "the separable prefix of the separable prefix verb goes to the very end of the declarative sentence" | 2026-12-29 | 2029-12-29 |
| `ger-twoway` | Dative without a change of place | [Grimm Grammar, two-way prepositions](https://coerll.utexas.edu/gg/gr/cas_09.html) | "They take the dative when there is either no movement, or when the movement remains within one place" | 2026-12-29 | 2029-12-29 |
| `ger-perfekt` | Two tenses, one meaning | [Grimm Grammar, conversational past](https://coerll.utexas.edu/gg/gr/vcp_01.html) | "In German the Perfekt, for the most part, has the same meaning as the Simple Past" | 2026-12-29 | 2029-12-29 |
| `ger-would` | What the subjunctive is for | [Grimm Grammar, subjunctive](https://coerll.utexas.edu/gg/gr/vsub_01.html) | "used for hypothetical statements (if, what if, if only...), politeness (especially with modal verbs), and reported, indirect speech" | 2026-12-29 | 2029-12-29 |
| `ger-nocomma` | No comma when *zu* is part of the verb | [Council for German Orthography, 2024 rules](https://www.mk.niedersachsen.de/download/133486/Regeln_und_Woerterverzeichnis_Aktualisierte_Fassung_des_amtlichen_Regelwerks_entsprechend_den_Empfehlungen_des_Rats_fuer_deutsche_Rechtschreibung_2024.pdf) | "Der Regel ist zu folgen." | 2026-12-29 | 2028-12-29 |
| `ger-reported` | Reported speech | [Grimm Grammar, subjunctive](https://coerll.utexas.edu/gg/gr/vsub_01.html) | "Konjunktiv I can be used in the present tense or in the past" | 2026-12-29 | 2029-12-29 |
| `ger-comma` | The comma is required | [Council for German Orthography, 2024 changes](https://www.rechtschreibrat.com/media/dokumente_allgemein/rdr_regelwerk_2024_%C3%A4nderungen.pdf) | "Die Obligatorik der Kommatierung ersetzt die Fakultativität" | 2026-12-29 | 2027-12-29 |
| `ger-colon` | Not part of core spelling | [Council for German Orthography, 2024 changes](https://www.rechtschreibrat.com/media/dokumente_allgemein/rdr_regelwerk_2024_%C3%A4nderungen.pdf) | "Diese Wortbinnenzeichen gehören nicht zum Kernbestand der deutschen Orthografie." | 2026-12-29 | 2027-12-29 |
| `ger-swiss` | Always ss | [Swiss Federal Chancellery, spelling guide, 2017](https://kr-geschaefte.zug.ch/dokumente/11186/3468-2-17179_Beilage1-Leitfaden-Bund.pdf) | "Anstelle des Eszett wird immer Doppel-s geschrieben" | 2026-12-29 | 2028-12-29 |
| `ger-spacing` | Spacing works in classrooms | [Mawson and Kang, 2025](https://pubmed.ncbi.nlm.nih.gov/40564553/) | "a moderate effect in favor of distributed over massed practice" | 2026-12-29 | 2028-12-29 |
| `ger-units` | 600 lesson units | [BAMF, integration course](https://www.bamf.de/EN/Themen/Integration/ZugewanderteTeilnehmende/Integrationskurse/InhaltAblauf/inhaltablauf-node.html) | "The general integration course takes up a total of 600 lesson units" | 2026-12-29 | 2027-12-29 |
| `ger-pass` | 59% reached B1 | [BAMF, figures for early 2026](https://www.bamf.de/DE/Themen/Statistik/Integrationskurszahlen/integrationskurszahlen-node.html) | "betrug im ersten Halbjahr 2026 insgesamt 59,0 Prozent" | 2026-12-29 | 2027-07-31 |
| `ger-weeks` | 36 weeks, full time | [GAO-17-318, 2017](https://www.gao.gov/assets/gao-17-318.pdf) | "difficult world languages require 36 weeks" | 2026-12-29 | 2028-12-29 |
| `ger-dialect` | Models judge dialect | [Bui and others, 2025](https://arxiv.org/abs/2509.13835) | "all evaluated LLMs exhibit significant dialect naming and dialect usage bias" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Grimm Grammar, University of Texas | Grammar | CC BY 4.0 |
| Council for German Orthography; Swiss Federal Chancellery | Spelling and numbers | Official texts, short quotes |
| BAMF and GAO | How long it takes | Official; the GAO report is US government work |
| [german-nouns](https://github.com/gambolputty/german-nouns) (German Wiktionary) and [FrequencyWords](https://github.com/hermitdave/FrequencyWords) | The endings, counted for this module | CC BY-SA data; only totals are given here |
| The two studies | Practice and bias | CC BY; arXiv |

The gender figures count dictionary entries, compounds included, not how often you meet a word. A
lesson unit's 45 minutes is from memory. The order of the semesters, the weekly plan, the list of
common mistakes and the checks on AI German are this module's own judgment: no benchmark for
Austrian or Swiss German was found. The Goethe-Institut's site couldn't be read, so its hours aren't
given. Exam fees weren't confirmed: ask the test center.
