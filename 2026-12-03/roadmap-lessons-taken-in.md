# Lessons taken in by their modules

Moved verbatim from `ROADMAP.md` on `main` at commit ae0fa8e, its section *Lessons waiting for
their module*, by the owner's "archive the lessons" of 2026-12-03: the 26 marked taken in, L21,
L22, L33, L34 and L51, which waited at the last move, and L59 to L79. L58 still waits for
`wall-displays`, and stays on `main`. L1 to L57's earlier batch is at
`2026-11-16/roadmap-lessons-taken-in.md`.

- **L21, `api-patterns`, taken in 2026-12-03, to the archive with the next batch:** a contract
  derived from format strings can't see a change of meaning. An error count began to include encoder
  failures, and the contract diff showed one row of 303. A contract records every argument as used,
  declined with a reason, or not yet examined.
- **L22, `api-patterns`, taken in 2026-12-03, to the archive with the next batch:** when a provider
  rewords a line its consumer parses, the consumer's release that reads both wordings ships first.
- **L33, `api-patterns`, taken in 2026-12-03, to the archive with the next batch:** between two
  tools, the consumer takes a value only from output that carries it, knows every name the producer
  may give a file, names the light mode where the default action is heavy, sends an optional flag
  only to builds that declare it, and ships the parser for a new output shape before the producer
  changes the shape. One runner took a build tag from a refusal's message, and probe steps that
  named no mode fell through into the tool's heavy default action.
- **L34, `api-patterns`, taken in 2026-12-03, to the archive with the next batch:** where two sides
  validate the same value, they agree one rule on the same raw bytes, the stricter side's, and a
  property test runs one side's code against a port of the other's. A looser rule would have passed
  a code the other side's own report flagged.
- **L51, `supply-chain-security`, taken in 2026-11-30, to the archive with the next batch:** a
  build from source is pinned by the full commit SHA, the commit it landed on is compared with
  that SHA, and a dirty tree stops the build. One app
  built a dependency at a 7-character prefix, never compared the full commit, and only warned
  on a dirty tree. An update is verified by provenance, not by a checksum published beside it,
  which anyone who can replace the file can replace too, and a downgrade is refused.

Taken from three end-user reviews of audited products on 2026-11-17: a wall-display web app, a
desktop GUI and a command-line tool, each run and screenshotted as a first-time user meets it.
- **L59, `usability-review`, taken in 2026-12-03, to the archive with the next batch:** status for
  scheduled work outside its hours measures age in the work's own hours, gives the next check as a
  clock time rather than "in 577m", and an empty state says when data arrives and who can fetch it
  now. One audited display went red with "do not quote" every night and weekend, and opened empty
  and red on a first start after 6 pm in a mode with no data source to wait for.
- **L60, `gui-testing`, taken in 2026-12-03, to the archive with the next batch:** screenshot tests
  run at fixed times of day (start of day, after each cutoff, after hours, a weekend) and across a
  restart. A restart is not a clock change: one display said its clock had moved, beside "updated 1s
  ago", after a reboot.
- **L61, `visual-theme`, taken in 2026-12-03, to the archive with the next batch:** "never color
  alone" holds only when the second signal is visible at the size and distance of the text it marks,
  and when categories differ in lightness as well as hue (check pairwise luminance and a
  color-blindness simulation, not only contrast with the background). The names in settings match
  the colors drawn. One display's second signal was a 3 px border style, about 1.4 arc minutes at
  its reading distance.
- **L62, `interface-patterns`, taken in 2026-12-03, to the archive with the next batch:** a form
  reports every error in one pass, beside each box: submit with every field wrong and count the
  messages. Range checks run with parsing, in the user's words. One audited form reported one layer
  of errors per save, the second only in its top bar.
- **L63, `html-coding`, taken in 2026-12-03, to the archive with the next batch:** a sticky footer
  or save bar can hide the focused field (WCAG 2.2, 2.4.11), as a sticky header can.
  `scroll-padding` on `html` fixes it; a browser test checks the focused element's box against every
  fixed or sticky element.
- **L64, `writing-style`, taken in 2026-12-03, to the archive with the next batch:** interface text
  keeps one noun for one thing, a unit beside every number, one date and one time format across
  screens, messages and file names, the users' spelling, no first-person option labels ("I type the
  days"), no "(s)" plurals, no exclamation marks in errors, and routine conditions said as status,
  not as errors. One audited product used seven date formats and three names for one product.
- **L65, `writing-style`, taken in 2026-12-03, to the archive with the next batch:** a README's
  first screen holds what the program does, for whom and how to start, in about 150 words before the
  first heading after the title, with no release history or internal decision numbers above the
  install steps. Two audited READMEs opened with over 300 words of project history.
- **L66, `windows-and-dialogs`, taken in 2026-12-03, to the archive with the next batch:** at
  launch, at most one dialog; the rest wait as a banner. A declined offer stays declined for that
  launch. One audited desktop app opened four dialogs within 10 seconds after the user answered No,
  one reporting failures of a setup that never ran.
- **L67, `usability-review`, taken in 2026-12-03, to the archive with the next batch:** user-facing
  strings are searched for the project's internal terms (process rounds, decision numbers, library
  names); no verdict word such as "Done." sits over a warning; and a result a non-expert reads says
  what to do next.
- **L68, `error-responses`, taken in 2026-12-03, to the archive with the next batch:** a desktop or
  command-line message never shows exception text (`[Errno 2]`, a language's repr); it maps the
  known causes and offers the log. An argument error names the option as typed, never an internal
  variable or type, and ends by pointing to `--help`.
- **L69, `command-line-interfaces`, taken in 2026-12-03, to the archive with the next batch:** when
  another program parses the human output, that output is a contract: add hint lines rather than
  reword, and give the consumer a machine channel before changing the text. Moving errors to stderr,
  as the module's rule 3 says, would have hidden them from one audited tool's only consumer.
- **L70, `command-line-interfaces`, taken in 2026-12-03, to the archive with the next batch:**
  progress redraws a few times a second at most, never as `\r` animation when not a terminal, and
  labels a whole-job estimate as such; help opens with a usage line and an example, fits 80 columns
  and prints defaults as typed; a re-run that silently replaces earlier output is destructive; a
  linked library's messages go to the program's log, not raw to the terminal. One audited tool
  redrew per frame into files, a 4-second job making one 15 KB line.
- **L71, `visual-theme`, taken in 2026-12-03, to the archive with the next batch:** on the desktop,
  colors chosen at start-up are chosen again on a live theme change (Qt's `PaletteChange`, GTK's
  `notify::dark`), and a test flips the palette. One audited app measured both themes' colors and
  still kept the old ones after a switch.
- **L72, `settings-and-options`, taken in 2026-12-03, to the archive with the next batch:** a value
  from a known list of any length is chosen, never typed (a time zone, a product group); list items
  follow the labels' case; a preset marks the rows it changes.
- **L73, `interface-patterns`, taken in 2026-12-03, to the archive with the next batch:** one list
  per subject: the same items in two tables with different status words confuse. Add columns after
  an operation instead.
- **L74, `gui-testing`, taken in 2026-12-03, to the archive with the next batch:** run the real
  program offscreen with its home directory redirected and outside commands refused, grab every
  window as it changes, and script answers to its dialogs. It found a first-launch bug that one
  audited suite, which stubs every dialog, could not see.
- **L75, `leaked-data`, taken in 2026-12-03, to the archive with the next batch:** a purge's file
  list comes from every version of every file in history, matched by content and by path, never from
  the tip alone, and a rehearsal runs on a fresh full clone of the remote's current refs. Here the
  tip-built list missed two files, and the first rehearsal ran on stale, then shallow, local
  branches.
- **L76, `leaked-data`, taken in 2026-12-03, to the archive with the next batch:** a file that stays
  at a purged path, such as a README rewritten clean, is removed from history by blob ID
  (`--strip-blobs-with-ids`), not by path, or the purge deletes the clean copy too. When the tip is
  cleaned first, the rewritten tip's tree must equal today's: one exact check for the whole job.
- **L77, `usability-review`, taken in 2026-12-03, to the archive with the next batch:** records
  moved into another repository meet that repository's gates. Hand them to its session to file by
  its own rules, its evidence tooling included, rather than merging them raw: the raw records here
  failed both destinations' documentation tests.
- **L79, `skill-builder`, taken in 2026-12-03, to the archive with the next batch:** a plugin's
  source is the narrowest folder that holds its skills, never a repository root that holds the
  repository's own tools. Every install copies the whole source, and Claude Code installs a source's
  npm dependencies when it holds a `package.json` and a lockfile. Here each install of a 2 MB skills
  plugin was 692 MB. Install the plugins as a colleague would, from a new home folder, and measure
  the copy.
- **L78, `releases-and-versions`, taken in 2026-12-03, to the archive with the next batch:** a check
  of a release's provenance knows the repository by the ID GitHub gives it, read from the signing
  certificate (`sourceRepositoryIdentifier`), never by its name alone, which changes when the
  repository moves to another owner. Here the move broke every verifying install, and nothing showed
  it until a release was built after the move; a release test should run the installed hook against
  the release it has published.
