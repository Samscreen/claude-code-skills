# Code style

Read this for naming a variable, function or type, adopting a formatter, writing comments, TODOs
and docstrings, removing commented-out code, and matching the style around a change, in any
language; and for reviewing code on any of these.

The contract's first two rules, read before you write and make the smallest change, apply here;
this module says what to match and how. Each language module names its formatter and linter:
`python-coding` (Ruff), `javascript-coding`, `csharp-coding` (`dotnet format`),
`powershell-scripts` (PSScriptAnalyzer) and `bash-coding` (shfmt). What a type annotation says
is `types`. How long, nested or repetitive code may be, and finding unused code and old TODOs, is
`complexity-and-duplication`. File and folder names are the standard's *Project shapes and layout*
and the `repo-structure` module; redesign beyond a function is `architecture`'s
`architecture-and-design`. Prose and Markdown are house-style.

## Rules

1. **The nearest code's style wins: the function, the file, the project, then the ecosystem's
   guide.** Your taste comes last (fact `style-pep8`).
   Change a project's convention on purpose, everywhere at once, in a change of its own.
2. **A name says what a thing is or does, in its ecosystem's case.** Whole words, apart from
   abbreviations every reader knows (`id`, `url`) and the project's own terms. Length grows
   with scope: `i` in a three-line loop, `pending_invoices` across a module (fact
   `style-google-names`). One word per concept across the code base.
3. **The formatter formats; nobody formats by hand.** Run the project's formatter on the files
   you change, and its check in CI. A reformat of code you didn't otherwise change goes in its
   own commit, listed in `.git-blame-ignore-revs` (fact `style-blame-ignore`).
4. **A function does one thing at one level of detail.** Return early rather than nest.
5. **A comment says why; the code says what.** Write the reason, the constraint, the rejected
   option, where a number came from, and the bug a workaround works around, with its link.
   Change the comment in the same change as the code (fact `style-pep8`).
6. **Every public name gets a doc comment in its ecosystem's format:** what it does, takes,
   returns and raises, and any side effect. Types go in the signature where the language has
   them.
7. **Delete commented-out code.** Version control keeps it (fact `style-ruff-era`).
8. **A style rule that matters is checked by a tool.** One left to review or a prompt drifts.

### Names

- **A Boolean reads as a statement that's true or false, said positively:** `ready`, `is_empty`,
  `can_seek`, never `not_ready`. The prefix is the ecosystem's
  call: Android asks for `is`, .NET allows it "only where it adds value", and Swift asks only that
  the use read as an assertion (facts `style-android`, `style-dotnet-bool`, `style-swift-bool`).
- **A unit belongs in the type, and in the name only where the type can't hold it.** With
  `time.Duration`, `timedelta` or `TimeSpan` the name is `timeout`; with a plain number it's
  `timeout_ms` or `size_bytes`. Android's rule is that split (fact `style-android`).
- **Go's `time.Duration` still takes a bare number, as nanoseconds:** passing `5` means 5 ns, and
  `go vet` says nothing. Write `5 * time.Second` (fact `style-go-duration`).
- A function is a verb phrase, a value a noun phrase.
- `data`, `info`, `manager`, `helper` or `utils` alone say nothing. No type in a name
  (`strName`, `user_list`) where the type system holds it.
- Acronyms follow the ecosystem, and ecosystems disagree: `ServeHTTP` in Go, `Uuid` in Rust,
  `IOStream` but `HtmlParser` in .NET (fact `style-acronyms`).
- A public name is an interface: renaming it breaks callers, so it gets its own change, with a
  deprecation where the ecosystem has one.

### Comments and TODOs

- No comment narrates the next line (`# loop over users`) or speaks to the reviewer (`# fixed`,
  `# new helper`).
- A TODO names its issue: `TODO(#123): drop once the API returns UTC` (fact `style-google-todo`).
  One with no issue is a wish nobody tracks: file the issue, or delete the TODO.

### Doc comments by ecosystem

| Language | Format | A public item's doc holds | Checked by |
|---|---|---|---|
| Python | PEP 257 docstrings, Google or NumPy sections | Summary line, Args, Returns, Raises | Ruff `D100` to `D107`: off by default (fact `style-ruff-d`) |
| TypeScript, JavaScript | JSDoc; TSDoc, still 0.x (fact `style-tsdoc`) | `@param`, `@returns`, `@throws` | eslint-plugin-jsdoc's `require-jsdoc`: in its recommended set |
| C# | XML comments, `///` | `<summary>`, `<param>`, `<returns>`, `<exception>` | `CS1591`, once docs are generated |
| PowerShell | Comment-based help | `.SYNOPSIS`, `.DESCRIPTION`, `.PARAMETER`, `.EXAMPLE` | PSScriptAnalyzer's `PSProvideCommentHelp`: on, as information |
| Go | A comment starting with the name, on every exported name | What it does | staticcheck `ST1020` to `ST1022`: off, and they check only the wording |
| Rust | rustdoc, `///` in Markdown | `# Errors`, `# Panics`, `# Safety` | `missing_docs`: off by default |
| Bash | A header comment per function (Google's shell guide) | Globals, Arguments, Outputs, Returns | None |
| C | The project's: Doxygen, or kernel-doc in Linux | Ownership, errors, thread safety | Doxygen |

Turn Ruff's on with `extend-select = ["D"]` and a `pydocstyle` convention, or rules that contradict
each other come on together.

## Mistakes

- **Reformatting a file to fix one line.** The fix hides among hundreds of changed lines, and
  `git blame` loses each line's history. Format what you touched; sweep in its own commit.
- **A new helper, or a built-in, where the project already has a function.** It is the most
  common way model-written code departs from the code around it (fact
  `style-llm-api-preference`). Search the project for the task's verbs first.
- **A comment that restates the code, or a docstring that repeats the signature.** Both go
  stale, and teach readers to skip comments, the useful ones too.
- **Renaming in the same change as a fix.** Review can't see either clearly.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No formatter check in CI | A `--check`, `--verify-no-changes` or `-d` step per language | `GAP` | Add the language module's check |
| The tree fails its own formatter | The check, run locally | `DRIFT` | Reformat in one commit, listed in `.git-blame-ignore-revs` |
| A reformat mixed with a behavior change | `git show --stat` on the change's commits | `DRIFT` | Split it in two |
| Commented-out code | Ruff `ERA001`, or comment lines that parse as code | `DRIFT` | Delete it |
| TODOs without an issue | `git grep -n -E 'TODO\|FIXME'`, or Ruff `TD003` | `GAP` | Link an issue, or delete it |
| Public names without docs | The table's checker | `GAP` in a library or shared module | Write them; turn the checker on |
| Names off the project's convention | The linter's naming rules, then a read | `DRIFT` | Rename in its own commit |

## Why

### Consistency with the code around it

- **The reason:** a change in another idiom costs every later reader a second look. PEP 8 ranks
  consistency in one function above PEP 8 itself (fact `style-pep8`). Models drift from a
  project most by re-implementing what it has (fact `style-llm-api-preference`).
- **What it costs:** an old convention you'd not choose lives on, until the project changes it
  everywhere, in one sweep.

### Names

- **The reason:** whole-word names helped 72 professional developers find defects about a fifth
  faster than letters or abbreviations (fact `style-names-study`).
- **What others do:** other studies found no difference, so the effect is modest. The Linux
  kernel wants short local names and descriptive global ones (fact `style-kernel`), close to
  Google's length by scope (fact `style-google-names`).
- **Booleans and units:** `if not not_ready` reads twice, and a unit in the type is checked by the
  compiler, where one in a name is only read. No controlled study of either was found.
- **Choose differently** for a loop variable, or a name from the formula the code implements.

### The formatter, and reformatting apart

- **The reason:** a formatter ends layout debate, which Go built into its tools (fact
  `style-gofmt`). A reformat mixed into a fix can't be reviewed, as the standard's *Review, with
  one maintainer* says. `.git-blame-ignore-revs` keeps `git blame` on the change that wrote each
  line (fact `style-blame-ignore`).
- **What it costs:** the formatter's choices over yours, and one large commit on adoption.
  **Choose differently** for a file kept the same as another repository's. A project with no
  formatter keeps its layout until the owner adopts one.

### Comments, doc comments and commented-out code

- **The reason:** the code shows what it does; only a comment keeps why, which the next person
  needs before changing it. A stale comment misleads (fact `style-pep8`): in a 2024 preprint,
  changes that left a comment out of step were 1.5 times as likely to bring in a bug, by a model's
  reading of both (fact `style-comment-drift`). The kernel says comment what, not how (fact
  `style-kernel`): both rule out narrating the code. Nobody knows if commented-out code still works
  (fact `style-ruff-era`).
- **Tools over review:** reviewers enforce a rule unevenly, and a model forgets it.
- **Choose differently** for a private helper whose name and signature say everything.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `style-pep8` | PEP 8 ranks local consistency first, and a stale comment below none | [PEP 8](https://peps.python.org/pep-0008/) | "Consistency within one module or function is the most important." and "Comments that contradict the code are worse than no comments." | 2026-11-11 | 2027-05-11 |
| `style-google-names` | Google: name length grows with scope | [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) | "descriptiveness should be proportional to the name's scope of visibility." | 2026-11-11 | 2027-05-11 |
| `style-google-todo` | Google: a TODO links its context | [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) | "a parenthesized link to a resource that contains the context, ideally a bug reference" | 2026-11-11 | 2027-05-11 |
| `style-kernel` | Linux: short locals, comments say what | [Kernel coding style](https://www.kernel.org/doc/html/latest/process/coding-style.html) | "LOCAL variable names should be short" and "tell WHAT your code does, not HOW" | 2026-11-11 | 2027-05-11 |
| `style-gofmt` | Go leaves layout to `gofmt` | [Effective Go](https://go.dev/doc/effective_go) | "let the machine take care of most formatting issues" | 2026-11-11 | 2027-05-11 |
| `style-acronyms` | Go, Rust and .NET case acronyms differently | [Go](https://go.dev/wiki/CodeReviewComments), [Rust](https://rust-lang.github.io/api-guidelines/naming.html), [.NET](https://learn.microsoft.com/en-us/dotnet/standard/design-guidelines/capitalization-conventions) | "ServeHTTP not ServeHttp" and "use Uuid rather than UUID" and "A special case is made for two-letter acronyms" | 2026-11-11 | 2027-05-11 |
| `style-ruff-era` | Ruff: commented-out code is dead code | [Ruff ERA001](https://docs.astral.sh/ruff/rules/commented-out-code/) | "Commented-out code is dead code, and is often included inadvertently." | 2026-11-11 | 2027-02-11 |
| `style-blame-ignore` | Git and GitHub skip listed commits in blame | [git blame](https://git-scm.com/docs/git-blame), [GitHub](https://docs.github.com/en/repositories/working-with-files/using-files/viewing-and-understanding-files) | "Ignore changes made by the revision when assigning blame" and "are hidden from the blame view" | 2026-11-11 | 2027-02-11 |
| `style-llm-api-preference` | Models most often skip the project's own functions | [Wang et al., FSE 2025](https://arxiv.org/html/2407.00456) | "API Preference Inconsistency stands out with a significantly higher frequency" and "re-implementing the functionality without calling existing functions" | 2026-11-11 | 2027-05-11 |
| `style-dotnet-bool` | .NET: positive names, prefix optional | [Learn](https://learn.microsoft.com/en-us/dotnet/standard/design-guidelines/names-of-type-members) | "DO name Boolean properties with an affirmative phrase" and "but only where it adds value" | 2026-12-26 | 2027-12-26 |
| `style-swift-bool` | Swift: Booleans read as assertions | [Swift](https://raw.githubusercontent.com/swiftlang/swift-org-website/main/documentation/api-design-guidelines/index.md) | "Uses of Boolean methods and properties should read as assertions" | 2026-12-26 | 2027-12-26 |
| `style-android` | Android: `is` for Booleans; units on plain numbers only | [Android](https://android.googlesource.com/platform/developers/docs/+/refs/heads/main/api-guidelines/methods.md) | "Use is prefix for boolean accessor methods" and "to reserve the undecorated name for use with java.time.Duration" | 2026-12-26 | 2027-12-26 |
| `style-go-duration` | Go: multiply a number by its unit | [time](https://pkg.go.dev/time) | "To convert an integer number of units to a Duration, multiply" | 2026-12-26 | 2027-12-26 |
| `style-ruff-d` | Ruff 0.16.0 (2026-07-23) raised its defaults from 59 rules to 413; 0.17.8 has 407, counted here, `D419` (an empty docstring) the only `D` | [Astral](https://astral.sh/blog/ruff-v0.16.0), [default rules](https://docs.astral.sh/ruff/default-rules/) | "Ruff now enables 413 rules by default, up from 59" and "D419" | 2026-12-26 | 2027-03-26 |
| `style-tsdoc` | TSDoc 0.17.1, 2026-09-29 | [npm](https://registry.npmjs.org/@microsoft/tsdoc/latest) | "\"version\":\"0.17.1\"" | 2026-12-26 | 2027-06-26 |
| `style-comment-drift` | Radmanesh and others, 2024, preprint | [arXiv](https://arxiv.org/abs/2409.10781) | "around 1.5 times more likely to lead to a bug-introducing commit" | 2026-12-26 | 2027-12-26 |
| `style-names-study` | Words beat abbreviations by about 19%; other studies found no difference | [Never Work in Theory](https://neverworkintheory.org/2021/08/09/abbreviated-vs-full-names.html) | "words lead to, on average, 19% faster comprehension speed" and "found no difference in development effort or efficiency" | 2026-11-11 | 2027-05-11 |

## Sources

Rules in our own words; quotes short and attributed.

| Source | Used for | License |
|---|---|---|
| [PEP 8](https://peps.python.org/pep-0008/), [PEP 257](https://peps.python.org/pep-0257/) | Consistency, comments, docstrings | Public domain |
| [Google style guides](https://google.github.io/styleguide/) | Names, TODOs, shell headers | CC BY 3.0 (fact `sh-google-license`) |
| [Kernel coding style](https://www.kernel.org/doc/html/latest/process/coding-style.html) | Names, comments | GPL-2.0: short quotes |
| [Go docs](https://go.dev/doc/) | `gofmt`, doc comments, initialisms | CC BY 4.0 text, BSD code |
| [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/) | Acronyms, doc sections | MIT or Apache-2.0 |
| [Swift](https://www.swift.org/documentation/api-design-guidelines/), [Android](https://android.googlesource.com/platform/developers/docs/) | Booleans, units | Apache-2.0: short quotes |
| [Microsoft Learn](https://learn.microsoft.com/dotnet/) | .NET acronyms, Booleans | CC BY 4.0 text, MIT code |
| [Ruff](https://docs.astral.sh/ruff/rules/) | `ERA001`, `D`, `TD003` | MIT |
| [git](https://git-scm.com/docs/git-blame), [GitHub Docs](https://docs.github.com/) | Ignoring commits in blame | GPL-2.0; CC BY 4.0 |
| [Wang et al.](https://arxiv.org/abs/2407.00456) | Model-written code against a project's style | arXiv license: short quotes |
| [Never Work in Theory](https://neverworkintheory.org/2021/08/09/abbreviated-vs-full-names.html) | Naming studies, with Hofmeister et al.'s abstract | None stated: short quotes |
