# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `repo-structure` **See:** `architecture-and-design`, `tool-families`; coding: `code-style`, `python-coding`; git-workflows: `commits-and-pull-requests`, `gitignore`; house-style: `markdown-format`.
- `api-patterns` **With:** `distributed-systems` (computer-science): idempotency keys that make repeated messages harmless; `error-responses` (coding): status codes and error bodies an API's clients can use; `tool-families`: the feed one tool offers another, and its versions. **See:** `architecture-and-design`; security: `sign-in-and-recovery`.
- `architecture-and-design` **With:** `legacy-modernization`: refactoring in small steps, and new module boundaries. **See:** `api-patterns`, `repo-structure`, `tool-families`; git-workflows: `careful-rollout`; research-and-decisions: `checking-and-deciding`; data: `sql-craftsman`.
- `legacy-modernization` **With:** `architecture-and-design`: refactoring in small steps, and new module boundaries; `legacy-languages` (coding): what old code does, and how to move off it; `test-oracles` (testing): pinning what the old code does today. **See:** `from-request-to-tool`; testing: `test-strategy`.
- `tool-families` **With:** `api-patterns`: the feed one tool offers another, and its versions; `from-request-to-tool`: whether another tool already owns the data. **See:** `architecture-and-design`, `repo-structure`; user-experience: `design-systems`; computer-science: `distributed-systems`; visual-design: `visual-theme`.
- `from-request-to-tool` **With:** `data-intake` (data): reading the old spreadsheet's messy data into the tool; `python-web-apps` (coding): building the web app that replaces a spreadsheet; `test-oracles` (testing): proving that old and new numbers match; `tool-families`: whether another tool already owns the data. **See:** `legacy-modernization`; business-apps: `excel-modeling`; human-factors: `human-factors`, `studying-work`.
