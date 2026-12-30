# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `human-factors` **With:** `changing-a-layout` (user-experience): what a familiar habit is for
  before moving it; `studying-work`: finding what a step is for before changing it. **See:**
  `cognitive-task-analysis`, `from-request-to-tool` (architecture), `optimization-and-scheduling`
  (optimization-and-scheduling), `rosters-and-replanning` (optimization-and-scheduling),
  `shop-quality` (manufacturing), `sociology` (humanities), `test-oracles` (testing),
  `testing-with-people` (user-experience), `time-study` (process-improvement), `work-instructions`
  (manufacturing), `work-methods-and-layout` (manufacturing).
- `studying-work` **With:** `human-factors`: finding what a step is for before changing it;
  `work-instructions` (manufacturing): seeing the real method before writing it. **See:**
  `checking-and-deciding` (research-and-decisions), `from-request-to-tool` (architecture),
  `sociology` (humanities), `testing-with-people` (user-experience), `time-study`
  (process-improvement), `value-stream-mapping` (process-improvement), `work-methods-and-layout`
  (manufacturing). **Leads to:** `cognitive-task-analysis`.
- `cognitive-task-analysis` **First:** `studying-work`: watching the work and its goals before
  probing judgment. **See:** `human-factors`.
