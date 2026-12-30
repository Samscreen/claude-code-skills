# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `operating-systems` **With:** `computer-hardware`: what is really on disk after a power cut;
  `distributed-systems`: what a flush to disk promises between servers. **See:** `digital-audio`
  (audio-and-acoustics), `docker-containers` (operations), `error-handling` (coding), `linux`
  (operations), `performance-and-concurrency` (performance), `resource-budgets` (performance),
  `windows-and-linux` (coding), `windows-program-cost` (performance).
- `distributed-systems` **First:** `error-handling` (coding): retries, backoff and timeouts within
  one program. **With:** `api-patterns` (architecture): idempotency keys that make repeated messages
  harmless; `operating-systems`: what a flush to disk promises between servers. **See:**
  `backup-and-recovery` (operations), `probability-and-statistics` (data),
  `proving-programs-correct`, `slow-dependencies` (coding), `sql-craftsman` (data), `staying-up`
  (operations), `tool-families` (architecture).
- `computer-hardware` **With:** `one-core-speed` (performance): caches, memory channels and vector
  units code runs on; `operating-systems`: what is really on disk after a power cut. **See:**
  `backup-and-recovery` (operations), `electronics` (mechanical-and-electrical-engineering),
  `performance-and-concurrency` (performance), `staying-up` (operations), `using-every-core`
  (performance).
- `digital-and-embedded-systems` **First:** `c-coding` (coding): C itself: undefined behavior,
  ownership, integer widths. **With:** `electronics` (mechanical-and-electrical-engineering): pins,
  power and levels between chip and circuit. **See:** `c-security` (coding),
  `differential-equations` (mechanical-and-electrical-engineering), `digital-audio`
  (audio-and-acoustics), `machine-data` (operations), `plc-and-machine-networks`
  (mechanical-and-electrical-engineering), `privacy-and-compliance` (security), `shop-floor-network`
  (operations).
- `algorithms-and-data-structures` **First:** `discrete-mathematics`: counting, recurrences and
  invariants behind cost claims. **With:** `performance-and-concurrency` (performance): slow code
  caused by the wrong data structure. **See:** `languages-and-parsers`, `one-core-speed`
  (performance), `optimization-and-scheduling` (optimization-and-scheduling),
  `probability-and-statistics` (data), `sql-craftsman` (data).
- `discrete-mathematics` **See:** `algebra-geometry-and-trigonometry` (math-and-science-basics),
  `probability-and-statistics` (data), `sql-craftsman` (data). **Leads to:**
  `algorithms-and-data-structures`, `languages-and-parsers`, `proving-programs-correct`.
- `languages-and-parsers` **First:** `discrete-mathematics`: automata, induction and sets behind
  grammars. **See:** `algorithms-and-data-structures`, `config-formats` (coding), `input-handling`
  (coding), `types` (coding).
- `proving-programs-correct` **First:** `discrete-mathematics`: quantifiers, induction and
  invariants a proof uses. **With:** `proving-fast-code` (performance): provers for real code, and
  what their bounds leave out. **See:** `distributed-systems`, `test-oracles` (testing),
  `testing-patterns` (testing).
