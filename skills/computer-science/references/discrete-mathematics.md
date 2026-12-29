# Discrete mathematics

Read this for turning a vague rule into one a program can check, "at least two unless", "every" and
"some", a decision table with holes, how many cases there are, the odds that two IDs collide, when
two schedules meet, an ordering that isn't one, a loop that must end, and what a finite machine can
remember.

It's the shared base for the other computing modules. Chance beyond collisions is
`probability-and-statistics`'s, SQL itself `sql-craftsman`'s, and proof tools
`proving-programs-correct`'s. It builds on school algebra and nothing more. The symbols are
standard. The rules are about where a correct-looking sentence, count or sum is wrong.

## Rules

### From a sentence to a check

1. **Name the things and the set they come from,** then write the sentence with "for every" and
   "there is" in order. "Every machine has a guard" and "one guard serves every machine" differ only
   in that order.
2. **List the readings of each slippery word, and count where they differ:**

| Word | It could mean | Ask |
|---|---|---|
| A unless B | A or B; or exactly one of them | What if both are true? |
| A only if B | If A then B, never "if B then A" | Can B hold without A? |
| or | One or both; or exactly one | Is both allowed? |
| All aren't | None is; or not every one is | Is one enough to pass? |
| Any | Every; or at least one | Which fails it: one bad, or no good? |
| Within 3 days | Of what clock, and is day 3 in? | Working days? |
| Between 5 and 10 | Ends in or out | Is 5 allowed? |

3. **Give the owner the rows that differ, not the formula.** Each is a case they can judge: "a
   sample with full papers: does it ship?" Four rows usually settle it.
4. **Say what happens with nothing in the set.** "Every order is approved" is true of no orders, and
   Python's `all([])` agrees (fact `dmt-all`). Add "and there's at least one" when you mean it.
5. **Negate from the outside in.** Not "every X has some Y" is "some X has no Y". Test the negation
   on one example, since that example is what your check must find.
6. **SQL has a third answer, unknown.** One null in a `NOT IN` list returns no rows at all, with no
   error (fact `dmt-notin`). Use `NOT EXISTS`, which differs once: it keeps rows whose own value is
   null, and `NOT IN` drops them.
7. **A decision table needs two checks: every case has a rule, and no case has two that disagree.**
   Adding up the cases each rule covers proves neither, since an overlap can hide a gap. The code
   below checks both.

### Orders

8. **"Equal within a tolerance" isn't equality.** With 0.5: 0.0 matches 0.4 and 0.4 matches 0.8, but
   0.0 doesn't match 0.8. C++ and Java both require the property this breaks (facts `dmt-cpp-order`,
   `dmt-java-order`). C++ may then crash, Java may throw, and Python returns a wrong order. Sort on
   the exact value, and group afterwards.
9. **"Must come before" is a partial order.** Two items can be unrelated, so a comparison sort can't
   use it. Use a topological sort, and say how ties are broken.

### Counting

10. **Answer four questions before a formula:** does order matter, can things repeat, are the boxes
    told apart, can a box be empty? Then list a small case by program and compare.

| Count of | Formula |
|---|---|
| k of n, order matters, no repeats | n! / (n − k)! |
| k of n, order doesn't | n! / (k! (n − k)!) |
| n like items in k marked boxes | C(n + k − 1, k − 1) |
| n different jobs in order on k marked machines, none idle | n! × C(n − 1, k − 1) |
| The same, machines alike | That over k! |
| Yes/no conditions, n of them | 2ⁿ |

11. **Dividing by k! is right only if every case was counted k! times.** With machines that may be
    idle, two empty ones look the same, and the division fails.
12. **Adding overlapping groups counts the overlap twice.** Subtract pairs, add back triples, and
    check no triple is larger than its pairs.

### Collisions

13. **Pairs grow as the square.** With n random values from N, expect n²/2N colliding pairs. That
    many values give:

| Random bits | One in a million at | Even odds at |
|---|---|---|
| 32 (8 hex digits) | 93 | 77,000 |
| 40 (10 hex digits) | 1,480 | 1.2 million |
| 64 | 6.1 million | 5.1 billion |
| 122 (UUID version 4) | 3.3 × 10¹⁵ | 2.7 × 10¹⁸ |

14. **Cut an ID short only where it's random.** A version 4 UUID has 122 random bits (fact
    `dmt-uuid4`), so its first 8 digits are 32 of them. A version 7 UUID starts with the time (fact
    `dmt-uuid7`), so its first 8 digits are the same for every ID made in the same 65 seconds. Keep
    the end, not the start.
15. **The table assumes nobody is trying.** Against someone choosing both items, a hash is only as
    strong as half its bits.

### Remainders and meeting times

16. **Check the sign.** −7 mod 3 is 2 in Python (fact `dmt-pymod`) and Excel's `MOD`, and −1 in C,
    C# (fact `dmt-csmod`), Go (fact `dmt-gomod`), Java, JavaScript, Rust's `%` and SQL Server.
    `(i − 1) % n` then points before the start of a ring. Write `(i − 1 + n) % n`.
17. **Two repeating times meet only if their starts agree modulo the greatest common divisor of
    their periods.** They then meet every least common multiple. If they don't agree, they never
    meet, however long you wait.
18. **A step of s round a ring of n visits every slot only when s and n share no divisor.** Step 6
    in a ring of 16 sees 8 slots, and the other 8 are never tried.

### Recurrences

| Steps for size n | Total |
|---|---|
| 2 T(n/2) + n | n log n |
| 2 T(n/2) + n / log n | n log log n |
| T(n/3) + T(2n/3) + n | n log n |
| 4 T(n/2) + n² log n | n² log² n |
| T(√n) + 1 | log log n |
| T(n − 1) + n | n² |

19. **The master theorem covers row 1, and in some books 4.** Draw the levels and add them, then
    run the recurrence at three sizes: the ratio should level off, if slowly.

### Loops

20. **State what's true every time round, then check four things:** true before the first pass, kept
    by each pass, enough at the end to give the result, and a whole number that drops each pass and
    can't go below zero. The first two only keep it true (fact `dmt-invariant`), and the last
    proves it stops.
21. **If the proof won't go through, make the statement stronger,** not weaker. That feels
    backwards, but a stronger statement gives each step more to use.

### Machines with a few states

22. **Count what must be remembered.** A regular expression in the strict sense, or a machine with a
    fixed number of states, can check a remainder, a last few symbols or a fixed order. It can't
    match nested brackets of any depth.
23. **"The 8th from the end is 1" needs 2⁸ = 256 states,** while "the 8th from the start" needs 10.
    A short pattern can become a huge machine (fact `dmt-dfa`), so set a state or memory limit.

### Worked examples

Each was solved two ways. The numbers are made up.

- **"At least two of inspection, certificate and sign-off, unless it's a sample."** Of 16 cases, 12
  pass if a sample is excused, and 8 if a sample must not have the papers. The readings differ on
  **4 rows**, each a sample with at least two papers.
- **200,000 records keyed by 9 hex digits of a hash.** Expect 0.29 colliding pairs, a **25%** chance
  of at least one. For under one in a million, use **14 digits**. Thirteen gives 4 in a million.
- **Job A at minutes 5, 23, 41…, every 18; job B at 11, 35…, every 24.** The common divisor is 6,
  and 5 and 11 agree modulo 6. They meet at **minute 59, then every 72**. Move B by one minute and
  they never meet.

```python
from itertools import product


def table_faults(rules, conditions):
    """rules: (name, pattern, action); None in a pattern means "don't care"."""
    gaps, clashes = [], []
    for case in product((0, 1), repeat=conditions):
        hits = [
            (name, action)
            for name, pattern, action in rules
            if all(want is None or want == got for want, got in zip(pattern, case, strict=True))
        ]
        if not hits:
            gaps.append(case)
        elif len({action for _, action in hits}) > 1:
            clashes.append((case, [name for name, _ in hits]))
    return gaps, clashes


# inspection, certificate, sign-off, sample. Coverage is 8 + 4 + 4 = 16 of 16.
rules = [
    ("sample", (None, None, None, 1), "ship"),
    ("two papers", (1, 1, None, None), "ship"),
    ("signed", (1, None, 1, None), "ship"),
]
gaps, clashes = table_faults(rules, 4)
assert len(gaps) == 5 and (0, 1, 1, 0) in gaps and not clashes
rules[2] = ("signed", (1, None, 1, None), "hold")
assert len(table_faults(rules, 4)[1]) == 3
```

**Second checks:** the empty case, the case with everything true, one more and one less than the
limit, and a count redone by listing.

## Mistakes

- **"If A then B" read backwards,** or taken as false when A is false. It's true then.
- **Induction with a gap between the first case and the step.** The step from 1 to 2 is the one to
  try by hand.
- **Average pigeonholes.** 100 jobs on 30 days means some day has at least 4, not that days have
  3.3.
- **"No two share a birthday" odds used for "someone shares mine".** The second is far rarer.
- **A count of states as a count of tests.** Eight switches make 256 cases, and order can multiply
  that again.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Rule | "Unless", "or" or "any" in a requirement with no table of cases | `GAP`, or `BLOCKER` where safety or money rests on it | Rules 2 and 3 |
| Decision table | Cases never enumerated | `GAP` | Rule 7 |
| Null | `NOT IN` over a column that can be null | `BLOCKER` | Rule 6 |
| Order | A tolerance inside a comparison function | `BLOCKER` | Rule 8 |
| ID | A shortened or short random ID with no count and odds | `GAP` | Rules 13 and 14 |
| Loop | No statement of why it ends | `GAP` | Rule 20 |

## Why

### Show rows, not formulas

- **The advice:** settle a rule by showing its owner the cases where readings differ.
- **The reason:** nobody checks a formula they didn't write, and everybody can judge one shipment.
- **What others do, and why:** they pick the likely reading and move on, since asking feels slow.
- **What it costs:** one message with a few rows in it.
- **When to choose differently:** when a law or standard defines the word. Use its definition.

### Count twice

- **The advice:** get a count by formula and by listing a small case.
- **The reason:** a wrong count is always a clean whole number, so nothing about it looks wrong.
- **What others do, and why:** they trust a formula they remember, because it once fitted.
- **What it costs:** five lines of code.
- **When to choose differently:** a rough size is enough. Then round, and say so.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `dmt-all` | True of nothing | [Python docs](https://docs.python.org/3/library/functions.html) | "Return True if all elements of the iterable are true (or if the iterable is empty)." | 2026-12-29 | 2028-12-29 |
| `dmt-notin` | One null spoils `NOT IN` | [PostgreSQL docs](https://www.postgresql.org/docs/current/functions-subquery.html) | "at least one right-hand row yields null, the result of the NOT IN construct will be null, not true" | 2026-12-29 | 2028-12-29 |
| `dmt-cpp-order` | C++ needs "equal" to chain | [C++ draft](https://eel.is/c++draft/alg.sorting) | "equiv(a, b) && equiv(b, c) implies equiv(a, c)" | 2026-12-29 | 2028-12-29 |
| `dmt-java-order` | Java too | [Java](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html) | "compare(x, y)==0 implies that signum(compare(x, z))==signum(compare(y, z))" | 2026-12-29 | 2028-12-29 |
| `dmt-uuid4` | Version 4's random bits | [RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.txt) | "exact required number of bits for random_a, random_b, and random_c (122 bits total)" | 2026-12-29 | 2028-12-29 |
| `dmt-uuid7` | Version 7 starts with time | [RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.txt) | "a Unix timestamp in milliseconds in the most significant 48 bits" | 2026-12-29 | 2028-12-29 |
| `dmt-pymod` | Python's remainder | [Python docs](https://docs.python.org/3/reference/expressions.html) | "result with the same sign as its second operand (or zero)" | 2026-12-29 | 2028-12-29 |
| `dmt-csmod` | C#'s | [Microsoft](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/arithmetic-operators) | "The sign of the non-zero remainder matches the sign of the left-hand operand" | 2026-12-29 | 2028-12-29 |
| `dmt-gomod` | Go's | [Go spec](https://go.dev/ref/spec) | "with x / y truncated towards zero" | 2026-12-29 | 2028-12-29 |
| `dmt-invariant` | Why a kept statement holds | [Mathematics for Computer Science](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) | "true for the start state, then it is true for all reachable states" | 2026-12-29 | 2028-12-29 |
| `dmt-dfa` | Short pattern, huge machine | [Erickson, Models of Computation](https://jeffe.cs.illinois.edu/teaching/algorithms/models/all-models.pdf) | "There are regular languages whose smallest accepting DFA is exponentially larger than their smallest regular expression" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Language documentation and drafts, in the table | Remainders, orders, nulls | PSF, PostgreSQL, BSD and CC BY; short quotes from the rest |
| [RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.txt) | UUIDs | IETF Trust; short quotes |
| [Erickson](https://jeffe.cs.illinois.edu/teaching/algorithms/models/all-models.pdf) | Automata | CC BY 4.0 |
| [Mathematics for Computer Science](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) | Invariants | CC BY-SA |

The remainders in Java, JavaScript, Go and Rust were run here, Excel's is from its maker's page, and
SQL Server's is from memory. The counting formulas were checked by listing small cases. No academic
or licensed expert in the field has reviewed this.
