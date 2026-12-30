# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `operating-systems` **With:** `computer-hardware`: what is really on disk after a power cut; `distributed-systems`: what a flush to disk promises between servers. **See:** audio-and-acoustics: `digital-audio`; operations: `docker-containers`, `linux`; coding: `error-handling`, `windows-and-linux`; performance: `performance-and-concurrency`, `resource-budgets`, `windows-program-cost`.
- `distributed-systems` **First:** `error-handling` (coding): retries, backoff and timeouts within one program. **With:** `api-patterns` (architecture): idempotency keys that make repeated messages harmless; `operating-systems`: what a flush to disk promises between servers. **See:** `proving-programs-correct`; operations: `backup-and-recovery`, `staying-up`; data: `probability-and-statistics`, `sql-craftsman`; coding: `slow-dependencies`; architecture: `tool-families`.
- `computer-hardware` **With:** `one-core-speed` (performance): caches, memory channels and vector units code runs on; `operating-systems`: what is really on disk after a power cut. **See:** operations: `backup-and-recovery`, `staying-up`; mechanical-and-electrical-engineering: `electronics`; performance: `performance-and-concurrency`, `using-every-core`.
- `digital-and-embedded-systems` **First:** `c-coding` (coding): C itself: undefined behavior, ownership, integer widths. **With:** `electronics` (mechanical-and-electrical-engineering): pins, power and levels between chip and circuit. **See:** coding: `c-security`; mechanical-and-electrical-engineering: `differential-equations`, `plc-and-machine-networks`; audio-and-acoustics: `digital-audio`; operations: `machine-data`, `shop-floor-network`; security: `privacy-and-compliance`.
- `algorithms-and-data-structures` **First:** `discrete-mathematics`: counting, recurrences and invariants behind cost claims. **With:** `performance-and-concurrency` (performance): slow code caused by the wrong data structure. **See:** `languages-and-parsers`; performance: `one-core-speed`; optimization-and-scheduling: `optimization-and-scheduling`; data: `probability-and-statistics`, `sql-craftsman`.
- `discrete-mathematics` **See:** math-and-science-basics: `algebra-geometry-and-trigonometry`; data: `probability-and-statistics`, `sql-craftsman`. **Leads to:** `algorithms-and-data-structures`, `languages-and-parsers`, `proving-programs-correct`.
- `languages-and-parsers` **First:** `discrete-mathematics`: automata, induction and sets behind grammars. **See:** `algorithms-and-data-structures`; coding: `config-formats`, `input-handling`, `types`.
- `proving-programs-correct` **First:** `discrete-mathematics`: quantifiers, induction and invariants a proof uses. **With:** `proving-fast-code` (performance): provers for real code, and what their bounds leave out. **See:** `distributed-systems`; testing: `test-oracles`, `testing-patterns`.
