# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `test-gates` **With:** `acceptance-runs`: proving that a passing run could have failed; `bug-families`: proving that a new check would have caught the bug; `ci-workflows` (git-workflows): a CI gate that can really go red; `test-oracles`: a check that can fail, against the right reference; `testing-patterns`: empty runs, skipped tests and mutation tools. **See:** `flaky-tests`, `screenshot-tests`, `test-strategy`; git-workflows: `ci-speed`. **Leads to:** `agent-written-tests`.
- `test-oracles` **With:** `from-request-to-tool` (architecture): proving that old and new numbers match; `legacy-modernization` (architecture): pinning what the old code does today; `test-gates`: a check that can fail, against the right reference; `test-strategy`: what to compare with when no answer is known. **See:** `acceptance-runs`, `agent-written-tests`, `flaky-tests`, `screenshot-tests`, `testing-patterns`; human-factors: `human-factors`; performance: `optimizing-with-agents`, `proving-fast-code`; optimization-and-scheduling: `plan-checking`; computer-science: `proving-programs-correct`.
- `flaky-tests` **With:** `ci-speed` (git-workflows): timing tests and timeouts that come and go; `performance-and-concurrency` (performance): races behind a test that comes and goes; `screenshot-tests`: pictures that differ from run to run. **See:** `acceptance-runs`, `agent-written-tests`, `test-gates`, `test-oracles`, `test-strategy`, `testing-patterns`.
- `screenshot-tests` **With:** `flaky-tests`: pictures that differ from run to run. **See:** `test-gates`, `test-oracles`; user-experience: `design-systems`, `feedback-loop`, `gui-testing`.
- `testing-patterns` **With:** `agent-written-tests`: test doubles, mutation tools and runner settings; `test-gates`: empty runs, skipped tests and mutation tools; `test-strategy`: the mix of tests and the tools that run them. **See:** `flaky-tests`, `test-oracles`; coding: `c-testing`, `kotlin-coding`, `python-coding`; git-workflows: `ci-speed`, `ci-workflows`; user-experience: `gui-testing`; computer-science: `proving-programs-correct`.
- `agent-written-tests` **First:** `test-gates`: seeing a test fail before trusting that it passes. **With:** `testing-patterns`: test doubles, mutation tools and runner settings. **See:** `flaky-tests`, `test-oracles`; performance: `optimizing-with-agents`.
- `acceptance-runs` **With:** `test-gates`: proving that a passing run could have failed. **See:** `flaky-tests`, `test-oracles`, `test-strategy`; user-experience: `gui-testing`; optical-discs: `optical-drives`.
- `test-strategy` **With:** `test-oracles`: what to compare with when no answer is known; `testing-patterns`: the mix of tests and the tools that run them. **See:** `acceptance-runs`, `bug-families`, `flaky-tests`, `test-gates`; git-workflows: `ci-speed`; research-and-decisions: `designing-experiments`; architecture: `legacy-modernization`; performance: `optimizing-with-agents`, `proving-fast-code`.
- `load-testing` **With:** `performance-and-concurrency` (performance): finding what gives way when many people arrive. **See:** performance: `benchmarking`, `caching`, `web-speed`; operations: `internal-tools-on-windows`; coding: `python-web-apps`, `slow-dependencies`; data: `sql-craftsman`.
- `bug-families` **With:** `test-gates`: proving that a new check would have caught the bug. **See:** `test-strategy`.
