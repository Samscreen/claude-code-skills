# Algorithms and data structures

Read this for picking a structure or an algorithm before writing it: how many steps and bytes it
will take, what a library's sort or hash map promises, shortest paths, dynamic programming, a
problem called NP-hard, a filter or counter that estimates, and data too big for memory.

Finding a slow line by profiling is `performance-and-concurrency`'s, memory layout
`one-core-speed`'s, a solver's settings `optimization-and-scheduling`'s and database indexes
`sql-craftsman`'s. It builds on `discrete-mathematics` for counting, recurrences and invariants, and
on `probability-and-statistics` for expected cost and error. The rules cover what makes a right
algorithm wrong in a real program.

## Rules

1. **Write four numbers first:** how many items now, how many in five years, bytes per item, and how
   often it runs. Then count steps, not letters: n² at n = 2,000 is 4 million steps, which is
   nothing. At n = 200,000 it's 40 billion.
2. **Say which bound you mean.** Worst case holds always. Expected holds over the program's own
   random choices, or over luck in the input, which an attacker can take away. Amortized holds over
   a run of calls, so one call can still pause.
3. **Count bytes as well as steps.** On CPython 3.13, per whole number stored, measured: 40 in a
   `list`, 65-77 a `set`, 69-88 a `dict`, 8 an `array`.
4. **Read what the library promises,** in the table below, not what one run did.
5. **Try every tiny input against brute force** before trusting a greedy rule or a table-filling
   loop. All inputs up to 6 items find most mistakes in a second.
6. **A greedy rule needs a proof.** Show that swapping its choice into any best answer never makes
   that answer worse. A textbook author's blunt advice is to assume it fails (fact `alg-greedy`).

### What library containers promise

| Language | Sort that keeps ties in order | Sort that doesn't | Order when you walk a map |
|---|---|---|---|
| Python | `sorted`, `list.sort` (fact `alg-py-stable`) | None | `dict`: insertion; `set`: none |
| JavaScript | `sort`, since ES2019 | None | Object: whole-number keys first, then insertion; `Map`: insertion |
| Java | `Arrays.sort` on objects, `List.sort` | None | `HashMap`: none; `LinkedHashMap`: insertion |
| C# | `OrderBy`, in memory only | `List.Sort`, `Array.Sort` (fact `alg-cs-sort`); PLINQ, EF `OrderBy` | `Dictionary`: undefined |
| C++ | `stable_sort` | `sort` | `unordered_map`: none; `map`: sorted |
| Go | `slices.SortStableFunc` | `slices.Sort`, `SortFunc`, `sort.Slice` (fact `alg-go-sort`) | None, and it varies (fact `alg-go-map`) |
| Rust | `sort`, `sort_by` | `sort_unstable` | `HashMap`: none; `BTreeMap`: sorted |
| PowerShell | `-Stable`, from 6.2 | `Sort-Object` | `[ordered]`: insertion |

7. **A queue by priority isn't first in, first out on ties** (fact `alg-cs-pq`). Python's heap and
   C++'s don't promise it either. Put a counter in the key: (priority, arrival number, item).
8. **Never sort with a comparison that contradicts itself.** One NaN, "not a number", is enough. The
   same six values, 5, 3, NaN, 1, 4, 2, sorted here:

| Call | Result |
|---|---|
| Python 3.13 `sorted` | `[3, nan, 1, 2, 4, 5]`, wrong, with no error |
| Go 1.24 `slices.Sort` | NaN first, the rest right |
| Java 21 `Arrays.sort(double[])` | NaN last, the rest right |
| Rust `sort_by` with `partial_cmp().unwrap()` | Panics. `total_cmp` works |
| Node 22, `(a, b) => a - b` | Right on these six. `[3, NaN, 1, 2]` comes back unsorted |

   In C++ a bad comparison is undefined behavior, and Rust may panic (fact `alg-rust-order`). Take
   the NaNs out first and count them.

### Keys an attacker can choose

9. **Most hash maps go n² if every key collides.** Python salts strings and bytes, not whole
   numbers (fact `alg-py-salt`), whose hash is the value modulo a fixed prime (fact `alg-py-mod`).
   Go's and Rust's own maps seed every key.
10. **Patch, and cap the bytes.** In March 2026 Node.js fixed collisions from strings that look like
    whole numbers, reached through `JSON.parse` (facts `alg-node-flood`, `alg-node-json`). Cap the
    body size before parsing: values are hashed too, before you see them.

### Which method, and where it stops

| Need | Method, and its steps | Stops when |
|---|---|---|
| Shortest path | Dijkstra with a heap: (V + E) log V | Any edge is negative |
| The same, with negative edges | Bellman-Ford: V × E | A loop it can reach has negative total: report it |
| An order that respects "before" | Topological sort: V + E | There's a cycle: name its members |
| Best one-to-one pairing | Hungarian: n³ | Side rules appear: use a solver |
| Pick items under one limit | Table over the limit: n × W | W is huge or has decimals |
| Cover everything with few sets | Greedy: within a factor of about ln n | You need the fewest: use a solver |
| The k largest | A heap of k: n log k | k nears n: sort. For 10 of a million, 19 ms against 284 here |

11. **Never add a constant to every edge to remove negatives.** It charges long paths more, and the
    winner changes. Johnson's method shifts each edge by its two ends, so path order holds.
12. **A 2025 method beats Dijkstra on sparse graphs, on paper** (fact `alg-sssp`). Keep Dijkstra in
    programs.
13. **"NP-hard" isn't an answer.** Check the size first: 300 parts under a 24,000 kg limit in whole
    kilograms is 7.2 million steps. Then look for a special shape, such as a tree or intervals. Then
    try an exact solver: one did 85,900 cities, in 129 CPU-years (fact `alg-concorde`). Last comes a
    heuristic, **with a bound** on how far off it can be.

### Estimates that save memory

| Structure | Answers | Size | Fails when |
|---|---|---|---|
| Bloom filter | "Surely not" or "probably" in the set | 9.6 bits a key for 1% false yes | More keys than planned: no error, many false yes |
| HyperLogLog | How many different items | 16,384 registers for 0.8% (fact `alg-hll`) | You subtract two estimates |
| Count-min sketch | How often an item came, never too low | 2,719 × 5 counters for 0.1% of the stream, 99 times in 100 | The item is rarer than that 0.1% |

14. **Alarm on a filter's key count, and rebuild it before the plan is passed.** Use one only where
    a false yes can be handled.

### Bigger than memory

15. **Count passes over the disk, not comparisons.** Sort runs that fill memory, then merge M/B − 1
    of them at once, for memory M and buffer B. One merge pass is enough while memory is over about
    √(data × B). Try a database, or the system's own sort command, first: both already do this.

### Worked examples

Each was solved two ways. The numbers are made up.

- **An overfilled Bloom filter.** Built for 10 million keys at 1%, it takes 95.9 million bits and 7
  hashes. With 20 million keys the false-yes rate is **15.7%**, and with 40 million **67.8%**. A
  real filter at a five-hundredth of the size gave 15.7% too.
- **Sorting 2 TB with 16 GB of memory,** 8 MB buffers and a disk that moves 250 MB/s: 125 runs, one
  merge pass, 8 TB moved, **8.9 hours**. Seeks may add 1.4. It works down to 4.01 GB.
- **Users seen by both of two sites,** 5 million each and 60,000 shared, by adding two HyperLogLogs
  and subtracting the union's. If errors were unrelated, one sigma is ±99,000. Four hundred
  simulated runs at a tenth of the size gave a spread worth **±61,000**, since the sketches share
  users. Both say the same: the answer is noise. Keep a sample of hashed ids instead.

```python
import math
from itertools import product


def false_yes(bits, hashes, keys):
    return (1 - math.exp(-hashes * keys / bits)) ** hashes


def best_load(items, limit):  # items are (whole weight, value)
    best = [0] * (limit + 1)
    for weight, value in items:
        for room in range(limit, weight - 1, -1):  # upward would reuse an item
            best[room] = max(best[room], best[room - weight] + value)
    return best[limit]


def every_subset(items, limit):
    loads = (
        [item for item, taken in zip(items, pick, strict=True) if taken]
        for pick in product((0, 1), repeat=len(items))
    )
    return max(sum(v for _, v in x) for x in loads if sum(w for w, _ in x) <= limit)


assert 0.156 < false_yes(95.93e6, 7, 20e6) < 0.158
kinds = [(1, 2), (2, 3), (3, 7)]
for items in product(kinds, repeat=4):
    assert all(best_load(items, c) == every_subset(items, c) for c in range(8))
```

**Second checks:** no items, one item, all equal, already sorted, and the largest size you'll meet.

## Mistakes

- **`(low + high) / 2` in 32-bit numbers.** It overflowed in Java's own library (fact `alg-mid`).
  Use `low + (high - low) / 2`.
- **A binary search that sets `low = mid`** with a midpoint rounded down. It never ends on two
  items.
- **The knapsack loop run upward.** It uses an item twice, and gives a better, false answer.
- **Shuffling from a 32-bit seed.** Only 4.3 billion of a deck's orders can come up, and a repeat is
  as likely as not by about 77,000 shuffles.
- **`list.pop(0)` in a loop.** Each step moves the rest: n² in disguise.
- **Assuming a famous library is right.** Python's list sort broke its own invariant for years,
  until researchers tried to prove it (fact `alg-timsort`).

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Sort | Floats sorted with no NaN check, or a tolerance inside a comparison | `BLOCKER` where money, safety or a record depends on the order, else `GAP` | Rule 8 |
| Hash keys | Keys from the public with no cap | `BLOCKER` | Rule 10 |
| Paths | Dijkstra on edges that can go negative | `BLOCKER` | Rule 11 |
| Ties | Order from an unstable sort, a map or SQL's `ORDER BY` ties | `GAP` | Rules 4 and 7 |
| Estimates | A Bloom filter with no count, or two estimates subtracted | `GAP` | Rule 14 |
| Heuristic | "NP-hard" with no size worked out and no bound | `GAP` | Rule 13 |

## Why

### Count before choosing

- **The advice:** work out steps and bytes at the largest size first.
- **The reason:** a slow method on small data beats a clever one you got wrong, and no tuning saves
  n² at a large n.
- **What others do, and why:** they reach for the best big-O, because that's what courses grade.
- **What it costs:** two minutes and a guess at growth.
- **When to choose differently:** throwaway code on data you can see.

### Brute force as the judge

- **The advice:** keep the slow, obvious version and compare on every tiny input.
- **The reason:** a wrong greedy or table method gives believable answers, never an error.
- **What others do, and why:** they check two examples by hand, since it's quick.
- **What it costs:** ten lines of test.
- **When to choose differently:** when a library already does it. Test your use of it instead.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `alg-greedy` | Greedy needs proof | [Erickson, Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/Algorithms-JeffE.pdf) | "optimization problems that can be solved correctly by a greedy algorithm are quite rare" | 2026-12-29 | 2028-12-29 |
| `alg-py-stable` | Python's sort keeps ties | [Python docs](https://docs.python.org/3/howto/sorting.html) | "Sorts are guaranteed to be stable" | 2026-12-29 | 2028-12-29 |
| `alg-cs-sort` | `List.Sort` doesn't | [Microsoft](https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.list-1.sort?view=net-10.0) | "This implementation performs an unstable sort" | 2026-12-29 | 2027-12-29 |
| `alg-cs-pq` | Ties in .NET's priority queue | [Microsoft](https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.priorityqueue-2?view=net-10.0) | "the type does not guarantee first-in-first-out semantics for elements of equal priority" | 2026-12-29 | 2027-12-29 |
| `alg-go-sort` | Go's plain sort doesn't | [Go docs](https://pkg.go.dev/slices) | "This sort is not guaranteed to be stable." | 2026-12-29 | 2027-12-29 |
| `alg-go-map` | Go map order | [Go spec](https://go.dev/ref/spec) | "The iteration order over maps is not specified" | 2026-12-29 | 2028-12-29 |
| `alg-rust-order` | A bad order in Rust | [Rust docs](https://doc.rust-lang.org/std/primitive.slice.html) | "does not implement a total order, the function may panic" | 2026-12-29 | 2027-12-29 |
| `alg-py-salt` | What Python salts | [Python docs](https://docs.python.org/3/reference/datamodel.html) | "values of str and bytes objects are “salted” with an unpredictable random value" | 2026-12-29 | 2027-12-29 |
| `alg-py-mod` | Whole numbers hash predictably | [Python docs](https://docs.python.org/3/library/stdtypes.html) | "P = 2**61 - 1 on machines with 64-bit C longs" | 2026-12-29 | 2027-12-29 |
| `alg-node-flood` | CVE-2026-21717 | [Node.js, March 2026](https://nodejs.org/en/blog/vulnerability/march-2026-security-releases) | "causes integer-like strings to be hashed to their numeric value, making hash collisions trivially predictable" | 2026-12-29 | 2027-12-29 |
| `alg-node-json` | How it's reached | [Node.js, March 2026](https://nodejs.org/en/blog/vulnerability/march-2026-security-releases) | "any endpoint that calls JSON.parse() on attacker-controlled input" | 2026-12-29 | 2027-12-29 |
| `alg-sssp` | Faster than Dijkstra, in theory | [Duan and others, 2025](https://arxiv.org/abs/2504.17033) | "Breaking the Sorting Barrier for Directed Single-Source Shortest Paths" | 2026-12-29 | 2027-12-29 |
| `alg-concorde` | Exact routes at size | [Concorde](https://www.math.uwaterloo.ca/tsp/concorde.html) | "the largest having 85,900 cities" | 2026-12-29 | 2028-12-29 |
| `alg-hll` | HyperLogLog's error | [Flajolet and others, 2007](https://algo.inria.fr/flajolet/Publications/FlFuGaMe07.pdf) | "the relative accuracy (the standard error) is typically about 1.04/" | 2026-12-29 | 2028-12-29 |
| `alg-mid` | The midpoint bug | [Bloch, 2006](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/) | "it fails if the sum of low and high is greater than the maximum positive int value" | 2026-12-29 | 2028-12-29 |
| `alg-timsort` | A proof found the fault | [CPython notes](https://raw.githubusercontent.com/python/cpython/main/Objects/listsort.txt) | "Researchers discovered that when trying to complete a computer-generated correctness proof" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Language documentation, in the table | What containers promise | PSF, BSD, MIT or Apache-2.0, CC BY or CC BY-SA |
| [Erickson, Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/Algorithms-JeffE.pdf) | Greedy proofs, graphs | CC BY 4.0 |
| Papers by their authors, in the table | HyperLogLog, shortest paths | Short quotes |

The JavaScript, Java, C++, Rust and PowerShell rows come from their own documentation, read but not
quoted. The Hungarian, count-min and greedy cover rows are from memory. No academic or licensed
expert in the field has reviewed this.
