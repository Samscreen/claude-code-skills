# Tests that can fail

**Catches:** Checks that pass whatever happens.

**Read first:** `testing`: `test-oracles`, `test-gates`, `bug-families`.

**Needs from you:** How to run the tests, how long they take, and the last few bugs that got
through.

**Looks for:**

- Break the code on purpose, in a copy, and see which tests notice.
- Tests that compare the code with itself.
- The last bugs: would a test catch the same kind today?
- Skipped, flaky and slow tests, and why.
- Break the program where a wrong result reaches a person, at least 15 ways, one at a time. Count
  how many the tests notice, and list the others by file and line.
- A test that only looks for text in the source proves nothing about what the program does.

**Can't settle:** Which failures matter most. The owner ranks them.
