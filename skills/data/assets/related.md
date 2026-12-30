# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `sql-craftsman` **With:** `data-intake`: staging tables, types and constraints for loaded rows. **See:** `document-search`; computer-science: `algorithms-and-data-structures`, `discrete-mathematics`, `distributed-systems`; architecture: `architecture-and-design`; git-workflows: `careful-rollout`; coding: `csharp-security`, `javascript-security`, `python-security`; business-apps: `epicor-kinetic`, `power-query-and-dax`; testing: `load-testing`; performance: `using-every-core`. **Leads to:** `reporting-copy`.
- `data-intake` **With:** `from-request-to-tool` (architecture): reading the old spreadsheet's messy data into the tool; `sql-craftsman`: staging tables, types and constraints for loaded rows. **See:** `document-search`, `reporting-copy`; agent-engineering: `ai-agent-security`, `model-choice`; business-apps: `epicor-engineering-data`, `excel-master`, `excel-modeling`; coding: `input-handling`, `python-http-clients`, `python-security`.
- `document-search` **See:** `data-intake`, `sql-craftsman`; agent-engineering: `agent-harness`, `ai-agent-security`, `model-choice`, `multimodal-pipelines`.
- `small-data-statistics` **With:** `designing-experiments` (research-and-decisions): how many yes-or-no results are enough; `first-statistics-course`: what a handful of counts can show; `probability-and-statistics`: choosing a test and an interval for few records. **See:** mechanical-and-electrical-engineering: `applied-mathematics`, `reliability-and-risk`; performance: `benchmarking`; visual-design: `choosing-charts`; business-apps: `excel-modeling`; manufacturing: `machine-upkeep`, `shop-quality`; process-improvement: `six-sigma-and-variation`, `time-study`; humanities: `sociology`.
- `reporting-copy` **First:** `sql-craftsman`: tables, keys, logins and indexes on SQL Server. **With:** `epicor-kinetic` (business-apps): reading Epicor by REST without missing or repeated rows. **See:** `data-intake`; operations: `backup-and-recovery`, `internal-tools-on-windows`; business-apps: `epicor-data-and-reports`, `power-query-and-dax`.
- `probability-and-statistics` **First:** `first-statistics-course`: averages, spread, chance and the first tests. **With:** `small-data-statistics`: choosing a test and an interval for few records. **See:** math-and-science-basics: `algebra-geometry-and-trigonometry`; computer-science: `algorithms-and-data-structures`, `discrete-mathematics`, `distributed-systems`; mechanical-and-electrical-engineering: `applied-mathematics`, `engineering-materials`, `fatigue-and-fracture`, `machine-design`, `property-data`; research-and-decisions: `engineering-economics`; audio-and-acoustics: `hearing-and-perception`; crushing-and-screening: `plant-flow-and-balance`, `rock-and-particles`; process-improvement: `time-study`; manufacturing: `work-methods-and-layout`. **Leads to:** research-and-decisions: `designing-experiments`; mechanical-and-electrical-engineering: `reliability-and-risk`; optimization-and-scheduling: `simulation`; process-improvement: `six-sigma-and-variation`.
- `first-statistics-course` **With:** `designing-experiments` (research-and-decisions): which test reads the result; `six-sigma-and-variation` (process-improvement): spread, sampling and which test fits; `small-data-statistics`: what a handful of counts can show. **See:** math-and-science-basics: `algebra-geometry-and-trigonometry`; manufacturing: `shop-quality`. **Leads to:** `probability-and-statistics`.
