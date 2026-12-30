# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `test-gates` **With:** `acceptance-runs`: proving that a passing run could have failed;
  `bug-families`: proving that a new check would have caught the bug; `ci-workflows`
  (git-workflows): a CI gate that can really go red; `test-oracles`: a check that can fail, against
  the right reference; `testing-patterns`: empty runs, skipped tests and mutation tools. **See:**
  `ci-speed` (git-workflows), `flaky-tests`, `screenshot-tests`, `test-strategy`. **Leads to:**
  `agent-written-tests`.
- `test-oracles` **With:** `from-request-to-tool` (architecture): proving that old and new numbers
  match; `legacy-modernization` (architecture): pinning what the old code does today; `test-gates`:
  a check that can fail, against the right reference; `test-strategy`: what to compare with when no
  answer is known. **See:** `acceptance-runs`, `agent-written-tests`, `flaky-tests`, `human-factors`
  (human-factors), `optimizing-with-agents` (performance), `plan-checking`
  (optimization-and-scheduling), `proving-fast-code` (performance), `proving-programs-correct`
  (computer-science), `screenshot-tests`, `testing-patterns`.
- `flaky-tests` **With:** `ci-speed` (git-workflows): timing tests and timeouts that come and go;
  `performance-and-concurrency` (performance): races behind a test that comes and goes;
  `screenshot-tests`: pictures that differ from run to run. **See:** `acceptance-runs`,
  `agent-written-tests`, `test-gates`, `test-oracles`, `test-strategy`, `testing-patterns`.
- `screenshot-tests` **With:** `flaky-tests`: pictures that differ from run to run. **See:**
  `design-systems` (user-experience), `feedback-loop` (user-experience), `gui-testing`
  (user-experience), `test-gates`, `test-oracles`.
- `testing-patterns` **With:** `agent-written-tests`: test doubles, mutation tools and runner
  settings; `test-gates`: empty runs, skipped tests and mutation tools; `test-strategy`: the mix of
  tests and the tools that run them. **See:** `c-testing` (coding), `ci-speed` (git-workflows),
  `ci-workflows` (git-workflows), `flaky-tests`, `gui-testing` (user-experience), `kotlin-coding`
  (coding), `proving-programs-correct` (computer-science), `python-coding` (coding), `test-oracles`.
- `agent-written-tests` **First:** `test-gates`: seeing a test fail before trusting that it passes.
  **With:** `testing-patterns`: test doubles, mutation tools and runner settings. **See:**
  `flaky-tests`, `optimizing-with-agents` (performance), `test-oracles`.
- `acceptance-runs` **With:** `test-gates`: proving that a passing run could have failed. **See:**
  `flaky-tests`, `gui-testing` (user-experience), `optical-drives` (optical-discs), `test-oracles`,
  `test-strategy`.
- `test-strategy` **With:** `test-oracles`: what to compare with when no answer is known;
  `testing-patterns`: the mix of tests and the tools that run them. **See:** `acceptance-runs`,
  `bug-families`, `ci-speed` (git-workflows), `designing-experiments` (research-and-decisions),
  `flaky-tests`, `legacy-modernization` (architecture), `optimizing-with-agents` (performance),
  `proving-fast-code` (performance), `test-gates`.
- `load-testing` **With:** `performance-and-concurrency` (performance): finding what gives way when
  many people arrive. **See:** `benchmarking` (performance), `caching` (performance),
  `internal-tools-on-windows` (operations), `python-web-apps` (coding), `slow-dependencies`
  (coding), `sql-craftsman` (data), `web-speed` (performance).
- `bug-families` **With:** `test-gates`: proving that a new check would have caught the bug.
  **See:** `test-strategy`.
