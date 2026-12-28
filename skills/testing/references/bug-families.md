# Bug families

Read this when a bug has been fixed, or is about to be: where else the same mistake sits, how to
search for it, whether the search itself works, and when the search should stay as a test. It
applies as much to a wrong sentence in a document or a wrong setting as to code.

Proving that a test fails without its fix is `test-gates`'; finding what no test covers,
`test-strategy`; a test that passes and fails on the same code, `flaky-tests`; code an AI agent
wrote, `agent-written-tests`.

## Rules

1. **A fix isn't done until its relatives have been looked for.** Reverting the fix and watching its
   test fail proves that one test works. It says nothing about the next file.
2. **Name the mistake before searching, in one sentence with no file name in it.** "The export
   crashed on a blank date" is a symptom. "A field that may be blank is used unchecked" can be
   searched for.
3. **Search three ways, because relatives don't look alike:**

   | Look for | Example, from a crash on a blank date |
   |---|---|
   | The same code elsewhere | Every other place that formats a date |
   | The same cause in another shape | Every other field that may be blank: a price, a due time, a name |
   | Another way to the same fault | The import, the API and the scheduled job that reach the same function |

4. **Check the other side of every condition you fix.** A missing upper limit often has a missing
   lower one beside it (fact `bf-half-fix`). So do empty and huge, first and last, add and remove,
   Windows and Linux.
5. **Prove the search finds the original first.** Run it on the code as it was before the fix. A
   search that misses the bug you know about can't report that there are no others.
6. **Say what was searched, how many places it looked at and what it found.** "None found" with no
   count can't be told from a search that matched nothing.
7. **Fix the relatives, or write each one down with its place.** Keep them in a commit of their own
   when they'd hide the first fix from a reviewer.
8. **Keep the search as a test when it's right nearly every time,** and give it a floor: it fails if
   it looks at fewer places than it should. One that raises mostly false alarms stays a search you
   run by hand.
9. **After the second bug of one family, change what allows it:** one function everyone calls, a
   type that can't be blank, a linter rule. A third fix in a third place is the wrong answer.
10. **Ask what the fix now lets through.** Code that used to stop early goes on, and what comes next
    meets values it has never seen. When a fix changes which of two things decides, retry each
    check built around the old one, for what it now wrongly accepts and what it wrongly refuses.
11. **A rule that says a check enforces it is a claim: plant the fault and watch.** List such rules,
    break each one once, and either repair the check or stop saying it checks.

### How far to look

| The bug | Look through |
|---|---|
| Lost or wrong data, a security hole, a safety limit | Everything that shares the cause, other programs included |
| A crash or a wrong result | The whole program |
| A wrong word, a stale number, a broken link | The same kind of page or file |
| A one-off, such as a typo in one value | Nowhere else: say so and move on |

## Mistakes

- **A test for exactly the input that was reported, and nothing else.** It keeps that input fixed
  while the one beside it still fails. Test the relatives you found as well.
- **Searching for the words of the bug.** Relatives rarely share them. AI assistants do this often:
  they grep for the string they've replaced, find nothing left, and report the problem gone.
- **Blocking the path instead of the cause.** The report's steps no longer crash, and another route
  still reaches the fault (fact `bf-half-fix`).
- **Reading "0 found" as good news** without running the search on the old code. On this repository
  a first search over 219 table rows found nothing. Run on the old text it missed both errors it was
  written for.
- **Believing a rule because it names its check.** We broke this repository's own rules one by one
  on 2026-12-28. Twelve kinds of fault they forbid went through, though every run was green.
- **Turning every search into a gate.** The second search found both. On today's text it flagged 63
  of 219 rows, and none of those read by hand was a fault, so it stays a search.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Fixes come one place at a time | Two or more fixes in the history with one cause, in different files | `GAP`; `BLOCKER` where the cause loses data or opens a hole | Search for the rest now, then rule 9 |
| No fix says what else was searched | Bug-fix commits and pull requests that name only the reported case | `DRIFT` | A line in the template or checklist: what was searched, how many places, what was found |
| A search kept as a test can pass on nothing | No minimum count of what it examined | `GAP` | Add the floor (rule 8) |

## Why

### Look for the relatives

- **The advice:** after each fix, name the mistake and search for it elsewhere.
- **The reason:** Google's Project Zero studied 18 flaws found in use by attackers in the first half
  of 2022. At least nine were variants of flaws already patched, and at least half could have been
  prevented by fuller fixes and regression tests (fact `bf-pz-variants`). Those are security holes
  in a few large products, not ordinary bugs, so take the lesson and not the rate.
- **What others do, and why:** security teams call it variant analysis, and CodeQL was built for it:
  one known flaw becomes a query for the rest (fact `bf-codeql`).
- **What it costs:** minutes for a word search, and longer where the cause has no fixed spelling.
  Every candidate has to be read.
- **When to choose differently:** in an outage, ship the narrow fix first and search the same day. A
  true one-off needs no search.

### Prove the search, and count

- **The advice:** run it on the old code first, and report how many places it looked at.
- **The reason:** a search that finds nothing looks the same whether the code is clean or the
  pattern is wrong.
- **What others do, and why:** many linters print only what they found, since a count on every run
  is noise. A search written today, for one bug, hasn't earned that trust.
- **What it costs:** one more run, on a checkout of the earlier commit.
- **When to choose differently:** an established linter's own rule comes with tests of its own.

## Facts

Findings and uses, each named elsewhere in this module by its ID. Checked 2026-12-28.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `bf-pz-variants` | Project Zero, first half of 2022: 18 flaws, at least nine of them variants | [Project Zero, June 2022](https://projectzero.google/2022/06/2022-0-day-in-wild-exploitationso-far.html) | "at least nine of the 0-days are variants of previously patched vulnerabilities" | 2026-12-28 | 2028-12-28 |
| `bf-half-fix` | Fixes that blocked one path or one bound | [Project Zero, June 2022](https://projectzero.google/2022/06/2022-0-day-in-wild-exploitationso-far.html) | "it didn’t check a minimum bound on that size" | 2026-12-28 | 2028-12-28 |
| `bf-codeql` | CodeQL's purpose is finding variants of a known flaw | [About CodeQL](https://codeql.github.com/docs/codeql-overview/about-codeql/) | "to identify variants of that vulnerability across a wide range of codebases" | 2026-12-28 | 2027-12-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| [2022 0-day In-the-Wild Exploitation…so far](https://projectzero.google/2022/06/2022-0-day-in-wild-exploitationso-far.html) (Google Project Zero) | How often a patched flaw comes back in another form, and why | Not stated on the page: short quotes only |
| [About CodeQL](https://codeql.github.com/docs/codeql-overview/about-codeql/) | Variant analysis | © GitHub: short quote only |
| This repository's searches of 2026-12-28, and audits of live repositories, unnamed here | A search that missed what it was written for; fixes made one place at a time | Our own |
