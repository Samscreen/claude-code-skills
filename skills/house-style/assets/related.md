# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `writing-style` **With:** `markdown-format`: how a page is worded and how it's laid out. **See:**
  `docs-for-people-and-agents`, `work-instructions` (manufacturing). **Leads to:** `documentation`,
  `project-front-page`, `prose-check`, `technical-reports`.
- `markdown-format` **With:** `writing-style`: how a page is worded and how it's laid out. **See:**
  `docs-for-people-and-agents`, `prose-check`, `repo-structure` (architecture). **Leads to:**
  `documentation`, `markdown-linting`, `project-front-page`.
- `prose-check` **First:** `writing-style`: what the checked rules mean and why. **With:**
  `markdown-linting`: words and structure checked in one CI job. **See:** `documentation`,
  `markdown-format`.
- `documentation` **First:** `markdown-format`: headings, links, tables and a page's layout;
  `writing-style`: plain words, claims with evidence, clear instructions. **With:**
  `docs-for-people-and-agents`: docs pages: their kind, length and readers. **See:**
  `markdown-linting`, `project-front-page`, `prose-check`, `technical-reports`, `user-help`
  (user-experience).
- `docs-for-people-and-agents` **With:** `documentation`: docs pages: their kind, length and
  readers. **See:** `markdown-format`, `writing-style`.
- `markdown-linting` **First:** `markdown-format`: the layout rules a linter is set to check.
  **With:** `prose-check`: words and structure checked in one CI job. **See:** `documentation`.
- `project-front-page` **First:** `markdown-format`: the sections, order and layout of a README;
  `writing-style`: plain words and claims with proof. **See:** `documentation`.
- `technical-reports` **First:** `writing-style`: plain words, evidence verbs, dates and units.
  **With:** `engineering-calculations` (mechanical-and-electrical-engineering): numbers with units,
  digits and uncertainty others can check. **See:** `accessibility` (visual-design),
  `designing-experiments` (research-and-decisions), `documentation`, `making-a-case` (humanities),
  `pdf-from-code` (business-apps), `work-instructions` (manufacturing).
