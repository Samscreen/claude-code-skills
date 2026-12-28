# Python packaging

Read this for building a Python library or tool and publishing it: choosing a build backend, the
license fields and their 2027 deadline, dependency groups, checking what's in the wheel, and
publishing to PyPI from CI with no stored token.

Starting a project, uv and the src layout are `python-coding`'s. Which licenses fit together is
`security`'s `software-licenses`, and what to trust in a dependency `supply-chain-security`. Version
numbers and tags are `git-workflows`' `releases-and-versions`.

## Rules

1. **State the build backend,** with a floor and, for `uv_build`, a ceiling. A project with no
   `[build-system]` gets whatever the tool assumes.
2. **Pure Python: `uv_build` or hatchling. Compiled code or build steps: setuptools, or the backend
   made for that language.** `uv_build` can't build an extension (fact `pkg-uv-pure`).
3. **Write the license as a name,** `license = "MIT"`, with `license-files`, and delete every
   `License ::` classifier. setuptools warns that the table form must be gone by 2027-02-18 (fact
   `pkg-license-deadline`).
4. **Put the project's own tools in a dependency group, not an extra.** Groups never reach the
   people who install it (fact `pkg-groups`).
5. **Build once, look inside, and publish that file.** Never build again in the publishing step.
6. **Publish from CI with trusted publishing.** No PyPI token is stored anywhere (fact
   `pkg-trusted`).
7. **Give only the publishing job the `id-token` permission,** and put it behind a GitHub
   environment that needs a person's approval.

### The file

This built with `uv_build` 0.14.0, setuptools and hatchling on 2026-12-26, each writing
`License-Expression: MIT` and nothing about the group:

```toml
[build-system]
requires = ["uv_build>=0.14.0,<0.15"]
build-backend = "uv_build"

[project]
name = "example-lib"
version = "0.1.0"
description = "One line that says what it does"
readme = "README.md"
requires-python = ">=3.12"
license = "MIT"
license-files = ["LICENSE"]

[dependency-groups]
dev = ["mypy", "pytest", "ruff"]
```

For the other two, change the first table:

| Backend | `requires` | `build-backend` |
|---|---|---|
| hatchling | `["hatchling>=1.27"]` | `"hatchling.build"` |
| setuptools | `["setuptools>=77.0.3"]` | `"setuptools.build_meta"` |

Those floors are the first versions that take the new license fields (fact `pkg-license-floors`).

### Moving an old license field

- `license = {text = "MIT"}` becomes `license = "MIT"`.
- `license = {file = "LICENSE"}` becomes the license's SPDX name, plus
  `license-files = ["LICENSE"]`.
- `tool.setuptools.license-files` becomes `project.license-files`, on the same deadline.
- Remove the `License ::` classifiers in the same change. With both, setuptools stops the build.

### Publishing

1. On PyPI, add a trusted publisher to the project: the owner, repository, workflow file name and
   environment. For a new project, add a *pending* one, and publish soon: it doesn't reserve the
   name (fact `pkg-pending`).
2. Build in one job, with no special permission, and upload the files as an artifact.
3. Publish in a second job that downloads them:

```yaml
name: publish
on:
  push:
    tags: ["v*"]
permissions: {}
jobs:
  build:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      # checkout and set up uv, each pinned to a commit
      - run: uv build --no-sources
      # upload dist/ as an artifact
  publish:
    needs: build
    runs-on: ubuntu-latest
    environment: pypi
    permissions:
      id-token: write
    steps:
      # download dist/, and set up uv
      - run: uv publish
```

`--no-sources` proves the package builds for someone without your local paths. Before the first
release, run `uv build` and list the wheel with `python -m zipfile -l dist/<file>.whl`: tests, data
files and secrets that shouldn't ship are plain to see.

PyPA's own publishing action uploads attestations by itself (fact `pkg-attest`). They say which
workflow built the file, not that it's safe.

## Mistakes

- **`requires = ["setuptools"]` with `license = "MIT"`.** An old setuptools already on the machine
  refuses it. State the floor.
- **Development tools in `[project.optional-dependencies]`.** They're published as an extra anyone
  can install.
- **`pip install .[dev]` for a group.** Groups aren't extras: `pip install --group dev`, or
  `uv sync`.
- **`import pkg_resources`.** setuptools 82 removed it (fact `pkg-resources-gone`). Use
  `importlib.resources` and `importlib.metadata`.
- **The `id-token` permission at the top of the workflow.** Every job, and every action in it, can
  then publish.
- **A PyPI token kept "in case" after trusted publishing works.** Delete it, on PyPI and in the
  repository's secrets.
- **Leaving a former maintainer's publisher in place.** It belongs to the project, so removing the
  person doesn't remove it.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| License table or classifiers | `license = {`, `License ::`, `tool.setuptools.license-files` | `GAP`, `DRIFT` from 2027-02-18 | The new fields |
| No build backend | `pyproject.toml` with no `[build-system]` in a project that's published | `GAP` | State it |
| `uv_build` with no ceiling | `requires = ["uv_build"]` | `GAP` | `>=0.14.0,<0.15` |
| A stored PyPI token | `PYPI_TOKEN`, `UV_PUBLISH_TOKEN` in workflows | `GAP` | Trusted publishing, then delete the token |
| Too many jobs can publish | The `id-token` permission outside the publishing job, or no environment | `GAP` | Move it; require approval |
| Built twice | `uv build` in the job that publishes | `DRIFT` | The artifact from the build job |
| `pkg_resources` | Any import | `DRIFT` | `importlib` |

## Why

### Which backend

- **The reason:** all three make the same wheel from simple code, as the test above showed.
  `uv_build` is what `uv init` writes and is quick.
- **What others do:** Linux distributions build everything from source. A Gentoo developer asked
  library authors not to use `uv_build`, because it's written in Rust, is large for the job and
  releases often (fact `pkg-uv-plea`).
- **What it costs:** hatchling has plug-ins and more options to learn. setuptools carries decades of
  old behavior.
- **When to choose differently:** a library others package should take hatchling. An application of
  your own can take `uv_build`. A working setuptools project has no reason to move.

### Trusted publishing

- **The reason:** a stored token works from anywhere until someone revokes it. This one is made for
  one run and lasts minutes.
- **What it costs:** whoever can change that workflow can publish. That's why it needs an
  environment with an approver.
- **When to choose differently:** a private index that doesn't support it still needs a token,
  scoped to one project.

### The license deadline

- **The reason:** a free-text license can't be checked by a program, and an SPDX name can.
- **What it costs:** one small change, and a floor on the backend.
- **When to choose differently:** never, but the date is setuptools' warning, not a promise. Its
  guide says only "a future version".

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pkg-uv-pure` | `uv_build` is for pure Python, and wants an upper bound | [uv](https://docs.astral.sh/uv/concepts/build-backend/) | "currently only supports pure Python code" and "Including an upper bound on the uv_build version" | 2026-12-26 | 2027-06-26 |
| `pkg-uv-version` | `uv_build` 0.14.0 is current | [uv](https://docs.astral.sh/uv/concepts/build-backend/) | "uv_build>=0.14.0,<0.15" | 2026-12-26 | 2027-03-26 |
| `pkg-uv-plea` | A Gentoo developer's case against it for libraries | [Michał Górny](https://blogs.gentoo.org/mgorny/2026/10/12/a-plea-not-to-use-uv-build/) | "It's a huge dependency" and "all Gentoo users need to build it from source" | 2026-12-26 | 2027-12-26 |
| `pkg-license-deadline` | setuptools dates the end of the license table 2027-02-18 | [setuptools source](https://raw.githubusercontent.com/pypa/setuptools/main/setuptools/config/_apply_pyprojecttoml.py) | "project.license as a TOML table is deprecated" and "due_date=(2027, 2, 18)" | 2026-12-26 | 2027-02-18 |
| `pkg-license-guide` | Its guide gives no date | [setuptools](https://setuptools.pypa.io/en/latest/userguide/license_migration.html) | "are deprecated and will be removed in a future version" | 2026-12-26 | 2027-02-18 |
| `pkg-license-floors` | First versions with the new fields: hatchling 1.27.0, setuptools 77.0.3, flit-core 3.12, uv-build 0.7.19 | [Packaging guide](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) | "1.27.0 77.0.3 3.12 2.4.0 2.2.0 0.7.19" | 2026-12-26 | 2027-12-26 |
| `pkg-license-both` | PyPI refuses the old and new fields together | [Core metadata](https://packaging.python.org/en/latest/specifications/core-metadata/) | "PyPI will reject uploads" | 2026-12-26 | 2027-12-26 |
| `pkg-groups` | Dependency groups stay out of the built package | [Dependency groups](https://packaging.python.org/en/latest/specifications/dependency-groups/) | "MUST NOT include Dependency Group data in built distributions as package metadata" | 2026-12-26 | 2027-12-26 |
| `pkg-resources-gone` | setuptools 82, February 2026, removed `pkg_resources` | [History](https://setuptools.pypa.io/en/latest/history.html) | "pkg_resources has been removed from Setuptools" | 2026-12-26 | 2027-12-26 |
| `pkg-trusted` | Trusted publishing swaps a short-lived identity for a token | [PyPI](https://docs.pypi.org/trusted-publishers/) | "eliminates the need to use manually generated API tokens" | 2026-12-26 | 2027-06-26 |
| `pkg-trusted-env` | The environment is optional, and strongly encouraged | [PyPI](https://docs.pypi.org/trusted-publishers/using-a-publisher/) | "Specifying a GitHub environment is optional, but strongly encouraged" and "this permission is mandatory for Trusted Publishing" | 2026-12-26 | 2027-06-26 |
| `pkg-pending` | A pending publisher doesn't hold the name | [PyPI](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/) | "does not create a project or reserve a project's name until it is actually used to publish" | 2026-12-26 | 2027-06-26 |
| `pkg-attest` | PyPA's action uploads attestations by default | [PyPI](https://docs.pypi.org/attestations/producing-attestations/) | "attestations are generated and uploaded automatically by default" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Python Packaging User Guide](https://packaging.python.org/) | Fields, groups, floors | CC BY-SA 3.0: brief quotes, our own words otherwise |
| [uv](https://docs.astral.sh/uv/), [setuptools](https://setuptools.pypa.io/) | Backends, the deadline | MIT or Apache-2.0; MIT: short quotes, attributed |
| [PyPI docs](https://docs.pypi.org/) | Trusted publishing, attestations | Apache-2.0 (pypi/warehouse): short quotes, attributed |
| [Michał Górny's blog](https://blogs.gentoo.org/mgorny/) | The case against `uv_build` | License not stated: a short quote |
