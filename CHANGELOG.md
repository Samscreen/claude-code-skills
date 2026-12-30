# Changelog

Notable changes to this repository. The format follows
[Keep a Changelog](https://keepachangelog.com/en/2.0.0/), and versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.104] - 2026-12-30

### Added

- 508 lean, Six Sigma, time study, uptime and maintenance terms in the glossary `manufacturing-terms` looks up, which now has fourteen domains and
  3,761 entries, and two modules in `process-improvement` that set names people mix up side by side: `time-and-uptime-terms` (takt and cycle time,
  OEE, OOE and TEEP, the kinds of availability, MTBF and MTTR) and `lean-and-quality-acronyms` (PDCA, DMAIC and 8D, Cp to Ppk, DPMO and PPM).
- A skill, `hands-on-trades`, for the person doing the work and the lead showing them, from a first day. Nine modules: `safe-work-by-task`,
  `rigging-and-moving-loads`, `forklifts-ladders-and-machine-moves`, `measuring-and-layout-by-hand`, `reading-shop-prints`,
  `torch-saw-shear-and-grinder`, `welding-by-hand`, `fitting-and-assembly` and `machining-at-the-machine`. Each gives the steps in the order the
  hands do them, what can hurt you before the step where it does, and what good and bad look like. None replaces training.
- `precision-measurement-and-flaw-detection`, in `manufacturing`: heat and error budgets, hole patterns, coordinate measuring machines,
  strain gauges, and finding cracks by dye, magnetic particle, ultrasonic, X-ray and eddy current.
- `product-design-and-process-choice`, in `mechanical-and-electrical-engineering`: a customer's words into requirements, picking a
  concept, design reviews, and cast, forged, molded, machined or printed by quantity, with what each process can and can't work in.
- `trusses-frames-and-structures`, `stress-and-deflection` and `platforms-racks-and-lifting-frames`, in
  `mechanical-and-electrical-engineering`: what carries the load, what stops it falling sideways, beams that roll over, the stress inside
  a part, and the built things a rule governs, such as storage platforms, racks, rails, anchors and lifting beams. Each says when a
  licensed engineer must sign.

### Changed

- `manufacturing` and `hands-on-trades` say which of them answers what: planning and choosing in the first, doing it by hand in the second.
- 45 older entries in the glossary, on quality, scheduling and machine use, say how the term differs from the one it's mistaken for.

### Fixed

- `fasteners-and-finishes`: it no longer says a near-white blast is cleaner than Sa 2½. Sa 2½ gives no figure for stain, and no open source
  supported the one we gave.
- `house-style`'s Vale rules leave just-in-time, just-in-case and one product's name alone; the bare words are still caught.
- The glossary: 18 entries cite open pages in place of two sites that can't be read by machine, and two say no open source was found.
- `fatigue-and-fracture`: the NASA inspection standard is edition C, which replaced B in 2023, and its smallest crack is what fluorescent
  particles find on flat test pieces, so a rough weld hides bigger ones.
- `tracing-a-machine-fault`: four of its facts have open sources now, in place of a meter maker's site whose terms bar automated reading. Two
  more are gone, and their rules rest on arithmetic and stated judgment.
- `everyday-process-settings` and `welding-procedures`: three facts moved to federal sources from sites that bar AI readers. The 48-hour wait
  before inspecting A514 welds now rests on NASA's 2026 welding rules.

## [0.1.103] - 2026-12-30

### Added

- `process-improvement`, a new skill with six modules: `improvement-programs`, `value-stream-mapping`, `workplace-and-flow-tools`,
  `six-sigma-and-variation`, `time-study` and `uptime-and-downtime`. It says what lean, 5S, Six Sigma, TPM and the rest are for, what
  the evidence for each is, how to run the tools, and what a written procedure for each needs.
- `math-and-science-basics`, a new skill with five modules: `algebra-geometry-and-trigonometry`, `calculus-and-linear-algebra`,
  `physics-motion-and-energy`, `physics-electricity-light-and-atoms` and `general-chemistry`, from high school to second-year college.
- Six modules for using engineering, each built on a table of what to measure first: `circuits-logic-and-power`,
  `mechanisms-gears-and-robots`, `fluid-mechanics`, `power-cycles-exchangers-and-hvac` and
  `transforms-and-partial-differential-equations` in `mechanical-and-electrical-engineering`, and `first-statistics-course` in `data`.
- **Every module says what goes with it.** Each skill has a page, `assets/related.md`, naming for each module what to read first, what's
  usually needed with it, what's nearby and what builds on it. More than 1,200 links, each weighted and most with a reason, are kept in one
  list, `docs/module-links.jsonl`. `skillcheck --links` writes the pages, and a check fails a dead link, a module nothing links and a
  circle of things to read first.
- `equations-and-theory`: 362 more equations and laws, from algebra, physics and chemistry to pumps, circuits, gears and the figures
  behind lean and Six Sigma. There are 1,261.

### Changed

- `work-methods-and-layout`: stopwatch studies, OEE and changeovers moved to `process-improvement`, which it now points to.
- `coding`: two sentences shorter in its contract, with nothing lost.

### Fixed

- `thermodynamics-and-fluids`: since January 1, 2026, the owner of a machine holding 15 pounds or more of an HFC refrigerant must work out its
  leak rate at each top-up, and repair it past a limit. The rule named only who may open the circuit.
- Eight places that said to lock out a machine and stop there now say that a drive stays charged afterward: wait the time on its label,
  then test its DC bus before touching it. They're the engineering router, `circuits-and-motors`, `plc-and-machine-networks`,
  `controls-and-signals`, `machine-data`, `machine-upkeep`, `digital-and-embedded-systems` and `computer-hardware`.
- `statics-and-strength`: a beam whose squeezed flange isn't held sideways can roll over far below its yield load. The module checked
  yield and column buckling and never said so.
- `quoting-and-selling`: a machine on wheels or tracks that weighs 10,000 lb or more needs at least four tie-downs.
- `machine-design`: the stretch at which a drive chain is changed falls as the largest sprocket's tooth count rises, from 1.5% to 0.8%.
  The rule gave 1.5% to 2% for all.
- `shop-quality`: a control chart can work on short runs when it follows the machine, not the part number. The rule said to leave charts out.

## [0.1.102] - 2026-12-30

### Added

- `crushing-and-screening`, a new skill with five modules: `rock-and-particles`, `crushing`, `screening-and-sizing`,
  `bulk-solids-handling` and `plant-flow-and-balance`. It covers what a mineral-processing graduate knows of rock tests, crushers,
  screen sizing, conveyors, bins, dust and balancing a plant.
- `mechanical-and-electrical-engineering`: seven modules. `chemistry-and-corrosion`, `polymers-and-rubber`, `friction-and-wear`,
  `finite-elements`, `electromagnetism-and-power` and `reliability-and-risk` fill basics the earlier modules assumed.
  `equations-and-theory` looks up an equation, theorem, model or rule of thumb behind any module, and says what it rests on, when it
  holds, when it fails, who says so, and a worked example. Nearly 900 are filed, from Newton's and Ohm's laws up, found by plain
  name.
- `research-and-decisions`: `engineering-economics`, for payback, present value, rates of return and what a job really costs.
- `manufacturing`: `work-methods-and-layout`, for standard times, changeovers, line balance, takt and layout.

### Fixed

- **Safety.** `machine-safety`: lockout now names what gravity can move, such as a raised part, a loaded inclined conveyor or a hung
  weight, and says a lock on the switch doesn't hold one. `machine-design`: nobody works under a load held only by a screw or a
  brake. `fasteners-and-finishes`: pickling can use hydrofluoric acid, which needs its own first aid. `controls-and-signals`: a
  ground rod doesn't trip a breaker.
- **Sound.** `acoustics`: the ear's equal-loudness figure at low frequency is 89 dB, not 79. `room-acoustics`: the reach of direct
  sound, and what a gated measurement can't remove. `noise-control`: two figures now say what they hold for.
- **Electrical.** `circuits-and-motors`: a neutral reaches 1.73 times the phase current by total current, and 3 times only counting
  the third harmonic. `electronics`: the length at which a trace becomes a transmission line.
- **Mechanical.** `statics-and-strength`: buckling of a plate with one free edge. `dynamics-and-vibration`: a worked frequency.
  `thermodynamics-and-fluids`: the energy in compressed air, by pressure. `reading-fluid-schematics`: equal pressure at both ends of a
  cylinder has three causes. `systems-and-energy`, `property-data` and `heat-transfer`: limits stated on four figures.
- **Materials.** `engineering-materials`: 304 stainless can crack near room temperature, polyethylene grows about 17 times as much as
  steel, and granite holds quartz. `spring-wire`: 316 can crack in salt too. `screen-media`: a cloth's weight by crimp.
- **Numbers.** `overrides-and-slack`: a third to half of jobs miss an average lead time. `dispatching-rules`: the test of six-job
  sets counted total tardiness, where an early job counts as zero, not total lateness. `computer-hardware`: how many seeks a disk
  makes a second. `machine-upkeep`: 77% to 92% is a share of kinds of item that show no wear-out age, not of failures.
- `manufacturing`: `screen-media` no longer says every side-tension screen is ordered over the outside of its hooks and every
  end-tension one over the inside. Makers differ, so the size says which, and the maker is asked.

## [0.1.101] - 2026-12-29

### Added

- `audio-and-acoustics`, a new skill with nine modules. Six are at about fifth-year level: `acoustics`, `room-acoustics`,
  `noise-control`, `digital-audio`, `recording-and-mixing` and `loudspeakers-and-microphones`. Three are at a working level:
  `live-sound`, `hearing-and-perception` and `sound-for-video-and-podcasts`. They start from the math, vibration, controls and
  electronics modules already here, and don't repeat them.

### Changed

- `manufacturing`: `machine-safety` now says what a hearing program's noise sum counts, and that no sum excuses more than 115 dBA
  or a 140 dB bang.
- `controls-and-signals`, `numerical-methods`, `multimodal-pipelines` and `music-and-recordings` point to the new modules where a
  question crosses over. Balanced audio is an exception to the rule on shields earthed at one end.

## [0.1.100] - 2026-12-29

### Added

- `agent-engineering`: `saved-assistants`, on an assistant set up once in a chat app and used many times: a Gemini Gem or skill, a
  ChatGPT project or custom GPT, a Claude project or a Copilot agent. It has instructions to start from and five questions to test
  it with, and says which kinds are being withdrawn and what replaces them.

## [0.1.99] - 2026-12-29

### Added

- `computer-science`, a new skill with eight modules at about graduate level: `algorithms-and-data-structures`,
  `discrete-mathematics`, `languages-and-parsers`, `proving-programs-correct`, `operating-systems`, `distributed-systems`,
  `computer-hardware` and `digital-and-embedded-systems`.
- `mechanical-and-electrical-engineering`: seven modules more. `machine-design`, `fatigue-and-fracture` and
  `engineering-materials` cover a machine's parts and why they break; `electronics` covers circuit boards and parts;
  `systems-and-energy` covers whole-system energy sums, and `property-data` where to get a property and how to check it;
  `numerical-methods` covers the sums a computer gets wrong without saying so. Its router now says what to know before each.
- `data`: `probability-and-statistics`, for questions with more than a handful of readings, or with cause and effect in them.
- `research-and-decisions`: `designing-experiments`, on planning a test that can answer its question, the people in it included.
- `house-style`: `technical-reports`, on writing a test procedure, a lab record and an engineering report.
- `mechanical-and-electrical-engineering` tells an AI to read an organization's own skill too, where it has one with company data
  or reference books.

### Changed

- `skillcheck` holds the skill listing to 23 skills, not 22, for `computer-science`.
- `statics-and-strength` says to plan on half the weld life its sum gives, as the new fatigue module does. `shop-quality` asks for
  three people in a gauge study when many use the gauge, and `applied-mathematics` for ten restarts, not three.

### Fixed

- The README gave 20 skills when 0.1.98 shipped 22. A test now compares its count with the skills in the repository.
- `engineering-calculations` said to vary every input by 1%. It now says to vary each by its own uncertainty.
- `work-instructions`: the worked example put an action, putting on gloves, inside a warning. It's now a step.

## [0.1.98] - 2026-12-29

### Added

- `mechanical-and-electrical-engineering`, a new skill for a machine's drawings and faults, first with four modules:
  `reading-electrical-prints`, `reading-fluid-schematics`, `plc-and-machine-networks` and `tracing-a-machine-fault`. They cover
  US and IEC styles, say what stays live after a stop, and give an AI tool a way to read a print without inventing wires.
- `mechanical-and-electrical-engineering`: nine modules on the engineering itself, at about fifth-year level:
  `applied-mathematics`, `differential-equations`, `engineering-calculations`, `statics-and-strength`, `dynamics-and-vibration`,
  `circuits-and-motors`, `heat-transfer`, `thermodynamics-and-fluids` and `controls-and-signals`. Each says which method fits,
  where it stops and how to catch a wrong answer, with worked numbers solved two ways and a program that runs.
- `humanities`, a new skill in the `personal` plugin, with eight modules: `ethics-and-responsibility`, `making-a-case`,
  `history-of-technology-and-failure`, `sociology`, `german`, `technical-german`, `music-and-recordings` and `triathlon`.
  Each gives what holds up, what's repeated and wrong, and a method with a worked example.

### Changed

- `agent-engineering`: `agent-harness` says to give each helper a folder of its own and a second copy of its work after every
  commit, after one helper's cleanup deleted several others' unpushed fixes.
- `skillcheck` holds the skill listing to 22 skills, not 20, since a new subject needs a skill of its own.

## [0.1.97] - 2026-12-28

### Added

- The README now says how to use the skills with any AI, Claude or not: two commands for coding tools on Windows or Linux, one
  message to paste into any chat that can open web pages, and a section written for an AI that finds the page by itself.
  `docs/installing.md` adds ChatGPT, Gemini, chats with no skills, and a one-command installer for people with Node.js.
- `agent-engineering`: `goals-and-requests`, on wording a request to an AI tool: aim past what you need, allow a miss, name what
  must hold, and have someone else judge. It rests on a test of 30 runs, and says where a high goal costs more than it brings.

### Changed

- `agent-engineering`: six reviewer cards look for more: a program stopped mid-write, a check that shares its subject's code, names
  that are also syntax, wrapped lines and odd encodings, Windows' output in a pipe, and at least 15 planted breaks for the tests.
- `testing`: `agent-written-tests` says to give a mutation run an empty home folder, after one of ours replaced real files.
- `manufacturing`: corrections to the guarding check, the protective gear assessment and the document register.

### Fixed

- `git-workflows`: `pr_verdict.py` could call a commit green when two workflows had a job of the same name and only one passed.
  It now judges both.
- The cloud install hook, stopped partway, left skills it no longer knew were its own, and never updated them again. It now records
  what it's about to change first, waits for another copy of itself to finish, and says what to do about a damaged record. Its
  time limit is 180 seconds, not 60; an environment set up before this keeps the old limit until its lines are replaced.
- `house-style`: `wrap-check.sh` skipped a file with `=` in its name, and passed when given no file at all.
- `optical-discs`: `compare_reads.py` compared a WAV cut short as if it were whole. It now names the file and stops.
- `data`: `document_index.py` didn't find a part number printed with a typographic hyphen.
- `manufacturing`: `glossary.py check-map` passed an empty map, or one whose rows were misspelled.
- Three scripts stopped with an error on Windows when they printed a character its old code page lacks into a file or a pipe.
- This repository's own checks skipped a file that wasn't UTF-8. They now read it and report it, and find a withheld name inside a
  longer one, steering text that wraps onto the next line, and PowerShell's older way to fetch and run a script.

## [0.1.96] - 2026-12-28

### Added

- `agent-engineering`: `specialist-reviews`, on when a second AI session with one specialty is worth its cost, what to hand it, and
  what to do with its report. It comes with 26 reviewer cards and one brief, for any AI tool: language, format, look, facts, safety,
  welding, drawings, prices, security, code, tests, speed, networks and more.
- `manufacturing`: 16 lockout templates, one for each kind of shop machine, and 20 safety forms and lists: guarding, power presses,
  cranes, slings, forklifts, hot work, gas cylinders, protective gear, hazard communication, injury reports, and a register of what
  US law asks for. Each says which boxes the rule requires and which are good practice. They're drafts: an authorized person checks
  each one at the machine before anyone uses it.

### Changed

- `manufacturing`: `machine-safety` and `shop-safety-program` were read against the federal text. They add the order of a lockout
  and testing before work, one lock for each person, hand tools as an extra and never a guard, what a mechanical power press needs
  every week, and what noise and chromium call for. The pages on plastics, wear surfacing and punching carry the matching points.
- `manufacturing`: a softer wear plate can need more preheat than a harder one, with one mill's figures for its 235 grade.
  `welding-procedures` gives the limits of the preheat formula, and when A514's 48-hour wait before inspection applies.
- `operations`: `networking-security` ships a firewall file that a mistake can't leave half loaded, with its rollback.
  `windows-server-upgrades` covers RC4 before the first Windows Server 2025 domain controller. `active-directory-security` separates
  the LDAP events that log from those that block. `backup-and-recovery` adds the certificate an encrypted SQL Server backup needs.

### Fixed

- `manufacturing`: `cutting-process-settings` had one audit row the wrong way around: a worn nozzle widens the kerf, which makes holes
  bigger and outside edges smaller.
- `manufacturing`: the press brake lockout example never reopened the hydraulic valve when it put the machine back in service.

## [0.1.95] - 2026-12-28

### Added

- `manufacturing`: `work-instructions` (instructions and training people follow),
  `stock-and-material-planning` (counts that match the floor, plate remnants, what to buy),
  `shop-safety-program` (what US law asks of a small shop beyond the machine), `quoting-and-selling`
  (what a job costs, quotes, tariffs, sales tax, shipping) and `everyday-process-settings` (starting
  settings for MIG, laser, waterjet, drilling, milling and turning).
- `data`: `data-intake`, with a tested loader that holds bad rows instead of dropping them, and
  `small-data-statistics`, on telling a real change from luck with 10 to 1,000 records.
- `coding`: `python-web-apps`, a small in-house web app one person can look after, with tested code
  for the data, the forms and work that survives a restart.
- `architecture`: `from-request-to-tool`, from a request or an old spreadsheet to a tool in use,
  with scripts that list what a workbook hides and prove that old and new numbers match.
- `operations`: `endpoint-protection-and-response`, on who watches a company's PCs, patching by
  risk, and the first hours of a break-in.

### Changed

- `manufacturing`: `buying-machines` says that import duty can change between the order and the
  arrival.
- `operations`: `backup-and-recovery` says that Defender lifts a PC's isolation by itself after
  seven days.
- `architecture` and `visual-design`: a date people retype into another program shows both forms,
  `Fri Jan 8, 2027 (1/08/27)`.

## [0.1.94] - 2026-12-28

### Added

- `visual-design`: `default-look`, one plain look for a public app, page, document or picture with
  no brand of its own. It comes with a stylesheet to copy and a sample page: fonts every system
  already has, five text sizes, five spaces, and light and dark colors measured for contrast. It
  says what carries over to a desktop program, a command line, a document and a README.
- `architecture`: `tool-families` covers keeping a tool ready to run beside a larger system or move
  into it, before anyone has decided which, and reading the old system and the new one at once
  during a phased switch.

### Changed

- The README's pictures use the default look's colors and fonts.

## [0.1.93] - 2026-12-28

### Added

- `architecture`: `tool-families`, for an organization with several programs of its own. It covers a map of which one owns which fact,
  one tool reading another's data, one look and one date form across them, when a shared repository is worth making, six questions
  before starting a new tool, and lining up the ones that exist.
- `user-experience`: a wall display reloads itself when the program behind it has been upgraded, not only on a schedule.

## [0.1.92] - 2026-12-28

### Added

- `performance`: measure the largest real job, not a sample, and suspect the progress bar and the time-left estimate. Some steps cost
  little at first and more as the run goes on.
- `performance`: write each finished piece of a long job to disk, so a crash near the end doesn't lose the pieces already done.

## [0.1.91] - 2026-12-28

### Fixed

- `project-bootstrap-and-audit`, standard v0.53.1: Rust is 1.101.0; PowerShell 7.7 is a stable release, not a preview, and 7.6 is still the
  one for new work; and the CI template no longer counts a skipped test as run. A repository that copied that step takes the new line
  that sets `ran`, and records in `.test-baseline` how many tests run, leaving out skipped ones.
- `coding`: `rust-coding` names Rust 1.101.0.

## [0.1.90] - 2026-12-28

### Added

- `manufacturing`: how hot each abrasion-resistant plate may get, from the mills' own sheets, which one module pointed to and none held.
- `testing`: ask what a fix now lets through, test an upgrade on data an old release wrote, and plant the fault a rule says it catches.
- `git-workflows`: what a secret scan leaves out, merge commits' own changes and Office files among them, and a check for a find-and-replace
  that went too wide.
- `human-factors`, `research-and-decisions` and `coding`: sort rules before automating them, repeat a number by its author's method, and
  say which failure "fail safe" avoids.
- Six research prompts, R79 to R84, for subjects the review found nothing on.

### Changed

- The waiting research prompts ask for sources anyone can open.
- Research files no longer hold one company's own answers, and a test looks for them.

### Fixed

- Advice that was wrong or disagreed with another module. The ones that matter most: AlgoTuf 500 shown as an ordinary bend; hole and bar
  limits for screen plate; a bolt hole that failed its own tolerance; a plating hardness limit with no source; the AISC edition; a PHP
  password default that ignores everything past 72 bytes; and an Epicor Kinetic sample that stopped at the first short page.
- `skillcheck` passed things its rules forbid: a document nothing links to or names, a missing or old version in the roadmap, a skill under the
  wrong plugin, a fact with no quote to search for, blank-looking letters, a section after the last one, more ways to fetch and run a
  script, and test data or a withheld name in a file type it didn't read. The CI templates' test count no longer includes skipped tests.
- The secret scan here now reads what merge commits changed. Scanned again from the first commit: nothing found.

## [0.1.89] - 2026-12-28

### Added

- `house-style`: `project-front-page`, for a README or other public page that has to represent whoever publishes it, with a template to start from.

### Changed

- This repository's README, as the example of it: who makes the skills, a picture of a request being answered, a proof beside each claim, the limits, and shorter tables.

## [0.1.88] - 2026-12-28

### Added

- `testing`: `bug-families`, for after a fix: where else the same mistake is, how to search for it, and proving the search works. The `testing` and `coding` skills now ask for it on every fix.
- `optical-discs`: on Linux a program's tray lock doesn't stop the drive's own eject button, and what a ripper should do when it's pressed.

## [0.1.87] - 2026-12-28

### Changed

- The README is shorter and says how the skills work before it lists them. Skills are grouped by the kind of work, two diagrams show
  how a request finds its module and how a fact stays true, and a table sends each question to the file that answers it.
- Every way to install and update the skills is on one page, `docs/installing.md`, with what reaches each copy and when.
- `ROADMAP.md` opens with what's left and what each piece waits for: 13 research prompts, each beside the module it unlocks.
- `CONTRIBUTING.md` holds the development commands and the steps of a release.

### Fixed

- Documents that had fallen behind: which old skills were deleted, when a change can be tried on claude.ai, finished work still listed
  as open, and wording that named Claude Code where any AI tool applies.

## [0.1.86] - 2026-12-28

### Added

- `project-bootstrap-and-audit`'s `keeping-current`, and standard v0.53.0: a new job that finds what's out of date in a repository,
  from known vulnerabilities and ending support to deprecated calls and expired facts, puts the riskiest first, and stops with one
  list to approve.
- Research prompts R76 to R78: testing features that use AI, building MCP servers, and what R61, R63, R64 and R65 left out.

### Fixed

- `skillcheck --outdated` reads each version when a setup action is given several, instead of printing them as one.

## [0.1.85] - 2026-12-28

### Changed

- `optical-discs`: a longer run on the example drive. C2 flags showed where a disc was damaged, but not whether a copy was wrong; the
  drive ignored speed requests from 1x to 48x; and a CTDB repair fixed in seconds what hours of re-reads couldn't.

## [0.1.84] - 2026-12-27

### Added

- `agent-engineering`'s `ai-running-costs`: a plan or paying by use, prompt caching, smaller models, several agents, a calculator that
  turns a tool's token counts into dollars, and spending limits that really stop a runaway.
- `operations`' `machine-data`: run time, starts, faults and counts off shop machines by MTConnect, OPC UA, a maker's interface or a
  sensor, with a collector that records its own gaps.
- `operations`' `mixed-windows-linux`: both systems on one PC, WSL, Windows in a virtual machine, and sharing files, screens and
  printers. Linux PCs inside a Microsoft company come with the second half of its research.
- `business-apps`' `microsoft-365-automation`: Power Automate and Microsoft Graph, limiting an app to one mailbox, what Microsoft is
  ending and when, a flow whose owner leaves, and noticing one that stopped.
- `testing`'s `load-testing`: how many people a web tool holds, found by measuring.
- `coding`'s `linux-app-shipping`: Flatpak and Flathub's rules, AppImage, packages, icons, updates, signing, codecs and devices.
- `git-workflows`' `keeping-a-fork`: taking upstream's releases in, finding what a clean merge broke, sending fixes back, and marking
  files and builds.
- The README's one-command install for every AI tool, with GitHub's `gh skill`, a preview.
- Research prompts R62b, R67b, R67c and R69 to R75, of four questions each: Linux PCs at work, small Python web apps, Qt desktop
  programs, work instructions, stock and remnants, moving off a spreadsheet, messy files, and numbers from small samples.

### Changed

- `skills-across-tools`: pin and read a skill you didn't write, where the chat apps take one, and how many requests a test needs to
  tell two results apart. `agent-context-files` says first that Claude Code reads `AGENTS.md` itself, and when it doesn't.
- `microsoft-365-admin` names Exchange Web Services' last day, `linux` Microsoft's 2023 Secure Boot key, `software-licenses` the dated
  notices GPL code wants on a change, and `rebasing-and-recovery` how long Git keeps a recorded conflict.

## [0.1.83] - 2026-12-27

### Added

- Every skill works in any AI tool that reads Agent Skills, not in Claude alone. `skillcheck`'s new `any-agent` rule fails a
  Claude-only name whose paragraph doesn't say whose it is, and a skill whose opening line differs from the shared one. The
  README says how to install the skills in Codex, Copilot, Cursor, Gemini CLI, Antigravity and opencode.
- `coding`'s `windows-and-linux`: one program or script for both systems, at home and at work. File names and folders, line
  endings, secret stores, scheduled runs, Windows editions, no administrator rights, and tools free only for personal use.
- `agent-engineering`'s `skills-across-tools`: where each AI tool looks for a skill and what it shows its model, one folder for all
  of them, and how to test a skill with another maker's model.
- Research prompts R61 to R68, on what AI use costs, data from shop machines, automating Microsoft 365, how many people a web
  tool holds, shipping Linux programs, keeping a fork, Windows and Linux side by side, and one set of skills for every AI tool.

### Changed

- Each skill's opening line says "open the module file" and "read it", in place of naming Claude's Read tool.
- `coding`, `git-workflows`, `operations`, `performance`, `testing`, `user-experience` and `house-style` say how their commands and
  results differ between Windows and Linux, and `operations` and `user-experience` between a home PC and a company's.
- `session-reports` covers ChatGPT, Codex, Copilot, Cursor and Gemini as well as Claude.

### Fixed

- `pdf-from-code`: LibreOffice's profile went to `/tmp`, a folder every user of a shared Linux PC can write to and Windows
  doesn't have.

## [0.1.82] - 2026-12-27

### Added

- `performance`, a skill of its own, with ten modules. Six moved from `coding`, which had no room left:
  `performance-and-concurrency`, `using-every-core`, `benchmarking`, `caching`, `resource-budgets` and `optimizing-with-agents`.
  Four are new:
  - `one-core-speed`: memory layout, fewer allocations, why a compiler left a loop alone, builds guided by a profile, newer
    processor instructions that don't crash older PCs, NumPy, Polars, Numba and Cython compared and frozen, and graphics chips.
  - `windows-program-cost`: recording a slow start and what Defender adds to it, toolkits by what they cost, a smaller install,
    helper programs that end with yours, and staying quiet when idle.
  - `web-speed`: finding the slow part of a page, long tables, compression by server, polling or live updates, and pages left
    open for weeks.
  - `proving-fast-code`: trying every input, proof tools and what their bound leaves out, keeping a candidate away from the files
    that judge it, thread orderings, letting a tool search settings, and what tuned code costs later.
- Research runs R57 to R60, filed with what was checked.
- Five modules planned in the roadmap, for subjects nothing here covers yet: shipping a Linux program, keeping a fork, testing a
  web tool under load, what AI use costs, and automating Microsoft 365.

### Changed

- `coding` points to `performance` for speed, memory and code that runs at once.
- The README's skill table is one short line a skill, each linked to the skill's own page, with requests to try. The
  contributor guide and the roadmap are brought up to date.
- `windows-app-shipping`: Defender scans an unsigned program each time it starts, another reason to sign.
- `resource-budgets`: Tauri saves disk, not memory, by the one published test.

## [0.1.81] - 2026-12-27

### Added

- `coding`'s `using-every-core`: whether heavy work is worth splitting, chunk sizes, how many workers and what each language's
  count misses, many copies of a program such as FFmpeg at once, the same answer with any number of workers, vector code,
  false sharing, graphics cards, and databases that run in parallel by themselves.
- `coding`'s `resource-budgets`: limits for memory, size, start-up, idle use, traffic and disk writes, honest memory figures on
  Windows and Linux, a cache that shrinks when RAM runs short, and a size check for CI.
- `coding`'s `optimizing-with-agents`: AI agents making code faster, with a frozen reference, a scorer they can't cheat, race
  detectors and ordering explorers by language, and when to stop. The scorer was run against a cheating version.
- Research runs R54 to R56, filed with what was checked, and prompts R57 to R60 for what they didn't reach: one core and
  graphics chips, what a Windows program costs, fast web pages, and proof for optimized code.

### Changed

- `benchmarking` covers comparing two versions in Node.js and on the JVM. It says to run each version in its own process:
  bench-node's t-test called identical code faster in 10 of 10 tries when both ran in one.
- `coding`'s module index is shorter, to make room.

### Fixed

- The index of research prompts was missing R52 to R56.

## [0.1.80] - 2026-12-26

### Added

- `data`'s `reporting-copy`: a second copy of a cloud ERP's data for reports and small tools, with Epicor Kinetic as the
  example. It covers the ways out, licenses, reading pages without losing rows, checks that keep a bad load from replacing a
  good one, the age of the data, daily snapshots, and keeping pay out. Its load code was run against a made-up ERP.
- `operations`' `staying-up`: working through an outage, with a paper sheet for each kind, what a second internet line's
  failover really tests, UPS sizing and shutdown, generators, a cloud vendor that's down, and a test calendar.
- `operations`' `business-phones`: 911 duties by role, the location 911 receives, Teams phones, calls with no power or
  internet, copper lines being withdrawn, and moving a fire alarm, elevator or burglar alarm line.
- Research runs R52 and R53, filed with what was checked.

### Changed

- `epicor-kinetic`: paging needs a unique sort key and can still miss rows, and an integration's scope goes on its user as
  well as its key.

## [0.1.79] - 2026-12-26

### Security

- `document-search`'s `on_page` accepted a quote cut from a longer value when the page used a real minus sign or an en
  dash: `5 °C` passed on `−5 °C`, and `55 N·m` on `10–55 N·m`. `unsupported` passed a wrong part number whose digits matched.
  Both now refuse, and the module says that units and signs still need a person's eye.

### Fixed

- `machine-safety`: cutting and welding rules, and belts and shafts, now stand beside the general machine guarding rule;
  the three ways electrical equipment counts as approved; a CE mark isn't one; noise controls start above 90 dBA.
- `fasteners-and-finishes`: a joint whose fatigue load reverses needs a slip-critical joint, not only pretension.
- `cutting-process-settings`: preheat for Hardox 550 and 600, the ceiling on furnace postheat, and the 60 minutes counted
  from the start of the cut.
- `machine-upkeep`: the ignition console's ground cable runs straight to the table's bar; only someone authorized to lock
  out tightens a ground joint; and the clean-start table says what its percentages mean.
- `video-and-data-discs`: the disc check compared nothing without `-md5 on`, and still succeeded on a damaged image.
  Writing now starts with a dry run, since it replaces what a rewritable disc holds.
- `optical-drives`: the Quiet Mode command is the one its source publishes, with the bytes that leave the speed limit off.
- `drive_baseline.py` waits for a newly loaded disc, leaves the spin-up out of `--watch`, and makes its folder before the
  tests, so results aren't lost.
- `compare_reads.py` refuses a file that isn't CD audio instead of converting it, and names the seconds of a mix that matches.
- `audio-cd-ripping`: CTDB leaves out the disc's first and last ten frames, and can fail to repair five scattered sectors.
- `document_index.py` refuses a revision with no pages, can add an old one without retiring the current one, and finds a
  code in a heading.
- `checking-and-deciding`: the quote check no longer misses a quote that crosses a link or bold text.
- `payment-fraud-and-insurance`'s policy is a numbered list again.
- `email-authentication` asks for 2048-bit DKIM keys; `shop-floor-network` covers controls that can't sign SMB;
  `microsoft-365-admin` and `people-leaving` have smaller corrections.
- `epicor-data-and-reports` covers the maintenance track, and `epicor-engineering-data`'s revision query leaves out
  finished jobs.
- `skillcheck --verify` reads compressed answers, and no longer takes a robot check or a mislabeled PDF for a page.
- The release workflow finishes a draft left by a failed run, and leaves a published page alone, which is immutable.
- `docs/withdrawing-a-skill.md` lists the two steps whose absence failed CI.

### Changed

- `skillcheck --outdated` says when a release's date wasn't read, so nobody skips the waiting period.
- `AGENTS.md` says where a merge ships: accounts that added this repository, while an organization's copy moves with
  its pins.

## [0.1.78] - 2026-12-26

### Added

- `optical-discs`' `drive-study`: how to work out an undocumented drive. It has the order to work in, what every drive
  shares and what each maker changes, which files to ask for and what each one gave, five levels of risk, what a script
  needs before it changes a setting, and the mistakes one full study made.
- `optical-discs`' `scripts/compare_reads.py`: compares several rips of one track, names each second that differs, and
  says whether some mix of them reaches a trusted checksum.
- `drive_baseline.py --watch MINUTES`: reads one part of a disc and logs the speed every ten seconds, to show a drive that
  speeds up or slows down later. It still changes nothing.
- `drive_baseline.py` names 13 more features, so it now names all 36 that one Blu-ray writer lists.

### Changed

- The steps for studying an undocumented drive moved from `drive-profiles` to `drive-study`.

### Fixed

- `optical-drives` treated Pioneer's quiet and persistent quiet modes as one. Both declare 40x, but persistent quiet ripped
  at about 2x, and older rips that declared 40x ran at 6x to 8x. Equal declared speeds are no longer taken as equal modes.
- `optical-drives` now says that QPxTool's error scan of a Pioneer drive sends `3B`, the command that also writes firmware.
- The serial number also hides in hex in a saved features reply. The masking rule now covers both forms.

## [0.1.77] - 2026-12-26

### Added

- `data`'s `document-search`: finding the right page in a pile of manuals and procedures, and answering from it with a
  quote that's checked. Plain word search first, part numbers kept whole, old revisions kept out, and how to test it.
- `data`'s `scripts/document_index.py`: builds and searches such an index in SQLite, and checks that a quote is on its
  page.
- `manufacturing`'s `machine-upkeep`: finding a fault that comes and goes, how many clean starts prove a fix, grounding
  and noise on a plasma table, and maintenance by hours.
- `manufacturing`'s `machine-safety`: which guarding rule fits which machine, lockout, electrical approval, noise,
  chromium and hydrogen, before a machine runs.
- `manufacturing`'s `buying-machines`: what the order says, what the building needs, and testing before the last payment.
- The example drive profile has a damaged disc's results: 24 rips of two tracks at two read speeds.

### Fixed

- `audio-cd-ripping` told you to read a damaged track again slower, and to trust reads that agree. In the 24 rips, one
  track came out right only at the slower speed and the other only at the faster, and the slower speed gave one second of
  audio the same wrong way 11 times in 12. It now says to try both speeds and never settle a track by majority.

## [0.1.76] - 2026-12-26

### Added

- `optical-discs`' `drive-profiles`: how to test any optical drive and record what it does. Each claim is measured,
  reported, wrong here or unknown, so another owner's word is never mistaken for a test. It says which test settles
  which question, where drive data lives and how far to trust it, and what open software can set for each maker.
- `optical-discs`' `scripts/drive_baseline.py`: a read-only script for Linux that records what a drive declares, times
  a disc at three places and starts a profile. It masks the serial number and changes no setting.
- A finished example profile, of a Pioneer BDR-209D on firmware 1.51.

### Changed

- `optical-drives`' steps for studying an undocumented drive moved to `drive-profiles`.

## [0.1.75] - 2026-12-26

### Added

- `optical-discs` covers discs as well as drives, in three modules:
  - `audio-cd-ripping`: ripping audio CDs on Linux, what AccurateRip, the CUETools database, C2 and logs each prove,
    damaged discs, gaps, hidden tracks and what to keep.
  - `video-and-data-discs`: saving, rescuing, writing and checking DVD, Blu-ray and data discs, how long discs last,
    and what the law says about protected ones in the US, the UK and Canada.
  - `drive-firmware`: buying a drive, boards and rebadges, USB adapters, and the flashing programs.
- Research R49, R50 and R51, filed with what each claim was checked against.

### Changed

- `optical-drives`' firmware section moved to `drive-firmware`.

### Fixed

- `optical-drives` said Linux lets only root send a drive its firmware command. That's true through `/dev/srN` alone:
  through `/dev/sgN`, opened for writing, any command goes, and a desktop gives the logged-in user that access.

## [0.1.74] - 2026-12-26

### Changed

- `optical-discs`' `optical-drives` no longer says whose drive its "seen once" lines came from.

### Fixed

- `optical-drives` said Pioneer's Quiet Mode at load decides the drive's speed, and that a later change does nothing.
  The tests show only that the two matched in 14 loads. It also says now that one of the 14 wasn't timed, and that
  whether a saved mode outlasts a power cut wasn't tested.

## [0.1.73] - 2026-12-26

### Added

- `optical-discs`, a new skill in the `personal` plugin, with its module `optical-drives`: finding out what a
  CD, DVD or Blu-ray drive is and does from Linux, its speed and noise settings, which commands need root, disc
  quality scans, firmware and the commands that ruin a drive, and how to study an undocumented one.
- `testing`'s `acceptance-runs`: a test that changes a device names what it may send, and puts the device back.

## [0.1.72] - 2026-12-26

### Added

- `testing`: a test handed to a person keeps its script, working files and results in one folder,
  `Downloads/output-<what it tests>`, never in the home folder.

## [0.1.71] - 2026-12-26

Five new modules for a small company's IT and its Epicor system, from research runs R43 to R45.

### Added

- `operations`' `internal-tools-on-windows`: a small web tool on one Windows machine, run as a service or
  under IIS, with Windows sign-in, HTTPS, alerts, updates, SQLite backups and a handover page.
- `operations`' `email-authentication`: SPF, DKIM and DMARC under the May 2026 standard, the way to
  reject, scanners and apps in Microsoft 365, and moving DNS or mail hosts.
- `operations`' `payment-fraud-and-insurance`: the first hour after a fraudulent payment, what a US bank can
  recover, a payment-change rule to adopt, and cyber insurance applications and claims.
- `operations`' `shop-floor-network`: machine controllers on old Windows, their end dates, isolation,
  program transfer, vendor access, tested images, and 911 duties for shop phones.
- `business-apps`' `epicor-data-and-reports`: bulk loads with DMT, travelers and report styles, quoted
  against actual job cost, the monthly cloud update, and attachments.
- Research prompts R49 to R51: optical drives and their firmware, audio CDs, and DVD, Blu-ray and data
  discs, from Linux.

### Changed

- `microsoft-365-admin`: passwords for SMTP go off by default from January 2027, and mailboxes that
  forward by an inbox rule are checked too.
- `epicor-engineering-data`: SharePoint and ECM attachments open without Edge Agent, and changing a job's
  part or revision replaces its attachments.
- `windows-admin`: SMBv1 may stay on one transfer PC kept for an old machine.

## [0.1.70] - 2026-12-26

Six new modules: one on researching and deciding, and five for a metal shop's office.

### Added

- `research-and-decisions`, a new skill, with its module `checking-and-deciding`: framing research by the
  decision it serves, checking a claim, study or AI report at its source, and choosing between options.
- `manufacturing`'s `engineering-drawings`: tolerances by process, ISO callouts, stack-ups, foreign
  prints, and which file governs.
- `manufacturing`'s `cad-to-cut`: the flat pattern, DXF units and revision, nesting, and the first-part
  check, with a script that reads a DXF before it's cut.
- `manufacturing`'s `fasteners-and-finishes`: bolt grades and swaps, preload, galvanized bolts, hot-dip
  galvanizing, paint and powder.
- `manufacturing`'s `shop-quality`: first-piece checks, gauges, certificates, nonconforming parts and
  ISO 9001, and what a small shop can leave out.
- `business-apps`' `epicor-engineering-data`: parts, revisions, methods, ECO groups and job snapshots in
  Epicor Kinetic, and what a CAD or nesting program writes.
- Research prompts R43 to R45: internal tools on Windows, a small company's email fraud and shop network,
  and Epicor Kinetic beyond code.

### Changed

- No fact quotes ISO's website any more. Its notice bars using its content with AI tools, so ten facts in
  seven modules now rest on other sources.
- `structural-and-wear-plate`: don't hot-dip galvanize AR plate, which loses its hardness.

### Fixed

- The glossary's first-angle projection entry names ISO 5456-2, not ISO 128-30.

## [0.1.69] - 2026-12-26

Every module and this repository were checked against their own rules, and against each other.

### Security

- `commit-signing` makes an RSA-3072 key, not Ed25519, and `networking-security` adds a pre-shared key to
  WireGuard, as `cryptography` already advised.
- `infrastructure-as-code` deletes the plaintext plan its scanners read, and says to keep an ephemeral
  password in a secret manager.
- `docker-containers` checks each package's hash.

### Changed

- `skillcheck` fails a module with an empty section, a hidden character in `.claude-plugin/`, and settings
  that leave on an installed copy of a plugin served from the same repository.
- The weekly fact check has 60 minutes, not 20: with 2,700 sources it was close to being cut off, which
  opens no issue.
- Vale moves to 3.33.1, here and in `house-style`'s `prose-check`.
- `privacy-and-compliance`: California's revenue threshold for 2027 and 2028.

### Fixed

- `cutting-process-settings`: acetylene never above 15 psig, a flash arrester at each coupled cylinder,
  and AR or Hardox ground before welding even after oxygen plasma.
- `tool-steel-and-thick-plate-welding` and `plate-cutting-and-machining`: cracks can show from 48 hours to
  weeks later, so one day's wait before inspection isn't enough. SSAB doesn't say that air plasma needs
  no preheat.
- `wear-surfacing`: the limits and controls for hexavalent chromium, which it named and didn't give.
- `screen-media` and `spring-wire` agree on heating heavy wire: leave it to the maker.
- `careful-rollout`: renaming a column copies the old values, twice, before anything reads the new one.
- `people-leaving`: an unlicensed OneDrive is archived after 93 days, even while the account exists.
- `forms`: the quantity example refused no number outside its limits. `html-coding` now agrees with it.
- `accessible-charts` and `office-themes-and-charts`: the examples no longer read the finding out twice,
  and swapping a theme no longer leaves a broken file behind when it fails.
- `microsoft-365-admin`: the first change is previewed too, as the comment said.
- `skillcheck --verify` calls an empty page unread, not a quote gone, and one page with an unknown
  character set no longer ends the run. `--examples` fails when `pwsh` itself fails.
- Fourteen modules named another module that doesn't exist, has moved or has since shipped.
- `docs/withdrawing-a-skill.md` says how a withdrawal reaches an organization's claude.ai.

## [0.1.68] - 2026-12-26

### Added

- `operations`' `microsoft-365-admin`, `people-leaving` and `backup-and-recovery`: the first settings to
  make in Microsoft 365 and Entra ID, the order of steps when someone leaves, and backups that ransomware
  can't reach.
- `user-experience`'s `tables-and-grids`, `forms`, `changing-a-layout` and `release-notes`: tables people
  work in all day, forms that keep what was typed, moving what people know, and telling them what changed.
- `visual-design`'s `accessible-charts`: text alternatives, tables, keyboard use, and what each charting
  library tells a screen reader.
- `business-apps`' `office-themes-and-charts` and `pdf-from-code`: themed Office files from code, and
  PDFs that keep their structure, checked with veraPDF.
- `testing`'s `screenshot-tests`: what they catch, and why one fixed environment beats a tolerance.
- `git-workflows`' `careful-rollout`: trying a change on a few people first, with a way back.
- `optimization-and-scheduling`'s `dispatching-rules`, `overrides-and-slack` and `simulation`: when a
  simple rule beats a solver, people changing the plan, how full to load a day, and testing a planner on
  a simulated shop.

### Changed

- `ai-code-review`: ask a neutral question and hold back your own verdict, since models agree with a view
  they're shown.
- `crash-reporting` says what each kind of dump gives away: .NET's triage dumps still held a typed secret.
- `internationalization` covers messages kept outside the code. Library versions and licenses for them
  are gone from it.
- `privacy-and-compliance` adds the EU AI Act's 2028 date for AI inside regulated products.
- Forms moved from `interface-patterns` to `forms`, and screenshots from `feedback-loop` to
  `screenshot-tests`.

## [0.1.67] - 2026-12-26

### Added

- `coding`'s `complexity-and-duplication`: how long, nested or complex a function may be, what a
  complexity score is worth, limits in CI, copied and unused code, needless layers and old TODOs.
- `coding`'s `slow-dependencies`: deadlines, caps that reject and circuit breakers, so one slow service
  can't stop a program. Bulkheads and circuit breakers moved here from `error-handling`.
- `coding`'s `telemetry-setup`: how much OpenTelemetry a small program needs, three viewers, sampling
  that keeps failed requests, and trace IDs in logs.
- `user-experience`'s `crash-reporting`: crash hooks, dumps and symbols for Python, PySide6 and .NET
  desktop programs, where to collect them, and the file a person sends.
- `user-experience`'s `interface-text`, `design-systems` and `keyboard-and-commands`: the words on the
  screen, keeping many screens consistent, and shortcuts and command palettes per platform.
- `visual-design`'s `dark-mode` and `type-and-fonts`, grown out of `visual-theme`.
- `git-workflows`' `issue-triage`: sorting issues when one or two people maintain a project.

### Changed

- `error-responses` covers Fastify and Django, and warns that all three FastAPI packages tested send a
  crash's message to the client unless told not to.
- `types` says how much types prevent bugs and how to count the escape hatches; `code-style` covers
  Boolean names and units, and says which doc comment checks are off by default.
- `feedback-loop` says how to tell whether a fix helped; crash reports moved to `crash-reporting`.
- `interface-patterns` covers offline states and changes shown before the server confirms them.
- `caching` says why a Redis lock doesn't guarantee one holder. `choosing-charts` and
  `readable-charts-and-dashboards` cite tests of two-axis charts, line counts, titles, bullet graphs
  and clinical dashboards.

## [0.1.66] - 2026-12-26

### Changed

- `plastics-forming`: heat rigid PVC from both sides from 3 mm (0.12 in), not 4 mm, and start a strip
  or radiant heater at 25 to 40 seconds per millimeter, not 30 to 40. Palram's page with the old
  figures is gone, and its own guide for solid clear sheet says 3 mm.
- `plate-rolling`: the facts on initial-pinch and double-pinch rolls rest on a maker's page that's
  still online.

## [0.1.65] - 2026-12-26

### Changed

- Three versions in the skills were behind: lru-cache is 11.6.8 (`caching`), Chart.js 4.6.4
  (`data-visualization`) and Checkov 3.4.17 (`infrastructure-as-code`). No advice changed.

## [0.1.64] - 2026-12-26

### Added

- `visual-design`'s `choosing-charts`: which chart fits which data, where an axis starts, pies, two
  axes, uncertainty, missing data and process data, and where published guides disagree.
- `visual-design`'s `readable-charts-and-dashboards`: how much data to show, titles, labels, order
  and rounding, and whether and how to build a dashboard, with a worked example.

### Changed

- `data-visualization` keeps palettes, contrast, libraries and provenance. Its table of chart types,
  which was our own practice, moved to `choosing-charts` and now rests on published guides.

## [0.1.63] - 2026-12-26

### Added

- `coding`'s `windows-app-shipping`: turning a Python or C# desktop program into something people
  can install, with signing, installers, updates and SmartScreen's warnings.
- `coding`'s `windows-desktop-apps`: choosing a toolkit, high DPI, dark mode, where settings and logs
  live, one copy at a time, notifications and crashes.
- `coding`'s `c-testing` and `c-msvc`: testing and fuzzing C under Meson, and building it with
  Microsoft's compiler.
- `coding`'s `http-headers-and-cookies` and `web-platform-features`: two sets of response headers,
  cookies and CORS; and the browser features that now replace a library.
- `user-experience`'s `testing-with-people` and `progress-and-notifications`.
- `house-style`'s `markdown-linting`, with a configuration and a CI job to copy, and
  `docs-for-people-and-agents`: page length, how much of a file each agent reads, and docs an AI
  wrote.

### Changed

- `javascript-coding` covers Temporal, `using`, TypeScript 7.1 and December's Node.js security
  releases. Node.js 26 before 26.15.1 can run code from a request's JSON.
- `javascript-security` covers Node's permission model, and has a check for hidden characters.
- `gui-testing` replaces the Appium driver for Windows, which fails on Appium 4.
- `windows-and-dialogs` says to open a window at once, and to show no value before it's true.
- `settings-and-options` says where each platform puts a program's settings, and `accessibility` has
  WCAG's rule on status messages.
- `markdown-format` covers GitHub's alerts, and `documentation` a citation file.

### Fixed

- Eight placeholders written outside code, which vanished when the page was drawn.

## [0.1.62] - 2026-12-26

### Added

- `coding`'s `python-versions`: moving to a newer Python, what 3.15 added, and which type checkers
  know it.
- `coding`'s `python-packaging`: build backends, the license fields setuptools drops in February
  2027, dependency groups, and publishing to PyPI with no stored token.
- `coding`'s `python-http-clients`: which client to choose now that httpx has an unfixed flaw, and a
  download whose size and time limits hold, tested.
- `operations`' `active-directory-security`: NTLM signing before May 2027, LDAP signing, certificate
  mapping, AD CS, and gMSA or dMSA accounts.
- `operations`' `windows-server-upgrades`: getting off Windows Server 2016, whose free updates end on
  2027-01-12.
- `git-workflows`' `commit-signing`: signing with SSH, what the Verified badge means, bots, and
  requiring signatures.
- `gitignore` covers files too large for GitHub, and Git LFS. `ci-speed` has what Actions costs.
  `powershell-security` covers installing modules with PSResourceGet.

### Changed

- `action-pinning` says that Dependabot sends no security alert for an action pinned by SHA, and
  pauses alerts on a repository idle for a year. `rebasing-and-recovery` has the plan for Git 3.0.
- Facts due by the end of December were checked again: zizmor 1.33.1, pre-commit 4.7.0, prek 0.6.2.

## [0.1.61] - 2026-12-24

### Added

- `security`'s `sign-in-and-recovery`: passwords, two-factor codes, passkeys, guess limits,
  sessions, resets, and getting back into a lost or stolen account.
- `security`'s `outbound-requests`: fetching an address a user gave you without reaching your own
  network, with tested Python and Node.js code.
- `security`'s `cryptography`: which algorithms to choose, NSA's and the browsers' December 2026
  moves away from P-256, post-quantum key exchange, and nonces.
- `agent-engineering`'s `ai-code-review`: which AI reviewers' approvals can count toward a merge,
  whose rules they read, and how good their findings measured.
- `agent-engineering`'s `coding-agent-hardening`: what a cloned repository can make a coding agent
  run, the oldest safe Claude Code version, hooks that block when they break, and managed settings.
- `secure-coding` covers code an AI wrote and what scanners miss. `ai-agent-security` adds the
  evidence that no filter stops an adaptive attack. `agent-context-files` adds that a stale file
  beats the code.

### Changed

- Password, session and cryptography advice moved out of `secure-coding`, and AI reviewers out of
  `review-loops`, into the new modules.

## [0.1.60] - 2026-12-24

### Added

- `coding`'s `legacy-languages` covers VB6's `Currency`, `CInt`, `CLng` and `Format`, and says that
  C#'s `Math.Round` already treats halves as VB6 does. `csharp-coding` says a cast cuts the
  fraction off.
- `security`'s `software-licenses` says what to do about a GPL library in a closed program: linking
  exceptions, a separate program beside yours, a commercial license, dynamic linking, and GPLv3 in
  consumer products.

### Fixed

- `python-coding` and `python-security` no longer call `supply-chain-security` planned.

## [0.1.59] - 2026-12-24

### Added

- `coding`'s `legacy-languages`: what still has support among VB6, VBScript, classic ASP, .NET
  Framework, COBOL, RPG, Python 2, old PHP and others, and the traps that change a result.
- `coding`'s `internationalization`: text length, locales, time zones and future events, plurals
  and right-to-left layouts, with the 2026 clock changes in Canada.
- `architecture`'s `legacy-modernization`: pinning what old code does, replacing it a piece at a
  time, comparing old and new, cutting over, and judging a translation tool or model.
- `security`'s `privacy-and-compliance`: personal data, telemetry and consent, and what the GDPR,
  CCPA, Cyber Resilience Act and AI Act ask of a software project.
- `security`'s `software-licenses`: what each license asks, notices, SPDX, sign-off, and who owns
  code an AI wrote.

## [0.1.58] - 2026-12-24

### Added

- `git-workflows`' `versioning-and-releases` says how to keep a version to go back to: a
  pre-release when it mostly works, a release when it works, "known good" once it's proven, locked
  by release immutability, with data and settings backed up apart.

## [0.1.57] - 2026-12-24

### Changed

- `house-style`'s shipped prose workflow installs Vale v3.32.0, up from v3.29.0.
- Sessions merge their own pull requests once every check passes, changes to `.claude/`,
  `AGENTS.md`, `CLAUDE.md` and workflows included; only a change to the merge rules themselves
  stays the owner's.

## [0.1.56] - 2026-12-24

### Fixed

- `manufacturing`' `punching-and-perforating` said to cut or drill a fatigue-critical hole. AISC
  360-22 rates a thermally cut hole no better than a punched one, so it now says to drill it.

## [0.1.55] - 2026-12-24

### Changed

- `coding`: `ty` left beta on 2026-12-01, so it can be a project's only Python type checker. The C
  security module ranks weaknesses by the 2026 CWE Top 25, and `security` names that list.
- `business-apps`' `power-query-and-dax`: Power BI Desktop's new Power Query editor, a preview,
  shows folding indicators.
- `visual-design`: `light-dark()` is widely available, so the media-query fallback is only for
  older browsers.
- `operations`' `kubernetes`: 1.38, 1.37 and 1.36 are the supported releases.
- About 70 facts read again at their sources, with new versions, quotes or addresses.

### Fixed

- `agent-engineering`' `ai-agent-security` said Claude Code's Bash sandbox holds against prompt
  injection. Anthropic says it isn't a security boundary; unattended work on untrusted content goes
  in a container or virtual machine.
- `agent-engineering`' `model-choice` lists Claude Opus 5.6 among the models that keep prompts and
  answers for 30 days.
- `coding`' `ruby-coding` gives Rails 8.0's and 8.1's current support dates.
- `manufacturing`' `plastics-forming` cites another maker for UHMW-PE, since the first one's page
  carries injected spam.
- `git-workflows`' `git-hooks` copies the hooks with `cp -R` in its test example, since `cp -r` isn't
  in POSIX; ShellCheck 0.12 reports it (SC2336).

## [0.1.54] - 2026-12-09

### Added

- `manufacturing`' nine modules from R39: `spring-wire`, `tool-steel-tooling`, `plate-rolling`,
  `sheet-metal-forming`, `punching-and-perforating`, `plastics-forming`,
  `cutting-process-settings`, `wire-welding` and `tool-steel-and-thick-plate-welding`.

## [0.1.53] - 2026-12-09

### Added

- `agent-engineering`' `session-reports`: what a session prints for "session report". One fixed
  block, the same on claude.ai and in Claude Code: the session, model, harness and repository;
  each skill set named by its source, with its declared version, what loaded and what shipped
  but didn't; findings; and the work, if any. Values are read, never inferred, and no private
  identifiers are printed.

### Fixed

- `manufacturing`' `plate-and-sheet-forming` limits "never rebend" to plate, and says folding
  machines and hooks bent in wire cloth are outside it; `screen-media` says the same, so the
  plate rule no longer reads as applying to wire hooks.
- `screen-media` puts the loss of spring temper on the weld's heat and the anneal that follows it,
  not on the preheat, which spring makers' own stress relief matches.

## [0.1.52] - 2026-12-07

### Added

- `manufacturing`, a new skill, with its first module, `manufacturing-terms`: a glossary of
  fabrication and manufacturing terms in thirteen domains, each entry with its US and
  international standard, metric and foreign names, traps and a free source, and
  `scripts/glossary.py` to find, show and check terms and to check a company's map onto them.
- `manufacturing`' six practice modules: `structural-and-wear-plate` (choosing and specifying
  A36, A572-50, A514 and abrasion-resistant plate and its brands), `plate-cutting-and-machining`
  (thermal cutting, the heat-affected edge, cut quality, drilling and machining hard plate),
  `plate-and-sheet-forming` (bending and rolling, radii and die openings, force, springback, K-factor
  tests and galvanized gauges), `welding-procedures` (codes, WPS and PQR, preheat, heat input,
  filler and hydrogen, dissimilar joints and fatigue), `wear-surfacing` (hardfacing, overlay plate
  and liners) and `screen-media` (woven wire, perforated plate, hooks, deck tension and field
  trials).

### Changed

- `git-workflows`' `tests.yml` template pins `astral-sh/setup-uv` v10.4.2 by its commit, up from
  v10.4.0.

## [0.1.51] - 2026-12-05

### Added

- `user-experience`' `user-help`: help that makes a program easy to learn. The interface explains
  itself first and a label that needs a tooltip is the wrong label; hint text, placeholders,
  tooltips and info buttons and their accessibility limits; errors that link to the one help
  topic; teaching in context over first-run tours; empty states that teach; task-based help
  topics; each platform's F1 and Help menu; help versioned and shipped with the release; and
  measuring whether help works.
- `user-experience`' `wall-displays`: screens read from across a room and never touched. Text
  sized by viewing distance, fitting every likely resolution and scaling without scrolling, no
  hover-only meaning, a key for every coded mark, calm status and alarms, data age and what to
  show when the source is down, and kiosk mode that comes back after a reboot.
- `visual-design`' `accessibility`: WCAG 2.2 AA as the target, WCAG 3.0's draft status, the ADA
  Title II rule's extended dates, the European Accessibility Act with EN 301 549, Section 508,
  ARIA's first rule and the APG patterns, keyboard, focus, contrast themes, motion and reflow,
  desktop accessibility APIs, screen readers, automated checkers and what they miss, and
  accessible documents.

### Changed

- `user-experience` adds a seventh rule for every module: easy to use comes first, with help where
  people need it. `visual-design` adds one: every interface is built to be usable by everyone. Both descriptions name the new coverage, and five modules that
  called accessibility planned now name the module.

## [0.1.50] - 2026-12-03

### Added

- `business-apps`' `excel-modeling`, built from R16c: inputs, calculations and outputs apart,
  named inputs, check cells with a tolerance and a second reviewer, accessibility and the
  contested hidden A1 text, `LET`, `LAMBDA`, `XLOOKUP` and `GROUPBY` by Excel version, spills
  and tables, `TRIMRANGE` and trim references by channel, PCRE2 against Sheets' RE2, whole-column
  references in Excel against Sheets, volatile functions, iterative calculation, sheet
  protection that isn't security, Python in Excel's limits, and moving to and from Google
  Sheets.
- `business-apps`' `office-scripts-and-add-ins`, built from R16c: choosing Office Scripts, an
  add-in, VBA or Python in Excel; Office Scripts' TypeScript 4.0.3 rules, round trips, scripts
  in Power Automate flows and their limits, `fetch` failing in flows and from SharePoint,
  scheduling through a flow, and the admin settings' move to the Cloud Policy service; add-ins'
  `context.sync()`, requirement sets up to ExcelApi 1.21, custom functions and `#BUSY!`, the
  unified and XML manifests, and deployment through Integrated apps.
- `business-apps`' `power-query-and-dax`, built from R16c: the star schema, query folding that
  isn't sequential and indicators only Power Query Online shows, `Value.NativeQuery` with
  parameters and `EnableFolding`, privacy levels and `Formula.Firewall` errors, the Power BI
  service's refresh limits, gateways and incremental refresh, measures against calculated
  columns, `CALCULATE`, `VAR` and `DIVIDE`, date tables and calendar-based time intelligence
  (a preview), Power BI projects in git, Desktop's version, and Copilot's January 2027
  retirements.

### Changed

- The standard is v0.52.3: *Language toolchains*' Rust row names 1.100.1, and says what Cargo
  says about `Cargo.lock` for libraries rather than that they must commit it (F173).

## [0.1.49] - 2026-12-03

### Fixed

- `skillcheck`'s test-data rule lets through the one email address a catalog's `owner` names
  for problem reports, which is real on purpose; any other real address still fails.

## [0.1.48] - 2026-12-03

### Added

- `business-apps`' `google-sheets-and-apps-script`, built from R16c: the 20 million cell limit,
  closed ranges over whole columns, named functions, `LET`, `LAMBDA`, `XLOOKUP` and `QUERY`,
  `IMPORTRANGE`, protection that isn't security, Gemini's `AI()` function, V8 and the contested
  state of Rhino, the 6-minute and 30-second limits, triggers, scopes, the admin switch, `clasp`
  3.x, and moving workbooks between Sheets and Excel.
- `coding`'s `java-coding` and `kotlin-coding`, built from R13. Java: LTS releases with
  Oracle's and Temurin's support dates, Oracle JDK 21's change to the OTN license, `--release`
  and toolchains, Maven 3.10 with Maven 4 still a release candidate, Gradle 9, Error Prone,
  NullAway and SpotBugs, JUnit 6, the deserialization, XML, SQL and process calls, Spring
  Boot's support dates, `jakarta.*`, and OpenRewrite's source-available recipes. Kotlin: release
  lines and the standard library's 18-month window, K2, `compilerOptions` and `jvmToolchain`,
  explicit API mode, ktlint's move away from Pinterest and detekt's lag behind the compiler,
  coroutine scopes and swallowed cancellation, JSpecify, SQL in string templates, Spring's
  compiler plugin, and Kotlin/Wasm's disputed status. `logging-libraries` now names
  `java-coding`.
- `coding`'s `cpp-coding`, built from R25: C++23 in force and C++26 still unpublished after its
  first ISO ballot failed, GCC 16, Clang and MSVC 14.52 defaults and C++26 support, CMake 4.5
  version ranges and `import std` on Ninja only, vcpkg baselines and Conan lockfiles,
  clang-format and clang-tidy gates, libstdc++ assertions and libc++ hardening in release
  builds, CFI, GoogleTest, and the memory-safety roadmap guidance. What C++ shares with C points
  to `c-coding`, `c-build` and `c-security`.
- Research result R16c, on Google Sheets and Apps Script, workbook design, Excel, Power Query
  and DAX, Office Scripts and add-ins, filed with its checks. It unblocks the spreadsheet modules.

### Changed

- `skillcheck`: a catalog whose `owner` names an email address has its skills report problems
  by email to it, rather than on its repository's issues page, which a company's readers often
  can't open. The issues wording is unchanged, word for word.
- The 26 lessons their modules took in by 2026-12-03 moved from `ROADMAP.md` to the `archive`
  branch, at `2026-12-03/roadmap-lessons-taken-in.md`; L58 still waits for `wall-displays`.

## [0.1.47] - 2026-12-03

### Added

- `coding`'s `php-coding` and `ruby-coding`, built from R13. PHP: branches to 8.6 with 8.2's
  security support ending 2026-12-31, Composer, `strict_types`, PER Coding Style 3.1, PHPStan 2,
  Psalm 7, Rector 2, PHPUnit 13 and Pest 5, Composer's advisory and malware blocking, and the
  security calls. Ruby: branches to 4.0, frozen string literals, RuboCop and Standard, gradual
  types, YJIT over ZJIT, safe loading, commands without a shell, and Rails 8.1 with its support
  dates, Strong Parameters and Brakeman.
- `data`, a new skill in the `engineering` plugin, with its module `sql-craftsman`: table
  design, parameterized queries in each language, migrations applied at deploy time under a
  login of their own, Flyway, Liquibase's change to a source-available license and EF Core
  migrations, SQLFluff with the `tsql` dialect, indexes, window frames, SQL Server compatibility
  levels, retries on snapshot and serialization conflicts, row-level security for tenants, and
  encrypted connections. SQL Server first, PostgreSQL second, SQLite and DuckDB where they
  differ. Built from R14, with every fact found again at a primary source.
- `architecture`'s `architecture-and-design`, built from R19 and R19b: a modular monolith first
  and what forces a split, with the evidence's limits stated; bounded contexts and module
  boundaries enforced by a check in CI, with an import-linter example; fitness functions;
  decision records by Nygard and MADR 4.0.0; C4, arc42 and diagrams as code; planning work for
  an AI agent; consumer-driven contracts with Pact, the tolerant reader qualified by RFC 9413,
  and expand and contract; and refactoring by Fowler's definition.
- Research results R14, on data and SQL, and R19b, on architecture, planning with AI agents,
  contracts and refactoring, filed with their checks. They unblock the `data` skill and
  `architecture-and-design`.
- Research results R13, on Java, Kotlin, PHP, Ruby and Perl, and R25, on Go, Rust and C++,
  filed with their checks. They unblock the language modules in `coding`.
- `coding`'s `go-coding`: supported Go releases and the `go` line, the layout without `pkg/`,
  `gofmt`, `go vet` and the rebuilt `go fix`, pinned linters and govulncheck, generic methods,
  `encoding/json` on v2, `b.Loop`, `synctest` and fuzzing, and the old idioms assistants write.
- `coding`'s `rust-coding`: the stable toolchain and `rust-version`, edition 2024 and its
  `unsafe` changes, `style_edition`, Clippy levels in `[lints]`, `unsafe` with Miri, what Cargo
  says about `Cargo.lock`, Cargo's dependency cooldown, doctests beside nextest, and Tokio's LTS
  lines. Both built from R25, every fact found again at a primary source.

### Changed

- Lessons L59 to L79 are taken in, each as a rule with its mistake, audit row and reason:
  `usability-review`, `gui-testing`, `visual-theme`, `interface-patterns`, `html-coding`,
  `writing-style`, `windows-and-dialogs`, `error-responses`, `command-line-interfaces`,
  `settings-and-options`, `leaked-data`, `releases-and-versions` and `skill-builder`. Four new
  facts back them: `filter-repo-blob-ids`, `vt-theme-change`, `repo-identifier` and
  `sb-plugin-copy`.
- `git-workflows`' `actions-security`: GitHub's default rule against `pull_request_target` on
  public repositories with no event policy is in force since 2 December 2026, and the module
  says so instead of warning ahead of it.
- The build requires `uv_build` 0.13.10 or later, Dependabot's #231.

## [0.1.46] - 2026-12-03

### Added

- `linux-gaming`, a new skill in a new plugin, `personal`, with its module `linux-gaming`:
  Proton, Proton Experimental and GE-Proton chosen per game, ProtonDB and Steam Deck ratings,
  anti-cheat, Bazzite's images, updates and rollback, ntsync, Lutris, Heroic and Bottles,
  gamescope and MangoHud, and documented fixes for common problems. Built from R15b, with every
  fact found again at a primary source.
- `architecture`'s `api-patterns`, built from R19: resource names, idempotency and QUERY, status
  codes, pagination, versioning and changing a contract, long-running operations, ETags, rate
  limits, Standard Webhooks with a verified receiver, OpenAPI 3.2.1, AsyncAPI 3.1.0, GraphQL's
  September 2026 edition and GraphQL over HTTP, Protobuf and gRPC, and OAuth and JWTs by RFC
  9700, RFC 10017 and RFC 8725. Lessons L21, L22, L33 and L34 are taken in.
- `operations` gains three modules: `cloud`, for AWS, Azure and Google Cloud accounts (identity
  without long-lived keys, default logs, encryption, budgets and baselines);
  `infrastructure-as-code`, for Terraform and OpenTofu (state, secrets out of state, locking,
  tests and pinned scanners); and `kubernetes`, for clusters and workloads (support windows, Pod
  Security, NetworkPolicy, Secrets, RBAC, the Gateway API and Helm 4). Built from R15 and R15b,
  with every fact found again at a primary source.
- Research results R19 and R15b, filed with their checks, and prompt R19b. R19 covers REST
  design, API specifications and API security for `api-patterns`; R15b covers Linux gaming,
  Kubernetes, infrastructure as code and cloud baselines. R19b asks what R19 didn't cover, for
  `architecture-and-design`.

### Added

- Research prompts R16c, on spreadsheets and office scripting (Google Sheets and Apps Script
  first, then workbook design, Excel, Power Query and DAX, Office Scripts and add-ins), and
  R15b, on Linux gaming, Kubernetes practice, infrastructure as code and cloud baselines. Both
  cover what R16 and R15 reported as not covered. `ROADMAP.md` plans
  `google-sheets-and-apps-script` in `business-apps`.

## [0.1.45] - 2026-12-02

### Fixed

- Facts the weekly freshness run found changed at their source (#169). Claude Code Review's
  result can now count toward approvals through a policy file; a project's cloud threads now
  load repository skills, with exceptions; `AnalysisLevel` defaults to the target framework's
  version, not always `latest`; Spring Framework 7.1 is released; OpenTelemetry logs are stable
  in Go, PHP and Rust; and py-spy, cachetools, lru-cache and anyhow have newer releases. Others
  kept their claim and gained a source that still carries the quote: PubMed's API, Microsoft's
  MSBuild reference, raw READMEs, and GMP's new address.

### Changed

- `skillcheck`'s list of sources checked by hand can name one page as well as a whole host, and
  now holds the publishers that answer every weekly run with 403: SAGE, ScienceDirect, SSRN,
  SciELO, AIS eLibrary, The Free Library, a university repository, Epicor's site, IEEE's DOIs
  and one OpenAI post.

## [0.1.44] - 2026-12-01

### Added

- `agent-engineering` gains `agent-harness`, from research R31 and R31b: step and spending
  limits in LangGraph and the Claude and OpenAI agent SDKs, gating the loop on an external check
  and how many repairs help, durable state, a person approving a step, and parallel agents.
- `agent-engineering` gains `multimodal-pipelines`, from research R32: speech to text and
  diarization, image limits and tokens for Claude, OpenAI and Gemini, OCR, frames and
  presentation-time timestamps from video, text-to-speech licenses, and media privacy.

## [0.1.43] - 2026-12-01

### Added

- `agent-engineering` gains `model-choice`, from research R31, R31b and R32: choosing a local or
  hosted model, what Anthropic, OpenAI, Google and Amazon keep and for how long, health-data
  agreements, open-weight licenses, sizing GPU memory, running Ollama, llama.cpp and vLLM
  safely, and routing between local and hosted.

## [0.1.42] - 2026-12-01

### Changed

- The standard is v0.52.2: dimension 8's rate of hallucinated package names takes its source's
  revision, 3.6% to 5.0% of package mentions (F172).

## [0.1.41] - 2026-11-30

### Added

- `security` gains `supply-chain-security`, from research R05, R21, R24 and R21b: adding a
  dependency and looking its version up, installs that fail on a stale lockfile in nine
  ecosystems, install scripts, source builds at a full commit, verifying an update's
  provenance, publishing, scanning, SBOMs, and what to do after a malicious version installs.

### Changed

- The standard is v0.52.1: OpenSSF Scorecard runs twenty checks, and its caveat cites a study
  of 145K npm packages that associates its practices with fewer vulnerabilities (F171).

## [0.1.40] - 2026-11-30

### Changed

- `actions-security` keeps the publish token in a job that only publishes, with `cache-mode:
  none`, and an untrusted trigger's cache read-only, from research R24 and the TanStack attack
  of May 2026. R24 is filed under `research/runs/`.
- The steward's release steps end with the private companion's pin pull request, since
  claude.ai reads that catalog and a release reaches no chat until the pin moves.

## [0.1.39] - 2026-11-30

### Added

- `business-apps` gains three modules, rebuilt from the owner's old `excel-master` and
  `epicor-bpm`, every topic of which was read and either rebuilt, dropped with its reason or
  moved, and from research R16 for SOLIDWORKS:
  - `excel-master`: workbooks written and read from code, with openpyxl or XlsxWriter, formulas
    that open correctly (the `_xlfn.` and `_xlpm.` prefixes, spilling, cached values), formula
    injection, validation, tables and names, dates and time zones, large files, and checking a
    recalculated copy;
  - `epicor-kinetic`: method, data and BAQ directives, custom code and Functions, BAQs, REST
    API v2 and its keys, and moving from ERP 10.2 to Kinetic, from public sources only;
  - `solidworks-automation`: the SOLIDWORKS API from a macro, an add-in or a program, with
    load errors, custom properties, configurations, drawings, flat patterns to DXF, STEP and
    PDF export, batch runs and releasing COM objects.

  The skill's description now names all four applications, and its rules ask each module to
  say which examples haven't run on a named release. Three Excel modules are planned:
  `excel-modeling`, `power-query-and-dax` and `office-scripts-and-add-ins`.

- `coding`'s `vba-coding` module, rebuilt from the owner's old `vba-coding` skill, every topic
  of which was read and either rebuilt, dropped with its reason or moved: one handler and one
  cleanup per entry point, saved and restored `Application` settings, arrays over cell loops,
  late and early binding, 64-bit `PtrSafe` and `LongPtr`, VBScript's removal and the built-in
  `RegExp`, blocked macros and trusted locations, DAO parameters, and when to choose Office
  Scripts, Python in Excel or PowerShell instead. Its examples are not yet run on a named
  Office build. `coding`'s description now names VBA.

## [0.1.38] - 2026-11-30

### Changed

- `house-style`'s shipped prose workflow and `prose-check` pin Vale v3.29.0, which finds nothing
  new in this repository's Markdown.

- A source on a host whose pages a script can't read, starting with the SOLIDWORKS API help,
  is checked by hand like a PDF, instead of failing every week.

### Added

- `skillcheck --project` checks a repository's own skills, in its `.claude/skills/`, by every
  rule but the catalog's, so a repository runs one command in CI with no finding expected. The
  reporting section and the rationale file are optional there; a section still holding the
  placeholder fails. It works alone or with `--due`, `--verify`, `--examples`, `--triggers` and
  `--tries`, and this repository's CI runs it on its own steward skill.
- A draft skill is marked `metadata: {status: "draft"}`. `skillcheck` names each draft in its
  summary without failing, and fails the word DRAFT in a description or title, and any other
  status. What ends a draft is in `docs/authoring-a-skill.md` and `pr-stewardship`.
- `skillcheck` warns of a script in a skill's `scripts/` that no file in the repository's
  `tests/` or `test/` names or imports. A warning fails nothing.
- `pr-stewardship`: a steward skill is checked in CI with `skillcheck --project`, its scripts
  tested in the repository's suite, and a draft marked in `metadata`. The steward template
  starts as a draft.

- Lessons from an AI-written compendium, each checked at its source, in four modules: a list
  passed with `shell=True` (`python-security`), a scanner gate that ignores the exit code
  (`test-gates`), token audience and passthrough for MCP servers (`secure-coding`), and a
  worktree for each parallel helper (`agent-context-files`). A planned `agent-harness` module
  holds the rest of its leads.

### Fixed

- `skillcheck --verify` no longer stops the whole run when a source's retry reaches a PDF; that
  quote is left to be checked by hand, as a PDF's always was.

## [0.1.37] - 2026-11-25

### Changed

- Every skill's description but the standard's now says to read it before answering any
  question about what it covers, not only before tasks, and each router opens by calling itself
  an index and naming the Read tool. In 716 trigger requests, module reads rose from 131 to 268
  of 443. `skill-builder` gives the new forms and the measurements.

### Added

- Lessons from a production web application's audit, as general rules in nine modules:
  `python-coding` keeps printed text alive when Windows redirects it to a file or pipe;
  `visual-theme` defines large text and keeps meaning through Windows contrast themes (forced
  colors); `html-coding` bounds every number in the page and on the server, keeps focus through
  a re-render and clears a sticky header with `scroll-padding-top`; `error-responses` reads an
  error body by its real shape, FastAPI's 422 list among them; `interface-patterns` writes a
  corrected value back to its field; `settings-and-options` confirms a save with wide effects;
  `usability-review` asks each count to say what it counts; `data-visualization` stamps a
  generated report or schedule with when it was made and when its data was loaded; and
  `configuration` keeps domain values out of code.
- `git-workflows` ships `scripts/pr_verdict.py`, which tells a session driving a pull request
  whether a commit's checks are green, and if not, why: failed, blocked by a required check
  that will never report, canceled, or pending, each with what to do, and an exit status for
  each. It reads the branch's rules and the commit's check and workflow runs from GitHub's REST
  API, and `--logs` prints every failing line of each failed job. `pr-stewardship` and the
  steward template name it as the mechanical half of a steward.

## [0.1.36] - 2026-11-24

### Added

- `business-apps`, a new skill, with its first module, `word-documents`: filling a Word template
  from code. It opens a `.dotx` as a new document, replaces text Word split across runs, turns
  `DATE` and `FILENAME` fields into text, writes the table of contents, restarts lettered lists,
  and keeps a change record's earlier rows, with each example tried on real templates.
- R16 and R16b filed; R16b asked the Word question R16 didn't reach.

## [0.1.35] - 2026-11-18

### Changed

- Every link names the repository's address in the company's organization, where it moved:
  the catalog, the README, each skill's section on reporting a problem, the standard's version
  check, the house style's Vale package, the security-report link, and `skillcheck`'s user
  agent. The cloud hook downloads from there. The company's name is no longer withheld.
- The README's section for an organization leads with claude.ai's organization sync from a
  private copy, which reaches every surface, and keeps managed settings for Claude Code alone.
- Older records and lessons no longer describe an audited project's domain, and the `bash-coding`
  module's example uses CSV files.

## [0.1.34] - 2026-11-18

### Fixed

- Installing a plugin copies about 2 MB, where it copied 692 MB. Each plugin's source was the
  repository's root, so every install copied the whole root, and Claude Code also installed the
  root's npm tools there: Claude Code itself, which only this repository's checks use. Both
  plugins now take their skills from `skills/`. `skillcheck`'s catalog check reads either
  layout, and fails a plugin sourced at a root that holds a `package.json` and a lockfile.

### Added

- The README says how an organization installs both plugins for every member, with managed
  settings, and why claude.ai's organization sync can't take this public repository.

## [0.1.33] - 2026-11-18

### Fixed

- The cloud hook installs releases again. It knew this repository by its name, and the
  repository moved to another owner, so the hook refused 0.1.32, whose signature names the new
  owner, and a new cloud session started with no skills. It now knows the repository by the ID
  GitHub gives it, which a move or rename keeps, and checks that ID on the signing certificate.
  An environment set up from 0.1.32 or earlier needs its setup script replaced with this
  release's `cloud-setup.sh`.

## [0.1.32] - 2026-11-17

### Changed

- The standard is v0.52.0: where a run's report is kept follows who owns the audited repository,
  and a personal project's findings never go into a company's report repository.
  `usability-review` and the steward say the same.

## [0.1.31] - 2026-11-16

### Added

- `skillcheck --due` also counts a fact due when its own words date an end of support, such as
  "ended on 2026-11-10" or "LTS to 2028-11-14", that falls within six months or has passed since
  the fact was checked, so the weekly Freshness issue names a runtime or dependency nearing its
  end of life.
- An issue form, *A problem with a skill*, whose fields match the report every skill drafts.
- `house-style` gains `markdown-format`: headings, wrapping, lists, code blocks, tables, links,
  file names and a README's sections, split from `writing-style`.
- `writing-style` says how strong a claim's verb may be, what it names and what an absence
  means, and how to write steps for a reader who isn't a programmer.
- `c-build` probes argument shapes as an axis of their own.
- `testing` gains `test-strategy`: the mix of tests by size and scope, a command-line
  program's tests, test data and factories, finding what no test covers, skipped tests, and
  metamorphic and differential testing.
- `skillcheck`'s `citations` check fails a commit that `docs/decisions.md`, `CHANGELOG.md` or
  `ROADMAP.md` cites and `HEAD` doesn't reach, as a squash or rebase-merge leaves a branch's
  commits, and a hash there that names no commit unless `.github/foreign-hashes.txt` lists it.
  In a shallow clone it checks nothing and says so in the summary line.
- `project-bootstrap-and-audit` checks which copy is running, against a hash of its files, and
  carries the run report's skeleton and schema, with a script that checks a report against it.
- Before each release, a session runs mutation testing on `src/skillcheck/core/` and kills or
  records each mutant that survives; the README's *Releasing* list says so.

### Changed

- Dependencies brought up together, each past the three-day wait: uv 0.13.8 in every workflow,
  the `uv_build` floor 0.13.8, Vale 3.27.0 (with `house-style`'s shipped workflow and its
  facts), ruff 0.17.5, coverage 7.17.3 and Claude Code 2.1.325. This replaces #123 and #147.
- `writing-style` now covers what prose says, and `prose-check` is shorter: its spelling
  patterns are in `writing-style`, and the heading-colon fact in `markdown-format`.
- `testing-patterns` no longer holds the strategy note that waited for R06c, and `test-oracles`,
  `acceptance-runs`, `flaky-tests` and `test-gates` send strategy questions to `test-strategy`.
- `ROADMAP.md`'s applied findings, its lessons taken in and the front door's settled choices, and
  `docs/decisions.md`'s entries before 2026-10-16 and its release-only entries, moved verbatim to
  the `archive` branch under `2026-11-16/`. `docs/archive.md` indexes them, and
  `docs/decisions.md` ends with the standing decisions they hold.
- The README's runbook for withdrawing a bad skill is now `docs/withdrawing-a-skill.md`, linked
  from the README's Operations section.
- The README and the withdrawal runbook say what reaches Claude Code plugin installs: the merge
  that changes the catalog's version, not the release.
- A test runs ShellCheck on every tracked shell script.
- `error-responses` says what FastAPI, Express and Go send when a request fails, and
  `logging-libraries` what Serilog and Rust's `tracing` offer for trace IDs and redaction, each
  from the project's own documentation, where both said "not checked".
- `git-workflows` sends release questions to `releases-and-versions` and
  `versioning-and-releases` rather than answering them in its top-level rules, names changelogs
  and backports in its description, and asks for a module to be read whole.
- The standard is v0.49.2: *Language toolchains* says PowerShell 7.4 and 7.5 and .NET 8 and 9
  ended on 2026-11-10, and names .NET 11, an STS, beside 10, the LTS for new work.
- `testing-patterns` gives *Software Engineering at Google*'s advice to measure coverage from
  small tests only as rule 2's trade-off: what coverage inflation is, what each choice costs,
  and when counting small tests alone is the better choice.
- The standard is v0.50.0: dimension 8 judges a dependency by the tree it brings, checks a new
  name exists on its registry, rates an unused dependency `OVER` and an unsupported runtime
  `GAP`, and offers a package manager's age gate, with npm's, uv's and pnpm's recorded.
- The standard is v0.51.0: piece 1 of its rebuild moves the procedure into the skill's
  `SKILL.md`, and the standing rules, vocabularies, environment, assumptions and limitations and
  conformance self-check into references of their own, with a new one on other tools. Nothing
  moved changes meaning.
- The release's `KICKSTART.md` carries the skill's procedure and references before the standard
  file.
- `skillcheck`'s tests hold each finding's file, rule and words, and plant the cases mutation
  testing showed untested; 61 more tests, 799 in all.

### Fixed

- `skillcheck`'s `times` check no longer stops with a traceback on a Markdown file holding a byte
  that isn't UTF-8; it reads the rest of the file.
- Fourteen modules no longer call shipped skills and modules planned, and modules that name a
  module still to come now say it's planned.
- Skills and modules that named each other wrongly now agree: a tracked quarantine of a flaky
  test is `testing`'s `flaky-tests`, a configuration schema is `config-formats`', where an error
  appears on screen is `interface-patterns`', and an agent's context file is
  `agent-engineering`'s. The `coding`, `git-workflows`, `operations` and
  `optimization-and-scheduling` descriptions name what their modules cover.
- The README, CONTRIBUTING, AGENTS.md, ROADMAP.md, the research index and the unrun prompts
  agree with the skills and records as they stand.

## [0.1.30] - 2026-11-16

### Added

- `visual-design`, a new skill: `visual-theme` (design tokens in the DTCG format, dark mode as a
  second value set, OKLCH, WCAG contrast thresholds, font fallbacks) and `data-visualization`
  (never color alone, color-blind-safe palettes, a chart's takeaway in words, charting libraries
  and how active each is).
- `user-experience` gains `interface-patterns` (each platform's design language and toolkit,
  layout by window width, forms, loading and empty states), `command-line-interfaces` (POSIX and
  GNU syntax, output for people and scripts, NO_COLOR, argument parsers) and `feedback-loop`
  (in-app reports, issue forms, crash symbols, consented usage data, triage, interfaces built to
  change).
- `coding` gains `caching`, `benchmarking` (split from `performance-and-concurrency`),
  `logging-libraries` (split from `logging-and-observability`) and `error-responses` (split from
  `error-handling`).
- `human-factors` gains `cognitive-task-analysis`; `optimization-and-scheduling` gains
  `rosters-and-replanning`.
- The research R07d, R07e, R20, R23c, R28c, R29 and R30 is filed with its checks.

### Changed

- `logging-and-observability`: personal data in logs, retention with a floor and a ceiling, and
  sampling that keeps errors; Logback 1.6.7.
- `performance-and-concurrency`: data-structure defaults, Go's `context`, free threading in
  Python libraries.
- `error-handling`: causes in Java, PHP, Ruby and Rust, and bulkheads.
- `human-factors`: cross-cultural evidence and the difference between a screen change and a
  whole-system replacement; `plan-checking`: which benchmark sets may be copied.
- `gui-testing`: Playwright 1.65.

## [0.1.29] - 2026-11-11

### Added

- `coding` gains `logging-and-observability` (structured records, trace IDs, what to keep out of
  logs, logging libraries, SLOs and alerts) and `performance-and-concurrency` (profiling first,
  flame graphs, benchmark harnesses, task ownership, cancellation and race detectors).
- `human-factors` gains `studying-work`: finding what a step is for by watching and asking at
  the work, goals and plans, and the traps that bend a study.
- `optimization-and-scheduling` gains `plan-checking`, split from its first module: checking
  what a solver returns, reproducible CP-SAT tests and published instances as expected answers.
- The research R07b, R07c, R23b and R28b is filed with its checks.

### Changed

- `optimization-and-scheduling`: CP-SAT has no lexicographic API; Gurobi's licenses in
  containers; Timefold's Python solver is discontinued; Kingman's formula attributed correctly.
- `human-factors`: no field study found shows that training or phasing shortens the dip after a
  tool change, so the module no longer implies it.
- `coding`, `operations` and `security` no longer call `logging-and-observability` or
  `input-handling` planned.

## [0.1.28] - 2026-11-11

### Added

- `human-factors`, a new skill: what a habit, workaround or familiar tool in people's work is
  for before a redesign, an automation or an optimization removes it, and the rule that keeps
  facts apart from preferences.
- `optimization-and-scheduling`, a new skill: solvers, schedules, rosters and lead-time quotes,
  with every plan checked independently of the solver and the people in it modeled.
- `coding` gains `error-handling`; `operations` gains `log-analysis`.
- The research R07, R23 and R28 is filed with its checks.

### Changed

- `csharp-coding`: .NET 11 is released (STS), no longer a release candidate.

## [0.1.27] - 2026-11-11

### Added

- `testing` gains `acceptance-runs`: unattended acceptance runs on real hardware (a health
  check before the run, a device lost mid-run kept apart from a product failure, the evidence a
  run keeps) and fault injection for ordinary programs on Linux, macOS and Windows.
- The research R06c (hardware acceptance runs, fault injection, test strategy) is filed with its
  checks.

## [0.1.26] - 2026-11-11

### Added

- `testing` gains `testing-patterns` (coverage, doubles, contract tests, runner settings that
  fail open, frameworks per language) and `agent-written-tests` (tests an AI agent writes or
  changes).
- `operations`, a new skill: `windows-admin`, `linux`, `docker-containers` and
  `networking-security`.
- `git-workflows` gains `ci-cd` (environments, OIDC, promotion, rollback) and
  `versioning-and-releases` (release notes, support windows, advisories).
- `coding` gains five modules: `code-style`, `types`, `input-handling`, `configuration` and
  `config-formats`.
- `house-style`'s `documentation`: the four kinds of page, reference generated from code, docs
  checked in CI, diagrams as text, docs sites, and splitting long documents.
- `testing`, a new skill: `test-gates` proves a test, gate, checker or grader can fail;
  `test-oracles` covers what a result is checked against and scoring by the worst case;
  `flaky-tests` covers tests that pass and fail on the same code. `ci-workflows`' gate cases
  moved to `test-gates`.
- `agent-engineering`, a new skill: `review-loops` (agent sessions reviewing each other's work,
  closing rounds on evidence, holding the turn by a compare-and-set), `agent-context-files`,
  `ai-agent-security` and `skill-builder`.
- `user-experience`, a new skill: `usability-review`, `windows-and-dialogs`,
  `settings-and-options` and `gui-testing`.
- `security`, a new skill, with `secure-coding`; and `architecture`, a new skill, with
  `repo-structure`.

### Changed

- The standard is v0.49.1: turn rules for two repositories reviewing each other, and secrets
  from the environment or a secret store, preferring one the platform mounts.
- `house-style`'s Vale rule for sentence-case headings accepts AI, GUI, HTML, KDE, MCP,
  OIDC, TODO, URL and XML, as it accepts JSON, SQL and YAML, and system names such as
  SELinux, systemd, WireGuard, Group Policy and AD CS.
- `git-workflows`' `pr-stewardship` records a lifted hold where the hold was, names who tends
  bots' pull requests, and adds four mistakes; `releases-and-versions` checks what consumers
  install and reads what a failed publish made before retrying.
- Dependencies brought up together, each past the three-day wait: ruff 0.17.4, coverage 7.17.2,
  zizmor 1.32.0, Claude Code 2.1.319 and the `uv_build` floor 0.13.6.

### Fixed

- Two facts the full source check found stale: Git's current release is 2.56.1, and .NET 8
  and 9 reached end of support on 2026-11-10.
- `skillcheck`'s hidden-character scan, and the cloud install hook's copy of it, cover
  variation selectors, which can carry a hidden instruction; it found one in a filed report.
- `skillcheck`'s `test-data` rule no longer reads a permission level, as in a workflow's
  `id-token: write`, as a secret's value.
- `skillcheck --verify` leaves a quote whose only source is a PDF to be checked by hand,
  rather than reading the PDF's bytes as text and reporting the quote gone.
- `coding`: two facts whose sources reworded them, found by the weekly freshness run. ESLint's
  support page now gives v9's end of life, still 2026-08-06, in its table; OWASP now says
  "dynamic data values" and names the allow-list for table and column names.

## [0.1.25] - 2026-11-03

### Fixed

- `skillcheck` leaves out agents' worktrees under `.claude/worktrees/`, counts a file a merge
  left unresolved once in the dependency map, and no longer flags an ISO offset as a time.

### Changed

- `git-workflows`' `ci-speed` times a release's run as well as a pull request's, as standard
  v0.49.0's dimension 6 asks.
- Standard v0.49.0, nine changes the owner approved on 2026-11-03. Dimension 10 asks where a
  repository keeps what's finished but worth keeping, with an auxiliary branch for records and
  archives. Dimension 6 rates how long CI and a release's tests take, by `ci-speed`, and asks
  for a steward skill where agent sessions drive pull requests, by `pr-stewardship`; the starter
  CI cancels superseded pull request runs. Six fixes from the audits of 2026-10-27: a rule for an
  unattended run given no answers, a requested report form, the `curl` form without `gh`,
  zizmor's cooldown finding, a bare-name `skillOverrides` key, and a finished plan file's status.

- `git-workflows`' `ci-workflows`: proving a gate now includes a check that ran and failed, and
  the audit asks whether each gate has ever been seen to fail.
- `git-workflows`' `pr-stewardship` links a template file for the steward skill,
  `assets/steward/SKILL.md.template`, where it held the skeleton inline, leaving the module room
  under the size limit.
- Dependencies brought up together, each past the three-day wait: ruff 0.17.3, pytest 9.2.0,
  coverage 7.17.0, the `uv_build` floor 0.13.5, Claude Code 2.1.310, `astral-sh/setup-uv`
  v10.3.3, Vale v3.26.0 and CI's Node.js 26, now an LTS line. `house-style`'s `prose-check`
  names the Vale it installs, and the two shipped example workflows carry the same pins.
- `git-workflows`' `action-pinning`: workflow dependency lockfiles are generally available from
  2026-10-28, on Free plans too. For a workflow onboarded to one, GitHub calls the lockfile
  better than SHA pins, so the module now offers either, where it kept SHA pins until general
  availability.

### Added

- An `archive` branch for finished work kept off `main`, and `docs/archive.md`, which says what
  this repository keeps where and lists the branch's contents.
- This repository's own steward skill, `.claude/skills/steward/SKILL.md`, and a `hold` check
  that fails while a pull request carries the `hold` label.
- `git-workflows`' `pr-stewardship` module: the framework for a repository's own steward skill,
  the file at `.claude/skills/steward/SKILL.md` that tells agent sessions when to merge or hold a
  pull request, what to do about red or stalled CI, how to answer review, what an owner's hold
  covers and what to report. It gives a skeleton to copy and the audit's checks; each
  repository writes and owns its file.
- 24 tests for the `times` check and the hidden and control characters, each killing a mutant
  the tests missed, found by mutation testing `core/times.py` and `core/text.py`.

## [0.1.24] - 2026-10-27

### Added

- C in the `coding` skill, in three modules, from research run R12 with each claim checked at
  its source:
  - `c-coding`: the standard to target and how compilers' defaults differ, undefined behavior,
    ownership and copying a library's structs, bounds at every write, checked writes, test exit
    codes, and porting to C17 or C23;
  - `c-build`: building and checking with Meson: its options and version floor, the CI warning
    gate, hardening flags, sanitizers and Valgrind that really fail a test, analyzers, fuzzing;
  - `c-security`: C handling outside data: strings and buffers, format strings, overflow in sizes
    and counts, file names from outside data, running programs, temporary files, escaping
    output, and secrets in `argv`.
- `skillcheck --examples` compiles a `c` block with Clang, warnings as errors, never linking or
  running it, at C17 unless the fence names another standard (`c std=c23`).

### Changed

- `coding`'s C modules take in what their first audit, of a C program built with Meson, found
  wrong or missing in them, each claim checked first:
  - `c-coding`: newer headers compile silently under an older standard, so search for them; an
    allocations row; shallow copies searched in every file; appends after a capped loop; a
    flush's status replacing the first error; a test unprobed in any of its checks; a `tmpfs`
    where `/dev/full` can't be named;
  - `c-build`: which `-Werror=` flags may ship; a gate in `meson test` reads the project's build
    root; rows for Valgrind, threads and static analysis;
  - `c-security`: `strtol` with `end` unchecked, rated by what the number reaches; C17's
    overflow check; names the program builds; a response's size cap; HTTPS checked before it's
    prescribed. Its fact summaries are shorter, to stay under the size limit.
- `coding`, `git-workflows` and `house-style` take in what two audits of real repositories found
  wrong or missing in them, each claim checked first:
  - `coding`:
    - names git's `-z` for file names;
    - covers `subprocess` text mode in the encoding rule;
    - treats `["sh", "-c", …]` as a shell;
    - grades unguarded deletes by risk;
    - runs ShellCheck through `shellcheck-py` where it can't be installed;
    - allows a whole-directory ignore only for a rule that flags calls even when they're safe,
      where no outside input reaches, with a dated comment.
  - `git-workflows`:
    - its commit-subject workflow and hook take a grammar, `area` or `conventional`;
    - `ci-workflows` and `ci-speed` agree on when CI runs;
    - four rules gain audit rows;
    - a Dependabot cooldown is read against GitHub's default;
    - a release named by commit in a pinned manifest needs no tag.
  - `house-style`:
    - commit subjects follow the grammar a repository records;
    - an existing oldest-first record keeps its order;
    - the shipped Vale style skips quoted text within a paragraph;
    - the wrap check is a tested script that skips tables, code and URLs' length.

### Fixed

- This repository's own Vale setting for skill modules let a quote run on past a blank line and
  hid a heading that broke the style; it's gone, and "SQL" is allowed in headings.

## [0.1.23] - 2026-10-26

### Changed

- Each of `coding`'s six language modules is split in two, a language module and a security
  module (`python-security`, `javascript-security`, `web-security`, `csharp-security`,
  `powershell-security`, `bash-security`), so that no file passes 15,000 characters.
  claude.ai's file viewer drops the middle of a file over 16,000, which cut the Mistakes, Audit
  and Why sections out of the larger modules. No rule, mistake, audit check or example was
  lost.
- Three `git-workflows` modules are split the same way, each into itself and a new module:
  `branches-and-merging` and `rebasing-and-recovery`, `ci-workflows` and `ci-speed`, and
  `actions-security` and `action-pinning`. `commits-and-pull-requests`,
  `releases-and-versions` and house-style's `writing-style` are trimmed. Every module is now
  under 15,000 characters.
- `skillcheck`'s `modules` rule fails a module over 16,000 characters, past which claude.ai
  drops its middle.

### Fixed

- `skillcheck --verify` tries an unreadable source a second time, and when a quote isn't found
  while another of the fact's sources couldn't be read, it says so instead of calling the quote
  gone. The PowerShell Gallery's 404s, about one request in three, had made a current fact look
  stale.
- `csharp-security` says the SQL and type-handling analyzers, CA2100 and CA2326, are off by
  default in .NET 10, even at `latest-Recommended`, and how to turn them on. The old module
  implied they ran.

## [0.1.22] - 2026-10-26

### Added

- The `coding` skill, in the `engineering` plugin: a ten-point contract every code change meets,
  then six modules, `python-coding`, `javascript-coding`, `html-coding`, `csharp-coding`,
  `powershell-scripts` and `bash-coding`. Each holds rules, common mistakes, review checks, the
  reasons for each, and dated facts checked at primary sources. It replaces the owner's six old
  language skills of those names, which the owner deleted from claude.ai on 2026-10-26.

### Changed

- The README, the authoring review and the roadmap say what happens: claude.ai's plugin sync
  reads `main`, so merging, not releasing, ships a change there. Old copies are deleted before
  the merge, and the owner's claude.ai tries follow it.

## [0.1.21] - 2026-10-26

### Changed

- Standard v0.48.2: *Language toolchains* is current to 2026-10, with the end-of-support dates
  of PowerShell 7.4 and 7.5 and .NET 8 and 9, Pester 6, Node 26 and Rust 1.99.

### Security

- Each release carries `attestation.sigstore.json`, a Sigstore-signed build provenance
  attestation for every file, made in a job of its own that runs none of the build's
  dependencies. The release page job checks the signature with `gh attestation verify` before it
  publishes, and the page says how to check a file.
- The cloud install hook installs a release only when its attestation names the archive's
  SHA-256 and this repository's release workflow, checks the signature with `gh` where `gh` is
  installed, and says when it couldn't. It refuses a release older than the one it installed.
  Environments set up before this release keep their older hook until the setup lines are
  replaced.

## [0.1.20] - 2026-10-26

### Changed

- The build backend's floor is `uv_build` 0.13.1, from Dependabot's pull request #74.

### Fixed

- `skillcheck --verify` and `--outdated` report a source whose transfer was cut short as
  unreadable, instead of ending the run: `http.client.IncompleteRead` isn't an `OSError`, as
  the code had assumed. Repositories that run `--outdated` weekly should take this release.
- `actions-security` gives 2 December 2026 for GitHub's default `pull_request_target` rule,
  moved from 2 November by GitHub's note of 2026-10-21, which `--verify` caught.

### Security

- CI, the freshness check and the release run uv 0.13.5, up from 0.13.1. uv 0.13.4 fixed
  GHSA-hq85-5cpj-mr62, a root certificate authority whose intermediate on the Web PKI was
  compromised, and said to upgrade right away. Research R09 of 2026-10-26 surfaced it.
- The hidden-character rule also scans every file at the root, `src/`, `tests/`, `docs/` and
  `.github/`, where a Trojan Source edit shows a reviewer one thing and runs another. Three tests
  held the characters they plant literally; they now spell them as escapes.
- The cloud install hook refuses a release whose files carry a hidden character, and names an
  archive entry escaped.
- Text from outside the repository is printed with its control and hidden characters spelled
  out: a server's error in `--verify`, which the weekly freshness issue posts, and what Claude
  Code sends back to `--triggers`.

## [0.1.19] - 2026-10-21

### Added

- `skillcheck --examples` runs every code block in the skills under its language's own tool:
  Python compiled, JSON, YAML, TOML and INI parsed, shell through `bash -n` and ShellCheck, and
  PowerShell through its parser. CI runs it. A block wrong on purpose is skipped by a comment
  that gives the reason, and a missing tool fails the run.
- `skillcheck --triggers [NAME ...]` asks Claude Code each trigger evaluation in a scratch
  project and names each request that missed its skill or module; it runs by hand, since each
  request is a model call. `--tries [NAME ...]` writes the list to try by hand on claude.ai.
- Three rules on what the text says, with every `skillcheck .`:
  - `test-data`: emails, IPv4 addresses and secret values in skills and tests use the reserved
    examples (`example.com`, RFC 5737, `CHANGEME`), and a real credential's prefix fails;
  - `content-safety`: no fetch-and-run command, and no text steering an agent against its
    user, in what agents read;
  - `private-name`: no file names what the repository withholds, listed only by SHA-256, with
    `skillcheck --hash-name NAME` to add one.

### Changed

- Standard v0.48.1: a first audit also asks whether the local time or the UTC stamp comes first.
- `skillcheck --time` gives the local time first, with the UTC stamp beside it:
  `8:55 PM EDT, Fri Oct 16 (2026-10-17 00:55 UTC)`. The `times` check accepts the stamp on
  either side of a local time on its line. The owner chose the order to match their other
  projects; every record stays in UTC.

### Fixed

- `skillcheck --outdated` reads the `name==version` pins in a `requirements*.lock` or
  `requirements*.txt` at the root, which it skipped before.
- It also reads an action pinned to a tag such as `@v7`. Such a pin is current while the newest
  release is a 7.x, and the report names it as a moving tag, not a commit. Before, it read
  `@v7` as naming no version.
- The workflows' `uses:` lines are read one line at a time, so a comment on the next line is no
  longer taken for the action's version. The dependency map reads them the same way.
- `skillcheck --outdated` asks each registry address once a run, so two pins of one runtime
  can no longer get different answers when one lookup times out.

## [0.1.18] - 2026-10-20

### Added

- `skillcheck --outdated` names each dependency behind its newest release, once that release has
  been out three days. It covers the lockfiles, the GitHub Actions, the tool and runtime
  versions the workflows name, `.python-version`, and the ranges in `pyproject.toml`, and runs
  on any repository's path. The weekly Freshness workflow runs it and keeps one issue open
  while anything is behind.
- `skillcheck --time STAMP [ZONE]` gives a time as its UTC stamp and, worked out from it, the
  zone's local time. The `times` check fails Markdown that writes a time without its zone.
- The house style stamps times in UTC, with any local time derived from the stamp.

### Changed

- Dependencies, each the newest release at least three days old: Python 3.15, uv 0.13.1 in CI,
  Claude Code 2.1.302, ruff 0.17.1, zizmor 1.31.1, coverage 7.16.2, pluggy 1.7.0 and
  iniconfig 2.3.1.
- `git-workflows` takes in six lessons from a two-repository review loop's rounds 34 and 35:
  three in `ci-workflows`, two in `releases-and-versions` and one in `commits-and-pull-requests`.
- The house style keeps the zone of a time copied from a source, and `ROADMAP.md` holds four
  lessons from an audit against a reference tool, as L41 to L44.
- Standard v0.48.0: UTC is the stamp of every time a run writes, and a first audit asks the time
  zone and clock the human reads times in.

## [0.1.17] - 2026-10-17

### Added

- Every skill ends with a section saying what to do when a person reports a problem with it:
  answer first, say in a sentence whether the fault looks like the skill's and why, and draft a
  full report to paste as an issue when it is. `skillcheck` holds every skill to the shared
  text, and `skillcheck --new` writes it.
- `CONTRIBUTING.md`: what the skills can and can't do, how to use and test them, how to report
  a problem, and how to send a change.
- Skills made of modules. A skill's `SKILL.md` routes to modules, one self-contained file each,
  and `skillcheck` checks every router, module, module's trigger tests and roadmap row.
  `skillcheck --new-module MODULE SKILL` adds a module, and `skillcheck --move MODULE SKILL`
  gives one a new home skill, updating both routers and the roadmap and recording the move in
  `docs/module-moves.md`.

### Changed

- Dependencies: Claude Code 2.1.296, ruff 0.17.0, `uv_build` 0.13, `setup-uv` v10.3.0,
  `setup-node` v7.1.0, `upload-artifact` v7.0.2 and `download-artifact` v8.0.2.
- `git-workflows` is made of eight modules, and `house-style` of two, each holding its rules,
  mistakes, audit checks, reasons, facts and sources. The skills' names, descriptions and
  assets are unchanged.
- A module may name any fact the repository defines, not only its own.
- `skillcheck` holds each `SKILL.md` to 20,000 characters, the size Anthropic gives for the
  file read when a skill is triggered, on claude.ai as in Claude Code.
- `skillcheck --new` writes a skill made of modules. The listing budget is room for 20 skills,
  not 100, and a fact's ID is unique across the repository.

- The skill exclusion list says `canvas-design` is kept on claude.ai.

## [0.1.16] - 2026-10-16

### Changed

- Standard v0.47.0: the toolchain table names Python 3.15; Phase 0 continues without a
  repository when setting up something new before it exists, writing nothing until it does;
  and dimension 6 rates dangerous workflow triggers and template injection.

## [0.1.15] - 2026-10-16

### Added

- Skills reach Claude Code's cloud sessions with no upload. Each release carries
  `skills.zip`, every skill with a manifest, and `cloud-setup.sh`, lines for an environment's
  setup script. They install a hook that copies the newest release's skills into
  `~/.claude/skills` as each session starts or resumes, replaces only its own copies, keeps
  them when a download fails, and tells the session when claude.ai still holds an old copy.
- The `own-copies` rule fails settings here that set `skillOverrides` without turning off
  every skill under `skills/`, so a session here never loads an installed copy beside the
  files being edited.

### Changed

- `house-style` is off in this repository's sessions, as the other two skills already were.
- Rebuilding a skill: before the release that ships it, the owner deletes the old claude.ai
  copy and turns off what depends on it.

## [0.1.14] - 2026-10-15

### Added

- Standard v0.46.0: a person's acceptance run goes between review rounds, on the released
  pair, and one side files its result and opens the next round. An audit of two repositories
  in a review loop proposes this order to both.

## [0.1.13] - 2026-10-15

### Added

- `skillcheck --new <name>` writes a new skill's starting files in the authoring guide's shape,
  and the `placeholder` rule fails a skill that still holds an unfinished part.
- Standard v0.45.0: a run proposes the owner's skill exclusion list,
  `skills/project-bootstrap-and-audit/assets/skill-overrides.json`, as `skillOverrides` in a
  repository's `.claude/settings.json`. The `exclusions` rule checks the list, and that this
  repository applies it.
- The `listing` rule caps each skill's description at 250 characters, and holds all the
  skills' listing to room for 100 skills in Claude Code.

### Changed

- The three skills' descriptions are shortened to fit the cap: `git-workflows` from 1,015
  characters to 227, `house-style` from 780 to 218, and `project-bootstrap-and-audit` from 446
  to 217.
- The authoring guide says skills are built for Claude Code first and work on claude.ai too,
  with extra effort where it takes some, and the owner tries each one there before it ships.

## [0.1.12] - 2026-10-15

### Fixed

- The dependency map counted the Python files before the evidence verifier and its tests were
  added, so the release workflow refused 0.1.11's files. 0.1.12 is 0.1.11 with the map fixed.
  The `v0.1.11` tag stays, with no release.

## [0.1.11] - 2026-10-15

### Added

- `project-bootstrap-and-audit` ships `scripts/verify_evidence.py`, which checks a repository's
  evidence branch and manifest in a local copy: an orphan root, a linear branch, no tag, no
  shared history, the move commit's pinned identity and instant, and every manifest row's file,
  size, SHA-256 and source. It exits 2 when it couldn't check, never 0.

### Changed

- CI and the prose check run on a push to `main` only. A branch with a pull request ran each
  twice, once for the push and once for the pull request.
- The house-style skill's prose workflow does the same, with a note to name another default
  branch where it isn't `main`.
- `git-workflows` takes in a round of review between two live repositories: paths read with
  `-z`, a push only after a green result, every test that names an edited file, pinned and
  cached source builds, timing tests and timeout headroom, checks proven against every value
  they read, and two new dated facts, `quotepath` and `job-log-redirect`.
- `ROADMAP.md` holds the approved plan for porting the owner's claude.ai skills, and lesson L30.
- `CLAUDE.md` names the three retired synced skills that sessions here don't use.
- The standard is v0.44.0, with nine changes the owner approved on 2026-10-15: how to find an
  evidence move's readers, build the move so it can be rebuilt, remove and cite evidence,
  file and redact new evidence, and fetch it without making a clone shallow; a check proves
  every value its input states; and three practices for review loops between repositories.

## [0.1.10] - 2026-10-13

### Added

- `skillcheck` holds `AGENTS.md` and `CLAUDE.md` to 300 lines and 32 KiB each, as standard
  v0.43.0 asks of every repository from T2.

### Changed

- The standard is v0.43.0, with twenty-three changes the owner approved on 2026-10-13:
  - **gates and evidence:** a fix is followed by a sweep for its shape, made a test; a hook
    that blocks a tool call is a gate and fails closed; `grep -q` reads a here-string under
    `pipefail`; evidence names the build it ran on; a "done" field comes from what was done;
    a fact copied by hand is deleted, not policed; the context file's budget is enforced; and
    committed logs have home-folder paths replaced with `~`;
  - **other repositories:** matching hashes don't prove a shared file right; close conditions
    state what must be true; a release never waits for a review round; a rule overridden two
    rounds running goes up for amendment;
  - **the run's own habits:** gates after a failed locked install say what they ran on; a
    decline's premise is checked; the owner gets one thing to paste or run; an unfilled
    placeholder is asked about at once; an owner's hold on pushing wins over a stop hook; a
    progress line at each phase; a process is stopped by its ID, and each scratch copy gets
    a new folder;
  - **templates and facts:** the starter checkout drops its credentials; the README template
    has Operations and Security; a CI job stuck at its locked install is rated in dimension 2;
    workflow dependency lockfiles now rank above SHA pins, while they're in preview.

## [0.1.9] - 2026-10-12

### Added

- The roadmap gains the `review-loops` skill, planned, with what two live repositories' review
  loop learned over 31 rounds. It also gains 25 lessons for planned skills, L5 to L29, and
  eighteen proposed changes to the standard, F120 to F137, which wait for the owner's approval.
- `git-workflows` covers personal information in history, from a live rewrite:
  - count every copy before choosing the scope;
  - rewrite only the metadata where that's enough;
  - commit an old-to-new map, so cited commits still resolve;
  - rehearse on a mirror, with the full test suite;
  - hand the owner one checked script to run;
  - warn of the side effects, and refresh every clone afterward.

### Changed

- `git-workflows` names workflow dependency lockfiles, in public preview, as stronger than SHA
  pins, and keeps SHA pins as the rule until lockfiles are generally available.
- `git-workflows`' default-branch ruleset template allows merge commits only, so the strategy
  holds even if the repository's setting is changed.

### Fixed

- `git-workflows`' fact on SHA pins quoted a sentence GitHub has since removed.
- `git-workflows`' release workflow, and this repository's copy of it, refuses a release whose
  changelog section has no entries, or whose `[Unreleased]` section still has some. It had
  checked only that the section's heading existed, and a live repository once released with six
  entries left under `[Unreleased]`.

## [0.1.8] - 2026-10-12

### Changed

- The standard is v0.42.0. It adds one rule, F119, which the owner asked for: generated
  evidence, the logs, captures and reports a project's runs keep adding, lives on an orphan
  `evidence` branch that's never tagged. The default branch keeps a manifest of it, and a
  SessionStart hook keeps sessions from fetching the branch. Dimension 3 rates such evidence on
  the default branch `GAP`. A review loop's laps stay where their protocol keeps them.

## [0.1.7] - 2026-10-05

### Changed

- The standard is v0.41.0. It applies the thirty-four fixes, F81 to F114, that the owner
  approved on 2026-10-05, in groups, each reviewed cold:
  - eight on tests that report more than they ran, such as a suite that writes its report as
    its last act, with CI failing without it;
  - eleven on CI and the context file, such as a timeout on every job, and a committed
    SessionStart hook for what sessions need;
  - six on releases and other repositories, one on the run's own habits, two corrected facts,
    and five from the parity runs of v0.40.0;
  - the platform settings, which move from the kickstart file into the standard.
- The standard follows the house style: sentence-case headings, American spelling and no
  filler. The prose check covers it, apart from the past entries in its version history.

### Fixed

- Security updates stay ungrouped, as the standard's dimension 8 says. Release 0.1.5's
  kickstart file said to group them, for each repository and for new ones on the account.

## [0.1.6] - 2026-10-05

### Added

- The `house-style` skill, in the `engineering` plugin: one style for prose and Markdown in
  every repository. Its thirteen rules cover the answer first, plain words, no filler, checked
  facts, American spelling, sentence-case headings, wrapped lines and the same README sections,
  each with its reasons and what other guides do.
- HouseStyle, a Vale style that checks three of the rules: the filler words, sentence-case
  headings and American spelling. Each release carries it as `HouseStyle.zip`, for a
  repository's `.vale.ini` to name by URL. The skill ships a CI job that installs Vale, proves
  the style catches each kind of mistake, then checks every tracked Markdown file.
- The kickstart file has a session write in the house style, and propose its check where a
  repository has none.

### Changed

- Commit subjects here read "area: summary", and a check fails any pull request whose commits
  don't, with merge commits and reverts allowed. Dependabot's subjects carry a `deps:` prefix,
  so they pass.
- This repository's prose follows the house style, and CI checks it with the same job. Its
  text, `skillcheck`'s messages and the dependency map use American spelling, apart from
  quotes, names and past entries in its records.

## [0.1.5] - 2026-10-05

### Added

- The kickstart file lists the person's account settings in full, with the value for each and
  where it is:
  - the security features, and Dependabot on self-hosted runners;
  - push protection, both email settings and two-factor authentication;
  - the default branch name, the Claude app's repository access, and the plan.

  A session reads the plan from a private repository, and the addresses on the person's own
  commits in a public one. It asks for the rest.
- `git-workflows` covers the address commits carry, Dependabot on self-hosted runners, and the
  token's read-only default for a new repository. Audit checks 29 and 30 cover the first two.

### Fixed

- The kickstart file had a session recommend Enable all for every security feature on the
  account. That clashed with its own repository table, which turns on Dependabot security
  updates only where someone merges them. Now only the dependency graph and Dependabot alerts
  get Enable all. Every feature is on for new repositories, and the table decides the rest.

## [0.1.4] - 2026-10-05

### Added

- The kickstart file has a session read the repository's GitHub settings, with read-only calls,
  and ask for the ones it can't read. At the gate it lists each one to change as an action for
  the person, with the value and where it is in Settings, and it changes none itself. The list
  covers the merge methods, branch deletion, release immutability, both rulesets, workflow
  permissions, SHA-pinned actions, approval before outside contributors' workflows run, secret
  scanning, Dependabot, code scanning and private vulnerability reporting, with the visibility
  and plan each applies to, and four settings on the person's account.
- The `git-workflows` skill ships two rulesets to import under Settings, Rules, Rulesets. One
  protects the default branch: no deletion or force push, and a pull request with no approval.
  The other stops `v*` release tags being moved or deleted. Each release carries both, as
  `ruleset-default-branch.json` and `ruleset-release-tags.json`.
- `git-workflows` also covers the token's read-only default, what the SHA-pinning policy covers,
  approval for outside contributors, and CodeQL's default setup. Three new audit checks read
  the rulesets and the token's default.

## [0.1.3] - 2026-10-05

### Added

- A release workflow, `.github/workflows/release.yml`, run from the Actions tab with a version
  and a commit's SHA. Its first job, the `git-workflows` skill's tested example, checks the
  version, that the commit is on `main`, its changelog section, its workflow files and its
  checks, then makes the annotated tag. The next builds the release's files from that commit,
  with no write access, and the last publishes the release page from the tag with them attached.
- Each release's page carries `KICKSTART.md`, the standard as one file a session can be handed
  in any repository with no message: it audits an existing repository, re-checks one it has seen,
  or helps choose a language and a shape for a new one, and stops twice before changing anything.
  The page also carries each skill packaged to upload to claude.ai, and `bom.json`.
  `uv run skillcheck --release-assets VERSION DIR` builds them, refusing a catalog, changelog or
  dependency map that disagrees with the version.
- A dependency map: `docs/dependencies.md` for people, and `bom.json`, in CycloneDX 1.7, for
  tools. It lists the languages, runtimes and tools, every package at its exact version, the
  pinned GitHub Actions, the services, and the sources the skills' facts cite.
  `uv run skillcheck --bom` writes both from the lockfiles, the workflows and the catalog, and
  `uv run skillcheck --bom-check` names one out of date. The Freshness workflow checks it weekly.

### Fixed

- The `git-workflows` skill's example release job failed to tag a commit whose workflow file no
  branch still had as it was: GitHub refused the push, as the job's token can't be given the
  workflows permission. The job now says so before making anything. An earlier attempt that
  failed no longer counts against the commit's checks, and a run that fails after pushing the
  tag can be run again.

## [0.1.2] - 2026-10-05

### Added

- The `git-workflows` skill, in a new `engineering` plugin: commit messages and trailers,
  pull requests and review, choosing and enforcing a merge strategy, deleting branches safely,
  GitHub Actions CI and its hardening, hooks, `.gitignore`, annotated release tags, changelogs,
  versions, release lines and backports. Its facts are dated and sourced, and its example hooks
  and workflows are tested in CI. It is built from the owner's earlier skill of the same name,
  from lessons the live repositories paid for, from FFmpeg's practice and from research R08 and
  R05.
- Research prompt R21, on running with the fewest dependencies at their newest versions. It asks
  what a dependency costs, when to add or remove one, which runtime versions to target and
  test, and how CI can check less. Its checked result goes into the standard.
- Research prompt R22, on starting the standard with one command from any repository. It asks
  which route reaches cloud sessions and how to tell which copy ran, how to draft an existing
  repository's answers for the owner to confirm, what a new project's interview asks before it
  recommends a language and shape, and where the answers are kept for the next run. Its checked
  result shapes the rebuild's first piece.
- Research result R22, in two passes, each filed in `research/runs/` with a verification table.
  A skill uploaded to the claude.ai account is the route into cloud sessions, where synced
  plugins are no longer documented to load. The files it proposes wait for the rebuild's first
  piece.
- A reading of FFmpeg's practices, in `research/runs/`, taken from its tree and history. The
  owner approved its nine proposals, and v0.40.0 applies them.
- `skillcheck` fails on a merge's conflict markers in any file a commit here carries, and on a
  README or roadmap row stating a standard version other than the file's.
- `skillcheck` checks every dated fact in a skill's `references/facts.md` for its ID, source,
  quote and dates, and that every fact a skill names exists. `skillcheck --due` lists the
  facts due to be checked again, and `skillcheck --verify` looks for each quote at its source.
  A weekly workflow runs both and keeps one issue open while anything is due. Every skill must
  link its `references/why.md`, and a reference that names another reference's file fails like
  a link to it.
- `skillcheck` fails on a table row in a skill whose cell count differs from its header's.
  GitHub ends a cell at every pipe, even inside code.

### Changed

- `git-workflows` says why: each rule's reasons, what other projects do instead, and what each
  choice costs, in a new `references/why.md`. It answers how long CI should take, and when a
  second run on the default branch repeats one already done. A cold review's fixes: the release
  job tags a commit named by SHA only once its checks have passed, and grants write only to its
  own job. The subject check lets reverts through, and the hook reads the subject Git will use.
  A test workflow proves the suite finished. The audit's statuses follow the standard's. It
  covers rebasing, conflicts and recovering lost commits, and cites the rules the standard owns
  instead of restating them.
- The standard moved to v0.37.0, with twenty-two fixes: the nine the parity baseline found, the
  set-up run's open amendments, and four that its own parity runs found. Read-only phases no
  longer write `.git/index`, one routing table replaces two that disagreed, ratings are definite
  where two runs split, and the starter CI's collection guard names itself when it fails. Its
  history entry lists the rest.
- The standard moved to v0.38.0, with fifteen fixes and one addition made before its first live
  run:
  - Phase 1 finds a decision record by its content, including one kept inside another file,
    and no longer reads the words "blast radius" in prose as a recorded tier.
  - A repository's own agent rules, such as committing without asking, don't lift the run's
    two waits.
  - Context files are measured in bytes as well as lines, and logs and other evidence are read
    in parts.
  - On a Windows host, the PowerShell it recommends depends on what the host already has:
    Windows PowerShell 5.1 where nobody will install and patch PowerShell 7 there. A PowerShell
    scheduled job has a layout.
  - Phase 0 says what to do when a fetch can't run, and the starter CI pins its action to a
    commit SHA.
  - An install that is itself a gate counts in the tally of commands, and a proposed change
    to the standard has its own list at the gate.
  - Dimension 6 says every workflow sets `permissions:`, a rule that lived only in the starter
    template, where an audit doesn't look.
  - A run can read the standard from a link pinned to a commit and checked against its
    SHA-256, and its self-check records that hash.

  Its history entry lists the rest.
- The standard moved to v0.39.0, with forty-one fixes from its first live audit and the runs
  before it:
  - Phase 3 drafts each answer the repository shows, with its evidence, for the owner to
    confirm. It offers "Not sure" on every question, and asks production, dependents and
    where it runs outright. A re-check asks "Is that still the case?" of each recorded answer.
  - A run that stops at Phase 3 hands over its report in a defined shape.
  - After the fetch, the default branch is read as `origin/<default>`. A secret-scan job is
    read by what it scanned, never by its conclusion.
  - Before each push, the apply half fetches the base and runs the full gate. Its fresh-clone
    check clones from the remote. It records each human action by what it saw, beside what
    it was told.
  - Dimensions 3 and 8 settle two splits. `CODEOWNERS` is due from a second committer, and an
    action pinned by tag is rated by what its workflow can reach.
  - Three dated facts about cloud sessions are checked again: synced plugins, synced skills
    and release assets.
  - Where the work lands on a branch other than the default, as in a fork whose default
    mirrors upstream, the run audits that branch.
  - An unattended run meets the Phase 3 wait with the answers it was given, and shows the tier
    first at the gate.

  Its history entry lists the rest.
- The standard is now v0.40.0, with twenty-one fixes: ten from its first live re-check and the
  review, merge and branch check its owner asked for after the gate, two the owner raised, and
  nine from reading FFmpeg:
  - A scratch clone for replaying gates comes from the remote where it can, and its
    `origin/<default>` is checked against the working copy's either way. A shallow clone is
    deepened before history is read.
  - A result caused by the run's own mistake goes in `corrections`, and a step the standard
    directs isn't counted as a deviation.
  - The address-domain command counts commits, not address lines.
  - Settings the run can't read are asked for at the Phase 3 wait, as a screenshot or a
    reading.
  - Before the report is handed over, someone who didn't write the change reviews the whole
    branch, decision record included.
  - Work the owner asks for after the gate, such as a merge, has its own block, and a branch is
    advised for deletion only after checking what still needs it.
  - Whether anyone else maintains the repository is asked, not inferred. The checks for more
    than one maintainer apply only once the owner says so.
  - A mirror is recognized, and CI is read on the forge that is canonical. A security contact
    named outside `SECURITY.md` counts.
  - The commit grammar is stated and checked, from either the Conventional Commits or the
    "area: summary" family, and one merge strategy is chosen, recorded and enforced.
  - Release tags are annotated. An interface others build on logs its changes and deprecates
    before it removes, and a second release line takes only compatible, cherry-picked fixes.
  - Code that parses input it doesn't control gets damaged-input tests, and where licenses mix,
    each file names its own.
  - The starter context file tells a session to say what it's waiting on.

  Its history entry lists the rest.

### Fixed

- Sessions on this repository no longer load an installed copy of the `engineering` plugin
  beside the files being edited, as they already didn't for `standards`.
- CI proves the test suite ran to the end. A run that stops early can still exit 0, so the
  build now fails when the test report is missing or counts fewer tests than the baseline.
- CI's collection guard says why it failed. With nothing collected, it used to stop under the
  runner's `bash -e` before printing anything.
- The parity grader's check that a declined item isn't proposed reads only what each amendment
  proposes. An amendment's reasoning can name the item without failing the run.

## [0.1.1] - 2026-09-23

### Changed

- **Breaking:** the marketplace is renamed from `rmccann-skills` to `claude-code-skills`, the
  repository's name, which is what claude.ai shows for it. The plugin is now
  `standards@claude-code-skills`. If you added the marketplace under its old name, remove it
  with `/plugin marketplace remove rmccann-skills` and add it again.
- Sessions on this repository don't load an installed copy of the plugin. `.claude/settings.json`
  turns off `standards@synced` and `standards@claude-code-skills`, so an older copy can't stand
  in for the one being rebuilt.
- The standard is now v0.36.0, with nine dated facts corrected against their primary sources.
  The main change: Claude Code reads `AGENTS.md` natively, but only in some sessions, so the
  `CLAUDE.md` shim stays. Its history entry lists the rest.

### Added

- The catalog's plugin entry names its author and repository.
- Research results R01-R05 and R08, each filed in `research/runs/` with a verification table.
- `skillcheck` checks `AGENTS.md`, `CLAUDE.md`, `.claude/` and `research/` for hidden and
  bidirectional characters, as it already did for skills.
- Parity runs for `project-bootstrap-and-audit`, the first piece of its rebuild. There are three
  sample repositories with answer keys, a grader (`python -m skillcheck.parity`), and the
  current skill's results as the baseline. `docs/testing-the-skill.md` says how to run one.
- The plan for rebuilding the standard into the skill, in `ROADMAP.md`.

## [0.1.0] - 2026-09-23

### Added

- The PROJECT-BOOTSTRAP-AND-AUDIT standard (v0.35.0) as the skill `project-bootstrap-and-audit`,
  in the plugin `standards`.
- `skillcheck`, checking:
  - spec-only frontmatter and the forms of its optional fields;
  - name and description limits;
  - `SKILL.md` under 500 lines;
  - links that resolve, and references one level deep;
  - hidden and bidirectional characters;
  - catalog consistency.
- `ROADMAP.md`: every skill, shipped or planned. `skillcheck` keeps it and the README's skill
  table in step with `skills/`.
- `skillcheck` runs the standard's own mechanical checks (its Test G) on the copy shipped here.
- CI: the checks, Claude Code's own catalog validator, and a secret scan behind a canary. Every
  action is pinned to a full commit SHA.
- Research prompts, and the procedure for taking results in (`research/`).
- Context files, the decision record, the authoring review, the security policy.
- How to withdraw a bad skill: the README's Operations section.

### Changed

- The repository's license is now Apache-2.0, replacing the CC0-1.0 file it was created with.
  The standard keeps its own CC0-1.0 dedication.
