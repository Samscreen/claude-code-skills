# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `performance-and-concurrency` **With:** `algorithms-and-data-structures` (computer-science): slow code caused by the wrong data structure; `benchmarking`: finding the slow part, then proving it got faster; `caching`: finding what's slow before caching it; `flaky-tests` (testing): races behind a test that comes and goes; `go-coding` (coding): goroutines, contexts and the race detector; `load-testing` (testing): finding what gives way when many people arrive. **See:** `resource-budgets`; coding: `c-build`, `cpp-coding`, `error-handling`, `java-coding`, `kotlin-coding`, `python-coding`, `python-versions`, `rust-coding`; git-workflows: `ci-speed`; computer-science: `computer-hardware`, `operating-systems`. **Leads to:** `one-core-speed`, `optimizing-with-agents`, `using-every-core`.
- `using-every-core` **First:** `performance-and-concurrency`: finding what's slow, and races, before splitting work. **With:** `benchmarking`: whether more workers really made it faster; `one-core-speed`: speeding up one core before or beside using more. **See:** `optimizing-with-agents`, `resource-budgets`; computer-science: `computer-hardware`; data: `sql-craftsman`.
- `one-core-speed` **First:** `benchmarking`: run counts and harnesses that prove a gain is real; `performance-and-concurrency`: profiling to find the loop worth tuning. **With:** `computer-hardware` (computer-science): caches, memory channels and vector units code runs on; `using-every-core`: speeding up one core before or beside using more. **See:** `optimizing-with-agents`, `resource-budgets`; computer-science: `algorithms-and-data-structures`.
- `benchmarking` **With:** `performance-and-concurrency`: finding the slow part, then proving it got faster; `using-every-core`: whether more workers really made it faster. **See:** `caching`, `proving-fast-code`, `resource-budgets`, `windows-program-cost`; git-workflows: `ci-speed`; research-and-decisions: `designing-experiments`; testing: `load-testing`; mechanical-and-electrical-engineering: `numerical-methods`; data: `small-data-statistics`. **Leads to:** `one-core-speed`, `optimizing-with-agents`.
- `caching` **With:** `performance-and-concurrency`: finding what's slow before caching it; `slow-dependencies` (coding): serving an old value while its source is down. **See:** `benchmarking`, `resource-budgets`, `web-speed`; git-workflows: `ci-speed`; coding: `error-handling`, `logging-and-observability`; testing: `load-testing`.
- `resource-budgets` **See:** `benchmarking`, `caching`, `one-core-speed`, `performance-and-concurrency`, `using-every-core`, `web-speed`; computer-science: `operating-systems`; coding: `python-versions`, `windows-app-shipping`. **Leads to:** `windows-program-cost`.
- `windows-program-cost` **First:** `resource-budgets`: setting limits and measuring memory and idle use. **See:** `benchmarking`; computer-science: `operating-systems`; coding: `windows-app-shipping`, `windows-desktop-apps`.
- `web-speed` **See:** `caching`, `resource-budgets`; coding: `http-headers-and-cookies`, `python-web-apps`, `web-platform-features`; testing: `load-testing`; user-experience: `tables-and-grids`, `wall-displays`.
- `optimizing-with-agents` **First:** `benchmarking`: run counts and noise, before believing an agent's speedup; `performance-and-concurrency`: profiling to pick a target worth an agent's time. **With:** `proving-fast-code`: proving an agent's fast version gives the same answers. **See:** `one-core-speed`, `using-every-core`; agent-engineering: `agent-harness`; testing: `agent-written-tests`, `test-oracles`, `test-strategy`.
- `proving-fast-code` **With:** `optimizing-with-agents`: proving an agent's fast version gives the same answers; `proving-programs-correct` (computer-science): provers for real code, and what their bounds leave out. **See:** `benchmarking`; testing: `test-oracles`, `test-strategy`.
