# Python versions and 3.15

Read this for moving a project to a newer Python, or for using what 3.15 added: `lazy import`,
`frozendict`, `sentinel`, closed `TypedDict`, `TypeForm` and the `profiling` package, what each
type checker makes of them, and what a library does for older versions.

The toolchain, encodings and `requires-python` are `python-coding`'s. Building and publishing are
`python-packaging`'s, and free threading `performance-and-concurrency`'s. Which branches still get
fixes is the project-bootstrap-and-audit standard's *Language toolchains*; Python 2 is
`legacy-languages`'.

## Rules

1. **Raise `requires-python` before you use new syntax.** `lazy import` is a syntax error on 3.14,
   so a library that still supports 3.12 can't contain it anywhere it's imported.
2. **Move up one version at a time:** run the tests with `-W error::DeprecationWarning` on the old
   version, fix what fails, then switch CI to test both.
3. **Make an import lazy only where it's slow and often unused,** after measuring with
   `-X importtime`. A failure moves from start-up to first use (fact `py315-lazy-error`).
4. **Never make lazy an import that does something,** such as registering a plug-in or patching a
   module. Until something uses the name, it doesn't run.
5. **Accept `Mapping`, not `dict`, in a parameter you only read.** A `frozendict` isn't a `dict`
   (fact `py315-frozendict`).
6. **Use `sentinel` where `None` is a real value,** and compare it with `is`. It's true in an `if`.
7. **Check that your type checker knows a feature before you rely on it** (*What each checker does*).

### New in 3.15

<!-- example: unchecked, lazy import is a syntax error on the Python that checks these examples; this block was run on 3.15 -->
```python
lazy import json
from collections.abc import Mapping

MISSING = sentinel("MISSING")
DEFAULTS = frozendict(retries=3, region="east")


def setting(values: Mapping[str, object], name: str, default: object = MISSING) -> object:
    if name in values:
        return values[name]
    if default is MISSING:
        raise KeyError(name)
    return default


print(json.dumps(DEFAULTS))  # json loads here, on first use
```

- **`lazy import`** works only at the top of a module: not in a function, a class or a `try`
  (fact `py315-lazy-scope`), and not with `*` or `__future__`. So `try: import x except ImportError`
  stays as it is.
- **For a file that also runs on older versions,** list the names in `__lazy_modules__` above
  ordinary imports. 3.15 defers them, and older versions import them at once:

```python
__lazy_modules__ = ["sqlite3"]

import sqlite3
```

- **To try it on a whole program,** run it with `-X lazy_imports=all`, or set
  `PYTHON_LAZY_IMPORTS`. It's a test of what breaks, not a setting to ship.
- **`frozendict`** keeps its order, ignores it when comparing, and can be a dictionary key when its
  values can. `json`, `pickle` and `copy` take it.
- **`sentinel`** stays the same object through `copy` and `pickle`, and works in a type hint, such as
  `int | MISSING` (fact `py315-sentinel`).
- **A closed `TypedDict`** refuses keys you didn't declare, and `extra_items=str` types the rest
  (fact `py315-typeddict`). `typing_extensions` has both for older versions.
- **`profiling`** holds the profilers: `profiling.sampling` for a running program, and `cProfile`
  still works. The old `profile` module goes in 3.17 (fact `py315-profile`).

### What each checker does

One file with every feature above, checked on 2026-12-26:

| Tool | Version | Result |
|---|---|---|
| ty | 1.5.0 | Accepts it all |
| Pyrefly | 1.5.3 | Accepts it all |
| Ruff | 0.17.8 | Accepts it all, with `target-version = "py315"` |
| mypy | 2.5.0 | Refuses `extra_items`, as its notes say; accepts the rest (fact `py315-mypy`) |
| pyright | 1.1.414 | Refuses `frozendict(retries=3)`, the keyword form; accepts the rest |

Ruff 0.17 has two rules for lazy imports, `TID254` to say which imports must or mustn't be lazy, and
`TID255`. Its default target rose from 3.10 to 3.11 (fact `py315-ruff-target`), which only matters
where `requires-python` is missing.

**ty reached 1.0 on 2026-12-01,** and Astral recommends it for production (fact `py315-ty`). A minor
release can still report new errors (fact `py315-ty-minor`), so pin it exactly in CI.

## Mistakes

- **`lazy import` in a library that supports 3.14.** Every user below 3.15 gets a `SyntaxError`.
- **`isinstance(value, dict)` on data a caller passes.** It turns a `frozendict` away. Test for
  `Mapping`.
- **`if default:` to ask whether a sentinel was given.** A sentinel is true. Use `is`.
- **Making every import lazy to start faster.** Most of the time is usually in two or three.
- **Dropping `encoding="utf-8"` because 3.15 defaults to it,** in code that also runs on 3.14
  (`python-coding`'s idioms).
- **An import line in a `.pth` file.** 3.15 has `.start` files for start-up code, and deprecates the
  old way.
- **Quoting a checker's own scores as neutral.** ty's 14 false positives against mypy's 190 are
  Astral's count of the typing suite, not of your code.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Syntax newer than `requires-python` | Ruff with `target-version` unset, and `lazy import`, `sentinel(` or `frozendict(` in the code | `DRIFT` | Raise `requires-python`, or write the older form |
| Only the newest version tested | CI's Python list against `requires-python` | `GAP` | Test the oldest and the newest |
| A lazy import with a side effect | `lazy import` of a module that registers or patches | `DRIFT` | An ordinary import |
| Checker not pinned | `ty`, `mypy`, `pyrefly` or `ruff` with no upper bound or lockfile in CI | `GAP` | The lockfile, or an exact pin |
| `profile` imported | `import profile` | `GAP` before 3.17 | `profiling`, or `cProfile` |

## Why

### Lazy imports

- **The reason:** a command-line tool often loads far more than one run uses. Deferring the slow
  ones speeds up `--help` without moving imports into functions.
- **What others do:** import inside the function. That still works on every version, and hides the
  dependency from a reader.
- **What it costs:** a missing package shows up mid-run. A test that imports and uses each one
  brings that forward.
- **When to choose differently:** a server that runs for weeks gains nothing.

### Waiting for the tools

- **The reason:** a checker that doesn't know a feature reports false errors, and people learn to
  ignore it.
- **What it costs:** a release or two of patience, or a second checker.
- **When to choose differently:** a new program with no users on older versions can start on 3.15
  with ty or Pyrefly.

Checked by running, on 2026-12-26: the lazy import rules, errors at first use, `__lazy_modules__` on
3.15 and 3.13, `frozendict` and `sentinel`, on a 3.15 beta, the newest build the tools here offered.
The documentation quoted below is 3.15.3's.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `py315-release` | Python 3.15 was released on 2026-10-09 | [What's New](https://docs.python.org/3/whatsnew/3.15.html) | "Python 3.15 was released on 9 October 2026." | 2026-12-26 | 2027-12-26 |
| `py315-lazy-scope` | `lazy` works only at module scope | [What's New](https://docs.python.org/3/whatsnew/3.15.html) | "Lazy imports are only permitted at module scope" and "raises a SyntaxError" | 2026-12-26 | 2027-12-26 |
| `py315-lazy-error` | A lazy import that fails does so at first use | [What's New](https://docs.python.org/3/whatsnew/3.15.html) | "at the point of first use rather than at import time" | 2026-12-26 | 2027-12-26 |
| `py315-frozendict` | `frozendict` isn't a `dict` | [What's New](https://docs.python.org/3/whatsnew/3.15.html) | "A frozendict is not a subclass of dict; it inherits directly from object." | 2026-12-26 | 2027-12-26 |
| `py315-sentinel` | `sentinel` is built in, and works in type hints | [What's New](https://docs.python.org/3/whatsnew/3.15.html) | "A new sentinel type is added to the builtins module" and "support use in type expressions" | 2026-12-26 | 2027-12-26 |
| `py315-typeddict` | `closed` and `extra_items` | [What's New](https://docs.python.org/3/whatsnew/3.15.html) | "A closed TypedDict does not allow extra keys beyond those specified in the class body" | 2026-12-26 | 2027-12-26 |
| `py315-profile` | `profile` goes in 3.17 | [What's New](https://docs.python.org/3/whatsnew/3.15.html) | "The profile module is deprecated and will be removed in Python 3.17." | 2026-12-26 | 2027-12-26 |
| `py315-mypy` | mypy takes `lazy`, `sentinel` and closed `TypedDict`, not `extra_items` | [Changelog](https://raw.githubusercontent.com/python/mypy/master/CHANGELOG.md) | "Mypy 2.4 supports running on Python 3.15" and "extra_items TypedDict argument, also introduced in PEP 728, is still unsupported" | 2026-12-26 | 2027-03-26 |
| `py315-ruff-target` | Ruff 0.17's default target is 3.11 | [Astral](https://astral.sh/blog/python-3.15) | "increases the default Python version from 3.10 to 3.11" | 2026-12-26 | 2027-06-26 |
| `py315-ty` | Astral recommends ty 1.0 for production | [Astral](https://astral.sh/blog/ty-1.0) | "We're ready to recommend it for production use, for all users." | 2026-12-26 | 2027-06-26 |
| `py315-ty-minor` | A minor ty release can report new errors | [ty README](https://raw.githubusercontent.com/astral-sh/ty/main/README.md) | "Minor releases can report new type errors." | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Python docs](https://docs.python.org/3/) | What 3.15 added | PSF-2.0: short quotes, attributed |
| [mypy](https://github.com/python/mypy), [ty](https://github.com/astral-sh/ty) | What each supports | MIT: short quotes, attributed |
| [Astral's blog](https://astral.sh/blog) | Ruff 0.17 and ty 1.0 | All rights reserved: short quotes, our own words |
