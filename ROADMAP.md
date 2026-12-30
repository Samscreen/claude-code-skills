# Roadmap

What this repository ships and what comes next: a few skills, each made of modules.
`skillcheck` keeps the skills table in step with `skills/`, the README and the catalog, so it
can't drift: a skill that ships without a `shipped` row here, or a `shipped` row with no skill
behind it, fails CI.

- **Status** (closed set): `shipped`, `building`, `researching`, `planned`.
- **Coverage:** `core` is the owner's stack, covered deepest and built first. `standard` gets
  full coverage. `on request` is named now and built when a repository needs it.
- **Research:** the prompts in `research/prompts/` whose results the module is built from,
  then any follow-up prompts still to run. A prompt with no result in `research/runs/` hasn't
  been run yet, so a shipped module that cites one waits on it for more.

The PROJECT-BOOTSTRAP-AND-AUDIT standard covers configuration and process, and says it doesn't
judge code. The other skills cover the code and the work itself, beside the standard rather
than inside it.

Each module says why, not only what: it gives each rule's reasons, what other projects do and
why, what each choice costs, and when to choose differently. Its dated facts, including what
other projects do, are checked again by `skillcheck --due` and `skillcheck --verify`, which the
weekly freshness workflow runs, with `skillcheck --outdated` for every dependency.
`keeping-current` does the same for any other repository, starting from `--outdated`, which runs
on any repository's path.

## Where things stand

As of 2026-12-30, all 28 skills have shipped, and four kinds of work are left.

**Shop work from the bottom up, being built now.** These need no research prompt: each is written
from open sources and read twice by independent reviewers. In order:
`press-brake-setup-and-tube-bending`, `receiving-packing-and-shipping`,
`painting-and-powder-coating`, `casting-molding-and-machining-plastics` and
`making-wire-and-springs` in `hands-on-trades`; `maintenance-craft` and
`sensors-drives-and-start-up` in `mechanical-and-electrical-engineering`; then service of screens
and crushers, CAD modeling for fabrication, planning material and capacity, planning maintenance,
and audits and complaints. Money and taxes come after those.

**6 new modules, and additions to 8 shipped ones.** Each waits for the owner to run its research
prompt. A session then checks each claim at its source and builds the module. In the order
suggested, since the first ones serve tools already in use and the shop floor:

| Prompt to run | What it unlocks |
|---|---|
| [R76](research/prompts/R76-testing-features-that-use-ai.md) | `testing-ai-features` |
| [R77](research/prompts/R77-building-mcp-servers.md) | `mcp-servers` |
| [R62b](research/prompts/R62b-more-machines-and-what-they-report.md) | More of `machine-data`: what each kind of machine reports |
| [R85](research/prompts/R85-holes-threads-milling-and-flux-core.md) | More of `everyday-process-settings`: drilling, tapping, milling, flux-core, and what a laser hour costs |
| [R70](research/prompts/R70-desktop-apps-with-qt-for-python.md) | `qt-desktop-apps` |
| [R78](research/prompts/R78-what-the-last-batch-left-out.md) | More of `linux-app-shipping`, `microsoft-365-automation`, `load-testing`, `python-web-apps` and `ai-running-costs` |
| [R67b](research/prompts/R67b-linux-pcs-at-work.md) | `linux-pcs-at-work` |
| [R67c](research/prompts/R67c-one-set-of-habits-on-two-systems.md) | More of `mixed-windows-linux`: one set of habits on both |
| [R81](research/prompts/R81-public-pages-that-represent-a-company.md) | `public-company-pages` |
| [R80](research/prompts/R80-home-network-and-self-hosting.md) | `home-server-and-network` |

**The standard, split into smaller files.** Pieces 0 and 1 have shipped. Pieces 2 to 6 each wait
for the owner's approval, and release 0.2.0 follows them:
[*Rebuilding project-bootstrap-and-audit*](#rebuilding-project-bootstrap-and-audit).

**Repository items.** Each waits for the trigger in its row under [*Repository*](#repository), such
as the first new repository set up from this one.

## How skills are structured

The owner asked on 2026-10-16 for the functionality, efficient and effective, divided however
works best, and for a structure that can be divided again without a mystery or a round of
research. These rules are that structure.

1. **A skill is a trigger.** There is one skill for each kind of situation in which Claude
   should load guidance, and everything needed in that situation is a module of that skill.
   Every installed skill's description is in context all the time: Claude Code gives the
   listing 1% of the context window, and past that descriptions are dropped (fact `sb-listing`,
   checked 2026-11-11). At four characters a token, as `skillcheck` counts, that's 8,000
   characters on a 200,000-token model. A module costs nothing until it's read. So coverage grows by
   modules, and the skill count stays small.
2. **A module is the unit of content.** It is one file, `skills/<skill>/references/<module>.md`,
   whose name is unique across the repository and never changes, because research, facts and
   lessons are keyed to it. It holds everything it needs: scope, rules, mistakes, audit checks,
   why, dated facts and sources. It names other modules but never links into them. How they lead to
   one another, with a weight from 1 to 3, is in `docs/module-links.jsonl`, and
   `skillcheck --links` writes each skill's `assets/related.md` from it. Its trigger
   tests, the requests that must reach it, sit beside it in `tests/fixtures/modules/`.
3. **`SKILL.md` routes.** It holds what applies to every module of the skill, such as the
   contract every code change meets, and a table that says which module to read for which
   request.
4. **The trigger tests decide the boundaries.**
   - A module spins off into a skill of its own when its requests often need it alone and its
     skill's description can't name it in 250 characters, or when the router picks it wrongly.
   - Two skills merge when their tests always fire together.
   - A module moves when its requests land in the other skill.
5. **A move is a command, not a project.** `skillcheck --move <module> <skill>` moves the file
   and its tests, fixes both routers and records the move in
   [docs/module-moves.md](docs/module-moves.md). The trigger tests then show that
   every module's requests still reach it. Skill renames and removals go in the same record,
   from which the old copies to delete on claude.ai, and what depends on them, are listed.
6. **Names:** a skill keeps its name unless the name misleads. Module names never change.
7. **Plugins group by audience and license, not by topic:** `standards` holds the standard,
   under CC0; `engineering` holds what colleagues install; `personal` holds the owner's own.

## Skills

| Skill | Plugin | Loads when | Status |
|---|---|---|---|
| `project-bootstrap-and-audit` | `standards` | Setting up, retrofitting, auditing or re-checking a repository against the standard, and finding what's out of date in it, v0.53.1 | shipped |
| `git-workflows` | `engineering` | Commits, branches, pull requests, CI, hooks, tags, changelogs and releases | shipped |
| `house-style` | `engineering` | Writing prose, Markdown, READMEs and documentation | shipped |
| `coding` | `engineering` | Writing, reviewing or fixing code in any language: the contract every change meets, then the language and the practice at hand | shipped |
| `computer-science` | `engineering` | What a program stands on, at about fifth-year level: algorithms, discrete math, languages and parsers, proving a program right, operating systems, distributed systems, computer hardware, and firmware | shipped |
| `audio-and-acoustics` | `engineering` | Sound: measuring it, noise and rooms, loudspeakers and microphones, digital audio, recording and mixing, live sound, podcasts and video, and what people hear | shipped |
| `crushing-and-screening` | `engineering` | Rock, gravel and other loose material: testing it, breaking it, sorting it, moving it, and running the whole plant safely | shipped |
| `process-improvement` | `engineering` | Lean, Six Sigma and the rest: which fits, how to map, time and measure work, and what a procedure on it needs | shipped |
| `math-and-science-basics` | `engineering` | High school to second-year math, physics and chemistry: which law fits, where it stops, and a source for each | shipped |
| `hands-on-trades` | `engineering` | Shop work by hand, from a first day: safe work, rigging, measuring, prints, cutting, welding, fitting and machining | shipped |
| `performance` | `engineering` | Making a program faster, smaller or lighter, and showing it still gives the same answers | shipped |
| `testing` | `engineering` | Writing, reviewing or fixing tests, and choosing a test strategy | shipped |
| `architecture` | `engineering` | Laying out a repository: where each file and folder goes, designing APIs, designing systems and plans, modernizing old code, and turning a request or a spreadsheet into a tool | shipped |
| `data` | `engineering` | SQL, schemas, migrations, indexes and transactions, files other people made, statistics from few records, a reporting copy of an ERP's data, and searching documents | shipped |
| `security` | `engineering` | Threat models, authentication, authorization, cryptography, dependencies and the supply chain, privacy and licenses | shipped |
| `agent-engineering` | `engineering` | Building skills and agent context files, agents reviewing each other, and defending agents against injection, choosing and running models, building agents, and speech, image and video pipelines | shipped |
| `operations` | `engineering` | Running, troubleshooting or hardening Windows Server, Linux, containers, Kubernetes, cloud accounts, infrastructure as code and networks, reading their logs and crash dumps, and a small company's IT: Microsoft 365, email, payment fraud, PC protection and break-ins, backups, outages, phones, in-house tools and shop machines | shipped |
| `business-apps` | `engineering` | Automating or extending Excel, Word, Google Sheets, Epicor Kinetic and SOLIDWORKS (shipped: Word, Excel from code, Excel workbook modeling, Power Query and DAX, Google Sheets and Apps Script, Office Scripts and add-ins, Epicor Kinetic, its engineering data, loads and reports, SOLIDWORKS, Microsoft 365 automation, PDF from code, and Office themes and charts) | shipped |
| `visual-design` | `engineering` | Themes, palettes, contrast, charts and accessibility | shipped |
| `user-experience` | `engineering` | Reviewing, designing or testing how a program behaves for the person using it: status and feedback, windows and dialogs, settings and options, whether it's easy to learn and to use, help files and in-app help, and wall displays | shipped |
| `optimization-and-scheduling` | `engineering` | Solvers, schedules and plans, with the people in them | shipped |
| `human-factors` | `engineering` | Designing or changing what people do: the habits that look wasteful and serve a purpose. It never bends a factual finding | shipped |
| `research-and-decisions` | `engineering` | Planning research, checking a report or a claim at its source, starting on a new subject, and choosing between options | shipped |
| `manufacturing` | `engineering` | Metal fabrication and manufacturing terms and practice: the standard terms with their metric and foreign names, drawings, CAD to cut, plate selection, cutting, forming, welding, bolts and finishes, wear surfacing, screen media, shop quality, starting settings for welding and machining, stock, quoting and selling, shop safety, work instructions, and buying, guarding and keeping up shop machines | shipped |
| `mechanical-and-electrical-engineering` | `engineering` | How machines are drawn, wired, controlled and found faulty: electrical prints, fluid power, gas and air drawings, PLCs, drives and machine networks, tracing a fault, and the engineering under them: math, strength, vibration, motors, heat, fluids and controls | shipped |
| `linux-gaming` | `personal` | Windows games on Linux: Proton, Steam, Bazzite and handheld PCs | shipped |
| `humanities` | `personal` | Humanities put to use: ethics, argument, sociology, the history of technology and failure, German, music and triathlon | shipped |
| `optical-discs` | `personal` | Optical drives and their firmware, ripping audio CDs, and copying, writing and keeping DVD, Blu-ray and data discs | shipped |

## Modules

Grouped by subject; the Skill column is each module's one home.

### A. How the work is done

| Module | Skill | Covers | Status | Coverage | Research |
|---|---|---|---|---|---|
| `keeping-current` | `project-bootstrap-and-audit` | Sweep a repository for versions behind, end-of-life dates, deprecated APIs and stale facts; propose the updates | shipped | core | R05, R21, R24, R21b |
| `skill-builder` | `agent-engineering` | Design, write, test and tune a skill | shipped | core | done |
| `agent-context-files` | `agent-engineering` | AGENTS.md, CLAUDE.md, rules, settings, hooks, subagents, MCP, other agents' files | shipped | core | R01, R01b, R68 |
| `skills-across-tools` | `agent-engineering` | Skills that work in any AI tool: where each looks, what each shows its model, neutral wording, one folder for all, and testing with another maker's model | shipped | core | R68 |
| `ai-code-review` | `agent-engineering` | AI reviewers on pull requests: which can approve, whether it counts, whose rules they read, what was measured, and where a person stays | shipped | core | R01b |
| `review-loops` | `agent-engineering` | Agent sessions in two repositories reviewing each other's work: the few rules that end rounds, the ones that cost more than they caught, and where agents have to stop for a person | shipped | core | R26, R01b |
| `session-reports` | `agent-engineering` | One fixed copy-and-paste block identifying a session and every skill set it can use, with versions, what loaded and didn't, findings and work | shipped | core | session reports of 2026-12-08 |
| `specialist-reviews` | `agent-engineering` | Several AI reviewers, each with one specialty, before work is released, issued or sent: when to offer them, which to pick, the brief, and one session that checks and fixes | shipped | core | our own six-reviewer run, 2026-12-28 |
| `goals-and-requests` | `agent-engineering` | Asking an AI tool for something: the result and not the step, how high to aim, a check from outside, limits, and a way out | shipped | core | our own test, 2026-12-28; two published posts |
| `saved-assistants` | `agent-engineering` | An assistant set up once in a chat app: its instructions, its files, moving a retired one, and testing it | shipped | core | four instruction files given to us, checked against each maker's pages, 2026-12-29 |
| `agent-harness` | `agent-engineering` | Building an agent of your own on a framework or SDK: the tool loop and its step and spending limits, state and checkpoints, a person approving a step, a verifier that feeds failures back, several agents at once | shipped | standard | R31, R31b; leads in `research/runs/2026-11-30-compendium-intake.md` |
| `testing-ai-features` | `agent-engineering` | Testing a program that uses a model: example sets, scoring in code, by people and by model, and catching a change that makes answers worse | planned | standard | R76 |
| `mcp-servers` | `agent-engineering` | Building an MCP server any AI tool can use: when to, designing tools, testing, installing and guarding it | planned | standard | R77 |
| `model-choice` | `agent-engineering` | Choosing a local or a hosted model for each task, what data may leave the machine and each provider's terms, open-weight licenses, sizing hardware, running local model servers safely, and routing between local and hosted | shipped | core | R31, R31b |
| `ai-running-costs` | `agent-engineering` | What AI use costs and how to cut it: plans or metered use, caching prompts, smaller models for easy steps, long sessions, several agents at once, and limits that stop a runaway | shipped | standard | R61, R78 |
| `multimodal-pipelines` | `agent-engineering` | Turning speech, images, documents and video into input a model can use, and speaking its reply: transcription, vision models and OCR, frames and audio from video, text to speech, licenses and media privacy | shipped | standard | R32 |

### B. Engineering practice, for every language

| Module | Skill | Covers | Status | Coverage | Research |
|---|---|---|---|---|---|
| `repo-structure` | `architecture` | Layouts by project type, where each file goes, naming files and folders | shipped | core | R02, R02b |
| `writing-style` | `house-style` | What prose says: voice, claims and their evidence, instructions for a reader who isn't a programmer, words to cut, American spelling, dates and records | shipped | core | R02, R02b |
| `markdown-format` | `house-style` | How Markdown is laid out: headings, wrapping, lists, code blocks, tables, links, file names, a README's sections | shipped | core | R02, R02b |
| `prose-check` | `house-style` | The Vale check: the HouseStyle package, `.vale.ini`, the CI job with its canary, a repository's vocabulary, files left alone | shipped | core | R02, R02b |
| `project-front-page` | `house-style` | A README that represents whoever publishes it: the first screen, badges, pictures, claims with proof, tone, a template, and the look-over before it ships | shipped | core | on request |
| `documentation` | `house-style` | Docs sites, diagrams, checks against the code and citation files, beyond the README sections `markdown-format` covers and the records and prose `writing-style` covers | shipped | core | R02, R02b |
| `technical-reports` | `house-style` | Writing or reviewing a lab, test, engineering or failure report, a design document, a thesis, paper or abstract, or a written procedure: what goes in and in what order, how strongly to claim, numbers with ± and units, figures, captions, equations, citations in IEEE, CSE or ISO 690, and what to disclose about AI | shipped | on request | owner |
| `public-company-pages` | `house-style` | A manufacturer's website and product sheets: what buyers need, what may be claimed, being found, and upkeep | planned | on request | R81 |
| `docs-for-people-and-agents` | `house-style` | Page length and splitting for people and for agents, agents' file-reading limits, `llms.txt`, wrapping, and documentation written by AI | shipped | standard | R02b |
| `markdown-linting` | `house-style` | Checking Markdown's structure beside Vale: markdownlint-cli2 or rumdl, a configuration matching the house rules, the CI job, link checks, and where GitHub's alerts are drawn | shipped | standard | R02b |
| `code-style` | `coding` | Naming, Booleans and units, formatting, comments and docstrings, and what checks them | shipped | core | R03, R03b |
| `complexity-and-duplication` | `coding` | Function size, nesting and complexity scores, duplication, unused code, needless layers, TODOs, and limits in CI | shipped | core | R03b |
| `types` | `coding` | Static and gradual typing, strictness, type checkers, types at trust boundaries | shipped | core | R03, R03b |
| `input-handling` | `coding` | Validation, sanitization and output encoding by context | shipped | core | R04, R04b |
| `secure-coding` | `security` | OWASP Top 10, ASVS, CWE Top 25, authorization, threat modeling, code an AI wrote, scanners | shipped | core | R04, R04b |
| `sign-in-and-recovery` | `security` | Passwords, sessions, two-factor codes, passkeys, guess limits, resets and account recovery | shipped | core | R04, R04b |
| `outbound-requests` | `security` | Server-side request forgery: allow-lists, DNS rebinding, redirects, cloud metadata, tested clients | shipped | core | R04b |
| `cryptography` | `security` | Algorithms to choose and to retire, post-quantum key exchange, nonces, keys and randomness | shipped | core | R04, R04b |
| `supply-chain-security` | `security` | Dependencies, lockfiles, pinning, SBOMs, provenance, malicious and hallucinated packages | shipped | core | R05, R21, R24, R21b |
| `ai-agent-security` | `agent-engineering` | Prompt injection, permission design, secret exposure, MCP, skills as a supply chain, hidden Unicode | shipped | core | R01, R01b |
| `coding-agent-hardening` | `agent-engineering` | A coding agent's own attack surface: config files in a repository, versions, unattended runs, sandbox, hooks and managed settings | shipped | core | R01b |
| `error-handling` | `coding` | Failure classes, retries, timeouts, causes per language | shipped | core | R07, R07b, R07d |
| `slow-dependencies` | `coding` | Keeping one slow dependency from stopping everything else: deadlines, bulkheads, load shedding, circuit breakers | shipped | core | R07f |
| `error-responses` | `coding` | Errors that reach a person or a client: RFC 9457 problem details and each framework's defaults, honest status codes, and messages that say what happened and what to do | shipped | core | R07, R07d, R07f |
| `testing-patterns` | `testing` | Test doubles and contract tests, coverage, each framework's settings that fail open, frameworks per language, property-based and mutation tools | shipped | core | R06, R06b |
| `agent-written-tests` | `testing` | Tests an AI coding agent writes, changes or runs: tests first, high-risk test diffs, gaming, holdout tests, mutation-testing what it wrote | shipped | core | R06b |
| `acceptance-runs` | `testing` | Unattended acceptance runs on hardware: preconditions, a device lost mid-run, run tiers, evidence; fault injection for ordinary programs | shipped | core | R06c |
| `load-testing` | `testing` | How many people a web tool can serve at once: a realistic load, finding the limit safely, and what to do about it | shipped | standard | R64, R78 |
| `test-gates` | `testing` | Proving a test, gate, checker or grader can fail: the parent commit, a planted defect, the couldn't-check path, mutating the checker | shipped | core | R06 |
| `test-oracles` | `testing` | What a result is checked against: independent references, recorded samples, baselines, scoring by the worst case | shipped | core | R06 |
| `flaky-tests` | `testing` | A test that passes and fails on the same code: the cause, races in the program, quarantine, keeping a fix | shipped | core | R06 |
| `screenshot-tests` | `testing` | Screenshot tests: what they catch, one environment, tolerances measured, reviewing changed pictures, Playwright and Qt | shipped | standard | R30c |
| `test-strategy` | `testing` | The mix of tests by size and scope, a command-line program's tests, test data and factories, what no test covers, skipped tests, metamorphic and differential testing | shipped | core | R06c |
| `bug-families` | `testing` | After a fix: naming the mistake, searching for its relatives, proving the search, and when it becomes a test | shipped | core | on request |
| `api-patterns` | `architecture` | REST, OpenAPI, GraphQL, gRPC, auth flows, pagination, versioning, webhooks | shipped | core | R19 |
| `sql-craftsman` | `data` | Schema design, migrations, SQL style, indexing, transactions | shipped | core | R14 |
| `operating-systems` | `computer-science` | How Windows and Linux behave where programs go wrong: files lost or empty after a power cut, locks that vanish, out-of-memory kills, page files, priorities, timers and sleep, signals, stuck processes, container limits, and reading a hang or crash | shipped | on request | owner |
| `distributed-systems` | `computer-science` | Several programs or servers sharing work or data: timeouts that may have worked, duplicate messages, exactly-once claims, outbox, sagas, queues, replication, failover, split brain, locks and leases, isolation and consistency names, retry storms, and when one server is enough | shipped | on request | owner |
| `computer-hardware` | `computer-science` | How computers are built, for buying and for programming: data sheets and benchmarks, memory channels, ECC, PCIe, GPUs, NPUs, SSD and hard drive traps, RAID rebuilds, Windows 11 needs and support dates, crashes from bad hardware, choosing a workstation, server or shop PC, bottleneck sums | shipped | on request | owner |
| `digital-and-embedded-systems` | `computer-science` | Logic timing, clock crossings, FPGA or microcontroller or small computer, interrupts, volatile, DMA and cache, RTOS deadlines, watchdogs, flash and firmware updates, I2C, SPI, UART, RS-485, CAN FD, IO-Link faults, chip errata, EU cyber rules for devices, a small board on a machine | shipped | on request | owner |
| `algorithms-and-data-structures` | `computer-science` | Which algorithm or structure fits, and what it costs: sorting, hashing, graphs, shortest paths, dynamic programming, files bigger than memory, Bloom filters and sketches, rounding and NaN in sorts, input made to be slow, and when a problem is too hard to solve exactly | shipped | on request | owner |
| `discrete-mathematics` | `computer-science` | Logic, counting and proof for programs: whether rules cover every case once, what "unless" means, NULL logic, equal and ordered done right, how many combinations, chance of an ID clash, repeating cycles, remainders, induction and invariants, recurrences, state machines | shipped | on request | owner |
| `languages-and-parsers` | `computer-science` | Reading or writing a small language, format, formula box or compiler: grammars, tokens, operator precedence, parser generators, error messages, regexes that hang, scope and types, interpreters, garbage collectors, undefined behavior, safe parsing, and whether to invent a language at all | shipped | on request | owner |
| `proving-programs-correct` | `computer-science` | Showing code or a design right, and what that's worth: types, property tests, model checkers (TLA+, Alloy, P), solvers (Z3), proof assistants (Lean, Rocq, Dafny), specifications that aren't empty, what a proof leaves out, current versions, and checking a proof an AI wrote | shipped | on request | owner |
| `acoustics` | `audio-and-acoustics` | Sound levels: adding, subtracting and carrying decibels over distance, A, C and Z weighting, Leq and maximums, sound power, octave bands, sound level meters, classes, calibration and phone apps, wind, humidity and barriers outdoors, and why pipes and cavities ring | shipped | on request | owner |
| `digital-audio` | `audio-and-acoustics` | Sound as numbers: sample rates and hidden resampling on Windows and Linux, true peaks, bit depth, dither, dBFS and dBu, equalizer filters failing at low frequency, clocks, drift, latency, how LUFS is measured, codecs, null tests | shipped | on request | owner |
| `hearing-and-perception` | `audio-and-acoustics` | What people hear and how to prove it: loudness, masking, direction, echoes, the smallest change noticed, speech in noise, fair listening tests (ABX, MUSHRA, BS.1116), hearing aids, loops and Auracast, and ear problems that can't wait, such as sudden loss | shipped | on request | owner |
| `loudspeakers-and-microphones` | `audio-and-acoustics` | How speakers and mics behave and connect: Thiele/Small, sealed and ported boxes, crossovers, baffle step, sensitivity, impedance, amplifier matching, bridging, 70 V lines, cables, hum and ground loops, mic data sheets and patterns, headphones, measuring a speaker in a room by gating | shipped | on request | owner |
| `room-acoustics` | `audio-and-acoustics` | How a room sounds: reverberation time and when Sabine or Eyring holds, booming bass and room modes, flutter echo, absorber thickness, foam and its fire rating, bass traps, speech clarity (STI), small studios, classrooms, meeting rooms, open offices, sweep measurements, and what room correction can't fix | shipped | on request | owner |
| `noise-control` | `audio-and-acoustics` | Making something quieter: neighbor and machine noise, walls, doors, windows and leaks, STC and Rw, bass through walls and floors, enclosures, isolators, fans, ducts and silencers, NC and RC, a noise complaint or local code, and how a worker's noise dose is counted under OSHA and NIOSH | shipped | on request | owner |
| `recording-and-mixing` | `audio-and-acoustics` | Recording music or voice and finishing it: gain, choosing and placing mics, stereo pairs and mono, 3:1, phantom power and ribbons, compression, EQ, reverb, monitoring level, mastering for streaming, stems, session files and backups, automatic mastering and stem splitters | shipped | on request | owner |
| `live-sound` | `audio-and-acoustics` | Sound in front of people: a meeting, service, band or outdoor event. Feedback and gain, subwoofers, delays and fills, radio microphones and what's legal in the US, in-ears, sound checks, paging, generators and weather, and hybrid meetings that echo | shipped | on request | owner |
| `sound-for-video-and-podcasts` | `audio-and-acoustics` | Speech to be published: recording interviews, video and podcasts, sync drift, loudness targets by platform, mono or stereo, captions, music licenses, cleaning up noise and echo, copying old tapes and records, and consent and labels for AI voices | shipped | on request | owner |
| `rock-and-particles` | `crushing-and-screening` | What rock is and how its size is measured: hardness, strength and abrasiveness, Los Angeles loss, Mohs, work and abrasion index, bulk density, swell, sieve curves, P80, fineness modulus, stone sizes such as No. 57, belt and stockpile sampling, silica dust limits | shipped | on request | owner |
| `crushing` | `crushing-and-screening` | Picking, setting and troubleshooting a crusher: jaw, gyratory, cone, impactor, roll, hammermill; reduction ratio, stages, closed-side setting, choke feed, Bond power, recirculating load, reading a capacity table, liners, packing, ring bounce, flaky stone, too many fines, tramp steel, a jam | shipped | on request | owner |
| `screening-and-sizing` | `crushing-and-screening` | Is a screen big enough and doing its job: efficiency tests, screen area, bed depth, which deck limits, stroke and speed, horizontal, inclined or trommel, pegged or blinded decks, wet screening, media by duty | shipped | on request | owner |
| `plant-flow-and-balance` | `crushing-and-screening` | A whole crushing, screening or washing plant: tons that don't add up, circulating load, the bottleneck, surge piles, sizes that won't sell, wash water and ponds, belt scales, rain, and whether MSHA or OSHA covers a site, down to one portable screen | shipped | on request | owner |
| `bulk-solids-handling` | `crushing-and-screening` | Hoppers and bins that bridge, rathole or collapse, feeders, belt conveyors (capacity, slope, power, tracking, slip, holdbacks), chutes and transfer points, stockpiles, segregation, bucket elevators, screws, dust at transfers, and bin and conveyor safety | shipped | on request | owner |
| `improvement-programs` | `process-improvement` | Lean, TPS, Six Sigma, theory of constraints, TPM, TQM, kaizen events, A3, hoshin, PDCA, daily meetings, ISO 9001, Shingo and Baldrige compared; the ideas under them, which fits a small shop, what the evidence says, who certifies whom, why programs die, what such a procedure needs | shipped | on request | owner |
| `value-stream-mapping` | `process-improvement` | Value stream maps, process charts, swimlanes, SIPOC, spaghetti diagrams: which map to draw and how, value-added and the eight wastes, lead-time ladder, process cycle efficiency, percent complete and accurate, job shops and offices, and what a mapping procedure needs | shipped | on request | owner |
| `workplace-and-flow-tools` | `process-improvement` | 5S and its audit, visual controls, andon, standard work, mistake-proofing (poka-yoke), quick changeover (SMED), kanban, CONWIP, POLCA, supermarkets, cells, one-piece flow, leveling, operator care: what each solves, where it fails, how to size it, and what a procedure on it needs | shipped | on request | owner |
| `six-sigma-and-variation` | `process-improvement` | DMAIC, 8D, five whys, Pareto, control charts, Cp and Cpk, gauge studies, the 1.5 sigma shift, rolled yield, the cost of poor quality, short runs, and what a company procedure on any of these must contain | shipped | on request | owner |
| `time-study` | `process-improvement` | How long work takes and finding out: a time study with a phone or a watch, how many cycles, rating and allowances, times by part size, cleaning job record times, predetermined times, writing a time study or standard-time procedure, and US law on piece rates and quotas | shipped | on request | owner |
| `uptime-and-downtime` | `process-improvement` | How much of the time a machine makes good parts and what stops it: OEE, TEEP, availability and utilization, downtime reason codes and log sheets, arc-on and spindle time, MTBF and MTTR in use, what an hour down costs, and writing a procedure for logging downtime or reporting OEE | shipped | on request | owner |
| `time-and-uptime-terms` | `process-improvement` | Telling apart names for time and machine use: takt, cycle and lead time; OEE, OOE and TEEP; utilization, efficiency and availability; MTBF, MTTF and MTTR; kinds of downtime; arc-on and wrench time; normal, standard and ideal time; kinds of maintenance | shipped | on request | owner |
| `lean-and-quality-acronyms` | `process-improvement` | Telling apart lean, Six Sigma and quality names: PDCA, DMAIC and 8D; kaizen and kaikaku; kanban, CONWIP, POLCA and drum-buffer-rope; waste words; Cp, Cpk, Pp, Ppk and Cmk; yield, DPMO and PPM; FMEA and root cause tools; KPIs, targets and goals | shipped | on request | owner |
| `algebra-geometry-and-trigonometry` | `math-and-science-basics` | Percents, powers, logs, quadratics, inequalities, graphs, complex numbers, sums, counting, areas and volumes, a part-full tank, triangles from sides and angles, sine and cosine, radians, adding vectors, conics, and how many digits to keep | shipped | on request | owner |
| `calculus-and-linear-algebra` | `math-and-science-basics` | First and second year calculus and linear algebra: limits, derivatives, best sizes, linked rates, integrals, series tests, gradients, saddles, polar area, Green's, Stokes' and the divergence theorems, elimination, determinants, eigenvalues, least squares | shipped | on request | owner |
| `physics-motion-and-energy` | `math-and-science-basics` | A first or second year physics question on motion, forces, friction, circular motion, gravity and orbits, work and energy, collisions, spin and torque, springs, waves, fluids, heat, gases or the laws of thermodynamics, and which law fits | shipped | on request | owner |
| `physics-electricity-light-and-atoms` | `math-and-science-basics` | A first or second year physics question on charge, fields, voltage, capacitors, simple circuits, magnets, induction, light, lenses, interference, relativity, photons, atoms, half-life or radiation units, and which law fits | shipped | on request | owner |
| `general-chemistry` | `math-and-science-basics` | First-year chemistry: atoms, bonds, shapes, naming, moles, limiting reagent, solutions, the gas law, heats of reaction, rates, equilibrium, pH, buffers, batteries, phases, organic groups, how plastics form, and what never to mix at home | shipped | on request | owner |
| `safe-work-by-task` | `hands-on-trades` | Staying whole at the machine or bench: gloves or bare hands by task, welding shade by process and amps, a tingle off the torch, cutting coil bands, carrying sheet by hand, heat, exits, solvent rags, who can call stop, a job hazard sheet | shipped | on request | owner |
| `rigging-and-moving-loads` | `hands-on-trades` | Lifting with a crane or hoist: reading a sling tag, hitches, pull per leg by angle, chain, wire rope or web, eyebolts and shackles, hand signals, tag lines, turning a plate over, two cranes on one load, a lift plan, and who must do it: operator, rigger or engineer | shipped | on request | owner |
| `forklifts-ladders-and-machine-moves` | `hands-on-trades` | Forklifts, ladders, lifts and moving machines: the daily truck check, load center past the plate, horn and people on foot, tip-over, parking, trailer chocks and dock plates, step and leaning ladders, scissor and boom lifts, an open edge, jacks, cribbing and skates under a machine | shipped | on request | owner |
| `measuring-and-layout-by-hand` | `hands-on-trades` | Reading a tape, caliper or micrometer, burning an inch, fractions to decimals or millimeters, squaring a frame by diagonals or 3-4-5, laying out holes and bolt circles, thread pitch and go/no-go gauges, dial indicator and runout, and writing readings down | shipped | on request | owner |
| `reading-shop-prints` | `hands-on-trades` | Making a part from a print: views and lines, title block and revision, why nobody scales a print, hole, thread and countersink callouts, a tolerance box in plain words, full weld symbols, bend notes, a cut list, and what to do when the print is wrong or two disagree | shipped | on request | owner |
| `torch-saw-shear-and-grinder` | `hands-on-trades` | A cutting torch's leak check, lighting and shutdown, a flashback, a hot acetylene cylinder, propane near a pit, hand plasma, squaring and shearing sheet, blade gap, saw blade teeth, grinding wheels and the ring test, deburring, hot-work checks, and what a burr or dross says is wrong | shipped | on request | owner |
| `welding-by-hand` | `hands-on-trades` | Welding with the gun, rod or torch in hand: cleaning, gaps, tacks, polarity, gun angle, stick and TIG basics, positions, wire that won't feed, a frame pulled out of square, using a fillet gauge, porosity, undercut and cracks, gouging out a bad weld, whose card covers what, and when a repair needs a written procedure | shipped | on request | owner |
| `fitting-and-assembly` | `hands-on-trades` | Putting it together by hand: telling inch from metric bolts by gauge, head marks, a torque wrench, crossing pattern and anti-seize, rivets and rivet nuts, dowels, keys, shims, press and shrink fits, a seized or snapped bolt, tapping without breaking the tap, and proving an assembly before it ships | shipped | on request | owner |
| `machining-at-the-machine` | `hands-on-trades` | Running a drill press, mill, lathe or CNC: gloves and chuck keys, bar out the back, tramming a head and vise, edge finding, tap drills for cut and forming taps, speeds fixed by sound and chip, chatter, wear offsets, G-code and how controls differ, a safe first run, and what to do after a crash | shipped | on request | owner |
| `document-search` | `data` | Searching a company's documents and answering from them: FTS5, part numbers, revisions, extraction, citations checked by code, permissions, testing | shipped | standard | R48 |
| `reporting-copy` | `data` | A second copy of a cloud ERP's data for reports: ways out, licenses, key paging, deletes, checked loads, data age, snapshots, the store, and who reads pay | shipped | standard | R52 |
| `data-intake` | `data` | Taking in CSV, Excel, PDF and web data other people made: checked, held, loaded once, undone | shipped | standard | R74 |
| `small-data-statistics` | `data` | Telling a real change from luck with small samples, process behavior charts, and defining a measure | shipped | standard | R75 |
| `probability-and-statistics` | `data` | Statistics past a first course: what an interval means, readings that depend on each other, a few machines measured many times, regression and cause, lives with units still running, Weibull and B10, heavy tails, many tests at once, missing values, simulation error, and SciPy or statsmodels defaults that mislead | shipped | on request | owner |
| `first-statistics-course` | `data` | Statistics from the start: averages and spread, who to sample, chance, binomial, Poisson, normal, confidence ranges, and which test fits: t, chi-square, ANOVA. Did a change help, how many to check, two machines that differ, a supplier's claim, an odd reading | shipped | on request | owner |
| `commits-and-pull-requests` | `git-workflows` | Commit grammar and messages, trailers, the author's address, branch names, pull requests and review comments | shipped | core | R08, R08b |
| `commit-signing` | `git-workflows` | SSH and GPG signatures, GitHub's badge, bots, requiring signatures | shipped | core | R08b |
| `branches-and-merging` | `git-workflows` | Branching models, protecting the default branch, merge strategies | shipped | core | R08, R08b |
| `keeping-a-fork` | `git-workflows` | A fork that lasts: taking upstream's changes in, keeping its own few and named, sending fixes back, and saying which build made an artifact | shipped | standard | R66 |
| `rebasing-and-recovery` | `git-workflows` | Deleting branches, rebasing, conflicts, recovering lost commits, and reading Git's output | shipped | core | R08, R08b |
| `ci-workflows` | `git-workflows` | GitHub Actions triggers, timeouts, installs, required checks, proving a gate works | shipped | core | R08, R21, R08b, R21b |
| `ci-speed` | `git-workflows` | How long CI takes, where suites run, caching builds, and slow tests | shipped | core | R08, R21, R08b, R21b |
| `pr-stewardship` | `git-workflows` | A repository's own steward skill: how its sessions drive pull requests, when to merge or hold, re-running a stalled job, what an owner's hold covers, and auditing it; a script that reads a commit's checks | shipped | core | R08, R08b |
| `issue-triage` | `git-workflows` | Issues for a project with one or two maintainers: reproduce, label, wait, close, reply; stale bots, reports written by machines, AI labels | shipped | standard | R30b |
| `actions-security` | `git-workflows` | Workflow permissions, untrusted input, `pull_request_target`, the cache and the publishing job, scanning workflows | shipped | core | R08, R08b, R24 |
| `action-pinning` | `git-workflows` | SHA-pinned actions, lockfiles, the pinning policy, Dependabot for actions, Node 20 actions | shipped | core | R08, R08b |
| `git-hooks` | `git-workflows` | Writing, installing and testing hooks, and where CI is the gate instead | shipped | core | R08, R08b |
| `releases-and-versions` | `git-workflows` | Release tags and workflows, changelog entries, version numbers, release lines and backports; deprecation timelines are `versioning-and-releases`' | shipped | core | R05, R24, R21b |
| `leaked-data` | `git-workflows` | A secret or personal information in a commit: rotating, and rewriting history at the owner's request | shipped | core | R08, R08b |
| `gitignore` | `git-workflows` | `.gitignore` rules, secret files, lockfiles, untracking a file, large files and Git LFS | shipped | core | R08, R08b |
| `ci-cd` | `git-workflows` | Environments and deployment, beyond the CI that `ci-workflows` and `ci-speed` cover | shipped | core | R08, R21, R08b, R21b |
| `careful-rollout` | `git-workflows` | Rolling out to a few dozen users: groups, stop conditions, flags with an end, going back, shared databases | shipped | core | R30c |
| `versioning-and-releases` | `git-workflows` | Release notes for people upgrading, support windows, advisories, deprecation timelines and a version to go back to, beyond the tags, changelogs and versions that `releases-and-versions` covers | shipped | core | R05, R24, R21b, R30c |
| `legacy-modernization` | `architecture` | Reading legacy code, characterization tests, the strangler fig pattern, migration playbooks | shipped | core | R17 |
| `logging-and-observability` | `coding` | Structured logs, OpenTelemetry, metrics, tracing, what never to log | shipped | standard | R07, R07b, R07d |
| `telemetry-setup` | `coding` | The least telemetry that answers the question: logs, then a viewer, then sampling that keeps failures | shipped | standard | R07f |
| `logging-libraries` | `coding` | Logging libraries per language: versions, trace IDs, redaction and OpenTelemetry severity | shipped | standard | R07b, R07d, R07f |
| `performance-and-concurrency` | `performance` | Profiling, flame graphs, data structures, async and threads | shipped | standard | R07, R07c, R07e |
| `caching` | `performance` | In-process and shared caches: expiry and invalidation, stampedes, negative caching, bounds, and cache libraries per language | shipped | standard | R07e, R07f |
| `benchmarking` | `performance` | Benchmark harnesses and their pitfalls, comparing runs with statistics, and catching regressions in CI | shipped | standard | R07c, R07e, R07f |
| `using-every-core` | `performance` | Splitting heavy work across processor cores: whether it pays, dividing it, how many workers, each language's way, vector code, memory layout and graphics cards | shipped | standard | R54 |
| `resource-budgets` | `performance` | Limits for memory, install size, startup, idle use, disk and network traffic: measuring each honestly, using RAM only where it buys speed, and checks that stop slow growth | shipped | standard | R55 |
| `optimizing-with-agents` | `performance` | AI agents making code faster than a person would have time to: the slow version as the reference, trying many versions, proof the answers match, and a timer the agent can't change | shipped | standard | R56 |
| `one-core-speed` | `performance` | More speed from one core: memory layout, compiler help, vector code that runs on every PC, fast Python for numbers, and ordinary graphics chips | shipped | standard | R57 |
| `windows-program-cost` | `performance` | What a Windows desktop program costs: start-up and Defender, desktop toolkits compared, size, job objects, and idle wake-ups | shipped | standard | R58 |
| `web-speed` | `performance` | Fast web pages and less traffic: Core Web Vitals, loading order, long tables, compression, sending only changes, and pages left open for weeks | shipped | standard | R59 |
| `proving-fast-code` | `performance` | Proof that a tuned version matches the simple one, keeping a candidate away from its judge, thread orderings, tuning settings, and what tuned code costs later | shipped | standard | R60 |
| `configuration` | `coding` | Layered config, environment variables, validation at startup, secret stores | shipped | standard | R04, R04b |
| `windows-and-linux` | `coding` | One program or script for Windows 11 and Linux, at home and at work: names and paths, folders, line endings, secret stores, scheduled runs, editions, rights and licenses | shipped | core | own practice |
| `architecture-and-design` | `architecture` | Principles, boundaries, decision records, diagrams, planning, refactoring | shipped | standard | R19, R19b |
| `tool-families` | `architecture` | Several programs of one organization: a map of who owns which fact, feeds between them, one look, shared code or not, starting and lining up tools | shipped | standard | none: built from primary sources and the owner's own tools |
| `from-request-to-tool` | `architecture` | From a request or an old spreadsheet to a small tool in use: hidden rules, build or not, estimates, a first version, matching old and new numbers, switching over | shipped | standard | R73 |
| `human-factors` | `human-factors` | The habits, notions and mindsets common to people that look odd or wasteful from outside but serve a purpose: what each is for, how to spot one before a design, an automation or an optimization removes it, and how to design with it. Loaded only by the few agents that design or change what people do; it never bends a factual finding | shipped | standard | R23, R23b, R23c |
| `studying-work` | `human-factors` | Finding what a step is for: watching and interviewing people at their work, goals and plans, how deep to go, and the traps that bend a study | shipped | standard | R23b, R23c, R23d |
| `cognitive-task-analysis` | `human-factors` | Finding the judgment and cues behind expert work: the Critical Decision Method, ACTA, what each produces and costs, and when it beats task analysis or a visit | shipped | standard | R23c, R23d |
| `checking-and-deciding` | `research-and-decisions` | Research framed by its decision, who is placed to know, checking quotes, studies, vendor claims and AI reports, sources that disagree, when to stop, reversible choices, premortems, and a first week on a new subject | shipped | core | own practice |
| `designing-experiments` | `research-and-decisions` | Finding out whether something is true by trying it, in a shop, a lab, an office or software: what to change and hold, how many runs and in what order, several factors at once, checking the gauge first, writing a test procedure, records, accepting a machine, A/B tests, and what a test can prove | shipped | on request | owner |
| `engineering-economics` | `research-and-decisions` | Whether spending pays: present and annual worth, rate of return, payback, real and nominal rates, US equipment write-offs for 2026 and 2027, sunk and overhead costs, break-even, make or buy, repair or replace, lease or buy, the cost of downtime, and what a test is worth | shipped | on request | owner |
| `usability-review` | `user-experience` | A heuristic review of a program's interface: status that's current, consistency, error prevention and recovery, recognition over recall, severity ratings | shipped | standard | R27, R27b |
| `windows-and-dialogs` | `user-experience` | When a window or dialog appears, modality, focus and stacking, no value shown before it's true, nothing hidden behind another, confirmation or undo | shipped | standard | R27, R27b |
| `settings-and-options` | `user-experience` | Defaults, presets, progressive disclosure, each setting in one place, and how many choices is too many | shipped | standard | R27, R27b, R29c |
| `gui-testing` | `user-experience` | Testing a GUI by machine, through accessibility interfaces and toolkit helpers, headless and on hosted Windows runners | shipped | standard | R27, R27b, R30c |
| `testing-with-people` | `user-experience` | Watching people use a program: tasks, think-aloud, how many people, SUS, cognitive walkthroughs, the evaluator effect, consent, and what an AI review can't replace | shipped | standard | R27b |
| `progress-and-notifications` | `user-experience` | Work that takes time: when to show nothing, a spinner or a bar, Cancel or Stop, background work, windows that open while loading, notifications and taskbar progress | shipped | standard | R27b |
| `interface-patterns` | `user-experience` | What a current interface is built from on each platform: design languages, stock components, layout and window sizes, dense screens, loading, empty, failed and offline states, and changes shown before the server confirms them | shipped | standard | R29, R29b, R29c |
| `forms` | `user-experience` | Forms: columns, required and optional, when to check, where errors go, keeping what was typed, long forms | shipped | standard | R29c |
| `tables-and-grids` | `user-experience` | Tables people work in all day: sorting, filtering, frozen parts, editing in place, keys, table or grid, and which component | shipped | standard | R29c |
| `changing-a-layout` | `user-experience` | Moving what people know: what it costs, steps or all at once, the way back, telling them | shipped | standard | R29c |
| `interface-text` | `user-experience` | Words on the screen: capitals per platform and element, button verbs, contractions, empty views | shipped | standard | R29b |
| `design-systems` | `user-experience` | Many screens kept consistent: inventory, shared components, lint, a catalog, AI-written screens | shipped | standard | R29b |
| `keyboard-and-commands` | `user-experience` | Keyboard shortcuts per platform, keys a web page leaves alone, command palettes | shipped | standard | R29b, R29c |
| `wall-displays` | `user-experience` | Screens nobody touches: text sized by viewing distance, fitting every likely resolution without scrolling, no hover-only meaning, calm status, a key for every coded mark, coming back after a reboot | shipped | core | R29b |
| `command-line-interfaces` | `user-experience` | Command-line programs for people and scripts: option syntax and help, output for people against scripts, color, prompts, dry runs, secrets off flags, and argument parsers; exit codes are `error-handling`'s | shipped | standard | R29, R29b |
| `feedback-loop` | `user-experience` | From user issues to fixes: feedback in the product, consented usage data, whether a fix helped, interfaces built to change | shipped | standard | R30, R30b, R30c |
| `crash-reporting` | `user-experience` | Crash reports from desktop programs: hooks, dumps, symbols, collectors a small team can host, a file sent by hand | shipped | standard | R30b, R30c |
| `user-help` | `user-experience` | Help that makes a program easy to learn: the interface explaining itself first, hint text and placeholders, tooltips and info buttons, errors linking to help topics, onboarding against help in context, empty states that teach, task-based and versioned help, each platform's F1 and Help menu, and measuring help; `--help` is `command-line-interfaces`', docs sites `documentation`'s | shipped | standard | none |
| `release-notes` | `user-experience` | Release notes for a program's users: what to write, where they see it, stores, downtime, telling the reporter | shipped | standard | R30c |
| `accessibility` | `visual-design` | WCAG 2.2 AA, the laws behind it and their dates, ARIA and the APG, keyboard, focus, contrast themes, motion and reflow, desktop accessibility APIs, screen readers, automated checkers and their limits, accessible documents | shipped | standard | R18, R29c, R20c |
| `internationalization` | `coding` | Unicode, locales, time zones, formats, right-to-left text | shipped | standard | R18, R30c |
| `privacy-and-compliance` | `security` | Personal data, retention, telemetry, obligations on software publishers, security contacts | shipped | standard | R18 |
| `software-licenses` | `security` | What each license asks, mixing them, notices, SPDX and REUSE, contributor sign-off, AI-written code | shipped | standard | R18 |

### C. Languages in current use

| Module | Skill | Covers | Status | Coverage | Research |
|---|---|---|---|---|---|
| `python-coding` | `coding` | Python 3, its toolchain and idioms | shipped | core | R09, R09b |
| `python-security` | `coding` | Python's untrusted-input calls: shells, `eval`, deserialization, SQL, archives, paths, tokens | shipped | core | R09, R09b |
| `python-versions` | `coding` | Moving to a newer Python, 3.15's features, and which checkers know them | shipped | core | R09b |
| `python-packaging` | `coding` | Build backends, license fields, dependency groups, trusted publishing to PyPI | shipped | core | R09b |
| `python-http-clients` | `coding` | Choosing a client, timeouts, size limits, company certificates, redirects | shipped | core | R09b |
| `javascript-coding` | `coding` | TypeScript, JavaScript, Node.js | shipped | core | R10, R10b |
| `javascript-security` | `coding` | Node.js input handling: shells, `eval`, prototype pollution, paths, ReDoS, SQL | shipped | core | R10, R10b |
| `html-coding` | `coding` | HTML, CSS, accessibility basics, forms | shipped | core | R10, R10b |
| `web-security` | `coding` | Browser-side security: output encoding, sanitizing, Trusted Types, CSP, SRI, `noopener` | shipped | core | R10, R10b |
| `http-headers-and-cookies` | `coding` | Response headers and cookies for internal and public sites, CORS, and reading them back live | shipped | standard | R10b |
| `web-platform-features` | `coding` | Browser features that replace a library or script, with Baseline states and fallbacks | shipped | standard | R10b |
| `csharp-coding` | `coding` | C# and .NET | shipped | core | R11, R11b |
| `csharp-security` | `coding` | C# deserialization, SQL, processes, batch files, paths, DLL search paths, analyzers | shipped | core | R11, R11b |
| `windows-desktop-apps` | `coding` | Windows desktop programs: toolkits, DPI, dark mode, data folders, single instance, notifications, crashes | shipped | standard | R41 |
| `windows-app-shipping` | `coding` | Windows desktop programs: freezing and publishing, signing, installers, updates, download warnings | shipped | standard | R41 |
| `linux-app-shipping` | `coding` | Shipping a desktop program on Linux: AppImage, Flatpak or a distribution package, menus and icons, updates, signing, and programs that call a tool inside a container | shipped | standard | R65, R78 |
| `python-web-apps` | `coding` | Small in-house web apps in Python: framework, SQLite and migrations, forms, two savers, jobs that survive a restart, sign-in, tests | shipped | standard | R69 |
| `qt-desktop-apps` | `coding` | Desktop programs with PySide6: threads, outside tools, clean closing, models and views, crashes, testing and shipping | planned | standard | R70 |
| `powershell-scripts` | `coding` | PowerShell 7 and Windows PowerShell 5.1 | shipped | core | R11, R11b |
| `powershell-security` | `coding` | PowerShell credentials, `Invoke-Expression`, batch-file arguments, execution policy, signing | shipped | core | R11, R11b |
| `bash-coding` | `coding` | Bash and POSIX sh | shipped | core | R15 |
| `bash-security` | `coding` | Bash and POSIX sh: guarded deletes, `eval`, arithmetic on input, secrets, input checks | shipped | core | R15 |
| `c-coding` | `coding` | C: standards and compilers, undefined behavior, ownership, bounds, checked I/O, porting | shipped | core | R12, R12b |
| `c-build` | `coding` | C built with Meson: options, the warning gate, hardening, sanitizers, analyzers | shipped | core | R12, R12b |
| `c-testing` | `coding` | C tests: frameworks, TAP, failing allocations, coverage, mutants, fuzzing | shipped | core | R12b |
| `c-msvc` | `coding` | C with Microsoft's compiler: flags, Meson, sanitizers, C standards, porting | shipped | standard | R12b |
| `c-security` | `coding` | C handling outside data: strings and buffers, format strings, overflow, paths, processes, output | shipped | core | R12, R12b |
| `vba-coding` | `coding` | VBA in Office applications | shipped | core | R16 |
| `go-coding` | `coding` | Go | shipped | standard | R25 |
| `rust-coding` | `coding` | Rust | shipped | standard | R25 |
| `cpp-coding` | `coding` | C++ | shipped | standard | R25 |
| `java-coding` | `coding` | Java | shipped | standard | R13 |
| `kotlin-coding` | `coding` | Kotlin | shipped | standard | R13 |
| `php-coding` | `coding` | PHP | shipped | standard | R13 |
| `ruby-coding` | `coding` | Ruby | shipped | standard | R13 |
| `config-formats` | `coding` | YAML, JSON, TOML, XML | shipped | standard | R15 |

### D. Languages from the past: read, maintain, modernize

| Module | Skill | Covers | Status | Coverage | Research |
|---|---|---|---|---|---|
| `legacy-languages` | `coding` | VB6, VBScript, classic ASP, .NET Framework, COBOL, RPG, Python 2, old PHP and batch files: support dates and the traps that change a result | shipped | core | R17 |

### E. Platforms and domains

| Module | Skill | Covers | Status | Coverage | Research |
|---|---|---|---|---|---|
| `windows-admin` | `operations` | AD, Group Policy, DNS/DHCP, certificates, file services, updates, hardening | shipped | core | R11, R11b, R42 |
| `active-directory-security` | `operations` | NTLM and LDAP signing, channel binding, certificate mapping, AD CS, gMSA and dMSA | shipped | core | R11b |
| `windows-server-upgrades` | `operations` | Upgrade paths, roles, replacing domain controllers, Extended Security Updates | shipped | core | R11b |
| `microsoft-365-admin` | `operations` | Entra ID and Microsoft 365 for a small company: the first settings to make, licenses, emergency accounts, the audit log, sharing and devices | shipped | core | R42 |
| `people-leaving` | `operations` | When a person leaves: the order across Active Directory and Entra ID, timings, what stays signed in, mailbox, files, keys, and an administrator leaving | shipped | core | R42 |
| `backup-and-recovery` | `operations` | Backups that restore: copies out of reach, restore tests, recovery targets, and the first day of ransomware | shipped | core | R42 |
| `internal-tools-on-windows` | `operations` | A web tool for 5 to 50 people on one Windows PC: running as a service, sign-in, HTTPS, health and data age, alerts, updates, going back, backups and a handover | shipped | core | R43 |
| `email-authentication` | `operations` | SPF, DKIM and DMARC under the 2026 standard, moving to reject, what Gmail, Yahoo and Outlook.com require, scanners and apps, reports and headers, DNS and mail-host moves | shipped | core | R44 |
| `payment-fraud-and-insurance` | `operations` | The first hour after a fraudulent payment, what a US bank can recover, a payment-change rule to adopt, cyber insurance applications and claims, and the lists to keep | shipped | core | R44 |
| `shop-floor-network` | `operations` | Old Windows machine controllers: edition and end dates, isolation, program transfer, scanning, vendor access, imaging and restore, and 911 duties for shop phones | shipped | core | R44 |
| `machine-data` | `operations` | Reading what shop machines already know: run time, starts, faults and alarms by MTConnect, OPC UA, a controller's files or a sensor, and storing them so the numbers can be trusted | shipped | standard | R62, R62b |
| `mixed-windows-linux` | `operations` | Windows 11 and Linux side by side: one PC with both, WSL and virtual machines, and sharing files, screens and printers | shipped | standard | R67, R67c |
| `linux-pcs-at-work` | `operations` | Linux desktops in a company on Active Directory and Microsoft 365: sign-in, control and proof, doing the job, and a trial | planned | standard | R67b |
| `endpoint-protection-and-response` | `operations` | A company's PCs: EDR and who watches it, a list of PCs, patching what Windows Update misses, and the first hours of a break-in | shipped | standard | R79 |
| `home-server-and-network` | `operations` | A home router, storage and self-hosted services, with backups and a way in from outside | planned | on request | R80 |
| `staying-up` | `operations` | Outage sheets, a second internet line and its failover test, UPS and shutdown, generators, a cloud vendor's outage and its credits, testing the plan, security questionnaires | shipped | core | R53 |
| `business-phones` | `operations` | 911 duties by role, locations for desk, wireless and remote phones, Teams and its survivable mode, copper retirement, porting, and fire alarm, elevator and burglar alarm lines | shipped | core | R53 |
| `excel-master` | `business-apps` | Workbooks from code: choosing openpyxl or XlsxWriter, formulas from code, cached values, validation, tables, dates, large files, checking the output | shipped | core | R16 |
| `excel-modeling` | `business-apps` | Workbooks people use: inputs, calculations and outputs apart, named inputs, check cells and review, accessibility, formulas written by hand (XLOOKUP, LET, LAMBDA, GROUPBY, TRIMRANGE, regex), whole columns, Python in Excel's limits, and moving to and from Sheets | shipped | core | R16, R16c, R20c |
| `office-themes-and-charts` | `business-apps` | Themes, themed charts and dark mode in Office files from code | shipped | core | R20c |
| `pdf-from-code` | `business-apps` | Tagged PDF and PDF/UA from code, checked with veraPDF | shipped | core | R20c |
| `power-query-and-dax` | `business-apps` | Power Query M and the data model: sources, query folding, refresh, DAX measures and time intelligence | shipped | core | R16, R16c |
| `office-scripts-and-add-ins` | `business-apps` | Office Scripts with Power Automate, Office JavaScript add-ins, custom functions and the unified manifest | shipped | core | R16, R16c |
| `microsoft-365-automation` | `business-apps` | Power Automate, Microsoft Graph, SharePoint and Outlook: choosing one, the permissions it needs, who owns a flow when someone leaves, and telling when it stops | shipped | standard | R63, R78 |
| `google-sheets-and-apps-script` | `business-apps` | Google Sheets workbooks people use and Apps Script: limits, named functions, `LET` and `LAMBDA`, protected ranges, Gemini in Sheets, triggers, quotas and `clasp` | shipped | core | R16c |
| `word-documents` | `business-apps` | Generating and filling Word templates | shipped | core | R16, R16b, R20c |
| `epicor-kinetic` | `business-apps` | BPM, BAQ, REST API v2, Functions, from public knowledge only | shipped | core | R16 |
| `epicor-engineering-data` | `business-apps` | Epicor Kinetic as the engineering record: the method tables' key, revisions and alternates, ECO groups, `DrawNum`, attachments, jobs as snapshots, what a CAD or nesting integration writes and in what order, and how to confirm a field in your own system | shipped | core | R33 |
| `epicor-data-and-reports` | `business-apps` | Bulk loads and their undo, report styles and data definitions, print routing, barcodes, labor and burden rates, when a job's cost is final, the monthly update test, cloud attachments, the configurator | shipped | core | R45 |
| `solidworks-automation` | `business-apps` | VBA and C# macros, documents, drawings, sheet metal, exports | shipped | core | R16 |
| `manufacturing-terms` | `manufacturing` | The glossary of fabrication, manufacturing and lean terms: fourteen domains in JSON Lines, a lookup and check script, and company maps onto its IDs | shipped | standard | R33 |
| `engineering-drawings` | `manufacturing` | Drawing standards and editions, title block and revisions, tolerances by process, ISO general tolerances, GD&T and datums, hole patterns, stack-ups, bend and weld notes, foreign prints, inch and metric, governing file, release checklist | shipped | standard | R33 |
| `cad-to-cut` | `manufacturing` | CAD to cutting table: flat pattern, DXF units, layers and contours, file revision, nesting, ProNest settings and versions, release and first-part checks, posting back to the business system | shipped | standard | R33 |
| `structural-and-wear-plate` | `manufacturing` | Choosing and specifying A36, A572-50, A514 and abrasion-resistant plate and its brands: strength against hardness, what a purchase order states, ISO equivalents, melt origin | shipped | standard | R34, R35 |
| `plate-cutting-and-machining` | `manufacturing` | Plasma, oxyfuel, laser and waterjet cutting of structural and wear plate, the heat-affected edge, cut quality, and drilling and machining hard plate | shipped | standard | R33, R34 |
| `plate-and-sheet-forming` | `manufacturing` | Press brake bending and rolling of sheet, structural and wear plate: radii and die openings, force, springback, K-factor tests, gauge thickness and galvanized coatings | shipped | standard | R33, R34, R38 |
| `welding-procedures` | `manufacturing` | Codes, WPS and PQR, preheat, heat input, filler and hydrogen control for structural and wear plate, dissimilar joints and welds under fatigue | shipped | standard | R35, R36, R37 |
| `wear-surfacing` | `manufacturing` | Hardfacing, chromium carbide overlay plate and liners: choosing by wear mechanism, buffer layers, check-cracking, abrasion tests and specifying an overlay | shipped | standard | R38 |
| `screen-media` | `manufacturing` | Woven wire, perforated plate and modular screen media: specifications, open area, hooks and deck tension, and field trials | shipped | standard | R33, R36, R37, R38 |
| `spring-wire` | `manufacturing` | Spring wire A227, A228 and A313 304: editions, strength by size, wrap and torsion tests, hook radii, stress relief, coatings and buying | shipped | standard | R39 |
| `tool-steel-tooling` | `manufacturing` | Steel for a shop's own press tooling: tool steel grades, hard surface on a tough body, heat treatment, buying, grinding and wear | shipped | standard | R39 |
| `plate-rolling` | `manufacturing` | 3-roll and 4-roll plate rolling: machine types, flats, cylinders and cones, capacity by grade, minimum diameter, AR plate, bend radius table | shipped | standard | R39 |
| `sheet-metal-forming` | `manufacturing` | Forming 10 to 22 gauge sheet: gauge tables, dies and radii, force, K-factor starting values, hems, flanges, holes near bends, coatings, folders | shipped | standard | R39 |
| `punching-and-perforating` | `manufacturing` | Punching and perforating sheet and thin plate: force, clearance, minimum holes, perforating distortion, galvanized and stainless, punched against drilled holes | shipped | standard | R39 |
| `plastics-forming` | `manufacturing` | Forming plastics, rigid PVC first: cold-bend limits, hot bending, memory and heat reversion, whitening, bend test plans, other plastics | shipped | standard | R39 |
| `cutting-process-settings` | `manufacturing` | Plasma and oxyfuel settings by thickness: reading cut charts, gases, pierce and edge-start limits, hole quality, thick AR preheat and postheat | shipped | standard | R39 |
| `wire-welding` | `manufacturing` | Welding small wire to plate: joints, GTAW settings, filler, spring wire and why not to weld it, stainless care, tests and which code | shipped | standard | R39 |
| `tool-steel-and-thick-plate-welding` | `manufacturing` | Repair welding of tool steel, welding thick AR and Hardox to 5 in, and preparing thermal-cut edges for welding | shipped | standard | R39 |
| `fasteners-and-finishes` | `manufacturing` | Bolt grades and substitutes, reuse, preload and vibration, galvanized and plated bolts, hot-dip galvanizing after fabrication, paint and powder, stainless pickling, mixed metals | shipped | standard | R33, R38 |
| `shop-quality` | `manufacturing` | Quality in a small shop: first piece, AS9102 and PPAP, gauges, calibration, certificates at receiving, nonconforming parts, root cause, sampling, control charts, records, ISO 9001, and what to leave out | shipped | standard | R33, R38 |
| `machine-upkeep` | `manufacturing` | Finding faults that come and go, proving a fix by counted starts, plasma table grounding and noise, maintenance by hours, spares and records | shipped | standard | R47 |
| `machine-safety` | `manufacturing` | Guarding by machine type, lockout, electrical approval and CE marks, noise, hexavalent chromium, hydrogen over water tables, who to call | shipped | standard | R46 |
| `buying-machines` | `manufacturing` | Buying new or used shop machines: order terms, power, fault current, floor and air, factory and floor acceptance, payment held back | shipped | standard | R46 |
| `work-instructions` | `manufacturing` | Work instructions and training people follow: detail, pictures, languages, teaching from them, and keeping them true | shipped | standard | R71 |
| `work-methods-and-layout` | `manufacturing` | How to arrange work, and what a standard time is made of: rating and allowances, work sampling, TMU, learning curves, takt and line balance, bottlenecks, Little's law, one worker on several machines, cells, aisles and layout, critical path, float, earned value, and the law on changing standards with a union | shipped | on request | owner |
| `stock-and-material-planning` | `manufacturing` | Trusted stock counts, plate remnants with their heat numbers, and planning what to buy | shipped | standard | R72 |
| `shop-safety-program` | `manufacturing` | Safety beyond the machine: cranes, slings and forklifts, hot work and fire, chemicals, electricity, air, and OSHA records | shipped | standard | R82 |
| `everyday-process-settings` | `manufacturing` | Starting settings for MIG on carbon steel and stainless, laser, waterjet, drilling, milling and turning, and the test piece that proves them | shipped | standard | R83 |
| `quoting-and-selling` | `manufacturing` | Building a price, what a quote must say, tariffs, export control and sales tax, freight and packing | shipped | standard | R84 |
| `precision-measurement-and-flaw-detection` | `manufacturing` | A part that passes here and fails at the customer, heat and error budgets, a hole pattern that won't line up, plate thickness and flatness, CMMs, strain gauges, and finding cracks: dye, magnetic particle, ultrasonic, X-ray, eddy current, who may do it | shipped | on request | owner |
| `reading-electrical-prints` | `mechanical-and-electrical-engineering` | Ladder diagrams, schematics, one-lines and wiring diagrams, tags and cross-references, US and IEC styles, emergency-stop circuits, and how an AI tool reads a print without inventing wires | shipped | on request | owner |
| `reading-fluid-schematics` | `mechanical-and-electrical-engineering` | Air, hydraulic, gas and coolant drawings: valve boxes and ports, cylinders, check valves and accumulators, P&IDs, and what stays under pressure | shipped | on request | owner |
| `plc-and-machine-networks` | `mechanical-and-electrical-engineering` | Wires to PLC addresses, ladder contacts, sinking and sourcing, forces and saved programs, safe torque off, emergency stops, and EtherCAT faults | shipped | on request | owner |
| `tracing-a-machine-fault` | `mechanical-and-electrical-engineering` | Who may test, proving a circuit dead, splitting a circuit in half, what a reading means, stray voltage, tripped breakers, and marking up a print | shipped | on request | owner |
| `applied-mathematics` | `mechanical-and-electrical-engineering` | Angles between plates, valleys and rotations, flat patterns, vector and multivariable calculus, matrices, curve and circle fits, optimizing and integrating, and a math library that reports success with a wrong answer | shipped | on request | owner |
| `differential-equations` | `mechanical-and-electrical-engineering` | Ordinary and partial differential equations by hand or code: choosing a solver, stiffness, tolerances, impacts and events, boundary-value problems, stability limits, grid convergence, and proving your own code | shipped | on request | owner |
| `equations-and-theory` | `mechanical-and-electrical-engineering` | Which equation, theorem, law or theory an answer rests on, what each symbol means, when it holds and fails, who says so, whether a rule of thumb is true, and filing a new one; a lookup across every field here | shipped | on request | owner |
| `engineering-calculations` | `mechanical-and-electrical-engineering` | Making a calculation others can rely on: units, pound-force and pound-mass, significant digits, uncertainty, safety factors, independent checks, what to record, when a licensed engineer must sign, and AI tools doing engineering | shipped | on request | owner |
| `statics-and-strength` | `mechanical-and-electrical-engineering` | Will it hold: reactions, frames, slings, beams, columns and shells that buckle, combined stress, bolt preload, weld fatigue, and whether a finite-element stress can be believed | shipped | on request | owner |
| `dynamics-and-vibration` | `mechanical-and-electrical-engineering` | Things that move or shake: linkages, cams, gears and inertia, natural frequency, mounts and springs, vibrating screens, G and stroke, coasting through resonance, balancing a fan, and measuring vibration | shipped | on request | owner |
| `circuits-and-motors` | `mechanical-and-electrical-engineering` | Three-phase power and motors: wire and overload sizing, voltage unbalance, a motor that runs hot, drives above base speed, long motor leads, bearing currents, open neutrals, harmonics, capacitors, and fault current | shipped | on request | owner |
| `heat-transfer` | `mechanical-and-electrical-engineering` | How hot, how fast: cooling plate or castings, preheat and weld cooling time, quenching, radiation and emissivity, infrared thermometers that read wrong, insulation, and surfaces people may touch | shipped | on request | owner |
| `thermodynamics-and-fluids` | `mechanical-and-electrical-engineering` | Compressed air, leaks and their cost, receivers, pressure and leak testing, stored energy, pumps and cavitation, cylinder gases, flames, steam and humid air, and property programs | shipped | on request | owner |
| `controls-and-signals` | `mechanical-and-electrical-engineering` | Loops that hunt or overshoot, PID tuning and units, scan time, windup, filters, sampling and aliasing, vibration spectra, shield grounding, and noise from drives and plasma starts | shipped | on request | owner |
| `electronics` | `mechanical-and-electrical-engineering` | Circuits on a board: data sheets, op-amps, bridges, thermocouples, RTDs, 4-20 mA, ADC accuracy, MOSFET drive and heat, regulators, capacitors under voltage, inductors, flyback, TVS, grounding, layout, ESD, isolation, termination, oscilloscope safety, lithium cells, what needs a listed product | shipped | on request | owner |
| `numerical-methods` | `mechanical-and-electrical-engineering` | Getting a trustworthy number out of a computer: float32 and GPU precision, comparing decimals, linear systems, least squares, sparse and iterative solvers, eigenvalues, rank, splines, roots, optimizers that stop at the start, derivatives, seeds, results that differ between machines, and undoing a blur | shipped | on request | owner |
| `systems-and-energy` | `mechanical-and-electrical-engineering` | A whole machine or process: where the energy goes, whether a savings, COP or efficiency claim can be true, how fast coupled parts settle, and building, shrinking or checking a model that mixes mechanical, electrical, fluid and thermal parts; scale models, exergy | shipped | on request | owner |
| `property-data` | `mechanical-and-electrical-engineering` | A number for a material or fluid: density, specific heat, conductivity, expansion, emissivity, viscosity, vapor pressure or stiffness of metals, plastics, glass, concrete, wood, air, water, steam, oils and refrigerants; converting Btu forms, interpolating, whether a table value can be trusted, and where to look up more | shipped | on request | owner |
| `machine-design` | `mechanical-and-electrical-engineering` | Sizing, choosing or fixing shafts, rolling and plain bearings, gears, belts, chains, couplings, seals, brakes, springs and power screws; bearing fits and clearance, grease amount and interval, minimum load, vibrating duty, alignment, press fits, tolerance stack-ups, reading a maker's catalog | shipped | on request | owner |
| `fatigue-and-fracture` | `mechanical-and-electrical-engineering` | Why a part cracked or snapped, and how long a crack has: stress-life, strain-life, notches, rainflow and damage sums, multiaxial loads, corrosion fatigue, toughness, crack growth and inspection intervals, cold brittle steel, Charpy, hydrogen cracking, creep, reading a fracture surface, keeping the evidence | shipped | on request | owner |
| `engineering-materials` | `mechanical-and-electrical-engineering` | Picking a metal, plastic, rubber, ceramic or coating, or why one failed: phase diagrams, hardenability, tempering ranges, stainless, duplex, aluminum and welding, cast iron, brass, creep, moisture, wear against corrosion, galvanic pairs, hardness conversion, typical and minimum values, certificates, printed parts | shipped | on request | owner |
| `friction-and-wear` | `mechanical-and-electrical-engineering` | Why something sticks, squeals, seizes or wears out: friction coefficients, stick-slip, abrasion, galling, erosion, fretting, Archard's wear equation, what a wear test can promise, a fair wear trial, oil film and viscosity at speed, grease mixing, coatings, and reading a worn surface | shipped | on request | owner |
| `chemistry-and-corrosion` | `mechanical-and-electrical-engineering` | Moles, ppm, pH, limiting amounts, reaction heat and runaway, data sheets, chemicals never to mix; corrosion rates, pits, mixed metals, stainless cracking, insulated pipe, concrete, soil, zinc life, coatings, pickling, cathodic protection, cooling and boiler water | shipped | on request | owner |
| `polymers-and-rubber` | `mechanical-and-electrical-engineering` | Plastics, rubber, cast urethane and adhesives: glass transition, creep, Shore hardness, pad stiffness and shape factor, polyester or polyether, hydrolysis, NCO ratios, chemical charts, bonding to steel, seal and shelf life, UV, unknown plastics, hot melt burns, isocyanates | shipped | on request | owner |
| `finite-elements` | `mechanical-and-electrical-engineering` | Finite-element simulation, FEA: element choice, locking and hourglassing, restraints, loads, bonded contact, bolts and welds in a model, mesh convergence, averaging, buckling, modes, heat stress, checking a result or someone's report, CAD simulation, CalculiX, PrePoMax, FreeCAD, code_aster | shipped | on request | owner |
| `electromagnetism-and-power` | `mechanical-and-electrical-engineering` | Fields and power supply: Gauss, Ampere, Faraday, skin effect, a wire as an antenna; per unit, transformers, inrush, harmonics, generators, power factor, voltage drop, breaker coordination, arc flash, grounding and bonding, ground rods, lightning, surge, electrical noise, lifting magnets | shipped | on request | owner |
| `reliability-and-risk` | `mechanical-and-electrical-engineering` | How often equipment fails and what to do about it: MTBF, bathtub curve, series, parallel and backup units, common cause, availability, planned or condition-based replacement, how many spares, FMEA and action priority, fault trees, bow-ties, risk matrices, root cause without blame, and PL and SIL in outline | shipped | on request | owner |
| `transforms-and-partial-differential-equations` | `mechanical-and-electrical-engineering` | Laplace and Fourier transforms, separable equations, heat, wave and Laplace equations, Bessel and Legendre, which method fits which edges: how long a thick plate takes to cool through, a panel's natural frequencies, a tank that empties, a sensor's lag, ringing near a jump | shipped | on request | owner |
| `circuits-logic-and-power` | `mechanical-and-electrical-engineering` | A circuit misbehaving on a machine or bench: a sensor that reads wrong, a relay or solenoid that chatters, a supply that sags, a drive that trips, a phantom voltage, phases out of balance; picking node, Thevenin, transient, phasor or logic methods and the meter or scope reading that proves each | shipped | on request | owner |
| `mechanisms-gears-and-robots` | `mechanical-and-electrical-engineering` | Picking or fixing something that moves on purpose: a gearmotor for an indexing table, inertia ratio, backlash, a gantry that loses position or racks, a chain that jumps, a gearbox that runs hot, a linkage, cam or planetary ratio, a robot's reach, payload, grip and singularities, and the current robot standard | shipped | on request | owner |
| `fluid-mechanics` | `mechanical-and-electrical-engineering` | A pump that won't make its flow, air pressure that sags at a tool, a slow air cylinder, dust left in a duct or a weak hood, a wash, coolant or spray line, water hammer, drains, a flow meter you doubt, pipe and fitting losses, or whether a CFD study is worth it | shipped | on request | owner |
| `power-cycles-exchangers-and-hvac` | `mechanical-and-electrical-engineering` | Heating, cooling or ventilating a shop: a cold shop, makeup air, an overheating control cabinet, a chiller that trips, sweating steel or air lines, an open door, heat exchangers, boilers, engine, steam and refrigeration cycles, or the US refrigerant, furnace and SEER2 rules in force | shipped | on request | owner |
| `product-design-and-process-choice` | `mechanical-and-electrical-engineering` | Turning a customer's words into requirements, picking a concept, design reviews, weld or bend, casting to weldment, cutting a part's cost without weakening it, a part that keeps breaking, cast, forge, mold, machine or print by quantity, prototypes, guards, warnings | shipped | on request | owner |
| `trusses-frames-and-structures` | `mechanical-and-electrical-engineering` | The forces in something that holds something up: truss, machine stand, skid, frame, beam on several supports, bracket on a column; sway and bracing, a beam that could roll over sideways, uneven feet, a member cut out, load and bending together, and holding it up while it's built or taken down | shipped | on request | owner |
| `stress-and-deflection` | `mechanical-and-electrical-engineering` | The stress inside a part and how far it moves: bent bracket, frame rail with a hole, channel that twists, panel that pops, tube that kinks, plate under pressure, thick wall, hole or notch, stress left by bending or welding, a strain gauge that disagrees with the sum; Mohr's circle, energy methods | shipped | on request | owner |
| `platforms-racks-and-lifting-frames` | `mechanical-and-electrical-engineering` | Built things a rule governs: storage platform, mezzanine, stair, guardrail, changed pallet rack, canopy uplift, anchors in concrete, gantry or hoist beam, spreader bar, lifting beam, lifeline or tight cable, chains and straps on a trailer; what each must hold, what fails first, and who signs | shipped | on request | owner |
| `linux` | `operations` | Administration and troubleshooting across distributions | shipped | standard | R15 |
| `networking-security` | `operations` | Firewalls, segmentation, IDS, VPN, Wi-Fi, DNS | shipped | standard | R15 |
| `docker-containers` | `operations` | Dockerfiles, Compose, hardening, registries | shipped | standard | R15 |
| `log-analysis` | `operations` | Event logs, crash dumps, journals, application logs | shipped | standard | R07 |
| `optimization-and-scheduling` | `optimization-and-scheduling` | Solvers, business rules as constraints, the human factors in plans, with `human-factors` | shipped | standard | R28, R23, R28b, R28c |
| `plan-checking` | `optimization-and-scheduling` | Checking what a solver returns and testing a planner: an independent checker, runs stopped at a limit, reproducible runs, published instances as oracles | shipped | standard | R28, R28b, R28c, R23d |
| `rosters-and-replanning` | `optimization-and-scheduling` | Rosters and plans people work to: fairness across people, skills and cross-training, worker-dependent setups, objective weights, and re-planning without churn | shipped | standard | R28c, R23d |
| `dispatching-rules` | `optimization-and-scheduling` | Simple priority rules against a solver, when each wins, and combining them | shipped | standard | R23d |
| `overrides-and-slack` | `optimization-and-scheduling` | People changing a plan, recorded and learned from; load limits, buffers and quoted dates | shipped | standard | R23d |
| `simulation` | `optimization-and-scheduling` | Testing a planner on a simulated shop, with paired repeats and planted faults | shipped | standard | R23d |
| `linux-gaming` | `linux-gaming` | Proton, Steam, handhelds | shipped | on request | R15, R15b |
| `ethics-and-responsibility` | `humanities` | A hard choice at work: a danger kept quiet, an overruled safety concern, whistleblower deadlines, refusing dangerous work, conflicts of interest, who answers for AI work, and using an ethical theory | shipped | on request | owner |
| `making-a-case` | `humanities` | Getting a decision: a one-page argument, answering the best objection, changing a mind, negotiating a price or pay, warnings buried in slides, and what persuasion research really shows | shipped | on request | owner |
| `history-of-technology-and-failure` | `humanities` | What accident reports really found, from Hyatt Regency and Challenger to Therac-25 and the 737 MAX, where standards and factories came from, and five questions for any change | shipped | on request | owner |
| `sociology` | `humanities` | Why a group behaves as it does: ignored rules, unreported near misses, shifts that don’t talk, surveys, generations, and which famous experiments held up | shipped | on request | owner |
| `german` | `humanities` | Learning and using German to B1: four semesters, word order, gender, cases, tenses, the 2024 spelling rules, Austria and Switzerland, exams, and checking German an AI tool wrote | shipped | on request | owner |
| `technical-german` | `humanities` | German on a machine: manuals, warning words, parts lists, electrical and DIN drawings, EU manual rules from 2027, a shop word list, and checking a translation | shipped | on request | owner |
| `music-and-recordings` | `humanities` | Listening closely, comparing files and masters, hi-res and loudness claims, which release you have, tagging classical and jazz, and when an old recording is free to use | shipped | on request | owner |
| `triathlon` | `humanities` | A first triathlon or the next one: a 14-week plan, how hard and how much, open-water safety, wetsuit rules, fueling, tapering, and training advice that failed its tests | shipped | on request | owner |
| `optical-drives` | `optical-discs` | Drives as hardware from Linux: identifying, settings, permissions, quality scans | shipped | on request | R49 |
| `drive-profiles` | `optical-discs` | Testing any drive and recording what it does: a baseline script, a status for each claim, where drive data lives, and a finished example | shipped | on request | owner, R49 |
| `drive-study` | `optical-discs` | Working out an undocumented drive: the method, risk levels, which files help, what every drive shares, and scripts that watch a speed and compare rips | shipped | on request | owner |
| `drive-firmware` | `optical-discs` | Buying a drive, boards and rebadges, USB adapters, who can flash a drive, and the flashing programs | shipped | on request | R49 |
| `audio-cd-ripping` | `optical-discs` | Ripping audio CDs on Linux, what each check proves, damaged discs, gaps and hidden tracks | shipped | on request | R50 |
| `video-and-data-discs` | `optical-discs` | Imaging and rescuing discs, video tools, the law on protected ones, writing, checking and how long discs last | shipped | on request | R51 |
| `kubernetes` | `operations` | Clusters, workloads, Pod Security, the Gateway API, Helm | shipped | on request | R15, R15b |
| `cloud` | `operations` | Azure, AWS and Google Cloud: identity, logs, encryption, budgets, baselines | shipped | on request | R15, R15b |
| `infrastructure-as-code` | `operations` | Terraform and OpenTofu: state, secrets, testing, scanners; Bicep not yet | shipped | on request | R15, R15b |

### F. Output and presentation

| Module | Skill | Covers | Status | Coverage | Research |
|---|---|---|---|---|---|
| `default-look` | `visual-design` | One ready-made look for public apps, pages, documents and pictures: a stylesheet and a sample | shipped | standard | The owner's request, 2026-12-28 |
| `visual-theme` | `visual-design` | Design tokens, palettes, contrast, Office colors | shipped | standard | R20, R20b, R20c |
| `dark-mode` | `visual-design` | Dark surfaces per platform, accents and shadows, following the system, reading and eye-strain evidence, WCAG 3 and APCA | shipped | standard | R20, R20b |
| `type-and-fonts` | `visual-design` | Font stacks, web fonts without layout shift, size, line length and spacing, tabular figures, the Open Font License | shipped | standard | R20, R20b |
| `data-visualization` | `visual-design` | Accessible charts, palettes, charting libraries, provenance | shipped | standard | R20, R20b, R20c |
| `choosing-charts` | `visual-design` | Which chart for which data, axes, uncertainty and missing data | shipped | standard | R20b |
| `readable-charts-and-dashboards` | `visual-design` | How much data to show, labels, order and number format; planning a dashboard | shipped | standard | R20b |
| `accessible-charts` | `visual-design` | Text alternatives, tables, keyboard, sound, and what each chart library exposes | shipped | standard | R20c |

## Rebuilding the owner's older skills

The owner's account holds 34 skills of their own, older than this repository. 28 are rebuilt
here as modules of the skills above, 3 are already replaced (`git-workflows`,
`project-bootstrap-and-audit`, and `markdown-standards` by `house-style`), and 3 retire into
shared tools (`skill-orchestrator`, `skill-stress-tester`, `code-planner`). Nothing is copied:
none of their examples has ever been run, none of their facts has a source, and five hold
company detail. The owner approved rebuilding them in answers 44 to 49 of 2026-10-15, and on
2026-10-16 left their division to this repository.

| Old skill | Its new home |
|---|---|
| `code-standards` | `coding`'s `SKILL.md` (the contract), then `code-style`, `input-handling`, `configuration`, `error-handling` and `architecture-and-design` |
| `python-coding`, `javascript-coding`, `html-coding`, `csharp-coding`, `powershell-scripts`, `bash-coding`, `vba-coding`, `go-coding`, `rust-coding`, `php-coding`, `ruby-coding` | `coding`, one module each, under the same names |
| `error-handling` | `coding`'s `error-handling` |
| `testing-patterns` | `testing` |
| `api-patterns` | `architecture`'s `api-patterns`; its Epicor material goes to `epicor-kinetic` |
| `sql-craftsman` | `data`; its Epicor material goes to `epicor-kinetic` |
| `windows-admin`, `docker-containers`, `networking-security` | `operations`, one module each |
| `linux-troubleshooting` | `operations`' `linux`; its gaming material goes to `linux-gaming` |
| `log-parser` | `operations`' `log-analysis`; its Proton material goes to `linux-gaming` |
| `excel-master` | `business-apps`; its charts and colors go to `visual-design` |
| `epicor-bpm` | `business-apps`' `epicor-kinetic`, with the company's detail in the private companion |
| `solidworks-automation` | `business-apps` |
| `procedure-generator` | `business-apps`' `word-documents`, with the company template in the private companion |
| `my-theme` | `visual-design`'s `visual-theme`, with the company palette in the private companion |
| `human-factor-audit` | `human-factors` and `optimization-and-scheduling` |
| `linux-gaming` | `linux-gaming` |

Each topic the old skills held twice gets one home: boot and Secure Boot in `linux`, Steam and
Proton in `linux-gaming`; the PowerShell 7 against 5.1 rules in `powershell-scripts`, which
`windows-admin` cites; client deployment by Group Policy in `windows-admin`; and chart choice and
palettes in `visual-design`, not in `excel-master`.

1. **Shared tools first, each its own pull request:**
   - the intake, filed as a dated research result with company detail and repository names
     taken out, listing for each old skill what its successor must cover, its lessons, and its
     defects not to repeat. Wave 1's was filed on 2026-10-26, in
     [research/runs/2026-10-26-intake-wave-1.md](research/runs/2026-10-26-intake-wave-1.md);
   - the module template, and `skillcheck` checks for modules: unique names, one home each,
     the template's sections, and facts read from inside each module, with `git-workflows` and
     `house-style` converted to modules. Shipped 2026-10-16;
   - a listing budget for about 20 skills, in place of room for 100. Shipped 2026-10-16;
   - an example checker in CI that runs each language's own tool on every code block. Shipped
     2026-10-21 as `skillcheck --examples`;
   - one trigger-test runner, which checks in Claude Code that a request reached the right skill
     and that the skill read the right module; on claude.ai the owner tries the same requests
     by hand, from a list the session gives them. Shipped 2026-10-21 as `skillcheck --triggers`
     and `--tries`. Its first run, on `gitignore`, found none of its four requests loading
     `git-workflows`, so the descriptions were to be tuned against it before the rebuilds.
     Closed on 2026-11-16 by the owner's answer: the trigger runs each module's review makes
     since then do this tuning;
   - `skillcheck --move` and its record of moves, renames and removals. Shipped 2026-10-16;
   - `skill-builder`, from `skill-creator`'s method under its license, and the stress tester's
     two good checks: content safety, and compiling every code block. Shipped 2026-11-11 as
     `agent-engineering`'s module.

   The pairing map (answer 33 of 2026-10-13) shrinks to the pairs between skills, such as
   `coding` with `testing`, which each router names; pairs within a skill are its router's
   table.
2. **Research, in waves:** the owner runs each wave's prompts, and each result is checked
   against its sources before it's used.
3. **Rebuilds, one pull request per skill and wave:**

   | Wave | Research | Skills and modules | Old copies deleted when it ships | Status |
   |---|---|---|---|---|
   | 1 | R15, R09, R11, R10 | `coding` with its contract, `bash-coding`, `python-coding`, `powershell-scripts`, `csharp-coding`, `javascript-coding`, `html-coding` | the six old language skills | Shipped 2026-10-26 in release 0.1.22. The six old copies are deleted |
   | 2 | R06, R06b, R07, R14, R19, R23, R28 | `testing`; `coding`'s `error-handling`; `operations`' `log-analysis`; `data`; `architecture`'s `api-patterns`; `human-factors`; `optimization-and-scheduling` | `testing-patterns`, `error-handling`, `log-parser`, `sql-craftsman`, `api-patterns`, `human-factor-audit` | Shipped 2026-11-11, except `data` and `api-patterns`, built 2026-12-03. Deleted: `testing-patterns`, `error-handling`, `log-parser` and `human-factor-audit`. The successors of `sql-craftsman` and `api-patterns` have shipped; no deletion of either is recorded |
   | 3 | R16, R11 | `coding`'s `vba-coding`; `business-apps`; `operations`' `windows-admin` | `vba-coding`, `excel-master`, `epicor-bpm`, `solidworks-automation`, `procedure-generator`, `windows-admin` | `windows-admin` shipped early, on 2026-11-11, and its old copy is deleted. `vba-coding`, `excel-master`, `epicor-kinetic` and `solidworks-automation` built on 2026-11-26, from the intake in [research/runs/2026-11-26-intake-wave-3.md](research/runs/2026-11-26-intake-wave-3.md); they shipped 2026-11-30 in release 0.1.39. Deleted: `vba-coding`, `excel-master` and `epicor-bpm`. `procedure-generator`'s successor is the private companion's `samscreen-documents` |
   | 4 | R25, R13, R15, R20 | `coding`'s `go-coding`, `rust-coding`, `php-coding`, `ruby-coding`; `operations`' `docker-containers`, `linux`, `networking-security`; `visual-design` | those seven, `linux-troubleshooting`, `my-theme` once the company palette is in the private companion, and last `code-standards` | Shipped early: `docker-containers`, `linux` and `networking-security` on 2026-11-11, and `visual-design` on 2026-11-16. Deleted: `docker-containers` and `networking-security`. No deletion of `linux-troubleshooting` is recorded, and `my-theme` stays. `php-coding`, `ruby-coding`, `go-coding` and `rust-coding` shipped on 2026-12-03, from R13 and R25; no deletion of the old `go-coding` and `rust-coding` is recorded |
   | When needed | R15, R15b | `linux-gaming` | `linux-gaming` | Shipped 2026-12-03, from R15b |

   The Status column is as of 2026-12-28, with each deletion as `docs/decisions.md` records it
   (2026-10-26, 2026-11-11 and 2026-11-30).

   Each rebuild takes the old skill's topics from the intake, writes from primary sources with
   dated facts, makes every example pass the checker, and gets a fresh review and its trigger
   tests. Before it merges, the owner deletes the old copies the table names from claude.ai, in
   their own settings and in the organization library's inventory, because the merge reaches
   chat through the plugins' sync of `main` (2026-10-26), for an account that added this
   repository as a personal marketplace. The organization's catalog is pinned, so the owner's
   claude.ai tries wait until its pins move to the release. The release then reaches cloud sessions
   through the release's hook. `code-standards` goes last because the old language skills,
   `docker-containers` and `networking-security` say they must read it first.

4. **Colleagues:** as of 2026-10-16, the organization's library installed all 28 of the
   owner's old skills then on claude.ai for everyone in the organization, where colleagues use
   claude.ai and Claude Code. Since then the owner has deleted 16 old copies as their
   successors shipped, by 2026-11-30 (`docs/decisions.md`), so fewer remain.
   The waves table names them. Deleting an old copy takes it from colleagues too. The owner
   chose to keep deleting each old copy as its successor ships, and to have colleagues add
   this repository's plugins themselves (2026-10-16).

**What the owner decided:**

- **Examples CI can't run** (VBA, SOLIDWORKS, Epicor, Power Query, DAX): CI checks what it can
  parse, the owner runs each once, and the skill records the version and date it was proven on
  (44).
- **`my-theme`'s palette is the owner's employer's,** so it stays on the account, and
  `visual-theme` publishes no palette from it (46).
- **PowerPoint and PDF** are left to Anthropic's `pptx` and `pdf` skills (47), apart from PDFs
  written by code, in `pdf-from-code`, and Office themes and charts, in
  `office-themes-and-charts`.
- **Old copies with known dangerous examples** stay on until their successors ship (48).
- **Every skill works in Claude Code first and on claude.ai too,** with extra effort where it
  takes some. Descriptions are capped at 250 characters (2026-10-15). The room for 100 skills
  decided then is replaced by about 20 skills with modules (2026-10-16), and the listing budget
  follows in the shared tools.
- **The Claude Code exclusion list:** a file in this repository names the skills, Anthropic's
  and the owner's, that load on claude.ai but not in Claude Code. The bootstrap skill writes
  it into each repository's `.claude/settings.json` as `skillOverrides`, which Claude Code
  applies to synced skills, tested here on 2026-10-15. It starts with `procedure-generator`,
  `markdown-standards`, the three retired skills, and Anthropic's skills the owner doesn't use
  in repositories. Its bootstrap step shipped in standard v0.45.0.
- **Anthropic's skills:** `docx`, `xlsx`, `pptx` and `pdf` stay on. `skill-creator` stays as a
  reference, on in this repository only, unless `skill-builder` replaces it (2026-10-15).
- **Company material,** such as the company theme, template and the Epicor and SOLIDWORKS
  detail, goes in a private companion repository with the same tools and checks, not here
  (2026-10-15). It was set up on 2026-10-16, running this repository's checks at a pinned
  release. Its four planned company skills become modules of one company skill, by the rules
  above, in a change of its own there.

## Lessons waiting for their module

None is waiting on 2026-12-28.

What live repositories taught that belongs to a module not built yet, or to a shipped module
that hasn't taken it in, marked "waiting, module shipped". Each module takes its lessons in
when it's built, and its reasons cite them. A lesson taken in moves to the archive, where its
number still resolves: the 52 of L1 to L57 taken in by 2026-11-16 are on the `archive`
branch at `archive:2026-11-16/roadmap-lessons-taken-in.md`, and the 26 taken in by 2026-12-03,
L21, L22, L33, L34, L51 and L59 to L79, at `archive:2026-12-03/roadmap-lessons-taken-in.md`.

- **L58, `wall-displays`, taken in 2026-12-05 (moves to the archive with the next batch):** a screen
  nobody touches sizes every element that changes a decision by viewing distance, not only the
  headline number; fits without scrolling at 1280x720, 1366x768, 1920x1080 and 3840x2160,
  operating-system scaling included; carries no meaning in a hover tooltip; shows no seconds or
  countdowns in the periphery; keys every coded mark on the same screen; and comes back by itself
  after a reboot. One audited display showed 5 of its 10 rows at 1366x768, put its unit only in a
  tooltip, and needed a password typed after every reboot.

## Rebuilding `project-bootstrap-and-audit`

The standard stops being one separate document. Its content becomes the skill's own parts, one
piece at a time. Each piece moves its sections out of the standard file in the same commit, and
is checked against the version before it by parity runs
([docs/testing-the-skill.md](docs/testing-the-skill.md)). The decision is in
[docs/decisions.md](docs/decisions.md).

What it becomes:

- **`SKILL.md`:** the procedure. That's the jobs, the phases, the two stops and the report.
- **`references/`:** one topic each:
  - standing rules, vocabularies, the environment, facts and the self-check;
  - the phases, and one file per dimension;
  - new projects and the starter files;
  - the configuration file map, file governance, the release gate and cross-repository
    contracts;
  - `keeping-current`, the skill's one module, shipped in v0.53.0;
  - `other-tools.md`, which says how to use the skill with other AIs and lists each Claude
    Code-only feature with what it does.
- **`assets/`:** the starter files as tested templates, and the run report's skeleton and schema.
- **`scripts/`:** the mechanical checks, in Python with the standard library only.

Rules for the rebuild:

- Nothing is lost: each piece's pull request lists every rule it moved and where it went.
- A reference never links to another reference.
- No rule lives in two places.
- Frontmatter uses only the Agent Skills fields.
- A Claude Code-only feature is marked where it's used.

Findings F1 to F167 on the standard, each applied by v0.49.1 apart from F165, are on the
`archive` branch at `archive:2026-11-16/roadmap-standard-findings.md`, with the runs that
found them. The pieces table below names the findings each piece places.

Live runs on the owner's repositories come between pieces. Each report is triaged as
[docs/testing-the-skill.md](docs/testing-the-skill.md) describes, and what it finds is fixed
before the next repository's run.

One finding is still open, from the two audits of 2026-10-27:

- **F165, planned:** an audit reads *Before you start*, *The run*, *File governance* and, with a
  second repository, *Cross-repository contracts*: about 3,600 of v0.48.2's 6,534 lines, while
  adherence may decay as a session lengthens. *The run* is split by dimension, so a run reads
  the dimension it's rating, or each dimension opens with a short checklist naming each rule's
  line. It's a restructure of its own, beside R22's work on the routing table, and the rebuild's
  one file per dimension, above, is where it lands.

Applied since the archive was cut:

- **F168, in v0.49.2:** *Language toolchains* says PowerShell 7.4 and 7.5 and .NET 8 and 9
  ended on 2026-11-10, and names .NET 11 as an STS beside 10, the LTS; approved 2026-11-16.
- **F169, in v0.50.0:** dimension 8 takes R21's verified claims, below, as rules on dependency
  trees, names, unused ones, support and age gates; approved 2026-11-16.
- **F170, in v0.52.0:** where a report is kept follows who owns the audited repository: a
  personal one's stays in it or the session, never in a company's report repository, or the
  reverse; asked for by the owner 2026-11-17.
- **F171, in v0.52.1:** Scorecard runs twenty checks, not nineteen, and its caveat takes R21b's
  145K-package association with fewer vulnerabilities; approved 2026-11-30.
- **F172, in v0.52.2:** dimension 8's hallucination rate takes the cited paper's revised 3.6% to
  5.0% of package mentions; approved 2026-12-01.
- **F173, in v0.52.3:** *Language toolchains*' Rust row names 1.100.1 and says what Cargo says
  about `Cargo.lock` for libraries; approved 2026-12-03.
- **F174, in v0.53.0:** a new job, *keep current*, in the skill's `keeping-current` module;
  approved 2026-12-28.
- **F175 and F176, in v0.53.1:** *Language toolchains*' Rust and PowerShell rows, and a CI
  template whose test count took skipped tests for run; approved 2026-12-28.

The owner asked for one more rule, researched before it's written:

- **Fewest dependencies, newest versions:** a repository the standard sets up or audits runs on
  as few dependencies as possible, each at its newest version, so there's less to keep current
  and less for CI and dependency tools to check. R21 tests the aim against the evidence, and
  asks where it needs a limit. Its checked result goes into the standard as a change of its
  own, in dimensions 2, 6 and 8 and in what a new project starts with, so the pieces move text
  that already carries it. Dimension 8's part is in, as F169; the rest waits on claims R21
  didn't verify, which R21b asked again. R21b is filed (2026-11-30), and its claims are checked
  when the rule is written.

The owner also asked for one command that starts the standard from any repository, researched
before it's built:

- **The front door:** a short command, typed in a repository's session, starts a run. In an
  existing repository it reads the repository first, drafts the Phase 3 answers with where it
  found each, and asks only what no repository shows. In a new or nearly empty one it
  interviews the owner and recommends a language, runtime and shape. Every run still stops
  for approval before it writes anything. The plan had the skill reach cloud sessions by upload
  to the owner's claude.ai account, with the pinned link as a fallback. That's overtaken: since
  release 0.1.15 (2026-10-16), the release's `cloud-setup.sh` hook installs every skill into
  cloud sessions, checking the release's signature from 0.1.21, and claude.ai takes the
  plugins from the sync of `main`. R22's result came in two
  passes, both filed and checked:
  [the first](research/runs/2026-09-27-R22-one-command-front-door.md) and
  [a deeper one](research/runs/2026-09-27-R22-deeper-pass.md). It goes into piece 1, with F18,
  F26, F30 and F38. Both halves of the first live audit's report are triaged, as F39 to F50 record.
  What it adds to the plan:
  - **Settled by the owner on 2026-10-13,** with the evidence for each at
    `archive:2026-11-16/roadmap-r22-front-door-choices.md`: the reference's SHA-256 in
    `SKILL.md` shows which copy ran, checked at the start by a script with tests of its own,
    and `skillcheck` compares it with the file; a newer standard on `main` gets a warning, not
    a stop; a run asks five questions; its answers go in the run report's Phase 3 block; after
    each approved run it offers a project skill whose hook blocks writes, installed only on
    the owner's yes; and the catalog's version is bumped at each release.
  - **When it loads:** a description narrowed to runs that name it, since an uploaded skill
    can't carry `disable-model-invocation`. That needs the trigger evaluations the authoring
    review asks for. The Help Center gives an uploaded skill's description 200 characters at most,
    where the specification allows 1,024. This repository's cap is 250. The upload route is
    overtaken, as above, so the 200 no longer binds.
  - **A new project's recommendation:** at least two languages compared, each dependency
    checked against its registry, and each version against current release notes. Code models
    favor Python, name packages that don't exist (at least 5.2% of those from commercial
    models) and use deprecated APIs: the first pass's rows 64 and 66, and the deeper pass's
    F35. This joins R21's rule in piece 5.
  - **Tests in the owner's browser** settle what's left. Three are in the first pass's section
    10: what refreshes claude.ai's copy, with Check for updates tried before any version
    change; what a same-name upload does; and whether `skillOverrides` reaches a synced skill
    (F37). That last one is done: it does, tested here on 2026-10-15. The tests of an upload are
    overtaken with that route.

| Piece | What moves | Status |
|---|---|---|
| 0 | Parity checks: sample repositories, answer keys, the grader, and the current skill's results as the baseline | shipped |
| 1 | The procedure into `SKILL.md`, from How to read this file, the routing table, What this is for, Scope, Assumptions, Limitations and the stop rules. Standing rules, vocabularies, environment and the conformance self-check into references, with `other-tools.md`. The report's skeleton and schema, and `check_report.py`. `skillcheck` checks the new structure. Findings it places, at `archive:2026-11-16/roadmap-standard-findings.md`: F3, F4, F13, F15, F17, F18, F22, F26, F30, F35, F38, F41, F43, F53, F54, F59, F62, F64, F65, F66, F67, F68, F96. | shipped |
| 2 | Starter file contents into `assets/templates/`, each file tested, with `starter-files.md`. Findings it places, at `archive:2026-11-16/roadmap-standard-findings.md`: F9, F70. | planned |
| 3 | Phase 4: one file per dimension, and `phase-4-dimensions.md` for greenfield generation. Findings it places, at `archive:2026-11-16/roadmap-standard-findings.md`: F5, F6, F8, F21, F24, F25, F29, F34, F49, F56, F58, F63, F72, F73, F74, F76, F78, F79, F80, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F92, F93, F94, F95, F97, F99. | planned |
| 4 | Phases 0 to 3 and 5 to 9 into four phase files, with `preflight.py` and `inventory.py`. Findings it places, at `archive:2026-11-16/roadmap-standard-findings.md`: F1, F2, F12, F14, F16, F23, F27, F28, F31, F32, F35, F39, F42, F44, F45, F46, F47, F48, F50, F51, F52, F55, F60, F61, F69, F71, F80. | planned |
| 5 | Choosing a language and runtime, Choosing the shape and Project shapes and layout into `new-project.md`. The configuration file map, Standards distribution, File governance, the release and deploy currency gate, Cross-repository contracts, Any agent, any tool and the facts into their references. Findings it places, at `archive:2026-11-16/roadmap-standard-findings.md`: F7, F10, F11, F19, F20, F33, F36, F37, F40, F57, F75, F77, F91, F98, F100, F101, F102. | planned |
| 6 | Versioning, Proposing a change, Sending results back, Validating a change and Provenance retired. The standard file deleted. `AGENTS.md`, the authoring review, the README, the catalog and the research prompts updated. The skill's license becomes Apache-2.0. Release 0.2.0 | planned |

## Repository

These aren't skills, so `skillcheck` doesn't match them against `skills/`. Each waits on its
trigger.

| Item | What it is | Status | Trigger |
|---|---|---|---|
| Weekly currency check | The Freshness workflow, each Monday: facts due or whose quote is gone (`--due`, `--verify`), a stale dependency map (`--bom-check`), and dependencies behind their newest release (`--outdated`), each kept as one open issue | shipped | done, 2026-10-20 |
| End-of-life warning | A runtime or dependency whose support ends within six months. `--due` counts a fact due when its own words date an end of support, after a word such as "ends", "ended", "to" or "until", that falls within six months or has passed since the fact was checked, so the weekly check names it | shipped | done, 2026-11-16 |
| `copier` template | The standard's starter files, so a new repository is set up without a session | planned | the first repository set up from this one |
| A repository's own skills | `skillcheck --project` on a consuming repository's `.claude/skills/`, without this catalog's checks; `metadata` status `draft` as the marker for a draft, named in the summary; a warning for a skill's script no test names. Both audited repositories' steward skills asked for it (`docs/decisions.md`, 2026-11-24) | shipped | done, 2026-11-24 |
| Sources behind a sign-in | `--verify` tells a source that wants credentials from a quote that's gone, which a repository's own skills need | planned | the next audit of either repository |
| Reusable workflows | This repository's CI gates, callable from other repositories | planned | a third repository runs these gates. The first trigger, a second repository, was met on 2026-11-16 by the private companion, which runs `skillcheck` pinned to a release, and that has been enough (2026-12-26) |
| `upstream-defects.md` | The standard's register of upstream defects shared across repositories | planned | the first upstream defect found |
| Map refresh on dependency updates | Dependabot's pull requests change the lockfiles but not `bom.json` or `docs/dependencies.md`. CI's `--bom-check` fails such a pull request until a session regenerates the map in its branch before merging, as the owner chose on 2026-10-13 | shipped | done |
| Fewest dependencies here | This repository's own dependencies and pins, in `pyproject.toml`, `package.json` and CI, held to the R21 rule | planned | the rule is in the standard |
| One archive rule for every repository | Every repository keeps what is finished but worth keeping in a consistent way, tagged by version, release or date. Identical where that serves, with an archive branch beside any `evidence` branch as one candidate form; where a repository does otherwise, the difference is deliberate, recorded with its reason, and obvious to a reader of that repository. Before the rule, each did it differently: one audited repository keeps a `docs/archive/` folder in its main branch, another deletes finished work and keeps it in history, and this repository deleted it too. The rule is in the standard from v0.49.0, in dimension 10, approved on 2026-11-03. This repository is done: on 2026-11-03 it moved finished work to an orphan `archive` branch, indexed in [docs/archive.md](docs/archive.md) (`docs/decisions.md`, 2026-11-03). The audit kit and the repositories the standard audits are still to be brought into line, by audit | planned | this repository: done, 2026-11-03. The audit kit and the audited repositories: their next audit. |
