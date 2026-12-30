# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `sql-craftsman` **With:** `data-intake`: staging tables, types and constraints for loaded rows.
  **See:** `algorithms-and-data-structures` (computer-science), `architecture-and-design`
  (architecture), `careful-rollout` (git-workflows), `csharp-security` (coding),
  `discrete-mathematics` (computer-science), `distributed-systems` (computer-science),
  `document-search`, `epicor-kinetic` (business-apps), `javascript-security` (coding),
  `load-testing` (testing), `power-query-and-dax` (business-apps), `python-security` (coding),
  `using-every-core` (performance). **Leads to:** `reporting-copy`.
- `data-intake` **With:** `from-request-to-tool` (architecture): reading the old spreadsheet's messy
  data into the tool; `sql-craftsman`: staging tables, types and constraints for loaded rows.
  **See:** `ai-agent-security` (agent-engineering), `document-search`, `epicor-engineering-data`
  (business-apps), `excel-master` (business-apps), `excel-modeling` (business-apps),
  `input-handling` (coding), `model-choice` (agent-engineering), `python-http-clients` (coding),
  `python-security` (coding), `reporting-copy`.
- `document-search` **See:** `agent-harness` (agent-engineering), `ai-agent-security`
  (agent-engineering), `data-intake`, `model-choice` (agent-engineering), `multimodal-pipelines`
  (agent-engineering), `sql-craftsman`.
- `small-data-statistics` **With:** `designing-experiments` (research-and-decisions): how many
  yes-or-no results are enough; `probability-and-statistics`: choosing a test and an interval for
  few records. **See:** `applied-mathematics` (mechanical-and-electrical-engineering),
  `benchmarking` (performance), `choosing-charts` (visual-design), `excel-modeling` (business-apps),
  `machine-upkeep` (manufacturing), `reliability-and-risk` (mechanical-and-electrical-engineering),
  `shop-quality` (manufacturing), `six-sigma-and-variation` (process-improvement), `sociology`
  (humanities), `time-study` (process-improvement).
- `reporting-copy` **First:** `sql-craftsman`: tables, keys, logins and indexes on SQL Server.
  **With:** `epicor-kinetic` (business-apps): reading Epicor by REST without missing or repeated
  rows. **See:** `backup-and-recovery` (operations), `data-intake`, `epicor-data-and-reports`
  (business-apps), `internal-tools-on-windows` (operations), `power-query-and-dax` (business-apps).
- `probability-and-statistics` **With:** `small-data-statistics`: choosing a test and an interval
  for few records. **See:** `algebra-geometry-and-trigonometry` (math-and-science-basics),
  `algorithms-and-data-structures` (computer-science), `applied-mathematics`
  (mechanical-and-electrical-engineering), `discrete-mathematics` (computer-science),
  `distributed-systems` (computer-science), `engineering-economics` (research-and-decisions),
  `engineering-materials` (mechanical-and-electrical-engineering), `fatigue-and-fracture`
  (mechanical-and-electrical-engineering), `hearing-and-perception` (audio-and-acoustics),
  `machine-design` (mechanical-and-electrical-engineering), `plant-flow-and-balance`
  (crushing-and-screening), `property-data` (mechanical-and-electrical-engineering),
  `rock-and-particles` (crushing-and-screening), `time-study` (process-improvement),
  `work-methods-and-layout` (manufacturing). **Leads to:** `designing-experiments`
  (research-and-decisions), `reliability-and-risk` (mechanical-and-electrical-engineering),
  `simulation` (optimization-and-scheduling), `six-sigma-and-variation` (process-improvement).
