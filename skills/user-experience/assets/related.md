# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `usability-review` **With:** `changing-a-layout`: whether a better screen is worth relearning;
  `testing-with-people`: finding what confuses people: experts, then real users;
  `windows-and-dialogs`: needless dialogs, and undo in place of confirming. **See:** `accessibility`
  (visual-design), `feedback-loop`, `forms`, `gui-testing`, `interface-patterns`,
  `progress-and-notifications`, `settings-and-options`, `tables-and-grids`, `wall-displays`.
- `windows-and-dialogs` **With:** `gui-testing`: windows that open wrongly, twice or behind another;
  `interface-text`: what a dialog's title and buttons say; `usability-review`: needless dialogs, and
  undo in place of confirming; `windows-desktop-apps` (coding): how a desktop program's windows and
  dialogs behave. **See:** `accessibility` (visual-design), `interface-patterns`,
  `keyboard-and-commands`, `progress-and-notifications`, `settings-and-options`.
- `progress-and-notifications` **With:** `interface-patterns`: what shows while data loads or work
  runs. **See:** `accessibility` (visual-design), `command-line-interfaces`, `usability-review`,
  `windows-and-dialogs`.
- `settings-and-options` **See:** `changing-a-layout`, `command-line-interfaces`, `gui-testing`,
  `interface-patterns`, `usability-review`, `windows-and-dialogs`.
- `gui-testing` **With:** `windows-and-dialogs`: windows that open wrongly, twice or behind another.
  **See:** `acceptance-runs` (testing), `accessibility` (visual-design), `feedback-loop`,
  `screenshot-tests` (testing), `settings-and-options`, `testing-patterns` (testing),
  `testing-with-people`, `usability-review`.
- `testing-with-people` **With:** `usability-review`: finding what confuses people: experts, then
  real users. **See:** `accessibility` (visual-design), `changing-a-layout`, `feedback-loop`,
  `gui-testing`, `human-factors` (human-factors), `privacy-and-compliance` (security),
  `studying-work` (human-factors), `user-help`.
- `feedback-loop` **With:** `crash-reporting`: a crash turned into a report someone acts on;
  `issue-triage` (git-workflows): user reports sorted, answered and confirmed fixed;
  `release-notes`: telling the reporter and everyone else it's fixed. **See:** `careful-rollout`
  (git-workflows), `changing-a-layout`, `gui-testing`, `logging-and-observability` (coding),
  `screenshot-tests` (testing), `testing-with-people`, `usability-review`.
- `crash-reporting` **With:** `feedback-loop`: a crash turned into a report someone acts on;
  `log-analysis` (operations): opening a dump and reading its stack. **See:** `issue-triage`
  (git-workflows), `windows-app-shipping` (coding).
- `interface-patterns` **With:** `design-systems`: one shared component for each interface pattern;
  `progress-and-notifications`: what shows while data loads or work runs. **See:**
  `changing-a-layout`, `forms`, `interface-text`, `readable-charts-and-dashboards` (visual-design),
  `settings-and-options`, `tables-and-grids`, `usability-review`, `user-help`, `wall-displays`,
  `windows-and-dialogs`, `windows-desktop-apps` (coding).
- `forms` **With:** `error-responses` (coding): the message shown when an answer is refused;
  `html-coding` (coding): a web form's markup, bounds and CSRF protection; `interface-text`: labels,
  hints and button words on a form. **See:** `design-systems`, `interface-patterns`,
  `tables-and-grids`, `usability-review`, `user-help`.
- `tables-and-grids` **See:** `changing-a-layout`, `design-systems`, `forms`, `html-coding`
  (coding), `interface-patterns`, `keyboard-and-commands`, `usability-review`, `web-speed`
  (performance).
- `changing-a-layout` **With:** `human-factors` (human-factors): what a familiar habit is for before
  moving it; `release-notes`: telling people what moved and where it went; `usability-review`:
  whether a better screen is worth relearning. **See:** `feedback-loop`, `interface-patterns`,
  `keyboard-and-commands`, `settings-and-options`, `tables-and-grids`, `testing-with-people`.
- `interface-text` **With:** `forms`: labels, hints and button words on a form; `user-help`: labels
  first, then hints and help; `windows-and-dialogs`: what a dialog's title and buttons say. **See:**
  `design-systems`, `error-responses` (coding), `interface-patterns`, `internationalization`
  (coding), `release-notes`.
- `design-systems` **First:** `visual-theme` (visual-design): color, spacing and type tokens
  components are built on. **With:** `interface-patterns`: one shared component for each interface
  pattern. **See:** `agent-context-files` (agent-engineering), `default-look` (visual-design),
  `forms`, `interface-text`, `screenshot-tests` (testing), `tables-and-grids`, `tool-families`
  (architecture).
- `keyboard-and-commands` **With:** `accessibility` (visual-design): reaching and working every
  control from the keyboard. **See:** `changing-a-layout`, `tables-and-grids`, `user-help`,
  `windows-and-dialogs`.
- `command-line-interfaces` **With:** `configuration` (coding): flags, environment and files, and
  which one wins; `error-handling` (coding): exit codes and messages a script can rely on. **See:**
  `bash-security` (coding), `input-handling` (coding), `powershell-scripts` (coding),
  `progress-and-notifications`, `settings-and-options`, `user-help`.
- `user-help` **With:** `interface-text`: labels first, then hints and help. **See:**
  `command-line-interfaces`, `documentation` (house-style), `error-responses` (coding), `forms`,
  `interface-patterns`, `keyboard-and-commands`, `release-notes`, `testing-with-people`,
  `work-instructions` (manufacturing).
- `release-notes` **With:** `changing-a-layout`: telling people what moved and where it went;
  `feedback-loop`: telling the reporter and everyone else it's fixed. **See:** `careful-rollout`
  (git-workflows), `interface-text`, `linux-app-shipping` (coding), `releases-and-versions`
  (git-workflows), `user-help`, `versioning-and-releases` (git-workflows).
- `wall-displays` **With:** `readable-charts-and-dashboards` (visual-design): few figures and clear
  labels, seen from afar; `visual-theme` (visual-design): colors and contrast that hold up across a
  room. **See:** `accessibility` (visual-design), `choosing-charts` (visual-design),
  `data-visualization` (visual-design), `interface-patterns`, `internal-tools-on-windows`
  (operations), `type-and-fonts` (visual-design), `usability-review`, `web-speed` (performance).
