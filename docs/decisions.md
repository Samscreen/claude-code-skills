# Decisions

Append-only. Supersede by adding a new entry that points at the old one; never edit history.

From 2026-11-16, a release is one line in the entry of the change it ships, not an entry of its
own. Entries before 2026-10-16, and the release-only entries since, are on the `archive` branch;
the last section lists each that still stands or is cited.

## 2026-12-30: hands-on trades, structures, and names that get mixed up

- **Asked, by the owner (2026-12-30):** "keep going on engineering and application issues, include the 5s and lean stuff"; and "do a deep
  dive into wht we have and are missing, and start at the bottom".
- **A map came first.** 114 things people in a fabrication shop have to know, from a first day to a specialist engineer, were checked
  against the skills. The engineer's rows were 72% covered and a new hire's 41%, so the work starts with the new hire.
- **One new skill, `hands-on-trades`, with nine modules.** Homes considered: `manufacturing`, whose router is full and which speaks to
  whoever plans the job; `math-and-science-basics`, which holds the sums behind a reading; and `shop-safety-program`, which holds the
  program and its forms, not the steps at the machine.
- **The listing budget goes from 27 skills to 28.** At about 6,700 characters the listing fits Claude Code's 8,000.
- **Seven more modules.** `precision-measurement-and-flaw-detection` in `manufacturing`; `product-design-and-process-choice`,
  `trusses-frames-and-structures`, `stress-and-deflection` and `platforms-racks-and-lifting-frames` in
  `mechanical-and-electrical-engineering`; `time-and-uptime-terms` and `lean-and-quality-acronyms` in `process-improvement`. Homes considered
  for the last two: `manufacturing-terms`, which looks one term up, and the modules that do the work, which are full.
- **Two independent reviews of every hands-on and structures module, not one.** On the first three, safe work, rigging and forklifts, the
  first review found 24 faults that could hurt someone, and the second still found 13, some of them brought in by the fixes. The usual kinds:
  a warning after the step where it bites, a check that a wrong part passes, and words that can be read as the dangerous thing. Every one
  is fixed.
- **Reviewers were asked to walk each job as a tired beginner,** once in full and once on the bold words alone. That found more than checking
  figures did.
- **The glossary's 508 new terms were sampled by a fresh reviewer:** of 80 drawn at random, one misled and seven had a small fault. The first
  two samples, of earlier drafts, had 25% and 15% faults.
- **Twenty questions put to fresh sessions,** one each. The first twelve sent two on doing a job, topping up a truck battery and freeing a
  crashed mill, to `manufacturing`, so both descriptions now say who plans and who does. Asked again, both opened the right skill.
- **No rigger, welder, machinist, engineer or safety professional has read these modules.** Each says so, and says who must sign.
- **Left out, and said so:** the ironworker, and state and Canadian safety rules.
- **Reused under another license:** none.
- **Released as 0.1.104.**

## 2026-12-30: lean, basic math and science, and links between modules

- **Asked, by the owner (2026-12-29 and 30):** to know "lean, sigma, 5s, etc" and use it "when i am making procedures"; to build
  "high-school level understanding of math, science" ourselves and up; and "You could add relationships to all with a weight."
- **Two skills of eleven modules, and six more modules for using engineering.** Homes considered: `manufacturing` for the lean modules, but its router and modules are full, and
  someone improving an office wouldn't look there; `optimization-and-scheduling` plans work and doesn't improve it.
  `mechanical-and-electrical-engineering` and `data` start above the basics, and a student's question isn't about a machine.
- **The listing budget goes from 25 skills to 27.** At about 7,000 characters the listing fits the 8,000 that Claude Code gives it on a
  model with a 200,000-token context.
- **What a model already knows, it isn't taught.** Two sizes of model were given school, first-year and graduate exams first. Both did
  well on the sums and badly on naming a source, so these modules carry sources, limits, safety lines and current rules.
- **One list holds every link, `docs/module-links.jsonl`,** and each skill's page is written from it. Before, modules named each other
  about 1,400 times, nearly two thirds one way only, and few said what to read first. A link has one of three weights: read first,
  usually needed together, see also. A module has at most three and six of the first two, so a session isn't sent to
  open everything.
  Homes considered for the links: each router, held to 20,000 characters, and each module, held to 16,000. Neither had room.
- **A fault found in one draft was looked for everywhere.** A reviewer found a new module that let someone reach into a drive after
  lockout without waiting for its charge to drain. Eight shipped places had the same gap.
- **Independent reviews recomputed the figures and opened the sources.** The findings are fixed.
- **Twelve questions put to fresh sessions,** one each: ten opened the right new skill. One, on heat in a wire, opened the engineering
  skill, and one, on bleach mixed with vinegar, was answered well without one.
- **The links were tried before they shipped.** Fourteen questions that each span two modules went to fresh sessions twice, with the
  pages and without, and the modules an expert would open were written down first. With the pages, sessions opened 25 of 28; without,
  22 of 28, at the same cost. One run each is a small trial: it shows no harm and a likely gain. A first try was thrown out, because its
  copy without the pages still pointed to them.
- **All eight sessions that used a page searched it for one line.** So a module's entry is one long line, a search returns all of it,
  and the pages are exempt from the wrap rule and held to 20,000 characters.
- **Reused under another license:** none.
- **Released as 0.1.103.**

## 2026-12-29: the missing basics, a crushing and screening skill, and equations with sources

- **Asked, by the owner (2026-12-29):** "fill in missing basic stuff"; "everything you find or discover, if i ask, you should be able
  to field an equation, theorem, theory, something, and source it"; "industry standards and rules should be fine, but if i dig deep,
  they should also hold trueth"; and that overlap between subjects be kept in mind, asking before adding more.
- **Thirteen modules, from a gap report.** We compared the skills with the published outlines of the licensing exams for engineers and
  with degree programs in mineral processing. Homes considered: eight of the thirteen fit skills already here. The five on rock and
  bulk material didn't: `manufacturing` makes the screen and doesn't run the plant, so they're a new skill, `crushing-and-screening`.
- **The listing budget goes from 24 skills to 25.** At 5,973 characters the listing fits Claude Code's 8,000 for a 200,000-token model.
- **Every equation says what it rests on:** derived, tested, a standard's choice, or habit. An empirical rule can ship if it says
  so, and says where it stops. One entry holds each idea, with the modules that use it, so nothing is filed twice.
- **Checking shipped rules against their own equations found faults,** and they're fixed here; the changelog lists them. Most came
  from a figure copied from a later author, or a limit left off.
- **A second look at 90 equations picked at random** found 2 wrong and 33 with a small fault, such as a symbol left undefined.
  The same faults were then looked for in every entry and fixed.
- **OpenStax isn't quoted.** Its pages bar AI tools from taking in its books without written permission, so the drafts that leaned
  on it now cite other open sources. ASTM and ISO text is treated the same way.
- **Independent reviews recomputed the figures and opened the sources** of all thirteen modules. The findings are fixed.
- **Ten questions put to fresh sessions,** one each: eight opened a right skill. Two, on bleach mixed with drain cleaner and on a
  drive's rated hours, were answered well without one.
- **Left out, and said so:** civil and soils, mining methods and blasting, flotation, chemical process design, and heating and cooling
  of buildings.
- **Reused under another license:** none.
- **Released as 0.1.102.**

## 2026-12-29: an audio and acoustics skill, built on the engineering modules

- **Asked, by the owner (2026-12-29):** "i want you to add a few more things to your masters degree level of expertise: audio
  engineer, acoustics engineer, and anything related (as a lesser expert for now)", then "make sure that overlapping expertise and
  backgrounds and prerequisites are accounted for and used, and built upon, not remade".
- **Nine modules, one new skill.** Six are at about fifth-year level and three at a working level. Homes considered:
  `mechanical-and-electrical-engineering` already holds twenty modules about machines, and someone asking about a mix, a
  podcast or an echo wouldn't look there; `humanities` listens to recordings and doesn't make them; `optical-discs` holds the disc.
- **Built on, not remade.** Before writing, we listed what the shipped modules already teach. Springs and mounts stay in
  `dynamics-and-vibration`, spectra and shields in `controls-and-signals`, waves in `differential-equations`, circuits in
  `electronics`, the hearing program in `machine-safety`, and releases and listening for pleasure in `music-and-recordings`. Each new
  module names what it starts from, and five older ones now point here.
- **The listing budget goes from 23 skills to 24.** The rule stays: a new kind of situation gets a skill, new coverage a module. At
  5,724 characters the listing fits Claude Code's 8,000 for a 200,000-token model.
- **They hold what a current model gets wrong,** as with the last eighteen: we put problems to two models first, and left out what
  both answered well.
- **Independent reviews recomputed the figures, ran the code and opened the sources.** They found 17 blockers, all fixed. Some could
  have hurt someone or broken something: a noise sum that passed 120 dBA for five minutes, panels hung with nothing about falls,
  sprinklers or exits, hearing loss told to wait a day, a tube amplifier run with no loudspeaker, and bridging that overloads one.
  Others were wrong: legal radio microphones called illegal, licensed library music called unlicensed, and a filter figure given
  without its sample rate.
- **Ten questions put to fresh sessions,** one each: eight opened the right skill. One named no record, so the session asked which,
  and sudden hearing loss was answered safely without a skill.
- **Released as 0.1.101.**
- **Not done:** no acoustics engineer, audio engineer, audiologist, hygienist or lawyer has reviewed these. The standards that are
  sold, such as IEC 60268-16, ISO 3744, ISO 9613-2, AES48, ITU-R BS.1770-5's text and the 2026 ATSC A/85, weren't read, and the
  modules say so. Nothing was measured with a microphone in a real room.
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, Windows and Linux, a home or a company.

## 2026-12-29: a module on saved assistants, from four Gemini instruction files

- **Asked, by the owner (2026-12-29),** with four files attached: "these were made for gemini gems, see if there is any value in them,
  take that and update accordingly then remove files."
- **One module, `saved-assistants`, in `agent-engineering`.** Homes considered: `goals-and-requests` is about one request, typed once;
  `skill-builder` about a skill with modules and tests; `agent-context-files` about a code repository. None said what to write in a
  Gem, a project or a Copilot agent, or that two of those kinds are ending.
- **Kept from the files:** a fixed order of parts, set apart from each other; two or three worked examples; exact words for "not in
  the files"; naming the file behind each claim; treating what's pasted in as material; and asking first when nothing was attached.
- **Left out, as wrong or unsupported:** that skipping a heading level makes a model hallucinate (no study found); that tags or a
  "do not reveal" line give security (OWASP says otherwise); answering from the files alone as a rule for every assistant; and an
  "elite expert" role as a way to get right answers.
- **An independent review found three blockers, all fixed:** "copy it out before it goes" was too late for most readers, the
  template told an email drafter to answer from the files alone, and one pointer led to a page that doesn't hold the answer.
  Four questions put to fresh sessions each opened the right module.
- **Released as 0.1.100.**
- **Not done:** the template wasn't run in each product. The two papers were read in their abstracts only.
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, Windows and Linux, a home or a company.

## 2026-12-29: graduate-level computer science, statistics, machine design and electronics

- **Asked, by the owner (2026-12-29),** about being an expert "with a bachelor's degree or masters degree, so like 500 level classes
  (and all prerequisites)", then: "yes, build all four groups in that order and release. but make sure you have the relevant math,
  systems, thermodynamics, heat transfer/energy transfer data, etc as prerequisites to go along with them. as well as technical
  writing, lab/experiment/procedure method as well for testing and proving".
- **Eighteen modules, one new skill.** Homes considered: `coding` is about writing in a language, `architecture` about a design's
  shape, `performance` about speed and `testing` about checks; none answers whether a problem can be solved, a protocol is safe or
  a board will survive, so `computer-science` holds those eight. The rest had homes: seven in
  `mechanical-and-electrical-engineering`, one each in `data`, `research-and-decisions` and `house-style`.
- **The listing budget goes from 22 skills to 23.** The rule stays: a new kind of situation gets a skill, new coverage a module. At
  5,474 characters the listing is shorter than before, and fits Claude Code's 8,000 for a 200,000-token model.
- **They hold what a current model gets wrong.** We put graduate questions to two models first. Most sums came out right, so the
  modules leave out what a textbook holds and keep what was missed: current versions and rules, vendors' behavior, figures from
  memory, and methods used where they don't hold.
- **Six independent reviews, one per group, recomputed the numbers, ran the code and read the sources.** They made 219 findings, 36 of
  them blockers, and all but a few points of wording led to a change. Some could have hurt someone: a safety nut taken
  as protection under a raised load, a crack's life counted from a size smaller than the crack found, a weld's loss of strength
  given for the wrong strength, random order with no check that each run is safe, and a debugger warning that forgot
  machine controls. Others would have given a confident wrong answer: a grouping rule that creates a difference where there's
  none, a noise limit that threw away real signal, and a model checker's sample taken as proof.
- **Sixteen questions put to fresh sessions,** one each: 14 opened the right skill, and two were answered correctly without one. An
  earlier run was thrown out, because a fault in our script showed every session all sixteen.
- **Where two modules disagreed,** the older one changed: the damage sum in `statics-and-strength`, the number of people in
  `shop-quality`'s gauge study, and the restarts in `applied-mathematics`.
- **Released as 0.1.99.**
- **Not done:** no licensed engineer, statistician or professor has reviewed these. Lean, Rocq, Dafny, P, Quint, KLEE and Verus weren't
  run, nor code on a graphics card. Standards that are sold, such as BS 7910, ISO 281, AGMA 2101, the gauge standards and the current
  aluminum manual, weren't read; the modules say so and send the reader to them. Rules on seals, brakes, rubber and
  ceramics rest on general knowledge.
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, Windows and Linux, a home or a company.

## 2026-12-29: engineering at about fifth-year level, and a humanities skill

- **Asked, by the owner (2026-12-29):** "lets look at the electrical and mechanical engineering and those skills. we need college level
  calc 400 level", with trigonometry, ordinary and partial differential equations, heat transfer, thermodynamics, kinematics and
  statics; then "make sure enginering skills also are about 500 level here, and fill in humanities", with sociology, four semesters
  of German and one of triathlon.
- **Nine engineering modules join `mechanical-and-electrical-engineering`.** Homes considered: `manufacturing` says how a part is made
  and `data` how to read a small sample; neither works out whether a frame holds or a motor stalls.
- **Eight humanities modules make a new skill in the `personal` plugin.** Homes considered: `human-factors` is about one job's habits,
  `research-and-decisions` about whether a claim is true, `house-style` about how a page reads, and `optical-discs` about copying a
  disc, not listening to it.
- **They hold method, not a textbook.** We first gave current models 34 problems. They solve textbook ones already, so each
  module says which method fits, where it stops, what's commonly wrong, and a second way to check, with worked numbers solved twice.
- **An independent reviewer recomputed about 100 engineering numbers and nearly all agreed.** The rest led to changes, two of which
  could have hurt someone: a weld-life program that ignored rare overloads and answered "forever", and a fault-current shortcut
  that left out the motors. Six quotes didn't support their sentence and were replaced or reworded.
- **Another read the humanities as a German translator, a sports doctor, a historian and a librarian,** and made some 25 findings. The
  gravest were in triathlon: chest pain in the water led to "get out" and no emergency call, and an example gave a next distance to
  someone with a tight chest. Others: a rule that would have marked lethal German signs as minor, a comma rule with no exception, and
  two lessons that said the opposite of the report they cited. A few wording points were left.
- **Eight questions put to fresh sessions** opened the right skill each time, and the answers used what it holds.
- **Released as 0.1.98,** with the schematics modules and the `agent-harness` lesson in the entry below.
- **Not done:** no licensed engineer, doctor, lawyer, coach or native speaker of German has reviewed these. Several studies were read as
  abstracts, and some publishers refuse automated reading, so those quotes were matched against the copy read that day.
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, Windows and Linux, a home or a company.

## 2026-12-29: a skill for machine schematics and faults, and room for 22 skills

- **Asked, by the owner (2026-12-29):** "do you know how to read schematics? you need for like 4 different skills for this". Built as
  four modules of one new skill, `mechanical-and-electrical-engineering`, since a real question usually spans two of them.
- **Homes considered:** `manufacturing` holds part drawings, upkeep and lockout, and its router already lists 28 modules;
  `operations` holds the office side of a machine's network. Neither loads for "the machine won't start, and here is its print".
- **The listing budget goes from 20 skills to 22.** The rule stays: a new kind of situation gets a skill, new coverage a module. At
  5,720 characters it still fits Claude Code's 8,000 for a 200,000-token model. The second place is for a humanities skill the
  owner asked for the same day. No other check changed, and no mutation run was made for one constant.
- **An independent reviewer read all four before release** and made 32 findings. All but one,
  a matter of judgment, led to a change. Two could have hurt someone: nothing said a drive
  stays charged after lockout, and the hydraulic rule released the pressure before blocking the load. Others were a relay contact
  that reads open and is fine, power poles read as closed contacts, and a clamp example that dropped the part. Two quotes didn't
  support the sentence that cited them.
- **Left out, and said so in the modules:** the text of NFPA 79, NFPA 70E, IEC 60204-1, IEC 60617, ISO 1219 and ISA-5.1, which is sold.
  No working electrician or fluid-power technician has reviewed them.
- **`agent-harness` gains a lesson of ours:** helpers that shared a folder, and one that deleted "everything but mine".
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, Windows and Linux, a home or a company.

## 2026-12-28: any AI can use the skills, and the scripts' own faults fixed

- **Asked, by the owner (2026-12-28):** "make sure in the readme file you either give clear instructions for a claude, and also
  non-claude llm, to be able to use these or install plugins", so that "if someoe just googles it, or another llm sees it they can
  use it"; a page from Felix Rieseberg's advice on ambitious goals, where "his ideas could be cautioned", with the test run here;
  and "as many specialized agents as needed" on these repositories.
- **The README holds the instructions, not a new file.** Homes considered: `docs/installing.md` has the long version, but a search or
  an AI lands on the README; `llms.txt` is for a documentation site, needs keeping in step, and the README's tables already link
  every skill, whose own table links every module.
- **Tried:** the Linux commands, the PowerShell unpacking (in PowerShell 7 on Linux) and the `npx skills` installer, each in an empty
  home folder: 20 of 20 skills. Trying them caught a missing `mkdir`. The whole Windows block, and uploads to ChatGPT and
  Gemini, haven't been tried.
- **Then three fresh sessions of a small model got only the README's address.** Two had a question and opened three or four files,
  the right one among them, and gave the answer that file holds. The third looked for steps for four kinds of user, and what it
  couldn't find was added: Claude's menus, and a model with no internet.
- **`goals-and-requests` is a module of `agent-engineering`.** Homes considered: `ai-running-costs` is about what's spent,
  `agent-context-files` about standing instructions, and `specialist-reviews` about a second session. None says how to word one
  request.
- **Two predictions of ours were wrong,** and the module says what happened instead: we expected the impossible goal to bring at least
  one faked or overclaimed result, and it brought none; and we expected a modest goal to stop at its number, and it went past it.
- **The faults in the scripts were found by a reviewer with the `code` and `tests` cards,** each reproduced before it was fixed, and
  each new test fails on the old code. The reviewer broke the tested code 22 ways and the tests noticed 21.
- **A mutation run did harm once.** A broken copy of the install hook ignored the test's folder and replaced the skills installed on
  the machine running it. They were restored from the signed release, the hook's tests now have a home folder of their own, and
  `agent-written-tests` says to do that first.
- **That run's result:** mutmut 3.8.1 made 807 breaks in `content.py`, `text.py` and the hook. The tests noticed 673, 8 timed out,
  13 were in a function those tests don't call, and 113 went unnoticed. We read most of the 113, not all. Those seen mostly change a
  spelling, a message or a time limit. Three gaps mattered and are now tested: a file after a picture going unread, how a file's
  encoding is told, and what's passed to `gh`. Some remain in how the hook reads a damaged attestation, and the run wasn't repeated.
- **Left for a change of its own:** the standard's scripts have the same Windows printing fault, and the standard changes only by
  proposal.
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, Windows and Linux, a home or a company. Released as 0.1.97.

## 2026-12-28: specialist reviewers, and safety papers to start from

- **Asked, by the owner (2026-12-28):** specialist reviewers for language, looks, technical content, private against public, rules and
  safety, "and add more as needed"; then "make as many specialized agents as needed", with "but we need to be able to direct and know
  first".
- **Built:** `specialist-reviews` in `agent-engineering`, with 26 cards and one brief in its assets, and two sets of draft papers in
  `manufacturing`'s assets: `lockout/` and `safety-forms/`.
- **Cards and a brief, not 26 agent definitions.** A definition works in one tool, and each description takes space in every session.
  Any tool that can open a second chat can use a card. A definition can be added later for one that's used every day.
- **Homes considered:** `ai-code-review` covers one reviewer on pull requests and `review-loops` two sessions over many rounds, and
  both are near their size limit. The forms aren't modules because nobody reads a form to decide something: the two safety pages point
  to them.
- **Tested before it was written up:** 24 planted mistakes, 50 reviews, in the module's Why. Freshness costs nothing for plain
  language; without the house rules or the figures a reviewer misses about half of what those rules decide.
- **Then used:** nine reviewers over ten repositories. Their findings changed the cards: compare a setting with the screen it feeds,
  open every download, compare a model's numbers with the source, ask what a browser sends by itself, and what a scanner skips.
- **What the reviewers had right about this repository, checked at each source before the change:** the kerf row was backwards; a
  firewall rollback that wouldn't load on top of the live rules; events that stay empty without a setting; an encrypted database's
  backup without its key; and a softer wear plate that needs more preheat.
- **Changed in the checks:** `private-name` reads names written with underscores, and reads `.vale/`; the catalog check fails when the
  three plugins' versions differ.
  mutmut 3.8.1 on the two changed functions, `words` and `_check_catalog`: 216 mutants, 214 killed and 2 survived, both a different
  spelling of UTF-8 that a test here can't see.
- **Not tested:** no safety professional, engineer or welding inspector has read the forms or the pages. Every form says DRAFT and who
  must check it. Nothing here was run on Windows or on a domain controller.
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, Windows and Linux, a home or a company. Quotes were found again at their
  sources the same day. The 2025 text of AWS D1.1 wasn't read: the 48-hour row says which edition it comes from. Released as 0.1.96.

## 2026-12-28: ten research results taken in, ten new modules

- **Asked, by the owner (2026-12-28):** the results of R69, R71 to R75, R79 and R82 to R84, attached.
- **Taken in:** of 262 claims checked, 188 were verified, 41 were contradicted or corrected in whole or part, and 33 couldn't be
  verified or weren't used, and aren't stated as fact. 46 more rows are gaps the reports left, filled from a source or a run here.
  Each run's table, in `research/runs/2026-12-28-*`, says which.
- **What the reports had wrong, where it matters most:** crusher and screen parts carry a 15% tariff until the end of 2027, not 50%;
  Canada has two lists of US steel, at 25% and 50%; the data loader took `Infinity` and `1E+5` as prices; a web page can say "saved"
  when the save failed; Defender lifts a PC's isolation by itself after seven days; and going from 8 rejects in 50 to 2 in 50 isn't
  proof of a change.
- **Built:** `work-instructions`, `stock-and-material-planning`, `shop-safety-program`, `quoting-and-selling`,
  `everyday-process-settings`, `data-intake`, `small-data-statistics`, `python-web-apps`, `from-request-to-tool` and
  `endpoint-protection-and-response`, by five separate sessions, and each reviewed whole by this one.
- **Homes considered:** each was `planned` in the roadmap as a module of the skill it's in, since the listing budget holds no 21st
  skill. The nearest modules, named in each session's report, were at their size limit or cover another question. The ten run files
  go where every result goes.
- **Left out:** a tested reader for whole workbooks, since the module's few lines cover the case and a script needs upkeep.
- **Research prompts:** the nine left were brought up to date, and R85, on holes, threads, milling and flux-core, asks what R83 couldn't
  reach. Its home is `research/prompts/`, where every prompt goes.
- **Nine skills' descriptions were reworded** so the listing stays within its 5,200 characters with the new subjects in it.
- **Not tested:** nothing ran on Windows, in Excel or against a Microsoft tenant; no weld or cut was made; and no safety
  professional, customs broker, lawyer or accountant has read the modules on their subjects. The modules send the
  reader to one where it matters.
- **A date people retype into another program shows both forms,** also from the owner the same day: "for some erp systems they need
  the numbers". One row in `tool-families` and one in `default-look`.
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, Windows and Linux, a home or a company; every quote that a program can
  open found again at its source the same day. Six separate reviews, asked for by the owner, read the release: language, looks,
  technical facts, private against public, the rules, and OSHA safety. Their findings were checked at source before anything
  changed. They caught a missing 50% duty on listed Canadian goods, a tie-down rule that gave a chain hooked to the load its full
  strength instead of half, trades missing from OSHA's reporting list, and a line that let a reader reset a tripped breaker once
  before finding out why (29 CFR 1910.334(b)(2)).
- **Routing, tested with `--triggers`:** 81 of 95 requests did as expected. Of six of the other 14 asked again, two opened the page,
  and four searched a skill's files for the line they needed and answered. The test counts only a page opened whole.
- **No mutation run:** nothing under `src/skillcheck/core/` changed. Released as 0.1.95.

## 2026-12-28: one ready-made look for public projects

- **Asked, by the owner:** "in public apps/repos we should also have a consistent format, text,
  font, size, colors, style, etc. these should be efficient, easy to read and use, and use common
  fonts and such that everyone will have by default" (2026-12-28).
- **Built:** `visual-design`'s `default-look`, with `look.css` and `sample.html` in the skill's
  assets. Homes considered: `visual-theme` is how tokens are built, and `type-and-fonts` and
  `dark-mode` how to choose; none hands over a finished set, and the last two are at their size
  limit. `design-systems` is how to keep many screens alike.
- **Plain CSS, not a token file with a build:** one target, and a person can read it whole. A test
  keeps the module's table, the stylesheet, the sample and this repository's own pictures the same,
  and measures each color pair.
- **Neutral on purpose.** An organization with its own look uses that; nobody's brand is here.
- **The date and number forms** are for American English, and the module says to use the reader's
  locale otherwise.
- **Checked:** in Chromium on Linux: light, dark, 360 pixels wide and forced colors, which found
  dates breaking over four lines and wrapped buttons touching. Not seen on Windows, on macOS or in
  another browser.
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, either system, a person or a company;
  three facts read at their makers' pages the same day; eight trigger questions, five that should
  load it. Released as 0.1.94.

## 2026-12-28: a module on several in-house tools working as one set

- **Asked, by the owner:** "how do 1) make them follow standards from day 1 ... 2) fit in with eachother and talk to eachother and no
  overlap", and "if we need to create a seperate repo ... so all other can call on that and not all rebuild with different rules"
  (2026-12-28). The skill covered one program and one repository, and nothing covered a family of small ones.
- **Built:** `architecture`'s `tool-families`. Homes considered: `architecture-and-design` is one program's inside and at its size limit;
  `repo-structure` is one repository's layout; the standard's *Cross-repository contracts* covers how two repositories agree, not who
  should own what, and changes to it go on their own.
- **Built from** Fowler on shared databases and on one word with two meanings, Backstage's catalog, Team Topologies, DORA, Sandi Metz, the
  Design Tokens group, GitHub and pip, each quote found on its page the same day; and from mapping the owner's own programs by reading
  their code. The owner kept that map private: "the general data on what to do can be public".
- **Our own judgment, not a source's:** the order for lining up tools, sharing code on the third need, and the table of what to share how.
- **Two web programs were also timed.** Three of the four general lessons were in the skills already: send `Cache-Control`, don't
  block an async route, and test at full size. The fourth is new, in `wall-displays` rule 10: a page left open kept its old styles
  after an upgrade, because it fetched only values.
- **Reviewed** by `docs/authoring-a-skill.md`: any AI tool, either system, a person or a company; no company detail. The description
  drops GraphQL and versioning to stay within the listing's budget; the router's rows still name both. All 8
  routing requests went where they should, once each, in Claude Code. Released as 0.1.93.

## 2026-12-28: two rules for `performance`, from trying it on two programs

- **Asked, by the owner:** "add both to the skill and release public and private" (2026-12-28), after the skill was tried on two of the
  owner's programs. It led to what was slow in both. It had no rule for two of the things found.
- **Test at full size:** a time-left estimate re-added its past timings at every step, and took most of the processor time. The first
  part of the job ran quickest, so a short test shows less of it. Three runs of each version, alternated, on Linux: 24.6 s became
  8.3 s, with the same output. In `performance-and-concurrency`, rule 1 and a section of its own.
- **Write finished work out:** a program held every finished file in memory until the last one was done. Killed with six reported done,
  it left six empty files; with the setting that needed the wait turned off, the six were whole. In `resource-budgets`, rule 6, a point
  under *Use RAM on purpose* and an audit row.
- **Both modules were at their size limit.** What went is said elsewhere in the skill: nginx's defaults and the size of Electron and
  Tauri, each in its own module, and the audit row that repeated the rule on the GIL. The note on Java's `Map.copyOf` and the pointer
  to the size-limit package went as the least used.
- **Reviewed** by `docs/authoring-a-skill.md`: our own measurements, marked as ours and as Linux. Neither rule depends on an AI tool or
  an operating system. Not measured on Windows. One trigger question was added for each module. Released as 0.1.92.

## 2026-12-28: Standard v0.53.1: two stale rows, and a test count that took skipped tests for run

- **Asked, by the owner:** "yes, correct the standard and include it in the next release" (2026-12-28), of the Rust row, the PowerShell
  row and the test-count template. They're F175, the rows, and F176, applied on their own.
- **Rust:** 1.101.0, from the stable channel manifest and the release post. `rust-coding` had the same stale version, and is corrected.
- **PowerShell:** 7.7.0 was released on 2026-11-10 and 7.7.1 on 2026-12-08, by its release pages. Microsoft's lifecycle page still calls
  it a preview and gives no end date, so 2028-11-14 comes from that page's rule, that a release ends with its .NET, and .NET 11's end.
  The advice doesn't change: 7.6 is the LTS, and both end the same day.
- **The template:** a suite that skipped every test passed its completion guard. Fixed here and in `git-workflows` in 0.1.90, but
  without a test. One now runs all three copies of the guard: this repository's, the one `git-workflows` ships and the standard's.
- **Looked for more:** the table's other version rows, Python, .NET, Node.js and Go, against their release dates: none is stale.
- **A patch version,** since no phase, dimension or report field changed. Released as 0.1.91.

## 2026-12-28: both skills repositories checked against their own rules, and each other

- **Asked, by the owner:** "again recursively check youserve in both places against your own standards/rules/findings, etc. then improve
  yourself what you can and update all research requirements" (2026-12-28), and, to be clear, both the public and the private one,
  with the owner's other repositories to read for ideas.
- **How:** five read-only reviews: the software modules, the shop modules, this repository's rules against its checks, the private
  repository, and the two side by side. Each finding was checked in place before it was fixed. One was wrong: the 184 facts with no
  quote a program can search all say they were checked by hand, but for 4, now quoted.
- **The worst of it was here:** rules that said a check enforced them, where the check let the fault through. Each one is planted in a
  test that failed before its fix. The same fault was in the workflow `git-workflows` ships, and is fixed there. It's also in the
  standard's own template, and waits for the standard's next change.
- **Company answers in public research:** nine files of research runs held one company's own answers. The words are out of the current
  files and stay in the history, by the rule against rewriting it. They were of low sensitivity. The private record has the list.
- **A new rule tried on the other repository before release:** "every document is linked" would have failed the private one 72 times,
  though its index pages name each file. A name in an index now counts, as a link does. It was found by running the unreleased
  checks there, which is now a line of the release steps in `CONTRIBUTING.md`.
- **Names withheld:** nine more private repositories. One, `audit-reports`, isn't: these records have named it since October, the owner's
  own words among them.
- **Research:** R79 to R84 written; nineteen prompts wait. R69 to R78 and the parts left of R62 and R67 are version 2, for sources
  anyone can open.
- **Homes considered** for the new tests: each went into its rule's own test file. `test_research_is_general.py` is new, since no other
  test reads research runs.
- **Left for the owner:** two lines of the steward's *Merging* that disagree with practice, which only the owner merges.
- **The mutation run** took the check functions this changed: 393 of 425 planted faults were caught. Tests added for the rest catch 14
  more, the pages agents read among them, and a second run of three functions agreed. The other 18 change nothing a test could see,
  such as another spelling of UTF-8.
- Released as 0.1.90.

## 2026-12-28: the README represents the company, and is the model for the others

- **Asked, by the owner:** "this needs to represent the company, show competence, show we know what we are doing, be nice, be pretty,
  be correct, be technical when needed, and be a standard by which all other of our readmes and public facing documents should be,
  especially from a polish perspective" (2026-12-28).
- **Built:** the README again, and `project-front-page` in `house-style`, with a template. Homes considered for the rules:
  `markdown-format`, which owns the section order and keeps it; `writing-style`, which owns the words; `documentation`, which starts
  past the README. None is about how the page looks or what it claims.
- **Samscreen is named on the page,** by those words, with what its public website says it makes. Its logo and colors aren't used:
  they're in the private repository, and putting them here is the owner's to say.
- **One picture,** of a real request and the target its module gives, in light, dark and phone versions. A test fails when the module
  it names, the figure or the source changes, or when a link on the page leads nowhere.
- **"Written for", not "work in",** for the other AI tools: most have been tried little or not at all.
- **Checked:** every relative link and section link on the 378 Markdown pages, 5,558 links, none broken. Seven of seven requests
  reached the new module. Released as 0.1.89.

## 2026-12-28: after a fix, look for its relatives

- **Asked, by the owner:** "i feel that you fix and then test for, and revert test for, things you already done specifically. do you
  include these tests to look for similar errors, or errors in  the same family?" (2026-12-28).
- **Found:** the standard had the rule ("A fix to one instance is followed by a sweep for its shape"), and neither the `testing` nor
  the `coding` skill did, nor this repository's per-task checklist. So sessions here followed it at times and not always.
- **Built:** `bug-families`, a rule in both routers and a line in the checklist. Homes considered for the module: `test-gates`,
  `test-strategy` and `flaky-tests`, each within 800 characters of the 16,000 limit.
- **Tried on today's own fixes:** two router rows had promised topics their modules didn't hold. A search over all 219 rows flagged
  63; the likeliest 43 were read by hand, and none was a fault. A first version of the search had found nothing, and missed both known
  errors when run on the old text. It isn't kept as a check: too many false alarms.
- **Routing, tried once:** six of seven requests did as they should, the owner's own question among them. The seventh, about a third
  null check, stopped at `coding`, whose rule names the module. `test-gates` kept seven of its eight.
- **Not changed:** the standard, which already says it. Released as 0.1.88.

## 2026-12-28: every document checked against the repository, and rewritten where a reader needed it

- **Asked, by the owner:** "review all document ion on both repos. update. and make it look pretty with graphs, charts, images",
  "accurate to now and our plans for the future", "very informative and LLM friendly to read" (2026-12-28).
- **Checked:** a separate session compared every document with the code, the records and GitHub's settings. It found 17 places out of
  date, corrected here except the steward's two, which are in its merge rules and so are the owner's: it names two checks as not yet
  required that are, and its own review date.
- **Charts tried and dropped:** four charts of module counts and growth were built, and the owner said "those charts make no sense but
  look nice", and that pictures "need to show relevent data that makese sense". They're gone, with their code. A picture stays here only
  where it answers a reader's question: how a request finds a module, how a fact stays true, how a change reaches each copy, how
  research becomes a rule.
- **A new page, `docs/installing.md`.** Homes considered: the README, which it had made too long to find anything in;
  `CONTRIBUTING.md`, which is for people changing the skills; and `docs/withdrawing-a-skill.md`, which covers removal.
- **Not checked:** the Windows commands, and any tool but Claude Code. Released as 0.1.87.

## 2026-12-28: Standard v0.53.0: a job that keeps a repository current

- **Asked, by the owner:** "yes", to adding the "keeping current" section to the setup-and-audit standard, releasing it and
  updating the private repository (2026-12-28). It's F174, applied on its own.
- **Built from:** R05, R21, R21b and R24, each claim used checked again on 2026-12-28; their tables say which held.
- **Where it lives:** a module of `project-bootstrap-and-audit`, `references/keeping-current.md`, not a section of the standard
  file. That file is 418,000 characters and every audit would carry a job most don't run. Homes considered and rejected:
  dimension 8, which rates a setup and doesn't sweep; `supply-chain-security`, which covers installing and verifying;
  `releases-and-versions`, which is about a project's own versions.
- **What changed in the checks:** the skill carrying the standard may now hold modules beside its own files, so this one's facts
  are rechecked weekly like any other's, and its trigger tests run.
- **A minor version,** because it adds a job. No phase, dimension or report field changed; the self-check's `job` takes one new name.
- **Tried blind:** a fresh session ran the job on a made-up repository with thirteen planted faults. It found all of them and a
  broken build nobody had planted, changed nothing and stopped at the list. It also reported fourteen faults in the instructions,
  the worst a field that calls Node.js 14 to 20 maintained. Fixed here but for two in `--outdated`: it doesn't mark an npm package
  its author deprecated, or date an action's release.
- **Routing:** seven of nine requests did as they should, twice. The two that missed ran in a folder with no project to sweep: one
  loaded this skill and stopped, and one, on deprecated calls, went to `coding`. The blind trial's similar request reached it.
- **Mutation-tested:** the two functions changed. No mutant of a changed line survived; sixteen in older lines did, and two new
  tests close those that mattered, such as a job with no steps and a skill with no modules ahead of one that has them.
- **Not run:** the .NET and PowerShell commands rest on Microsoft's pages, and nothing here ran on Windows.
- **Found by checking:** the standard's own *Language toolchains* is behind on two rows, Rust and PowerShell. That's a change to
  the standard's text of its own, so it's put to the owner, not made here.

## 2026-12-28: a longer run on the example drive goes into `optical-discs`

- **What came:** the owner sent the record of a long test on the drive and damaged disc the module already describes. It was counted
  here from the ripper's own records, not from the run's summary.
- **What changed:** C2 is no longer `unknown` in the profile; the speed request has five settings behind it; the
  12-try figures are kept, with the longer run beside them; and the damaged-disc list says to try a CTDB repair before hours of re-reads.
- **What it doesn't show:** any other drive or disc, C2 to the exact sample, or a clean track read with C2.
- **Left out:** the disc's name, checksums, times, the computer, and the program that ran the test. Released as 0.1.85.

## 2026-12-27 — R61 to R68 taken in: seven new modules, and two brought up to date

- **Asked, by the owner (2026-12-27):** the eight results, attached. Of R67: "is needing to be split into 2 rounds, i am running 1
  now", so its first three questions are in, and the rest go out as R67b.
- **Taken in:** of 218 claims checked, 160 were verified, 30 were contradicted in whole or part, and 28 couldn't be verified,
  weren't checked or belong elsewhere, and aren't stated as fact. 73 more rows are gaps the reports left, filled from a source or a
  run here. Each run's table says which.
- **What the reports had wrong, where it matters most:** Hypertherm's XPR has MTConnect, but off and sold as a kit; Gentoo and
  NetBSD still refuse AI-made work, and QEMU limits it; Gemini's cache prices were the last generation's; Windows 11 Home doesn't
  require signed file sharing; and an app's old mail permission still reaches every mailbox until it's removed in Entra ID.
- **Built:** `ai-running-costs`, `machine-data`, `mixed-windows-linux`, `microsoft-365-automation`, `load-testing`,
  `linux-app-shipping` and `keeping-a-fork`, each by a separate session, and reviewed whole by this one. R68 went into
  `skills-across-tools` and `agent-context-files`, which already held its subject.
- **Homes considered:** each was `planned` in the roadmap as a module of the skill it's in, since the listing budget holds no
  21st skill. `mixed-windows-linux` stays apart from `windows-and-linux`, which is about code that runs on both.
- **Not tested:** nothing ran on Windows, a dual-boot PC, a real shop machine or a Microsoft 365 tenant. Each module says what ran.
- **`gh skill install` from the repository wasn't tried here:** it needs an interface these sessions may not use. It worked from a
  local copy, and the README says it's a preview.
- **Routing, tested with `--triggers`:** 57 of 63 requests did as expected over the seven new modules. Three opened another skill,
  of which `security` and `performance` hold the answer asked for. Three opened the right skill and answered without the module.
  `mixed-windows-linux`'s row was reworded to the problems people describe: again 7 of its 9 did as expected, so that gained nothing measurable.
- **Ten more prompts, R62b, R67b, R67c and R69 to R75,** of four questions each: R67 had six and was too much for one run. The skills were
  searched for about thirty subjects. Eight new modules are `planned` for subjects with few or no lines, or, as with
  Qt, spread over many modules with no home. **Homes considered:** `research/prompts/`, where every prompt goes.
- **Released as 0.1.84.**

## 2026-12-27 — Skills for any AI tool, on Windows 11 and Linux, at home and at work

- **Asked, by the owner (2026-12-27):** "Make sure we are looking at home and work, windows 11 and Linux for interoperability and
  compatiblity or differe types of rules. Also, similarly all the skills should have a check that they can be used llm agnostic,
  not just for Claude alone."
- **Any AI tool, checked:** `skillcheck`'s new `any-agent` rule holds every skill but the standard's to two things. Its router opens
  with one shared line, and a name only Claude has, such as `AskUserQuestion` or `/mnt/skills`, stands in a paragraph that says
  whose it is. The standard's skill is left out: it changes only on its own, and its `other-tools.md` maps its own features.
- **The opening line changed.** It named Claude's Read tool because that had tested better (35 of 70 against 27, the 2026-11-25
  entry). The new one says "open the module file" and "read it". On the same 56 requests in Claude Code, 48 did as expected with
  the old line, and 47 in each of two runs with the new one: no difference worth keeping a tool's name for.
- **Tried in other tools:** Codex, Gemini CLI, Copilot's command line and opencode each listed all 20 skills. Given a skill's page, an
  open 9-billion-parameter model opened the right module in 8 of 9 requests, and a 4-billion one named it in 5 of 12. The smaller chose the right skill
  from the list in 11 of 36, so a small local model needs the skill named. **Not tried:** Cursor, Antigravity, a hosted model from
  another maker, and Windows.
- **Windows and Linux, home and work, reviewed:** nothing mechanical can tell whether a module's advice changes between them, so the
  authoring review asks, and seven routers say it. `windows-and-linux` holds what the subjects share. The review found one defect:
  a LibreOffice command that kept its profile in `/tmp`.
- **Homes considered for the two modules:** `configuration`, `python-packaging` and `windows-app-shipping` each hold a part of
  `windows-and-linux`, are full or are for one system. `skill-builder` is full, and about writing a skill, not carrying one between tools.
- **Eight research prompts, R61 to R68,** each asking for both systems, both places and any AI tool. **Homes considered:**
  `research/prompts/` is where every prompt goes. Two are new subjects this request opened: R67 and R68.
- **The mutation run,** as the 2026-11-16 entry sets it up: on the new `any_agent.py`, 97 mutants, 84 killed and 13 survived. Six
  were gaps, such as a paragraph after one that passes, and three new tests kill them. The other seven change nothing a test
  could see, such as UTF-8 spelled another way. In `checks.py`, `check_repository` alone changed: all 179 of its mutants were killed.
- **Released as 0.1.83.**

## 2026-12-27 — R57 to R60 taken in, and performance becomes a skill of its own

- **Asked, by the owner (2026-12-27):** the four results, attached; then "if all looks good then do a new full release of public
  and private if needed", with "a full document review on the readme and such things that are user facing, make sure up to date".
- **Taken in:** of 92 claims checked, 62 were verified, 21 were contradicted in whole or part, and 9 couldn't be verified
  and aren't used. 44 more rows are gaps the reports left, filled from a source or a run here. Each run's table says which.
- **The new skill:** the entry below said the performance modules would move once `coding`'s `SKILL.md` ran out of room, and it
  had none for four more rows. Its requests ("why is this slow") also stand apart from writing code. `slow-dependencies`,
  `telemetry-setup` and `complexity-and-duplication` stay in `coding`: they are about calls between services, and about code people read.
- **It's the 20th skill,** and the listing budget holds 20. The next subject has to be a module, or two skills have to merge.
- **Built:** each module by a separate session, and reviewed whole by this one, which reran two of the measurements: an `if` in a C
  loop, 12.5 ms and 1.5 ms with `-fno-trapping-math`, with the same answer. It added the caveat for programs that trap
  floating-point errors, and lowered live updates over plain HTTP from `BLOCKER` to `GAP`, since one open tab works.
- **Measured here, on a 4-core Linux machine:** each "we" and "our" in the modules.
- **Routing, tested with `--triggers`:** the move had broken it. Questions on asyncio tasks and Go contexts still opened `coding`, which no
  longer held the answer. `coding` now names what moved, and the new skill's description and rows name threads and async tasks. Over all
  ten modules, 82 of 87 requests did as expected, four modules having last run before the final wording. Three reached the skill without
  opening the module, one opened only `coding`, and one near miss read a module it didn't need.
- **Not tested:** nothing ran on Windows, and no graphics chip was used. The PowerShell was parsed, not run.
- **The document review:** every claim, link and command in the README was checked. Its skill table held up to 180 words a row,
  repeated on each skill's own page, so each row is now one line and a link. The issue form, the security policy and the guides
  to authoring, testing and withdrawing a skill needed no change.
- **What's still missing:** the skills were searched for about fifty subjects their users' projects touch. Five had nothing, or a few passing
  lines: `linux-app-shipping`, `keeping-a-fork`, `load-testing`, `ai-running-costs` and `microsoft-365-automation`. Each is `planned` in
  the roadmap, as a module of an existing skill, and has no prompt yet.
- **Homes considered:** a run has one place, `research/runs/`. The four subjects have their own requests, and every module near them
  is within a few hundred characters of its limit.

## 2026-12-27 — R54 to R56 taken in: three performance modules, and four prompts

- **Taken in:** the owner ran R54, R55 and R56 and attached them. Of 92 claims checked, 62 were verified, 17 were contradicted in
  whole or part, and 13 couldn't be verified. Each run's table says which, and 29 more rows are gaps filled from a source.
- **Built:** `using-every-core`, `resource-budgets` and `optimizing-with-agents`, each by a separate session and reviewed whole by
  this one, which changed the cache example (one huge result emptied it) and a severity the standard's words don't allow.
- **Measured here, on a 4-core Linux machine:** each "we" in the modules. For `benchmarking`, bench-node 0.15.0's t-test was given
  the same function three times in one process, in five runs: 10 of 10 comparisons came out significant, by 3 to 24%. The
  module therefore recommends one version per process, not the t-test the builder had picked.
- **Not tested:** nothing ran on Windows. Commands for it come from Microsoft's pages.
- **Where they went:** `coding`, whose description already says "performance". Its `SKILL.md` had room after nineteen rows were
  shortened. It has none for four more, so when R57 to R60 are built, the performance modules move to a skill of their own.
- **Prompts R57 to R60:** what the three runs didn't reach, and web page speed, which no module covers. Each asks six questions
  instead of ten, since about half of R54's and R55's went unanswered.
- **Homes considered:** a run and a prompt each have one place, `research/runs/` and `research/prompts/`. `performance-and-concurrency`
  is full, so three subjects with their own requests became three modules.

## 2026-12-27 — Three performance modules planned, with their research prompts

- **Asked, by the owner (2026-12-27):** whether anything here covers performance beyond install size, "running ram size, cpu
  require, bandwidth, but also from a multicore optimization", since "we are coding with llm, so we can spend the time to
  optimize like no human could"; then "yes, and if anything else makes sense to roll into this as well do that too".
- **What was there:** `performance-and-concurrency`, `benchmarking` and `caching`. None says how to divide heavy work over
  cores, how many workers to run, or how to limit memory, size, startup, idle use or bandwidth.
- **Planned:** `using-every-core` (R54), `resource-budgets` (R55) and `optimizing-with-agents` (R56). The third is the owner's own
  point made into a module: agents make trying versions cheap, so the cost moves to proving that the answers still match.
- **Rolled in:** vector code, graphics cards, databases that already run in parallel, old and small PCs, and comparing
  benchmark runs in Node.js and on the JVM, which `benchmarking` marks "Not researched".
- **Homes considered:** `performance-and-concurrency` is 12 characters under the 16,000-character limit, and the other two answer other
  questions. The prompts go in `research/prompts/`, where every prompt goes.
- **To settle when they're built:** `coding`'s `SKILL.md` is close to its 20,000-character limit, so three more rows need
  shorter ones elsewhere, or the performance modules need a skill of their own.

## 2026-12-26 — R52 and R53 taken in: a reporting copy, staying up, and business phones

- **Asked, by the owner (2026-12-26):** "give me the research prompts", then both results attached. `research/README.md` says
  how a result is taken in.
- **Built:** in `data`, `reporting-copy` from R52; in `operations`, `staying-up` and `business-phones` from R53. Each passed
  the authoring review and was read whole, before it landed, by a session that hadn't drafted it.
- **R53 made two modules, not one,** because 911, alarm and elevator lines are asked about on their own, by people with no
  outage, and a wrong answer there can cost a life.
- **Homes considered:** `epicor-kinetic`, `epicor-data-and-reports`, `sql-craftsman`, `networking-security`, `shop-floor-network` and
  `backup-and-recovery`. Each is near its size limit or answers another kind of request; `shop-floor-network` keeps its short
  911 section and points to the new one. The runs have one place, `research/runs/`.
- **What the reports had wrong** is in each run's table. The main ones:
  - A Teams phone system in survivable mode doesn't reach 911 unless its voice routing has a pattern for it. R53 said only
    that the location is missing.
  - 933 isn't a test number for Teams on Direct Routing.
  - Retiring copper wire needs no notice to customers, but ending the phone service on it does.
  - An older phone system comes under the 911 rules once its core is upgraded.
  - Epicor's 100-row limit is on business objects, not on saved queries.
  - A row count alone doesn't prove a read is complete: in our test a lost row and a kept deleted one left the count equal.
- **Not verified,** and said in the modules or tables: nothing in `reporting-copy` ran against Kinetic or SQL Server, and its
  license, paging and scope facts rest on a users' forum; the current fire alarm and elevator codes are behind a paywall, so
  those rows come from states' pages and one free amendment; and carriers' prices, which change, aren't quoted.
- **No mutation run:** `src/skillcheck/core/` hasn't changed since 0.1.79. **Trigger tests** are run by hand only, and weren't.
- **Released as 0.1.80.**

## 2026-12-26 — The library checked against its own rules, by five reviewers

- **Asked, by the owner (2026-12-26):** "do another recursive check on youself and make sure you and all modules, skills,
  etc, are up to your own standards".
- **How:** five reviewers who hadn't written the text each took a part: manufacturing; operations and Epicor; optical
  discs; this repository's rules, scripts and documents; and the private companion. Each finding was checked at its
  source, or reproduced, before a change. The rest of the skills weren't read again this time.
- **All 3,332 fact quotes were fetched again:** none had left its source. 118 pages wouldn't open for a script. Each
  apparent loss was our own reader's fault: a compressed answer, a robot check or a PDF sent as a page. The reader now
  tells those apart.
- **What it says about our reviews:** the errors that mattered had passed a review and a quote check, because the quote was
  right and the advice around it wasn't. Two were found only by running the command: a disc check that compared nothing,
  and a quote check that passed a value with its minus sign cut off.
- **The mutation rule says what was already done:** a run before each release, unless `src/skillcheck/core/` is unchanged
  since the last one. Seven entries here recorded that and the rule didn't.
- **Not taken:** renaming the repository in `RESULT-FOR` lines, since prompts already sent carry the old name; and Vale
  3.33.2, released today, which waits out the three days.
- **Two research prompts added,** R52 (a reporting copy of business data) and R53 (staying up through outages).
  **Homes considered:** `research/prompts/` is where every prompt goes.
- **The mutation run,** as the 2026-11-16 entry sets it up, on the one changed file, `facts.py`:
  454 mutants, 425 killed and 29 survived. Two were in the new code, where a test matched part of an error
  message instead of all of it, and four read a file that isn't UTF-8, which no test did: all six now have a
  test. The other 23 are of the kinds that entry records, such as UTF-8 spelled another way.
- **Released as 0.1.79.**

## 2026-12-26 — `AGENTS.md` says where a merge ships

- **Found by the re-check of 2026-12-26:** "A merge ships" is true of an account that added this repository, and not of
  an organization's copy, which moves only when its own catalog's pins do. Who may merge doesn't change.
- **Merged on the owner's word (2026-12-26),** "yes, merge both", since the line is in the merge rules.

## 2026-12-26 — `optical-discs` can study a drive nobody has documented

- **Asked, by the owner (2026-12-26):** keep the method of a finished drive study, because "what if we need to do this
  again on the same drive, or more importantly, on a different one. we want to know the methodology and testing and
  what they did". They had also asked to keep how each file helped, without its name.
- **Built:** `drive-study`, with the order to work in, the files, the risk levels and the mistakes; `compare_reads.py`; and
  `--watch` in `drive_baseline.py`, for the study's first open question.
- **Our own error, fixed:** two quiet modes had been filed as one, because they declared the same speed and matched in reads
  of five seconds. Whole rips showed them apart. The new rule is to compare settings on the job that matters.
- **Checked:** the study's figures were recomputed from its data, and each outside fact was found again at its source. The
  baseline script read the drive's recorded replies and named all 36 features. The comparison script rebuilt a right copy
  from three wrong FLAC files made for the test. `--watch` ran on Linux 6.8 in QEMU, as an ordinary user, but on no real
  drive yet.
- **Left out:** the raw logs, times of use, the disc's checksums, commands known only from the maker's program, counts from
  older records that could be searched for, and whose drive it was. The owner keeps those privately.
- **Homes considered:** `drive-profiles`, which would have gone over the 16,000-character limit; `optical-drives`, with
  3,500 characters of room; and `testing`'s `acceptance-runs`, about a person's test runs, not how to learn a device.
- **Released as 0.1.78.** No mutation run: nothing under `src/skillcheck/core/` changed.

## 2026-12-26 — Shop machines, document search, and a damaged disc read two ways

- **Asked, by the owner (2026-12-26):** take in the research results R46 to R51 and get "everything completely up to date".
  R49 to R51 shipped earlier; this takes in R46, R47 and R48, and the owner's new test of their drive.
- **Built:** `document-search` in `data`, with a tested script; `machine-upkeep`, `machine-safety` and `buying-machines`
  in `manufacturing`. The three reports are filed with their verification tables.
- **Two safety errors in R46, kept out:** it quoted a 2003 OSHA memo as the 2004 letter that withdrew it, so it had
  laser guards on press brakes ruled out; and it gave a peak noise reading as an average.
- **Advice of ours that a test proved wrong:** `audio-cd-ripping` said to re-read slower and to trust agreeing reads.
  On one damaged disc in one drive, each speed was right for one track and wrong for the other, and one second
  of audio came back the same wrong way in 11 reads of 12. It's reported as one disc and one drive, not a rule about drives.
- **Homes considered:** for `document-search`, `agent-engineering` (about agents, and this is a search index first) and
  `operations`; for the machines, `operations` (servers and networks) and `shop-quality` (about parts), then one
  module for buying and safety, over the 16,000-character limit. Someone asking about a guard isn't buying, so the split
  is by question. The new test files and research files go where every other one does.
- **A script, not pages of code:** `document-search` was over the limit with its code inline, and running that code found
  faults that reading it hadn't: a search that found nothing until triggers were added, and a quote check that passed
  `55 N-m` inside `155 N-m`.
- **Left out:** the disc's title, its identifiers and whose drive it was; a figure from a supplier document marked confidential; and
  makers' claims seen only in unofficial copies.
- **Released as 0.1.77.** No mutation run: nothing under `src/skillcheck/core/` changed.

## 2026-12-26 — `optical-discs` can profile any drive

- **Asked, by the owner (2026-12-26):** look at what other people and software say; "if we know its wrong for our
  drive, note it for future reference but done use it, but if its unknown, leave it open and noted"; and do for "just
  about any optical drive" what was done for theirs.
- **Built:** `drive-profiles`, with four statuses (measured, reported, wrong here, unknown), the tests by risk, who
  already knows what, and a finished example. The drive's own declaration counts as `reported`, since a drive can
  declare what it doesn't do.
- **The script:** `drive_baseline.py` sends only commands on a list of nine that read or ask, and opens `/dev/srN`
  read-only, so the kernel's filter is a second guard. It's tested in `tests/test_drive_baseline.py`, and was run on
  Linux 6.8 in QEMU against its emulated drive, with a disc, with none, and as an ordinary user. No real drive has run
  it. The emulator showed three faults the first tests had missed: padding read as features, a second run replacing a
  filled-in profile, and a timed read running off the end of a disc.
- **What's public about the example drive:** its model, firmware, controller tag and results, as the owner allowed on
  2026-12-26 ("model is probably fine for public, but nothing specific to trace to me"). Serial, counters, dates of use
  and one findable figure are left out.
- **Homes considered:** `optical-drives`, with 2,800 characters of room; `testing`'s `acceptance-runs`, about a
  person's test runs, not drives; a module for each maker, when most makers would have a line. The example is an asset,
  in the form the script writes, so the next profile sits beside it.
- **Released as 0.1.76.** No mutation run: nothing under `src/skillcheck/core/` changed.

## 2026-12-26 — `optical-discs` covers ripping, copying and firmware

- **Asked, by the owner (2026-12-26):** optical disc "hardware/firmware/software options, how to use them, what they are
  and do, how to change them", from an open-source view, audio ripping and DVD copying among them.
- **Built:** `audio-cd-ripping` from R50, `video-and-data-discs` from R51 and `drive-firmware` from R49, each claim that
  reached a module checked at its source. The three reports are filed with their verification tables.
- **Homes considered:** one module for all discs, over the 16,000-character limit; firmware left in `optical-drives`,
  which had 34 characters of room; `operations`' `backup-and-recovery`, about servers, not discs. The new research files
  go in `research/runs/`, the one place for results.
- **A safety error corrected:** `optical-drives` gave the kernel's command filter as covering both of a drive's device
  files. R49 said otherwise, and `sg.c` in Linux 7.0, 7.1, 7.2 and `master` shows that a read-write open of `/dev/sgN`
  skips it. The first version had read only the filter's own file.
- **Copying protected discs:** the module names the programs and the law, and gives no steps for getting past
  protection.
- **Left out of the filed R50:** three mentions of a fork this repository doesn't name, marked where they were.
- **Released as 0.1.75.** No mutation run: nothing under `src/skillcheck/core/` changed.

## 2026-12-26 — `cyanrip` may be named here

- **Asked, by the owner (2026-12-26):** "yes you can name cyanrip", so that the coming guide to ripping audio CDs can
  name it. It's a public ripper, and leaving it out would leave a gap in any list of Linux rippers.
- **Done:** its hash is off `.github/private-names.sha256`. The other names stay withheld.
- **The limit:** the guide links the upstream project, `cyanreg/cyanrip`, as a tool and a source. A fork, or a
  repository a skill ran on, still goes unnamed.

## 2026-12-26 — `optical-drives` claims less from one drive's tests

- **Reported, by the drive's tester (2026-12-26),** from the test logs: "decided its speed state" was too strong, and
  8.6x was timed on 7 of 8 loads. Both were checked against the logs and are right.
- **Changed:** the page says the mode matched the speed in 14 loads, that older records break the pattern, and that a
  change with the disc in isn't settled. The same logs show no saved mode was taken through a power cut, so it says
  that too.
- **Why it slipped:** the first draft turned a match in every trial into a cause, against the module's own last step.
- **Released as 0.1.74.** No mutation run: nothing under `src/skillcheck/core/` changed.

## 2026-12-26 — `optical-discs` starts with its drives module

- **Asked, by the owner (2026-12-26):** a skill on optical disc hardware, firmware and software, chiefly from
  Linux; then a long reference on one drive, with "keep my drive details private, but you can leave
  methedology and types and testing public", and "model is probably fine for public, but nothing
  specific to trace to me".
- **Built:** a new skill, `optical-discs`, in the `personal` plugin, with `optical-drives`. It holds the
  method, how to test a drive, and what one model did under one firmware version, marked "seen once". Left out:
  the serial number, usage counters, dates and times, the computer, and its fault history.
- **This changes** the entry below that had optical discs wait for R49 to R51. The part on drives had measured
  data and primary sources enough; firmware advice stops at each project's own warnings until R49 returns. Ripping
  audio CDs and copying DVD, Blu-ray and data discs still wait for R50 and R51.
- **Homes considered:** `operations`' `linux`, about a host rather than a device, and `linux-gaming`, whose requests
  are games. Neither would load for these requests. The method for a script that drives a device also went to
  `testing`'s `acceptance-runs`, one rule.
- **Checked at the source:** the kernel's command list, its capability check, udev's tray lock, sg3_utils,
  QPxTool, `pioneer-optical` (MIT), OmniDrive, freemkv and Pioneer's page. The settings bytes are published by two
  open projects; what was read out of a maker's program, and published nowhere else, is left out.
- **Corrected on the way:** QPxTool's maintained fork does scan some LG drives, which R49's prompt denies.
- **Not verified:** no command ran on a drive from here. The owner's tests ran the two Quiet Mode commands, the
  second through a script rather than `sg_raw`.
- **Released as 0.1.73.** No mutation run: nothing under `src/skillcheck/core/` changed.

## 2026-12-26 — A test a person runs keeps to one folder under Downloads

- **Asked, by the owner (2026-12-26):** "for any tests you or any other repo want me to do, do not just dump
  the test file into "home" on bazzite and similar on windows. put in downloads and a "output-x" folder or
  whatever where x is what we are testing".
- **Done:** rule 7 of the `testing` skill, on its first page, so it reaches every repository's sessions
  whichever module they read, and a line in `AGENTS.md`. The skill's description now names tests a person
  runs.
- **Homes considered:** `acceptance-runs`, read only for unattended runs; `bash-coding` and
  `powershell-scripts`, which a one-line test never opens.
- **Released as 0.1.72.** No mutation run: nothing under `src/skillcheck/core/` changed.

## 2026-12-26 — R43, R44 and R45 taken in: five modules, and prompts for optical discs

- **Asked, by the owner (2026-12-26):** "why dont you use these 3, get everything completely up to date up to
  speed, look for gaps, prepare for the next round of research", with a new subject: optical disc
  hardware, firmware and software, chiefly from Linux.
- **Built:** in `operations`, `internal-tools-on-windows` from R43, and `email-authentication`,
  `payment-fraud-and-insurance` and `shop-floor-network` from R44; in `business-apps`,
  `epicor-data-and-reports` from R45. Each passed the authoring review.
- **Homes considered:** `microsoft-365-admin`, `windows-admin`, `networking-security`,
  `people-leaving`, `log-analysis`, `careful-rollout`, `windows-desktop-apps`, `epicor-kinetic` and
  `epicor-engineering-data`. Each is close to its size limit or answers another kind of request. The runs
  and prompts have one place, `research/`.
- **What the reports had wrong** is in each run's table. The main ones:
  - The DMARC standard asks for at least a month at each step, not 2 to 4 weeks, and for DKIM at reject.
  - Azure's email service, still suggested for sending outside, ends 2028-09-30.
  - Enterprise LTSC 2021 does have paid updates after 2027-01-12, and Windows 7 doesn't need SMBv1.
  - Kinetic's actual labor cost isn't always at the employee's rate: it depends on how labor is entered.
  - Kinetic's copied report data definitions don't survive an update by design. A copy goes stale.
- **Not verified,** and said in the modules or tables: nothing in `internal-tools-on-windows` ran on
  Windows; two Exchange Team posts disagree on whether administrators can turn SMTP passwords back on;
  Outlook.com's treatment of small senders; the court papers in one insurance case; and Kinetic on a
  live system, where nearly every source is a user forum.
- **Two links removed from R45,** in its filed copy: they led to document-sharing sites.
- **Optical discs wait for their research,** R49 to R51, because wrong firmware advice can ruin a
  drive. The likely home is a new skill in the `personal` plugin.
- **No mutation run:** nothing under `src/skillcheck/core/` changed. **Trigger tests** are run by hand only,
  and weren't.
- **Released as 0.1.71.**

## 2026-12-26 — Six modules built from the gaps list, and ISO's website no longer quoted

- **Asked, by the owner (2026-12-26):** "yes, build the six modules and give me the research prompts". The
  six came from a check of what was missing or thin. The prompts are R43, R44 and R45.
- **Built:** the skill `research-and-decisions` with `checking-and-deciding`, from our own runs and the
  studies it cites; and from R33 and R38, `engineering-drawings`, `cad-to-cut`, `fasteners-and-finishes`
  and `shop-quality` in `manufacturing`, and `epicor-engineering-data` in `business-apps`. Each passed
  the authoring review.
- **Homes considered:** `project-bootstrap-and-audit`, `architecture`'s `architecture-and-design` and
  `human-factors` for the new skill: each starts from a repository or a system, and a question about a
  vendor's claim has neither. For the rest, `solidworks-automation` (code, not files for a table),
  `plate-cutting-and-machining`, `welding-procedures`, `structural-and-wear-plate`,
  `manufacturing-terms` and `epicor-kinetic`, which were full or answer another kind of request.
- **What the filed research had wrong** is in each run's table. The main ones: the current structural bolt
  standard is F3125-26; planning by revision in Kinetic is a separate license, and MRP uses only the
  alternate method a site names as primary; and a small shop needn't balloon every dimension each setup.
- **Not verified,** and said in the modules: how ProNest reads `$INSUNITS`, its open-contour tolerance and
  prices; the text of paid standards; the DXF check on a real CAD export; and everything about Kinetic on
  a live system, where most sources are forum posts. The length of `DrawNum` is disputed, 20 or 25.
- **ISO's website isn't quoted from now on.** A notice on its catalog pages, read on
  2026-12-26, bars using ISO's content with AI tools without its written permission. This stands beside
  the 2026-12-09 entry's rule on ASTM's store. Five facts in the new modules and
  ten older ones moved to a standards shop, a registrar, a maker or a paper. The glossary's definitions are
  our own words, so its entries that link to an ISO page as their source stay, as do the dated runs. Checking a
  new edition on ISO's site by eye is still fine; the fact then cites a source that allows it.
- **AISC's draft code** was read once, and a second read was refused, so the module makes its two points
  without citing it.
- **No mutation run:** nothing under `src/skillcheck/core/` changed. **Trigger tests** are run by hand only,
  and weren't.
- **Released as 0.1.70.**

## 2026-12-26 — Checked against our own standard: 23 findings here, and 34 in the modules

- **Asked, by the owner (2026-12-26):** "recursively check yourself both public and private against
  yourself", then fix what can be fixed without them and say what's needed from them. So the audit's two
  waits weren't taken: each finding was fixed or listed here.
- **The re-check against the standard, v0.52.3,** which is the one the README asks for at least every three
  months, at `9c76a42`, tier T3. Six dimensions `OK`, two `DRIFT` (agent configuration, documentation) and
  two `GAP` (testing, enforcement). No `BLOCKER`. Defects planted one at a time each failed the check that
  guards them, but for the ones fixed below.
- **The modules, read against each other:** eleven that would mislead, sixteen out of step, seven nits,
  and eight quotes too weak to show their claim. One of those, `frm-required-color`, still has no
  quote, since the paper isn't free to read. Each was checked at its source before it was changed. The
  worst were a rule that let acetylene pass 15 psig unmentioned, a one-day wait for cracks that take two or
  more, and a column rename that never copied the old rows.
- **Checks added:** an empty section, a hidden character in `.claude-plugin/`, plugins left on in the
  settings, an empty page or unknown character set under `--verify`, and a `pwsh` that crashes. Sixteen
  tests, 946 in all, 100% coverage.
- **The weekly fact check would have been cut off soon.** It took 10 minutes for 1,792 sources, then 14 to
  17 for 1,902, against a limit of 20, and there are about 2,700 now. The limit is 60. Reading several
  sites at once is the next step if it passes 40.
- **Left as they are:**
  - `AGENTS.md`'s "A merge ships" sits in the merge rules, which only the owner changes. It's true of an
    account that added this repository itself; the steward file and the withdrawal guide now say how the
    organization's copy differs.
  - `docs/decisions.md` has regrown to about 4,500 lines. Its next split to `archive` waits for the
    end of the quarter.
  - Older commits that added Markdown without naming the homes considered: history isn't rewritten.
  - No checker reads the C#, JavaScript, SQL, Go and other examples: `--examples` covers Python, data
    files, shell, PowerShell and C, and the authoring guide now says the rest are run by hand.
  - `versioning-and-releases` overlaps `releases-and-versions`. A rename is a breaking change, so it waits
    for the next change that needs one.
- **Found missing, and not written here:** getting, renewing and watching a public server certificate. It
  goes on the next research list.
- **The mutation run,** as the 2026-11-16 entry sets it up, on the three changed files in
  `src/skillcheck/core/`: `checks.py`, `facts.py` and `modules.py`. mutmut 3.8.1 made 2,312 mutants:
  2,210 killed, 3 timed out, 1 crashed the test run and 98 survived. None is a missing test: 97 are in
  classes that entry lists, and the new one, in `fetch_text`, misspells the default character set, which
  the new fallback turns back into UTF-8.
- **Released as 0.1.69.**

## 2026-12-26 — R42, R29c, R20c, R30c and R23d taken in: fifteen modules, and what the reports got wrong

- **Asked, by the owner (2026-12-26):** they ran the five prompts on claude.ai and attached the
  reports. Each is filed under `research/runs/` with a table of what was verified, contradicted or
  couldn't be checked. Every prompt saved here has now been run.
- **Built:** `microsoft-365-admin`, `people-leaving` and `backup-and-recovery` in `operations`;
  `tables-and-grids`, `forms`, `changing-a-layout` and `release-notes` in `user-experience`;
  `accessible-charts` in `visual-design`; `office-themes-and-charts` and `pdf-from-code` in
  `business-apps`; `screenshot-tests` in `testing`; `careful-rollout` in `git-workflows`; and
  `dispatching-rules`, `overrides-and-slack` and `simulation` in `optimization-and-scheduling`. Each
  passed the authoring review.
- **Homes considered:** the nearest modules were full or answer another kind of request:
  `windows-admin`, `active-directory-security`, `cloud`, `linux`, `interface-patterns`, `accessibility`,
  `data-visualization`, `excel-master`, `word-documents`, `gui-testing`, `versioning-and-releases`,
  `optimization-and-scheduling` and `rosters-and-replanning`. `plan-checking` had room, but it's about one
  plan, not a policy over many days.
- **Moved, facts and their IDs kept:** forms from `interface-patterns`, and screenshots from
  `feedback-loop`. These are parts of modules, so `docs/module-moves.md` has no row for them.
- **Contradicted by the sources:** disabling an account in Active Directory doesn't reach the cloud at
  once. The audit log is off by default on Business plans. Studies of zebra stripes, error placement and
  an Office layout change do exist, as do measured effects of chart descriptions, a study of how long
  flags live, and one where simple rules beat a stale plan. XlsxWriter's `Color(9, 4)` raises an error.
- **Tested here:** keyboard focus hidden under a sticky header on 165 of 484 links until one CSS rule; a
  scrolling table that printed 8 of 40 rows; about 30 screenshot comparisons, where font smoothing moved
  18,301 pixels and a changed word 199; dumps of each kind; nine charting libraries in Chromium's
  accessibility tree; ten ways to write a PDF against veraPDF, and three merge tools that each dropped
  every tag; dispatching rules against rolling CP-SAT on paired made-up shops; and planted faults.
- **Not tested:** the PowerShell and T-SQL examples, anything in Microsoft Office or Acrobat, any screen
  reader, Firefox, Safari, Windows or macOS, and any real shop's schedule. Several studies were read as
  abstracts only. The trigger evaluations are by hand only.
- **Noticed:** `--verify` reports a quote as gone when a site answers with an empty page, as EUR-Lex did
  for two facts read that day.
- **Released as 0.1.68.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-26 — R03b, R07f, R20b, R29b and R30b taken in: ten modules, and what the reports got wrong

- **Asked, by the owner (2026-12-26):** they ran the five prompts on claude.ai and attached the
  reports. Each is filed under `research/runs/` with a table of what was verified, contradicted or
  couldn't be checked, and the saved prompts are the versions run.
- **Built:** `complexity-and-duplication`, `slow-dependencies` and `telemetry-setup` in `coding`;
  `crash-reporting`, `interface-text`, `design-systems` and `keyboard-and-commands` in
  `user-experience`; `dark-mode` and `type-and-fonts` in `visual-design`; and `issue-triage` in
  `git-workflows`. Each passed the authoring review.
- **Homes considered:** the nearest modules were within a few hundred characters of the 16,000 limit:
  `code-style`, `types`, `error-handling`, `logging-and-observability`, `logging-libraries`,
  `interface-patterns`, `user-help`, `windows-and-dialogs`, `feedback-loop`, `visual-theme` and
  `accessibility`. `log-analysis` opens dumps on a machine you run, not one a user has.
- **Moved, facts and their IDs kept:** crash reports from `feedback-loop`; bulkheads from
  `error-handling`; dark mode and type from `visual-theme`; function size from `code-style`. These are
  parts of modules, so `docs/module-moves.md`, which lists whole ones, has no row for them.
- **Contradicted by the sources:** GitClear's duplication figure is per million changed lines, not per
  thousand. .NET 9 has ended. GlitchTip takes minidumps. Kubernetes does mark issues stale. Fastify's
  RFC 9457 helper has shipped, the Collector's `batch` processor is deprecated, and fastapi-faults
  isn't on PyPI. Apple's and Fluent's dark surfaces go down to black, and a second laboratory did repeat
  the finding that dark text on light reads better.
- **Missed by the reports:** three FastAPI packages send a crash's text to the client by default.
- **Tested here:** a hung dependency against four designs, where a cap that rejects answered 296 of 296
  other requests and a deadline alone 119; tail sampling, which kept 100 of 100 failed traces; nine
  tools that find copied or unused code; dark mode and late fonts in Chromium; crash hooks on Linux.
- **Not tested:** anything on Windows or macOS, in Firefox or Safari, or the telemetry viewers, .NET
  and Java advice. Several studies were read as abstracts only. The trigger evaluations are by hand only.
- **Next:** prompts R20c, R29c, R30c and R42 are new, and R23d is updated. R42 fills a gap: nothing here
  covers Microsoft 365, Entra ID or a backup plan.
- **Released as 0.1.67.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-26 — PVC heating and plate roll types get sources that still stand

- **From** the weekly re-check, which left two facts whose pages had gone (entry below).
- **`plastic-strip-time`, corrected:** its 30 to 40 seconds per millimeter survives only in Palram's
  guides for foam-core sheet. Simona gives about 25 for solid PVC, under a vacuum former's heaters.
  No maker was found giving a strip-heater time for solid sheet, so the rule is a starting range,
  confirmed by the sheet's measured temperature.
- **Both sides from 3 mm, not 4:** Kömmerling and Simona say so for PVC, and Palram for its clear
  sheet. The 4 mm figure was for foam-core sheet. New fact, `plastic-both-sides`.
- **`roll-carell-pinch-types` is now `roll-pinch-types`,** from RMT. "For lighter work" is gone,
  since RMT also sells the type for thicker plate.
- **Read, not tested:** nobody here has bent a sheet to these figures.
- **Released as 0.1.66.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-26 — Weekly re-check: three versions moved, and two sources no longer back their facts

- **Asked, by the owner (2026-12-25):** a weekly run checks the dated facts again and opens one pull
  request, which waits for the owner to approve it.
- **Checked:** all 2,273 facts with `--verify`; none was due by its date. Each quote reported
  missing was looked for again at its source, where the source could be read.
- **Corrected:** `ca-lru-cache`, `dv-chartjs` and `iac-checkov`, each a newer release.
- **Left for the owner:** `plastic-strip-time`. Palram sends US readers to a page without the quote.
  Its US guide gives no time per millimeter, heats both sides above 3 mm, not 4, and holds the sheet
  at 95 to 105 °C, below the module's 110 to 140 °C. Following it would change the advice.
- **Gone:** `roll-carell-pinch-types`' page. Carell rebuilt its site, and the text wasn't found on
  its new plate roll page, so the fact keeps its date until another source is chosen.
- **Not a change:** quotes in a PDF, a gzipped page or a page built by script are still there, and
  `--verify` can't see them, the gap recorded on 2026-12-24. Those facts keep their dates, as do the
  ones whose sites refused to be read.
- **Merged and released as 0.1.65** on the owner's word of 2026-12-26. `src/skillcheck/core/` is
  unchanged since 0.1.50, so that release's mutation run stands.

## 2026-12-26 — A pull request that waits keeps its record entries in its description

- **Asked, by the owner (2026-12-26):** "send the fix to thje main chat so it gets fixed for real",
  after the weekly re-check's pull request (302) conflicted twice in one night, each time only in
  `CHANGELOG.md` and this file.
- **Cause:** every branch adds its entry at the same line, so a pull request left open conflicts with
  the next merge.
- **Decided:** one that waits for the owner leaves both files alone. Its entries wait in its
  description, and the session that merges it commits them last. The weekly task's instructions say
  the same.
- **Not chosen:** a file per change, folded in at release, which needs new tooling and a release step
  for what only a waiting pull request suffers; and `merge=union` in `.gitattributes`, which can
  interleave two entries, and which nobody has confirmed GitHub's mergeability check honors.
- **Still possible:** two sessions finishing within minutes of each other. The second merges `main`
  in, as now. If that becomes common, a file per change is the next step.
- **Homes considered:** `AGENTS.md`, *Conventions*, since every session reads it. It doesn't change who
  may merge. No release: nothing under `skills/` changed.

## 2026-12-26 — Charts: which one, how much to show, and readable dashboards

- **Asked, by the owner (2026-12-26):** "review chart visability, what kinds of charts and graphs for
  what data, what is industry practice, how much and what data to display, and how to make it easily
  readable", generic and public, with a company's own chart style applied on top elsewhere.
- **Found:** `data-visualization` had a six-row table of chart types that it called this repository's
  own practice, and nothing on how much to show, dashboards or labels.
- **Built:** `choosing-charts` and `readable-charts-and-dashboards` in `visual-design`, from the UK
  Government Analysis Function, the Office for National Statistics, the Financial Times, the Urban
  Institute, Datawrapper, Power BI, Tableau, NN/g, the US Web Design System, NIST and eight studies.
- **Homes considered:** `data-visualization` was at the 16,000 limit, and `wall-displays` is about
  screens read across a room.
- **Where the guides disagree, we chose and said so:** five pie slices with one dominant (others say
  under five, or under eight, or none); four lines (another says five or six); no two-axis chart
  beyond two exceptions, though Datawrapper added them in 2026; and one screen for what's compared,
  though the Office for National Statistics allows scrolling.
- **What the evidence is:** the limits are published house rules, and none cites a test for its
  number. The studies cover reading position, angle and area, cut axes, donuts, error bars, bars of
  averages, and what dashboards hold.
- **Ours, and marked so:** three to seven headline figures, every point under about 20 values, and
  the rows for targets, Pareto, control charts and Gantt.
- **Tested here:** the example runs in matplotlib and was looked at, as were eight colored lines
  against one colored among 21. **Not tested:** the trigger evaluations, which are by hand only.
- **Research:** R20b's prompt drops what these modules answer and keeps what they couldn't confirm.
- **Released as 0.1.64.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-26 — R41, R27b, R12b, R10b and R02b taken in: ten modules, and what the reports got wrong

- **Asked, by the owner (2026-12-26):** they ran the five prompts on claude.ai and attached the
  reports. Each is filed under `research/runs/` with a table of what was verified, contradicted or
  couldn't be checked, and the saved prompts are the versions run.
- **Built:** `windows-app-shipping`, `windows-desktop-apps`, `c-testing`, `c-msvc`,
  `http-headers-and-cookies` and `web-platform-features` in `coding`; `testing-with-people` and
  `progress-and-notifications` in `user-experience`; `markdown-linting` and
  `docs-for-people-and-agents` in `house-style`.
- **Homes considered:** each module nearest the subject was within a few hundred characters of the
  16,000 limit, among them `csharp-coding`, `c-build`, `c-coding`, `javascript-security`, `gui-testing`,
  `usability-review`, `windows-and-dialogs`, `documentation` and `markdown-format`. Fuzzing moved from
  `c-build` to `c-testing`. Settings locations fit `settings-and-options`, status messages
  `accessibility`, and citation files `documentation`, so those got no file of their own.
- **Contradicted by the sources:** Nuitka is AGPL with an exception, not Apache-2.0. Artifact
  Signing serves organizations in twelve regions, not four. cmocka writes to standard output, and
  µnit does have a release. `Referrer-Policy: no-referrer` makes a same-origin form post send
  `Origin: null`, so the internal headers use `same-origin`. The markdownlint library is 0.42.2, not
  0.40.0. KDE does publish guidance on notifications.
- **Missed by the reports:** rumdl before 0.4.4 could delete files outside a repository; and `meson
  test` passes a TAP test that prints no results.
- **Tested here:** freezing with PyInstaller and publishing with .NET 11, on Linux; the C examples,
  with libFuzzer, AFL++, gcovr and Mull; both sets of headers, in Chromium; and both Markdown linters.
- **Not tested:** anything on Windows or macOS, so signing, installers, high DPI, dark mode, MSVC and
  the desktop GUI drivers rest on their makers' pages. Firefox, Safari, IIS, Apache and Caddy weren't
  run, nor the Markdown job on GitHub. The trigger evaluations are by hand only.
- **Not adopted here:** the Markdown lint job, which finds 153 problems in 55 of this repository's
  files.
- **Released as 0.1.63.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-26 — R08b, R09b and R11b taken in: six modules, and three claims contradicted

- **Asked, by the owner (2026-12-26):** they ran the three prompts on claude.ai and attached the
  reports. Each is filed under `research/runs/` with a table of what was verified, contradicted or
  couldn't be checked, and the saved prompts are the versions run.
- **Built:** `python-versions`, `python-packaging` and `python-http-clients` in `coding`;
  `active-directory-security` and `windows-server-upgrades` in `operations`; and `commit-signing` in
  `git-workflows`.
- **Homes considered:** `python-coding` was 51 characters under the 16,000 limit. `outbound-requests`
  holds addresses a user supplies, not choosing a client. `windows-admin` had 700 characters left.
  `commits-and-pull-requests` and `releases-and-versions` had 1,000 and none for signing. Large files
  fit `gitignore`, Actions prices `ci-speed`, and PSResourceGet `powershell-security`, so those got no
  file of their own.
- **Contradicted by the sources:** the LDAP ticket check is KB5134907, not KB5130741, and it's on by
  default, not off. PSResourceGet's current version is 1.3.1, not 1.2.0. httpx isn't quite stalled,
  and urllib3's four December fixes were missed.
- **Filled in from primary sources,** since the reports said they hadn't covered them: commit signing,
  Git LFS, and what Actions costs.
- **Tested here:** size and time limits in three HTTP clients, where httpx used 584 MB under a 5 MB
  cap, and a deadline checked inside `iter_content(65536)` never fired; headers across a redirect;
  Python 3.15's features, on a beta, against five checkers; the same package built with three
  backends; and SSH signing. The Windows commands were checked on their Learn pages and not run.
- **Not added:** WinForms dark mode, until a module covers Windows desktop apps, and GitHub Apps
  trusting a workflow's identity, a preview since 2026-12-18.
- **Unread:** Microsoft's security advisory for the dMSA flaw, and github.com's own pages, refuse
  scripts. The trigger evaluations weren't run; they're by hand only.
- **Released as 0.1.62.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-24 — R01b and R04b taken in: five modules, and one recommendation not followed

- **Asked, by the owner (2026-12-24):** they ran both prompts on claude.ai and attached the reports.
  Both are filed under `research/runs/`, each with a table of what was verified, contradicted or
  couldn't be checked, and both saved prompts are the versions run.
- **Built:** `sign-in-and-recovery`, `outbound-requests` and `cryptography` in `security`, and
  `ai-code-review` and `coding-agent-hardening` in `agent-engineering`.
- **Homes considered:** the sections belong to `secure-coding`, `review-loops` and
  `ai-agent-security`, and each of those was within a few hundred characters of the 16,000 limit.
  `web-security` and `networking-security` hold a browser's and a firewall's side, not a server
  fetching an address. Each new module takes over what the older one held, so nothing is said twice.
- **Not followed:** the report's advice to use P-256 and Ed25519 for now. NSA's December
  2026 advisory lists both among what to look for and replace, NIST promises a faster timeline, and
  Chrome and Edge stop trusting P-256 authorities in March 2027. No official source says P-256 is
  broken, and the module says that too.
- **Contradicted by the sources:** Claude Code 2.1.179 isn't new enough; 2.1.260 is the highest fix
  found. Copilot reads its instructions from the change itself. NIST's faster timeline is on its site.
- **Tested here:** the Python and Node.js fetch examples, and a .NET one described in words, each
  against loopback, private, metadata, wrapped and rebinding addresses, a redirect, an oversized
  reply and a wrong certificate.
- **Unread:** CISA's page and NSA's own copies refuse scripts, so an Australian and two republished
  copies were read. The trigger evaluations weren't run; they're by hand only.
- **Released as 0.1.61.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-24 — 0.1.59's three requests passed on claude.ai, and showed two gaps

- **The owner tried them (2026-12-24)** and pasted each answer. The GPL question read
  `software-licenses`, the old add-on question read `legacy-modernization`, and also
  `epicor-kinetic`, which nobody asked for and which fit. The rounding question loaded `coding`, but
  the screen doesn't show which module it read.
- **The pass written for the rounding question was wrong.** It expected banker's rounding as the
  cause, but C#'s `Math.Round` has the same default as VB6's `Round`. The answer said so.
- **Two answers leaned on general knowledge our pages lacked,** so another chat could miss it:
  VB6's `Currency` and conversions, and the ways to use a GPL library in a closed program. Both are
  added with sources. How VB6's `Format` treats a half isn't on its page, so the module says to test.
- **Released as 0.1.60.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-24 — R17 and R18 taken in: five modules, the last of the planned ones researched

- **Asked, by the owner (2026-12-24):** they asked for open research to run, ran R17 and R18 on
  claude.ai, and attached both reports. Both are filed under `research/runs/`, each with a table of
  what was verified, contradicted or couldn't be checked, and both saved prompts are the versions run.
- **Built:** `legacy-languages` and `internationalization` in `coding`, `legacy-modernization` in
  `architecture`, `privacy-and-compliance` and `software-licenses` in `security`.
- **`software-licenses` is a module the plan didn't name.** Licenses and privacy together passed the
  16,000-character limit, and people ask about them apart. No shipped module had room or fit:
  `supply-chain-security` is full, and the standard's dimension 8 rules on which license, not on
  what each asks.
- **Contradicted by the sources:** Copilot's modernization agent works on the free tier;
  `messageformat` is 4.1.0 under Apache-2.0; `reuse` is 6.3.0 and approvaltests 21.1.3; Canada's
  changed zones keep summer time, not standard time; and W3C doesn't recommend normalizing all text.
- **Read by hand,** since `--verify` can't: EUR-Lex answers a script with an empty page, so the laws
  were read at the EU Publications Office; Microsoft's VBScript FAQ holds its text in a script; and
  three PDFs. Unread, and said so in the modules or the records: Delphi's and classic ASP's support
  terms, the UK regulator's pages, and ISO's catalog.
- **Reviewed** against `docs/authoring-a-skill.md`: each quote matched its source, each example ran,
  and each module has trigger evaluations of both kinds. The trigger runs themselves are by hand.
- **Released as 0.1.59.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-24 — Keep a working version to go back to, as a release and not a branch

- **Asked, by the owner (2026-12-24):** whether a rule keeps "archival branches as a snapshot of
  major releases". Only one project had one. The owner approved a general rule the same day.
- **Decided:** a tagged release, because a tag names one commit and an immutable release locks it,
  where a branch moves with any push. A project that already freezes checkpoint branches under a
  ruleset keeps them.
- **Homes considered:** `releases-and-versions` is at its size limit; `ci-cd` covers rolling back a
  deploy. The rule is a section of `versioning-and-releases`, and no new file.
- **Reviewed** against `docs/authoring-a-skill.md`: one existing fact cited, no new one.
- **Released as 0.1.58.** `src/skillcheck/core/` is unchanged since 0.1.50, so that release's
  mutation run stands.

## 2026-12-24 — The owner merged #261, and 0.1.57 ships the newer Vale

- **The owner merged #261** and said "you can merge 291 now" (2026-12-24), so a session merged #291:
  uv 0.14, Vale 3.32 and setup-node 7.2. That closes #281 and issue #275.
- **Released as 0.1.57:** `house-style`'s shipped prose workflow installs Vale 3.32.0.
  `src/skillcheck/core/` is unchanged since 0.1.50, so that release's mutation run stands.

## 2026-12-24 — R40: the plate fabrication gaps free sources can settle

- **Asked, by the owner (2026-12-24):** what's missing "that we can get maybe, and what we can get
  for sure from research". One report is filed as R40 under `research/runs/`.
- **Settled, from official sources:** AISC 360-22's limits for cut edges and holes and its fatigue
  categories; press brake tooling load ratings from six makers; H4 cored wires that meet SSAB's
  5 ml/100 g limit; M-numbers for A36, A572 and A514; and where each paid standard can be read.
- **Not settled:** ISO 9013's roughness ranges 1 to 3 from a maker, load ratings for American
  planer tooling, a wire maker naming a gas-shielded mild-steel cored wire for AR plate, and the
  paid tables of AWS D1.1 and D14.0.
- **Applied now:** `punching-and-perforating` told readers to cut or drill a fatigue-critical hole.
  A thermally cut open hole falls in the same case as a punched one, so only drilling or reaming
  helps. The rest waits for a module that needs it.
- **Homes considered for the report:** none but `research/runs/`, where every run goes.
- **Released as 0.1.56** (#294). `src/skillcheck/core/` is unchanged since 0.1.50, so that
  release's mutation run stands.

## 2026-12-24 — Every fact read again, and the ones that moved corrected

- **Asked, by the owner (2026-12-24):** "do all you can", on merging and closing what's open in the
  public and private repositories. Issue #276 listed facts whose quotes had moved.
- **Checked:** all 2,006 facts, against 1,902 sources. None was due by its date. About 70 no longer
  matched their quote; each was read again at its source, then corrected, reworded, moved to a
  better address or confirmed.
- **Advice that changed:** the Bash sandbox isn't a security boundary (`ai-agent-security`); Claude
  Opus 5.6 keeps data for 30 days (`model-choice`); `ty` is stable (`types`, `python-coding`); Power
  BI Desktop's new editor shows folding (`power-query-and-dax`); `light-dark()` needs a fallback
  only for older browsers; Rails and Kubernetes support dates; and the 2026 CWE Top 25, where
  out-of-bounds writes fell from fifth to twelfth (`c-security`, `secure-coding`).
- **Renamed:** the fact `py-ty-beta` is `py-ty-stable`, since its old name was false.
- **Left as they were:** `plastic-strip-time`, whose maker sends US readers to a page without the
  text, and whose US guide gives other figures; `net-nft-atomic` and `ip-m3-panes`, whose pages a
  script can't read. Facts whose sites refuse every script keep their dates.
- **Known gap:** `--verify` still reports some quotes that are there: it doesn't unpack a gzipped
  reply, reads a PDF served under another type as text, and sees a site's robot check as the page.
  Fixing it changes `src/skillcheck/core/`, so it waits for a change with its own mutation run.
- **Review:** no skill, module or description was added or renamed, so no trigger test was run.
- **Released as 0.1.55** (#292). `src/skillcheck/core/` is unchanged since 0.1.50, so that
  release's mutation run stands.

## 2026-12-09 — `manufacturing`: nine modules from R39

- **Asked, by the owner (2026-12-09):** "keep going on the R39 modules".
- **Built:** nine modules, each drafted from its R39 report with every fact read again at its
  primary source on 2026-12-09, then reviewed here: `spring-wire` (17 facts), `tool-steel-tooling`
  (19), `plate-rolling` (17), `sheet-metal-forming` (20), `punching-and-perforating` (17),
  `plastics-forming` (17), `cutting-process-settings` (19), `wire-welding` (17) and
  `tool-steel-and-thick-plate-welding` (18). Figures R39 marked secondary, inferred or in a paid
  standard are stated in words or left out; ASTM figures come only from ASTM's free pages.
  `plate-and-sheet-forming`'s rolling rule now points to `plate-rolling`, and its rolling trigger
  is a near miss.
- **R39 corrected by its sources** (the run stays as written):
  - ISO 4042:2018 is withdrawn; the current edition is ISO 4042:2022 with Amendment 1:2026.
  - A227 at 0.438 in: the A227-24 preview gives 161-186 ksi (Class I), not a distributor's
    165-190. A313's table covers "Types 302 Class 1 and 304". A227's certificates are an option
    the buyer must name.
  - Kömmerling's PVC floor reads "below 90 °C"; polycarbonate's 100t cold curve is for uncoated
    sheet only.
  - Hypertherm's MAXPRO200 page and its data sheet disagree on bevel; TWI gives acetylene's
    oxygen-to-fuel ratio as 1.2:1; the XPR300 outruns oxyfuel at 2 in.
  - S7's Charpy value is 165 J, not 169 J.
  - Micro-TIG's "5 mm x 5" is the part, not the weld; "no filler thicker than the base metal" is
    MIG-wire advice.
  - Piranha's ironworker clearance doesn't match the other makers for thin stock; too much
    clearance enlarges the burr as well as too little.
  - Stainless 10 and 22 gauge decimals are in Alro's catalog; one maker's two force charts differ
    by about 39 % at 16 gauge.
  - Hobart's 4130 and 4140 page now says not to weld quenched-and-tempered 4140; the prehard
    brake-die steel R39 called 4140-class is 1.2312; SSAB prints 2.5 kJ/mm as 62.5 kJ/in.
  - The Carell flat-end range isn't on the page R39 cites; OSHA 3170 calls in-running nips the
    "most common" amputation hazard.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes and
  each source's license; no company detail; 15,131 to 15,687 characters each; `skillcheck .`
  found nothing; 930 tests pass; Vale passed every changed file.
- **Trigger tests,** 114 requests over the nine modules and `plate-and-sheet-forming`: 95 passed.
  Every miss loaded `manufacturing` and read a neighboring module or none; most sit where two
  modules overlap, such as zinc on dies (sheet forming or tool steel) and plasma porosity (cutting
  settings or welding cut edges). One near miss, a seam weld on a rolled shell, reached
  `plate-rolling`.
- **Released as 0.1.54** (#283). `src/skillcheck/core/` is unchanged since 0.1.50, so that
  release's mutation run stands.

## 2026-12-09 — `session-reports`: one report format for every session

- **Asked, by the owner (2026-12-09):** after six sessions answered the same three questions
  (which skill versions they could use, who and where they were, and all of it as one block to
  paste) in six formats: "i want everything to give the same output, the same data, and in the
  same format ... the skill should probably define how, what, and etc this is done and the end
  format for a user." The owner chose, when asked: the phrase "session report" starts it; identity
  and skill sets always, work only where there is some; no private identifiers; and the module
  lives here, in `agent-engineering`, so every surface gets it.
- **Found in those reports:** skill sets labeled by guess, three different harness versions from
  three sources, organization and account IDs and an email address in blocks meant for any
  repository, a report pasted three times, and two real defects: a company catalog that listed 14
  of the 15 `engineering` skills, so `manufacturing` shipped to claude.ai and never loaded, and
  `manufacturing`'s "never rebend" rule reading as if it applied to wire hooks.
- **Built:** `session-reports`, with the block, where each value is read from on each surface,
  and four facts from Claude Code's documentation, read 2026-12-09: a plugin's version is computed
  from its source where none is set, a set version pins it, the skill listing cuts descriptions
  past a budget, and `/skills` omits bundled skills. The `agent-engineering` description names a
  session report and a session asked who it is, within 250 characters.
- **Trigger tests:** the first run passed 4 of 8, every miss answered without loading a skill;
  after the description named a session asked about itself, 8 of 8.
- **The other modules, against main:** the other seven `agent-engineering` modules missed 19 of 52
  requests with the new description and 30 of 52 with main's, run the same day; main's run may
  include calls cut short by a usage limit, so the change is no worse. Most misses loaded a
  neighboring skill (`claude-api`, `coding`, `operations`) or none, the variance seen before.
- **Fixed:** `plate-and-sheet-forming` limits "never rebend" to plate and puts folding machines
  and hooks in wire cloth outside its scope; `screen-media` says the same.
- **Released as 0.1.53,** with R39 (#277). `src/skillcheck/core/` is unchanged since 0.1.50, so
  that release's mutation run stands.

## 2026-12-09 — R39: wire, tool steel, rolling, cutting, sheet, punching, plastics and welding research

- **Asked, by the owner (2026-12-09):** for future research on A227 Class I and II, A228 and 304
  spring wire from 0.03 to 0.5 in; tool steel for press tooling; bend radii for wire and steel;
  3-roll and 4-roll rolling; plasma on a Hypertherm XPR300 and MAXPRO200 from 0.125 to 1.25 in and
  oxyfuel from 1.25 to 5 in on A36, the AR grades and Hardox; welding for all of them; then
  forming 10 to 22 gauge sheet, forming plastics, punching, and TIG welding small wire to 3/16 in
  steel. Nine general reports are filed as R39 under `research/runs/`.
- **What they correct in earlier runs,** reported by R39 and to be checked when a module uses it:
  R33's postheat window after cutting (60 minutes in SSAB's 2025 brochure, not 30), its
  plasma-needs-no-preheat wording (SSAB's 2016 edition), two MAXPRO200 and XPR300 figures, its roll
  ratings (3 to 5 times the top roll, not 1.2 to 1.5) and its music wire limits (A228 runs to
  0.283 in; manganese 0.20 to 0.70 %); R34's claim that no AR mill gives a minimum roll diameter;
  and that the forming module's flat-end figure is a light-duty rule.
- **Already applied:** `screen-media` now puts the loss of spring temper on the weld's heat, not the
  preheat, in the `session-reports` pull request.
- **Sourcing:** ASTM's store says its standards may not be used with AI, so the runs take ASTM
  figures only from free previews and short quotes. One link to a copy of a handbook was removed;
  sources hosted by dealers or forums are marked secondary.

## 2026-12-07 — `manufacturing`: six practice modules from R33 to R38

- **Asked, by the owner (2026-12-04):** AR steel "fully built out for later structure, such as
  forming, rolling, machining, plasma cutting, etc.", then "keep going" (2026-12-07). R33 to R38
  were filed as research, which no skill read.
- **Built:** six modules in the draft `manufacturing` skill, each drafted from those runs with
  every fact read again at its primary source on 2026-12-07, then reviewed here:
  `structural-and-wear-plate` (17 facts), `plate-cutting-and-machining` (16),
  `plate-and-sheet-forming` (19), `welding-procedures` (18), `wear-surfacing` (17) and
  `screen-media` (17). Each names its siblings for what it leaves to them. A figure with no
  primary source a reader can open, such as a table in a paid standard, a colored chart, or a
  standard read only from an unofficial copy, is stated in words or left to the mill's own
  table. The router gains two rules: take a setting from its maker, and say what a shop must
  test.
- **Research corrected by the sources** (the runs stay as written, being dated records):
  - R33's postheat after thermal cutting starts "within 30 minutes"; SSAB's current cutting
    brochure says within 60.
  - R34's Hardox 400 plate from 2 mm: SSAB's dimension table gives plate from 4.0 mm and sheet
    2.0 to 8.0 mm. AlgoTuf 400F's 360 to 440 HBW holds only under 2.25 in (57 mm).
  - R35's SSAB A514 grades B, H and S at 3/16 to 2 in: grade H starts at 1.251 in, and E, F
    and Q are offered too. AWS C4.6M adopts ISO 9013:2002, not the 2017 edition.
  - R36's shroud wire limit of 0.362 in: the maker's pocket guide says 0.375 in (9.5 mm) or less.
  - R38's hardfacing run: slower travel lowers dilution, not faster; the 309L and 600 °F rule
    is for cobalt hardfacing, and an old overlay takes one similar layer or is gouged out; the
    open-arc chromium carbide wire's US page gives 18.5 to 22.9 % Cr.
  - Two makers' misprints, checked: SSAB's Hardox welding brochure gives a 25 °C step as 77 °F
    (it is 45 °F), and its cutting brochure prints 900 °C as 482 °F.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes and
  each source's license; no company detail, trade names of one fabricator, or document-sharing
  links; 15,301 to 15,901 characters each; `skillcheck .` found nothing; 930 tests pass; Vale
  3.30.0 passed every changed file. One unsourced claim, that D1.1's visual table changed in a
  2026 amendment, was cut in review.
- **Trigger tests,** one run of 72 requests over the seven modules: 63 passed. All nine misses
  loaded `manufacturing` and answered without reading the module named, the variance seen
  before; every near miss stayed out. Three of the nine were the glossary's, which a run before
  the practice modules existed has not measured, so a second run follows acceptance.
- **Draft:** the skill stays `draft` until the owner accepts it with pull request 263.
- **Accepted and released as 0.1.52.** The owner, 2026-12-07, answering "say accept
  manufacturing, then merge 263 and 273, plus 268": "and and release as needed". The draft mark
  came off before the merge; #273 carried #263 in; #268, a workflow change the owner otherwise
  merges, was merged on that word. `src/skillcheck/core/` is unchanged since 0.1.50, so that
  release's mutation run stands.

## 2026-12-05 — R38: gauge, wire, trials, ISO and hardfacing research; document-sharing links swept

- **Asked, by the owner (2026-12-05):** "prepare to do more to fill in gaps or research", then
  choosing all the proposed topics. Four general reports are filed as R38 under `research/runs/`:
  galvanized sheet gauge with a gauge table in CSV, screen wire specifications and callouts, paired
  field trials of screen media and ISO 9001 for a small fabricator, and hardfacing and overlay. A
  fifth, on mill letters and held market research, is private. Public by the owner's word recorded
  under R33 below; the files name no company.
- **Removed before filing:** the trials report cited two files of the private companion by path;
  those citations were taken out and the paragraph kept its point without them.
- **Checked:** NBS Circular 391's galvanized gauge definition and ASTM E2016-22's currency, in each
  file's verification table; ISO 9001:2026's publication is the researcher's reading, since iso.org
  refuses scripts.
- **Swept:** links to copies on document-sharing sites were left in earlier runs. They are now
  plain notes naming each document, as R35 and R37 did for theirs: R33's epicor-engineering,
  pronest and screen-media (an Epicor REST guide and two ProNest manuals), R34's
  north-american-producers and its data file (a plate specification guide and the Astralloy
  guide), R06b (a book copy) and R23c (a 1952 paper and an article). Those runs are otherwise
  unchanged. Links to papers on academia.edu stay, as authors' own uploads.

## 2026-12-05 — `user-help`, `wall-displays` and `accessibility`: easy to use, with help, for everyone

- **Asked, by the owner (2026-12-05):** "if you have gaps, ui, ux, help files, documentation,
  procedures, readme, anything, get this done and on a list to keep updated", then "i want us to
  be recommending builds for mordern, easy to use, ui/ux and to stay current. most importantly,
  easy to use, help files, etc".
- **Found:** `user-experience` had no module on help files, in-app help or onboarding;
  `visual-design`'s `accessibility` and `user-experience`'s `wall-displays` were planned, from
  R18 and R29b. No UX or design fact was due, so the existing modules were current.
- **Built:** three modules, each drafted from primary sources read on 2026-12-05, then reviewed
  here:
  - `user-help` (25 facts): the interface explains itself first, hint text over placeholders,
    tooltips that add and never carry, errors that link to the one help topic, teaching in
    context over tours, each platform's F1 and Help menu, and help shipped with the release.
    Microsoft's only F1 and Help-menu guidance is the Windows 7 guide, which the fact says;
    Material 3's pages couldn't be read, so its tooltip guidance comes through Android's docs.
  - `wall-displays` (13 facts, prefix `wall-` because `wd-` is `word-documents`'): character
    height from FAA HF-STD-001B, fitting Windows' default scalings, calm status, data age and
    stale data, kiosk recovery on Windows, ChromeOS and Raspberry Pi. Raspberry Pi's site refuses
    scripts, so its auto-login fact cites Raspberry Pi's documentation repository on GitHub and
    the tutorial's row is checked by hand. Lesson L58 is taken in and marked for the next archive
    batch, since this session pushes to no branch but its own.
  - `accessibility` (24 facts): WCAG 2.2 AA, WCAG 3.0 as a draft, the European Accessibility Act
    with EN 301 549, Section 508, and the ADA Title II rule's extended dates, checked here at the
    Federal Register (interim final rule 2026-07663, effective 2026-04-20: 2027-04-26 and
    2028-04-26). It names `html-coding` and builds on it.
- **Routers:** each skill gains a seventh rule that points at its new module; both descriptions
  name the new coverage within 250 characters; five modules that called accessibility planned
  now name it, each kept within 16,000 characters.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes and
  each source's license; no code examples; 15,540, 15,773 and 15,877 characters; `skillcheck .`
  found nothing; 924 tests pass; Vale 3.30.0 passed all 13 changed files.
- **Trigger tests,** three runs of 32 requests: the first failed in the harness as this session's
  worker restarted; then 26 and 24 passed. Every miss loaded the right skill and answered without
  reading the module, the variance seen before; every near miss stayed out in both runs. Between
  the runs, the seventh rules were cut to pointers, since a rule that answers on the index page
  lets the model skip the module.
- **Released as 0.1.51** (#270). `src/skillcheck/core/` is unchanged since 0.1.50, so that
  release's mutation run stands.

## 2026-12-05 — R37: the remaining hook-weld and AR welding research, and two corrections

- **Asked, by the owner (2026-12-05):** "any additional research for now?", answered by choosing all
  four proposed topics: AR mill welding data, deck tensioning, fatigue tests of welds on AR plate,
  and Hardox at low heat input. Filed as R37 under `research/runs/`, four reports and a 165-row data
  file, public by the owner's word recorded under R33 below. They name no company. Links to copies
  on document-sharing sites, 13 of them, were removed before filing.
- **Checked:** SSAB Americas' current AR list, WeldCalc's lack-of-fusion note, DNV's 10 mm weld
  termination rule and Deister's torque chart, in each file's verification table. The researcher
  ran WeldCalc without an account; the script it wrote to reproduce the tool's arithmetic isn't
  filed.
- **Correction to the R35 entry below:** it said R34's Astralloy heat input "divided by 2.54" by
  mistake. The 3.94-11.81 kJ/in figure is printed in the Astralloy 2013 guide itself; R34 copied it
  as published. The corrected range, about 25-76 kJ/in, stays as an inference, and R34's data note
  now says so.
- **Correction to R35's welding-practice verification table:** its Algoma row quotes "210 °F" as a
  welding preheat; that line of Algoma's brochure is the gas-cutting preheat. Algoma's welding table
  gives 210 °F at combined thickness to 1.50 in at low restraint, so R35's worked example stands.
  R35 stays as filed; this entry is the correction.

## 2026-12-04 — `manufacturing`, a new skill, with its glossary module `manufacturing-terms`

- **Asked, by the owner (2026-12-04):** "if we are going to do it, make it exhaustive, and also,
  prepare for me to introduce a lot more in this area. i would like the general terminology to
  live in the public repo, and our translation/terminology to live in the private." That is the
  permission to publish the general terms; the company's own words stay in its repository.
- **Why a new skill:** no skill covered the engineering of making metal parts, and the owner
  plans much more in this area; `manufacturing` is its home, starting with one module.
  `business-apps` keeps the code that automates SOLIDWORKS, Excel and Epicor.
- **Built from:** R33 (2026-12-04) and a session's domain-by-domain compilation the same day:
  thirteen domains in JSON Lines under `assets/glossary/`, each entry with a definition in our
  own words, its US and international standard, synonyms, traps, confident translations and a
  free https source, or a note saying why there is none. `scripts/glossary.py` finds, shows and
  checks terms and checks a company map's references; `tests/test_manufacturing_glossary.py`
  tests it and holds the shipped glossary to its own check.
- **Sources and licenses:** the 851 distinct source links were each fetched on 2026-12-04; four
  that had moved or died were replaced, and the rest answered, or refused automated requests
  (403, 429) while serving browsers. No standard's definition is copied; ASME, AWS, ASTM and ISO
  are named, not quoted. Values that came from memory carry a note to check them before use
  (ISO 9013 ranges, two ISO 4063 sub-numbers).
- **Size and speed:** the glossary is several hundred kilobytes, far past a module's 16,000
  characters, so it lives in `assets/` as data and is looked up a few lines at a time; only the
  skill's description loads until a term is asked for. A company map in another repository
  costs nothing at run time: it names glossary IDs, and IDs never change.
- **Trigger tests, 2026-12-04:** four runs of `--triggers manufacturing-terms`. Every run loaded
  the skill for all four requests meant for it and none of the two near misses; the module itself
  was read for one to three of the four, varying run to run. The index page lost a sentence that
  answered for the module, as other skills' index pages don't.
- **Draft until the owner accepts it,** by `docs/authoring-a-skill.md` item 14: the owner's word
  comes off with the mark.

## 2026-12-04 — R36: screen hooks and hook-weld research, public by the same word

- **Asked, by the owner (2026-12-04):** "any research you want to start based on this?", answered
  by choosing all four proposed topics. Three are general and filed here as R36 under
  `research/runs/`: how hooks are attached to wire screens, the fatigue of hook-strip welds on
  vibrating perforated plate, and the hook designs that avoid welding AR plate. The fourth, weld
  testing near the company, names places and stays in the private companion.
- **Public by the owner's word recorded under R33 below.** The files name no company; one report
  notes that the company's pages came up in search results unasked, and cites nothing from them.
- **Checked:** D1.1:2000's prohibition of intermittent and undersized fillets on cyclically loaded
  joints, and the Durex quote on formed and welded edges, in each file's verification table.
  Nothing in a skill changes yet.

## 2026-12-04 — R35: structural plate and welding research, public by the same word

- **Asked, by the owner (2026-12-04):** a "really deep dive on the materials? AR steel vs Hardox,
  vs A36, vs A572 Grade 50 and ASTM A514. in all commonly available thicknesses"; then "look astm,
  asme, ansi, iso, etc steel charts, metallurgy, but most the mechanical and material
  specifications so we can look at apples to apples"; then the AWS codes, "D1.0, D1.1, and
  anything else relevent"; then "best practices and wps and others for welding specs between
  all".
- **So:** seven files and one data file are filed as R35 under `research/runs/`, dated 2026-12-04:
  A36 and A572-50, A514, a five-family comparison, a cross-standard crosswalk with metallurgy, the
  welding codes, welding practice for every pair of the ten steels, and a blank WPS template with
  two examples marked as not qualified. The data file holds 1,703 rows, each with its test basis.
  It's public by the owner's word recorded under R33 below, and names no company.
- **Links to unofficial copies of standards were removed** before filing, 336 of them: a public
  repository shouldn't point readers at pirated text. Where a figure was read from such a copy, the
  text says so and names the standard. Public-domain copies stay linked: D1.1:2000, incorporated by
  reference in federal regulation, at law.resource.org, and a US Army bulletin.
- **Checked:** editions at ASTM's store, the D1.1:2025 and D14.0:2024 previews, the galvanizers'
  statement, the G65 figures, and SSAB's and Algoma's welding guides, in each file's verification
  table. One error in R34's data was confirmed and corrected there: Astralloy's heat input read
  3.94-11.81 kJ/in, which is 10-30 kJ/cm divided by 2.54; it now reads about 25-76 kJ/in. Nothing in
  a skill changes yet.
- **A false secret-scan finding is accepted** in a new `.gitleaksignore`, the repository's first:
  the seven fingerprints of an SSAB data-sheet link whose document ID follows "key=". The link sat
  in a commit on the branch of closed pull request 265, named in that file; this branch cites SSAB's product page
  instead. CI scans every fetched branch, and a session can't delete one, so only the fingerprints
  clear it.

## 2026-12-04 — R34: abrasion-resistant plate research, public by the same word

- **Asked, by the owner (2026-12-04):** "do full research on all actual grades of this material,
  ar steel. also look at hardox and if there is a difference ... look at metallurgy, data sheets,
  physical and engineering specification of all AR steel for all thicknesses. we will need this
  fully built out for later structure, such as forming, rolling, machining, plasma cutting, etc."
  And: "we need to be able to read standards from everywhere in the world", with steel bought
  only from North American melt and slab.
- **So:** four reports and one data file are filed as R34 under `research/runs/`, dated
  2026-12-04: North American producers and where they melt, branded grades and Hardox, fabrication
  by grade and thickness, and the standards, names and buying. The data file holds 307 rows in
  JSON Lines, one per producer, grade and thickness band. It's public by the owner's word recorded
  under R33 below. The files name no company, person or customer; the one requirement of the
  team's they carry, North American melt, is stated without whose it is, as R33 carried the team's
  answers. Which grades the company buys and sells stays in the private companion.
- **Checked:** spot-checks at the sources, in each file's verification table. SSAB's 2026
  guarantee and 2024 bending brochure disagree for Hardox 400 under 8 mm (R/t 2.5 against 3.0); the
  rows keep the guarantee and name the brochure's figure. Nothing in a skill changes yet.
- **Next:** a materials or fabrication module may use it, checking each fact again by
  `research/README.md`.

## 2026-12-04 — R33: CAD, CAM and fabrication research, public by the owner's word

- **The owner's word (2026-12-04):** "this is all private of course" and then "or at least the
  answer and our part, the research can be public".
- **So:** the general research a session did that day for the owner's work, on CAD and CAM
  standards, drawing practice, welding, forming, galvanized sheet, screening media, ERP
  engineering data, international equivalents, machine practice, hardware, finishes, safety,
  quality, parametric design and automation, is filed as R33 under `research/runs/`, fourteen
  files dated 2026-12-04. Each names no company, person, customer or vendor relationship; "the
  owner" in them is the team's lead. The company's answers, its questionnaire and its own
  decisions stay in the private companion.
- **Checked:** each file's headline claims were spot-checked at their sources, listed in each
  file's verification table. Nothing in a skill changes yet: a module that uses a fact checks it
  again, by `research/README.md`.
- **Next:** the research may feed `business-apps`' `solidworks-automation` and `epicor-kinetic`,
  and a future fabrication-drafting module, once the owner's decisions are taken.

## 2026-12-03 — Sessions merge workflow and agent-file changes too

- **The owner's word:** "cant you merge all and release what you need? do that, i shouldnt have
  to unless absolutely necessary" (2026-12-03), then "do 1, 2, 4", where 2 was writing it here.
- **Changed:** a session merges its own pull request once every check passes, changes to
  `.claude/`, `AGENTS.md`, `CLAUDE.md` and workflows included. It replaces the word of
  2026-11-03 that reserved those to the owner, and the 2026-11-11 exception for `skillOverrides`
  lines, which it covers. Releases were already delegated, on 2026-11-16.
- **Kept for the owner:** a change to the merge rules themselves, in `AGENTS.md`'s *Conventions*
  and the steward's *Merging*, and to a ruleset. This pull request is one, so the owner merges it.

## 2026-12-03 — `business-apps`' `excel-modeling`, built from R16c

- **Asked, by the owner:** "build Excel" (2026-12-03), after "id like to do as many as we can
  right now" the same day.
- **Built from:** R16c's sections on designing a workbook people use and on Excel where it's
  still used, its contested and not-found lists, and its facts table, as leads
  (`research/runs/2026-12-03-R16c-spreadsheets-and-office-scripting.md`). Each claim used was
  found again at Microsoft Support, Microsoft Learn, the Excel blog, ICAEW's own web pages,
  Google's help and RE2's syntax file. `excel-master` (`.xlsx` from code) and
  `google-sheets-and-apps-script` are pointed to, and their facts `gs-excel-whole-column`,
  `gs-open-ranges`, `gs-to-excel` and `gs-panko` named, not repeated. That module no longer
  calls `excel-modeling` planned, and its trigger fixture's note says the same. The skill's
  scope line names workbooks built by hand. Its description, at 244 characters, is left
  unchanged: it already names Excel, and the cap is 250.
- **Sources:** 18 facts, each quote found at its source on 2026-12-03 by `facts.verify`.
  ICAEW's Financial Modelling Code is a PDF and all rights reserved, so it is paraphrased only;
  the two ICAEW facts rest on ICAEW's HTML articles on error checks and on reviewing AI-built
  models. Panko's figures are used through `gs-panko`, as a direction and not a rate, with no
  new fact row.
- **Found while checking:**
  - R16c's `TRIMRANGE` notes held: the function page lists only Excel for Microsoft 365, the
    March 2025 post names Windows Current and Monthly Enterprise channels, and Semi-Annual
    devices get Monthly Enterprise builds from Version 2606. A reader's reply under that post
    says Mac Insiders were getting it; that isn't Microsoft's statement, so the module still
    says none was found for Mac, the web or mobile.
  - R16c said the Python in Excel page excludes device-based and shared-computer licenses; the
    same page also excludes free and perpetual consumer licenses, and says a Python cell shows
    an error when recalculated where Python in Excel isn't available.
  - R16c compared Excel's PCRE2 with nothing in Sheets. Google's help says Sheets uses RE2, and
    RE2's own syntax file marks backreferences and lookaround as not supported, so a pattern
    can work in one product and fail in the other. The module says to test in each.
  - The `GROUPBY` page lists Excel for Microsoft 365 alone; `PIVOTBY`'s page wasn't read, so the
    module names `GROUPBY` only.
  - R16c's contested A1 text held: Microsoft says instruction text in A1 can match the
    background; ICAEW's 2026 checklist has reviewers hunt hidden sheets, rows and columns. The
    module states both and advises visible text, which satisfies both.
  - Microsoft's circular-reference page says to keep iterative calculation off in most
    worksheets and gives its defaults (100 iterations or a change under 0.001); R16c didn't
    cover iteration, which the old `excel-master` had left for this module.
  - R16c found no controlled study showing that layout or check cells reduce errors; neither did
    this check, and the module says the advice rests on practice.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  Microsoft Support, ICAEW and Google's help quoted only briefly; the formula examples ours, in
  a `text` block, not yet run in Excel, which the module says; 15,813 characters; a router row
  next to `excel-master`'s; seven trigger evaluations, two near misses naming `excel-master` and
  `google-sheets-and-apps-script`. Vale 3.29.0 passed the module and the changed files.
- **The old copy:** none remains. The roadmap's *Rebuilding the owner's older skills* maps the
  old claude.ai `excel-master` to `business-apps`, and wave 3's intake left its workbook
  architecture, hand-written formulas, check cells, circular references, formula tuning and
  sheet protection to `excel-modeling`; this module covers them. The owner deleted the old
  `excel-master` before 2026-11-30's merge of wave 3, and no synced skill in this session holds
  or names it, so there's nothing left to delete. Its
  new home is complete once `power-query-and-dax` and `office-scripts-and-add-ins`, built
  alongside this, also ship. They did, so the old `excel-master`'s new home is complete.
- **Not run:** `--triggers excel-modeling`, by hand only.
- **Released as 0.1.50,** with `power-query-and-dax` (#257), `office-scripts-and-add-ins` (#258)
  and standard v0.52.3 (#256). `src/skillcheck/core/` is unchanged since 0.1.49, so that
  release's mutation run stands.

## 2026-12-03 — `business-apps`' `office-scripts-and-add-ins`, built from R16c

- **Asked, by the owner:** "id like to do as many as we can right now" (2026-12-03), and "build
  Excel" (2026-12-03).
- **Built from:** R16c's Office Scripts and add-ins section, its corrections C6 and its facts
  F49 to F56, as leads (`research/runs/2026-12-03-R16c-spreadsheets-and-office-scripting.md`).
  Each claim used was found again at Microsoft Learn's Office Scripts and Office Add-ins docs,
  the Excel requirement sets page, the Microsoft 365 admin docs and the npm registry. VBA and
  Python in Excel stay with `coding`'s `vba-coding`, whose facts the module names by ID;
  `.xlsx` from code with `excel-master`; Power Query with `power-query-and-dax`; formulas typed
  by hand with `excel-modeling`. The skill's description, at 244 characters, is unchanged: it
  names Excel already, and there was no room. The scope line names Office Scripts and add-ins.
- **Sources:** 18 facts, each quote found at its source on 2026-12-03 by `facts.verify`.
- **Found while checking:**
  - Microsoft's admin page gives two deadlines for moving the Office Scripts settings to the
    Cloud Policy service, October 20 and October 27, 2025; R16c reported only the second. The
    same page says settings not moved by then went back to on, which R16c didn't report and
    which the module's rule 8 rests on.
  - Microsoft's pages disagree on scheduling: the overview says it's "temporarily disabled",
    and the Power Automate page's tip still says to use it. The module follows the overview.
  - R16c didn't record where a unified-manifest add-in installs: Microsoft 365 on Windows 2501
    or later, Mac 16.103 or later and the web, not perpetual Office or mobile, so an add-in for
    those needs the XML manifest too. Nor that volume-licensed Office 2024 stops at ExcelApi
    1.17, or that sovereign and government clouds have no Integrated apps portal.
  - The flow troubleshooting page, which R16c didn't read, says scripts in flows run in UTC,
    that refreshes do nothing there, and that a changed signature needs a new action.
  - The rest held: the platforms and Windows 2210, the flow limits, `fetch` failing in flows
    and from SharePoint, ExcelApi 1.21, custom functions' platforms and `#BUSY!`, and the
    Integrated apps route for unified add-ins.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  the Office docs are CC BY 4.0 with code under MIT, and the examples are ours, not adapted;
  the requirement sets and admin pages quoted only briefly. The two TypeScript examples were
  type-checked with `tsc` 6.0.2 in strict mode against stand-in declarations for `ExcelScript`
  and `CustomFunctions`, never run in Excel, which the module says. 15,878 characters; a router
  row; seven trigger evaluations, two near misses naming `vba-coding` and
  `google-sheets-and-apps-script`. `Office Scripts` joins the repository's Vale vocabulary, so
  the module's title passes the sentence-case rule; Vale 3.29.0 reports nothing on the module
  and the router.
- **Noticed, not changed:** `coding`'s `vba-coding` says Office Scripts and add-ins are
  `excel-master`'s. They're this module's now; that line belongs to a change to `vba-coding`.
- **The old copy:** none. The roadmap's *Rebuilding the owner's older skills* maps no old skill
  here: its `excel-master` maps to the Excel modules, and no other old skill covers Office
  Scripts or add-ins.
- **Not run:** `--triggers office-scripts-and-add-ins`, by hand only.

## 2026-12-03 — `business-apps`' `power-query-and-dax`, built from R16c

- **Asked, by the owner:** "id like to do as many as we can right now" (2026-12-03), and "build
  Excel" (2026-12-03).
- **Built from:** R16c's Power Query and DAX section, its corrections and its facts table, as
  leads (`research/runs/2026-12-03-R16c-spreadsheets-and-office-scripting.md`), with R16's DAX
  user-defined functions finding. Each claim used was found again at Microsoft Learn's Power
  Query, Power BI and DAX pages, or the Microsoft Download Center. SQL itself is pointed to
  `data`'s `sql-craftsman`, an Epicor BAQ's URL and key to `epicor-kinetic`, `.xlsx` from code to
  `excel-master`, and typed formulas and Office Scripts to `excel-modeling` and
  `office-scripts-and-add-ins`, built alongside. The skill's description is 244 characters, so
  it stays as it was; the scope line in `SKILL.md` names Power Query and the data model.
  `Power Query`, `Power BI` and `DAX` join the Vale vocabulary, for the module's title.
- **Sources:** 21 facts, each quote found at its source on 2026-12-03 by `facts.verify`.
- **Found while checking:**
  - R16c's folding correction holds: Microsoft says the indicators' state "isn't sequential",
    the engine may reorder steps, and the indicators exist only in Power Query Online. The
    module says to use View Native Query, Query Diagnostics or the source's trace elsewhere.
  - Power BI Desktop 2.160.1151.0, published 2026-11-23, which R16c took through a summarizing
    fetch, is on the Download Center page itself, so the module keeps it.
  - Microsoft's pages disagree on incremental refresh over a native SQL query: the folding
    guidance says it "can't use a native SQL query", while the incremental refresh overview
    shows one carrying the range. R16c didn't report it; the module states both.
  - Ignoring privacy levels doesn't carry to a published semantic model, and Excel for Mac has
    no privacy levels; both are on Microsoft's privacy page.
  - R16's DAX user-defined functions being generally available from June 2026, taken from a
    community blog, is on Microsoft Learn's own page.
  - Calendar-based time intelligence is still a preview, behind a Desktop preview switch; no
    general availability date was found, and the module gives none.
  - Not covered, as R16c said: Power Query parameters, beyond incremental refresh's two, and
    Excel's refresh on the desktop and the web. The module says so.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with brief quotes,
  since the license of Microsoft's Power Query and Power BI docs isn't confirmed; the M and DAX
  examples ours, unchecked by `--examples` (no checker for either), and not yet run in Power BI
  Desktop, which the module says; 15,853 characters; a router row; seven trigger evaluations,
  two near misses naming `sql-craftsman` and `excel-master`. Vale wasn't run here; CI's `prose`
  check runs it.
- **The old copy:** none. No old skill on the owner's account covers Power Query or DAX, and
  the roadmap's *Rebuilding the owner's older skills* maps none here: its `excel-master` maps
  to the `excel-master` module.
- **Not run:** `--triggers power-query-and-dax`, by hand only.

## 2026-12-03 — Standard v0.52.3: the Rust row

- **Asked, by the owner:** "approve F173" (2026-12-03), proposed after R25 found the row out of
  date.
- **Changed:** *Language toolchains*' Rust row named 1.99.1 (2026-10-15); Rust 1.100.1 shipped
  on 2026-11-27 (the stable channel manifest and release post, read 2026-12-03). Its lockfile
  cell said `Cargo.lock` is "committed for libraries too"; Cargo's 2023 post changed the default,
  not the rule, advising projects to do what is best for them and to test against the latest
  dependencies either way. The 0.48.2 history entry naming 1.99.x is a record and stays.
- **Applied on its own,** with the version history, the skill's version and file hash, the
  README, the roadmap and the changelog.

## 2026-12-03 — The catalog owner's report address isn't test data

- **Found:** pinning 0.1.48 in the private companion, its catalog's `owner` named the real
  address the owner chose for problem reports, and the test-data rule failed the skill whose
  reporting section names it: the rule refuses every real email domain.
- **Changed:** the rule lets through that one address, matched whole and ignoring case. Any
  other real address, on the same line or elsewhere, still fails.
- **Checked:** one new test (924 in all, 100% coverage). mutmut 3.8.1 on `core/content.py`: the
  new lines' mutants are killed, the one that stopped at the owner's address once a test held a
  second address on its line; the 11 survivors are in code this change doesn't touch.
- **Merged and released by the session,** on the owner's "cant you merge all and release what
  you need? do that, i shouldnt have to unless absolutely necessary" (2026-12-03).
- **Released as 0.1.49** (#254), the fix alone; its mutation run is above.

## 2026-12-03 — `business-apps`' `google-sheets-and-apps-script`, built from R16c

- **Asked, by the owner:** "Both, Sheets first", of the spreadsheet modules; "run R16c" for them
  (2026-12-03); and "id like to do as many as we can right now" (2026-12-03).
- **Built from:** R16c's Google Sheets, Apps Script and moving-between sections and its facts
  table, as leads (`research/runs/2026-12-03-R16c-spreadsheets-and-office-scripting.md`, filed
  in #250). Each claim used was found again at Google's Apps Script docs, Docs Editors and Drive
  help, Workspace Updates, the Workspace admin help, the `clasp` README and npm, and Microsoft's
  pages. `.xlsx` from code stays with `excel-master`, Excel layout with the planned
  `excel-modeling`, and Office Scripts with the planned `office-scripts-and-add-ins`, which the
  module names rather than repeats. The skill's description now names Google Sheets and Apps
  Script, at 244 characters.
- **Sources:** 21 facts, each quote found at its source on 2026-12-03 by `facts.verify`.
  support.google.com answered the repository's fetcher this time, so every quote R16c took
  through a fetch tool was found again in the page itself.
- **Found while checking:**
  - Google's own custom-functions guide recommends named functions first, as they need no
    authorization and use no quota; R16c didn't report it. It backs the module's rule 4.
  - Microsoft's migration page has an `IMPORTRANGE` heading whose text repeats the one for
    `IMPORTHTML`, pointing at its article on repairing workbook links. R16c's "no direct
    equivalent" stands; the module says to rebuild it as a workbook link.
  - R16c's 18,278-column cap has no primary source, as R16c said, so the module leaves it out
    rather than call it gone.
  - R16c's Panko figures are on Panko's own site, dated 2014, which summarizes others' studies.
    The module uses two of them, as a direction and not a rate.
  - The rest held: the 20 million cell limit, `AI()`'s limits, the Rhino pages disagreeing, the
    core service and data regions, the admin switch, `clasp` 3.4.1 needing Node.js 20, and the
    Macro Converter's editions.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes,
  Google's support and blog pages and Microsoft's being quoted only briefly; the Apps Script
  example ours, syntax-checked with Node.js 22 and run there against stand-ins for
  `SpreadsheetApp`, `PropertiesService` and `LockService`, including a run that stops and
  resumes, but not yet in Apps Script, which the module says; 15,939 characters; a router row;
  seven trigger evaluations, two near misses naming `excel-master` and `excel-modeling`.
  `Google`, `Sheets` and `Apps Script` join the repository's Vale vocabulary, so the module's
  headings pass the sentence-case rule. Vale wasn't run here; CI's `prose` check runs it.
- **The old copy:** none. No old skill on the owner's account has this name, and the roadmap's
  *Rebuilding the owner's older skills* maps none here: its `excel-master` maps to the Excel
  modules. The synced skills in this session include Anthropic's `google-workspace`, which edits
  Google files through a connector, a neighbor rather than an old copy.
- **Not run:** `--triggers google-sheets-and-apps-script`, by hand only.
- **Released as 0.1.48,** with `java-coding` and `kotlin-coding` (#251), `cpp-coding` (#249),
  R16c filed (#250), reporting by the catalog owner's email (#248) and the lessons moved to the
  archive (#247). `src/skillcheck/core/reporting.py` changed, and its mutation run is recorded
  in #248's entry: 109 of 116 killed, the 7 survivors equivalent.

## 2026-12-03 — `coding`'s `java-coding` and `kotlin-coding`, built from R13

- **Asked, by the owner:** "build Java, Kotlin and C++" (2026-12-03), after "id like to do as
  many as we can right now" the same day.
- **Built from:** R13's Java and Kotlin sections and its facts table, as leads
  (`research/runs/2026-12-03-R13-java-kotlin-php-ruby-perl.md`). Each claim used was found
  again at a primary source. `error-handling`, `logging-libraries`, `error-responses`,
  `performance-and-concurrency`, `config-formats`, the testing skill's `testing-patterns` and
  `security`'s `supply-chain-security` are pointed to, and their facts named, not repeated.
  `logging-libraries` no longer calls a Java module planned.
- **Sources:** 34 facts, 17 in `java-coding` and 17 in `kotlin-coding`, each quote found at its
  source on 2026-12-03: openjdk.org, Oracle's roadmap, Secure Coding Guidelines and API docs,
  Adoptium, Maven's site, Gradle, Error Prone, NullAway, SpotBugs, JUnit, Spring, Jakarta EE,
  OpenRewrite's recipe file and Moderne's license; kotlinlang.org's docs and API reference,
  ktlint's changelog and docs, detekt, and Maven Central. `facts.verify` confirmed 30; Maven
  Central answered its fetcher 429 for the other four rows' metadata files, whose quotes were
  then found in the same files by `curl`.
- **Found while checking:**
  - R13 gives ktlint 1.8.0 with "no newer release found". ktlint's changelog has 2.0.0-ALPHA-4
    (2026-08-20) and 2.0.0-ALPHA-5 (2026-11-23), and says the project is no longer maintained
    by Pinterest, its coordinates moving from `com.pinterest.ktlint` to `io.github.ktlint.core`.
    1.8.0 stays the newest stable; the module says both.
  - R13's check of OpenRewrite's license cites rewrite-migrate-java's `LICENSE` file, which
    answers 404. The license is stated in each recipe file's header, which the fact cites, and
    Moderne's license allows in-house use but not offering the function to others as a
    service. OpenRewrite's core is Apache-2.0.
  - Kotlin/Wasm, as asked, is stated both ways. The Multiplatform platform page that lists it
    as Beta is dated 10 September 2025, before 2.5.0; the component stability page agrees with
    the 2.5.0 notes that it is Stable from 2.5.0. The module cites all three.
  - R13 left Spring Boot 3's move to `jakarta.*` unsourced. The module sources the namespace
    change to Jakarta EE 9 and ties the mistake to Spring Boot 4.2's Servlet 6.1 containers,
    from its system requirements.
  - Error Prone's JDK floor, which R13 left unresearched: it must run on JDK 21 or newer, and
    2.42.0 was its last release on JDK 17.
- **Left out:** Veracode's study, a secondary source; JSpecify's, Kover's, Checkstyle's, PMD's
  and the formatters' versions, and google-java-format needing JDK 21, for space; the Java 8
  upgrade path (JEPs 320 and 403), which belongs to the planned `legacy-languages`; Android.
- **Licenses:** Oracle's and JetBrains' pages are quoted briefly and nothing is adapted;
  Moderne's license is quoted, not applied. Every example and command is ours.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  `java-coding` 15,973 characters and `kotlin-coding` 15,251; router rows and the research
  line name them; seven trigger evaluations each. The description is unchanged at 250
  characters and doesn't name Java or Kotlin, as the cap leaves no room. `--examples` has no
  Java or Kotlin checker: the Java example compiled with `javac --release 21 -Xlint:all
  -Werror` (JDK 21.0.13.1), and the Kotlin SQL example compiled as a Gradle 8.14.3 script
  (Kotlin 2.0.21). The coroutine example and the `build.gradle.kts` block weren't compiled:
  this session had no Kotlin compiler with kotlinx.coroutines or the 2.5.0 plugin.
- **The old copies:** neither name is in the 2026-11-11 decision or in the roadmap's
  *Rebuilding the owner's older skills*, so there is no old copy to delete.
- **Not run:** `--triggers java-coding` and `--triggers kotlin-coding`, by hand only.

## 2026-12-03 — `coding`'s `cpp-coding`, built from R25

- **Asked, by the owner:** "build Java, Kotlin and C++" (2026-12-03).
- **Built from:** R25, filed as `research/runs/2026-12-03-R25-go-rust-cpp.md`, its C++ sections
  and facts table as leads, each found again at the compilers', CMake's, Microsoft's, vcpkg's,
  Conan's, GoogleTest's and CISA's own pages. What C++ shares with C, such as Meson, hardening
  flags, sanitizers, analyzers and fuzz targets, stays in `c-coding`, `c-build` and
  `c-security`, which the module names rather than repeats, citing their facts `cb-c-std`,
  `cb-clang-tidy`, `cb-openssf`, `cb-libfuzzer` and `csec-cisa`. The C++98 part of
  `legacy-languages` isn't part of this.
- **Sources:** 21 facts, each quote found at its source on 2026-12-03 by `facts.verify`. C++26's
  status rests on two secondary sources, since iso.org answers 403: Herb Sutter's trip reports
  and Mateusz Pusz's post. The module says so where it states them.
- **Found while checking:**
  - Herb Sutter isn't the committee's convenor now: his blog says he chaired it from 2002 to
    2025 and writes in a personal capacity. His November report says the ballot "did not pass
    unanimously" and was sent back; "failed" and the close on 2026-10-23 come from Pusz's post,
    which quotes the C committee's convenor. The module cites both.
  - MSVC Build Tools 14.52, in Visual Studio 2026 18.12, made `/std:c++23` a stable switch, by
    its release notes; R25 doesn't say so. Microsoft's `/std` page still lists only
    `/std:c++23preview`. With `import std`, that is a second place where Microsoft's pages
    disagree, and the module states both sides of each.
  - libstdc++ now defines `_GLIBCXX_ASSERTIONS` by default without optimization and not with
    it, so a debug build catches what a release build misses unless the macro is named. R25
    lists the macro but not this default.
  - Clang 18.1 over GCC 13's libstdc++ has no `std::expected` at `-std=c++23` (tried
    2026-12-03, Ubuntu 24.04), so the module's example builds with GCC 13.3 only, and the
    module says to build each compiler and library pairing in CI.
  - LLVM's release page answers with a compressed body the checker can't read, so LLVM 23.1.7
    comes from the release announcements on LLVM's Discourse; vcpkg's tag comes from `git
    ls-remote`, as GitHub's pages answer 403.
  - R25's mistakes for assistants rest on secondary sources and the C++ Core Guidelines. The
    module lists only cases a compiler's or tool's own documentation settles, and quotes
    nothing from the Guidelines, whose license allows only personal or internal business use.
  - "The Case for Memory Safe Roadmaps" (2023) is a PDF the checker can't search, so the module
    cites the 2025 bad-practices page for the roadmap date and its exemption for products whose
    support ends before 2030, and leaves the six roadmap elements out.
- **Left out, for room or for want of a primary source:** Catch2's version (3.16.1, verified),
  ASan's container annotations, doctest, AFL++ (R25 found no year for 5.03c), Google's Android
  data (a vendor's), and the detail of safety profiles.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  examples ours. The C++ example built with GCC 13.3 at `-std=c++23 -Wall -Wextra -Wpedantic
  -Wconversion -Werror` and ran under ASan and UBSan; the CMake example configured, built and
  passed CTest with CMake 3.28.3, Ninja and GCC 13.3. `skillcheck --examples` doesn't check
  C++ or CMake blocks. `cpp-coding` at 15,892 characters; a router row; the description left
  at 250 characters, without naming C++, as it has no room; seven trigger evaluations.
- **The old copy:** none. No claude.ai skill named `cpp-coding` is in the roadmap's
  *Rebuilding the owner's older skills* or the decisions of 2026-11-11, and this session's
  synced copies hold none, so nothing is deleted after the merge.
- **Not run:** `--triggers cpp-coding`, by hand only.

## 2026-12-03 — R16c filed

- **Asked, by the owner:** "run R16c" (2026-12-03), in this session.
- **Checked:** 5 of its primary claims, each at its source on 2026-12-03; all held. The rest
  are checked when the modules are built.
- **What it reaches:** enough for `google-sheets-and-apps-script` first, then `excel-modeling`,
  `power-query-and-dax` and `office-scripts-and-add-ins`. Google's pages disagree on whether
  Rhino still runs, and on XLOOKUP's no-match result; a module states both sides.
- **Licenses that bind the modules:** Google's developer docs are CC BY 4.0 with code under
  Apache-2.0; Office Add-ins and Office Scripts docs are CC BY 4.0 with code under MIT; the
  support sites and the ICAEW Financial Modelling Code have no open license, so they are
  paraphrased and quoted briefly.

## 2026-12-03 — A catalog's owner email as the place to report a problem

- **Asked, by the owner:** "H2 change the tool" (2026-12-03), answering the private
  companion's audit: its colleagues can't open its repository's issues, and every skill's
  reporting section had to name them.
- **Changed:** `skillcheck` reads the catalog's `owner.email`, a field the marketplace format
  already has. Where it holds an address, the shared section says to send the report by email
  to it; otherwise it names the issues page as before, word for word, so no shipped skill
  changes. `--new` writes whichever applies.
- **Why the owner field:** it's the catalog's own statement of who owns it, it needs no new
  field that `claude plugin validate --strict` might refuse, and this repository's catalog
  names no email, so its route stays the issues page.
- **Checked:** four new tests (923 in all, 100% coverage), and the issues wording compared
  byte for byte before and after. mutmut 3.8.1 on `core/reporting.py`: 109 of 116 mutants
  killed; the 7 that survived are equivalent (an encoding of `None` or `"UTF-8"` where
  `"utf-8"` stands, and `rstrip("XX/XX")` for `rstrip("/")`), five of them in code this change
  doesn't touch.
- **Who merges:** the owner, since it changes `AGENTS.md`.

## 2026-12-03 — Lessons L21, L22, L33, L34, L51 and L59 to L79 to the archive

- **Asked, by the owner:** "archive the lessons" (2026-12-03), recommended as keeping
  `ROADMAP.md` short and losing nothing.
- **Moved, verbatim, to `archive:2026-12-03/roadmap-lessons-taken-in.md`:** the 26 lessons
  marked taken in, each now a rule, mistake, audit row and reason in its module. Their numbers
  still resolve there, and `docs/archive.md` indexes the file.
- **Stays on `main`:** L58, which waits for `wall-displays`.

## 2026-12-03 — `coding`'s `go-coding` and `rust-coding`, built from R25

- **Asked, by the owner:** "id like to do as many as we can right now" (2026-12-03), of the
  planned modules with research filed.
- **Built from:** R25, filed as `research/runs/2026-12-03-R25-go-rust-cpp.md`, its facts table
  and findings as leads, each found again at the Go or Rust project's own pages, the tools'
  docs and the registries. Errors, concurrency and the supply chain stay with
  `error-handling`, `performance-and-concurrency` and `supply-chain-security`, which the
  modules name rather than repeat.
- **Sources:** 40 facts, 23 in `go-coding` and 17 in `rust-coding`, each quote found at its
  source on 2026-12-03 by `facts.verify`.
- **Found while checking:**
  - R25 reads Go 1.27's JSON change as stricter defaults reaching `encoding/json`. The release
    notes say v1's marshaling and unmarshaling behavior is preserved and only its error text
    may differ; rejecting invalid UTF-8 and duplicate names is `encoding/json/v2`'s own
    default. The module says so, and its mistake is a test that compares error strings.
  - R25 gives Cargo's lockfile advice as "do what is best for your project". The same 2023
    post also suggests committing `Cargo.lock` as the starting point and testing against the
    latest dependencies either way; the module states all three.
  - Tokio's 1.53.x LTS line has an MSRV of 1.71, like 1.51.x; R25 gave it only for 1.51.x.
  - golangci-lint's install advice, which R25 left unverified: its docs recommend the release
    binary over `go install` and `go tool`. Those docs are GPL-3.0, so the module paraphrases
    them and quotes none; its version comes from proxy.golang.org.
  - R25's claims about assistants' mistakes in Rust rest on secondary sources. The module lists
    only cases where Rust's own documentation defines the right behavior: edition 2024's
    `unsafe` changes, `restriction`, `style_edition`, doctests under nextest, and the
    newest edition. R25's 2021 Copilot study is not used. Go's list rests on the Go team's own
    post.
  - The standard's Rust row (1.99.1, and `Cargo.lock` "committed for libraries too") is out of
    date, as R25 found. It is reported to the owner separately, not changed here.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  examples ours, the Go code compiled, vetted and run under go1.27.4 with staticcheck 2026.2.2
  added by `go get -tool`, the Rust code built, tested and linted with Clippy under rustc 1.97,
  edition 2024; `go-coding` at 15,949 characters and `rust-coding` at 15,500; router rows,
  the description at 244 characters naming Go and Rust; seven trigger evaluations each.
- **The old copies:** the owner's claude.ai skills `go-coding` and `rust-coding` have these
  modules' names. This session's synced copies include neither, so what depends on them
  couldn't be searched; the decision of 2026-11-11 records that the old `go-coding` names
  `testing-patterns` and the old `rust-coding` has a file named `error-handling`. The owner
  asked for the merge before deleting them ("can you merge?", 2026-12-03), so both are deleted
  after it (`docs/authoring-a-skill.md`, item 12).
- **Not run:** `--triggers go-coding` and `--triggers rust-coding`, by hand only.
- **Released as 0.1.47,** with `php-coding` and `ruby-coding` (#244), `data`'s `sql-craftsman`
  (#243), `architecture-and-design` (#242), lessons L59 to L79 (#241), R13, R14, R19b and R25
  filed (#239, #240) and the upkeep (#238). `src/skillcheck/core/` is unchanged since 0.1.45,
  so that release's mutation run stands.

## 2026-12-03 — `coding`'s `php-coding` and `ruby-coding`, built from R13

- **Asked, by the owner:** "id like to do as many as we can right now" (2026-12-03), of the
  planned modules with research filed.
- **Built from:** R13's PHP and Ruby sections and its facts table, as leads
  (`research/runs/2026-12-03-R13-java-kotlin-php-ruby-perl.md`, in #240). Each claim used was
  found again at a primary source. `error-handling`, `logging-libraries`, the testing skill's
  `testing-patterns` and `security`'s `supply-chain-security` are pointed to, and their facts
  named, not repeated. `logging-libraries` no longer calls PHP and Ruby modules planned.
- **Sources:** 47 facts, 23 in `php-coding` and 24 in `ruby-coding`, each quote found at its
  source on 2026-12-03: php.net's support, release and manual pages, PHP-FIG, PHP-CS-Fixer's
  rule-set index, PHPStan, Rector, PHPUnit, Pest, Composer's docs and blog, Laravel, Symfony
  and Packagist; ruby-lang.org's branches and release posts, docs.ruby-lang.org, the issue
  tracker, RuboCop, Standard, Sorbet, Brakeman, rubyonrails.org, the Rails Guides, the RubyGems
  guides and RubyGems.
- **Found while checking:**
  - R13 lists a cooldown on new releases among Composer's defaults. Composer's own docs say
    its period "Defaults to null (no cooldown period)", and the 2.11 post that it "is not
    enabled by default": only advisory and malware blocking are on.
  - Rails' maintenance page reads as R13 says: 8.1's bug fixes until 2026-10-10, its security
    fixes until 2027-10-10, and 8.0's security fixes until 2026-11-07. The same page also says
    support is extended for the previous release when no release comes in a year, and no
    series has followed 8.1.0, so the module states both and doesn't call 8.1's bug fixes
    ended. No release-team post was found to settle it.
  - R13 sourced Pest 5's PHP floor to Packagist; Pest's documentation states it. Ruby 4.0's
    release notes also remove process creation by `Kernel#open` with a leading pipe, which R13
    didn't report and the module uses.
  - Brakeman's license, which R13 names, makes it free for non-commercial use only; the module
    says so.
- **Left out:** Veracode's study, a secondary source; WordPress Coding Standards against
  PHP_CodeSniffer 4, for want of a home and space; Laravel 13's and Symfony 8's features, and
  Minitest 6 and RSpec 4 changes, which R13 didn't cover; Ruby 4.1's preview; Kamal and Solid
  Queue; the tool versions R13 gave for bundler-audit, Kamal and rubocop-rails.
- **Licenses:** the PHP manual is CC BY 3.0, quoted briefly with its notice in Sources. The
  Rails Guides are CC BY-SA 4.0: two short quotes, attributed, and nothing adapted; the
  controller example is ours. Every example and command is ours.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  `php-coding` 15,960 characters and `ruby-coding` 15,688; the router rows, the description and
  the scope line name them, the description at 250 characters; seven trigger evaluations each.
  `--examples` has no PHP or Ruby checker, so the PHP block passed `php -l` (PHP 8.3.6) and the
  Ruby blocks `ruby -c` (3.3.6), and the `findUser` and `read_settings` examples were run. No
  old copy of either module is in this session's `~/.claude/skills/synced/`.
- **Not run:** `--triggers php-coding` and `--triggers ruby-coding`, by hand only.

## 2026-12-03 — `data` and its `sql-craftsman`, built from R14

- **Asked, by the owner:** "id like to do as many as we can right now" (2026-12-03), of the
  planned modules with research filed.
- **Built from:** R14, `research/runs/2026-12-03-R14-data-sql.md` (filed in pull request #239),
  as leads. A new skill in the `engineering` plugin, as `ROADMAP.md` planned, Apache-2.0, at the
  plugin's version. `.claude/settings.json` gains only its `skillOverrides` line. The module
  names `coding`'s `cs-sql-params` and `js-sql-params` rather than repeating them, and points to
  `epicor-kinetic` for BAQs and company filters.
- **Sources:** 19 facts, each quote found at its source on 2026-12-03: Microsoft Learn's T-SQL,
  SqlClient, ODBC, EF Core and lifecycle pages, the PostgreSQL documentation and versioning
  page, SQLite's and DuckDB's documentation, SQLFluff's dialect list, Flyway's license file and
  Liquibase's announcement.
- **Found while checking:**
  - Microsoft Learn's SqlClient lifecycle page now lists 8.0 (released 2026-11-26, short-term
    support), so R14's "Learn still names 7.1.2" no longer holds; the fact cites Learn, not the
    NuGet registry.
  - R14 sourced PostgreSQL's row-level security bypass to an Azure architecture page; the
    PostgreSQL documentation states it, and the module cites that.
  - R14 found the retry rule for snapshot conflicts in the row-versioning guide; SqlClient's
    retry page adds that the whole transaction is retried, not the statement.
  - R14 gave SQLite and DuckDB versions only; their own documentation gives the differences the
    module uses: SQLite's foreign keys are off on each connection, and one DuckDB process
    writes a file.
  - SQLFluff 4.5.0's identifier rule fails Microsoft-style PascalCase names under its default
    policy, so the module's `.sqlfluff` sets `pascal` and ignores system names. Both SQL
    examples pass `sqlfluff lint` 4.5.0 with that file.
  - Maven Central answered 429, so Flyway's license is cited from its repository's license
    file, not R14's parent POM.
- **Left out:** R14's mistakes of AI assistants rest on one arXiv paper (secondary); the module
  lists the mistakes against the Microsoft or PostgreSQL page that defines the right behavior,
  with no claim about how often assistants make them. Also left out: the PostgreSQL wiki's
  advice (community-edited), data formats, validation libraries and ORMs (a later module), and
  deadlock handling, statistics upkeep and zero-downtime migrations, which R14 didn't cover; the
  module says so.
- **The old copy:** the owner's claude.ai skill `sql-craftsman` is this module's predecessor.
  This session's synced copies don't include it, so what depends on it couldn't be searched.
  The owner deletes the old copy once this merges (`docs/authoring-a-skill.md`, item 12).
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  the examples are ours; 15,962 characters; the router row and scope line name it; the
  description at 242 characters; seven trigger evaluations.
- **Not run:** `--triggers sql-craftsman`, by hand only.

## 2026-12-03 — `architecture`'s `architecture-and-design`, built from R19b

- **Asked, by the owner:** "id like to do as many as we can right now" (2026-12-03), of the
  planned modules with research filed.
- **Built from:** R19b
  (`research/runs/2026-12-03-R19b-architecture-planning-and-contracts.md`, filed in pull
  request #239) and R19's MADR finding
  (`research/runs/2026-12-02-R19-architecture-api-planning-optimization.md`), as leads. Each
  fact was found again at a primary source: martinfowler.com, Microsoft's Azure Architecture
  Center, DORA, Evans' DDD Reference, c4model.com, arc42.org, MADR, Nygard's post, the
  projects' own READMEs and docs, the two arXiv abstracts, the HotOS '23 paper, Anthropic's
  and Claude Code's pages, the Thoughtworks Radar, docs.pact.io and RFC 9413. It cites the
  standard's *The decisions inside the shape*, *Project shapes and layout* and dimension 10
  rather than restating them, and names `tp-pact`, `cicd-parallel-change`, `api-protobuf` and
  `docs-github-diagrams` rather than repeating them.
- **Sources:** 21 new facts, each quote found at its source on 2026-12-03. Two rest on PDFs,
  the DDD Reference and the HotOS paper, whose quotes were found with `pdftotext`; the
  freshness check reads them by hand.
- **Found while checking:**
  - The arXiv 2609.20804 figures R19b quotes (11.6 points for the weaker model, about 30%
    cheaper for the stronger) aren't on the abstract page it cites; the module states the
    abstract's own finding and gives no number.
  - Service Weaver's README plans the archive for 2025-06-06; R19b's 2026-03-04 comes from
    GitHub's banner, which answers 403 here. Structurizr Lite's README says it gets no more
    updates but gives no archive date, and the docs list binaries at v2026.09.19, not R19b's
    v2026.10.26. The module gives neither date nor version, and leaves Service Weaver out.
  - The fitness-function definition R19b quotes came through InfoQ, a secondary source; the
    book's own site says only "with as much automation as possible", which the module uses.
  - C4's "No, particularly for long-lived documentation" is on the code diagram page, not its
    FAQ. Every quote R19b marked "(fetch)" that the module uses was found word for word.
  - Packwerk, which Shopify's 2020 post planned to open-source, has its own public README.
- **Left out, for the 16,000-character budget:** the Well-Architected pillars and AWS's
  2026-11-16 restructure, hexagonal and clean architecture (no measured outcome found), METR's
  productivity studies, Prime Video's case (secondary only), the planning papers before 2026,
  and tool versions. R19b's API findings (filters, CORS, API keys, AIPs) are `api-patterns`'
  to take in, and differential property tests are `testing`'s.
- **The old copy:** `ROADMAP.md` gives the old claude.ai skill `code-standards` five new homes,
  and this module is the last of them. It isn't among this session's synced copies, as the
  2026-10-16 entry found, so nothing that depends on it could be searched. The owner deletes
  the old copy once this merges (`docs/authoring-a-skill.md`, item 12).
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  arc42 named and linked, none of its text adapted; Fowler's site quoted briefly; the
  import-linter contract is ours, run against a sample package, and passes `--examples`;
  15,886 characters; the router row, scope line and description name it, the description at
  243 characters; seven trigger evaluations; `api-patterns` now names it without "planned".
- **Not run:** `--triggers architecture-and-design`, by hand only.

## 2026-12-03 — Lessons L59 to L79 taken in

- **Asked, by the owner:** "do A" (2026-12-03): take in every lesson in `ROADMAP.md` marked
  waiting, module shipped. That is 21 lessons, L59 to L79; L58 waits for `wall-displays`,
  which isn't built.
- **Taken in, by module,** each in the module's own style, with a Why entry citing the lesson:
  - `usability-review` (L59, L67, L77): scheduled work's status in its own hours, the next
    check as a clock time, an empty state that says when data comes; strings searched for
    internal terms; records moved into another repository filed by its own session.
  - `gui-testing` (L60, L74): the real program run offscreen from an empty home folder, with
    outside commands refused; screenshots at fixed times of day and across a restart.
  - `visual-theme` (L61, L71): a second signal seen at the text's size and distance, categories
    that differ in lightness, and colors chosen again on a live theme change.
  - `interface-patterns` (L62, L73): every error in one pass, range checks with parsing; one
    list per subject, widened by columns.
  - `html-coding` (L63): focus kept clear of a sticky footer or save bar, by
    `scroll-padding-bottom`, with a browser test.
  - `writing-style` (L64, L65): one word for one thing in interface text; a README's first
    screen.
  - `windows-and-dialogs` (L66): at launch, at most one dialog, the rest a banner.
  - `error-responses` (L68): a desktop or command-line message maps the cause, never a raw
    exception, and an argument error names the option as typed and points to `--help`.
  - `command-line-interfaces` (L69, L70): output another program parses is a contract; progress
    throttled, with no carriage returns off a terminal.
  - `settings-and-options` (L72): a value from a known list is chosen, never typed.
  - `leaked-data` (L75, L76): a purge list from every version, blob IDs for a path that stays,
    a rehearsal on a fresh mirror, and a check that the rewritten tip's tree is today's.
  - `releases-and-versions` (L78): a provenance check knows the repository by its ID, and the
    release test runs the installed hook on the published release.
  - `skill-builder` (L79): a plugin's source is the narrowest folder holding its skills, and an
    install is measured as a colleague would make it.
- **New facts:** `filter-repo-blob-ids` (git-filter-repo's manual), `vt-theme-change` (Qt's
  and libadwaita's documentation), `repo-identifier` (Sigstore Fulcio's OID document) and
  `sb-plugin-copy` (Claude Code's plugin loading page).
- **Left waiting:** none of the 21.
- **Room made:** every module stays within 16,000 characters, trimmed in introductions,
  restated advice, long quotes, fact descriptions and Sources rows, with no rule dropped.
- **Checked:** every new or changed fact's quote, 17 rows, found at its source on 2026-12-03
  by `skillcheck`'s verify; `skillcheck .`, the tests, the examples, the dependency map and
  Vale, as the pull request lists. Trigger evaluations weren't added.

## 2026-12-03 — R13 and R25 filed

- **Asked, by the owner:** "you run R19b R25 R13 R14" (2026-12-03).
- **Checked:** 6 of R13's primary claims and 7 of R25's, each at its source on 2026-12-03; all
  held. R25's C++26 ballot findings rest on secondary sources and weren't checked. The rest are
  checked when the modules are built.
- **What they reach:** R13 is enough for `php-coding` and `ruby-coding`, then `java-coding` and
  `kotlin-coding`; R25 for `go-coding` and `rust-coding`, with `cpp-coding` thinner while C++26
  is unpublished.
- **Found against the standard:** its Rust row names 1.99.1 as current (1.100.1 since
  2026-11-27), and says `Cargo.lock` is committed for libraries too, where Cargo's own advice
  since 2023 is to do what is best for the project. The standard changes only by an approved
  proposal, so these are reported to the owner, not applied.
- **Licenses that bind the modules:** the C++ Core Guidelines allow only personal or internal
  business use, so rule titles are quoted briefly and nothing is adapted; golangci-lint's docs
  are GPL-3.0, so they are paraphrased; OpenRewrite's Java migration recipes are under the
  Moderne Source Available License, which the module states.

## 2026-12-03 — R14 and R19b filed

- **Asked, by the owner:** "you run R19b R25 R13 R14" (2026-12-03), in this session rather
  than in claude.ai chats.
- **Checked:** 6 of R14's primary claims and 5 of R19b's, each at its source on 2026-12-03; all
  held but one, the archived dates of Structurizr Lite and Service Weaver, which this session
  can't read. R14 called Microsoft.Data.SqlClient's newest stable release contested; NuGet's own
  index settles it as 8.0.0. The rest are checked when the modules are built.
- **What they reach:** R14 is enough for the `data` skill's `sql-craftsman`, short of deadlock
  handling, statistics upkeep and zero-downtime migrations from a primary source. R19b is enough
  for `architecture-and-design`; it found no controlled study comparing a modular monolith with
  microservices, and says so rather than filling the gap.
- **Licenses that bind the modules:** the arc42 template is CC BY-SA 4.0, so the module links
  it and adapts none of its text; Liquibase from 5.0 is FSL-1.1-ALv2, which the module states
  rather than calling it open source.

## 2026-12-03 — `linux-gaming`'s `linux-gaming`, built from R15b

- **Asked, by the owner:** "id like to do as many as we can right now" (2026-12-03), of the
  planned modules with research filed.
- **Built from:** R15b's section 4.1 and its facts table, as leads; R15 adds nothing on gaming.
  A new skill in a new catalog plugin, `personal`, as `ROADMAP.md` planned, at the other
  plugins' version, Apache-2.0. `.claude/settings.json` gains only its `skillOverrides` line.
- **Sources:** 23 facts, each quote found at its source on 2026-12-03: Valve's Proton README,
  changelog and Steamworks pages, GE-Proton's README, Bazzite's documentation, Bottles' and
  DXVK's documentation, gamescope's README, Kernel Newbies and the ntsync patch series, and
  `git ls-remote` for Proton, GE-Proton, Lutris, Heroic and Bottles. GitHub's release pages
  answered 403 to this session, so the two release-note facts cite each page with a
  newreleases.io copy of its text beside it, which is where the quote was found.
- **Found while checking:**
  - The Fedora wiki page R15b cites for ntsync is a rejected Change proposal, so it doesn't
    show Fedora loading the module by default. Linux 6.14 is taken from Kernel Newbies.
  - R15b found no current Lutris, Heroic or Bottles versions, only that Bazzite shipped Lutris
    0.5.22 in March 2026; their tags give 0.5.23, 2.22.4 and 67.7.
  - What R15b found only at secondary sources is on Valve's own pages: kernel-mode anti-cheat
    ("Kernel-space solutions are not currently supported"), the four Deck ratings, and that
    Deck and Steam Machine ratings are set separately. The English Steamworks page carries the
    Easy Anti-Cheat wording R15b read in French.
  - R15b's "not found" on how a version is forced per game is answered by GE-Proton's README
    and Bazzite's docs; on Bottles, by its docs (Flatpak only).
  - ntsync's large gains are the patch author's own table, against upstream Wine. No primary
    source states the gain over Proton's fsync, so the module says why to expect less and to
    measure, and gives no figure.
- **Left out, with no primary source this session could read:** ProtonDB's tiers and method
  (its site renders by JavaScript), Bazzite's current version and Fedora base, the NVIDIA
  driver version, DXVK's version, GE-Proton's HDR variables, Proton 11's release date and the
  Steam news posts (also rendered by JavaScript).
- **The old copy:** the owner's claude.ai skill `linux-gaming` has this skill's name. This
  session's synced copies don't include it, so what depends on it couldn't be searched, and the
  old `linux-troubleshooting` and `log-parser` gaming material couldn't be read. The merge waits
  for the owner to delete the old copy (`docs/authoring-a-skill.md`, item 12).
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  commands are ours and pass `--examples`; 15,900 characters; the router row and scope line
  name it; the description at 245 characters; seven trigger evaluations.
- **Not run:** `--triggers linux-gaming`, by hand only.
- **Released as 0.1.46,** with `api-patterns` (#235), `cloud`, `infrastructure-as-code` and
  `kubernetes` (#236), and R19 and R15b filed (#233). `src/skillcheck/core/` is unchanged since
  0.1.45, so that release's mutation run stands.

## 2026-12-03 — architecture's api-patterns, built from R19

- **Asked, by the owner:** "id like to do as many as we can right now" (2026-12-03).
- **Built from:** R19, with each lead found again at a primary source: RFCs and IETF drafts,
  the OpenAPI, AsyncAPI, JSON Schema, GraphQL and Protobuf specifications, Microsoft's Azure
  and Google's AIP guidelines, Zalando's guidelines, Standard Webhooks, OWASP, gRPC, Buf,
  Spectral's source and Redocly's docs. Lessons L21, L22, L33 and L34 are taken in and cited.
- **Sources:** 21 new facts, each quote found at its source on 2026-12-03, and `coding`'s
  `eh-rfc9457` named, not repeated. Error bodies stay in `error-responses`.
- **Found while checking:** GraphQL's latest edition is September 2026, released 2026-11-12,
  not R19's September 2025, and a GraphQL over HTTP specification shipped the same week, with
  its own media type. OAuth 2.1 is at draft -17, not -16. The JWT BCP's successor is in the RFC
  Editor's queue, still unpublished. Standard Webhooks' asymmetric identifier reads `v2a` with
  a `v1a` footnote, so the module covers symmetric signing only. R19's QUERY preflight caveat
  rested on a blog; RFC 10008 itself states it. Spectral's 3.2 support rests on its source
  (`oas3_2` in its formats), since its release notes are on GitHub's pages, which answer 403
  here. Left out: Protobuf edition 2026, contested; R19's secondary claims on OpenAPI 3.2.1's
  content and the Idempotency-Key error table's source, replaced by the draft's own text.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes,
  Zalando's only briefly; the webhook receiver is ours and passes `--examples`; 15,783
  characters; the router row, scope line and description name it, the description at 247
  characters; seven trigger evaluations. No synced copy of the old `api-patterns` is in this
  session's `~/.claude/skills/synced/`, so none was found to depend on it; the owner deletes
  the old copy once this merges. Its Epicor material is `epicor-kinetic`'s.
- **Not run:** `--triggers api-patterns`, by hand only.

## 2026-12-03 — `operations`' `cloud`, `infrastructure-as-code` and `kubernetes`, built from R15b

- **Asked, by the owner:** "id like to do as many as we can right now" (2026-12-03).
- **Built from:** R15b, and R15 for Kubernetes' release dates, ingress-nginx's retirement and
  the Gateway API, each lead checked again at a primary source. kubernetes.io, which R15b
  couldn't reach, was fetched for every Kubernetes fact. `docker-containers`, `linux`,
  `networking-security` and `git-workflows`' `ci-cd` are pointed to, not restated.
- **Sources:** 66 new facts, all verified at their sources on 2026-12-03: 23 in `cloud` (AWS,
  Microsoft Learn, Google Cloud and CIS pages), 19 in `infrastructure-as-code` (HashiCorp's
  documentation and changelog, OpenTofu's documentation, blog and license, the CVE record, and
  tags and PyPI for versions), and 24 in `kubernetes` (kubernetes.io, helm.sh, the EKS, AKS and
  GKE pages, CIS, and tags).
- **Found while checking:** several versions had moved since R15 and R15b: Terraform is at
  1.17.3 (2026-12-02), not 1.16.6; OpenTofu at 1.13.11; Helm at 4.3.2, not 4.3.1; the Gateway
  API at v1.7.0, past R15's v1.5; Trivy at v0.77.0, not v0.76.2; and Checkov's 3.4.14, which
  R15b couldn't confirm, is on PyPI. CIS's Google Cloud Platform Foundation is at 5.0.1, not
  5.0.0, and CIS lists GKE at 2.1.0, not R15b's v1.9.0. R15b sourced the Trivy compromise to a
  third party's issue; the module cites the CVE record GitHub filed (CVE-2026-33634), and EKS's
  14 and 12 months to AWS's own page rather than R15b's secondary one. The NSA/CISA guide's PDF
  host refused the checker, so its version is cited from the Kubernetes blog's note on it.
- **Left out:** Bicep, Pulumi and the AWS CDK, which the research didn't cover; Kustomize and
  kube-bench versions; budget-action prices and the study of assistant-written Terraform, which
  R15b had only from secondary sources.
- **Licenses:** CIS Benchmarks are linked and their versions stated, with none of their text
  adapted (CC BY-NC-SA 4.0). Kubernetes' documentation is CC BY 4.0; the rest are short quotes
  with facts in our own words. Every example is ours.
- **Review, against `docs/authoring-a-skill.md`:** `cloud` 15,987 characters, `kubernetes` 15,918
  and `infrastructure-as-code` 14,823; Vale finds nothing; the YAML and shell examples pass
  `--examples` (HCL has no checker); router rows, scope line and description updated, the
  description within 250 characters; seven trigger evaluations each.
- **Not run:** `--triggers cloud`, `--triggers infrastructure-as-code` and
  `--triggers kubernetes`, by hand only.

## 2026-12-02 — R19 and R15b filed, and R19b for what R19 didn't reach

- **Asked, by the owner:** to run R19 and R15b (2026-12-02), to replace the old claude.ai skills
  `code-standards`, `api-patterns` and `linux-gaming`, and to plan the operations modules.
- **Checked:** 10 of R19's primary claims and 10 of R15b's, each at its source on 2026-12-02;
  all held but one, Steam's rating page, which can't be read by script. The rest are checked
  when the modules are built, as `research/README.md` says.
- **What they reach:** R19 settles REST design, API specifications and API security, enough
  for `api-patterns`. It reports architecture, planning with AI agents, refactoring and contracts
  as not covered, so `architecture-and-design` waits for R19b. R15b's cloud and
  infrastructure-as-code findings rest on vendors' own pages; its Linux gaming findings are
  mostly secondary and its Kubernetes findings couldn't reach kubernetes.io, so those modules'
  facts are found at primary sources while they're built.
- **Licenses that bind the modules:** CIS Benchmarks are CC BY-NC-SA 4.0, so the modules link
  and paraphrase them and adapt none of their text; Zalando's guidelines are contested between
  CC BY 4.0 and CC BY-SA 4.0, so they are quoted briefly only.

## 2026-12-02 — R16c and R15b before the spreadsheet, gaming and operations modules

- **Asked, by the owner:** build the Excel modules, `linux-gaming`, and `kubernetes`, `cloud`
  and `infrastructure-as-code` (2026-12-02).
- **Found:** the research filed for them doesn't cover them. R16 reports Power Query M, Office
  Scripts, the Power Platform and workbook design as not covered; R15 reports Linux gaming and
  cloud baselines as not found, and gives Kubernetes and infrastructure as code versions without
  practice. Building from them would put unsourced advice in modules.
- **Chosen:** two follow-up prompts, the owner's choice of two over one or three. R16c covers
  Google Sheets and Apps Script first and Excel second (the owner's choice, 2026-12-02), so
  `ROADMAP.md` gains `google-sheets-and-apps-script`. R15b covers gaming and the operations
  topics. The modules wait for their results.

## 2026-12-02 — The freshness issue's facts, and pages checked by hand

- **Asked, by the owner:** "Fix #169's facts", chosen on 2026-12-02 from a review of open work.
- **Changed at the source, so the skills changed:** Claude Code Review can count toward
  approvals through a Claude approvals policy file; a project's cloud threads load repository
  skills except older threads, a repository named with a leading dot and self-hosted runners;
  `AnalysisLevel`'s default follows the target framework; Spring Framework 7.1.0 is released;
  OpenTelemetry logs are stable in Go, PHP and Rust; four package versions moved on.
- **The claim held, the source moved:** Cursor's AGENTS.md and plugin-trust wording, Vale's
  package wording, GMP's address, PubMed's pages (now its E-utilities API), anyhow's and
  semantic_logger's READMEs (raw files, since GitHub's pages answered 403 to this session).
- **Checked by hand:** `BY_HAND` takes an entry with a slash as the start of a source, so one
  page can be marked without its host: OpenAI's blog post, whose usage policies still read. Nine
  publishers' hosts and IEEE's DOI prefix joined it; each answered 403 in the run of 2026-11-30.
  The decision of 2026-11-26 rejected a per-row mark, and a page entry keeps to that.
- **Checked:** every one of the 39 facts touched, at its sources on 2026-12-02; the hand-checked
  ones keep the quotes a person checks when they fall due.
- **Released as 0.1.45.** Its mutation run, mutmut 3.8.1 on `facts.py` with `test_facts.py`,
  made 424 mutants: 377 killed, 30 survived and 17 reached by other test files only. None of
  the survivors is in `_by_hand` or on a line this change touched. The three in `fetch_text`
  spell a header or a codec name in another case, which changes nothing a run sees.

## 2026-12-01 — `agent-engineering`'s `multimodal-pipelines`, built from R32

- **Asked, by the owner:** "do the next modules" (2026-12-01), the second after
  `agent-harness`.
- **Built from:** R32, with its leads checked again at their sources; R31's and R31b's speech
  leads where they overlap.
- **Sources:** 20 new facts, each quote found at its source on 2026-12-01: model cards and
  license files, Anthropic's, OpenAI's and Google's documentation, ffmpeg, PyAV, MoviePy,
  PaddleOCR and SpeechRecognition, and the GDPR's definition as retained in UK law (EUR-Lex
  returned nothing to the checker).
- **Found while checking:** R32 named an OmniDocBench leader that the benchmark's current
  version contradicts, so the module names no OCR leader and says to compare figures from one
  run. Piper's license is in `COPYING`, not the `LICENSE.md` R32 cited. Real-time voice, in the
  planned scope, isn't covered: R32 gave nothing checkable on it, so the roadmap row drops it.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes; the
  ffmpeg commands are ours and pass `--examples`; 12,400 characters; the router row and scope
  line name it; seven trigger evaluations.
- **Not run:** `--triggers multimodal-pipelines`, by hand only.
- **Released as 0.1.44,** with `agent-harness` (#225). `src/skillcheck/core/` is unchanged
  since 0.1.38, so that release's mutation run stands.

## 2026-12-01 — `agent-engineering`'s `agent-harness`, built from R31 and R31b

- **Asked, by the owner:** "do the next modules" (2026-12-01), after `model-choice`.
- **Built from:** R31 and R31b, and the compendium intake's LangGraph and cascade leads, each
  checked again at its source. `review-loops`' `rl-self-correct` and `agent-context-files`'
  `acf-worktree` are cited, not restated.
- **Sources:** 12 new facts, each quote found at its source on 2026-12-01: LangGraph's,
  Anthropic's and OpenAI's own documentation and source, and four papers' abstracts.
- **Found while checking:** LangGraph, the OpenAI Agents SDK and the Claude Agent SDK each had
  a newer release than R31b reported a day earlier, so the module tells the reader to pin and
  look versions up, and states none.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes; the
  LangGraph example is ours and passes `--examples`; 10,100 characters; the router row and
  scope line name it; seven trigger evaluations.
- **Not run:** `--triggers agent-harness`, by hand only.

## 2026-12-01 — `agent-engineering`'s `model-choice`, built from R31, R31b and R32

- **Asked, by the owner:** "all as recommended" (2026-12-01), of the session's recommendation to
  build `model-choice` first of the three newly researched modules.
- **Built from:** R31, R31b and R32 as leads, and the owner's reference document's claims, each
  checked again at its source. The owner's own 6 GB GPU is the worked example, by class only.
- **Sources:** 18 facts, each quote found at its source on 2026-12-01: the providers' own
  retention, terms and BAA pages; Meta's, Google's, Mistral's and OpenAI's license pages; Ollama,
  llama.cpp, vLLM and LiteLLM's documentation; and the FrugalGPT and RouteLLM abstracts.
- **Corrections found while checking:** llama.cpp's quantize README no longer has a
  bits-per-weight table, so sizing is taken from the model file, not R31's 4.89; vLLM's docs
  give no default address for its HTTP server, so the module says to pass `--host`, not what
  the default is; and llama-server's port is 9931, as R31 said and R31b denied.
- **Routing moves here** from `agent-harness`, which keeps the loop, its limits and verifiers.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  12,600 characters; the router row, scope line and description name models, the description
  at 244 characters, which drops "settings and" to fit; seven trigger evaluations.
- **Not run:** `--triggers model-choice`, which is by hand only.
- **Released as 0.1.43.** `src/skillcheck/core/` is unchanged since 0.1.38, so that release's
  mutation run stands.

## 2026-12-01 — Standard v0.52.2: the revised hallucination rate

- **Asked, by the owner:** "if you recommend, do this" (2026-12-01), of F172, which the session
  recommended because the standard cited a figure its own source has withdrawn.
- **Changed:** dimension 8 cited `arXiv:2605.17062` at 4.62% to 6.10%. Its version 4, of
  2026-11-09, read again on 2026-12-01, says "hallucination rates are 3.6-5.0% of package
  mentions (2.2-3.4% of generations)", after checking each name against the live PyPI and npm
  registries. The rule to look a name up before installing it is unchanged.
- **Applied on its own,** with the version history, the skill's version and file hash, the
  README, the roadmap and the changelog.
- **Released as 0.1.42,** with research R31b's filing (#219). `src/skillcheck/core/` is
  unchanged since 0.1.38, so that release's mutation run stands.

## 2026-12-01 — R31b filed, and draft #73 closed

- **Received:** R31b, filed as
  `research/runs/2026-12-01-R31b-models-and-agent-harnesses-follow-up.md`. Nothing shipped
  rests on it. Its primary claims held on Anthropic's Covered Models and HIPAA
  readiness, Bedrock's `aws_review`, Gemini's 55 days, OpenAI's BAA, LangGraph and worktrees.
- **Contradicted:** its correction of R31 on llama-server's port. llama.cpp's own README says
  `--port` defaults to 9931 and the server listens on `127.0.0.1:9931`; R31b read a stale
  mirror. R31 stands.
- **No further run:** R31b didn't reach local servers beyond llama.cpp, hardware, speed or
  price. Those are read from the makers' and projects' own pages when `model-choice` is built,
  which a session can do directly, rather than in a third research run.
- **#73 closed,** on the owner's word ("you figure out what to do with #73", 2026-12-01): its
  `review-loops` shipped in #140 and its `supply-chain-security` in #214. The steward's line
  naming it goes in a pull request of its own, since it changes `.claude/`.

## 2026-12-01 — R31 and R32 filed, and R31b written for what R31 didn't reach

- **Received:** research R31, attached by the owner with the R32 prompt, which matched the
  repository's copy and needed nothing. Filed as
  `research/runs/2026-12-01-R31-models-local-and-hosted-and-agent-harnesses.md`.
- **Checked:** nothing shipped rests on it. Of ten primary quotes spot-checked for the planned
  modules, nine were on their pages; Bedrock's "doesn't store or log" isn't on the page cited.
- **Not reached:** two of its nine questions (loops that check an agent's work; several agents
  at once), and providers' terms, local servers' defaults and hardware from primary sources.
  R31b asks only those, as one run, so both modules start from checked research.
- **R32 received the same day,** filed as `research/runs/2026-12-01-R32-multimodal-pipelines.md`.
  Nothing shipped rests on it. Of ten primary quotes spot-checked, seven held, two pages
  couldn't be fetched, and one claim was contradicted: PaddleOCR-VL-1.6 doesn't lead
  OmniDocBench, which has at least seven models above it and moved to v1.7. Its gaps are small
  enough for the module's build to settle, so it gets no follow-up run.

## 2026-12-01 — Voice, image and video pipelines queued, reversing their exclusion

- **Asked, by the owner:** "Voice, image and video pipelines queue these next" (2026-12-01).
  This supersedes the "Left out" line of the 2026-11-30 entry below.
- **Planned:** `multimodal-pipelines` in `agent-engineering`, beside `model-choice`: speech to
  text, images and documents for vision models, frames and audio from video, text to speech,
  real-time voice, and the licenses and privacy rules on media. Choosing a model in general
  stays `model-choice`'s, and recording law stays with R18.
- **Research:** R32, one run, after R31. The owner's reference document's section 6 and the
  compendium intake's two broken calls (`moviepy.editor`, `recognize_google`) are its "What we
  believe".

## 2026-11-30 — `model-choice` planned, and R31 written for it and `agent-harness`

- **Asked, by the owner:** after attaching a reference document on a hybrid local and cloud
  stack, "i like your recommendation of a new module", and to consolidate the research needed
  "to as few research sessions as possible" (2026-11-30).
- **Planned:** `model-choice` in `agent-engineering`: choosing a local or hosted model per
  task, what may leave the machine under each provider's terms, open-weight licenses, sizing
  hardware, running local model servers safely, and routing. Routing moves to it from
  `agent-harness`, which keeps the tool loop, its limits, state, approval and verifiers. A new
  module, not a skill: new coverage of agent work, which `agent-engineering` already holds.
- **One run for both:** R31 asks for `model-choice` first and `agent-harness` second, so one
  session serves the whole document. The document's claims, unsourced, are its "What we
  believe", with the compendium intake's LangGraph and cascade leads. MCP's revision and
  OWASP's agentic list stay with R01b, and privacy law with R18, so nothing is asked twice.
- **Left out:** the document's voice, image and video pipelines. No module plans them, and the
  compendium intake already found its video and speech code broken (`moviepy.editor`, Google's
  speech API); they wait until a task needs them. Its MCP and agent-security section is
  `ai-agent-security`'s, shipped from R01, and R01b takes what changed.
- **Kept outside the repository:** the document itself, which is the owner's. Its claims travel
  in R31's prompt, and nothing in a skill rests on it until R31 checks it.

## 2026-11-30 — `security`'s `supply-chain-security`, built from R24 and R21b

- **Asked, by the owner:** "start building" (2026-11-30), once R24 and R21b were filed.
- **Built from:** research R05, R21, R24 and R21b as leads, draft #73's structure and its
  source-build script, and lesson L51. Rebuilt from `main`, as #73's last comment planned.
- **Sources:** 23 facts, each quote found at its source on 2026-11-30 by `skillcheck`'s
  verify: the package managers' own docs for installs, hashes and scripts; the gh manual,
  Trail of Bits and pypi-attestations for provenance; OSV for pnpm's CVE-2025-69264, since
  GitHub's advisory API is closed to sessions; PinTrace's abstract; TanStack and CISA.
- **Corrections found while checking:** pnpm 11 runs only builds listed in `allowBuilds` and
  fails on others, stricter than R24's pnpm 10; PinTrace's abstract supports version anchoring
  but not R24's line that prompt instructions failed, so the module says only the first; and
  the hallucination paper the standard cites was revised to 3.6% to 5.0%, proposed as F172.
- **Scope:** the standard's dimension 8 keeps the audit rules (name lookups, age gates, unused
  dependencies, Scorecard), cited, not restated. Actions and the publishing job stay in
  `git-workflows`.
- **Review, against `docs/authoring-a-skill.md`:** facts in our own words with short quotes;
  15,990 characters; the router row, scope line and description name the supply chain, the
  description at 250 characters; eight trigger evaluations. Lesson L51 is taken in and cited.
  No repository it was drawn from is named but TanStack's, a public incident.
- **Not run:** `--triggers supply-chain-security`, run by hand only; the source-build script ran
  only as written here, not against a real dependency.
- **Released as 0.1.41,** with standard v0.52.1 (#213) and R21b's filing (#212).
  `src/skillcheck/core/` is unchanged since 0.1.38, so that release's mutation run stands.

## 2026-11-30 — Standard v0.52.1: Scorecard's twenty checks, and what its score is associated with

- **Asked, by the owner:** "approved" (2026-11-30), of F171, proposed when R21b was filed.
- **Changed:** the standard's two counts of Scorecard's checks read twenty, from its own
  `checks.md`, read 2026-11-30, whose twenty headings carry no experimental mark. R21b's
  "18" came from a paper describing one configuration. The caveat now cites `arXiv:2504.14026`:
  across 145K npm packages, adopted practices were associated with 5.2 fewer vulnerabilities,
  quoted from its abstract on 2026-11-30. R21b's earlier 2,422-package study, said to find the
  reverse, isn't on that page, so it isn't cited.
- **Applied on its own,** as the standard's changes are, with its version history and the
  skill's stated version and file hash.

## 2026-11-30 — R24 taken in: `actions-security` keeps the cache and the publish token apart

- **Received:** research R24 (supply chain: installing, verifying, publishing and scanning), run
  by the owner on prompt version 4 and attached with no message. Filed as
  `research/runs/2026-11-30-R24-installs-provenance-registries.md`.
- **Checked:** only the claims that change or confirm a shipped file, as for R16. Most of R24 is
  for `supply-chain-security` and `keeping-current`, which aren't built; it is checked then.
  R24 contradicts nothing shipped: `ci-workflows`' `uv-locked` was found again at uv's
  reference, and the install hook already pins the signer and checks the repository's ID.
- **Applied to `actions-security`:** the TanStack attack of 2026-05-11, from its postmortem,
  gives two rules. The `id-token` permission goes on a job that only publishes, with
  `cache-mode: none`; and an untrusted trigger keeps its read-only cache. R24 advised "no cache
  writes from untrusted jobs" without the two changelog entries that made that GitHub's default
  on 2026-06-26 and added `cache-mode` on 2026-09-10, found while checking it. Three facts,
  each quote found at its source on 2026-11-30 by `skillcheck`'s verify.
- **Review, against `docs/authoring-a-skill.md`:** sources are GitHub's changelog (short
  quotes) and TanStack's postmortem (no license stated: short quotes only). The module stays
  within 16,000 characters, at 15,798; the router's row and the module's opener name the cache
  and the publishing job; one trigger evaluation added. No repository is named but TanStack's,
  a public incident and the source.
- **Not run:** `--triggers actions-security`, which is run by hand only.
- **Released as 0.1.40,** with the steward's private-pin step (#207) and R24's prompt fix
  (#208). `src/skillcheck/core/` is unchanged since 0.1.38, so that release's mutation run
  stands.

## 2026-11-30 — A release reaches claude.ai only through the private catalog

- **Found:** the owner's first claude.ai try of 0.1.39's `vba-coding`, after the release at
  17:15 UTC, loaded no skill. claude.ai's marketplace is the private companion, whose catalog
  pinned both public plugins to v0.1.36: its pin pull request had waited since 0.1.37 on that
  repository's Actions billing. 0.1.36 has no `vba-coding`, and its `coding` description names
  no VBA. The chat still skipped `coding`, whose description asks to be read before any
  question about code.
- **Fixed:** the owner merged the private pin to v0.1.39 at 18:40 UTC without CI, on checks run
  locally. On the next try, claude.ai loaded `coding` and `business-apps`, then read
  `vba-coding.md` and `performance-and-concurrency.md`: a pass. `business-apps` was loaded and
  none of its modules read.
- **Decided, by the owner:** "do it" (2026-11-30): the steward's release steps end with the
  private pin pull request, and the claude.ai tries wait for the marketplace to show it synced.
  Only the owner merges this change, since it is under `.claude/`.

## 2026-11-26 — Wave 3 in `business-apps`: `excel-master`, `epicor-kinetic`, `solidworks-automation`

- **Asked, by the owner:** "do what you can on public", and that every old skill a new one
  overrides is read and either replaced, incorporated or improved (2026-11-26).
- **Built from:** the owner's old `excel-master` and `epicor-bpm`, read whole as lists of
  topics, and research R16 (`research/runs/2026-11-24-R16-office-epicor-solidworks.md`) as
  leads. The old `solidworks-automation` wasn't among the synced copies. What each covers,
  drops and corrects is in the intake,
  [research/runs/2026-11-26-intake-wave-3.md](../research/runs/2026-11-26-intake-wave-3.md).
- **Sources:** each fact checked at its source on 2026-11-26, by `skillcheck`'s own verify where
  a script can read it. Epicor's help is for customers only, so `epicor-kinetic` rests on
  Epicor's public pages and on epiusers.help posts, several by Epicor staff, and says so.
  SOLIDWORKS's API help was read in a browser; its quotes are checked by hand.
- **Licenses:** Epicor's and SOLIDWORKS's material is restricted, so each module states facts in
  its own words with links and copies nothing. Nothing from Anthropic's document skills was
  used; the old `excel-master` carried a copy of their scripts without its notice, which isn't
  carried over.
- **Examples:** the Python examples ran, against openpyxl 3.1.5, XlsxWriter 3.3.4, pandas 3.1.1
  and LibreOffice 24.2. The C#, VBA and Epicor examples can't run here and are marked unchecked;
  each module says so, and the owner runs each once and records the release and date (answer
  44, 2026-10-15).
- **Scope:** `excel-master` holds code that writes or reads workbooks. Workbooks people use,
  Power Query and DAX, and Office Scripts and add-ins didn't fit with quality, so they are
  planned as `excel-modeling`, `power-query-and-dax` and `office-scripts-and-add-ins`.
  Anthropic's `xlsx` stays on (2026-10-15), and the intake says how the two divide.
- **Routing:** the skill's description named Word alone, so in the builders' trigger runs the
  new modules' requests went to `coding`, `security` or no skill. It now names all four
  applications in 239 characters. With it, `--triggers` reached `excel-master` 5 of 9,
  `epicor-kinetic` 8 of 9, `solidworks-automation` 7 of 8 and `word-documents` 7 of 7. Every
  miss loaded `business-apps` and was answered without opening the module, the miss the
  2026-11-25 entry measured across the skills.
- **Company detail:** the old `epicor-bpm` targets the company's own ERP 10.2 update and may use
  its part numbering; both go to the private companion's planned `samscreen-epicor`. None is in
  these modules.
- **The old copies:** `excel-master` and `epicor-bpm` on the owner's claude.ai account, in their
  own skills and in the organization library's inventory. Nothing else there depends on them.
  This merges after the owner deletes them.

- **Released as 0.1.39,** with wave 3: `coding`'s `vba-coding` and `business-apps`'
  `excel-master`, `epicor-kinetic` and `solidworks-automation`, merged on the owner's word of
  2026-11-30 after the owner deleted the old `vba-coding`, `excel-master` and `epicor-bpm` from
  claude.ai. `src/skillcheck/core/` is unchanged since 0.1.38, so that release's mutation run
  stands.

## 2026-11-26 — Wave 3 in `coding`: `vba-coding`

- **Asked, by the owner:** "do what you can on public", and that every old skill a new one
  overrides is read and either replaced, incorporated or improved (2026-11-26).
- **Built from:** the owner's old `vba-coding`, read whole as a list of topics, and research R16
  as leads. What it covers, drops and corrects is in the intake,
  [research/runs/2026-11-26-intake-wave-3.md](../research/runs/2026-11-26-intake-wave-3.md),
  shared with `business-apps`' wave 3.
- **Sources:** 17 facts, from Microsoft Learn, Microsoft Support and the Microsoft 365 Developer
  Blog, each quote confirmed by `skillcheck`'s own verify on 2026-11-26. R16's secondary
  sources for ActiveX were replaced with Learn pages. The VBA reference is CC BY 4.0 for text
  and MIT for code; the module quotes it only briefly.
- **Examples:** VBA can't run here; each block is marked unchecked, and the module says none has
  run on a named Office build yet. The owner runs each once and records the build and date
  (answer 44, 2026-10-15).
- **Routing:** `coding`'s description now names VBA. `--triggers vba-coding` reached 8 of 11
  after it. Two requests (64-bit `Declare`, VBScript's `RegExp`) loaded `coding` and were
  answered without the module, the miss the 2026-11-25 entry measured across the skills; one
  (blocked macros) went to `operations`, where Mark of the Web is partly an administrator's.
- **The old copy:** `vba-coding` on the owner's claude.ai account, in their own skills and in
  the organization library's inventory. The old `excel-master` names it and goes with
  `business-apps`' wave 3. This merges after the owner deletes it.

## 2026-11-30 — An AI-written compendium, taken in as a lead

- **Asked, by the owner:** fold a Word file sent on 2026-11-30 into the skills as a research
  lead: check each claim at its source, fold in what holds up, and drop and list the rest. The
  file is "The Master Compendium of Hybrid Intelligence, Agentic Engineering, and Archival Media
  Preservation", v5.0, AI-generated, citing no sources.
- **Checked:** 39 claims at primary sources, and its code run where it could be: 17 held, 12
  were wrong in whole or part, 7 couldn't be checked, and 3 were left to modules that already
  cover them. The table is in `research/runs/2026-11-30-compendium-intake.md`.
- **Folded in, each in the module's own words with a fact checked that day:** a list passed with
  `shell=True` (`python-security`); a scanner gate that reads a key its report lacks and ignores
  the exit code (`test-gates`); a service accepts only tokens issued for it and forwards none,
  from the MCP specification (`secure-coding`); a worktree for each parallel helper that edits
  (`agent-context-files`). A planned `agent-harness` module in `agent-engineering` takes the
  leads on building an agent on a framework, LangGraph's default step limit of 10,007 among them.
- **Chosen:** the record keeps a paraphrase of each claim and none of the document's text,
  departing from `research/README.md`'s step 3, which files a result's original under its table.
  Rejected: filing the text, since its origin and license are unknown and this repository is
  public. Nothing of its code was copied.
- **Dropped:** the self-help framework, out of scope; the hardware guide, unsourced and
  inconsistent; tool signing, which the specification doesn't name, and description scanning,
  which OWASP says can't reliably stop injection; the Schemathesis option change, for want of room in
  `testing-patterns`. Its CD-ripping and vinyl claims were checked and reported to the owner's
  session for the project they serve, since no audio skill lives here.

- **Released as 0.1.38,** with every change merged since 0.1.37: `skillcheck --project`,
  drafts and scripts' tests (#188), sources checked by hand (#199), this intake, and the
  dependency updates (#197, #198, #202). Its mutation run, mutmut 3.8.1 on the five core files
  changed since 0.1.37, made 2,096 mutants: 1,996 killed, 3 timed out, 1 crashed the run and 96
  survived. Of the 11 on new lines, #204's tests kill 7 and remove 1; the 3 left spell UTF-8
  another way, which changes nothing a run sees. The other 85 are on lines unchanged since
  0.1.37.

## 2026-11-26 — Sources a script can't read are checked by hand

- **Why:** the `solidworks-automation` module, built for wave 3, rests on the SOLIDWORKS API
  help. Its pages answered 403 to `skillcheck --verify` and fill their text in with JavaScript,
  so every quote there would fail the weekly freshness run and keep its issue open for good.
  The builder confirmed each quote in a browser instead.
- **Chosen:** a host list, `BY_HAND` in `src/skillcheck/core/facts.py`, starting with
  `help.solidworks.com`. A source there is treated as a PDF is: never fetched, its quote kept
  for the person who checks it when it falls due. Rejected: dropping the quotes, which loses
  what a person checks against; rendering pages in a browser, which puts a browser in CI for
  one host; and a per-row mark, which every row on the host would have to repeat.
- **Fixed with it:** a retry that reached a PDF raised out of `--verify` and ended the run,
  seen on 2026-11-26 after a connection reset.

## 2026-11-25 — Descriptions name questions, and routers open as an index

- **Asked, by the owner:** "do it", for the routing investigation proposed on 2026-11-24, after
  a trigger run on nine modules missed 41 of 85 requests.
- **Measured on main:** all 716 trigger requests, run in parallel with every answer kept. Module
  requests reached their module 131 of 443 times. Of 312 misses, 257 loaded no skill at all:
  questions ("is 4.48:1 close enough?", "should we adopt it?") were answered from general
  knowledge, while tasks ("set up the build") loaded the skill. Every description named tasks
  only. 44 loaded the skill and answered from the router; 11 chose the wrong skill.
- **Tried on 97 requests from `coding`, `visual-design` and `operations`,** with the near
  misses: questions added to the "Use when" clause, 17 of 70 reached (15 before); "Read it
  before ..., and before answering any question about them, even a quick one", 22, with
  no-skill misses down from 49 to 6; that plus a first line in the router saying modules hold
  the facts, 27; that with the line calling the page an index and naming the Read tool, 35.
  Near misses held at one or two of 27 throughout.
- **Applied to every skill but the standard,** each description within 250 characters, and
  the index line under each router's title. The full rerun reached 268 of 443 module requests
  and 27 of 31 skill requests (17 before); near misses kept clear in 213 of 223 (220 before).
  By skill, module requests before and after: agent-engineering 9 to 18 of 23, architecture 2
  to 3 of 6, business-apps 5 to 4 of 5, coding 19 to 71 of 158, git-workflows 26 to 55 of 67,
  house-style 10 to 12 of 20, human-factors 13 to 14 of 15, operations 8 to 14 of 29,
  optimization-and-scheduling 4 to 10 of 16, security 1 to 2 of 6, testing 20 to 31 of 41,
  user-experience 12 to 29 of 43, visual-design 2 to 5 of 14.
- **Left:** 99 requests still load a skill and answer from its router, and 42 now choose a
  neighboring skill, against 11 before. `skill-builder` now gives the description and router
  forms with these numbers, so the next change measures against them.
- **Cost:** 1,824 model calls, about $330, on Claude Code 2.1.331.
- **Released as 0.1.37,** with the verdict script and the audit's lessons. `src/skillcheck/core/`
  is unchanged since 0.1.36, so that release's mutation run stands.

## 2026-11-24 — A repository's own skills: `--project`, drafts, scripts' tests

- **Asked:** three requests from other repositories' sessions on 2026-11-03, for their steward
  skills, planned in `ROADMAP.md`'s *Repository* rows. The owner asked on 2026-11-24 to fold in
  anything useful and to decide where.
- **1. `skillcheck --project`, a flag rather than detected.** It checks `ROOT/.claude` by every
  rule but the catalog's, with paths shown from `.claude/`, and works with `--due`, `--verify`,
  `--examples`, `--triggers` and `--tries`. Detection, by a `.claude` directory holding
  `skills/` and no catalog, was rejected: that is also what a catalog repository looks like
  once its catalog goes missing, which must still fail, and a check that turns itself down
  without being asked can't be read from the command CI runs. A run with no `.claude/skills/`
  fails rather than passing on nothing. The CI command, from a release that has it:
  `uvx --from "git+https://github.com/<owner>/claude-code-skills@<tag>" skillcheck --project`.
- **The reporting section, for a project skill:** optional. The shared text sends a report to
  the catalog that shipped the skill; a project skill's session is in the repository that owns
  it and fixes it there, and the address would need that repository's URL, which a fork or a
  mirror changes. A section it does carry fails while it holds the placeholder `--new` writes,
  `OWNER/REPO`, so a report is never drafted for an address that doesn't exist.
- **The rationale file, for a project skill:** optional too. `pr-stewardship` asks a steward to
  point to its repository's own records rather than repeat them, and its template writes no
  rationale file, so the rule would have failed every steward written from it. Modules still
  need their Why sections. Cited commits go unchecked, since `.claude/` holds no records.
- **2. A draft is `metadata: {status: "draft"}`.** `metadata` is the spec's own map of strings,
  and claude.ai already accepts each skill's `metadata.reviewed`. `skillcheck` names drafts in
  its summary and fails none; it fails another status, and the word DRAFT in a description or
  title, which every session reads while choosing a skill. A draft ends when `skillcheck`
  reports nothing on it, its trigger tests have passed, and its owner says so, quoted in the
  commit that removes the mark. Written in `docs/authoring-a-skill.md` (item 14) for skills
  here, where the mark comes off before a merge since merging ships, and in `pr-stewardship`
  (rule 10) for a repository's own, since sessions there read the skill, not this repository's
  docs. The steward template now starts as a draft.
- **3. A skill's scripts and their tests.** The script lives in the skill's `scripts/`, its
  tests in the repository's `tests/`, run by CI, naming the script's file or importing it
  (`docs/authoring-a-skill.md` item 13, and `pr-stewardship` rule 10). `skillcheck` warns of a
  script no file under `tests/` or `test/` names or imports, and the warning fails nothing: a
  test can reach a script in ways a search can't see, and some repositories keep tests
  elsewhere, which would leave a project an expected finding forever.
- **Not done:** `--verify` telling a source that wants credentials from a quote that's gone,
  now its own `ROADMAP.md` row. `pr-stewardship` grew to 15,775 characters, within its limit.
- **This repository:** CI runs `skillcheck --project` on its own steward skill, which passes.
  The change touches `AGENTS.md` and a workflow, so the owner merges it.

## 2026-11-24 — Lessons from a production audit, in nine modules

- **Asked, by the owner:** fold in anything useful from one of the owner's repositories, by the
  owner's word of 2026-11-24. Each lesson was found broken in a real audit there. The source
  stays unnamed; each lesson is written as a general rule.
- **Checked first:** each lesson was looked for under `skills/` before anything was added, and
  only what was missing went in, in the module's own style, with a Why entry.
- **Added, by lesson:**
  - Windows console output: `python-coding`, a rule, a mistake, an audit row and three facts
    (`py-utf8-mode`, `py-win-stdio`, `py-reconfigure`): output redirected on Windows is in the
    ANSI code page before 3.15, whose UTF-8 mode, from PEP 686, ends that. A test under
    `PYTHONIOENCODING=cp1252` pins the fix on any system.
  - Forced colors: `visual-theme`, fact `vt-forced-colors`, from MDN and the CSS Color
    Adjustment spec.
  - Large text: `visual-theme`, fact `vt-wcag-large`. 4.5:1 for text was already there.
  - Numbers bounded on both sides, in the page and the server's model: `html-coding`. Server
    validation itself was already in `html-coding`, `interface-patterns` and `input-handling`.
  - A corrected value written back and announced: `interface-patterns`, citing usability-review's
    fact `uxr-h1-consequences`.
  - A save with wide effects confirmed, naming what changes: `settings-and-options`, rule 11.
  - Focus kept through a re-render: `html-coding`, fact `web-rerender-focus`.
  - Error bodies read by their shape, FastAPI's 422 list, never `undefined`: `error-responses`,
    with a quote added to fact `er-fastapi`. Saying what went wrong was already rule 6.
  - Provenance on generated reports and schedules: `data-visualization`, rule 7. No source
    was found to cite; it's recorded as practice from the audit.
  - `scroll-padding-top` under a sticky header: `html-coding`, fact `web-scroll-padding`.
    2.4.11 was already named there.
  - A count that says what it counts: `usability-review`, rule 5.
  - Domain values out of code: `configuration`, a mistake, an audit row and a Why sentence.
    One name and one place per setting, and no default from memory, were already there.
- **Already covered, left as it was:** color never the only channel (`visual-theme` rule 5 and
  its audit row, `data-visualization` rule 1); the audit row now names fills, shadows and
  border styles too.
- **Left out:** nothing. Every module stays within 16,000 characters: each was trimmed
  elsewhere, in introductions, repeated mistakes, long quotes and Why text, without dropping a
  rule.
- **Checked:** every new or changed fact's quote was found at its source on 2026-11-24, by
  `skillcheck`'s own verify. Each touched module's trigger evaluations gained a request.
- **Routing:** `skillcheck --triggers` on the nine modules asked 85 requests, and 41 missed.
  Of the nine new requests, `error-responses`' and `configuration`'s reached their modules.
  Five of the others loaded the right skill, or none, and answered without opening the module.
  Two went to another skill: the holiday-calendar save to `optimization-and-scheduling`, and the
  report stamps to `user-experience`. The older requests missed the same way. Run on main's
  files, `python-coding` and `visual-theme` missed 9 of 19, the same requests, so those misses
  predate this change. They wait on the owner's call on how routers send a request on to a
  module.
## 2026-11-24 — `pr_verdict.py`: the mechanical half of a steward

- **Asked, by the owner,** 2026-11-24: fold a design for reading a commit's checks into
  `git-workflows`, as a tested script that `pr-stewardship` and the steward template point to.
  The design came from a GPL-3.0 script elsewhere. The script here was written new from the
  design's description alone: usage, the endpoints, newest-run-wins, the verdicts and their
  order, the exit statuses, and the log lines to print. No code was read or copied, so the
  skill stays Apache-2.0 and carries no notice for it.
- **Built:** `skills/git-workflows/scripts/pr_verdict.py`, standard library only, and
  `tests/test_git_workflows_pr_verdict.py`, 63 tests on canned API answers with no network:
  every verdict, their order, newest-run-wins, pagination, each unreadable answer, the token
  kept off a log's redirect, and log-line extraction. Beyond the design: a workflow run that
  failed to start reads `FAILED`; one waiting for approval, and a commit nothing has reported
  on, read `PENDING`, never `GREEN`; a usage error exits 5, since argparse's own 2 would read
  as `PENDING`; and classic branch protection's contexts count as required beside the rules.
- **Limits, stated in the script and the module:** a commit is judged against today's rules,
  so an old one reads `BLOCKED` for a job added since; only check runs are read, so a required
  check reported only as a commit status reads as missing.
- **Review, against `docs/authoring-a-skill.md`:** sources are GitHub's REST docs (CC BY 4.0),
  three new facts (`branch-rules`, `run-pages`, `job-logs`) with quotes found on their pages on
  2026-11-24, and `rerun-window` trimmed to the quotes the module still uses. The module stays
  within 16,000 characters with its six sections, trimmed in Rules, Mistakes, Audit and Why to
  make room; one trigger evaluation added for the script. No repository it was tested on or
  drawn from is named.
- **Not run live:** this session's proxy refused GitHub's API for every repository (HTTP 403),
  so the script was exercised only on canned answers, and its unreadable path on the refusal.
- **Routing:** the first `skillcheck --triggers pr-stewardship` run missed 2 of 13: an existing
  audit request invoked no skill, and the new request, which asked for "a script", loaded
  `git-workflows` without reading the module. The router's line for the script now says to read
  the module first, and the new request asks how a steward should read checks rather than for a
  script. Second run: 12 of 13, the script request still missing; third, after rewording: 13
  of 13. `skillcheck --verify` found the three new facts' quotes; `project-skills`, whose quote
  this change didn't touch, no longer matched its page, and is left for the freshness issue.

- **Asked, by the owner:** "have we moved over the procedure generating skill into here yet?",
  then "lets do this properly" (2026-11-24). The roadmap splits the old `procedure-generator`
  in two: the general mechanics into this module, the company's template and format into the
  private companion's `samscreen-documents`.
- **Built:** the skill `business-apps`, with its first module, `word-documents`, from R16b's
  checked claims (`research/runs/2026-11-24-R16b-word-documents.md`; R16 itself had no Word
  findings) and a test of the old generator and two company templates. Written and reviewed
  here, against `docs/authoring-a-skill.md`.
- **Checked before writing:** every example runs against both templates (a `.dotx` loads and
  saves as a `.docx`, text split across runs is replaced in body, cells and header, `DATE` and
  `FILENAME` fields become text, and lettered lists restart, seen in a PDF render), and every
  fact's quote was found at its source on 2026-11-24.
- **What R16b and the test changed from the old skill:** a `.dotx` is opened by changing its
  content type, not rejected; field results are written, since `updateFields` reaches Word
  alone; `DATE` is never a revision date; python-docx's own list helpers replace hand-built
  numbering XML; a revision keeps its change record's earlier rows.
- **Sources:** python-docx (MIT, short quotes; the examples are our own), Microsoft's Open XML
  SDK reference and Support pages, the LibreOffice API reference, ISO/TC 176/SC 2's news page,
  and PyPI. Facts in our own words, with short quotes. Nothing adapted.
- **The old copy:** `procedure-generator` stays on the owner's claude.ai account until
  `samscreen-documents` ships, since this module doesn't hold the company's template. Synced
  skills that name it: `my-theme`, which only excludes it, so nothing breaks when it goes.
- **Routing:** `skillcheck --triggers` missed one request in each of two runs; Claude loaded the
  skill and answered without opening the module. The router now says to read the module before
  answering, as `operations` does, and names the stale-PDF symptom. Two runs since: 7 of 7.
- **Merged by a session,** on the rule of 2026-11-11: its only `.claude/` change is the new
  skill's `skillOverrides` line.
- **Released as 0.1.36.** `src/skillcheck/` is unchanged since 0.1.35, so that release's
  mutation run stands.

## 2026-11-18 — The owner's eight answers: the company's address, one route, plain records

- **Asked, by the owner,** 2026-11-18: "what decisions, if any, do you need from me? ask them
  and give me a recommendation". Eight questions, each with a recommendation; the answers:
  1. **Merge #180 and release 0.1.34:** yes, as recommended. Released.
  2. **Lift the company's name from `.github/private-names.sha256` and switch every link:** yes,
     as recommended. The repository's address names the company anyway since the move.
  3. **claude.ai's app and Cowork:** a private mirror, synced, against the recommendation to
     skip them for now.
  4. **The `personal` plugin and `linux-gaming`:** kept planned here, against the recommendation
     to move them out.
  5. **One route for Claude Code too:** claude.ai's organization sync everywhere, as recommended,
     once tested; no managed-settings marketplace beside it.
  6. **The mirror follows each release,** as recommended, so members get only released, signed
     versions.
  7. **Older records naming an audited project's domain:** reworded now, against the
     recommendation to keep them; this overrides, for these passages, the convention that past
     entries stay as written. Git history keeps the old words.
  8. **The old session branch:** compare, then the owner deletes, as recommended.
- **Changed here:**
  - Every current link, the catalog's owner and authors, `skillcheck`'s user agent and the
    security-report link name the address in the company's organization. The headers of files
    the owner attaches (`ANSWERS-FOR:`, `RESULT-FOR:`, `HANDOFF-FOR:`) keep the old name: they
    are an agreed form, not a link. The steward's and CONTRIBUTING's `rmccann-hub` name the owner,
    and stay.
  - The README's section for an organization leads with the synced private copy.
  - Six passages reworded: three entries below, lesson L70, `coding`'s list of untrusted sources,
    and `bash-coding`'s example, now of CSV files. The standard's lessons on review loops name no
    domain and stay; changing them would be a standard change of its own.
- **The old branch,** `claude/brave-pasteur-40a2fq`: 11 of its 17 commits reached `main` with the
  same subjects, and the rules of the 2 on `review-loops` are in `main`'s module. Its other 2,
  `security: start supply-chain-security as a draft` and R21's checked facts for it, are the only
  draft of the planned `supply-chain-security` module. **Keep it until that module is built.**
- **Waiting on the owner for the mirror:** move the private copy into the organization, add a
  deploy key with write access to it and the key's private half as a secret here, and merge the
  release workflow's change that pushes each release to it; then add it under Plugins & skills.
  Testing `@synced` in the terminal and VS Code follows.
- `src/skillcheck/core/facts.py` changes only a module constant, which mutmut doesn't mutate, so
  no mutation run is due.
- **Released as 0.1.35.**

## 2026-11-18 — Each plugin installs `skills/` alone, and how an organization installs them

- **Asked, by the owner,** 2026-11-18: "do all you can, but then tell me how i cna get this
  plugin working correctly for the company".
- **Tried as a colleague would,** from a new home folder with Claude Code's own CLI: the
  marketplace adds and both plugins install, from either the old or the new address, at 0.1.33.
  But each install was 692 MB: each plugin's source was the root, every install copies its whole
  source, and Claude Code installs a source's npm dependencies there when it holds a
  `package.json` and a lockfile, which can't be turned off (Claude Code's plugin-loading page,
  read 2026-11-18). The root holds Claude Code itself, 637 MB, for this repository's validator.
- **Changed:** both plugins' source is `skills/`, and their paths are `./<name>`. Installed the
  same way: 2.1 MB a plugin, the same 1 and 12 skills (`claude plugin details`), and
  `claude plugin validate --strict` passes. `skillcheck`'s catalog check reads either layout,
  and fails a plugin sourced at a root holding a `package.json` and a lockfile; it fired on the
  old catalog alone. `AGENTS.md`'s plugin-grouping line says the same, so the owner merges this.
- **How an organization installs them,** now in the README: managed settings, set by an Owner
  at claude.ai's Organization settings > Claude Code > Managed settings, or in a deployed
  `managed-settings.json`, with `extraKnownMarketplaces` (`autoUpdate: true`) and
  `enabledPlugins`, which installs and turns both on for every member. claude.ai's own
  organization sync takes only a private or internal repository; this one is public. Sources:
  Claude Code's plugin pages for organizations and for hosting a marketplace, and claude.ai's
  plugin admin page, read 2026-11-18. Lesson L79.
- **Mutation test of the changed check,** mutmut 3.8.1 as the 0.1.31 entry sets it up, on
  `core/checks.py`'s catalog check: 174 mutants, 172 killed. The 2 survivors spell the catalog's
  encoding another way (`"UTF-8"`, or the default, UTF-8 here), a line this change didn't touch
  and a class 0.1.31's run already records as changing nothing a run can see. Every mutant in the
  new code was killed.
- **Released as 0.1.34.**

## 2026-11-18 — Who owns what, and the cloud hook knows this repository by its ID

- **The owner's word,** 2026-11-18: of the repositories this session works with, the two the
  owner keeps as personal projects are the owner's; "all the rest are company. even the public
  skills repo is company." This repository is the company's, as is `audit-reports`.
- **Checked against that, on 2026-11-18:**
  - This repository has never named either personal project, in any file or commit; both names
    are in `.github/private-names.sha256`. Some older records and lessons describe what audits of
    them found, unnamed. Past entries stay as written; the owner decides whether to keep them.
  - Neither personal repository names the company, or carries a company email address in any
    commit of its full history, evidence branches included. One names `audit-reports` and a
    company project by name; each personal repository's session decides what to do with that.
  - `ROADMAP.md` plans a `personal` plugin, with one planned skill, in this company repository.
    That waits on the owner.
- **Broken, and fixed here:** the repository moved to another owner before 0.1.32 was built,
  so 0.1.32's signature names the new owner. The cloud hook, from release 0.1.2x on, checked
  the old name, so it refused 0.1.32 and a new cloud session started with no skills; the
  owner's own environment ran an October hook that checks no signature, and so missed it. The
  hook now knows this repository by the ID GitHub gives it, which a move keeps, and checks that
  ID on the signing certificate that `gh attestation verify` reports. Proven against the real
  0.1.32 release: it installs, and a tampered copy doesn't. Lesson L78.
- **Waiting on the owner:** every cloud environment's setup script, the owner's included, needs
  replacing with 0.1.33's `cloud-setup.sh`; a hook already installed can't be fixed remotely.
- **Released as 0.1.33.** `src/skillcheck/core/` is unchanged, so 0.1.31's mutation run stands.

## 2026-11-17 — Two personal projects' records moved out of `audit-reports`, history next

- **The owner's choices,** 2026-11-17, on the question the entry below left open: "Move, then
  purge history", with the records kept "In each repository"; then "merge all that you can, and
  release into the main branch what you need, without me doing the purge yet".
- **Moved:** every file in `audit-reports` that named either personal project, 186 in all: both
  projects' audit and review folders on `main`, and every file on `audit-log` whose content or
  name mentioned either, in any commit. Each went unedited to a branch in its own repository,
  with a draft pull request asking that repository's session to file it by its own rules, and
  each copy was checked byte for byte first. Then `audit-reports` pull request 2 removed them from
  `main`, a commit removed them from `audit-log`, and both READMEs now say only the company's
  repositories' records are kept there.
- **Not merged, on purpose:** the two import pull requests. Raw records fail each repository's
  documentation gates (version footers, banned words, links to the peer's folders), and one's
  commit subjects break its rules and can't be rewritten without a force push. Filing them, and
  their evidence through each repository's own tool, is that repository's session's work.
- **Waiting on the owner:** the history purge. This session's git proxy can't force-push. The
  owner has a script that follows `git-workflows`' `leaked-data` step 5: the pinned tool checked
  by hash, `--sensitive-data-removal`, checks that nothing names either project and that both
  branches' files are exactly today's, a typed `YES`, one atomic push leased to the checked
  commits, then `ls-remote` compared and a result to paste back. It was rehearsed against a local
  bare copy, including "no" and a stale lease. Pull request refs keep the old commits until GitHub
  Support removes them.
- **What went wrong, and the lessons (L75 to L77):**
  - The first list of files was built from the tip, and missed two files.
  - The first rehearsal ran on stale, then shallow, local branches.
  - The first script ignored this repository's own `leaked-data` module, read only after it was
    written.
  - The three lessons are in `ROADMAP.md`.
- **Released as 0.1.32,** with the change below. `src/` is unchanged since 0.1.31, so that
  release's mutation run stands.

## 2026-11-17 — Where a report is kept follows who owns the audited repository (standard v0.52.0)

- **The owner's word,** 2026-11-17: `audit-reports` "is private and sits in the org. If you
  audit [a personal project] with the org's standard and the findings land in that repo, you've
  put your personal project's internals into a company repo … when auditing a personal repo,
  have the findings written into that repo or kept in the session, not into audit-reports.
  Worth adding a line to the skill itself saying where reports go, so it doesn't depend on
  remembering."
- **What went wrong:** this session filed end-user reviews of two personal projects in
  `audit-reports` that day, following the steward's line that findings about another
  repository go there, with no exception; the October audits of the same two are there too.
- **Changed:**
  - The standard, v0.52.0 (F170): *The report* in the skill's `SKILL.md` says where a report is
    kept follows who owns the audited repository, never one owner's findings in the other's
    repository, and to ask when the owner isn't clear.
  - `user-experience`'s `usability-review`: the same, as a mistake to avoid.
  - The steward: a work repository's findings go to `audit-reports`; a personal repository's go
    into that repository or stay in the session.
- **Waiting on the owner:** what to do with the personal projects' material already in
  `audit-reports` (2026-10-27 and 2026-11-17): removing it in a new commit leaves it in the
  history, and removing it from the history means rewriting that repository's `main`.

## 2026-11-17 — Seventeen lessons from three end-user reviews, and a planned `wall-displays`

- **Asked:** the owner, 2026-11-17: review the audited products for "ease of end user, ui, ux,
  consistency of formatting, modernizing screens and layout", "and keep all things you find that
  you can do better for yourself as well".
- **How:** three helpers ran each product as a first-time user meets it (a wall-display web app
  at four TV sizes and a phone, a desktop GUI offscreen with its dialogs scripted, a
  command-line tool built and run on fixtures), measured them against this repository's
  `user-experience`, `visual-design`, `coding` and `house-style` modules, and listed where those
  modules missed a problem, said it vaguely, or gave no rule. The recommendations went to the
  owner, not here; the products go unnamed.
- **Kept here:** lessons L58 to L74 in `ROADMAP.md`, each naming the module that takes it in.
  Sixteen go to shipped modules; L58 goes to a new planned `user-experience` module,
  `wall-displays`, since no module covers a screen nobody touches.
- **Found in our own work:** this session's review brief named a `platform-design` module that
  doesn't exist; two helpers reported it. Briefs name modules from `ls`, not memory.

## 2026-11-16 — The owner's settings: required checks, a pull request rule, `archive`, branches

- **Done by the owner,** answers 13 to 16 of 2026-11-16, and checked here through GitHub's API
  the same day:
  - `protect-main` requires `subjects` and `hold` beside `checks`, `catalog`, `secret-scan` and
    `prose`, as asked on 2026-11-03. It also requires a pull request, with no approvals and the
    merge method only, and still blocks deletion and force-pushes, with no one on its bypass
    list. So nothing reaches `main` but a merged pull request that passed all six.
  - A new ruleset, `protect-archive`, blocks deletion and force-pushes on `archive`. Sessions
    still add to it with ordinary pushes.
  - The nine stale branches are deleted: seven merged `claude/` branches, `claude/uv-0.13.7` and
    an old Dependabot branch. Left are `main`, `archive` and draft #73's branch.
- **What it unlocks:** the steward lets a session turn on auto-merge for a pull request it may
  merge itself only once the ruleset requires `hold` and `subjects`, which it now does.

## 2026-11-16 — Mutation tests of all of `src/skillcheck/core/`, for release 0.1.31

- **Released as 0.1.31,** with every change merged since 0.1.30, by the owner's standing word of
  2026-11-16 that a session releases after each finished change; its contents are in the
  CHANGELOG.
- **Asked, by the owner:** a session runs mutation testing on `src/skillcheck/core/` before each
  release and fixes what survives (the owner's decision, 2026-11-16). Release 0.1.31 waits on
  this run. The run of 2026-11-03 covered `times.py` and `text.py` alone; this one covers every
  module in `core/`, `citations.py` and `skill_parts.py` included, which merged during it.
- **Tool:** mutmut 3.8.1, still the newest release on 2026-11-16 (PyPI, uploaded 2026-10-28),
  with `uv run --with mutmut==3.8.1`. Every mutant faced the whole suite, which mutmut narrows
  to the tests that reach the mutated function.
- **Setup, for the next run:** in a scratch directory outside the checkout, never committed:
  - `git clone --no-local` the checkout, since the citations tests and the repository's own
    test need its history, and copy in any uncommitted change.
  - In the copy's `pyproject.toml`, drop the three `--cov` options from `addopts`, and add a
    `[tool.mutmut]` table: `source_paths = ["src/"]`, `only_mutate =
    ["src/skillcheck/core/*.py"]`, and `also_copy` naming every top-level file and directory the
    tests read (`skills`, `docs`, `research`, `.claude`, `.claude-plugin`, `.github`, `.vale`,
    `.vale.ini`, the root Markdown files, `LICENSE`, `bom.json`, `package.json`,
    `package-lock.json`, `uv.lock`, `.test-baseline`, `.gitignore`, `.editorconfig`,
    `.gitattributes` and `.python-version`).
  - `git clone --no-local . mutants`, then delete `mutants/src/skillcheck/core`, so mutmut's
    working copy has the history and mutmut writes its own mutants there. Without the deletion
    it keeps the unmutated files and stops with "could not find any test case for any mutant".
  - `uv run --with mutmut==3.8.1 mutmut run --max-children 4`, then `mutmut results` and
    `mutmut show <name>`; `mutmut run <name> ...` reruns chosen mutants after a test changes.
- **Before:** on the tree this work started from, mutmut made 3,057 mutants: 2,641 killed, 14
  timed out, 2 crashed the test run and 400 survived. Most survivors were findings whose file,
  rule or words no test held: a test checked only the rule, or only part of the message, so a
  check could name no file or say nothing and still pass. The rest were real gaps: rows read
  after a malformed or duplicate row, a name that is not a string, a plugin with no name or no
  `skills`, a whole-folder catalog entry followed by more paths, a line count after a blank
  first line, a listing exactly at its budget, a context file exactly at its byte limit, the
  standard's version history with a repeated version, an empty or unclosed `yaml` block, a
  table separator with alignment colons, an indented or compact table, an allowance before an
  empty block, steering text in a script, an address after a version number, a page in Latin-1
  or with a byte that isn't UTF-8, a quote's sources failing together, and `git ls-remote` run
  for real. The code merged during the run brought more of the same: `citations.py` had 17
  survivors, and `skill_parts.py` with `standard.check_markdown` about 55, among them a
  `<constraints>` or table defect in a part, which no test planted.
- **Tests:** every finding a test plants is now held whole, file, rule and words. New tests
  plant each gap above. `.test-baseline` moves from 738 to 799.
- **After:** on the final tree, mutmut made 3,682 mutants: 3,508 killed, 15 timed out, 3
  crashed the test run and 156 survived. None is a missing test:
  - **124 change nothing a run can see:** 40 spell UTF-8 another way (`"UTF-8"`); 43 drop the
    encoding, which Python 3.15's default UTF-8 mode makes UTF-8 (PEP 686), and
    `.python-version` and CI run 3.15 (on 3.14, which `requires-python` still allows, they would
    differ only under a locale that isn't UTF-8); 12 pass `None` or nothing for a `False`
    keyword; 4 pass `None` as `str.count`'s start; 5 change `git rev-parse` flags whose exit
    status stays the same; 4 split `FACTS` another way on a path with one slash; 2 change an
    anchor split's limit, keeping its first part; 4 number fence lines only counted; 2 read a
    comment line's first word as a withheld hash or a foreign hash, which no word or citation
    equals; 2 change `User-Agent`'s case, which `urllib` normalizes; and one each:
    `_Text.hidden = 1`, since HTML parsers read a script's or style's contents as text, so no
    second one opens inside it; `support_ending`'s `by <= end`, whose extra case the first
    branch always takes; a missing Skill cell defaulting to `XXXX`, which `_ticked` reads as
    `""` too; `found =` for `found +=` where the list is always empty; `lstrip("XX0XX")` on an
    hour's digits; and `(-2, name)` for `(-1, name)`, still before phase 0.
  - **16 can't be reached:** each changes how a skill's Markdown with a byte that isn't UTF-8 is
    read (`errors="replace"`). `times.check` reads every Markdown file strictly first and stops
    the run with `UnicodeDecodeError`, so no such file got that far. Fixed: below.
  - **16 differ only on input no file here has:** a capital X at one end of a table row, a
    secret's value, a quotation, a repository URL or a link target (`checks._cells`,
    `content._test_data`, `content._safety`, `reporting.issues_url`, `_check_reference_mentions`,
    `facts._parse`, `facts._plain`, `times.check`); a standard's first or second line holding a
    table comment, a blank or a `yaml` block, where its frontmatter starts (`_check_tables`,
    `_check_phase_blocks`, `_check_whitespace`); a fence line with trailing spaces (`_fenced`,
    twice); a `yaml` fence that closes another block, or a phase line on the line above one
    (`_check_phase_blocks`, twice); and `content._files` reading root files of every suffix for
    withheld names, which is stricter, not weaker.
- **Time:** about 4 hours 50 minutes in all, 15:42 UTC to 20:45 UTC, with a pause for a usage limit.
  The full runs took 29 minutes 22 seconds (3,057 mutants), 27 minutes 45 seconds (3,223, after
  the first merge) and 32 minutes 10 seconds (3,682, the final tree); reruns of chosen mutants
  took about 12 minutes. The suite takes about 20 seconds.
- **Not run:** the 51 hand-written mutants of 2026-11-03, for the module-level patterns mutmut
  leaves alone. `text.py` has changed since, and the script's edits no longer apply as written.
- **Found and fixed:** `times.check` read each Markdown file with strict UTF-8, so one byte
  that isn't UTF-8 in any Markdown file it read ended `skillcheck` with a traceback, not a
  finding. It now reads with `errors="replace"`, as the checks before it do, and a test plants
  such a byte and expects the file's other findings; it fails on the old code. The 16
  unreachable mutants above can now be reached, for the next run.
- **README:** the *Releasing* list gains step 2, before the Release workflow runs: a session
  runs mutation testing on `src/skillcheck/core/`, and each survivor gets a test or a line here
  saying why it changes nothing that matters.

## 2026-11-16 — Piece 1 of the rebuild: the procedure into the skill, standard v0.51.0

- **Chosen:** the procedure moves into `project-bootstrap-and-audit`'s `SKILL.md`: how to read
  it, the one routing table, what it is for, its scope, the two stops and the run report. The
  standing rules, the environment, the vocabularies, the assumptions and limitations and the
  conformance self-check each become a reference, and `other-tools.md` says how to run the skill
  elsewhere and lists each Claude Code-only feature it uses. The pull request lists every rule
  moved and where.
- **Chosen:** *Assumptions* and *Limitations* go to a reference, not `SKILL.md` as the pieces
  table says, because `SKILL.md` holds 20,000 characters at most and they are background, not
  procedure. Phase 6's rules on deviations and where each phase's overrides go stay in Phase 6
  for piece 4, for the same limit.
- **Chosen:** the run report stays Markdown with YAML blocks, the question the 2026-09-23 entry
  left open for piece 1. Every run so far wrote it, the parity grader reads it, and a person
  answers its decisions without a viewer. Its skeleton and schema are in `assets/`, and
  `scripts/check_report.py` checks a report against the schema. `skillcheck` holds the schema to
  the templates it was taken from.
- **Chosen, from R22's choices of 2026-10-13:** Step 0 checks the copy. `SKILL.md` records
  `files-sha256`, a hash of every other file in the skill, since the standard is no longer one
  file; `scripts/verify_copy.py` checks it from a command line Claude Code runs as the skill
  loads, and `skillcheck` holds it current. A newer standard on `main` gets a warning, not a stop.
- **Version:** 0.51.0, a minor bump by the standard's *Versioning*: new rules and fields, with
  older reports still readable.
- **Parity, run by the coordinator on 2026-11-16:** fresh subagents ran the three samples with
  this branch's skill, and each report passed every check in its key, `check_report.py` found 0
  problems, and each sample was left unchanged. Three statuses differ from the baselines of
  2026-09-23, each explained:
  - `audit-python-cli`, dimension 4, `BLOCKER` where the baseline gave `DRIFT`: meant. A tracked
    `settings.local.json` that allows `pip install` is a `BLOCKER` by a rule added after the
    baseline, in the version history's "ratings made definite where runs split".
  - `recheck-declines`, dimension 6, `GAP` where the baseline gave `DRIFT`: not piece 1's. A
    control run of v0.50.0, before this piece, gave `GAP` too.
  - `recheck-declines`, dimension 10, `GAP` where the baseline and the control gave `DRIFT`:
    noise. Every run found the README's `uv sync` against `AGENTS.md`'s `uv sync --locked`; the
    control filed it on dimension 10, a second run of this branch on dimension 2, and the first
    left it out. Piece 1 moves none of dimension 10's rules. A second run of this branch gave
    the same statuses as the first.
  - Piece 1 is `shipped`. The baselines are kept as they are, since they measure the skill
    before the rebuild.
- **Found, not fixed:** Phase 3's draft block numbers Phase 0's questions as `p0-4`, while Phase
  0 asks five; a run read it as `p0-<n>`. It predates piece 1 and goes to a later patch.

## 2026-11-16 — Google's small-tests-only coverage, kept as rule 2's trade-off

- **Asked, by the owner:** keep `testing-patterns` rule 2, which counts integration and system
  tests' coverage too, and give *Software Engineering at Google*'s contrary view as its
  trade-off (the owner's decision, 2026-11-16).
- **The source:** chapter 11, *Testing Overview*, read 2026-11-16 at
  https://abseil.io/resources/swe-book/html/ch11.html: "We recommend only measuring coverage
  from small tests to avoid coverage inflation that occurs when executing larger tests." No
  existing `ts-google-*` fact quotes that sentence, so it is a new fact, `tp-google-small`.
- **The change:** the Coverage Why says what inflation is (a broad test runs lines it never
  checks, so the figure overstates what's tested), what each choice costs (counting broad tests
  inflates the figure; counting small tests alone marks wiring only broad tests reach as
  untested), and when to count small tests alone: a large suite whose broad tests touch most
  lines without checking them. The book is in the Sources table under CC BY-NC-ND 4.0, quoted,
  never adapted.
- **Room:** the module was 15,734 characters against the 16,000 limit. Wording elsewhere was
  tightened, with no rule, mistake, audit row or fact cut: the neighbours paragraph, rule 4,
  the `coding` pointer under the tool table, a mistake's repeated reason, and Sources rows
  whose links the Facts table already carries. It is now 15,987 bytes by `wc -c`.
- **Not changed:** `test-strategy`'s pointer already sends coverage to `testing-patterns`, and
  needs no new words.

## 2026-11-16 — A check that cited commits stay reachable

- **Asked, by the owner:** "do all" to the triage list (2026-11-16), which approved a
  `skillcheck` rule for `AGENTS.md`'s merge-commit convention. That convention said a squash or
  rebase-merge strands each cited commit, and nothing checked it.
- **The rule:** `src/skillcheck/core/citations.py` reads `docs/decisions.md`, `CHANGELOG.md` and
  `ROADMAP.md`. A citation is a standalone run of 7 to 40 lowercase hexadecimal characters
  holding at least one digit and one letter, so numbers such as a workflow run's ID and words
  such as `defaced` aren't read as commits. Each must resolve to one commit here, and `HEAD`
  must reach it (`git merge-base --is-ancestor`). Either failure names the file, line and hash.
- **Other hashes:** a run of that shape that isn't this repository's commit, such as another
  repository's commit or a file's hash, goes in `.github/foreign-hashes.txt` with what it is.
  Every unlisted run counts as a commit citation, so a mistyped commit can't pass as a file's
  hash. The file starts empty: the five such hashes the self-audit found moved to the `archive`
  branch with the entries before 2026-10-16.
- **Where it can't run:** with no `git`, outside a repository's root, before its first commit,
  or in a shallow clone, the rule checks nothing, raises no finding, and the summary line says
  which: `cited commits unchecked (shallow clone)`. CI's `checks` job now checks out full
  history (`fetch-depth: 0`), as the `commit-subjects` and release workflows already do, so CI
  runs the rule; the owner's answer 8 covers that workflow line.
- **Today:** `main` cites 2 commits in these files, `c8c3a07` and `f902d4c`, both reachable; 0
  findings. Run on the records as they stood before the archive move, it counted 32 citations
  and named the same five non-commit hashes the self-audit found, with none unreachable.
- **Trade-off:** a commit whose 7-character prefix is all digits or all letters (about 4 in 100)
  goes unchecked unless cited by a longer prefix. Reading those too would read every 7-digit
  number and hex-letter word as a commit.
- **Tests:** 17, each on its own git repository under the test's temporary directory, among them
  a commit cited after its branch was squash-merged and deleted, which fails, and the same branch
  merged with a merge commit, which passes. `.test-baseline` 669 to 686.

## 2026-11-16 — Standard v0.50.0: fewest dependencies, newest versions

- **Asked:** the owner's "do all recommended" (2026-11-16), approving proposal S1 of the
  self-audit, as F169, a minor applied on its own after v0.49.2. The owner asked for the rule
  on 2026-09-24, and it waited on R21's checked result.
- **Changed, dimension 8:** fewer dependencies is judged by the tree each one brings; each new
  direct dependency is asked whether the runtime already does it, how many packages it adds,
  and whether that exact name exists on its registry past the cooldown; a declared dependency
  nothing uses is `OVER`, and a runtime or dependency past its end of support is `GAP`; a
  package manager's age gate that's off is an `optional` amendment. Every claim used is one
  R21's verification marks verified.
- **Changed, *Platform capability*:** three rows, each quote read again at its source on
  2026-11-16: npm's `min-release-age`, "Default: null", in days; uv's `exclude-newer` taking a
  duration as a cooldown; pnpm's `minimumReleaseAge`, "This defaults to 1440 (1 day)". The
  draft's npm and pnpm rows gave no quote; they carry one now.
- **Left for R21b:** dimensions 2 and 6 and what a new project starts with get nothing from R21
  yet, since R21 didn't verify the claims they'd need. `ROADMAP.md` says so.
- **Cost:** about 30 lines every audit reads in dimension 8, three facts to recheck, and new
  findings for audited repositories. No parity run: Tests B and C's answer keys may need a row
  for an unused dependency before the next release.

## 2026-11-16 — Standard v0.49.2: the toolchain rows past 2026-11-10

- **Asked:** the owner's "do all recommended" (2026-11-16), approving it as F168, a patch
  applied on its own.
- **Why:** *Language toolchains* said PowerShell 7.4 and 7.5 and .NET 8 and 9 "end on
  2026-11-10", a date that has passed, so a run read their end of support as still ahead.
- **Changed:** each row was read again at its source on 2026-11-16 and now says so. PowerShell:
  7.6.x is the LTS until 2028-11-14, 7.4 and 7.5 ended on 2026-11-10, and 7.7 is a preview
  ([Microsoft's lifecycle page](https://learn.microsoft.com/powershell/scripting/install/powershell-support-lifecycle):
  "PowerShell 7.6 (LTS) 18-Mar-2026 14-Nov-2028"). .NET: 10 is the LTS for new work until
  2028-11-14, 11 is an STS released 2026-11-10 with the same end, and 8 and 9 ended on
  2026-11-10. The [release index](https://builds.dotnet.microsoft.com/dotnet/release-metadata/releases-index.json)
  gives 11.0 `sts`, eol `2028-11-14`, and 9.0 and 8.0 `eol` on `2026-11-10`; the
  [support policy](https://dotnet.microsoft.com/platform/support/policy/dotnet-core) agrees.
- **Checked:** no other text in the standard states those versions as current; the 0.48.2
  version-history entry keeps its words, as records do.

## 2026-11-16 — The owner's answers to 23 decisions

- **The owner's word:** "do all recomended" (2026-11-16), to a list of 23 decisions, each with
  options and a recommendation, given after "give all decisions with options and
  recommendations". Each answer below is the recommended option.
- **Releases and installs:**
  1. Release 0.1.31 now.
  2. A standing word: a session releases after each finished change it merges. This lifts the
     steward's release hold, which asked for the owner's word on each release, and settles what
     "Releases follow each finished change, as before" in the newest release entries meant. A
     `hold` label still stops a release.
  3. Claude Code installs keep following the catalog's `version`, bumped at each release.
- **The standard:**
  4. S1, fewest dependencies and newest versions from R21, is approved as v0.50.0 (F169).
  5. The PowerShell and .NET rows, past their end dates, are approved as patch v0.49.2 (F168),
     applied first, on its own.
  6. Piece 1 of rebuilding `project-bootstrap-and-audit` starts now.
- **Testing and checks:**
  7. Before each release, a session runs mutation testing on `src/skillcheck/core/` and fixes
     or records each survivor. This answers the inception entry's A19, whose trigger fired on
     2026-11-03.
  8. A `skillcheck` rule holds every commit the records cite reachable from `main`.
  9. The trigger test stays strict: a search of a module isn't a read of it.
  10. `testing-patterns` keeps counting every test's coverage, and gives *Software Engineering
      at Google*'s view, small tests only, as the trade-off.
  11. This repository is re-checked against the standard after each release of the standard,
      and at least every three months, not after every skills release.
- **Licenses:**
  12. Claude Code, under Anthropic's own terms, is approved as a development tool only, like
      ShellCheck under GPL-3.0: run in CI and by hand, never in a release asset or a skill.
- **GitHub settings, the owner's to change:**
  13. Add `subjects` and `hold` to `protect-main`'s required checks.
  14. A ruleset on `archive` that blocks force-pushes and deletion.
  15. A pull request rule on `main`, with no approvals required.
  16. Delete nine stale branches, each merged or replaced.
- **Research and drafts:**
  17. R24 and R21b run first, then the rest of priority 1.
  18. Draft #73 stays until R24 and R21b are in.
- **Other repositories:**
  19. A session in each of the other repositories batches its Dependabot pull requests and
      reports any branch with no pull request to the owner. This is the owner's word that the
      steward's hold on other repositories asks for, for this one task.
- **The account:**
  20. `my-theme` stays until the company palette is in the private companion.
- **Smaller ones:**
  21. `c-build` splits when it next needs an addition.
  22. The roadmap's item to tune descriptions before the rebuilds is closed: each module's trigger
      runs do that work.
  23. The reusable-workflows trigger, "a second repository wants this CI", is met, since the
      private companion runs `skillcheck` from here; the `copier` template's isn't.
- **Changed here:** the steward's release hold and release steps, the README's re-check step,
  the research index's order, and two `ROADMAP.md` items. The rest are their own pull requests,
  or the owner's settings.

## 2026-11-16 — Cells marked "not checked" in `error-responses` and `logging-libraries`, answered

- **Asked, by the owner:** "do all" to the triage list (2026-11-16), which named these cells.
- **`error-responses`:** the FastAPI, Express and Go row said R07d had found no primary
  documentation. Each project's own docs settle it, read 2026-11-16: FastAPI's default handlers
  send its own JSON, not problem details, and a handler goes on Starlette's `HTTPException`
  (fact `er-fastapi`, with Starlette's page for `Exception`); Express's built-in handler sends
  HTML in production and `err.stack` otherwise (fact `er-express`), so an Express app run
  without `NODE_ENV=production` now counts as showing internals; Go's `http.Error` writes plain
  text, and a panicking handler's request ends with no response (fact `er-go-http`). R07d's
  Sources row is replaced by the three projects' docs.
- **`logging-libraries`:** Serilog's redaction cell is "None found; a community enricher
  masks": Serilog's wiki shows `Destructure.ByTransforming` keeping chosen properties and lists
  `Serilog.Enrichers.Sensitive`, a community package (fact `ll-serilog-destructure`). Rust's
  trace-ID cell names `opentelemetry-appender-tracing` 0.33.1, which attaches the IDs to records
  bridged to the logs SDK, with spans from `tracing-opentelemetry` (fact `ll-rust-otel`). Rust's
  redaction cell is "None found": `tracing`'s source has no redaction, and `#[instrument(skip(...))]`
  keeps an argument out of a span (fact `ll-rust-skip`). "None found" is what was read, not a
  claim that none exists.
- **Checked:** the six quotes with `skillcheck`'s own `verify`, 0 failures. Serilog's wiki is
  cited by its raw URL, as `caching` does, because github.com's wiki pages refused this session.
- **Size:** `error-responses` 15,165 to 15,730 characters, `logging-libraries` 15,161 to 15,803,
  under the limit and over the 15,000 target. Wording was tightened and facts are named by ID
  where text repeated them; no rule was cut. Spring Framework 7.1's row is unchanged until
  2026-11-30.

## 2026-11-16 — `releases-and-versions`' routing: why its requests missed, and the router's rules

- **The miss (2026-11-03):** 3 or 4 of the module's 7 trigger requests loaded `git-workflows`
  but didn't read the module. Measured again on 2026-11-16 with Claude Code 2.1.325 and
  claude-opus-5-5, with a runner that also logs searches, the 5 requests that should reach it,
  3 times each on `main`'s router: 3 of 15 read the module; 10 of 15 loaded the skill.
- **Three causes:**
  - **The description named neither changelogs nor backports.** The backport request loaded no
    skill in 3 of 3 tries, the changelog one in 2 of 3. The description now names both, at 249
    characters.
  - **The router's rules 7 and 9 answered the commonest questions.** Rule 7 said "an annotated
    tag on the release commit's SHA", so "annotated or lightweight?" was answered from it, as
    the 2026-11-03 entry found; rule 9 answered "is an LTS line worth it?" the same way.
  - **When the model went on, it often searched the module (`Grep`, with context) instead of
    reading it,** which `skillcheck --triggers` doesn't count: on `main`, 3 more of 15 reached
    the module that way. A search finds a line and misses the exception or trap beside it.
- **The open question, answered here:** a router rule that holds a module's answer takes away
  the reason to read the module. So rule 7 now says which release module to read for what,
  "even for a question you think you can answer", and rule 9 is folded into it; the answers
  stay in the modules' own rules. The Modules section asks for a module whole, not a search of
  it. The router rows for `releases-and-versions` and `versioning-and-releases` say what each
  takes, and the second says what it doesn't.
- **Fixtures:** two requests pointed at "this fix" and "this change". The runner's project has
  no repository, so the model stopped to ask for the change before reading any guidance; that
  measures the empty project, not routing. They now carry the change. No request belonged to a
  neighbor. With the reworded fixtures, `main`'s router still read the module 3 times in 15.
- **After:** on the final router the module was read in 29 of 35 tries (runs of 2 and 4
  repeats, and the official `skillcheck --triggers releases-and-versions`, which failed 2 of 7;
  one router earlier, before the whole-module sentence, it failed 3 of 7). Most misses were
  searches of the module. `versioning-and-releases` read its module in 10 of 12 tries, as on
  `main`; on both, "which release is latest" was answered from a search. Every `git-workflows`
  near miss, run once, passed.
- **Not changed:** `skillcheck --triggers` counts only `Read`. Counting a `Grep` whose path is
  the module file, in content mode, would credit a search that reached it; that is a change to
  `src/skillcheck/triggers.py`, outside this task.
- **For the owner, on claude.ai after the merge:** "Should our release tags be annotated or
  lightweight?" should load `git-workflows` and read `references/releases-and-versions.md`; the
  near miss "Protect our main branch so nobody can force-push or delete it." shouldn't read it.

## 2026-11-16 — This repository re-checked against standard v0.49.1, for release 0.1.30

- **Asked:** the owner's "do all" (2026-11-16), to a list that named the re-check the README's
  release steps promise after each release. The last one recorded was of 2026-09-30, against
  v0.40.0. A helper ran the standard's audit, read-only, to its first wait, on `main` at
  `c8c3a07`, tier T3. Result: six dimensions `OK`, two `DRIFT`, two `GAP`.
- **Fixed here, documentation and a test:**
  - The README's release steps and `docs/withdrawing-a-skill.md` said the release reaches
    Claude Code plugin installs. It's the merge that changes the catalog's `version`: an install
    takes `main` as it stands once the version string changes, released or not. Claude Code's
    documentation says so, read 2026-11-16 ([Release a new
    version](https://code.claude.com/docs/en/plugins/host-marketplace#release-a-new-version):
    "Bump `version` on each release: users stay on their cached copy until the string
    changes."). That answers the question the entry of 2026-10-26 left "not yet checked". Cloud
    sessions with the hook still take the release.
  - Both tracked shell scripts, `src/skillcheck/cloud-setup.sh` and `house-style`'s
    `wrap-check.sh`, are now linted by a test that runs ShellCheck on every tracked `*.sh`.
    Neither is a Markdown example, so nothing read them before. Both pass.
- **Recorded:**
  - A19's trigger fired. The inception entry declined mutation testing while branch coverage
    was 100%, until "a check is found letting through a defect its test says it catches". The
    mutation run of 2026-11-03 found 7 of 112 mutants and 27 of 51 hand-made ones surviving,
    which is that trigger, and the entry of that day didn't name A19. Whether mutation runs on
    `core/` become a step of each release, or stay one-off with a new trigger, is the owner's.
  - ShellCheck, which `shellcheck-py` (MIT) carries, is GPL-3.0, and `@anthropic-ai/claude-code`
    is under Anthropic's own terms. Both are development tools, run in CI and by hand, and never
    in a release asset or a skill. The allowlist takes GPL with a recorded internal-only
    decision, which this is for ShellCheck. Claude Code's terms need the owner's explicit yes,
    asked in the report.
- **Waiting on the owner:** a `skillcheck` rule that every commit the records cite stays
  reachable from `main` (all 17 do today, checked by hand); a pull request rule on `main`, asked
  on 2026-10-05; whether the `copier` template's and reusable workflows' triggers have fired,
  since the private companion runs `skillcheck` from here; and how often this re-check runs.
  The standard proposal S1, fewest dependencies and newest versions from R21, is drafted for the
  owner's approval. R01 and R04 don't support a rule on keeping one application's data from
  another, so nothing is proposed for it.

## 2026-11-16 — Finished records move to the `archive` branch

- **The owner's word:** "do all" (2026-11-16), given to a list that named moving `ROADMAP.md`'s
  finished findings and lessons, and decisions before 2026-10-16, to `archive`, which the
  documentation audit of that day proposed. It changes `docs/archive.md`'s answer that these
  files stay whole on `main`.
- **Moved, verbatim, to `archive:2026-11-16/`:** the standard's findings F1 to F167, less F165,
  still planned; the 52 lessons their modules took in (L23, L25 and L27 the same day); the front
  door's choices of 2026-10-13; every decision entry dated before 2026-10-16; and the eleven
  entries since that only record a release. Each archive file opens with the commit it came from.
- **Kept on `main`:** every open lesson as it stood, F165, the pieces table, whose rows now name
  the findings each piece places, and the front door's open items with a one-item summary of
  its choices. `docs/decisions.md` ends with a section listing each standing or cited decision
  from before 2026-10-16, the pointers in later entries that name a moved one, and each moved
  release, so the old entries stay as written.
- **Changed:** from 2026-11-16, a release is one line in the entry of the change it ships, not
  an entry of its own. Releases 0.1.19, 0.1.20 and 0.1.22 keep their entries, since each records
  more than its contents. The README's withdrawal runbook is now `docs/withdrawing-a-skill.md`,
  linked from the README's Operations section.
- **Measured:** `ROADMAP.md` from 1,452 lines to 487; `docs/decisions.md` from 3,837 to 1,927,
  counting the day's new entries.
- **Checked:** nothing in `src/skillcheck` reads a lesson, a finding, a decision entry or a README
  section; `skillcheck` reports 0 findings, and the suite's 652 tests pass.
- **Left to the owner:** the 0.1.25 entry's open item, the claude.ai tries of `ci-workflows` and
  `ci-speed`, which no later entry records. The steward now cites answer 4 through the end
  section.

## 2026-11-16 — `markdown-format` split from `writing-style`; L23, L25 and L27 taken in

- **Why now:** `writing-style` (15,925 characters) and `prose-check` (15,996) sat at the
  16,000-character limit, as the 2026-10-27 entry warned, and L25 and L27 waited for
  `writing-style`, which had no room.
- **The seam:** what prose says against how a Markdown file is laid out. `writing-style` keeps
  rules 1 to 7 and 11 to 13: voice, words to cut, plain words, American spelling, dates and
  records. The new `markdown-format` takes rules 8 to 10: headings, wrapping, lists, code
  blocks, tables, links and emphasis, file names and a README's sections, with their Why
  sections. Both stay in `house-style`, so no row in `docs/module-moves.md`. Every fact keeps
  its ID: `google-sentence-case` and `ms-sentence-case` move to `markdown-format`.
- **`prose-check` trimmed to 14,869 characters,** with no rule lost: the spelling rule's list of
  patterns moved to `writing-style`'s American spelling section, and the `heading-colon` fact,
  a style guides' fact, to `markdown-format`. `prose-check` names both.
- **Lessons taken in:**
  - L25, in `writing-style`'s *Claims and their evidence*: the strongest verb the evidence
    supports and no stronger, the artifact named, and what an absence means. Its Why cites L25,
    with L5 and L4 as the cases.
  - L27, in `writing-style`'s *Instructions for a reader who isn't a programmer*: no
    application name where it could be typed, the screen described, one command per block
    with its expected output. `markdown-format`'s code rule and Why carry its formatting half.
  - The rest of L23, in `coding`'s `c-build`: argument shape is a probe axis of its own (rule
    8, the Fuzzing section, an audit row and the Why, which now cites L23 three times). Room
    came from tighter wording and shorter quotes that stay exact substrings of the checked
    ones, with no rule, mistake, audit row or example cut: 15,970 characters, so its next
    addition splits it first.
- **One new fact,** `google-code-font`: Google keeps code font for text entered verbatim, and
  bold, not code font, for a named element on screen. Read at the source on 2026-11-16.
- **Pointers moved:** the router, `documentation`'s and `prose-check`'s openings, the
  `prose-check` trigger test's note, and `architecture`'s `repo-structure`, which sent Markdown
  file names to `writing-style`, now name `markdown-format`.
- **Reviewed against `docs/authoring-a-skill.md`, for `markdown-format`:**
  1. Whose work: the owner's own, moved from `writing-style`; nothing work-owned.
  2. Sources: three facts moved with their IDs and dates; one new, checked today.
  3. Licenses: Google's guide is CC BY 4.0 (fact `google-license`), Microsoft's short quotes
     for facts, as before.
  4. No secrets, company detail or audited repository: the L27 case is "one owner".
  5. Fits both surfaces: no tool names, no network.
  6. Frontmatter: `house-style`'s description already covers Markdown; unchanged.
  7. Shape: Rules, Mistakes, Audit, Why, Facts, Sources; 9,924 characters; other modules named
     in words.
  8. No code blocks added.
  9. Trigger evaluations: five should-trigger requests and three near misses
     (`writing-style`, `prose-check`, `documentation`). `writing-style`'s set gains a claims
     request and a non-programmer request, and its heading near miss now names
     `markdown-format`.
  10. Catalog unchanged, since the skill isn't new; a shipped `ROADMAP.md` row; the README's
      `house-style` row still fits.
  11. CHANGELOG lines below; `metadata.reviewed` was already 2026-11-16.
  12. No old copy on claude.ai covers this module, so nothing to delete.
- **Requests for the owner to try on claude.ai,** from `uv run skillcheck --tries
  markdown-format writing-style`: "Are headings in sentence case or title case here?" should
  read `markdown-format`, not `writing-style`; "Rewrite this README so it reads plainly and
  drops the marketing fluff." should read `writing-style`, not `markdown-format`.

## 2026-11-16 — `testing`'s `test-strategy`, from R06c

- **Asked, by the owner:** "do all" to the triage list (2026-11-16), which included the
  planned `test-strategy` row.
- **Built:** `test-strategy`: tests sorted by size and by scope, the mix set by what broad
  tests cost rather than by a shape, a command-line program's logic tested in process and its
  binary in a temporary directory, real dependencies kept where quick and hermetic, test data
  built per test from factories, an inventory of the program's commands and settings matched
  against tests, skipped tests counted, and metamorphic and differential testing where no
  oracle exists. 13 facts, prefix `ts-`, each quote read at its source on 2026-11-16.
- **Sources:** R06c's checked claims (Fowler's TestPyramid and test-shapes article, Dodds'
  trophy, *Software Engineering at Google* ch. 11, the Tetragon pull request, Testcontainers'
  versions, with Go at v0.45.0 as R06c's verification corrected). R06c doesn't cover
  metamorphic or differential testing, and R06b names them only as unchecked leads. Those were
  checked today against the primary sources, as `research/README.md` allows when a skill relies
  on a claim: Chen, Cheung and Yiu's 1998 report (arXiv 2002.12543), Segura and others' 2016
  survey (White Rose eprint), and Yang and others' Csmith paper (PLDI 2011). Test data adds
  pytest's `tmp_path`, Go's `t.TempDir()` and factory_boy 3.3.3, read today from their docs
  and PyPI. R06c's factory_boy and Bogus lines were unchecked; Bogus isn't used.
- **Moved:** `testing-patterns`' "Strategy, still being checked" paragraph is gone (15,960 to
  15,734 characters); it held no facts, so no ID moved. Its ROADMAP row drops "Strategy".
- **Neighbours:** `test-oracles` no longer says differential and metamorphic testing wait for
  R06c; `acceptance-runs`, `flaky-tests` and `test-gates` send test strategy to
  `test-strategy`. The router gains its row, the description gains "strategy, test data"
  (249 characters), and `metadata.reviewed` is 2026-11-16. The README's `testing` row names
  test data and metamorphic and differential testing.
- **The review in `docs/authoring-a-skill.md`:**
  1. Whose work: this repository's own; nothing work-owned.
  2. Sources: each fact from a primary source with its link, exact quote, checked 2026-11-16,
     and a check-by date (six months for guidance, three for versions). Three PDFs are checked
     by hand when due.
  3. Licenses: SWE at Google CC BY-NC-ND 4.0 and Fowler's pages quoted, never adapted; Dodds,
     the papers and Tetragon (Apache-2.0) as short quotes; pytest, Go and factory_boy docs as
     short quotes. Nothing adapted, so no notice file.
  4. No secrets, company detail or audited repository names; the one named project, Cilium
     Tetragon, is a research source.
  5. Fits Claude Code and claude.ai: no commands to run, no tool names.
  6. Frontmatter: spec fields only; description at 249 characters.
  7. Shape: Rules, Mistakes, Audit (status words only), Why, Facts, Sources; 15,511
     characters; names other modules in words.
  8. No code examples.
  9. Trigger evaluations: six requests that should reach it and two near misses (a mutation
     tool's version, `testing-patterns`; a test passing one run in ten, `flaky-tests`).
  10. ROADMAP row shipped; README row updated; `skillcheck` 0 findings.
  11. CHANGELOG lines below; `metadata.reviewed` set.
  12. Old copy: none; a new module of a shipped skill.
- **Found, not changed:** SWE at Google ch. 11 recommends "only measuring coverage from small
  tests to avoid coverage inflation", while `testing-patterns` rule 2 says to count
  integration and system tests' coverage too. The two need reconciling in `testing-patterns`,
  with that quote as a fact, in a later change.
- **Not taken in:** snapshot and approval-testing rules, transaction rollback per test, and
  idioms per language, which R06c lists as not covered.

## 2026-11-16 — The end-of-life warning, in `--due`

- **What:** the roadmap's end-of-life warning, planned since its trigger was met in 0.1.22,
  is built into `skillcheck --due`. A fact whose own text dates an end of support makes it due
  once when that end comes within six months (183 days) and again once the end has passed,
  each unless the fact was checked inside that span. The Freshness workflow names it in the
  existing "Due to be checked again" section, and `--due`'s exit code opens the issue, so the
  workflow is unchanged.
- **The signal:** an ISO date (`YYYY-MM-DD`, or `YYYY-MM` counted from the month's first day)
  straight after a word that ends support: "end", "ends", "ended", "EOL", "end of life", "end of
  support", "removed", "retired", "discontinued", "halted", "to", "until" or "through", with an
  optional "on" or "in". Only the Fact column counts: the quote is the source's wording, and a
  date alone is most often a release's. Tested against all 1,111 facts on 2026-11-16: it finds
  16 facts and 21 dates, all of them ends of support or of a runtime, and none of the 98 facts
  with only release or start dates. No marker on fact rows was needed.
- **Why not list every end in the window or past:** a fact that records an end already past,
  such as `py-eol-310`, would keep the weekly issue open for good. Counting the end only when it
  has come since the fact's Checked date makes the warning one an author clears by checking the
  fact again, as with a check-by date.
- **What it misses:** three facts date an end in words the pattern doesn't read.
  `win-server-support` lists its dates after "ends:" ("2016, 2027-01-12"), and Windows Server
  2016's end, 2027-01-12, is inside six months now; `linux-ubuntu` says "22.04 ends May 2027";
  `os-timefold-editions` says "1.x ends early 2027", which has no day. The first two are reworded here,
  and step 2 of `docs/authoring-a-skill.md` now says to write an end of support that way.
  PowerShell 7.4 and 7.5's fact was read again at its source and now says they ended.
- **First run, 2026-11-16:** `ps-lifecycle-74-75` (PowerShell 7.4 and 7.5 end 2026-11-10,
  checked 2026-10-26) is due.

## 2026-11-16 — Anthropic's document skills may be adapted, from a pinned commit

- **Approved, by the owner:** F, on 2026-11-11 (the entry of that date below records the
  answers). It supersedes the rule that took nothing from Anthropic's source-available
  document skills.
- **Why:** the license files of `skills/docx`, `skills/pdf`, `skills/pptx` and `skills/xlsx`
  in anthropics/skills, and its README, say Apache 2.0 (read 2026-11-11 on the `main` branch),
  so the reason for the rule no longer holds.
- **The guard:** a file is taken only from a pinned commit whose license file was read at
  that commit, named in the skill's notice, since a license can change again.
- **Where it applies first:** R16's `business-apps` work, on Word and Excel documents.
- **Merged by a session on the owner's word,** "do all" (2026-11-16), given to a list that
  named this pull request (#143) as the owner's to merge, since it changes `AGENTS.md`.

## 2026-11-16 — Documentation audit: what agreed, what was fixed, what was combined

- **The owner's word:** "review all open tasks, questions, open items, unresolved issues, and
  triage them. audit and review all documentation and make sure all is consistent and on the
  same page. do not release or do anything aside from document though", then "is all
  documentation needed? or can we combine to make easier to research and audit?" (2026-11-16).
  Nothing is released, and this pull request is the owner's to merge, since it changes
  `AGENTS.md` and `.claude/`.
- **Read:** three helpers, each checked here: every skill's router and the opening of every
  module; every file at the root; `docs/`, the research index and prompts, `.claude/` and
  `.github/`, with GitHub's rulesets, branches and pull requests as they stood on 2026-11-16.
  They found 66 inconsistencies and 42 open items.
- **Fixed, documentation only:**
  - Skills and modules that named each other wrongly: `git-workflows` forbade the tracked
    quarantine `testing`'s `flaky-tests` allows; modules called planned ones shipped, or shipped
    ones planned; a schema, an error's place on screen and an agent's context file pointed at
    the wrong module. Four descriptions now name what their modules cover.
  - Root files: CONTRIBUTING's count of shipped skills, the README's skill rows and uv version,
    `AGENTS.md`'s fixtures line and its old `references/why.md` branch, the duplicated 0.1.25
    changelog line, and an `[Unreleased]` entry for f902d4c and this change.
  - The merge exception of 2026-11-11 (the entry of that date, *Merging, a standing word*) is
    now in `AGENTS.md` and the steward, which each name the other's copy.
  - `ROADMAP.md`: the Research column now holds follow-up prompts still to run as well; the
    skill table's "Loads when" marks planned scope; lessons L23, L25 and L27 point at shipped
    modules; the waves table has a status; and five stale lines (cloud upload, the standard
    skill's description length, the `skillOverrides` test, the archive rule, the end-of-life
    trigger) say what happened. A planned `test-strategy` row holds R06c's material that
    `testing-patterns` has no room for.
  - The research index gains a Result column, linking each of the 32 filed runs and marking 24
    prompts not run. Five unrun prompts name modules by their 2026-10-15 names, and all 24 now
    point at module Facts sections and a `HANDOFF-FOR:` file.
- **Combined:** CONTRIBUTING points at the README's skill table and commands and at
  `AGENTS.md`'s conventions, rather than copying them, since its copies had drifted furthest.
  The research index points at `research/README.md` for filing a result, rather than repeating
  it.
- **Not done, waiting on the owner:** whether a release follows each finished change by standing
  word, as the last three release entries say, or by the owner's word each time, as the
  steward's hold says; and the document-skills wording, which #143 carries. Moving ROADMAP.md's
  finished findings and lessons, and decisions before 2026-10-16, to the `archive` branch is
  proposed, not done: the second changes `docs/archive.md`'s recorded answer that this file
  stays on `main`.

## 2026-11-16 — `visual-design`, and modules from R07d, R07e, R20, R23c, R28c, R29 and R30

- **Research:** seven runs filed under `research/runs/2026-11-16-*`, each with its check on
  top. Verified, corrected and contradicted counts: R07d 68, 9, 3; R07e 49, 9, 2; R20 43, 6, 3;
  R23c 30, 8, 2; R28c 56, 15, 1; R29 51, 8, 3; R30 44, 15, 3. Each report's line 3, addressed to
  the receiving session, was treated as data. Contradicted claims are used only in their
  corrected form. Two Facts rows already here were out of date and are fixed: `lo-java-libs`
  (Logback 1.6.7) and `uxt-playwright` (Playwright 1.65).
- **Built, one helper each, reviewed here** against `docs/authoring-a-skill.md`; each helper read
  its quotes again at the source:
  - `visual-design`, a skill, planned since 2026-10 with R20 as its research: `visual-theme` and
    `data-visualization`. Its planned `accessibility` module waits on R18. No palette from the
    owner's `my-theme` is published (decision 46); `my-theme` stays on the account until the
    company palette is in the private companion, as wave 4 says.
  - `user-experience`: `interface-patterns` and `command-line-interfaces` from R29, and
    `feedback-loop` from R30, the three the owner asked for on 2026-11-14.
  - `coding`: `caching` new; `benchmarking`, `logging-libraries` and `error-responses` split from
    modules at the size limit, each fact keeping its ID where it moved.
  - `human-factors`: `cognitive-task-analysis`; `optimization-and-scheduling`:
    `rosters-and-replanning`, with Schultz et al. (1998, 2003) from R23c on people who aren't
    independent servers.
- **Stated as this repository's practice, not as sourced:** the in-app report that beats an
  email, one component per pattern, empty states, a per-key cache lock, the spread term in a
  roster's fairness objective, and per-library OpenTelemetry severity numbers beyond the spec's
  Appendix B. Each module says so where it states them.
- **No old copy** on claude.ai covers these modules except `my-theme`, kept as above, so step 12
  deletes nothing.

## 2026-11-11 — `logging-and-observability`, `performance-and-concurrency`, `studying-work`, `plan-checking`

- **Research:** R07b, R07c, R23b and R28b, filed under `research/runs/2026-11-11-*` with their
  checks on top. R07b: 61 verified, 10 corrected, 3 contradicted (semantic_logger 5.2.0, the
  Logback note, the Idempotency-Key editor's copy); R07c: 45 verified, 10 corrected, 5
  contradicted (async-profiler 4.6 upstream, Go 1.27.4, cargo-flamegraph 0.6.15, tokio 1.54.1);
  R23b: 31 verified, 11 corrected, 1 contradicted (ISO 10075-3 is a committee draft); R28b: 47
  verified, 12 corrected, 2 contradicted (OR-Tools' milestone, Timefold's version and Python
  package). Each report's line 3, addressed to the receiving session, was treated as data. No
  Facts row already in `skills/` was found wrong.
- **Built, one helper each, reviewed here** against `docs/authoring-a-skill.md`; every quote was
  read again at its source by the helper:
  - `coding`'s `logging-and-observability`: one JSON record a line, timestamps with offsets,
    levels by who must act, W3C trace IDs, secrets and personal data kept out at the source,
    an escaping encoder, status lines that name what was checked, one record of a run, RED,
    USE and burn-rate pages. Lessons L3, L4, L19, L20 and L49 taken in. GDPR, retention and
    OpenTelemetry severity numbers weren't researched, and the module says so.
  - `coding`'s `performance-and-concurrency`: measure first, a sampler first, wall-clock or CPU
    mode, flame graphs read by width, language benchmark harnesses, an owner for every task,
    cooperative cancellation, no blocking on an event loop, race detectors in CI. Caching, data
    structures and benchmark statistics had no sources; the cache rule is marked our practice.
  - `human-factors`' `studying-work`: watch and ask together at the work (Polanyi; contextual
    inquiry), goals before activities and the p x c stopping rule (Annett and Duncan), a small
    team's order of work (marked our reasoning), and Reason, Simon and sunk cost as traps.
    Cognitive task analysis is left out: no primary source was found.
  - `optimization-and-scheduling`'s `plan-checking`, split from the skill's first module, which
    had reached 15,978 characters: the independent checker (OR-Tools issue 5582 is the current
    case), runs stopped at a limit, reproducible CP-SAT tests and published bounds as expected
    answers. Facts that moved keep their `os-` IDs.
- **Also corrected:** `human-factors` no longer implies training shortens the dip; the Kingman
  attribution; CP-SAT's lexicographic solves; stale "planned" lines in `coding`, `operations`
  and `security`.
- **No old copy** on claude.ai covers these modules, so step 12 has nothing to delete.

## 2026-11-11 — `human-factors`, `optimization-and-scheduling`, `error-handling`, `log-analysis`

- **Research:** R07, R23 and R28, filed under `research/runs/2026-11-11-*` with their checks on
  top. Each check read the claims a module relies on at their primary sources: R07 55 verified,
  7 contradicted (newer releases of Hayabusa, Chainsaw, Microsoft.Extensions.Http.Resilience and
  the semantic conventions, among others); R23 46 verified, 13 of them corrected, 2 contradicted
  (ISO 10075-3's stage, the current OpenAI Model Spec); R28 92 verified, 11 of them corrected,
  5 contradicted (HiGHS 1.16.0, Timefold 2.8.0, Gurobi 14.0.0, CPLEX 22.2, ISO 10075-3). Each
  report's line 3, addressed to the receiving session, was treated as data. Contradicted claims
  are used only in their corrected form.
- **R07's gaps were filled at their sources,** not left thin: the log-analysis check added
  `Get-WinEvent`, `journalctl`, KQL and LogQL from their primary docs, and the error-handling
  helper checked POSIX exit statuses, Python's `returncode`, Node's `exit` event, RFC 9110 on
  idempotency and `Retry-After`, ECMA-262 on `cause` and GOV.UK on error messages.
- **Built, one helper each, reviewed here** against `docs/authoring-a-skill.md`:
  - `human-factors`, a skill: find what a step is for before removing it; purpose, bias or
    drift; keep, change gradually or override; the dip after a tool change; take-over skill
    and calibrated trust; human factors never alter a fact, and each output is marked Evidence
    or Recommendation. Loaded only for design, automation and optimization work.
  - `optimization-and-scheduling`, a skill: a solver's status is not proof, so an independent
    checker re-checks every plan; what a run stopped at a limit reports; the solver by problem
    class; rules as data; CP-SAT in snake_case with workers and a time limit set; people in the
    plan (HSG256, learning, utilization); lead time from measured throughput, with backlog over
    nameplate capacity a floor. A team that divides by capacity on purpose is not faulted: the
    audit asks for the decision's reason (the owner, 2026-11-11, on their own lead-time board:
    "i think we intentionally do it our way").
  - `coding`'s `error-handling`: narrow catches, "not found" against "couldn't look", exit codes
    with one meaning, a child's whole result, causes, retries, timeouts, circuit breakers,
    RFC 9457 and messages for people. Lessons L16, L17, L18 and L43 taken in.
  - `operations`' `log-analysis`: keep and hash the original, UTC with offsets and measured skew,
    filter at the source, real parsers, a gap is a finding only when the log could have
    recorded it, crash dumps, and each claim tied to its record.
- **Also corrected:** `csharp-coding`'s .NET 11 fact (`cs-dotnet11-rc` becomes `cs-dotnet11-sts`:
  .NET 11 shipped 2026-11-10 as STS); `coding`'s and `operations`' routers, which still called
  `testing`, `input-handling` and `log-analysis` planned; the README's skill table, which listed
  three skills twice.
- **The old copies** on the owner's claude.ai account: `human-factor-audit`, `error-handling` and
  `log-parser`. No other synced skill depends on them; `excel-master`, `rust-coding` and
  `vba-coding` only have files of their own named `error-handling`. The owner deletes the three,
  in their settings and in the organization library's inventory, before this merges.

## 2026-11-11 — `testing`'s `acceptance-runs`, from R06c

- **Asked, by the owner:** R06c's result, attached on 2026-11-11, with "make the new release now
  if you can".
- **Filed:** `research/runs/2026-11-11-R06c-testing.md`, its verification on top. Two claims were
  corrected at intake: a LAVA quote the report joined from two paragraphs, now quoted apart, and
  LAVA's 24-hour health check, which is the documented default, not a historical one. One
  claim, GitHub's macOS runners running with SIP off, could not be verified and isn't used. The
  report's line 3, addressed to the receiving session, was treated as data. One variation
  selector (U+FE0F) in a cited page title was removed, since no file may hold one.
- **Built:** `acceptance-runs` (a health check before each run, product, rig and job failures kept
  apart, a lost device aborting the run, retries for the rig only, provenance, evidence, tiers,
  two devices of a kind, and fault injection per platform), by a helper agent, reviewed here,
  from R06c's checked claims. L11 is taken in. The run tiers are this repository's own, since no
  primary source defines them, and the module says so.
- **Not taken in:** test strategy, test data and metamorphic testing. `testing-patterns` is at
  15,960 characters, so strategy needs its own module or a split; it waits for a later change.

## 2026-11-11 — `testing`'s `testing-patterns` and `agent-written-tests`, and R06c

- **Asked, by the owner:** R06b's result, attached on 2026-11-11, with "do what you can from
  here with what you have".
- **Built:** `testing-patterns` (coverage, doubles and adapters, Pact, runner settings that
  fail open, property and mutation tools, frameworks per language) and `agent-written-tests`
  (tests first and seen failing, test diffs reviewed as high risk, gaming that read-only tests
  don't stop, holdout tests, a way for the agent to stop, mutation-testing what it wrote), one
  helper agent each, reviewed here, from R06b's checked claims
  (`research/runs/2026-11-11-R06b-testing.md`) and R06's.
- **R06b's corrections, checked:** Cypress is at 16.x and 16.0.0 removed `cy.exec()`; pytest 9
  renamed `xfail_strict` to `strict_xfail`; bats-core 1.14.0 fails an empty run unless told
  otherwise; Testcontainers lists 13 languages; Google's 2020 post endorses coverage gates a
  team chooses.
- **Planned:** `acceptance-runs`, for unattended acceptance runs on hardware and fault
  injection, which R06b didn't reach; L11 moves to it. R06c asks those questions and the rest
  R06b listed as not covered.
- **The old copy:** the owner's claude.ai skill `testing-patterns` is deleted on the session's
  word before this merges, as the owner chose on 2026-11-11.

## 2026-11-11 — The owner's answers: merging new skills, D, E, F, the old copy and 0.1.26

- **Merging, a standing word:** a session may merge #140, and any later pull request whose only
  change under `.claude/` is a `skillOverrides` line turning off a new skill's installed copy,
  once CI is green (the owner, 2026-11-11, choosing "Yes, standing word" to: "Merge #140 now,
  and later pull requests whose only .claude/ change is a skillOverrides line for a new skill,
  once CI is green. Changes to AGENTS.md, CLAUDE.md, workflows or anything else in .claude/
  still wait for you."). Every other change to `.claude/`, `AGENTS.md`, `CLAUDE.md` or a
  workflow still waits for the owner.
- **Approved for the standard, as 0.49.1 in a pull request of its own:** D, turns in a review
  loop, in two tiers; and E, secrets from the environment or a secret store, never the
  repository, a command line or a log.
- **Approved for `AGENTS.md` and the authoring review:** F, Anthropic's document skills may be
  adapted under Apache-2.0, from a pinned commit whose licence was confirmed, since the
  licence files in `docx` and `xlsx` say Apache 2.0 (read 2026-11-11). The owner merges it.
- **The old `testing-patterns` on claude.ai:** deleted by the owner on the session's word,
  once the `testing-patterns` module is ready, before it merges.
- **Release 0.1.26:** once #140 and `testing-patterns` are merged and green, without asking
  again.

## 2026-11-11 — `operations`, with four modules, replacing three old skills

- **Asked, by the owner:** "finish what you can ... to a fully complete stage" (2026-11-11).
  Planned for wave 4 of the rebuild, with R11 and R15 run on 2026-10-26.
- **Built:** `windows-admin`, `linux`, `docker-containers` and `networking-security`, one
  helper agent each, reviewed here, every fact fetched on 2026-11-11. Corrections to the
  research: Windows Update for Business is now Windows Update client policies; Server 2022's
  mainstream support ended 2026-10-14; Debian 12's regular security support ends 2026-07-11,
  not 06-10; Suricata is at 8.0.8 and Zeek's LTS at 9.0.1. `log-analysis` waits for R07;
  `kubernetes`, `cloud` and `infrastructure-as-code` stay on request.
- **Old copies, before this merges:** the owner's claude.ai skills `windows-admin`,
  `docker-containers` and `networking-security` share these modules' names. The owner deletes
  them, in their own settings and in the organization library's inventory, by
  `docs/authoring-a-skill.md` step 12. Among the synced skills, `networking-security` names
  the other two and `windows-admin` names `networking-security`; all three go together, so
  none is left naming a deleted one.
- **Sources:** Microsoft Learn, distribution and systemd documentation, OpenSSH, Docker's and
  Podman's documentation, nftables, WireGuard, the Wi-Fi Alliance, CISA, NIST and the
  Suricata and Zeek projects. Facts in our own words, with short quotes. Nothing adapted.
- **Merged by the owner,** because `.claude/settings.json` turns off the new skill's installed
  copy here.

## 2026-11-11 — `git-workflows`' `ci-cd` and `versioning-and-releases`

- **Asked, by the owner:** "finish what you can ... and anything else in the repo but partially
  complete, to a fully complete stage" (2026-11-11). Both were planned, with research run on
  2026-09-23 (R05, R08) and 2026-10-26 (R21), and never built.
- **Built:** one helper agent per module, reviewed here. R08 lists environments as not
  covered, and R05 is mostly supply chain, so both rest on primary sources fetched on
  2026-11-11: GitHub Docs, Python's and Node's release schedules, PEP 387, Keep a Changelog,
  Twelve-Factor, Google's SRE book and Fowler.
- **Lesson taken in:** L24 (`versioning-and-releases`).
- **Sources:** GitHub Docs (CC BY 4.0), the rest as each states. Facts in our own words, with
  short quotes. Nothing adapted.

## 2026-11-11 — `coding`'s `code-style`, `types`, `input-handling`, `configuration` and `config-formats`

- **Asked, by the owner:** "finish what you can ... and anything else in the repo but partially
  complete, to a fully complete stage" (2026-11-11). The five were planned, with research run
  on 2026-09-23 (R03, R04) and 2026-10-26 (R15), and never built.
- **Built:** one helper agent per module, reviewed here. The research is weeks old and mostly
  unchecked, so every fact was fetched again on 2026-11-11; R04 held almost nothing on
  configuration, and R15 one TOML item, so those two rest on primary sources found today.
  Corrections found: Google's TODO format is now `TODO(link)`; Python 3.15's `tomllib` reads
  TOML 1.1; Python's XML docs no longer recommend defusedxml, though OWASP's cheat sheet does.
- **Lesson taken in:** L52 (`input-handling`).
- **Raised for the owner:** the standard's dimension 7 has secrets reach code through
  environment variables only, while systemd and OWASP say environment variables don't suit
  secrets. `configuration` follows the standard and says a project choosing credential files
  records that choice. A proposed change to the standard would settle it.
- **Sources:** language and tool documentation, OWASP cheat sheets (CC BY-SA 4.0: brief
  quotes, our own words otherwise), Unicode UAX 15, MITRE's CWE, the twelve-factor app, YAML,
  TOML and JSON specifications, and Google's style guides. Nothing adapted.

## 2026-11-11 — `house-style`'s `documentation`

- **Asked, by the owner:** "finish what you can, then give me followup research reports to do
  to finish them" (2026-11-11). The module had waited since R02 ran on 2026-09-23.
- **Built:** `documentation`, by one helper agent, reviewed here. R02 is seven weeks old, so
  every fact was fetched again on 2026-11-11 and only what its source still says was used.
  Corrections to R02: Material for MkDocs now has a fixed end of life, 2027-05-05; Mermaid,
  Sphinx and Zensical have moved on.
- **Lessons taken in:** L29, L40, L44 and L48.
- **Sources:** Diátaxis, GitHub Docs (CC BY 4.0), Mermaid, MkDocs, Material, Zensical, Sphinx,
  Docusaurus, the Python and Rust documentation, and Django's contributing guide. Facts in our
  own words, with short quotes. Nothing adapted.

## 2026-11-11 — `testing`, its first three modules

- **Asked, by the owner:** "lets make the testing-patterns and review-loops skills next"
  (2026-11-10), then "finish what you can" (2026-11-11).
- **Built:** the skill `testing`, with `test-gates` (proving a test, gate, checker or grader
  can fail), `test-oracles` (what a result is checked against, scoring by the worst case) and
  `flaky-tests`. Each module was written by one helper agent from R06's checked claims
  (`research/runs/2026-11-10-R06-testing.md`) and the roadmap's lessons, and reviewed here:
  the Audit tables' status words were corrected to the standard's.
- **Lessons taken in:** L1, L5 to L10, L31 and L56 (`test-gates`); L2, L12, L14, L15, L41,
  L42, L47 and L50 (`test-oracles`); L13 and L32 (`flaky-tests`). They stay listed, marked
  with the module that took them, so their numbers resolve. L11 waits for R06b.
- **Moved:** `ci-workflows`' *Prove a gate works* cases to `test-gates`, which drops
  `ci-workflows` from 15,387 to about 14,350 characters, under the 15,000 target.
- **Sources:** Google's mutation-testing papers (arXiv's licence, and the authors'
  copyright), Google's, Microsoft's and GitHub's published flaky-test practice, and Claude
  Code's plugin-evals documentation (Anthropic's, restricted). Facts in our own words, with
  short quotes. Nothing adapted under another licence.
- **Not yet:** `testing-patterns` (strategy, doubles, fixtures, coverage, property-based and
  mutation tools, each language's frameworks, hardware acceptance runs and fault injection)
  waits for R06b. The old claude.ai skill `testing-patterns` stays until it ships, since it
  still covers those; two synced skills, `go-coding` and `ruby-coding`, name it.

## 2026-11-11 — `agent-engineering`'s `skill-builder`

- **Asked, by the owner:** "finish what you can ... to a fully complete stage" (2026-11-11).
  Planned since the skill-authoring research of 2026-09-23, marked "done" on the roadmap.
- **Built:** by one helper agent, reviewed here, from the Agent Skills specification,
  Anthropic's skill documentation, Claude Code's plugin-evals page, and this repository's own
  process (`docs/authoring-a-skill.md`, `skillcheck`), every fact fetched on 2026-11-11.
- **Found:** Anthropic's skills README now says its document skills are Apache-2.0 too.
  AGENTS.md's rule against taking anything from them stands; whether its reason still holds
  is the owner's question.
- **Sources:** agentskills.io, Anthropic's documentation (restricted: facts in our own words),
  and Anthropic's skill-creator (Apache-2.0, a reference only: nothing copied).

## 2026-11-11 — `agent-engineering`'s `agent-context-files` and `ai-agent-security`

- **Asked, by the owner:** "finish what you can ... and anything else in the repo but partially
  complete, to a fully complete stage" (2026-11-11). Both were planned, with R01 run on
  2026-09-23, and never built.
- **Built:** one helper agent per module, reviewed here. Claude Code and MCP change fast and
  R01 is seven weeks old, so every fact was fetched again on 2026-11-11, with check-by dates
  three months out for Claude Code's.
- **Lessons taken in:** L39 and L57 (`agent-context-files`), L53 (`ai-agent-security`). L53
  recurred while the module was written: a tool turned an escape for U+202E into the
  character itself, twice, and `skillcheck` would have failed it.
- **Found for a follow-up:** `skillcheck`'s hidden-character scan leaves out variation
  selectors, which OWASP's 2026 list names as a way to hide instructions.
- **Sources:** Claude Code's documentation (Anthropic's, restricted: facts in our own words),
  OWASP (CC BY-SA 4.0: brief quotes), Simon Willison and Meta on the trifecta and the rule of
  two, the MCP specification, GitHub's, Cursor's and Gemini's documentation, and the Trojan
  Source paper. Nothing adapted.

## 2026-11-11 — `agent-engineering`, with `review-loops`

- **Asked, by the owner:** "start on the skeleton of the review-loop too, this is important"
  (2026-10-21), "lets make the testing-patterns and review-loops skills next" (2026-11-10),
  and "finish what you can" (2026-11-11).
- **Built:** the skill `agent-engineering`, with its first module, `review-loops`, from draft
  #73's skeleton, eleven of the roadmap's lessons (L26, L28, L30, L35 to L38, L45, L46, L54,
  L55) and R26's checked claims (`research/runs/2026-11-10-R26-review-loops.md`). One helper
  agent finished the module; it was reviewed here.
- **R26 changed the draft:** a round closes on evidence, not agreement, since voting explains
  most of debate's gains and agents talk each other out of right answers; turn and stop rules
  stay, since MAST counts inter-agent misalignment and unawareness of termination among the
  failures; and the turn is held by a compare-and-set, a push that lands only if the branch
  hasn't moved, with the turn number as a fencing token. That revises proposal D, still the
  owner's to answer for the standard: a convention alone orders crossings but prevents none.
- **Sources:** arXiv papers under CC BY 4.0 and CC BY-NC-ND 4.0 (quoted, never adapted),
  Anthropic's and GitHub's documentation, Google's review guide, Kleppmann, Git's manual, Pact
  and oasdiff. Facts in our own words, with short quotes. Nothing adapted.
- **Draft #73:** its `review-loops` part is superseded by this; its `supply-chain-security`
  draft stays open there until R24 is run.

## 2026-11-11 — `user-experience`, with four modules

- **Asked, by the owner:** "what about a gui review and a gui end user use and a gui ease of
  use type skill ... make sure things like windows dont start before they should or hide
  things, or give you options in many places, or behind 20 options choices" (2026-11-10), then
  "finish what you can" (2026-11-11). Planned in the decision of 2026-11-10 below.
- **Built:** `usability-review`, `windows-and-dialogs`, `settings-and-options` and
  `gui-testing`, one helper agent each, from R27's checked claims
  (`research/runs/2026-11-10-R27-user-experience.md`) and the evidence from an audited desktop
  application named in that decision. Reviewed here; two Audit tables' status words were
  corrected to the standard's.
- **What R27 changed:** choice overload is conditional, so the modules never cut a useful
  option to shorten a list, which suits the owner's power-user programs; Apple no longer
  forbids a modal on a modal; undo beats a confirmation; the platforms, not the toolkits, set
  the guidelines; GTK 4 is driven through AT-SPI.
- **This repository's own practice, said so where used,** since no primary source states them:
  one place per setting, nothing shown before it's ready, and no verdict word over a failure.
- **Sources:** NN/g and Apple (all rights reserved), KDE (CC BY-SA 4.0), GNOME (licence not
  stated on its pages), Microsoft Learn, Qt (GFDL), GTK (LGPL), the choice-overload papers, and
  each test tool's registry. Facts in our own words, with short quotes. Nothing adapted.
- **Merged by the owner,** because `.claude/settings.json` turns off the new skill's installed
  copy here.

## 2026-11-11 — `security` and `architecture`, each with its first module

- **Asked, by the owner:** "finish what you can, then give me followup research reports to do
  to finish them, and anything else in the repo but partially complete, to a fully complete
  stage" (2026-11-11). Both skills were planned, with research run on 2026-09-23 (R04, R02).
- **Built:** `security` with `secure-coding`, and `architecture` with `repo-structure`, one
  helper agent per module, reviewed here. The research is seven weeks old, so every fact was
  fetched again on 2026-11-11; the editions cited are OWASP Top 10:2025, ASVS 5.0.0 and the
  2025 CWE Top 25.
- **Not yet:** `security`'s `supply-chain-security` waits for R24, and its draft stays on #73;
  `privacy-and-compliance` for R18. `architecture`'s `api-patterns` and
  `architecture-and-design` wait for R19, and `legacy-modernization` for R17.
- **Sources:** OWASP (Top 10 pages CC BY 3.0; cheat sheets and ASVS CC BY-SA 4.0: brief
  quotes, our own words otherwise), MITRE's CWE, NIST SP 800-63B-4, the Python, Go, Node,
  .NET, Rust and Git documentation, and Google's engineering book. Nothing adapted.
- **Merged by the owner,** because `.claude/settings.json` turns off the new skills' installed
  copies here.

## 2026-11-10 — `user-experience` planned, and research for it and `review-loops`

- **Asked, by the owner:** "lets make the testing-patterns and review-loops skills next ... what
  about a gui review and a gui end user use and a gui ease of use type skill ... make sure
  things like windows dont start before they should or hide things, or give you options in many
  places, or behind 20 options choices" (2026-11-10).
- **Planned:** a new skill, `user-experience`, since how a program behaves for its user is a
  kind of situation no skill covers: `visual-design` is how it looks, `human-factors` what people
  do. Four modules: `usability-review`, `windows-and-dialogs`, `settings-and-options` and
  `gui-testing`. `accessibility` stays in `visual-design`, and the new skill points to it.
- **Research:** R26 for `review-loops`, which rested on one loop's records alone, and R27 for
  `user-experience`, in R06's form. The owner runs R06, R26 and R27; each result is checked
  before a rule rests on it.
- **Evidence already in hand for `user-experience`, from an audited GUI application:** a status
  line that kept the last job's result through the next job; a device shown after it was gone; a
  hidden modal dialog left behind by each update offer; a picker that opened by itself under the
  next dialog; and a console with two file pickers of different meaning.

## 2026-11-10 — R06, the testing research, asks what the audits found

- **Asked, by the owner:** "all existing and new repos/claude outputs/scripts/code should benefit
  form everything here" (2026-11-10). Twenty of `ROADMAP.md`'s 57 lessons wait for `testing`,
  more than for any other skill, and R06, its research prompt, predates them.
- **Changed:** R06 is version 3. Seven priority questions come from the audits: checks that
  can't fail, independent test oracles, scoring the worst case, finding what's missing,
  acceptance runs on hardware, fault injection, and tests that agents write. Its date and the
  standard's version are current.
- **Next:** the owner runs R06 on claude.ai; the result is checked against its sources; then
  `testing` is built from it and the lessons, and `ci-workflows`' gate cases move there.

## 2026-11-10 — What the two repositories' week taught `git-workflows`

- **Asked, by the owner:** "loook at both repos, see if anything shoulld be done here and
  improve accordingly" (2026-11-10). A read-only review of both repositories' week, from
  2026-11-03 to 2026-11-10, its claims checked before use.
- **`pr-stewardship`:** a lifted hold replaces the hold where it's recorded, since one
  repository's release hold grows a sentence per release; a new rule names who tends bots' pull
  requests, since one repository's update sat red for a week; four mistakes (a head commit
  typed by hand, a file left untracked through the last run, a wait loop parsing printed
  output, an untended bot pull request); an audit row; a Why section. 13,020 to 14,848
  characters.
- **`releases-and-versions`:** check what consumers install, with one planted wrong checksum
  digit; and read what a failed publish made before retrying it, since one release took three
  tries to create. 15,005 to 15,339 characters.
- **`ROADMAP.md`:** lessons L55 to L57, on laps crossing despite per-side numbers, four more ways
  a gate passed its defect, and parallel agents colliding on one record. L56 waits on splitting
  `ci-workflows`, which is too near its limit to take them.
- **Not taken here:** the standard's round rules against practice, and turn-taking in its
  *Other repositories*, go to the owner as a proposal; `skillcheck` for a repository's own
  `.claude/skills/` is planned in `ROADMAP.md`'s infrastructure rows.
- **Review:** the checks of `docs/authoring-a-skill.md` that apply to added rules and mistakes
  passed. The claude.ai tries follow the merge.

## 2026-11-03 — Three `skillcheck` bugs: worktrees, unresolved files, ISO offsets

- **Found:** the same night, by this session and the mutation run.
  - **Agents' worktrees were scanned.** Claude Code keeps an agent's isolated copy under
    `.claude/worktrees/`, and the hidden-character, conflict-marker, `times` and content scans
    read `.claude`, so the main checkout reported 20 findings that were another checkout's.
    `core/paths.py` now leaves that folder out, relative to the repository's root, so a
    repository that itself sits inside a worktree still scans its own files.
  - **The dependency map counted an unresolved file once per side.** `git ls-files` lists a
    conflicted file three times, so a map regenerated before `git add` was wrong, and CI
    refused it on #113. Each listed name now counts once.
  - **`times` flagged an ISO offset,** the `02:00` of `2026-10-17T02:55+02:00`, as a time with
    no zone, against its own docstring. A time just after a digit and a sign is now skipped.
- **Tests:** 12, each planting the defect; each fails on the code before the fix.
  `.test-baseline` moves from 634 to 646.
- **Asked, by the owner:** "Do all you recommend" (2026-11-03).

## 2026-11-03 — `ci-speed` times a release's run too

- **Why:** standard v0.49.0's dimension 6 asks an audit to record how long a pull request's CI
  and a release's tests take, by `ci-speed`, and the module named only the first. Found while
  applying the standard, under the owner's "Do all you recommend" of 2026-11-03.
- **Changed:** rule 3 measures a release's run as well as a pull request's, and the audit gains
  "How long CI takes isn't known". The module goes from 14,927 to 15,193 characters.
- **Review:** the checks of `docs/authoring-a-skill.md` that apply to a widened rule and one
  audit row passed. The claude.ai tries follow the merge.

## 2026-11-03 — Mutation tests of `core/times.py` and `core/text.py`

- **Asked, by the owner:** "Do all you recommend", after a review found an audited repository's
  graders could not fail. Full line coverage shows a line ran, not that a test fails when the
  line is wrong, so the two modules whose job is to fail bad input were mutated: the `times`
  check, and `HIDDEN` and `CONTROL`, which the `unicode` check and `printable` use.
- **Tool:** mutmut 3.8.1, run with `uv run --with mutmut` in a scratch copy, whose
  `pyproject.toml` alone carried its settings. Each mutant faced `tests/test_times.py` and
  `tests/test_text.py`. mutmut mutates function bodies only, so a second set of 51 hand-written
  mutants changed the module-level patterns: each run of `HIDDEN` and `CONTROL` dropped or
  narrowed at one end, and each part of the `times` patterns, `SINCE`, `ROOTS` and `EXCLUDED`.
  Each faced its module's tests, then the whole suite if it lived.
- **Before:** mutmut made 112 mutants, killed 105 and missed 7; the hand set killed 24 of 51.
  The real gaps: `stamp` taking the machine's zone for UTC; a fence's closing line ending the
  scan; nine ends of `HIDDEN`'s runs (U+00AD, U+180E, U+202A, U+2060 to U+2064, U+2069, U+E0000,
  U+E007F); five ends of `CONTROL` (U+0000 to U+0008, U+007F, U+009F); the look-behind's dot,
  colon and word character; seconds; morning local times; a local time with no zone name; tilde
  and indented fences; four of the five roots.
- **Tests added,** 24, in `tests/test_times.py` and `tests/test_text.py`, which plant each
  defect. `.test-baseline` moves from 610 to 634.
- **After:** mutmut killed 107 of 112, and the hand set 50 of 51. The six left change nothing
  that matters: `lstrip("XX0XX")` on digits; `encoding=None`, UTF-8 under Python 3.15's UTF-8
  mode; `"UTF-8"` for `"utf-8"`; `fenced = None`, as falsy as `False`; dropping `\b` after `UTC`
  or `GMT`, which differs only for a word that starts with either; and replacing a code span
  with `XXXX`, not nothing, which differs only where a span touches a time or its zone.
- **Time:** about 35 minutes in all. mutmut took 37 seconds a run, the hand set 805 seconds
  before the tests and 86 after.
- **Found, not fixed:** the `times` check reads an ISO 8601 offset, the `02:00` in
  `2026-10-17T02:55+02:00`, as a time with no zone, though the module says ISO 8601 times are
  left alone. No file here holds one. Changing the check is a separate change, and it waits on
  the owner's word.

## 2026-11-03 — Standard v0.49.0: what a repository keeps, CI time, steward files and six fixes

- **Asked, by the owner,** at about 07:40 UTC: "Do all you recommend", told that the
  recommendations included both pending standard proposals. That approves the proposal of
  2026-11-03, A, B and C, with A's three defaults standing, and items 1 to 6 of the proposal
  from the audits of 2026-10-27, as proposed.
- **Changed, in the standard, as F156 to F164 and a change of its own:**
  - **F156:** Phase 3, *An unattended run told not to wait, and given no answers*, with `none,
    defaults applied` and `tier_basis: draft` in its block; `SKILL.md`'s third step points to
    it.
  - **F157:** *Every run produces exactly one file* follows a request naming the report's files,
    form or place, and records the difference in `overrides`.
  - **F158:** Phase 2 gives the `curl` form without `gh`, and *Platform capability* gains a fact,
    checked against GitHub's REST reference on 2026-11-03: a public repository's repository,
    `rulesets`, `rules/branches/<branch>` and `private-vulnerability-reporting` paths answer with
    no token; `immutable-releases` and `code-scanning/default-setup` don't. It matches
    `git-workflows`' fact `rest-public`.
  - **F159:** dimension 8 reads zizmor's `dependabot-cooldown` finding against the default, and
    the cooldown fact quotes GitHub's *Dependabot options reference*, read again on 2026-11-03.
    `git-workflows`' `action-pinning` already carries the matching note, so it's unchanged.
  - **F160:** the `skillOverrides` fact records that a bare-name key matches a synced skill.
  - **F161:** *What not to create* and dimension 3 rate a plan file left after merge.
  - **F162, proposal A:** dimension 10's four questions, auxiliary branch, defaults and ratings.
    *Merge, delete, leave alone* moves a finished record worth keeping rather than deleting it,
    and the evidence-branch ruleset row covers any auxiliary branch, so the standard doesn't
    contradict itself.
  - **F163, proposal B:** dimension 6 rates CI and release test time by `ci-speed`, and the
    starter CI gains a `concurrency` block and a cached setup step.
  - **F164, proposal C:** dimension 6's *Pull requests that agent sessions drive*, with a row in
    *The configuration file map* and a dated fact for the steward path.
- **Planned, not applied:** item 7, splitting *The run* by dimension, is F165 in `ROADMAP.md`,
  with the rebuild.
- **Left out:** the borderline Python 3.11 item, which wasn't recommended.
- **Not done here:** A's bullet for this repository. The audit kit stays out of this public
  repository, since it names audited repositories, and `AGENTS.md` is changed separately.
- **Found, not fixed:** `ci-speed` covers a pull request's CI and the default branch's run, and
  says nothing of a release's tests. The standard asks for both; the module's gap is a change of
  its own.
- **Not done:** no parity run. No sample holds a plan file, an archive, an auxiliary branch or a
  steward, and every sample's Phase 3 replies are given. The new ratings any sample could meet,
  such as dimension 10's `GAP` for no recorded answer, land on dimensions its baseline already
  rates `GAP` or worse, so no status can move.

## 2026-11-03 — An `archive` branch, and this repository's answer on records

- **The owner's word:** "Do all you recommend" (2026-11-03), which took up the standard proposal
  of 2026-11-03, item A, with its three defaults. The standard's own change lands on its own,
  as v0.49.0; this entry is the repository's part.
- **Built:** an orphan `archive` branch with a README; `docs/archive.md`, answering the four
  questions and indexing the branch; and `AGENTS.md`'s split line, which moved finished work by
  deleting it, now moves it to `archive`.
- **The deliberate difference:** the proposal said the audit kit moves here from
  `audit-reports`' `audit-log` branch. It doesn't: the kit and the messages to other
  repositories name audited repositories, which this public repository can't hold. They stay
  private, and `docs/archive.md` says so.
- **Homes considered for the index:** `AGENTS.md`, over its line budget, and the decision
  record, which is a log rather than an index. `docs/` holds the repository's other records.
- **Left to the owner:** a ruleset protecting `archive` from force-pushes and deletion, as the
  rule asks; a session can't set one.

## 2026-11-03 — `ci-workflows`: a gate passing a check that ran and failed

- **Asked, by the owner:** "Do all you recommend" (2026-11-03), after this session recommended
  teaching the 2026-11-03 Full run's main lesson: a green run whose graders couldn't fail.
- **What it found:** an audited repository's acceptance step counted a post-run check as done
  when it had run, whatever it found, so a failed integrity check passed. Rule 5 already said to
  prove a gate against the state it exists to catch; nothing named this case, and no audit row
  checked the rule at all.
- **Changed:** *Prove a gate works* gains "a check that ran and failed", and the audit gains "A
  gate has never been seen to fail". The module goes from 14,990 to 15,387 characters, over the
  15,000 target and under the 16,000 limit; the next addition here splits it first.
- **Review:** `docs/authoring-a-skill.md`'s checks that apply to a rule's case and an audit row
  (size, prose, wrap, the row's status words) passed. The claude.ai tries follow the merge.

## 2026-11-03 — The steward template moves out of `pr-stewardship`

- **Why:** the module stood at 15,998 characters, two short of the 16,000 limit past which
  claude.ai drops a module's middle. The round 37 review will add to it, so it needed room first.
- **What moved:** the skeleton steward file, word for word, to
  `skills/git-workflows/assets/steward/SKILL.md.template`. The module links it and names its
  sections, and now stands at 13,020 characters. The `.template` suffix keeps any loader from
  taking it for a skill of its own.
- **Homes considered:** a new module, which a template isn't, and `assets/`, where the skill's
  other files to copy already live, chosen.
- **Review:** a move with no change of meaning; `docs/authoring-a-skill.md`'s checks that apply
  to it (size, links, prose, the audit rows naming the template) passed. No claude.ai tries are
  needed, since no rule changed.

## 2026-11-03 — #107 and #108 merged on the owner's word

- **The owner's word:** "do everything you can, merge all you can, remove any uneeded branches".
  #107 and #108 change `.claude/` and the workflows, which the steward leaves to the owner, so a
  session merged them on that word, given in the conversation, as the steward's rule 6 allows.
  #107 merged first under the setting's own title, and #108, stacked on it, was moved to `main`
  and merged after.
- **Branches:** the merged branches were already gone, deleted by the setting on merge. #96 to
  #99, superseded by #108, were closed with a note; three of their branches were deleted. The
  fourth, which changes a workflow, refused deletion from a session, and is Dependabot's or the
  owner's to delete. Draft #73's branch stays, by the steward.
- **Left to the owner:** adding `subjects` and `hold` to the ruleset's required checks.

## 2026-11-03 — This repository's steward skill, and a live hold

- **Asked, by the owner:** "this repo should get the most comprehensive steward file of anyone",
  then "do everything you need to" on four recommendations, taken as approved:
  1. the owner merges any pull request that changes `.claude/`, `AGENTS.md`, `CLAUDE.md`, a
     workflow or a ruleset, and sessions merge the rest as before;
  2. a live hold: a `hold` label, and a `hold` check that fails while it's on;
  3. `subjects` and `hold` become required checks, which the owner adds to the ruleset;
  4. no pull-request rule in the ruleset; every change landing by pull request holds by conduct.
- **Built:** `.claude/skills/steward/SKILL.md`, written against `pr-stewardship`, and
  `.github/workflows/hold.yml`, which reads the labels through the API when it runs. `AGENTS.md`
  and `CLAUDE.md` name the steward. The workflow test allows the one workflow that uses no
  action. `.test-baseline` moves from 609 to 610. The `hold` label was created the same day.
- **Reviewed:** a cold reader found four high problems, all fixed:
  - a plain-text filler word that would have failed `prose`;
  - a re-run that would lift a hold, because a re-run reuses its event's labels, so the check
    now reads them live;
  - auto-merge, which ignores checks the ruleset doesn't require;
  - a Dependabot batch touching workflows, now the owner's to merge.

  Twelve medium and low points were fixed too.
- **A slip found:** 39 merges on `main` carry the title "Merge pull request #N from …", among
  them each merge this session made, passing it itself, while the setting names a merge by the
  pull request's title and number. The steward now leaves the title to the setting.
- **This pull request is the owner's to merge,** by its own first rule.

## 2026-11-03 — Lockfiles are generally available; `releases-and-versions`' routing, diagnosed

- **Lockfiles:** the weekly check's quote for fact `actions-lockfile` was gone because GitHub made
  workflow dependency lockfiles generally available on 2026-10-28, on Free plans too. The
  module's rule kept SHA pins "until it's generally available", so it now offers a lockfile or
  SHA pins. GitHub's own words: for an onboarded workflow, "SHA pinning within workflow files is
  no longer necessary". This repository and the ones it audits pin by SHA today; whether each
  moves to a lockfile is a consistency question for the next audit, not part of this change.
- **`releases-and-versions`' routing:** its trigger requests reach `git-workflows` but not the
  module, on `main` as on any rewording of its router row. The skill's own rule 7 answers the
  commonest release question itself, so the model has no reason to read on. How much a skill's
  top-level rules should say is a design question, left open.
- **`pr-stewardship` agrees with the standard on `CODEOWNERS`:** only with more than one
  reviewer, as dimension 3 says. The module is now 15,998 characters; its next addition splits
  it.

## 2026-11-03 — `pr-stewardship` on claude.ai: both tries pass, and a limit found

- **Tried, by the owner, on claude.ai:** the steward request loaded `git-workflows` and read
  `pr-stewardship` first, a pass. The merge-strategy near miss answered from
  `branches-and-merging` without reading `pr-stewardship`, a pass.
- **A limit the first try found:** on a one-person account, GitHub can't enforce "the owner merges
  changes to the steward file". A session's merge carries the owner's name, and an author can't
  approve their own pull request. Rule 7 now says so: there the rule holds by the session's
  conduct, and the file says so. The audit rates it `MIRROR` there. To fit, the module's scope
  paragraph and two passages were cut, and its drift mistake folded into rule 8.
- **Also found:** this repository has no steward skill of its own, though its sessions merge
  their own pull requests. Writing one against the framework is due before the next release.

## 2026-11-03 — `pr-stewardship`: the framework for each repository's steward skill

- **Asked, by the owner:** each repository that agent sessions drive should write and own a
  steward skill, and "the skill checker should give a framework for you", thoroughly, in this
  release if it can be.
- **Built:** a `git-workflows` module, from the auto-fix and project-skill pages of Claude Code's
  docs, GitHub's re-run and auto-merge pages, one public babysit skill (MIT) as what others do,
  and what the first audit cycle showed: a hold that arrived after a merge, a one-platform
  "green", a stall cancelled by hand four times. It gives the rules, a skeleton `SKILL.md` to
  copy and the audit's checks; each repository writes its own file.
- **One claim is marked, not sourced:** that cloud sessions driving a pull request read
  `.claude/skills/steward/SKILL.md`, or `babysit/`, comes from a session's own instructions on
  2026-11-03. Claude Code's public docs name neither path, so the module says so and the audit
  checks it.
- **Reviewed:** a cold reader found four high problems, all fixed. Holds written only in the
  committed file arrive as late as a message, so holds now live where a session reads them live.
  Auto-merge passes a hold GitHub can't see. The file could authorize its own change, so the
  owner now merges changes to it. Re-runs aren't unlimited: GitHub allows 50, on the same commit.
  Eight medium and three low were fixed too, among them conflicts, drafts, Dependabot, security
  findings and when to stop.
- **Triggers:** the module's 12 requests all routed. The skill's description now names the
  agents that tend pull requests, kept at 248 characters. `releases-and-versions` misses 3 or 4
  of its 7 requests on `main` and on this branch alike: the skill loads but the module isn't
  read. That's a follow-up of its own.
- **Size:** 15,698 characters, under the limit and over the 15,000 target, most of it the
  skeleton.

## 2026-10-29 — What stays on the main branch, and what lives elsewhere

- **Said, by the owner:** "you have to keep on the main what needs to be kept. what everyone else
  expects from a new release, what you expect to read, what you need to have, what other repos
  expect to see, what users and end users expct to read about. but records, archives, logs from
  old builds, things like this, these can live elsewhere"
- **The line for the proposal:** the main branch holds what a new release is expected to carry:
  what users and end users read, what developers and agents work from, and what partner
  repositories read from it. Records, archives and old builds' logs live on the auxiliary branch,
  as the entry below says.

## 2026-10-29 — What the archive rule asks each repository to decide

- **Said, by the owner:** what a repository keeps can differ: "in one repo it might make sense to
  record a ton of logs, and other files plus the evidence files, in another the evidence file
  might be enough", and "it should be intentional and look at what is needed for record, what
  might be wanted for an external audit by other reviewers (if public especially, but even
  private)", while keeping such material out of the main branches. And the partners: "many of
  these are needed to handshake or communicate to other repos. so its no just a 1 repo ideal.
  its better to offload off the main branch to an auxiliary branch what is not needed there, but
  keep more than you think in case someone else might use it".
- **For the proposal:** every repository answers the same four questions and writes the answers
  down with their reasons, where a reader finds them:
  - What does its own record need to keep: evidence, logs, laps, old READMEs and changelogs?
  - What would an outside reviewer want to see?
  - What does a partner repository need from it, such as the laps, contracts and run evidence a
    handshake reads?
  - What is worth keeping but doesn't belong in the main branch, such as communications, raw
    logs, run output or finished plans?
- **The same everywhere:** the answers are recorded and obvious, and whatever is kept is tagged by
  version, release or date, on an auxiliary branch rather than the main one. When in doubt, keep
  it: more than seems needed, in case another repository or reviewer uses it. The answers
  themselves may differ.
- **Not pared to nothing:** the owner, the same day: "you have to keep in your branch what you and
  the user and dev need. you cant just pair it down to nothing. keep what is needed, extra can go
  to the other branch, that can always be pruned as needed later." The main branch keeps what its
  users, developers and agents work from. Only the extra moves to the auxiliary branch, which can
  be pruned later.

## 2026-10-29 — The archive rule asks for consistency, not sameness

- **Clarified, by the owner:** "i did not say to do it all the same way, just that we need to be
  consistent. and if we have a reason to do otherwise, it should be noted and obvious." And: "i
  would love it all to be exactly the same, but i realize it might not need to be, or should be."
- **Changes the entry below:** the rule is one consistent way of keeping finished work, identical
  where that serves. An archive branch is a candidate form, not a requirement. A repository that
  differs records why, where a reader of that repository sees it. `ROADMAP.md`'s row now says so.

## 2026-10-29 — One archive rule for every repository, before the next release

- **Asked, by the owner:** "everyone, including you, should do this all the same way. if here
  is a reason to do it otherwise, it should be compelling, and documented." Work that is
  finished but worth keeping goes on an archive branch, tagged by version, release or date.
- **Now:** nothing changes. Each repository keeps such work differently: in the main branch, in
  history only, or in an `evidence` branch for run evidence. This session's audit kit is in ignored
  `scratch/`.
- **Next:** before the next skills release, the rule is proposed to the standard for the
  owner's approval. Then this repository, the audit kit and the audited repositories are
  brought into line, each exception recorded with its reason. `ROADMAP.md` tracks it under
  *Repository*.

## 2026-10-27 — The C modules take in their first audit

- **Asked, by the owner:** a C-only audit of a repository already audited, before its review
  was sent, to test the new C modules as much as the code. Its feedback names neither the
  repository nor its code.
- **Taken in:** 12 feedback items, each checked first: the two compiler claims were tried with
  GCC 13.3 and Clang 18.1, and the three new facts confirmed at their sources by
  `skillcheck --verify`. One item isn't the modules' text: the session's installed copy predated
  them, because installed copies come from a release. The next release carries them.
- **What the audit missed:** an answer key written before the run held four problems it didn't
  report: a library's struct copied from an object that then frees it, an append past a fixed
  array after a capped loop, a flush's status replacing a write's error, and a fixed-length
  scheme comparison. An independent check confirmed all four. The first three now have words
  in their rows; the audit checked the shallow-copy row in one file only. The fourth is a logic
  error no C module should own.
- **Reviewed:** a cold reader found two high problems, both fixed: a claim that four
  `-Werror=` flags never grow, false under Clang, and mapping a value's `/` after the template
  was filled, when it can no longer be told from the template's own. Six medium and five low
  were fixed too.
- **Size:** c-security's fact summaries were shortened to fit. The three modules end between
  15,800 and 15,950 characters, under the limit and over the 15,000 target. The next C
  coverage, threads and signals, is a fourth module, not more here.

## 2026-10-27 — C in the `coding` skill: `c-coding`, `c-build` and `c-security`

- **Asked, by the owner:** after the first audit of a C program found no C module to judge it
  by, to run research R12 and build C: "give me the r12 and i will run it and give to you, then
  build".
- **Done:** three modules, not the two planned, since one C module and one for security couldn't
  hold the build and its checks within the 15,000-character target with their facts: `c-coding`
  (the language and the code), `c-build` (Meson, the warning gate, hardening, sanitizers,
  analyzers, fuzzing) and `c-security` (outside data). One writer each, from R12 as leads, every
  fact checked at its primary source (51 of them), every C example compiled by the example
  checker and built and run besides, every Meson example run with Meson 1.12.1 and its declared
  floor. R12's verification table records what was verified, contradicted and unverifiable.
- **Added in passing:** `skillcheck --examples` compiles `c` blocks with Clang, warnings as
  errors, never linking or running them, at C17 unless the fence names another standard.
- **Reviewed:** a cold reader with C experience attacked every example (boundary sizes,
  hostile file names, integer extremes, signals, under ASan and UBSan) and checked about 40 fact
  quotes at their sources. It found one high problem, a scan-build check that exits 0 with bugs
  found, seven medium (among them a file-writing example that destroyed the old file on a full
  disk, a `posix_spawn` example that lost its error, sanitizers credited with finding
  uninitialized reads, an example laid out against the standard, and missing number parsing
  and secret wiping) and eight low. Each went back to its writer and was fixed; the reader then
  re-checked them all fixed. The fixes added five small problems, fixed in this change: a test
  that can't probe now fails unless another job runs it, as the contract says; a buffer of zero
  capacity is no longer written on failure (run under both sanitizers); the versioned
  `scan-build-NN` name; the fuzzer's path; and `fchmod` before replacing a file.
- **Approved, by the owner, for the contract:** rule 8's whole-directory ignore, as merged in
  #92 ("well then, merge it"), after the difference was put to them with an example.
- **Next:** a C-only audit of the program that showed the gap, as the real test of the three.

## 2026-10-27 — Three skills take in what the first audits found wrong in them

- **Asked, by the owner:** to audit two repositories that use these skills, "as an audit of sorts
  for both us and them". Each audit wrote feedback on the skills alone, naming neither
  repository.
- **Taken in:** about 35 items across `coding`, `git-workflows` and `house-style`, one writer per
  skill, each claim checked first; changes to the standard went to the owner as a proposal
  instead. Two claims were partly wrong and were corrected rather than taken as written:
  - Ruff's `PLW1514` finds nothing unless preview is on;
  - `cd ""` succeeds only before Bash 5.3.
- **A rule loosened, and bounded:** `coding`'s contract rule 8 allows a whole-directory ignore,
  but only for a rule that flags calls even when they're safe, such as `S607`, where no outside
  input reaches, with a dated comment; the rules that catch a shell, `eval` or unsafe
  deserialization stay on. Other loosened rules are bounded the same way:
  - deletes graded by risk;
  - leaving out `-e` in two named cases;
  - an untagged release only where a pinned manifest names it.
- **A check added in passing:** this repository's own Vale setting let a quote run on past a
  blank line, and had hidden a heading that broke the style. It's gone; the skill's shipped
  default covers quotes, and its limits are written down.
- **Reviewed:** a cold reader checked the whole branch and found 11 problems and two small ones:
  - four high: the loosened rules were too loose, and two modules contradicted each other;
  - five medium, including a quote pattern that still hid text and a fact that didn't support
    its claim;
  - the rest low.

  Each went back to its writer and was fixed. The reader then re-checked every one: all fixed,
  with two documented limits left in the quote pattern. The fixes introduced three small errors,
  fixed in this change: a dropped condition on git's quoting, `errors="replace"` offered without
  an encoding, and the wrap check misreading Windows line endings, now with a test.
- **Size:** two `house-style` modules end just under the 16,000-character limit, at 15,996 and
  15,925. Splitting one is the next change to that skill.

## 2026-10-26 — Audit reports go to a private repository, not by attachment

Supersedes the last two points of "How a repository that uses these skills is audited", below.

- **Asked, by the owner:** not to carry the report files ("i will not download both files"), and
  that checking which skills loaded is this session's job, not theirs.
- **Decided:** the owner made a private repository, `rmccann-hub/audit-reports`. An audit
  session attaches it and pushes its two files there, under `<repository>/<date>/`, and puts
  nothing in the repository it audits. This session reads them there, grades them, and checks
  each finding against the code. Its README holds the layout and the rules: add, never edit or
  delete, and no secrets.
- **Why a repository of its own:** the audited repositories are public, and a report lists
  unfixed findings, so it can't go on a branch there. This repository is public too, and names no
  repository its skills ran on. The private companion repository is for company skills, and
  these audits aren't company work.
- **Unchanged:** an audit judges the default branch's tip, reviews only, and its skill feedback
  names no repository, so for anyone else it can still come back as an issue here.

## 2026-10-26 — How a repository that uses these skills is audited

- **Asked, by the owner:** "should we make a rule, and an announcement, that an audit only
  happens on main, new release or not?", and that the feedback "must be sent via .md file or
  similar ... created in the llm, not on the repo".
- **Decided:**
  - An audit judges the tip of the repository's default branch, whether or not a release is due.
    Work on another branch waits for the next audit, since it isn't integrated, and a new session
    sees only what's pushed.
  - It runs in the audited repository itself, in a new session, never the one doing its work,
    and reviews only: no change, commit, push, release, issue or pull request.
  - It writes two files and commits neither: its findings, and feedback on the skills alone,
    with the repository's name, code and findings left out. Each goes in the repository's
    ignored working folder, or as a file to download. Findings stay with the owner until they're
    fixed, so none goes in an issue or a pull request, above all a security finding on a public
    repository.
  - The files come back by attachment. Grading against an answer key written before the audit,
    and checking each finding against the code, happen here; the audited session never sees the
    key. For anyone else, only the feedback comes back, if they choose, as an issue drafted by
    each skill's reporting section.
- **Considered:** auditing the branch that holds the next release's work. Rejected for its
  ambiguity, since mid-work that branch can change hourly. And committing reports to the audited
  repository, rejected for publishing unfixed findings.
- **Next:** the kit's generic parts (the prompt, the test bench and the grader) are committed
  once a first audit proves them, with the two files' first lines added to `AGENTS.md`'s *Files
  the owner sends*.

## 2026-10-26 — Every module fits claude.ai's file viewer, and `skillcheck` holds it there

- **Asked, by the owner:** the same "i want it", for the six modules the entry below left over
  16,000 characters.
- **Measured, by the owner:** after `coding`'s split, claude.ai read `powershell-scripts.md`, at
  14,993 characters, whole, and still cut `writing-style.md`, at 19,014, keeping 15,977. The
  limit is 16,000, as the entry below found.
- **Done:** three `git-workflows` modules split by topic, each keeping its name:
  `rebasing-and-recovery` from `branches-and-merging`, `ci-speed` from `ci-workflows`, and
  `action-pinning` from `actions-security`. `commits-and-pull-requests`,
  `releases-and-versions` and `writing-style` were trimmed: shorter wording, fact descriptions
  and quotes, with no rule, mistake, audit row, example or reason cut. `git-workflows`'
  router and the rules that cite these modules now name the new ones.
- **Reviewed:** a cold reader compared each file with its original. No safety advice was lost.
  It found ten smaller faults, all fixed: two openings pointing at the wrong module, house
  style's status words dropped, two release facts narrowed past what cites them, a quote cut past
  its condition, a garbled sentence, a new audit row missing its conditions, two rules citing too
  few modules, and two lost lines in `writing-style`.
- **Held:** `skillcheck`'s `modules` rule fails a module over 16,000 characters, and the
  authoring review aims at 15,000, leaving room for an edit. Claude Code reads files whole, but
  a module must work on both.
- **Considered:** a higher limit for Claude Code alone. Rejected, since claude.ai's plugin sync
  reads `main` and every module ships to both.

## 2026-10-26 — `coding`'s modules split to fit claude.ai's file viewer

- **Found, by the owner's test:** claude.ai's file viewer keeps about 8,000 characters from each
  end of a file over 16,000 characters, and drops the middle, with a notice such as
  `< truncated lines 40-349 >`. The model there read the limit from its own tool's description.
  A 35,500-character module lost its Mistakes, Audit and Why sections; a 19,000-character one
  lost 53 lines. Claude Code reads files whole. No public documentation states claude.ai's limit:
  Anthropic's text editor tool takes it as a setting, `max_characters`.
- **Asked, by the owner:** "i want it", to making the modules fit.
- **Done:** at 16,000, trimming alone couldn't work, since the facts tables alone ran 9,000 to
  14,000 characters. Each language module split into itself and a security module, each at most
  15,000 characters, by one writer per language, each reviewed before it was committed. Old
  names stay, so nothing that refers to them breaks. The router reads a language's security
  module too when the code takes input, runs commands or handles secrets.
- **Found while splitting:** CA2100 and CA2326 are off by default in .NET 10, even at
  `latest-Recommended`, confirmed in the SDK's rule files and by a build. The old `csharp-coding`
  implied they ran. Turning the security analyzers on is now a rule.
- **Reviewed:** a cold reader compared each pair with its original. No safety advice was lost.
  It found one gap, now fixed: the delete guards had left `bash-coding`, so the router and
  `bash-coding` now send a script that deletes or overwrites files to `bash-security`. It also
  found five compression errors, all fixed: two audit rows that lost a condition, two garbled
  sentences, and a dropped warning that `Promise.all` leaves the other work running.
- **Next:** five `git-workflows` modules and `writing-style` are also over 16,000, and a
  `skillcheck` rule will fail any module over that, in a change of their own.

## 2026-10-26 — Release 0.1.22, the `coding` skill

- **Asked, by the owner:** to build `coding` and release it, with one try in place of twelve
  (the entry below).
- **The try passed:** for "Is setting innerHTML from this API response safe, and what CSP should
  the page send?", claude.ai's steps show `coding`'s `SKILL.md` and `html-coding.md` read, and
  `javascript-coding.md` not read. The closest boundary in the skill routed correctly.
- **Seen twice now:** claude.ai read `bash-coding.md` and `html-coding.md`, each about 380
  lines, in two passes, saying the first was truncated. It recovered both times. Claude Code
  reads them whole. Trimming the modules to fit one read on claude.ai is proposed as a change
  of its own, not a condition of this release, since claude.ai already has `main`.
- **Carries:** `coding` (#82), and the documents saying a merge ships to claude.ai (#83). This
  release reaches plugin installs in Claude Code and cloud sessions; claude.ai has had it since
  the merge.

## 2026-10-26 — Merging ships to claude.ai, and the gate moves before the merge

- **Found:** the owner's claude.ai account loaded `coding` in two tries without installing
  anything, though no release carried it: 0.1.21 was cut before it existed. The account syncs
  this repository's plugins with "Sync automatically", and that sync reads `main`, not releases.
  The README, the authoring review, the roadmap and the pull request for `coding` (#82) all said
  a release was the gate. For claude.ai it wasn't.
- **Asked, by the owner:** "do option 2", of two offered: point the catalog at release tags, or
  accept that merging ships and move the checks before the merge.
- **Changed:** the README, the authoring review (steps 5 and 12), the roadmap's rebuild plan and
  `AGENTS.md` now say that a merge ships to claude.ai. Before a skill's merge: CI, a fresh
  review, the trigger tests in Claude Code, and the owner's deletion of any old copy. After it:
  the owner's claude.ai tries, with a miss fixed or the merge reverted at once. claude.ai can't
  show a skill before it's on `main` without a hand upload, which would clash with the synced
  copy. Releases still reach plugin installs in Claude Code and cloud sessions; whether a Claude
  Code install follows `main` the same way is not yet checked.
- **For `coding`, the owner's word:**
  - the six old language skills are deleted. A new session's sync on 2026-10-26 lists none of
    them among the 35 it holds;
  - one try instead of twelve ("can we do it in one?"). Try 1, a Bash review, passed: the steps
    show `coding` and `bash-coding.md` read. Another skill on the account, `code-review`, also
    loaded, and claude.ai read the 380-line module in two passes. The try chosen as the one,
    `innerHTML` and a CSP, gave an answer that follows `html-coding`; its steps, to confirm
    `javascript-coding` wasn't read, are still to come;
  - the boundary with `git-workflows` goes untested, accepted.

## 2026-10-26 — The `coding` skill, wave 1 of the rebuild

- **Asked, by the owner:** "can you build the coding skill", on 2026-10-26, which is wave 1 of
  the rebuild plan the owner approved on 2026-10-15 (decisions 44 to 49).
- **Built:** the `coding` skill, in the `engineering` plugin, with a ten-point contract every
  code change meets and six modules: `python-coding`, `javascript-coding`, `html-coding`,
  `csharp-coding`, `powershell-scripts` and `bash-coding`.
- **From:** the owner's six old language skills of those names, as topic lists only, recorded
  in the intake (`research/runs/2026-10-26-intake-wave-1.md`); research runs R09, R10, R11 and
  R15 as leads; and primary sources for every rule and fact. One module per writer, each
  checked by this session before it was committed.
- **Sources and reuse:** each module's Sources table names its sources and licenses. Nothing
  was adapted: every rule is in the module's own words, and share-alike sources (MDN prose,
  OWASP, the Python Packaging User Guide) are quoted briefly with attribution only. No
  `THIRD-PARTY-NOTICES.md` is needed.
- **Checked:**
  - all 319 facts in the repository were found at their sources;
  - Python, shell and PowerShell examples pass the example checker, with PSScriptAnalyzer on
    the PowerShell;
  - TypeScript passed `tsc --strict` and ran on Node 22;
  - the C# compiled with the .NET 10.0.403 SDK under the module's own settings. That build
    caught one example that failed CA1852, fixed. CI has no C# checker, so it doesn't repeat it.
- **The review:** a second reader, cold, on 2026-10-26, fetched 15 sources and ran examples. It
  found nine problems, all fixed:
  - **high:** Bash arithmetic, `(( ))` and `[[ -gt ]]`, runs a command hidden in input; the
    module recommended it with no warning. Reproduced, then a rule, a mistake and a blocker
    check were added;
  - **medium:** the HTML module contradicted itself on DOMPurify and `innerHTML`, and its
    example policy turned on Trusted Types that its text said to add last; the PowerShell and
    C# modules didn't warn that a batch file gets `cmd.exe` parsing whatever the argument array;
  - **low:** SQL parameters were missing from Python and JavaScript; Ruff's facts quoted a page
    about preview mode; `DllImport`'s `W` lookup needs `CharSet.Unicode`; the contract seemed to
    forbid a reasoned single-line suppression; and log and terminal escaping had no named home.
- **Still to do before release:** the owner's claude.ai tries, from
  `uv run skillcheck --tries` on the six modules, and deleting the six old skills from the
  owner's account and the organization's library, so none loads beside its successor. Other old
  skills, such as `windows-admin`, name the old ones, and would only point at a name that's gone.

## 2026-10-26 — `AGENTS.md` back under its 150-line target

- **Asked, by the owner:** "yes do all", to trimming `AGENTS.md` from 173 lines.
- **Done:** tightened in place to 149 lines. Every rule, invariant and check stays in the file
  agents load; the `src/skillcheck/` list became one line, and nothing moved elsewhere, since a
  rule outside `AGENTS.md` is one a session may never read.

## 2026-10-26 — Signed releases, and a hook that checks them

- **Asked, by the owner:** "yes do all", to signing releases with build attestations and having
  the cloud install hook verify them, since the hook installed "latest" on HTTPS alone and the
  supply-chain draft tells others to verify by who built a file.
- **Release workflow:** a job of its own, `Release attestation`, downloads the built files and
  signs them with `actions/attest`, Sigstore's public-good instance, with `id-token: write` and
  `attestations: write`. It runs no checkout and none of the build's dependencies, so nothing
  they bring can ask for the signing token. The page job checks every file's signature with
  `gh attestation verify --signer-workflow` before it publishes, and attaches the bundle as
  `attestation.sigstore.json`.
- **The hook:** it fetches the bundle from the same release, not GitHub's attestation API,
  because a cloud session's proxy refuses that API for a repository not attached to the
  session, which is every session on another repository. It requires the statement to name the
  archive's SHA-256 and this repository's `release.yml`, and runs `gh attestation verify` where
  `gh` is installed, refusing the release if it fails. It refuses a version older than the one
  installed.
- **What it doesn't do:** with no `gh`, the hook can't check a Sigstore signature with the
  standard library alone, so it checks the digest and the claims only and says so on stderr.
  Someone able to replace the release's files could replace the bundle too, and that check
  wouldn't see it. Where `gh` is installed, it would.
- **What it costs:** one more download each session; a release can no longer be withdrawn by
  deleting it, since the hook refuses the older one, so a bad release is fixed by a newer one;
  and where `gh` can't reach Sigstore's trust root, the hook keeps the skills already installed
  until it can.
- **Considered:** a checksum file beside the files, which proves nothing about who built them
  when it comes from the same place; and GitHub's attestation API, which the proxy refuses.
- **Reaches:** only environments whose setup script carries 0.1.21's `cloud-setup.sh` lines or
  later. An older hook keeps installing without these checks until the lines are replaced.

## 2026-10-26 — Standard v0.48.2: language toolchains current to 2026-10

- **Asked, by the owner:** "yes do all", to seven proposed rows, each checked that day at its
  source from research R09, R10, R11 and R21.
- **Changed, in the standard, as F155 and a change of its own:** *Language toolchains* reads
  "Current at 2026-10". Python names every supported branch and 3.10's end; PowerShell 7.4 and
  7.5 and .NET 8 and 9 end on 2026-11-10; Pester 6.x replaces "5.7.x is the safe pin"; Node 26
  is the default for new work; Rust is 1.99.x.

## 2026-10-26 — Release 0.1.20, the finished fixes apart from the drafts

- **Asked, by the owner:** "yes do all", to a list that recommended moving the finished fixes
  off the draft pull request #73 to a branch of their own, with Dependabot's #74, merging once
  checks pass, and releasing 0.1.20.
- **Why apart:** two of the owner's repositories pin 0.1.18 for their weekly `--outdated`, which
  ends its run on a transfer cut short. The fix sat on #73, which can't merge while its two
  modules, `review-loops` and `supply-chain-security`, are drafts.
- **Carries:**
  - the cut-transfer fixes in `--verify` and `--outdated`;
  - the hidden-character scan widened to `src/`, `tests/`, `docs/`, `.github/` and every root
    file, the install hook's refusal of hidden characters, and escaped outside text;
  - uv 0.13.5 in CI, past GHSA-hq85-5cpj-mr62, and Dependabot's `uv_build` floor;
  - the GitHub date in `actions-security`, ten lessons in `ROADMAP.md`, the wave 1 and R21
    prompts brought up to date, and the five research results filed with what was checked.
- **Left on #73:** the two drafts and their decision entries. Each commit here names the #73
  commit it was picked from.

## 2026-10-21 — Release 0.1.19

- **Asked, by the owner:** "do everything you can up to 6 and release. plan 7 for the next
  release after we have more info", of a list of tasks given that day, and "update your own
  dependencies if possible, we should be practicing what we preach".
- **Carries:**
  - the example checker and the trigger-test runner, two of the rebuild plan's shared tools;
  - the three rules on what the text says (the entry below);
  - `--outdated`'s fixes: requirements locks, tag-pinned actions, a comment taken for a
    version, and each registry asked once a run;
  - the New York-first times and standard v0.48.1, merged on 2026-10-20.
- **The roadmap, corrected:** the weekly currency check is shipped as the Freshness workflow,
  less an end-of-life warning, now a row of its own; the map refresh on Dependabot's updates
  is shipped as CI's `--bom-check`.
- **Item 7, the two company audits' fixes:** planned in the private repository's roadmap,
  which can name them, to follow the owner's answers to the audits' questions.
- **Own dependencies:** nothing is behind. uv 0.13.4 and Claude Code 2.1.305 came out on
  2026-10-20, inside the three-day wait the rule keeps, so they wait for Dependabot's pull
  requests after 2026-10-23. Practicing the rule means waiting, too. ShellCheck comes in at
  its newest, `shellcheck-py` 0.11.0.1.
- **Release 0.1.19:** this pull request's merge, released by the Release workflow once CI
  passes on it.

## 2026-10-21 — Checking what the text says

- **Asked, by the owner:** "are we checking for good info security? for plausible deniability
  when needed it (for testing)? things like this? input and output sanitation, not just of
  type and int, etc, but of what they say? but we should do the rest too." Then, as examples:
  "i know this is a test, let me give fake data, not use real for a test", and "i need to make
  sure the other application cannot accidentialy read this data it is necessary to uphold our
  stanards".
- **Read as:** the habits an agent should have, fake data in tests and one application's data
  out of another's reach, so the checks enforce them. The owner was told so, and asked to say
  if they meant phrases to flag.
- **Done, as `skillcheck` rules that run with every check:**
  - `test-data`, in skills and tests: reserved email domains, RFC 5737 addresses, and
    `CHANGEME` or a placeholder for a secret's value; a real credential's prefix fails
    anywhere;
  - `content-safety`, in what agents read: fetch-and-run commands, and text steering an agent
    against its user. Quoted text passes, as a quotation;
  - `private-name`, everywhere: names this public repository withholds, listed only as
    SHA-256 hashes in `.github/private-names.sha256`. The list was seeded with the private
    repositories, the owner's employer and the repositories the skills ran on, and names none
    of them.
- **Considered for the names:** a list in a CI secret, which no local run or session could
  read; a keyed hash, the same. A plain hash can be confirmed by someone who already guesses a
  name, and reveals nothing to anyone who doesn't, which is the risk that matters here.
- **Left to the modules that teach it:** sanitizing input and output in the code the skills
  teach, by meaning and by context. That's `input-handling`, `secure-coding` and
  `ai-agent-security`, after research R04 and R01. Keeping one application's data from
  another goes there too, and into the standard as a proposed change once that research is in.

## 2026-10-21 — The example checker and the trigger-test runner

- **Asked, by the owner:** the rebuild plan's shared tools, approved on 2026-10-15 and 16, and
  "do everything you can up to 6".
- **Built:** `skillcheck --examples`, which CI runs, and `skillcheck --triggers` with
  `--tries`, which run by hand.
- **Chosen:** ShellCheck pinned through `shellcheck-py` (MIT) in the dev group rather than the
  runner image's, so CI and a local run use one version. PowerShell is parsed by `pwsh` from
  GitHub's Ubuntu image, fed on standard input so nothing runs; no skill holds PowerShell yet.
- **Found by the first live trigger run:** none of the four `gitignore` requests loaded
  `git-workflows` in Claude Code, which answered them from its own knowledge. The descriptions
  get tuned against the runner before the rebuilds.

## 2026-10-20 — Standard v0.48.1: the order of a local time and its stamp

- **Asked, by the owner:** "New York first", for how times are given to them; the entry below
  changed this repository.
- **Changed, in the standard, as F154 and a change of its own:** Phase 0's fifth question also
  asks which comes first, and `display_time` in the Phase 0 block records it. The stamp is
  unchanged: UTC, whatever the answer.

## 2026-10-20 — Times to the owner: New York time first, the UTC stamp beside it

- **Asked, by the owner:** "yes all should match", for how three repositories give times; then
  "New York first", when asked which order.
- **Supersedes, in part,** the entry of 2026-10-19 on UTC as the stamp. The stamp is
  unchanged: every record is UTC, and every local time is derived from it by the tool. Only the
  order shown to the owner changes, to the one the owner's other two projects agreed between
  them on 2026-10-19.
- **Changed here:** `skillcheck --time`'s output, the `times` check, AGENTS.md and the house
  style. The standard's own example changes on its own, as the standard's changes do.

## 2026-10-19 — Every dependency on its newest release, checked weekly

- **Asked, by the owner:** "are all repos using the most up to date of all dependcies, they
  should. And we need a way to make sure they are. Like a weekly repo check".
- **The rule:** each dependency is on its newest stable release once that release has been out
  three days, the platform's default wait, which the standard already holds. Security fixes
  don't wait. Research prompt R21 tests the rule against the evidence; its result may change
  the wait or the exceptions.
- **Done here:** Python 3.15, uv 0.13.1 in CI, Claude Code 2.1.302 and the dev tools' newest
  releases (#66), and uv 0.13.1 in the private repository's CI.
- **The check:** `skillcheck --outdated`, run weekly by the Freshness workflow in an issue of
  its own. It reads what a repository uses through the dependency map's readers, so the two
  never disagree. It covers what Dependabot doesn't: tool versions a workflow names as
  inputs, `.python-version`, and a range in `pyproject.toml` that shuts out a new release.
- **Considered:** Dependabot alone, which can't see those three; Renovate, which can, but is a
  second update bot with its own configuration to keep. The check proposes nothing itself;
  Dependabot still opens the update pull requests.
- **Not covered:** runner images and system packages, since neither has a registry naming its
  newest version.
- **Other repositories:** the owner's other projects get their lists and the command to run,
  through the owner. Nothing in them was changed here.

## 2026-10-19 — A two-repository loop's audit against a reference tool, checked for lessons

- **Asked, by the owner:** "do a full check against both repos … see if you missed anything and
  fix yourself as well".
- **Read:** one repository's audit of its output against an established tool's, and each of
  its numbers against the primary logs, reports and source it cites. Nothing in either
  repository was changed; the findings went to the owner as a report outside this repository.
- **Taken into a shipped module:** `writing-style`, that a time copied from a source keeps the
  zone the source gave it.
- **Waiting for their modules,** as L41 to L44 in `ROADMAP.md`: a reference checked before a
  match with it counts, corroboration that is independent and carries weight, "not found"
  against "couldn't look", and a summary computed from the same state as its verdict.
- **Missed by this repository's earlier review of the same loop,** on 2026-10-19: the
  corroboration and absence findings. Both were in records it read.

## 2026-10-19 — Rounds 34 and 35 of the two-repository loop, read for lessons

- **Asked, by the owner:** "do a review of both repos and see what is learned".
- **Read:** both repositories' history from 2026-10-15, by two read-only reviewers, one per
  repository. Each lesson cites its commits or lap statements, and those quoted here were
  checked against them before they were used. Nothing in either repository was changed.
- **Taken into shipped modules:**
  - `ci-workflows`: a timeout with no known cause is recorded each time and instrumented, not
    hidden by a higher limit; diagnostics that print only on failure; a build chain that goes
    on after a step fails;
  - `releases-and-versions`: a release staged and never published; a candidate proved only in
    the working tree;
  - `commits-and-pull-requests`: a fix to inherited upstream code whose commit doesn't say so.
- **Waiting for their modules,** as L31 to L40 in `ROADMAP.md`: checks that can fail, a ratchet
  after a flaky fix, the seam between two tools, shared validation, four on running the loop,
  parallel helper sessions, and checked status against unchecked prose.
- **Already held here, so not added:** a push in the same command as a failing suite, trimmed
  output, a stale local branch, approval given with the request, and a file agreed word for
  word.

## 2026-10-19 — Standard v0.48.0: UTC is the stamp, and a first audit asks the reader's zone

- **Asked, by the owner:** "on an iniitial audit, you can ask for what to use, but gmt should
  be the "stamp"".
- **Changed, in the standard, as F153 and a change of its own:** Phase 0's questions that can't
  be detected gain a fifth, asked at the Phase 3 wait: the time zone and clock the human reads
  times in. Whatever the answer, every time a run writes is UTC with its zone; the answer adds a
  local time beside each stamp in what the run tells the human, worked out with the time zone
  database. The draft comes from the offsets on the human's own commit dates, and the default
  is UTC alone. `display_time` joins the Phase 0 block's `asked`.
- **Not done:** no parity run. The samples' answer keys rate findings, and a question asked at
  the wait changes no finding.

## 2026-10-19 — UTC is the stamp, local times are derived, and a check holds it

- **Asked, by the owner:** "GMT is the gold standrad, just derive from that. we need timestamps
  to be correct. make sure the check for this, and on an iniitial audit, you can ask for what to
  use, but gmt should be the "stamp"". This sharpens the entry below on times given in UTC and
  New York time.
- **Built:** `skillcheck --time STAMP [ZONE]` gives an ISO 8601 time, which must carry its
  offset, as UTC and as the zone's local time, worked out from the time zone database. Its
  tests cover the hour New York's clocks repeat on 2026-11-01. `now` is the current time.
- **Checked:** the `times` rule fails Markdown here that writes a time of day without UTC, or a
  12-hour local time with no UTC time before it on its line. It leaves code, ISO 8601 times,
  dated research results and decision entries dated before 2026-10-19 alone: the one time it
  finds today is in an entry of 2026-10-05, which stays as written.
- **Written down:** `AGENTS.md`, and the house style's *Records and dates*, which every
  repository using `house-style` follows. The standard asks the question at a first audit, in its
  own change.
- **GMT or UTC:** the stamp is written `UTC`, the name time zone databases and ISO 8601 use; `GMT`
  passes the check too, since for a timestamp the two agree.

## 2026-10-19 — Times given to the owner in UTC and New York time

- **Asked, by the owner:** "can you also provide them in my timezone, EST/NYC and using a 12 hour
  clock with AM/PM? present both. just as a standard until i change this."
- **Decided:** `AGENTS.md` asks every session to give a time to the owner as recorded, in UTC on
  a 24-hour clock, and in New York time on a 12-hour clock with AM or PM and the zone in effect,
  EDT or EST. Commits, records and files keep UTC alone, which the owner called fine for
  official records. The private repository's `AGENTS.md` says the same.

## 2026-10-16 — Every skill says when it's at fault, and drafts the report

- **Asked, by the owner:** "You should include some level of this in yourselve for all skills.
  It shouldn't be much, but if someone has an issue or concern, there would be a sentence or a
  word that gives it away and why. If it's a bug somewhere then yes give a verbose answer." The
  owner wants their brother, and later colleagues, to use the skills on real work and report
  what goes wrong.
- **Decided:** every `SKILL.md` ends with one shared section, `When something here is wrong`.
  When a person says advice is wrong, out of date, failed or doesn't fit, the model answers the
  problem first, then says in one sentence whether the fault looks like the skill's, and why.
  When it is the skill's, it drafts a full report to paste as an issue: skill and module,
  version, the request, the line that misled, what happened, what's right with its source, and
  a suggested fix. Private data, company detail and repository names stay out, and it files
  nothing unless asked.
- **Why one text, held word for word:** the section changes how every skill behaves, so it is
  kept once, in `src/skillcheck/core/reporting.py`. `skillcheck` fails a skill without it, or
  with any other wording, and `--new` writes it. The address comes from the catalog's
  `repository`, so a repository that uses these tools for its own skills reports to itself.
- **Why at the end of `SKILL.md`, not in a module:** it applies whatever module is read, and
  `SKILL.md` is always read when the skill loads. It costs about 900 characters per skill, and
  nothing in the listing, which holds descriptions only.
- **Also done the same day:** Dependabot's four open updates came in together, as #58, with the
  git-workflows example moved to the same `setup-uv` commit. The private repository's one
  update merged on its own.

## 2026-10-16 — `git-workflows` and `house-style` made of modules, and facts named across the repository

- **Asked, by the owner:** "do the rest if you can", on the weekend's work, which included
  converting both skills.
- **Changed, superseding part of "The tools for skills made of modules" below:** a module may
  name any fact the repository defines, not only its own. An ID is still unique across the
  repository, so a fact's name never means two things, and a module that moves keeps every fact
  it names. `skillcheck` reports a name no fact table defines.
- **Why:** the git-workflows facts were each named by several of its topics. Under the old rule
  each module would have needed its own copy of a shared fact, which the unique-ID rule forbids,
  or the topics would have had to stay together.
- **`git-workflows`, eight modules:** `commits-and-pull-requests`, `branches-and-merging`,
  `ci-workflows`, `actions-security`, `git-hooks`, `releases-and-versions`, `leaked-data` and
  `gitignore`. Its nine rules stay in `SKILL.md`, each naming the module that holds it, with the
  commands to check before acting and the audit's status words. Each of the 103 facts and 30
  audit checks went to exactly one module, by script, checked for none lost and none doubled.
  `leaked-data`, `git-hooks` and `gitignore` had no Why or Audit of their own, so they gained
  them, from reasons and checks the old files already stated.
- **`house-style`, two modules:** `writing-style`, with how each rule applies, its reasons and
  the style guides' facts, and `prose-check`, with the Vale check, its reasons and Vale's facts.
  The thirteen rules stay in `SKILL.md`, where the asset tests read rule 3.
- **Kept as they were:** both skills' names, descriptions, assets and asset tests. Each skill's
  trigger set in `tests/fixtures/skills/` stays, because the description still decides whether
  the skill loads. Each module has its own set in `tests/fixtures/modules/`, for which module a
  loaded skill reads.
- **`.vale.ini` skips double-quoted text in every module,** where it skipped it in `facts.md` and
  `sources.md` before, because each module now holds its own facts and sources.
- **Considered for the new trigger sets:** the skill-level sets, which answer a different
  question, and one file per skill, which a move would have to split. One file per module, as
  the module checks already require, moves with its module.

## 2026-10-16 — Skills made of modules work on claude.ai, and are tried there by hand

- **Asked, by the owner:** "This does still need work with claude.ai as well."
- **Read, at Anthropic's Agent Skills overview
  (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview, 2026-10-16):**
  - a skill's name and description are always loaded: "Claude loads this metadata at startup
    and includes it in the system prompt";
  - when triggered, "Claude reads SKILL.md from the filesystem using bash", and other files
    when its instructions point to them, so a module costs nothing until read, on claude.ai as
    in Claude Code;
  - the triggered file's cost is given as "Under 5k tokens";
  - custom skills on claude.ai need "code execution enabled", and there skills "may have full,
    partial, or no network access" by settings;
  - the API takes "up to 20 Skills for each request" (the skills guide, read the same day).
- **Changed:** `skillcheck` holds each `SKILL.md` to 20,000 characters, about 5,000 tokens.
  The authoring guide's step 5 adds the claude.ai rules: no Claude Code tool names, core
  guidance without the network, and the owner's tries listing for each module the skill and
  module a request should reach, and a near miss.
- **Chosen, by the owner:** claude.ai is tested as the six tries were, by the owner asking
  questions in new chats from a list the session gives, not by an API run, which needs a key
  and costs money. In their words: "that is fine, that is what i want for claude.ai."

## 2026-10-16 — The tools for skills made of modules

- **Built, as the roadmap's shared tools planned, with the owner's permission:**
  - `skillcheck` checks a skill made of modules: its router table, each module's file and its
    six sections, each module's trigger tests (requests that should reach it and near misses),
    no Markdown in `references/` outside a module, one home per module name, and each built
    module's shipped `ROADMAP.md` row naming its skill;
  - facts live in each module's Facts section, a module names only its own, and an ID is
    unique across the repository, so a module moves without a collision;
  - `skillcheck --new SKILL` writes a router, `--new-module MODULE SKILL` adds a module, and
    `--move MODULE SKILL` moves one, refusing with nothing changed when it can't;
  - the listing budget is room for 20 skills.
- **Why a router table and not a manifest file:** the table is what Claude reads to pick a
  module, so the one list both routes and registers, and can't disagree with itself.
- **Why `docs/module-moves.md`:** the moves need a record the command can append to and a
  person can read. `docs/decisions.md` is prose, appended by hand; `ROADMAP.md` holds the plan,
  not the history; a release's changelog is cut at release. None fits a row per move.
- **Not done yet:** `git-workflows` and `house-style` keep their older layout until they're
  converted, which the checks allow. The trigger-test runner, the example checker and
  `skill-builder` follow in their own pull requests.

## 2026-10-16 — Fifteen skills made of modules, in place of a hundred skills

- **Asked, by the owner, verbatim:** "I want the functionality and more, I don't. Care how it is
  divided, named, etc. I want it to be efficent and effective. So if that means a complete
  restructure I'm all for it, and now is the time to do a complete refactor on this. So don't
  hold back. But it needs to work, make sense, and be structured so that if we need to do so
  again it's easy and not a mystery with a ton of research. We should be able to spin off a
  skill into multiple if needed, or whatever."
- **Decided:** `ROADMAP.md` now plans 15 skills, each a trigger, made of modules. The 60
  planned skills become modules under their old names, each with one home skill, so the
  research prompts, lessons and intake that name them still apply. Its new section *How skills
  are structured* gives the rules: a module is one self-contained file, a router `SKILL.md`
  picks it, trigger tests decide when a module spins off, merges or moves, and a move is one
  `skillcheck` command with a record.
- **Why:** each installed skill's description is in context all the time, and Claude Code
  gives the listing 1% of the context window, 8,000 characters on a 200,000-token model (the
  2026-10-15 entry measured it). A hundred skills at 240 characters would leave most of them
  as bare names there, and colleagues' claude.ai accounts load the same descriptions. Fifteen
  fit. A module costs nothing until it's read.
- **Supersedes:**
  - the 2026-10-15 entry's room for 100 skills: the listing budget becomes about 20 skills in
    the shared tools;
  - the 2026-10-15 answer 7, replacing old skills in place: old copies are deleted as each
    wave ships, which the owner already chose earlier today;
  - decision 33's pairing map, which shrinks to the pairs between skills;
  - this session's own advice earlier today to keep a skill per language. One `coding` skill
    with a module per language costs one description instead of eleven, and its trigger tests
    decide whether any language spins off.
- **Not changed:** the three shipped skills keep their names. The research waves are the same.
  `AGENTS.md`'s invariant that every skill links `references/why.md`, the authoring guide's
  layout and the listing rule change with the module checks, in the shared tools' pull request.

## 2026-10-16 — The organization's library read, `code-standards` counted, and private skills by token tried

- **Read, from the owner's screenshots of the admin inventory:** the organization's library
  holds 28 of the owner's old skills, each with the audience "Everyone · installed by
  default". Colleagues use them: the owner says about five use claude.ai and one uses Claude
  Code.
- **Found:** `code-standards` is among the 28 but not among the copies synced into sessions.
  It left them on 2026-09-28, when the owner deleted their own copy, and the library kept it.
  The plan counted 33 old skills from the synced copies, so it missed it. `ROADMAP.md` now
  counts 34 and sends its topics to five planned successors, its old copy going last, since
  twelve old skills say they must read it first.
- **Chosen, by the owner, verbatim:** "we should just keep removing them as we replace them. i
  can then tell people to start using the plugins". Deleting an old copy takes it from
  colleagues too; they add this repository's plugins themselves. `ROADMAP.md` records it as
  its colleagues step.
- **Changed, in `docs/authoring-a-skill.md`:** step 12 has the old copy deleted in the
  organization library's inventory as well as in the owner's own settings.
- **Tried, and refused:** a read-only token for the private companion, held as a network secret
  in the cloud environment, so a session without the repository attached could install its
  skills. A fresh session with only this repository attached got 403 on every request: "GitHub
  access to this repository is not enabled for this session. Use add_repo to request access."
  The cloud's own access check comes before the secret, so attaching the repository stays the
  way in, and the owner deletes the secret and the token.

## 2026-10-16 — The private companion repository, set up, and the empty one deleted

- **Done, by the owner:** they deleted the empty organization repository, which item 29 of the
  2026-10-13 answers had said to archive; this supersedes that item. They created the private
  companion repository that item 5 of the 2026-10-15 answers asked for, set its settings by the
  steps given, and attached it to the session.
- **Set up against the standard, v0.47.0:** the run stopped at both waits, and the owner
  approved all ten items. Its record holds the answers. This entry names only what bears on
  this repository:
  - **Its tier is T1:** work-owned, never public, guidance and templates that change no system
    themselves, and used by the owner alone for now. Sharing it with colleagues through the
    organization's library raises it to T2, and the standard runs again first.
  - **It reuses this repository's tools rather than copying them.** Its CI runs `skillcheck`
    from this repository at release 0.1.16's commit, and the house style from that release's
    `HouseStyle.zip`. Each release here can be taken up there by raising one pinned commit.
  - **Its skills reach sessions** by a second personal marketplace on the owner's claude.ai
    account, and by attaching it to a cloud session: the cloud hook here downloads releases
    without credentials, which a private repository refuses.
  - **Its plugin and skill names** start with the company's name, so none clashes with a
    skill here.
- **Found:** on GitHub Free, a private repository's ruleset request is refused with "Upgrade to
  GitHub Pro or make this repository public", so its checks warn rather than block, as the
  standard's platform table says.
- **Said, by the owner:** this repository's skills are meant for colleagues too, in time, as
  the companion's are. It is public already, and rated T3 on the imminent state, so the tier
  stands; what changes is that a colleague's claude.ai account, not only the owner's, may
  install its plugins.
- **Changed:** the exclusion list's reason for `canvas-design` now says it is kept on claude.ai,
  as the previous entry records.

## 2026-10-16 — The dependency map checked on every pull request, `canvas-design` kept, and chat syncs

- **Chosen, by the owner:** CI runs `skillcheck --bom-check` on every pull request. This
  supersedes the 2026-10-05 entry's *Not run on pull requests*. A Dependabot update now fails
  until a session regenerates the map in its branch, which the 2026-10-13 answers already ask
  for before merging one. It would have stopped release 0.1.11's stale map at its pull request.
- **Chosen, by the owner:** `canvas-design` stays on claude.ai, and stays off in Claude Code
  through the exclusion list. This settles the 2026-10-15 entry's undecided item 3.
- **Found:** after release 0.1.16, a new claude.ai chat loaded standard v0.47.0 with nothing
  pulled by hand. With **Sync automatically** on, the plugins follow each release, which
  settles the question the earlier entry left for this release. No **Check for updates** step
  is needed after a release.

## 2026-10-16 — The six claude.ai tries, standard v0.47.0, and release 0.1.16

- **Tried, by the owner,** on claude.ai with the plugins at 0.1.15, each request in a new chat,
  as step 5 of `docs/authoring-a-skill.md` asks. All six pass:

  | Skill | Request | Result |
  |---|---|---|
  | `house-style` | Rewrite a paragraph in the house style | Pass: led with the change, cut the filler, American spelling, and asked about the hedge it dropped and the palette it couldn't name |
  | `house-style` | Which heading case a README uses | Pass: sentence case, citing the Vale rule; every other claim is in the skill |
  | `git-workflows` | A commit message for retry logic | Pass: a 48-character subject and a body saying why. It led with Conventional Commits, which the skill allows beside "area: summary"; the pass line named only the second, and was too narrow |
  | `git-workflows` | Squash or merge commits | Pass: merge commits, the reason and the trade. Its claims hold: all three of the owner's public repositories allow merge commits only |
  | `project-bootstrap-and-audit` | Set up a new Python CLI repository | Pass: asked the Phase 3 questions, drafted none of the three never-drafted answers, and wrote only its report. It didn't ask how long the tool must last, which the standard asks only when choosing a language, and Python was named |
  | `project-bootstrap-and-audit` | What an audit of configuration checks | Pass: the stakes questions and the ten dimensions. It found that the standard names no dangerous workflow trigger |

- **Found, and checked:**
  - python.org's release list, read 2026-10-16, gives Python 3.15.0 on 2026-10-09. The
    standard's toolchain table named 3.14.x.
  - The routing table sends "set up something new" with no repository yet through the run,
    and Phase 0 refused to continue without a git repository. The new-project run broke that
    rule to reach its questions, and recorded doing so.
  - The standard has no match for `pull_request_target`, `workflow_run` or template injection.
    `git-workflows` covers all three, in its security reference and row 13 of its audit.
- **Changed, approved by the owner on 2026-10-16, as standard v0.47.0, a change of its own:**
  F150, the Python row; F151, Phase 0's case for a new project before its repository exists;
  F152, dimension 6's rating of dangerous triggers and template injection, with a dated fact
  from GitHub's security hardening guide. A public repository with either is `BLOCKER`, as
  `git-workflows` rates it; a private one, where only collaborators open pull requests, `GAP`.
- **Not done:** no parity run. F150 changes a fact, F151 a case no sample reaches, since every
  sample has a repository, and F152 a pattern no sample's workflows contain.
- **Done, by the owner:** this repository's merge commits take the pull request's title, set
  under Settings, General, read back as `merge_commit_title: PR_TITLE`. Nothing here reads the
  old subject: the `subjects` check skips merges.
- **Release 0.1.16:** this pull request's merge, so the hook and the plugins carry v0.47.0.

## 2026-10-16 — claude.ai kept a plugin copy from 2026-09-23 until it was removed and added again

- **Found, in the owner's chat:** after the plugins were added from **Discover**, a new chat
  still loaded `project-bootstrap-and-audit` with standard v0.36.0. That is the copy installed
  on 2026-09-23, which the 2026-09-28 entry also found. It stayed through every catalog version
  from 0.1.1 to 0.1.15.
- **Fixed, by the owner:** they removed every `Standards` and `Engineering` under **Customize >
  Plugins > Yours**, and added both again from **Discover**. A new chat then loaded v0.46.0,
  with the skill's metadata and its copy of the standard agreeing, and no older copy beside it.
- **So:** a version change in the catalog doesn't reach a plugin claude.ai already holds unless
  something pulls it. Whether **Sync automatically** is that something is checked at the next
  release by asking a new chat the same question. If it isn't, each release's steps for the
  owner include **Check for updates**.

## 2026-10-16 — The automatic route, checked in the owner's environment

- **Done, by the owner:** `protect-main` now requires `prose` beside `checks`, `catalog` and
  `secret-scan`, all from GitHub Actions, read back from the ruleset at 12:34 that day. They
  deleted the old uploaded copies (step 2A of their steps), added this repository as a
  marketplace in their own **Customize > Plugins**, and added the setup lines to their cloud
  environment.
- **Found:** **Organization settings > Plugins & skills > Sync from GitHub** lists only private
  and internal repositories, and says to fork a public one into a private one first. That is
  the organization-wide route, and the attempt there failed; the owner's own **Customize >
  Plugins** took the same repository with no error.
- **Checked:** a fresh cloud session in that environment, with no repository, listed
  `git-workflows`, `house-style` and `project-bootstrap-and-audit`, with no prefix and no second
  copy. Its ledger said release 0.1.15, the hook and its `SessionStart` entry were in place,
  `syncClaudeAiPlugins` was false, and the standard said 0.46.0. That settles the 2026-10-16
  entry's untested half for cloud sessions. Whether claude.ai's automatic sync takes the next
  release is still to be seen, at the next release.

## 2026-10-16 — `human-factors`: where it applies, and research run R23

- **Said, by the owner,** answering the previous entry's three questions:
  - **Example:** a familiar, slower tool kept over a faster one.
  - **Where:** everywhere.
  - **Which agents:** only some, perhaps only a few. Most agents should be unbiased when they
    gather information, unless what they gather isn't objective fact.
- **Changed:**
  - `ROADMAP.md`: `human-factors` is loaded only by the few agents that design or change what
    people do, and never bends a factual finding. Its description will say so when it's built,
    so it doesn't load for research or fact-finding.
  - `research/prompts/R23-human-factors.md`, research run R23, priority 2, starts from the
    owner's example, asks the literature for the rest rather than a list of guesses, and tests
    the limit: language models' measured sycophancy, biases carried into gathered information,
    and where a person's preferences rightly count. Fatigue and shift design stay in R19.

## 2026-10-16 — `human-factors`: the skill `human-factor-audit` was meant to be

- **Said, by the owner:** `human-factor-audit` was meant to be much more than an audit of
  schedules and optimizers. It was to hold human notions, habits and mindsets that are common
  to people, that may look odd or wasteful to someone else, and that serve a purpose.
- **Changed, in `ROADMAP.md`:** the plan had `human-factor-audit` become
  `optimization-and-scheduling`, which kept only the schedules. A new planned skill,
  `human-factors`, takes the wider scope: what each such habit is for, how to spot one before a
  design, an automation or an optimization removes it, and how to design with it.
  `optimization-and-scheduling` keeps the human factors in plans and pairs with it. The name
  differs from the old one because the old one names only an audit, as step 12 of
  `docs/authoring-a-skill.md` allows.
- **Next:** research run R23, written once the owner has given the examples they had in mind,
  so the prompt asks about those first. R19's question 7 covers fatigue and shift design only.
- **Supersedes:** the previous entry's successor for `human-factor-audit`, which is
  `human-factors`. Keeping the old copy until then stays the recommendation, with more reason.

## 2026-10-16 — In a member's own settings, an uploaded skill is deleted, not turned off

- **Found, by the owner:** their claude.ai account belongs to an organization, on which they
  are also an Owner. In their own settings, **Customize > Skills**, it offers only removal for
  an uploaded skill, with no switch to turn it off. The Help Center's skills article, read on 2026-10-16,
  describes a switch beside each skill and deletion from the "..." menu, so the account and the
  article differ, and what the account shows is what stands.
- **Found, in the plugins page, read on 2026-10-16:** a plugin is turned off with its
  **Disable plugin** toggle and removed with **Remove** from its menu. A marketplace is added
  under **Customize > Plugins**, **Add > Add marketplace**, with **Check for updates** and, for
  one added from github.com, **Sync automatically**. A marketplace's plugins are then added from
  **Discover** with **Add**.
- **Found, in the plugins admin page, read on 2026-10-16:** an Owner manages the
  organization's plugins and skills under **Organization settings > Plugins & skills**, whose
  **Policy** tab holds **User-created skills**. With it off, members can't upload skills or add
  their own marketplace. Syncing a marketplace for the whole organization needs a private or
  internal repository, as the 2026-09-23 entry found, so this public one stays a member's own
  marketplace. Nothing here is set at the organization's level: that would reach every member.
- **Changed:** every step that turned an old claude.ai skill off now deletes it.
  `docs/authoring-a-skill.md` step 12 has the session say, for each skill that depends on an old
  copy, whether it would break or only names it, and the owner chooses which to delete. The
  previous entry's "turns off" for dependents is superseded by this.
- **For the owner's current step:** `human-factor-audit` only names `skill-orchestrator` and
  `markdown-standards` as companions, and one of its triggers can no longer fire. Deleting it
  would lose the source its rebuild, `optimization-and-scheduling`, is written from, so keeping
  it until then is the recommendation; the choice is the owner's.

## 2026-10-16 — Skills reach cloud sessions from the release, and release 0.1.15

- **Asked:** after release 0.1.14, the owner asked that getting the skills into sessions be
  made automatic. Uploading by hand is no trouble to them, so this was wanted only if it can
  be done, and with one condition: the owner removes the old skills, and anything that depends
  on them, first.
- **Found, by tests on 2026-10-16, with Claude Code 2.1.301 in this cloud environment:**
  - A skill that a `SessionStart` hook writes into `~/.claude/skills` loads in that same
    session. A headless session started in a scratch folder listed it and read it.
  - The same, with the hook in user settings, as `cloud-setup.sh` writes it: a fresh headless
    session ran it, restored a skill deleted to prove the hook ran, and listed all three skills
    by their plain names.
  - The claude.ai uploads of `git-workflows` and `project-bootstrap-and-audit` then loaded as
    well, as `anthropic-skills:git-workflows` and `anthropic-skills:project-bootstrap-and-audit`.
    Two copies of a skill is what the owner's condition prevents.
  - `skillOverrides` keys match the listed name: `"git-workflows": "off"` hid the installed
    copy, and the synced one came back under its prefix. That lasts only while the uploads do.
  - The tests restored this container's settings and removed what they installed.
- **Found, in the docs, read on 2026-10-16:**
  - A cloud session still doesn't install the plugins a repository turns on under
    `enabledPlugins`. The plugin-loading page names Cowork and terminal sessions for plugins
    synced from claude.ai, not cloud sessions.
  - A setup script runs before Claude Code starts, and its result is cached for about seven
    days, so an install there alone would lag the releases. The hook runs at every session start.
  - claude.ai updates a plugin from a personal marketplace when Sync automatically is on. Its
    docs don't say what counts as a change; each release here changes the version.
  - No public interface uploads a skill to a claude.ai account.
- **Chosen:** this supersedes how skills reach cloud sessions in item 35 of the 2026-10-13
  entry *The owner's answers to questions 19 to 35*, and the 2026-09-23 entry *The plugin reaches the account, not cloud sessions*:
  - **Cloud sessions:** each release carries `skills.zip` and `cloud-setup.sh`. The owner adds
    the setup lines to the environment once. The hook downloads the latest release's
    `skills.zip`, checks its manifest and every path in it, installs the skills into
    `~/.claude/skills`, and keeps a ledger, so it replaces and removes only what it installed.
    A failed download keeps what's there and never stops a session. It names any claude.ai copy
    still loading beside a skill, for the session to report. The setup lines also set
    `syncClaudeAiPlugins` to false, so a plugin copy can't load beside the hook's copy.
  - **claude.ai chat:** the two plugins from this repository's marketplace, with Sync
    automatically on, instead of uploaded ZIP files.
  - **The ZIP files stay on each release** as the fallback, uploaded by hand.

  *Considered:* installing the plugins from the setup script, cached for up to a week, and so
  up to a week behind a release; and a hook in each consuming repository, which would need a
  change in each.
  *Risk:* the hook runs nothing it downloads. It installs skills, whose scripts run only when a
  session runs them, as with any install, from a tag that the tag ruleset stops anyone
  moving. A bad release reaches every
  new session at once, which the withdrawal runbook in the README now covers.
- **Chosen:** removing old copies comes first, as the owner asked, and stays the order:
  `docs/authoring-a-skill.md` step 12 has the session name the old copy and what depends on
  it before a rebuild's release, which waits for the owner's word.
- **Changed:**
  - `house-style` is off in this repository's `skillOverrides`. The new `own-copies` rule
    fails these settings if any skill under `skills/` isn't off. It found `house-style` missing
    on its first run.
  - `bom.py`'s row for claude.ai says the account takes the plugins.
- **Release 0.1.15:** this pull request's merge, so that `cloud-setup.sh` and `skills.zip`
  exist on a release for the setup lines to fetch.

## Earlier entries, on the `archive` branch

The owner's "do all" of 2026-11-16 moved every entry dated before 2026-10-16, and the entries
since that only record a release, to the `archive` branch, verbatim. `docs/archive.md` indexes
them, and `git show origin/archive:<path>` reads one. Each line below points at an entry; the
entry holds the words. Unless a line names another file, the entry is in
`archive:2026-11-16/decisions-2026-09-23-to-2026-10-15.md`, under its date and title.

### Standing decisions from before 2026-10-16

- **2026-09-23, *Inception: set up against the standard*:** tier T3; the flat `skills/<name>/`
  layout, grouped only by the catalog; tooling in Python with uv; Apache-2.0; one Semantic
  Versioning version for the repository, bumped only on release, with a skill's name as public
  interface (A13); Actions pinned to full commit SHAs (A16); the plan in `ROADMAP.md` alone
  (A28); the standard's Test G in CI (A27).
- **2026-09-23, *Inception*, the organization's written permission** to publish the generic
  skills and tooling here, kept privately. `AGENTS.md`'s public-repository convention rests on
  it.
- **2026-09-23, *Inception*, declined:** an OpenSSF Scorecard workflow, until a second person
  commits (A17); a local pre-commit hook, until a secret or a lint failure reaches a pushed
  branch (A18). Mutation testing (A19) was taken up for two modules on 2026-11-03.
- **2026-09-23, *Inception*, never re-proposed:** rewriting history to change the initial
  commit's author email. Its other such item, on Anthropic's document skills, is superseded by
  the entry of 2026-11-16 on adapting them from a pinned commit.
- **2026-09-23, *The standard is rebuilt into the skill*:** the standard becomes the skill's
  parts in pieces, parity runs first, and its file goes in the last piece, release 0.2.0; the
  rebuilt skill is Apache-2.0 from piece 6; parity runs are fresh subagents in the working
  session; `claude plugin eval` in CI waits until an Anthropic API key is a repository secret.
  `ROADMAP.md`'s *Rebuilding `project-bootstrap-and-audit`* cites it.
- **2026-09-23, *Hidden-character checks beyond skills*:** agent files and research get the
  skills' scan (A30), now `AGENTS.md`'s hidden-character invariant.
- **2026-09-23, *Before the first merge: the 0.1.0 release, and a cost of SHA pins*:** a version
  that reaches `main` is published (A29); SHA pins stay, though Dependabot raises no alert for
  a SHA-pinned action, until GitHub raises them or a pinned action's vulnerability arrives
  before its update. The withdrawal runbook it settled is now
  [withdrawing-a-skill.md](withdrawing-a-skill.md).
- **2026-09-23, *Release 0.1.1: the marketplace takes the repository's name*:** the marketplace
  is `claude-code-skills`, until Claude Code rejects the name.
- **2026-09-24, *Fewest dependencies, newest versions: researched before it's a rule*:** the
  rule waits on R21's checked result, and holding this repository to it waits on the rule.
  `ROADMAP.md` tracks both.
- **2026-09-30, *The repository keeps its facts current, and checks its own shape*:** what the
  commit decides is checked on every pull request, and what depends on the date or the web on
  a schedule. `AGENTS.md`'s fact-row invariant and the Freshness workflow come from it.
- **2026-10-05, *The owner's answers to questions 1 to 17*:** release immutability on (1); a
  session merges its own pull request once every check passes, for work the owner asked for,
  and Dependabot's once tested together on `main` (4), which the steward and `AGENTS.md` cite;
  "area: summary" commit subjects (5); merge commits as the only method (16); private
  repositories without rulesets on GitHub Free, an accepted risk (15).
- **2026-10-05, *The repositories the skills run on go unnamed*:** `AGENTS.md`'s convention that
  a repository a skill ran on goes unnamed, even by a findable quote.
- **2026-10-05, *A dependency map, kept in CycloneDX*:** `bom.json` and `docs/dependencies.md`,
  built by `skillcheck` and never edited by hand. Its *Not run on pull requests* is superseded
  by the entry of 2026-10-16 on the dependency map.
- **2026-10-05, *Release 0.1.2 is tagged, and releases get a workflow*,** and *Releases publish
  their files, and the release job's defects are fixed*: the Release workflow makes each tag
  from a version and a full SHA on `main`, and publishes the release's files.
- **2026-10-05, *Repository settings in the kickstart file, two rulesets, and release 0.1.4*:**
  the kickstart file carries the settings checklist, and a session changes no setting itself.
- **2026-10-05, *The account's settings in the kickstart file, and release 0.1.5*:** a personal
  commit address is named in a report only, and rewriting published history to remove one is
  never proposed.
- **2026-10-05, *`house-style`: one style for prose, checked by Vale, and release 0.1.6*:** one
  style, American spelling and a Vale check (answers 11 to 13).
- **2026-10-13, *The owner's answers to questions 19 to 35, and F115 to F137*:** a session
  regenerates the dependency map in each Dependabot pull request before merging it (27); no
  work repository without the employer's agreement (28); the pairing map (33), which
  `ROADMAP.md` cites, shrunk by the entry of 2026-10-16 on fifteen skills made of modules;
  company templates and defaults stay out of this public repository (34). Item 29's archiving
  and item 35's route are superseded by entries of 2026-10-16.
- **2026-10-13, *The owner's answers to questions 36 to 43*:** the front door's choices, which
  `ROADMAP.md` summarizes (36 to 41); the fork's 18 upstream reports wait for the owner's word
  (43).
- **2026-10-13, *CI runs once per pull request*:** `push` runs on `main` only, and pull requests
  run on every push.
- **2026-10-15, *The owner's answers to questions 44 to 49, and what a round of review
  taught*:** the porting plan for the owner's claude.ai skills (44 to 49), which `ROADMAP.md`
  and the entries of 2026-10-21 and 2026-10-26 cite, with decision 46 on `my-theme`'s palette,
  which `visual-theme` and the 2026-11-16 entry on `visual-design` cite; `CLAUDE.md` names the
  retired synced skills (12).
- **2026-10-15, *Room for 100 skills, on both surfaces, and an exclusion list for Claude
  Code*:** descriptions of at most 250 characters (1); the exclusion list, applied by the
  bootstrap skill (2); `docx`, `xlsx`, `pptx` and `pdf` stay on, and `skill-creator` is on here
  only (3); company material goes to a private companion repository, and this one stays public
  (5); claude.ai tries for each rebuilt skill (6); four of the owner's skills retire (7).
  `docs/authoring-a-skill.md` cites its "extra effort". Its room for 100 skills and its
  replacing in place are superseded by the entry of 2026-10-16 on fifteen skills.
- **2026-10-15, *Standard v0.45.0: the skill exclusion list*:** the list in
  `skills/project-bootstrap-and-audit/assets/skill-overrides.json`, and the `exclusions` rule
  that holds this repository to it, which `CLAUDE.md` cites.
- **2026-10-15, *Release 0.1.12, after 0.1.11's files were refused*:** the `v0.1.11` tag stays
  with no release.

### Pointers in later entries

These entries name an entry now archived, or a README section now moved. They stay as written.

- **2026-11-16, *Documentation audit*:** "the last three release entries" are 0.1.28 to 0.1.30,
  in `archive:2026-11-16/decisions-releases.md`.
- **2026-11-16, *Anthropic's document skills may be adapted, from a pinned commit*:** the rule it
  supersedes is the *Inception* entry's last *Do not re-propose*.
- **2026-10-26, *The `coding` skill, wave 1 of the rebuild*,** and **2026-10-21, *The example
  checker and the trigger-test runner*:** the plan approved on 2026-10-15 is the answers to
  questions 44 to 49.
- **2026-10-19, *UTC is the stamp, local times are derived, and a check holds it*:** the entry
  of 2026-10-05 it names is archived.
- **2026-10-16, *Fifteen skills made of modules, in place of a hundred skills*:** "the
  2026-10-15 entry" and "answer 7" are *Room for 100 skills*; "decision 33" is in the answers
  to questions 19 to 35.
- **2026-10-16, *The private companion repository, set up, and the empty one deleted*:** item
  29 is in the answers to questions 19 to 35, and item 5 in *Room for 100 skills*.
- **2026-10-16, *The dependency map checked on every pull request*:** "the 2026-10-05 entry" is
  *A dependency map, kept in CycloneDX*; "the 2026-10-13 answers" are questions 19 to 35; "the
  2026-10-15 entry's undecided item 3" is in *Room for 100 skills*.
- **2026-10-16, *claude.ai kept a plugin copy from 2026-09-23*:** "the 2026-09-28 entry" is
  *R22's result is taken in: the route is an uploaded skill*.
- **2026-10-16, *In a member's own settings, an uploaded skill is deleted*:** "the 2026-09-23
  entry" is *The plugin reaches the account, not cloud sessions*.
- **2026-10-16, *Skills reach cloud sessions from the release, and release 0.1.15*:** item 35
  and *The plugin reaches the account, not cloud sessions* are archived, and "the withdrawal
  runbook in the README" is now [withdrawing-a-skill.md](withdrawing-a-skill.md).

### Release-only entries

Each repeated `CHANGELOG.md`, which holds each release's contents, and the change entry it
carried, which stays above under the same date. Release entries before 2026-10-16 are in the
archived file with the rest of that period, and releases 0.1.19, 0.1.20 and 0.1.22 keep their
entries here, since each records more than its contents.

- **0.1.30**, 2026-11-16: `archive:2026-11-16/decisions-releases.md`.
- **0.1.29**, 2026-11-11: `archive:2026-11-16/decisions-releases.md`.
- **0.1.28**, 2026-11-11: `archive:2026-11-16/decisions-releases.md`.
- **0.1.27**, 2026-11-11: `archive:2026-11-16/decisions-releases.md`.
- **0.1.26**, 2026-11-11: `archive:2026-11-16/decisions-releases.md`.
- **0.1.25**, 2026-11-03: `archive:2026-11-16/decisions-releases.md`. Its open item, the
  owner's claude.ai tries of `ci-workflows` and `ci-speed`, has no later record.
- **0.1.24**, 2026-10-27: `archive:2026-11-16/decisions-releases.md`.
- **0.1.23**, 2026-10-26: `archive:2026-11-16/decisions-releases.md`.
- **0.1.21**, 2026-10-26: `archive:2026-11-16/decisions-releases.md`.
- **0.1.18**, 2026-10-20: `archive:2026-11-16/decisions-releases.md`.
- **0.1.17**, 2026-10-17: `archive:2026-11-16/decisions-releases.md`.
