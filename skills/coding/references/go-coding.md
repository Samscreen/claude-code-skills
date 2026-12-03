# Go coding

Read this for writing, reviewing or fixing Go: supported releases and the `go` line, layout,
`gofmt`, `go vet` and `go fix`, linters, generics, `encoding/json` on v2, tests and fuzzing, and
the old idioms assistants write.

Wrapping and checking errors is `error-handling`'s; goroutines, `context`, the race detector and
leaks `performance-and-concurrency`'s; `go.sum`, read-only installs and scanning results the
`security` skill's `supply-chain-security`; test design the testing skill's; the version to pin
and CI the project-bootstrap-and-audit standard's *Language toolchains*.

## Rules

1. **Build on a supported release, and put the oldest Go you support on the `go` line.** A
   release is supported until two newer ones ship (fact `go-support`). The `go` line is a
   minimum the toolchain enforces, and it turns on newer semantics (fact `go-directive`).
2. **Run `gofmt`, `go vet` and `go fix` on every change,** and fail CI when `gofmt` would
   change a file.
3. **Lint with staticcheck or golangci-lint at a pinned version, and run govulncheck.**
4. **Keep the layout flat until it needs more:** commands under `cmd/`, packages under
   `internal/`, and no `pkg/` (fact `go-layout`).
5. **Write the idioms of the `go` line, not of old examples:** `go fix -diff` shows where
   generated code lags (fact `go-llm-idioms`).
6. **Wrap the error value with `%w`, never a pointer to it,** and check with `errors.Is` and
   `errors.AsType`, by `error-handling`.
7. **Add a type parameter only when the same code repeats for different types** (fact
   `go-generics-when`).

### Releases and the `go` line

- **Supported today:** go1.27.4 and go1.26.11 (fact `go-current`). Go 1.28 is expected in
  February 2027, and 1.26 leaves support then (fact `go-128`).
- **A library's `go` line is a floor for its importers:** raise it when you need a release.
  From 1.27, `go test` runs vet's `stdversion` check, which reports standard library symbols
  newer than the line (fact `go-stdversion`).
- **Raising the line to 1.22 or later changes loops:** each iteration gets new variables (fact
  `go-loopvar`). Run the tests after.
- **gofmt from 1.27 may move whitespace** in formatted files (fact `go-gofmt-127`): bump the
  toolchain in a commit of its own.

### Format, vet, fix and lint

```sh
test -z "$(gofmt -l .)"   # gofmt -l lists files and exits 0, so test its output
go vet ./...
go fix -diff ./...        # Go 1.26+: the modernizers' edits; drop -diff to apply them
go tool staticcheck ./...
go tool govulncheck ./...
go test -race ./...
```

- **`go fix` was rebuilt in 1.26 around modernizers.** It reads each file's Go version, so it
  adds nothing newer than the `go` line (fact `go-fix`). Run it from a clean tree.
- **Track tools with `tool` lines in `go.mod`,** not a `tools.go` of blank imports (fact
  `go-tool-directive`):
  `go get -tool honnef.co/go/tools/cmd/staticcheck@2026.2.2`, then `go tool staticcheck`.
- **golangci-lint runs many linters, staticcheck among them.** Its own docs advise installing
  its release binary rather than through `go install` or `go tool`, and a v2 config file opens
  with `version: "2"`. Versions: fact `go-lint-versions`.
- **govulncheck reports only vulnerabilities the code can reach** (fact `go-govulncheck`).

### Errors

From 1.27, vet reports `%w` given a `*E` whose `E` implements `error`, which makes `errors.Is`
and type checks miss (fact `go-vet-ptrwrap`). No shorter error syntax is coming (fact
`go-err-syntax`): don't write a helper that panics to save lines. `errors.AsType` needs 1.26
(fact `eh-go-astype`). Compiled with go1.27.4:

```go
package config

import (
	"errors"
	"fmt"
	"io/fs"
	"os"
)

// Load returns the file's contents, or found == false when it doesn't exist.
func Load(path string) (data []byte, found bool, err error) {
	data, err = os.ReadFile(path)
	if errors.Is(err, fs.ErrNotExist) {
		return nil, false, nil
	}
	if err != nil {
		return nil, false, fmt.Errorf("load config: %w", err)
	}
	return data, true, nil
}

// FailedPath names the file an error is about, if it carries one. Needs go 1.26.
func FailedPath(err error) (string, bool) {
	if pathErr, ok := errors.AsType[*fs.PathError](err); ok {
		return pathErr.Path, true
	}
	return "", false
}
```

### Generics and JSON

- **Methods may declare type parameters from 1.27;** interface methods may not, and can't be
  implemented by generic methods (fact `go-generic-methods`). Below a `go 1.27` line, write a
  generic function.
- **`encoding/json` runs on the v2 implementation from 1.27,** with the same behavior but
  possibly different error text, so a test that compares error strings can break.
  `GOEXPERIMENT=nojsonv2` restores the old code for now. `encoding/json/v2` itself rejects
  invalid UTF-8 and duplicate names by default (fact `go-json`).

### Tests, benchmarks and fuzzing

- **`for b.Loop()`** in a benchmark, not a loop over `b.N` (fact `go-bloop`).
- **`testing/synctest`** for code that waits on time or goroutines, and `WaitGroup.Go` to start
  and count goroutines, both from 1.25 (fact `go-125`).
- **Native fuzz tests,** `FuzzXxx(f *testing.F)`, for parsers of outside input (fact `go-fuzz`).
- **`t.TempDir()`** for files (fact `ts-tempdir`), and `-race` in CI (fact `pc-go-race`).

```go
package config

import (
	"os"
	"path/filepath"
	"testing"
)

func TestLoadMissing(t *testing.T) {
	_, found, err := Load(filepath.Join(t.TempDir(), "absent.toml"))
	if err != nil || found {
		t.Fatalf("found %v, err %v; want neither", found, err)
	}
}

func BenchmarkLoad(b *testing.B) {
	path := filepath.Join(b.TempDir(), "app.toml")
	if err := os.WriteFile(path, []byte("name = \"x\"\n"), 0o600); err != nil {
		b.Fatal(err)
	}
	for b.Loop() {
		if _, _, err := Load(path); err != nil {
			b.Fatal(err)
		}
	}
}
```

## Mistakes

The Go team found assistants write Go like their training data, and at times deny a newer
feature exists (fact `go-llm-idioms`). The usual cases:

- **`x := x` inside a loop** in a module on `go 1.22` or later, where each iteration already
  has its own variable (fact `go-loopvar`).
- **`rand.Seed(time.Now().UnixNano())`,** which does nothing since 1.24 (fact `go-rand-seed`).
- **`io/ioutil`:** its functions moved to `io` and `os` (fact `go-ioutil`).
- **`for i := 0; i < b.N; i++`** and a `tools.go` of blank imports (facts `go-bloop`,
  `go-tool-directive`).
- **`pkg/` called "the standard Go layout":** the official guide has no `pkg/` (fact
  `go-layout`).
- **"Go has no generic methods",** on a 1.27 module; or `errors.AsType` and generic methods in
  a module whose `go` line predates them, which `stdversion` reports.
- **A `context.Context` kept in a struct field** (fact `pc-go-context`).
- **A golangci-lint v1 config** under v2, with no `version: "2"`.
- **A module version from memory:** check it with `go list -m`.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Supported toolchain | CI's Go, and `go.mod`'s `toolchain`, against fact `go-current` | `GAP` if unsupported | A supported release |
| The `go` line | Missing (read as 1.16), or below 1.22 in code still being written | `DRIFT` | Raise it, run the tests (fact `go-loopvar`) |
| Formatting gated | CI runs `gofmt -l` without testing its output | `DRIFT` | `test -z "$(gofmt -l .)"` |
| Vet and fix | No `go vet` in CI; `go fix -diff` shows edits | `GAP` | Add vet; apply fixes in their own commit |
| Linter pinned | `@latest`, or an unpinned action, for staticcheck or golangci-lint | `DRIFT` | A version, or a `tool` line |
| Vulnerability scan | No `govulncheck` in CI | `GAP` | Add it (fact `go-govulncheck`) |
| Old idioms | `ioutil.`, `rand.Seed`, `x := x`, `b.N` loops, `tools.go` | `DRIFT` | `go fix`, then by hand |
| Pointer wrapped | vet's printf report on `%w` with `*E` | `GAP` | Wrap the value (fact `go-vet-ptrwrap`) |
| JSON error text | Tests comparing `encoding/json` error strings | `DRIFT` | Compare with `errors.As`, or by kind (fact `go-json`) |

## Why

**1. A supported release and an honest `go` line.** Only the two newest releases get security
fixes (fact `go-support`), and go1.27.4 and go1.26.11 carried some (fact `go-current`). The line
is enforced, refusing newer modules since 1.21 (fact `go-directive`), and it gates semantics,
so it says which Go the code was written for. Cost: a toolchain bump every six months. Otherwise: a
library imported by older modules keeps a lower line and tests on it.

**2. gofmt, vet and fix.** One format ends debates, vet catches real bugs, and fix keeps code
current. Cost: a diff to review per bump.

**3. A pinned linter, and govulncheck.** staticcheck finds bugs vet doesn't; golangci-lint
bundles it with others, at the cost of a config to keep. Unpinned, a new release adds
checks and fails a build nobody changed. govulncheck's reachability keeps reports to code that
runs (fact `go-govulncheck`). Otherwise: vet alone suits a small module.

**4. A flat layout.** The official guide recommends `internal/` for packages and `cmd/` for
commands in a repository with both (fact `go-layout`); `pkg/` adds a path segment and no
protection. Otherwise: an existing `pkg/` can stay, since moving it breaks importers.

**5. Current idioms.** Old forms still compile, so nothing fails, yet some, like `rand.Seed`,
do nothing (fact `go-rand-seed`). `go fix` is the Go team's answer to
assistants' old idioms (fact `go-llm-idioms`).

**6 and 7.** A wrapped pointer defeats callers' checks (fact `go-vet-ptrwrap`). A type parameter
written early is complexity no caller needed (fact `go-generics-when`); an interface is often
plainer.

## Facts

Each named here by its ID; `performance-and-concurrency` holds `pc-go-race` and
`pc-go-context`, `error-handling` `eh-go-astype`, and the testing skill's `ts-tempdir`.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `go-support` | A release is supported until two newer ones ship | [release history](https://go.dev/doc/devel/release) | "Each major Go release is supported until there are two newer major releases." | 2026-12-03 | 2027-12-03 |
| `go-current` | go1.27.4 and go1.26.11, both 2026-11-10 | [release history](https://go.dev/doc/devel/release) | "go1.27.4 (released 2026-11-10) includes security fixes" and "go1.26.11 (released 2026-11-10) includes security fixes" | 2026-12-03 | 2027-03-03 |
| `go-128` | Go 1.28 expected February 2027, ending 1.26's support | [Go 1.28 draft](https://go.dev/doc/go1.28) | "Go 1.28 is expected to be released in February 2027." | 2026-12-03 | 2027-03-03 |
| `go-directive` | The `go` line is an enforced minimum | [Modules reference](https://go.dev/ref/mod) | "The go directive sets the minimum version of Go required to use this module." and "If the go directive is missing, go 1.16 is assumed." | 2026-12-03 | 2027-12-03 |
| `go-loopvar` | 1.22: a variable per iteration, for `go 1.22` modules | [Go 1.22](https://go.dev/doc/go1.22), [wiki](https://go.dev/wiki/LoopvarExperiment) | "each iteration of the loop creates new variables" and "Go 1.22 or later" | 2026-12-03 | 2027-12-03 |
| `go-stdversion` | 1.27: `go test` runs vet's `stdversion` | [Go 1.27](https://go.dev/doc/go1.27) | "go test now invokes the stdversion vet check by default." | 2026-12-03 | 2027-06-03 |
| `go-gofmt-127` | gofmt 1.27 can change formatted files | [Go 1.27](https://go.dev/doc/go1.27) | "may produce minor whitespace changes." | 2026-12-03 | 2027-06-03 |
| `go-fix` | 1.26 rebuilt `go fix`; it avoids features too new for a file | [Go 1.26](https://go.dev/doc/go1.26), [go fix](https://go.dev/blog/gofix) | "now the home of Go’s modernizers" and "don’t insert uses of features that are “too new”" | 2026-12-03 | 2027-06-03 |
| `go-llm-idioms` | The Go team: assistants write old Go | [go fix](https://go.dev/blog/gofix) | "similar to the mass of Go code used during training" and "the model would deny that it existed" | 2026-12-03 | 2027-12-03 |
| `go-tool-directive` | 1.24: `tool` lines replace `tools.go` | [Go 1.24](https://go.dev/doc/go1.24) | "track executable dependencies using tool directives in go.mod" | 2026-12-03 | 2027-12-03 |
| `go-lint-versions` | staticcheck 2026.2.2 (v0.8.2), golangci-lint v2.15.0, govulncheck v1.10.0 | [staticcheck](https://proxy.golang.org/honnef.co/go/tools/@latest), [golangci-lint](https://proxy.golang.org/github.com/golangci/golangci-lint/v2/@latest), [vuln](https://proxy.golang.org/golang.org/x/vuln/@latest) | "refs/tags/2026.2.2" and "\"Version\":\"v2.15.0\"" and "\"Version\":\"v1.10.0\"" | 2026-12-03 | 2027-03-03 |
| `go-govulncheck` | govulncheck narrows reports to reachable code | [govulncheck](https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck) | "narrow down reports to only those that could affect the application" | 2026-12-03 | 2027-06-03 |
| `go-layout` | The layout guide: `internal/`, `cmd/`, no `pkg/` | [Module layout](https://go.dev/doc/modules/layout) | "It’s recommended to keep packages in internal as much as possible." and "placing all commands in a repository into a cmd directory" | 2026-12-03 | 2027-06-03 |
| `go-vet-ptrwrap` | 1.27 vet reports `%w` of a `*E` | [Go 1.27](https://go.dev/doc/go1.27) | "Wrapping a pointer in this way is usually a latent bug" | 2026-12-03 | 2027-06-03 |
| `go-err-syntax` | No new error-handling syntax | [blog](https://go.dev/blog/error-syntax) | "the Go team will stop pursuing syntactic language changes for error handling." | 2026-12-03 | 2027-12-03 |
| `go-generic-methods` | 1.27: generic methods, not on interfaces | [Go 1.27](https://go.dev/doc/go1.27) | "a method declaration may declare its own type parameters" and "methods of interfaces may not declare type parameters" | 2026-12-03 | 2027-06-03 |
| `go-generics-when` | Wait for repeated code before generics | [blog](https://go.dev/blog/when-generics) | "avoid type parameters until you notice that you are about to write the exact same code multiple times." | 2026-12-03 | 2027-12-03 |
| `go-json` | 1.27: v1 on v2, same behavior, other error text; v2 stricter | [Go 1.27](https://go.dev/doc/go1.27) | "the exact text of error messages may differ." and "rejects duplicate names within a JSON object" | 2026-12-03 | 2027-06-03 |
| `go-bloop` | 1.24: `b.Loop` | [Go 1.24](https://go.dev/doc/go1.24) | "the faster and less error-prone testing.B.Loop method" | 2026-12-03 | 2027-12-03 |
| `go-125` | 1.25: `synctest` and `WaitGroup.Go` | [Go 1.25](https://go.dev/doc/go1.25) | "The experiment has now graduated to general availability." and "The new WaitGroup.Go method" | 2026-12-03 | 2027-12-03 |
| `go-fuzz` | Fuzzing in the toolchain since 1.18 | [Go fuzzing](https://go.dev/doc/security/fuzz/) | "Go supports fuzzing in its standard toolchain beginning in Go 1.18." | 2026-12-03 | 2027-12-03 |
| `go-rand-seed` | 1.24: `rand.Seed` does nothing | [Go 1.24](https://go.dev/doc/go1.24) | "Calls to the deprecated top-level Seed function no longer have any effect." | 2026-12-03 | 2027-12-03 |
| `go-ioutil` | `io/ioutil` superseded by `io` and `os` | [Go 1.16](https://go.dev/doc/go1.16) | "we encourage new code to use the new definitions in the io and os packages" | 2026-12-03 | 2027-12-03 |

## Sources

The rules and examples are this module's own words and code.

| Source | Used for | License |
|---|---|---|
| [go.dev](https://go.dev/) release notes, reference, guides and blog | Releases, the language, tools, the Go team's view of assistants | CC BY 4.0, code BSD-3-Clause: quoted with attribution |
| [pkg.go.dev](https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck) and [proxy.golang.org](https://proxy.golang.org/) | govulncheck; tool versions | BSD-3-Clause; registry metadata, quoted |
| [staticcheck](https://staticcheck.dev/) | Installing at a version | MIT: in our words |
| [golangci-lint](https://golangci-lint.run/) docs | Install advice, the v2 config | GPL-3.0: paraphrased, nothing quoted or adapted |
