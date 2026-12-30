# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `checking-and-deciding` **With:** `designing-experiments`: when sources can't settle it, run a
  trial; `engineering-economics`: weighing a choice by evidence and by money; `making-a-case`
  (humanities): making sure a claim is true before arguing it. **See:** `ai-code-review`
  (agent-engineering), `architecture-and-design` (architecture), `equations-and-theory`
  (mechanical-and-electrical-engineering), `studying-work` (human-factors), `triathlon`
  (humanities).
- `designing-experiments` **First:** `probability-and-statistics` (data): variance, power and what a
  test can show. **With:** `checking-and-deciding`: when sources can't settle it, run a trial;
  `friction-and-wear` (mechanical-and-electrical-engineering): paired wear trials that can settle a
  winner; `small-data-statistics` (data): how many yes-or-no results are enough. **See:**
  `benchmarking` (performance), `engineering-calculations` (mechanical-and-electrical-engineering),
  `fatigue-and-fracture` (mechanical-and-electrical-engineering), `hearing-and-perception`
  (audio-and-acoustics), `shop-quality` (manufacturing), `six-sigma-and-variation`
  (process-improvement), `technical-reports` (house-style), `test-strategy` (testing).
- `engineering-economics` **With:** `buying-machines` (manufacturing): whether the machine pays, and
  over how long; `checking-and-deciding`: weighing a choice by evidence and by money. **See:**
  `probability-and-statistics` (data), `quoting-and-selling` (manufacturing), `uptime-and-downtime`
  (process-improvement).
