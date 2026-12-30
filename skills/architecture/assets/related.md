# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `repo-structure` **See:** `architecture-and-design`, `code-style` (coding),
  `commits-and-pull-requests` (git-workflows), `gitignore` (git-workflows), `markdown-format`
  (house-style), `python-coding` (coding), `tool-families`.
- `api-patterns` **With:** `distributed-systems` (computer-science): idempotency keys that make
  repeated messages harmless; `error-responses` (coding): status codes and error bodies an API's
  clients can use; `tool-families`: the feed one tool offers another, and its versions. **See:**
  `architecture-and-design`, `sign-in-and-recovery` (security).
- `architecture-and-design` **With:** `legacy-modernization`: refactoring in small steps, and new
  module boundaries. **See:** `api-patterns`, `careful-rollout` (git-workflows),
  `checking-and-deciding` (research-and-decisions), `repo-structure`, `sql-craftsman` (data),
  `tool-families`.
- `legacy-modernization` **With:** `architecture-and-design`: refactoring in small steps, and new
  module boundaries; `legacy-languages` (coding): what old code does, and how to move off it;
  `test-oracles` (testing): pinning what the old code does today. **See:** `from-request-to-tool`,
  `test-strategy` (testing).
- `tool-families` **With:** `api-patterns`: the feed one tool offers another, and its versions;
  `from-request-to-tool`: whether another tool already owns the data. **See:**
  `architecture-and-design`, `design-systems` (user-experience), `distributed-systems`
  (computer-science), `repo-structure`, `visual-theme` (visual-design).
- `from-request-to-tool` **With:** `data-intake` (data): reading the old spreadsheet's messy data
  into the tool; `python-web-apps` (coding): building the web app that replaces a spreadsheet;
  `test-oracles` (testing): proving that old and new numbers match; `tool-families`: whether another
  tool already owns the data. **See:** `excel-modeling` (business-apps), `human-factors`
  (human-factors), `legacy-modernization`, `studying-work` (human-factors).
