# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `performance-and-concurrency` **With:** `algorithms-and-data-structures` (computer-science): slow
  code caused by the wrong data structure; `benchmarking`: finding the slow part, then proving it
  got faster; `caching`: finding what's slow before caching it; `flaky-tests` (testing): races
  behind a test that comes and goes; `go-coding` (coding): goroutines, contexts and the race
  detector; `load-testing` (testing): finding what gives way when many people arrive. **See:**
  `c-build` (coding), `ci-speed` (git-workflows), `computer-hardware` (computer-science),
  `cpp-coding` (coding), `error-handling` (coding), `java-coding` (coding), `kotlin-coding`
  (coding), `operating-systems` (computer-science), `python-coding` (coding), `python-versions`
  (coding), `resource-budgets`, `rust-coding` (coding). **Leads to:** `one-core-speed`,
  `optimizing-with-agents`, `using-every-core`.
- `using-every-core` **First:** `performance-and-concurrency`: finding what's slow, and races,
  before splitting work. **With:** `benchmarking`: whether more workers really made it faster;
  `one-core-speed`: speeding up one core before or beside using more. **See:** `computer-hardware`
  (computer-science), `optimizing-with-agents`, `resource-budgets`, `sql-craftsman` (data).
- `one-core-speed` **First:** `benchmarking`: run counts and harnesses that prove a gain is real;
  `performance-and-concurrency`: profiling to find the loop worth tuning. **With:**
  `computer-hardware` (computer-science): caches, memory channels and vector units code runs on;
  `using-every-core`: speeding up one core before or beside using more. **See:**
  `algorithms-and-data-structures` (computer-science), `optimizing-with-agents`, `resource-budgets`.
- `benchmarking` **With:** `performance-and-concurrency`: finding the slow part, then proving it got
  faster; `using-every-core`: whether more workers really made it faster. **See:** `caching`,
  `ci-speed` (git-workflows), `designing-experiments` (research-and-decisions), `load-testing`
  (testing), `numerical-methods` (mechanical-and-electrical-engineering), `proving-fast-code`,
  `resource-budgets`, `small-data-statistics` (data), `windows-program-cost`. **Leads to:**
  `one-core-speed`, `optimizing-with-agents`.
- `caching` **With:** `performance-and-concurrency`: finding what's slow before caching it;
  `slow-dependencies` (coding): serving an old value while its source is down. **See:**
  `benchmarking`, `ci-speed` (git-workflows), `error-handling` (coding), `load-testing` (testing),
  `logging-and-observability` (coding), `resource-budgets`, `web-speed`.
- `resource-budgets` **See:** `benchmarking`, `caching`, `one-core-speed`, `operating-systems`
  (computer-science), `performance-and-concurrency`, `python-versions` (coding), `using-every-core`,
  `web-speed`, `windows-app-shipping` (coding). **Leads to:** `windows-program-cost`.
- `windows-program-cost` **First:** `resource-budgets`: setting limits and measuring memory and idle
  use. **See:** `benchmarking`, `operating-systems` (computer-science), `windows-app-shipping`
  (coding), `windows-desktop-apps` (coding).
- `web-speed` **See:** `caching`, `http-headers-and-cookies` (coding), `load-testing` (testing),
  `python-web-apps` (coding), `resource-budgets`, `tables-and-grids` (user-experience),
  `wall-displays` (user-experience), `web-platform-features` (coding).
- `optimizing-with-agents` **First:** `benchmarking`: run counts and noise, before believing an
  agent's speedup; `performance-and-concurrency`: profiling to pick a target worth an agent's time.
  **With:** `proving-fast-code`: proving an agent's fast version gives the same answers. **See:**
  `agent-harness` (agent-engineering), `agent-written-tests` (testing), `one-core-speed`,
  `test-oracles` (testing), `test-strategy` (testing), `using-every-core`.
- `proving-fast-code` **With:** `optimizing-with-agents`: proving an agent's fast version gives the
  same answers; `proving-programs-correct` (computer-science): provers for real code, and what their
  bounds leave out. **See:** `benchmarking`, `test-oracles` (testing), `test-strategy` (testing).
