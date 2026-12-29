# Languages and parsers

Read this for reading or writing a small language, file format, formula box, query syntax or
compiler: grammars, tokens, operator precedence, parser generators, error messages, regular
expressions that hang, scope and types, interpreters against compilers, garbage collectors,
undefined behavior, and parsing input you don't trust.

What to accept from outside, and escaping it, is `input-handling`'s; YAML and TOML settings files
are `config-formats`'s; adding types to existing code is `types`'s. It builds on
`discrete-mathematics` for automata and induction, and on `algorithms-and-data-structures` for cost.
The rules cover where a parser that passes its examples still goes wrong.

## Rules

### Before writing one

1. **Don't invent a language until the simpler things fail,** in this order: a settings file with a
   schema; a table of rows; a library in a language people already know; an existing small language
   you embed. A new one also needs error messages, an editor mode, a manual, a debugger and a way to
   change version. Budget for those.
2. **Write 20 examples and 10 rejects before the grammar.** Each reject needs the error you want.
3. **Settle operators first, in a table.** Languages disagree. Minus two squared, typed plainly:

| Where | `-2**2` or `-2^2` | `2**3**2` or `2^3^2` |
|---|---|---|
| Python (fact `lgp-power`), Ruby | −4 | 512 |
| JavaScript | Syntax error, on purpose | 512 |
| Bash | 4 | 512 |
| Excel; VBA | 4; −4 | 64 |
| C#, C, Java, Go, PowerShell | None; `^`, where there is one, means exclusive or | |

   If yours is ambiguous, do as JavaScript does and demand brackets.

### Choosing a parser

| Kind | Good for | Stops when |
|---|---|---|
| Hand-written recursive descent, with Pratt for operators | Most small languages. Best errors, no tools | The grammar changes weekly |
| LR generator (Bison, Menhir) | A fixed grammar, checked for conflicts | You need friendly errors |
| PEG, or parser combinators | Small formats, quick to write | Order hides rules, as below |
| ANTLR | One grammar, several languages | You can't ship its runtime |
| Tree-sitter | Editors: works on broken code | You need strict yes or no |

4. **A conflict warning is a question about your grammar.** Bison goes on and shifts (fact
   `lgp-shift`), which suits a dangling `else` and wrecks subtraction. Ask for an example input with
   `-Wcounterexamples`. `%expect 1` only pins the count.
5. **In a PEG, put the longer choice first.** `"<" / "<="` never matches `<=`, and nothing warns
   you. Its loops are greedy too: `a* a` can never match (fact `lgp-peg`). End keywords with
   "no word character next", or `index` reads as `in`.
6. **Give every token and tree node its place in the source.** You can't add it later.
7. **After an error, skip to a safe point,** such as a semicolon or a line end, and go on. Report
   the first error in each stretch, with line, column, what was found and what would fit.
8. **Fail if anything is left over.** A parser that stops early accepts `12abc` as 12.
9. **Print and parse back.** The tree must match for every example and for thousands of random
   trees. It's a parser's cheapest strong test.

### Regular expressions

10. **Two ways to match the same text means trouble when the match fails.** Python's `re` and
    JavaScript, measured or worked out:

| Pattern, on text that fails at the end | Time grows as |
|---|---|
| `^(\w+\s?)*$` | 2ⁿ: 22 letters took 0.3 s, and 40 would take most of a day |
| `^\d*\d*\d*$` | n³ |
| `\s+$` searched for in a run of spaces | n² |
| `^(.*?,){11}P` | n¹¹ |
| `^\d+(,\d+)*$` | n: the comma leaves one way |

11. **Untrusted text needs an engine with a time guarantee.** Go, Rust and RE2 have one (fact
    `lgp-re2`). .NET 7 has `RegexOptions.NonBacktracking`, for trusted patterns (fact `lgp-dotnet`).
    Python and Java don't; V8's is experimental. Cap length always: finding every match can be n².
    Java and Python 3.11 have `\d++`, which never backs up. One pattern stopped a network in 2019
    (fact `lgp-cloudflare`).
12. **Don't parse nested things with one.**

### Input you don't trust

13. **Set limits before parsing:** bytes, nesting depth, count of items, and size of any number.
14. **Use one parser for the check and for the use.** Two parsers that disagree are how a bad
    request passes a filter. JSON leaves repeated names undefined (fact `lgp-json-dup`): Python and
    JavaScript keep the last.
15. **Never `eval`.** Python's `ast.literal_eval` runs no code, but it can still be crashed, and its
    own page says not to give it untrusted data (fact `lgp-literal`). Emptying the built-in names
    given to `eval` protects nothing.
16. **YAML's words change type.** PyYAML 6.0.3 reads `NO` as false, `012` as 10, `1:30` as 90 and
    `1e3` as text. A YAML 1.2 parser reads text, 12, text and 1000. Quote them, or use JSON or TOML.

### Names, types and trees

17. **Resolve names in a pass of their own,** before running anything. Decide early whether a loop
    makes a new variable each time round. Go does if `go.mod` says 1.22 or later, C# in `foreach`,
    not `for`; Python shares one.
18. **Check types on the tree, and carry on after an error** with an "unknown" type that fits
    anything, so one mistake gives one message.
19. **Long chains make deep trees.** `1+1+…` with 5,000 terms parses in a loop, then crashes a
    recursive evaluator at Python's limit of 1,000. Loop down the left side, or keep one node with
    many children.
20. **Go only as far as speed needs.** One expression of nine operators, on CPython 3.13: 3.9 µs
    walking the tree, 0.8 with the tree turned once into nested functions, 0.1 compiled as a Python
    function. For more, turn the tree into simple numbered steps, an intermediate form, and hand
    those to a runtime or library that already generates machine code.

### What the runtime does behind you

21. **A compiler may delete an overflow check that relies on undefined behavior** (fact `lgp-ub`).
    With gcc 13.3 and clang 18.1 at `-O2`, `if (a + b < a)` on `int` became "is b negative", and
    `if (p + len < p)` on a pointer became a test of `len` alone. Use `__builtin_add_overflow`,
    or C23's `ckd_add`. The same test on 16-bit unsigned values is always false, since they widen to
    `int`.
22. **Know which collector you have:**

| Kind | Where | Costs you |
|---|---|---|
| Reference counts, plus a cycle finder | CPython, Swift (no finder) | A write per copy; cycles wait or leak |
| Tracing, young and old | JVM, .NET, V8 | Pauses, and spare memory to run in |
| Tracing, mostly alongside | Go, ZGC | Processor time, and more spare memory |
| Ownership checked at compile time | Rust | Design effort; cycles need care |

23. **Go's heap runs to about twice what's live.** With 600 MB live, 40 MB of roots and `GOGC=100`,
    the next target is 600 + 640 = 1,240 MB (fact `lgp-gogc`). In a 1 GB container, set
    `GOMEMLIMIT`.
24. **Defaults moved lately.** Python 3.14.0 to 3.14.4 had a new incremental collector, taken out
    for using too much memory (fact `lgp-pygc`). Java 27 uses G1 everywhere (fact `lgp-g1`), where
    Java 25 picks Serial on a small machine. Python 3.15's built-in compiler to machine code is
    off by default; its authors claim 7-8% on Linux (fact `lgp-pyjit`).

### Worked examples

Each was solved two ways.

- **`n-n*n-n*n` under "E is E−E, E*E or n"** has **14** trees: the Catalan number for 4 operators,
  and the same by adding up splits. The language itself is fine. A layered grammar gives one tree.
- **A Pratt parser,** checked against Python's own on 2,000 random expressions:

```python
import random
import re

PIECE = re.compile(r"\s*([0-9]+|\*\*|[-+*()])")
LEFT = {"+": 10, "-": 10, "*": 20, "**": 40}
MINUS = 30  # looser than **, tighter than *


def calculate(text, max_length=10_000, max_depth=50):
    text = text.rstrip()
    if len(text) > max_length:
        raise ValueError("too long")
    tokens, at, here = [], 0, 0
    while at < len(text):
        if not (found := PIECE.match(text, at)):
            raise ValueError(f"after column {at}: bad character")
        tokens.append((found.start(1) + 1, found[1]))
        at = found.end()
    tokens.append((at + 1, "end"))

    def parse(power, depth):
        nonlocal here
        if depth > max_depth:
            raise ValueError("nested too deeply")
        column, piece = tokens[here]
        here += 1
        if piece.isdigit():
            left = int(piece)
        elif piece == "-":
            left = -parse(MINUS, depth + 1)
        elif piece == "(":
            left = parse(0, depth + 1)
            if tokens[here][1] != ")":
                raise ValueError(f"column {tokens[here][0]}: expected ')'")
            here += 1
        else:
            raise ValueError(f"column {column}: expected a number")
        while LEFT.get(sign := tokens[here][1], 0) > power:  # a loop, so chains don't nest
            here += 1
            right = parse(LEFT[sign] - (sign == "**"), depth + 1)  # ** groups to the right
            if sign == "**":
                if not 0 <= right <= 64 or abs(left) > 10**6:
                    raise ValueError("bad power")
                left **= right
            else:
                left = {"+": left + right, "-": left - right, "*": left * right}[sign]
        return left

    value = parse(0, 0)
    if tokens[here][1] != "end":
        raise ValueError(f"column {tokens[here][0]}: expected an operator")
    return value


assert calculate("-2**2") == -4 and calculate("2**3**2") == 512
assert calculate("8-3-2") == 3 and calculate("+".join(["1"] * 5000)) == 5000
for bad in ("12abc", "(1", "2 3", "", "(" * 99, "9**9**9"):
    try:
        raise AssertionError(calculate(bad))
    except ValueError:
        pass
pick = random.Random(1)
for _ in range(2000):
    text = "3"
    for _ in range(pick.randrange(6)):
        text = f"({text})" if pick.random() < 0.3 else text
        text = f"{pick.choice(['', '-'])}{text}{pick.choice(['+', '-', '*', '*-'])}2"
        text += pick.choice(["", "**2"])
    assert calculate(text) == eval(text), text
```

## Mistakes

- **Tokenizing and parsing with string splits.** The first comma inside quotes ends it.
- **Growing a settings file into a language,** one `if` at a time, with no grammar anywhere.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| `eval` | Any outside text reaching it | `BLOCKER` | Rule 15 |
| Regex | A loop inside a loop, or public patterns, on an engine with no guarantee | `BLOCKER` on a public service, else `GAP` | Rules 10 and 11 |
| Limits | A parser with no size or depth cap | `GAP` | Rule 13 |
| Conflicts | Warnings silenced, with no example read | `GAP` | Rule 4 |
| Overflow | A check that adds first | `BLOCKER` in C or C++ | Rule 21 |

## Why

### Not inventing one

- **The advice:** use a format or language that exists.
- **The reason:** the parser is a week, and everything around it is years.
- **What others do, and why:** they start one because the first version is quick.
- **What it costs:** some awkwardness for its writers.
- **When to choose differently:** its users already have a notation on paper.

### Writing the parser by hand

- **The advice:** recursive descent with a Pratt loop.
- **The reason:** it's a few hundred lines you can step through, and you own the messages.
- **What others do, and why:** a generator finds ambiguity for you, which hand code never will.
- **What it costs:** you must test for that yourself, against a second parser or by printing back.
- **When to choose differently:** a published grammar you must match exactly.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `lgp-power` | Python's minus and power | [Python docs](https://docs.python.org/3/reference/expressions.html) | "The power operator binds more tightly than unary operators on its left" | 2026-12-29 | 2028-12-29 |
| `lgp-shift` | What a conflict does | [Bison manual](https://raw.githubusercontent.com/akimd/bison/master/doc/bison.texi) | "the lookahead token has no precedence, then the default is to shift" | 2026-12-29 | 2028-12-29 |
| `lgp-peg` | Greedy loops | [Ford, 2004](https://bford.info/pub/lang/peg.pdf) | "The expression ‘a* a’ for example can never match any string" | 2026-12-29 | 2028-12-29 |
| `lgp-re2` | A time guarantee | [RE2](https://raw.githubusercontent.com/google/re2/main/README.md) | "One of its primary guarantees is that the match time is linear in the length of the input string." | 2026-12-29 | 2027-12-29 |
| `lgp-dotnet` | .NET's, on request | [Microsoft](https://learn.microsoft.com/en-us/dotnet/standard/base-types/backtracking-in-regular-expressions) | "designed to execute in time proportional to the length of the input" | 2026-12-29 | 2027-12-29 |
| `lgp-cloudflare` | One bad pattern | [Cloudflare, 2019](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/) | "a poorly written regular expression that ended up creating excessive backtracking" | 2026-12-29 | 2028-12-29 |
| `lgp-json-dup` | Repeated names | [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.txt) | "the behavior of software that receives such an object is unpredictable" | 2026-12-29 | 2028-12-29 |
| `lgp-literal` | `literal_eval` has limits | [Python docs](https://docs.python.org/3/library/ast.html) | "untrusted data is thus not recommended" | 2026-12-29 | 2027-12-29 |
| `lgp-ub` | Checks removed | [LLVM blog](https://blog.llvm.org/2011/05/what-every-c-programmer-should-know.html) | "knowing that INT_MAX+1 is undefined allows optimizing" | 2026-12-29 | 2028-12-29 |
| `lgp-gogc` | Go's next heap | [Go GC guide](https://go.dev/doc/gc-guide) | "Target heap memory = Live heap + (Live heap + GC roots) * GOGC / 100" | 2026-12-29 | 2027-12-29 |
| `lgp-pygc` | Taken back in 3.14.5 | [Python 3.14 notes](https://docs.python.org/3/whatsnew/3.14.html) | "it has been reverted back to the generational GC from 3.13" | 2026-12-29 | 2027-12-29 |
| `lgp-g1` | JDK 27's default | [JEP 523](https://openjdk.org/jeps/523) | "the default collector in all environments, rather than just server environments" | 2026-12-29 | 2027-12-29 |
| `lgp-pyjit` | Python 3.15's compiler | [Python 3.15 notes](https://docs.python.org/3/whatsnew/3.15.html) | "geometric mean performance improvement for the JIT over the standard CPython interpreter" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Language and tool documentation, in the table | Behavior and defaults | PSF, BSD, CC BY or CC BY-SA; short quotes from GNU's and Oracle's |
| Ford's paper, and engineering blogs, in the table | PEG, regex, compilers | Short quotes |

The C standard, the dragon book and Menhir's and ANTLR's manuals weren't quoted, and Excel's and
.NET's behavior is from their makers' pages. No academic or licensed expert in the field has
reviewed this.
