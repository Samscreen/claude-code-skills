# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `checking-and-deciding` **With:** `designing-experiments`: when sources can't settle it, run a trial; `engineering-economics`: weighing a choice by evidence and by money; `making-a-case` (humanities): making sure a claim is true before arguing it. **See:** agent-engineering: `ai-code-review`; architecture: `architecture-and-design`; mechanical-and-electrical-engineering: `equations-and-theory`; human-factors: `studying-work`; humanities: `triathlon`.
- `designing-experiments` **First:** `probability-and-statistics` (data): variance, power and what a test can show. **With:** `checking-and-deciding`: when sources can't settle it, run a trial; `first-statistics-course` (data): which test reads the result; `friction-and-wear` (mechanical-and-electrical-engineering): paired wear trials that can settle a winner; `small-data-statistics` (data): how many yes-or-no results are enough. **See:** performance: `benchmarking`; mechanical-and-electrical-engineering: `engineering-calculations`, `fatigue-and-fracture`; audio-and-acoustics: `hearing-and-perception`; manufacturing: `shop-quality`; process-improvement: `six-sigma-and-variation`; house-style: `technical-reports`; testing: `test-strategy`.
- `engineering-economics` **With:** `buying-machines` (manufacturing): whether the machine pays, and over how long; `checking-and-deciding`: weighing a choice by evidence and by money. **See:** data: `probability-and-statistics`; manufacturing: `quoting-and-selling`; process-improvement: `uptime-and-downtime`.
