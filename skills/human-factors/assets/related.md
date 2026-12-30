# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `human-factors` **With:** `changing-a-layout` (user-experience): what a familiar habit is for before moving it; `studying-work`: finding what a step is for before changing it. **See:** `cognitive-task-analysis`; architecture: `from-request-to-tool`; optimization-and-scheduling: `optimization-and-scheduling`, `rosters-and-replanning`; manufacturing: `shop-quality`, `work-instructions`, `work-methods-and-layout`; humanities: `sociology`; testing: `test-oracles`; user-experience: `testing-with-people`; process-improvement: `time-study`.
- `studying-work` **With:** `human-factors`: finding what a step is for before changing it; `work-instructions` (manufacturing): seeing the real method before writing it. **See:** research-and-decisions: `checking-and-deciding`; architecture: `from-request-to-tool`; humanities: `sociology`; user-experience: `testing-with-people`; process-improvement: `time-study`, `value-stream-mapping`; manufacturing: `work-methods-and-layout`. **Leads to:** `cognitive-task-analysis`.
- `cognitive-task-analysis` **First:** `studying-work`: watching the work and its goals before probing judgment. **See:** `human-factors`.
