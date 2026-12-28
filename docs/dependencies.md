# Dependency map

What `claude-code-skills` 0.1.94 is built from, runs on and relies on: the
plugins it ships, the languages it's written in, its runtimes and tools, every package
at its exact version, the GitHub Actions it pins, the services it uses, and the sources
its skills' facts cite.

`uv run skillcheck --bom` writes this page, and the same map for other tools to read as
[`bom.json`](../bom.json), in [CycloneDX 1.7](https://cyclonedx.org/specification/overview/).
It reads them from the lockfiles, the workflows, `.python-version`, `pyproject.toml`,
the plugin catalog and the skills, so don't edit either file by hand.
`uv run skillcheck --bom-check` names a file that no longer matches. The weekly
freshness run and the release workflow both run it.

## What it ships

| Plugin | Version | License | Skill | What it carries |
|---|---|---|---|---|
| `standards` | 0.1.94 | CC0-1.0 | `project-bootstrap-and-audit` | standard v0.53.1 |
| `engineering` | 0.1.94 | Apache-2.0 | `agent-engineering` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `architecture` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `business-apps` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `coding` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `performance` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `data` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `git-workflows` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `house-style` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `human-factors` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `manufacturing` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `operations` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `optimization-and-scheduling` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `research-and-decisions` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `security` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `testing` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `user-experience` | reviewed 2026-12-28 |
| `engineering` | 0.1.94 | Apache-2.0 | `visual-design` | reviewed 2026-12-28 |
| `personal` | 0.1.94 | Apache-2.0 | `linux-gaming` | reviewed 2026-12-03 |
| `personal` | 0.1.94 | Apache-2.0 | `optical-discs` | reviewed 2026-12-28 |

## Languages

| Language | Tracked files |
|---|---|
| Markdown | 535 |
| JSON | 235 |
| Python | 79 |
| YAML | 26 |
| Shell | 4 |
| TOML | 2 |

## Runtimes and tools

| Name | Version | Set in | Note |
|---|---|---|---|
| Python | 3.15 | `.python-version` | `pyproject.toml` requires >=3.14 |
| uv_build | >=0.14.0,<0.15 | `pyproject.toml` | build backend |
| GitHub-hosted runner | ubuntu-latest | `.github/workflows/ci.yml`, `.github/workflows/commit-subjects.yml`, `.github/workflows/freshness.yml`, `.github/workflows/hold.yml`, `.github/workflows/prose.yml`, `.github/workflows/release.yml` | — |
| Go | 1.27 | `.github/workflows/ci.yml`, `.github/workflows/prose.yml` | — |
| Node.js | 26 | `.github/workflows/ci.yml` | — |
| gitleaks | v8.30.1 | `.github/workflows/ci.yml` | — |
| uv | 0.14.0 | `.github/workflows/ci.yml`, `.github/workflows/freshness.yml`, `.github/workflows/release.yml` | — |
| vale | v3.33.1 | `.github/workflows/prose.yml` | — |

## Python packages

Exact versions from `uv.lock`. A development-only package isn't part of what the
plugins ship.

```text
skillcheck 0.0.0 (this repository's checks)
├── pytest 9.2.0 (dev)
│   ├── colorama 0.4.6 (dev; only when sys_platform == 'win32')
│   ├── iniconfig 2.3.1 (dev)
│   ├── packaging 26.4 (dev)
│   ├── pluggy 1.7.0 (dev)
│   └── pygments 2.21.1 (dev)
├── pytest-cov 7.1.0 (dev)
│   ├── coverage 7.18.0 (dev)
│   ├── pluggy 1.7.0 (dev)
│   └── pytest 9.2.0 (dev) (listed above)
├── pyyaml 6.0.5
├── ruff 0.17.8 (dev)
├── shellcheck-py 0.12.0.1 (dev)
└── zizmor 1.33.1 (dev)
```

## Node packages

Exact versions from `package-lock.json`. A development-only package isn't part of what the
plugins ship.

```text
package.json
└── @anthropic-ai/claude-code 2.1.353 (dev)
    ├── @anthropic-ai/claude-code-darwin-arm64 2.1.353 (dev; optional)
    ├── @anthropic-ai/claude-code-darwin-x64 2.1.353 (dev; optional)
    ├── @anthropic-ai/claude-code-linux-arm64 2.1.353 (dev; optional)
    ├── @anthropic-ai/claude-code-linux-arm64-musl 2.1.353 (dev; optional)
    ├── @anthropic-ai/claude-code-linux-x64 2.1.353 (dev; optional)
    ├── @anthropic-ai/claude-code-linux-x64-musl 2.1.353 (dev; optional)
    ├── @anthropic-ai/claude-code-win32-arm64 2.1.353 (dev; optional)
    └── @anthropic-ai/claude-code-win32-x64 2.1.353 (dev; optional)
```

## GitHub Actions

| Action | Version | Pinned commit | Used in |
|---|---|---|---|
| `actions/attest` | v4.2.2 | `1e69f48acb82d1966a394da916b4c1698aa569d6` | `.github/workflows/release.yml` |
| `actions/checkout` | v7.0.1 | `3d3c42e5aac5ba805825da76410c181273ba90b1` | `.github/workflows/ci.yml`, `.github/workflows/commit-subjects.yml`, `.github/workflows/freshness.yml`, `.github/workflows/prose.yml`, `.github/workflows/release.yml` |
| `actions/download-artifact` | v8.0.2 | `9000827ccba6bdab643e8b6fd33ac0654aef8333` | `.github/workflows/release.yml` |
| `actions/setup-go` | v7.1.0 | `d8cbb8045d7f43706b9177cceb36c1f91a6644d5` | `.github/workflows/ci.yml`, `.github/workflows/prose.yml` |
| `actions/setup-node` | v7.2.0 | `8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce` | `.github/workflows/ci.yml` |
| `actions/upload-artifact` | v7.0.2 | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` | `.github/workflows/release.yml` |
| `astral-sh/setup-uv` | v10.4.2 | `36300bab3f61b84e19f32b6bd26b7897f3c7e951` | `.github/workflows/ci.yml`, `.github/workflows/freshness.yml`, `.github/workflows/release.yml` |

## Services

| Service | Provider | What for | Address |
|---|---|---|---|
| GitHub | GitHub | Hosts the repository, its pull requests, its rulesets and its releases. | https://github.com/Samscreen/claude-code-skills |
| GitHub Actions | GitHub | Runs the workflows: ci, commit-subjects, freshness, hold, prose, release. | https://github.com/Samscreen/claude-code-skills/actions |
| Dependabot | GitHub | Opens pull requests that update dependencies: github-actions, npm, uv. | documented at https://docs.github.com/en/code-security/dependabot |
| PyPI | Python Software Foundation | Serves the Python packages in `uv.lock`. | https://pypi.org/simple |
| npm registry | GitHub | Serves the packages in `package-lock.json`. | https://registry.npmjs.org |
| Go module proxy and checksum database | Google | Serves the Go modules CI installs, and the checksums `go install` verifies. | https://proxy.golang.org, https://sum.golang.org |
| Claude Code plugin marketplace | Anthropic | Claude Code installs the plugins from `.claude-plugin/marketplace.json`. | documented at https://code.claude.com/docs/en/plugin-marketplaces |
| claude.ai | Anthropic | An account can install the plugins from this repository's marketplace. The organization's come from its private catalog, pinned to a release; cloud sessions get them from the release itself. | https://claude.ai |

## Sources the skills' facts rely on

Each skill's dated facts, in its modules' Facts sections or its `references/facts.md`,
name where each was read. The weekly freshness run looks for every quote at its source
again.

| Skill | Source | Facts |
|---|---|---|
| `project-bootstrap-and-audit` | learn.microsoft.com | 3 |
| `project-bootstrap-and-audit` | arxiv.org | 1 |
| `project-bootstrap-and-audit` | docs.github.com | 1 |
| `project-bootstrap-and-audit` | docs.npmjs.com | 1 |
| `project-bootstrap-and-audit` | docs.python.org | 1 |
| `project-bootstrap-and-audit` | endoflife.date | 1 |
| `project-bootstrap-and-audit` | ericbouwers.github.io | 1 |
| `project-bootstrap-and-audit` | go.dev | 1 |
| `project-bootstrap-and-audit` | nodejs.org | 1 |
| `project-bootstrap-and-audit` | packaging.python.org | 1 |
| `project-bootstrap-and-audit` | raw.githubusercontent.com | 1 |
| `agent-engineering` | code.claude.com | 44 |
| `agent-engineering` | arxiv.org | 28 |
| `agent-engineering` | developers.openai.com | 14 |
| `agent-engineering` | platform.claude.com | 13 |
| `agent-engineering` | raw.githubusercontent.com | 12 |
| `agent-engineering` | ai.google.dev | 8 |
| `agent-engineering` | agentskills.io | 6 |
| `agent-engineering` | cursor.com | 6 |
| `agent-engineering` | cveawg.mitre.org | 5 |
| `agent-engineering` | docs.github.com | 4 |
| `agent-engineering` | docs.langchain.com | 4 |
| `agent-engineering` | huggingface.co | 4 |
| `agent-engineering` | antigravity.google | 3 |
| `agent-engineering` | help.openai.com | 3 |
| `agent-engineering` | claude.com | 2 |
| `agent-engineering` | docs.coderabbit.ai | 2 |
| `agent-engineering` | geminicli.com | 2 |
| `agent-engineering` | github.blog | 2 |
| `agent-engineering` | openai.com | 2 |
| `agent-engineering` | support.claude.com | 2 |
| `agent-engineering` | agents.md | 1 |
| `agent-engineering` | ai.meta.com | 1 |
| `agent-engineering` | blog.google | 1 |
| `agent-engineering` | docs.aws.amazon.com | 1 |
| `agent-engineering` | docs.litellm.ai | 1 |
| `agent-engineering` | docs.ollama.com | 1 |
| `agent-engineering` | docs.pact.io | 1 |
| `agent-engineering` | docs.vllm.ai | 1 |
| `agent-engineering` | ffmpeg.org | 1 |
| `agent-engineering` | git-scm.com | 1 |
| `agent-engineering` | github.com | 1 |
| `agent-engineering` | google.github.io | 1 |
| `agent-engineering` | invariantlabs.ai | 1 |
| `agent-engineering` | learn.chatgpt.com | 1 |
| `agent-engineering` | martin.kleppmann.com | 1 |
| `agent-engineering` | mistral.ai | 1 |
| `agent-engineering` | oasdiff.com | 1 |
| `agent-engineering` | openai.github.io | 1 |
| `agent-engineering` | opencode.ai | 1 |
| `agent-engineering` | pyav.basswood.io | 1 |
| `agent-engineering` | pypi.org | 1 |
| `agent-engineering` | simonwillison.net | 1 |
| `agent-engineering` | support.google.com | 1 |
| `agent-engineering` | www.anthropic.com | 1 |
| `agent-engineering` | www.legislation.gov.uk | 1 |
| `agent-engineering` | www.ncsc.gov.uk | 1 |
| `agent-engineering` | www.trychroma.com | 1 |
| `architecture` | learn.microsoft.com | 10 |
| `architecture` | martinfowler.com | 9 |
| `architecture` | raw.githubusercontent.com | 9 |
| `architecture` | www.rfc-editor.org | 6 |
| `architecture` | datatracker.ietf.org | 4 |
| `architecture` | arxiv.org | 3 |
| `architecture` | backstage.io | 2 |
| `architecture` | dora.dev | 2 |
| `architecture` | git-scm.com | 2 |
| `architecture` | go.dev | 2 |
| `architecture` | pypi.org | 2 |
| `architecture` | abseil.io | 1 |
| `architecture` | adr.github.io | 1 |
| `architecture` | angular.dev | 1 |
| `architecture` | api.nuget.org | 1 |
| `architecture` | arc42.org | 1 |
| `architecture` | buf.build | 1 |
| `architecture` | c4model.com | 1 |
| `architecture` | cheatsheetseries.owasp.org | 1 |
| `architecture` | cloud.google.com | 1 |
| `architecture` | code.claude.com | 1 |
| `architecture` | discovery.ucl.ac.uk | 1 |
| `architecture` | doc.rust-lang.org | 1 |
| `architecture` | docs.github.com | 1 |
| `architecture` | docs.npmjs.com | 1 |
| `architecture` | docs.pact.io | 1 |
| `architecture` | evolutionaryarchitecture.com | 1 |
| `architecture` | github.com | 1 |
| `architecture` | google.aip.dev | 1 |
| `architecture` | graphql.org | 1 |
| `architecture` | grpc.io | 1 |
| `architecture` | json-schema.org | 1 |
| `architecture` | kiro.dev | 1 |
| `architecture` | learn.openapis.org | 1 |
| `architecture` | michaelfeathers.silvrback.com | 1 |
| `architecture` | nodejs.org | 1 |
| `architecture` | opensource.zalando.com | 1 |
| `architecture` | owasp.org | 1 |
| `architecture` | packaging.python.org | 1 |
| `architecture` | pages.cs.wisc.edu | 1 |
| `architecture` | peps.python.org | 1 |
| `architecture` | pip.pypa.io | 1 |
| `architecture` | pkg.go.dev | 1 |
| `architecture` | pnpm.io | 1 |
| `architecture` | protobuf.dev | 1 |
| `architecture` | redocly.com | 1 |
| `architecture` | sandimetz.com | 1 |
| `architecture` | shopify.engineering | 1 |
| `architecture` | spec.graphql.org | 1 |
| `architecture` | spec.openapis.org | 1 |
| `architecture` | teamtopologies.com | 1 |
| `architecture` | www.anthropic.com | 1 |
| `architecture` | www.archunit.org | 1 |
| `architecture` | www.asyncapi.com | 1 |
| `architecture` | www.cognitect.com | 1 |
| `architecture` | www.designtokens.org | 1 |
| `architecture` | www.domainlanguage.com | 1 |
| `architecture` | www.fca.org.uk | 1 |
| `architecture` | www.joelonsoftware.com | 1 |
| `architecture` | www.thoughtworks.com | 1 |
| `business-apps` | learn.microsoft.com | 77 |
| `business-apps` | www.epiusers.help | 58 |
| `business-apps` | support.microsoft.com | 25 |
| `business-apps` | help.solidworks.com | 13 |
| `business-apps` | developers.google.com | 9 |
| `business-apps` | xlsxwriter.readthedocs.io | 9 |
| `business-apps` | support.google.com | 8 |
| `business-apps` | www.epicor.com | 6 |
| `business-apps` | raw.githubusercontent.com | 5 |
| `business-apps` | pypi.org | 4 |
| `business-apps` | help.libreoffice.org | 3 |
| `business-apps` | techcommunity.microsoft.com | 3 |
| `business-apps` | doc.courtbouillon.org | 2 |
| `business-apps` | docs.verapdf.org | 2 |
| `business-apps` | registry.npmjs.org | 2 |
| `business-apps` | www.icaew.com | 2 |
| `business-apps` | www.microsoft.com | 2 |
| `business-apps` | api.libreoffice.org | 1 |
| `business-apps` | blog.documentfoundation.org | 1 |
| `business-apps` | community.fabric.microsoft.com | 1 |
| `business-apps` | erpvideo.epicor.com | 1 |
| `business-apps` | global-aci.org | 1 |
| `business-apps` | knowledge.workspace.google.com | 1 |
| `business-apps` | openpyxl.readthedocs.io | 1 |
| `business-apps` | owasp.org | 1 |
| `business-apps` | pandas.pydata.org | 1 |
| `business-apps` | panko.com | 1 |
| `business-apps` | playwright.dev | 1 |
| `business-apps` | python-docx.readthedocs.io | 1 |
| `business-apps` | typst.app | 1 |
| `business-apps` | workspaceupdates.googleblog.com | 1 |
| `coding` | learn.microsoft.com | 167 |
| `coding` | raw.githubusercontent.com | 88 |
| `coding` | docs.python.org | 47 |
| `coding` | developer.mozilla.org | 31 |
| `coding` | go.dev | 25 |
| `coding` | www.w3.org | 21 |
| `coding` | cheatsheetseries.owasp.org | 20 |
| `coding` | mesonbuild.com | 20 |
| `coding` | nodejs.org | 20 |
| `coding` | tiswww.case.edu | 16 |
| `coding` | kotlinlang.org | 15 |
| `coding` | man7.org | 15 |
| `coding` | www.php.net | 15 |
| `coding` | pypi.org | 14 |
| `coding` | docs.astral.sh | 13 |
| `coding` | gcc.gnu.org | 13 |
| `coding` | arxiv.org | 11 |
| `coding` | pubs.opengroup.org | 11 |
| `coding` | doc.rust-lang.org | 9 |
| `coding` | github.com | 9 |
| `coding` | registry.npmjs.org | 8 |
| `coding` | repo1.maven.org | 8 |
| `coding` | www.rfc-editor.org | 8 |
| `coding` | clang.llvm.org | 7 |
| `coding` | devblogs.microsoft.com | 7 |
| `coding` | doc.qt.io | 7 |
| `coding` | docs.ruby-lang.org | 7 |
| `coding` | packaging.python.org | 7 |
| `coding` | google.github.io | 6 |
| `coding` | opentelemetry.io | 6 |
| `coding` | www.ruby-lang.org | 6 |
| `coding` | blog.rust-lang.org | 5 |
| `coding` | curl.se | 5 |
| `coding` | cwe.mitre.org | 5 |
| `coding` | html.spec.whatwg.org | 5 |
| `coding` | pkg.go.dev | 5 |
| `coding` | pyinstaller.org | 5 |
| `coding` | rubygems.org | 5 |
| `coding` | www.ibm.com | 5 |
| `coding` | cmake.org | 4 |
| `coding` | crates.io | 4 |
| `coding` | docs.pypi.org | 4 |
| `coding` | dotnet.microsoft.com | 4 |
| `coding` | git-scm.com | 4 |
| `coding` | mypy.readthedocs.io | 4 |
| `coding` | typescript-eslint.io | 4 |
| `coding` | www.iana.org | 4 |
| `coding` | www.typescriptlang.org | 4 |
| `coding` | www.unicode.org | 4 |
| `coding` | astral.sh | 3 |
| `coding` | best.openssf.org | 3 |
| `coding` | cldr.unicode.org | 3 |
| `coding` | docs.flathub.org | 3 |
| `coding` | docs.rs | 3 |
| `coding` | docs.spring.io | 3 |
| `coding` | eslint.org | 3 |
| `coding` | gitlab.com | 3 |
| `coding` | peps.python.org | 3 |
| `coding` | pydantic.dev | 3 |
| `coding` | rust-lang.github.io | 3 |
| `coding` | sourceware.org | 3 |
| `coding` | sre.google | 3 |
| `coding` | web.dev | 3 |
| `coding` | www.oracle.com | 3 |
| `coding` | aspire.dev | 2 |
| `coding` | builder.aws.com | 2 |
| `coding` | cveawg.mitre.org | 2 |
| `coding` | devguide.python.org | 2 |
| `coding` | docs.flatpak.org | 2 |
| `coding` | docs.oracle.com | 2 |
| `coding` | docs.pydantic.dev | 2 |
| `coding` | grafana.com | 2 |
| `coding` | guides.rubyonrails.org | 2 |
| `coding` | herbsutter.com | 2 |
| `coding` | jrsoftware.org | 2 |
| `coding` | logging.apache.org | 2 |
| `coding` | man.freebsd.org | 2 |
| `coding` | maven.apache.org | 2 |
| `coding` | neverworkintheory.org | 2 |
| `coding` | opentelemetry-python-contrib.readthedocs.io | 2 |
| `coding` | prometheus.io | 2 |
| `coding` | proxy.golang.org | 2 |
| `coding` | pyyaml.org | 2 |
| `coding` | requests.readthedocs.io | 2 |
| `coding` | rubyonrails.org | 2 |
| `coding` | setuptools.pypa.io | 2 |
| `coding` | specifications.freedesktop.org | 2 |
| `coding` | support.microsoft.com | 2 |
| `coding` | www.cisa.gov | 2 |
| `coding` | www.freedesktop.org | 2 |
| `coding` | www.gitclear.com | 2 |
| `coding` | www.open-std.org | 2 |
| `coding` | www.shellcheck.net | 2 |
| `coding` | yaml.org | 2 |
| `coding` | 12factor.net | 1 |
| `coding` | adoptium.net | 1 |
| `coding` | android.googlesource.com | 1 |
| `coding` | angularjs.org | 1 |
| `coding` | api.nuget.org | 1 |
| `coding` | api.spring.io | 1 |
| `coding` | aws.amazon.com | 1 |
| `coding` | biomejs.dev | 1 |
| `coding` | blog.packagist.com | 1 |
| `coding` | blogs.gentoo.org | 1 |
| `coding` | bugs.ruby-lang.org | 1 |
| `coding` | cabforum.org | 1 |
| `coding` | check-jsonschema.readthedocs.io | 1 |
| `coding` | community.owasp.org | 1 |
| `coding` | conf.researchr.org | 1 |
| `coding` | csrc.nist.gov | 1 |
| `coding` | curia.europa.eu | 1 |
| `coding` | datatracker.ietf.org | 1 |
| `coding` | design-system.service.gov.uk | 1 |
| `coding` | detekt.dev | 1 |
| `coding` | discourse.llvm.org | 1 |
| `coding` | discovery.ucl.ac.uk | 1 |
| `coding` | docs.basedpyright.com | 1 |
| `coding` | docs.bazzite.gg | 1 |
| `coding` | docs.conan.io | 1 |
| `coding` | docs.docker.com | 1 |
| `coding` | docs.firegiant.com | 1 |
| `coding` | docs.github.com | 1 |
| `coding` | docs.gradle.org | 1 |
| `coding` | docs.junit.org | 1 |
| `coding` | docs.moderne.io | 1 |
| `coding` | documentation.ubuntu.com | 1 |
| `coding` | errorprone.info | 1 |
| `coding` | eur-lex.europa.eu | 1 |
| `coding` | expressjs.com | 1 |
| `coding` | fastapi.tiangolo.com | 1 |
| `coding` | fedoraproject.org | 1 |
| `coding` | freedesktop-sdk.gitlab.io | 1 |
| `coding` | getcomposer.org | 1 |
| `coding` | getrector.com | 1 |
| `coding` | git.kernel.org | 1 |
| `coding` | gmplib.org | 1 |
| `coding` | guides.rubygems.org | 1 |
| `coding` | helpx.adobe.com | 1 |
| `coding` | hstspreload.org | 1 |
| `coding` | httpwg.org | 1 |
| `coding` | hub.docker.com | 1 |
| `coding` | ico.org.uk | 1 |
| `coding` | isocpp.github.io | 1 |
| `coding` | jakarta.ee | 1 |
| `coding` | jinja.palletsprojects.com | 1 |
| `coding` | jquery.com | 1 |
| `coding` | json-schema.org | 1 |
| `coding` | junit.org | 1 |
| `coding` | keyring.readthedocs.io | 1 |
| `coding` | laravel.com | 1 |
| `coding` | libcheck.github.io | 1 |
| `coding` | libcxx.llvm.org | 1 |
| `coding` | link.springer.com | 1 |
| `coding` | llvm.org | 1 |
| `coding` | logback.qos.ch | 1 |
| `coding` | manpages.debian.org | 1 |
| `coding` | martinfowler.com | 1 |
| `coding` | nexte.st | 1 |
| `coding` | nginx.org | 1 |
| `coding` | openjdk.org | 1 |
| `coding` | oxc.rs | 1 |
| `coding` | packages.debian.org | 1 |
| `coding` | perldoc.perl.org | 1 |
| `coding` | pester.dev | 1 |
| `coding` | pestphp.com | 1 |
| `coding` | phpstan.org | 1 |
| `coding` | phpunit.de | 1 |
| `coding` | platformdirs.readthedocs.io | 1 |
| `coding` | pure.tue.nl | 1 |
| `coding` | rebels.cs.uwaterloo.ca | 1 |
| `coding` | repo.packagist.org | 1 |
| `coding` | savannah.gnu.org | 1 |
| `coding` | services.gradle.org | 1 |
| `coding` | services.nvd.nist.gov | 1 |
| `coding` | signoz.io | 1 |
| `coding` | sorbet.org | 1 |
| `coding` | src.fedoraproject.org | 1 |
| `coding` | starlette.dev | 1 |
| `coding` | support.apple.com | 1 |
| `coding` | symfony.com | 1 |
| `coding` | tailwindcss.com | 1 |
| `coding` | tc39.es | 1 |
| `coding` | techcommunity.microsoft.com | 1 |
| `coding` | toml.io | 1 |
| `coding` | train-it.eu | 1 |
| `coding` | truststore.readthedocs.io | 1 |
| `coding` | unicode-org.github.io | 1 |
| `coding` | urllib3.readthedocs.io | 1 |
| `coding` | uvicorn.dev | 1 |
| `coding` | valgrind.org | 1 |
| `coding` | wiki.debian.org | 1 |
| `coding` | www.brendangregg.com | 1 |
| `coding` | www.cnil.fr | 1 |
| `coding` | www.edpb.europa.eu | 1 |
| `coding` | www.ffmpeg.org | 1 |
| `coding` | www.htmhell.dev | 1 |
| `coding` | www.kernel.org | 1 |
| `coding` | www.nuget.org | 1 |
| `coding` | www.php-fig.org | 1 |
| `coding` | www.postgresql.org | 1 |
| `coding` | www.powershellgallery.com | 1 |
| `coding` | www.python-httpx.org | 1 |
| `coding` | www.structlog.org | 1 |
| `coding` | yamllint.readthedocs.io | 1 |
| `coding` | zod.dev | 1 |
| `performance` | learn.microsoft.com | 44 |
| `performance` | raw.githubusercontent.com | 33 |
| `performance` | docs.python.org | 11 |
| `performance` | arxiv.org | 9 |
| `performance` | pkg.go.dev | 8 |
| `performance` | pypi.org | 8 |
| `performance` | go.dev | 7 |
| `performance` | aws.amazon.com | 5 |
| `performance` | crates.io | 4 |
| `performance` | doc.rust-lang.org | 4 |
| `performance` | docs.rs | 4 |
| `performance` | developer.chrome.com | 3 |
| `performance` | nodejs.org | 3 |
| `performance` | randomascii.wordpress.com | 3 |
| `performance` | api.nuget.org | 2 |
| `performance` | bencher.dev | 2 |
| `performance` | benchmarkdotnet.org | 2 |
| `performance` | developer.mozilla.org | 2 |
| `performance` | docs.kernel.org | 2 |
| `performance` | gcc.gnu.org | 2 |
| `performance` | metr.org | 2 |
| `performance` | nginx.org | 2 |
| `performance` | numpy.org | 2 |
| `performance` | openjdk.org | 2 |
| `performance` | repo1.maven.org | 2 |
| `performance` | www.nuget.org | 2 |
| `performance` | aloiskraus.wordpress.com | 1 |
| `performance` | bheisler.github.io | 1 |
| `performance` | blog.chromium.org | 1 |
| `performance` | blogs.windows.com | 1 |
| `performance` | boa.unimib.it | 1 |
| `performance` | cachetools.readthedocs.io | 1 |
| `performance` | caddyserver.com | 1 |
| `performance` | checkasm.videolan.me | 1 |
| `performance` | clang.llvm.org | 1 |
| `performance` | codspeed.io | 1 |
| `performance` | crosshair.readthedocs.io | 1 |
| `performance` | dawloom.com | 1 |
| `performance` | developer.apple.com | 1 |
| `performance` | developers.cloudflare.com | 1 |
| `performance` | doc.qt.io | 1 |
| `performance` | docs.cloud.google.com | 1 |
| `performance` | docs.docker.com | 1 |
| `performance` | docs.nvidia.com | 1 |
| `performance` | documentation.ubuntu.com | 1 |
| `performance` | drafts.csswg.org | 1 |
| `performance` | duckdb.org | 1 |
| `performance` | ffmpeg.org | 1 |
| `performance` | gso-bench.github.io | 1 |
| `performance` | hpdc.sci.utah.edu | 1 |
| `performance` | html.spec.whatwg.org | 1 |
| `performance` | http2.github.io | 1 |
| `performance` | isaacs.github.io | 1 |
| `performance` | llvm.org | 1 |
| `performance` | nnethercote.github.io | 1 |
| `performance` | numba.readthedocs.io | 1 |
| `performance` | pandas.pydata.org | 1 |
| `performance` | par.nsf.gov | 1 |
| `performance` | peps.python.org | 1 |
| `performance` | py-free-threading.github.io | 1 |
| `performance` | pyinstaller.org | 1 |
| `performance` | pytest-benchmark.readthedocs.io | 1 |
| `performance` | rclone.org | 1 |
| `performance` | redis.io | 1 |
| `performance` | registry.npmjs.org | 1 |
| `performance` | rr-project.org | 1 |
| `performance` | store.steampowered.com | 1 |
| `performance` | web.dev | 1 |
| `performance` | www.breachattack.com | 1 |
| `performance` | www.brendangregg.com | 1 |
| `performance` | www.freedesktop.org | 1 |
| `performance` | www.intel.com | 1 |
| `performance` | www.openmp.org | 1 |
| `performance` | www.postgresql.org | 1 |
| `performance` | www.scs-europe.net | 1 |
| `performance` | www.sqlite.org | 1 |
| `performance` | www.usenix.org | 1 |
| `performance` | www.vldb.org | 1 |
| `performance` | www.w3.org | 1 |
| `performance` | xiph.org | 1 |
| `data` | learn.microsoft.com | 17 |
| `data` | arxiv.org | 7 |
| `data` | www.epiusers.help | 7 |
| `data` | sqlite.org | 6 |
| `data` | www.anthropic.com | 4 |
| `data` | www.postgresql.org | 4 |
| `data` | pypi.org | 3 |
| `data` | pymupdf.readthedocs.io | 2 |
| `data` | raw.githubusercontent.com | 2 |
| `data` | cormack.uwaterloo.ca | 1 |
| `data` | docs.sqlfluff.com | 1 |
| `data` | duckdb.org | 1 |
| `data` | encompass-inc.com | 1 |
| `data` | f.hubspotusercontent10.net | 1 |
| `data` | huggingface.co | 1 |
| `data` | platform.claude.com | 1 |
| `data` | splus-dev.epicorsplus.net | 1 |
| `data` | www.epicor.com | 1 |
| `data` | www.kimballgroup.com | 1 |
| `data` | www.liquibase.com | 1 |
| `data` | www.sqlite.org | 1 |
| `git-workflows` | docs.github.com | 84 |
| `git-workflows` | raw.githubusercontent.com | 25 |
| `git-workflows` | git-scm.com | 19 |
| `git-workflows` | github.blog | 12 |
| `git-workflows` | arxiv.org | 4 |
| `git-workflows` | code.claude.com | 4 |
| `git-workflows` | docs.kernel.org | 4 |
| `git-workflows` | keepachangelog.com | 4 |
| `git-workflows` | www.kubernetes.dev | 4 |
| `git-workflows` | www.sec.gov | 4 |
| `git-workflows` | cli.github.com | 3 |
| `git-workflows` | daniel.haxx.se | 3 |
| `git-workflows` | devguide.python.org | 3 |
| `git-workflows` | pypi.org | 3 |
| `git-workflows` | docs.velopack.io | 2 |
| `git-workflows` | docs.zizmor.sh | 2 |
| `git-workflows` | firefox-source-docs.mozilla.org | 2 |
| `git-workflows` | github.com | 2 |
| `git-workflows` | handbook.gnome.org | 2 |
| `git-workflows` | llvm.org | 2 |
| `git-workflows` | martinfowler.com | 2 |
| `git-workflows` | nodejs.org | 2 |
| `git-workflows` | peps.python.org | 2 |
| `git-workflows` | rustc-dev-guide.rust-lang.org | 2 |
| `git-workflows` | semver.org | 2 |
| `git-workflows` | sre.google | 2 |
| `git-workflows` | 12factor.net | 1 |
| `git-workflows` | abseil.io | 1 |
| `git-workflows` | blog.github.com | 1 |
| `git-workflows` | blog.rust-lang.org | 1 |
| `git-workflows` | chromium.googlesource.com | 1 |
| `git-workflows` | cveawg.mitre.org | 1 |
| `git-workflows` | dep-team.pages.debian.net | 1 |
| `git-workflows` | docs.astral.sh | 1 |
| `git-workflows` | docs.flagsmith.com | 1 |
| `git-workflows` | docs.getunleash.io | 1 |
| `git-workflows` | docs.prow.k8s.io | 1 |
| `git-workflows` | dora.dev | 1 |
| `git-workflows` | go.dev | 1 |
| `git-workflows` | gofeatureflag.org | 1 |
| `git-workflows` | invariantlabs.ai | 1 |
| `git-workflows` | learn.microsoft.com | 1 |
| `git-workflows` | nvie.com | 1 |
| `git-workflows` | openfeature.dev | 1 |
| `git-workflows` | packaging.python.org | 1 |
| `git-workflows` | pip.pypa.io | 1 |
| `git-workflows` | qemu.readthedocs.io | 1 |
| `git-workflows` | research.chalmers.se | 1 |
| `git-workflows` | sec.cs.ucl.ac.uk | 1 |
| `git-workflows` | semgrep.dev | 1 |
| `git-workflows` | sparkle-project.org | 1 |
| `git-workflows` | tanstack.com | 1 |
| `git-workflows` | towncrier.readthedocs.io | 1 |
| `git-workflows` | wiki.gentoo.org | 1 |
| `git-workflows` | www.conventionalcommits.org | 1 |
| `git-workflows` | www.ime.usp.br | 1 |
| `git-workflows` | www.netbsd.org | 1 |
| `house-style` | raw.githubusercontent.com | 20 |
| `house-style` | developers.google.com | 8 |
| `house-style` | arxiv.org | 6 |
| `house-style` | docs.github.com | 4 |
| `house-style` | github.com | 4 |
| `house-style` | vale.sh | 4 |
| `house-style` | learn.microsoft.com | 3 |
| `house-style` | www.sphinx-doc.org | 3 |
| `house-style` | docs.djangoproject.com | 2 |
| `house-style` | docs.gitlab.com | 2 |
| `house-style` | docs.vale.sh | 2 |
| `house-style` | www.gov.uk | 2 |
| `house-style` | zensical.org | 2 |
| `house-style` | ahrefs.com | 1 |
| `house-style` | code.claude.com | 1 |
| `house-style` | confluence.atlassian.com | 1 |
| `house-style` | diataxis.fr | 1 |
| `house-style` | doc.rust-lang.org | 1 |
| `house-style` | docs.python.org | 1 |
| `house-style` | docs.rockylinux.org | 1 |
| `house-style` | docusaurus.io | 1 |
| `house-style` | forum.cursor.com | 1 |
| `house-style` | github.github.com | 1 |
| `house-style` | llmstxt.org | 1 |
| `house-style` | mermaid.js.org | 1 |
| `house-style` | myst-parser.readthedocs.io | 1 |
| `house-style` | platform.claude.com | 1 |
| `house-style` | pubs.opengroup.org | 1 |
| `house-style` | registry.npmjs.org | 1 |
| `house-style` | squidfunk.github.io | 1 |
| `house-style` | wiki.gentoo.org | 1 |
| `house-style` | www.eff.org | 1 |
| `house-style` | www.mkdocs.org | 1 |
| `human-factors` | www.thefreelibrary.com | 6 |
| `human-factors` | books.hse.gov.uk | 4 |
| `human-factors` | pmc.ncbi.nlm.nih.gov | 4 |
| `human-factors` | doi.org | 3 |
| `human-factors` | eutils.ncbi.nlm.nih.gov | 3 |
| `human-factors` | ixdf.org | 3 |
| `human-factors` | journals.sagepub.com | 3 |
| `human-factors` | arxiv.org | 2 |
| `human-factors` | knowledge.lancashire.ac.uk | 2 |
| `human-factors` | aisel.aisnet.org | 1 |
| `human-factors` | ckrybus.com | 1 |
| `human-factors` | eric.ed.gov | 1 |
| `human-factors` | hciengineering.net | 1 |
| `human-factors` | link.springer.com | 1 |
| `human-factors` | mitpress.mit.edu | 1 |
| `human-factors` | openai.com | 1 |
| `human-factors` | pages.ucsd.edu | 1 |
| `human-factors` | papers.ssrn.com | 1 |
| `human-factors` | plato.stanford.edu | 1 |
| `human-factors` | press.uchicago.edu | 1 |
| `human-factors` | pressblog.uchicago.edu | 1 |
| `human-factors` | repositorio.ispa.pt | 1 |
| `human-factors` | www.chesterton.org | 1 |
| `human-factors` | www.csse.canterbury.ac.nz | 1 |
| `human-factors` | www.ebi.ac.uk | 1 |
| `human-factors` | www.england.nhs.uk | 1 |
| `human-factors` | www.konsortswd.de | 1 |
| `human-factors` | www.ri.cmu.edu | 1 |
| `human-factors` | www.scielo.br | 1 |
| `human-factors` | www.sciencedirect.com | 1 |
| `manufacturing` | www.ssab.com | 52 |
| `manufacturing` | www.osha.gov | 31 |
| `manufacturing` | store.astm.org | 22 |
| `manufacturing` | www.hypertherm.com | 20 |
| `manufacturing` | xnet.hypertherm.com | 13 |
| `manufacturing` | www.uddeholm.com | 11 |
| `manufacturing` | galvanizeit.org | 9 |
| `manufacturing` | www.mate.com | 9 |
| `manufacturing` | www.twi-global.com | 8 |
| `manufacturing` | crucible.com | 7 |
| `manufacturing` | pubs.aws.org | 7 |
| `manufacturing` | boltcouncil.org | 6 |
| `manufacturing` | www.cummins.com | 6 |
| `manufacturing` | www.hobartbrothers.com | 6 |
| `manufacturing` | www.lincolnelectric.com | 6 |
| `manufacturing` | www.wilatooling.com | 6 |
| `manufacturing` | www.algoma.com | 5 |
| `manufacturing` | www.imoa.info | 5 |
| `manufacturing` | www.simona.de | 5 |
| `manufacturing` | esab.com | 4 |
| `manufacturing` | help.autodesk.com | 4 |
| `manufacturing` | www.nasa.gov | 4 |
| `manufacturing` | wwwassets.e-ci.com | 4 |
| `manufacturing` | blog-oh.haverboecker.com | 3 |
| `manufacturing` | cloud.aisc.org | 3 |
| `manufacturing` | d2mw1gqvnic7hf.cloudfront.net | 3 |
| `manufacturing` | help.solidworks.com | 3 |
| `manufacturing` | ntrs.nasa.gov | 3 |
| `manufacturing` | www.buildusingsteel.org | 3 |
| `manufacturing` | www.cmc.com | 3 |
| `manufacturing` | www.davi.com | 3 |
| `manufacturing` | www.galvinfo.com | 3 |
| `manufacturing` | www.iperf.org | 3 |
| `manufacturing` | www.komasheets.com | 3 |
| `manufacturing` | www.law.cornell.edu | 3 |
| `manufacturing` | www.ssina.com | 3 |
| `manufacturing` | bssa.org.uk | 2 |
| `manufacturing` | haascnc.com | 2 |
| `manufacturing` | kb.hyperthermcam.com | 2 |
| `manufacturing` | nvlpubs.nist.gov | 2 |
| `manufacturing` | standards.nasa.gov | 2 |
| `manufacturing` | support.ptc.com | 2 |
| `manufacturing` | wdmrolls.com | 2 |
| `manufacturing` | webstore.ansi.org | 2 |
| `manufacturing` | www.asme.org | 2 |
| `manufacturing` | www.aws.org | 2 |
| `manufacturing` | www.bisalloy.com | 2 |
| `manufacturing` | www.deistermachine.com | 2 |
| `manufacturing` | www.jfe-steel.co.jp | 2 |
| `manufacturing` | www.jstage.jst.go.jp | 2 |
| `manufacturing` | www.majorflexmat.com | 2 |
| `manufacturing` | www.mdpi.com | 2 |
| `manufacturing` | www.metso.com | 2 |
| `manufacturing` | www.portlandbolt.com | 2 |
| `manufacturing` | www.sis.se | 2 |
| `manufacturing` | www.wire-mesh.eu | 2 |
| `manufacturing` | amiresources.arcelormittal.com | 1 |
| `manufacturing` | armypubs.army.mil | 1 |
| `manufacturing` | asmesections.com | 1 |
| `manufacturing` | asq.org | 1 |
| `manufacturing` | blog.ansi.org | 1 |
| `manufacturing` | ch-delivery.lincolnelectric.com | 1 |
| `manufacturing` | connect.snv.ch | 1 |
| `manufacturing` | contenthub.itwwelding.com | 1 |
| `manufacturing` | crafter.fastenal.com | 1 |
| `manufacturing` | cssbi.ca | 1 |
| `manufacturing` | dml.msfc.nasa.gov | 1 |
| `manufacturing` | doi.org | 1 |
| `manufacturing` | ezdxf.readthedocs.io | 1 |
| `manufacturing` | faculty.washington.edu | 1 |
| `manufacturing` | gallaghercorp.com | 1 |
| `manufacturing` | global-aci.org | 1 |
| `manufacturing` | hypertherm.com | 1 |
| `manufacturing` | indfast.org | 1 |
| `manufacturing` | knowledge.bsigroup.com | 1 |
| `manufacturing` | library.ctr.utexas.edu | 1 |
| `manufacturing` | mgsrl.com | 1 |
| `manufacturing` | nucor.com | 1 |
| `manufacturing` | piranhafab.com | 1 |
| `manufacturing` | plaskolite.com | 1 |
| `manufacturing` | preview.sist.si | 1 |
| `manufacturing` | pypi.org | 1 |
| `manufacturing` | ras-systems.com | 1 |
| `manufacturing` | rmtus.com | 1 |
| `manufacturing` | rules.dnv.com | 1 |
| `manufacturing` | std.samr.gov.cn | 1 |
| `manufacturing` | support.minitab.com | 1 |
| `manufacturing` | swisssteel-group.com | 1 |
| `manufacturing` | sys.global-aci.org | 1 |
| `manufacturing` | tmep.cis.tennessee.edu | 1 |
| `manufacturing` | tu-dresden.de | 1 |
| `manufacturing` | uw.pressbooks.pub | 1 |
| `manufacturing` | www.aisc.org | 1 |
| `manufacturing` | www.alro.com | 1 |
| `manufacturing` | www.astm.org | 1 |
| `manufacturing` | www.atlantis-press.com | 1 |
| `manufacturing` | www.autodesk.com | 1 |
| `manufacturing` | www.b11standards.org | 1 |
| `manufacturing` | www.boltscience.com | 1 |
| `manufacturing` | www.bossard.com | 1 |
| `manufacturing` | www.boutique.afnor.org | 1 |
| `manufacturing` | www.brannonsteel.com | 1 |
| `manufacturing` | www.clevelandcliffs.com | 1 |
| `manufacturing` | www.clevelandsteeltool.com | 1 |
| `manufacturing` | www.conic.co.jp | 1 |
| `manufacturing` | www.creusabro.com | 1 |
| `manufacturing` | www.dqsglobal.com | 1 |
| `manufacturing` | www.eaton.com | 1 |
| `manufacturing` | www.ecfr.gov | 1 |
| `manufacturing` | www.emcoplastics.com | 1 |
| `manufacturing` | www.emplastic.com | 1 |
| `manufacturing` | www.eugenefast.com | 1 |
| `manufacturing` | www.goengineer.com | 1 |
| `manufacturing` | www.graco.com | 1 |
| `manufacturing` | www.groupe-tma.com | 1 |
| `manufacturing` | www.haascnc.com | 1 |
| `manufacturing` | www.haverboecker.com | 1 |
| `manufacturing` | www.igus.com | 1 |
| `manufacturing` | www.itl.nist.gov | 1 |
| `manufacturing` | www.kohler-germany.com | 1 |
| `manufacturing` | www.lrqa.com | 1 |
| `manufacturing` | www.lvdgroup.com | 1 |
| `manufacturing` | www.mikeholt.com | 1 |
| `manufacturing` | www.millerwelds.com | 1 |
| `manufacturing` | www.mitutoyo.com | 1 |
| `manufacturing` | www.nist.gov | 1 |
| `manufacturing` | www.palram.com | 1 |
| `manufacturing` | www.patientsafety.va.gov | 1 |
| `manufacturing` | www.pfonline.com | 1 |
| `manufacturing` | www.polyvantis.com | 1 |
| `manufacturing` | www.rockprocessing.sandvik | 1 |
| `manufacturing` | www.roechling.com | 1 |
| `manufacturing` | www.sandia.gov | 1 |
| `manufacturing` | www.steel.org.au | 1 |
| `manufacturing` | www.streckerusa.com | 1 |
| `manufacturing` | www.sullair.com | 1 |
| `manufacturing` | www.tjlituo.com | 1 |
| `manufacturing` | www.tokaibane.com | 1 |
| `manufacturing` | www.uni-bell.org | 1 |
| `manufacturing` | www.voestalpine.com | 1 |
| `manufacturing` | www1.eere.energy.gov | 1 |
| `operations` | learn.microsoft.com | 129 |
| `operations` | www.law.cornell.edu | 18 |
| `operations` | kubernetes.io | 16 |
| `operations` | docs.docker.com | 12 |
| `operations` | support.microsoft.com | 11 |
| `operations` | github.com | 10 |
| `operations` | raw.githubusercontent.com | 10 |
| `operations` | docs.aws.amazon.com | 9 |
| `operations` | techcommunity.microsoft.com | 8 |
| `operations` | www.ncsc.gov.uk | 8 |
| `operations` | www.rfc-editor.org | 7 |
| `operations` | docs.cloud.google.com | 6 |
| `operations` | opentofu.org | 5 |
| `operations` | www.cisa.gov | 5 |
| `operations` | www.cisecurity.org | 5 |
| `operations` | developer.hashicorp.com | 4 |
| `operations` | pypi.org | 4 |
| `operations` | www.fcc.gov | 4 |
| `operations` | www.freedesktop.org | 4 |
| `operations` | www.nacha.org | 4 |
| `operations` | csrc.nist.gov | 3 |
| `operations` | docs.fcc.gov | 3 |
| `operations` | ubuntu.com | 3 |
| `operations` | www.ic3.gov | 3 |
| `operations` | www.microsoft.com | 3 |
| `operations` | www.se.com | 3 |
| `operations` | docs.fedoraproject.org | 2 |
| `operations` | man.openbsd.org | 2 |
| `operations` | man7.org | 2 |
| `operations` | support.google.com | 2 |
| `operations` | suricata.io | 2 |
| `operations` | www.att.com | 2 |
| `operations` | www.debian.org | 2 |
| `operations` | www.insurancejournal.com | 2 |
| `operations` | www.netfilter.org | 2 |
| `operations` | www.osha.gov | 2 |
| `operations` | www.wireguard.com | 2 |
| `operations` | access.redhat.com | 1 |
| `operations` | api.crossref.org | 1 |
| `operations` | assets.new.siemens.com | 1 |
| `operations` | blog.snort.org | 1 |
| `operations` | cabforum.org | 1 |
| `operations` | cache.industry.siemens.com | 1 |
| `operations` | cloud.google.com | 1 |
| `operations` | community.chocolatey.org | 1 |
| `operations` | cveawg.mitre.org | 1 |
| `operations` | devblogs.microsoft.com | 1 |
| `operations` | dnf.readthedocs.io | 1 |
| `operations` | docinfofiles.nfpa.org | 1 |
| `operations` | docs.kernel.org | 1 |
| `operations` | docs.mtconnect.org | 1 |
| `operations` | docs.netgate.com | 1 |
| `operations` | docs.pylonsproject.org | 1 |
| `operations` | docs.sigstore.dev | 1 |
| `operations` | documentation.meraki.com | 1 |
| `operations` | download.beckhoff.com | 1 |
| `operations` | download.schneider-electric.com | 1 |
| `operations` | download.se.com | 1 |
| `operations` | dps.mn.gov | 1 |
| `operations` | dsps.wi.gov | 1 |
| `operations` | fedoraproject.org | 1 |
| `operations` | firewalld.org | 1 |
| `operations` | foragents.travelers.com | 1 |
| `operations` | fwupd.github.io | 1 |
| `operations` | grafana.com | 1 |
| `operations` | helm.sh | 1 |
| `operations` | hig-res.cloudinary.com | 1 |
| `operations` | info.corvusinsurance.com | 1 |
| `operations` | jsonlines.org | 1 |
| `operations` | kb.hyperthermcam.com | 1 |
| `operations` | lists.openwall.net | 1 |
| `operations` | netfilter.org | 1 |
| `operations` | nssm.cc | 1 |
| `operations` | nvlpubs.nist.gov | 1 |
| `operations` | powersuite.cummins.com | 1 |
| `operations` | publications.lib.chalmers.se | 1 |
| `operations` | senders.yahooinc.com | 1 |
| `operations` | starlink.com | 1 |
| `operations` | substrate.office.com | 1 |
| `operations` | wiki.almalinux.org | 1 |
| `operations` | wiki.nftables.org | 1 |
| `operations` | www.911.gov | 1 |
| `operations` | www.akamai.com | 1 |
| `operations` | www.ca4.uscourts.gov | 1 |
| `operations` | www.dfs.ny.gov | 1 |
| `operations` | www.doa.nc.gov | 1 |
| `operations` | www.eaton.com | 1 |
| `operations` | www.fanucamerica.com | 1 |
| `operations` | www.fincen.gov | 1 |
| `operations` | www.haascnc.com | 1 |
| `operations` | www.health.mn.gov | 1 |
| `operations` | www.hiscox.com | 1 |
| `operations` | www.hypertherm.com | 1 |
| `operations` | www.nfpa.org | 1 |
| `operations` | www.nlrb.gov | 1 |
| `operations` | www.nuget.org | 1 |
| `operations` | www.pacificpower.net | 1 |
| `operations` | www.redhat.com | 1 |
| `operations` | www.sonicwall.com | 1 |
| `operations` | www.sophos.com | 1 |
| `operations` | www.sqlite.org | 1 |
| `operations` | www.thermwood.com | 1 |
| `operations` | www.verizon.com | 1 |
| `operations` | www.wi-fi.org | 1 |
| `operations` | xnet.hypertherm.com | 1 |
| `operations` | yamato-security.github.io | 1 |
| `operations` | zeek.org | 1 |
| `optimization-and-scheduling` | github.com | 19 |
| `optimization-and-scheduling` | doi.org | 7 |
| `optimization-and-scheduling` | pubsonline.informs.org | 6 |
| `optimization-and-scheduling` | akturk.bilkent.edu.tr | 4 |
| `optimization-and-scheduling` | ciw.readthedocs.io | 3 |
| `optimization-and-scheduling` | docs.timefold.ai | 3 |
| `optimization-and-scheduling` | pypi.org | 3 |
| `optimization-and-scheduling` | arxiv.org | 2 |
| `optimization-and-scheduling` | docs.gurobi.com | 2 |
| `optimization-and-scheduling` | www.tandfonline.com | 2 |
| `optimization-and-scheduling` | 5hadowblad3.github.io | 1 |
| `optimization-and-scheduling` | assets.publishing.service.gov.uk | 1 |
| `optimization-and-scheduling` | business.columbia.edu | 1 |
| `optimization-and-scheduling` | d-krupke.github.io | 1 |
| `optimization-and-scheduling` | dlnext.acm.org | 1 |
| `optimization-and-scheduling` | econpapers.repec.org | 1 |
| `optimization-and-scheduling` | eur-lex.europa.eu | 1 |
| `optimization-and-scheduling` | gitlab.com | 1 |
| `optimization-and-scheduling` | groups.google.com | 1 |
| `optimization-and-scheduling` | hub.docker.com | 1 |
| `optimization-and-scheduling` | hypothesis.readthedocs.io | 1 |
| `optimization-and-scheduling` | leeds-faculty.colorado.edu | 1 |
| `optimization-and-scheduling` | link.springer.com | 1 |
| `optimization-and-scheduling` | lirias.kuleuven.be | 1 |
| `optimization-and-scheduling` | mistic.iict-heig-vd.ch | 1 |
| `optimization-and-scheduling` | onlinelibrary.wiley.com | 1 |
| `optimization-and-scheduling` | papers.ssrn.com | 1 |
| `optimization-and-scheduling` | people.brunel.ac.uk | 1 |
| `optimization-and-scheduling` | plato.asu.edu | 1 |
| `optimization-and-scheduling` | raw.githubusercontent.com | 1 |
| `optimization-and-scheduling` | scipopt.org | 1 |
| `optimization-and-scheduling` | simpy.readthedocs.io | 1 |
| `optimization-and-scheduling` | support.gurobi.com | 1 |
| `optimization-and-scheduling` | www-users.york.ac.uk | 1 |
| `optimization-and-scheduling` | www.chapmanhall.com | 1 |
| `optimization-and-scheduling` | www.coin-or.org | 1 |
| `optimization-and-scheduling` | www.ibm.com | 1 |
| `optimization-and-scheduling` | www.om-db.wi.tum.de | 1 |
| `optimization-and-scheduling` | www.projectmanagement.ugent.be | 1 |
| `optimization-and-scheduling` | www.salabim.org | 1 |
| `optimization-and-scheduling` | www.schedulingbenchmarks.org | 1 |
| `optimization-and-scheduling` | www.sciencedirect.com | 1 |
| `research-and-decisions` | arxiv.org | 5 |
| `research-and-decisions` | eutils.ncbi.nlm.nih.gov | 4 |
| `research-and-decisions` | aclanthology.org | 1 |
| `research-and-decisions` | dlab.sauder.ubc.ca | 1 |
| `research-and-decisions` | idl.iscram.org | 1 |
| `research-and-decisions` | journals.sagepub.com | 1 |
| `research-and-decisions` | www.cochrane.org | 1 |
| `research-and-decisions` | www.sec.gov | 1 |
| `security` | cheatsheetseries.owasp.org | 15 |
| `security` | eur-lex.europa.eu | 12 |
| `security` | raw.githubusercontent.com | 10 |
| `security` | pages.nist.gov | 8 |
| `security` | owasp.org | 6 |
| `security` | digital-strategy.ec.europa.eu | 4 |
| `security` | docs.npmjs.com | 4 |
| `security` | www.rfc-editor.org | 4 |
| `security` | arxiv.org | 3 |
| `security` | learn.microsoft.com | 3 |
| `security` | docs.github.com | 2 |
| `security` | go.dev | 2 |
| `security` | nvlpubs.nist.gov | 2 |
| `security` | pnpm.io | 2 |
| `security` | www.apache.org | 2 |
| `security` | api.osv.dev | 1 |
| `security` | best.openssf.org | 1 |
| `security` | blog.google | 1 |
| `security` | blog.trailofbits.com | 1 |
| `security` | blogs.windows.com | 1 |
| `security` | cli.github.com | 1 |
| `security` | cppa.ca.gov | 1 |
| `security` | creativecommons.org | 1 |
| `security` | cwe.mitre.org | 1 |
| `security` | cyclonedx.org | 1 |
| `security` | developer.mozilla.org | 1 |
| `security` | developercertificate.org | 1 |
| `security` | doc.rust-lang.org | 1 |
| `security` | docs.aws.amazon.com | 1 |
| `security` | docs.semgrep.dev | 1 |
| `security` | ec.europa.eu | 1 |
| `security` | git-scm.com | 1 |
| `security` | guides.rubygems.org | 1 |
| `security` | infra.apache.org | 1 |
| `security` | law.lis.virginia.gov | 1 |
| `security` | modelcontextprotocol.io | 1 |
| `security` | oag.ca.gov | 1 |
| `security` | oeil.secure.europarl.europa.eu | 1 |
| `security` | openchainproject.org | 1 |
| `security` | opensource.org | 1 |
| `security` | pip.pypa.io | 1 |
| `security` | pkg.go.dev | 1 |
| `security` | pypi.org | 1 |
| `security` | requests.readthedocs.io | 1 |
| `security` | research.swtch.com | 1 |
| `security` | reuse.software | 1 |
| `security` | spdx.github.io | 1 |
| `security` | spdx.org | 1 |
| `security` | tanstack.com | 1 |
| `security` | www.aha.org | 1 |
| `security` | www.anthropic.com | 1 |
| `security` | www.cisa.gov | 1 |
| `security` | www.cnil.fr | 1 |
| `security` | www.copyright.gov | 1 |
| `security` | www.edpb.europa.eu | 1 |
| `security` | www.insideprivacy.com | 1 |
| `security` | www.mozilla.org | 1 |
| `security` | www.nist.gov | 1 |
| `security` | www.openssh.org | 1 |
| `security` | www.threatmodelingmanifesto.org | 1 |
| `security` | www.w3.org | 1 |
| `security` | yarnpkg.com | 1 |
| `testing` | arxiv.org | 10 |
| `testing` | playwright.dev | 9 |
| `testing` | code.claude.com | 8 |
| `testing` | raw.githubusercontent.com | 8 |
| `testing` | abseil.io | 4 |
| `testing` | gitlab.com | 4 |
| `testing` | pypi.org | 4 |
| `testing` | testing.googleblog.com | 4 |
| `testing` | docs.pytest.org | 3 |
| `testing` | github.blog | 3 |
| `testing` | grafana.com | 3 |
| `testing` | registry.npmjs.org | 3 |
| `testing` | api.nuget.org | 2 |
| `testing` | docs.kernelci.org | 2 |
| `testing` | eprints.whiterose.ac.uk | 2 |
| `testing` | martinfowler.com | 2 |
| `testing` | projectzero.google | 2 |
| `testing` | proxy.golang.org | 2 |
| `testing` | repo1.maven.org | 2 |
| `testing` | research.google.com | 2 |
| `testing` | www.anthropic.com | 2 |
| `testing` | www.microsoft.com | 2 |
| `testing` | argos-ci.com | 1 |
| `testing` | aws.amazon.com | 1 |
| `testing` | blitiri.com.ar | 1 |
| `testing` | codeql.github.com | 1 |
| `testing` | coverage.readthedocs.io | 1 |
| `testing` | crates.io | 1 |
| `testing` | developer.apple.com | 1 |
| `testing` | doc.qt.io | 1 |
| `testing` | docs.cypress.io | 1 |
| `testing` | docs.locust.io | 1 |
| `testing` | docs.pact.io | 1 |
| `testing` | docs.snyk.io | 1 |
| `testing` | factoryboy.readthedocs.io | 1 |
| `testing` | github.com | 1 |
| `testing` | go.dev | 1 |
| `testing` | growing-object-oriented-software.com | 1 |
| `testing` | gunicorn.org | 1 |
| `testing` | jestjs.io | 1 |
| `testing` | kentcdodds.com | 1 |
| `testing` | lava.readthedocs.io | 1 |
| `testing` | learn.microsoft.com | 1 |
| `testing` | man7.org | 1 |
| `testing` | nbomber.com | 1 |
| `testing` | open.qa | 1 |
| `testing` | pester.dev | 1 |
| `testing` | pkg.go.dev | 1 |
| `testing` | repo.packagist.org | 1 |
| `testing` | rubygems.org | 1 |
| `testing` | sre.google | 1 |
| `testing` | starlette.dev | 1 |
| `testing` | testcontainers.com | 1 |
| `testing` | users.cs.utah.edu | 1 |
| `testing` | wiki.postgresql.org | 1 |
| `testing` | www.brendangregg.com | 1 |
| `testing` | www.browserstack.com | 1 |
| `testing` | www.chromatic.com | 1 |
| `testing` | www.pantsbuild.org | 1 |
| `testing` | www.sqlite.org | 1 |
| `testing` | www.usenix.org | 1 |
| `user-experience` | learn.microsoft.com | 35 |
| `user-experience` | www.nngroup.com | 32 |
| `user-experience` | developer.apple.com | 21 |
| `user-experience` | developer.gnome.org | 18 |
| `user-experience` | raw.githubusercontent.com | 18 |
| `user-experience` | www.w3.org | 16 |
| `user-experience` | develop.kde.org | 11 |
| `user-experience` | registry.npmjs.org | 11 |
| `user-experience` | design-system.service.gov.uk | 10 |
| `user-experience` | doi.org | 8 |
| `user-experience` | pypi.org | 7 |
| `user-experience` | carbondesignsystem.com | 5 |
| `user-experience` | clig.dev | 5 |
| `user-experience` | doc.qt.io | 5 |
| `user-experience` | docs.sentry.io | 5 |
| `user-experience` | www.atlassian.com | 5 |
| `user-experience` | support.google.com | 4 |
| `user-experience` | www.gov.uk | 4 |
| `user-experience` | alistapart.com | 3 |
| `user-experience` | api.nuget.org | 3 |
| `user-experience` | arxiv.org | 3 |
| `user-experience` | developer.android.com | 3 |
| `user-experience` | docs.flathub.org | 3 |
| `user-experience` | docs.python.org | 3 |
| `user-experience` | primer.style | 3 |
| `user-experience` | rosap.ntl.bts.gov | 3 |
| `user-experience` | chernev.com | 2 |
| `user-experience` | code.visualstudio.com | 2 |
| `user-experience` | designsystem.digital.gov | 2 |
| `user-experience` | github.com | 2 |
| `user-experience` | glitchtip.com | 2 |
| `user-experience` | handbook.gnome.org | 2 |
| `user-experience` | m3.material.io | 2 |
| `user-experience` | measuringu.com | 2 |
| `user-experience` | playwright.dev | 2 |
| `user-experience` | release.gnome.org | 2 |
| `user-experience` | www.ag-grid.com | 2 |
| `user-experience` | www.freedesktop.org | 2 |
| `user-experience` | api.kde.org | 1 |
| `user-experience` | appium.github.io | 1 |
| `user-experience` | appium.io | 1 |
| `user-experience` | apps.gnome.org | 1 |
| `user-experience` | apps.kde.org | 1 |
| `user-experience` | baymard.com | 1 |
| `user-experience` | bib.dbvis.de | 1 |
| `user-experience` | bixense.com | 1 |
| `user-experience` | blog.jetbrains.com | 1 |
| `user-experience` | blogs.gnome.org | 1 |
| `user-experience` | blogs.windows.com | 1 |
| `user-experience` | community.kde.org | 1 |
| `user-experience` | develop.sentry.dev | 1 |
| `user-experience` | developer.mozilla.org | 1 |
| `user-experience` | developers.figma.com | 1 |
| `user-experience` | developers.google.com | 1 |
| `user-experience` | digital.ahrq.gov | 1 |
| `user-experience` | docs.github.com | 1 |
| `user-experience` | docs.gtk.org | 1 |
| `user-experience` | docs.kdenlive.org | 1 |
| `user-experience` | docs.readthedocs.com | 1 |
| `user-experience` | download.gnome.org | 1 |
| `user-experience` | download.nvaccess.org | 1 |
| `user-experience` | eur-lex.europa.eu | 1 |
| `user-experience` | fluent2.microsoft.design | 1 |
| `user-experience` | kde.org | 1 |
| `user-experience` | mortenhertzum.dk | 1 |
| `user-experience` | no-color.org | 1 |
| `user-experience` | proxy.golang.org | 1 |
| `user-experience` | pubs.opengroup.org | 1 |
| `user-experience` | pyinstaller.org | 1 |
| `user-experience` | react.dev | 1 |
| `user-experience` | research.google.com | 1 |
| `user-experience` | scheibehenne.com | 1 |
| `user-experience` | scholar7-dev.uprm.edu | 1 |
| `user-experience` | select-statistics.co.uk | 1 |
| `user-experience` | services.nvd.nist.gov | 1 |
| `user-experience` | speero.com | 1 |
| `user-experience` | storybook.js.org | 1 |
| `user-experience` | support.apple.com | 1 |
| `user-experience` | support.microsoft.com | 1 |
| `user-experience` | vispero.com | 1 |
| `user-experience` | www.access-board.gov | 1 |
| `user-experience` | www.bugsink.com | 1 |
| `user-experience` | www.colorado.edu | 1 |
| `user-experience` | www.cs.umd.edu | 1 |
| `user-experience` | www.edpb.europa.eu | 1 |
| `user-experience` | www.freedomscientific.com | 1 |
| `user-experience` | www.itl.nist.gov | 1 |
| `user-experience` | www.microsoft.com | 1 |
| `user-experience` | www.mozilla.org | 1 |
| `user-experience` | www.raillab.org | 1 |
| `user-experience` | www.raspberrypi.com | 1 |
| `user-experience` | www.samsung.com | 1 |
| `user-experience` | www.statsmodels.org | 1 |
| `user-experience` | www.tabulator.info | 1 |
| `user-experience` | www.viget.com | 1 |
| `visual-design` | www.w3.org | 26 |
| `visual-design` | raw.githubusercontent.com | 15 |
| `visual-design` | analysisfunction.civilservice.gov.uk | 12 |
| `visual-design` | learn.microsoft.com | 11 |
| `visual-design` | service-manual.ons.gov.uk | 9 |
| `visual-design` | eutils.ncbi.nlm.nih.gov | 8 |
| `visual-design` | registry.npmjs.org | 8 |
| `visual-design` | www.designtokens.org | 6 |
| `visual-design` | developer.mozilla.org | 4 |
| `visual-design` | pypi.org | 4 |
| `visual-design` | urbaninstitute.github.io | 4 |
| `visual-design` | www.highcharts.com | 4 |
| `visual-design` | www.nngroup.com | 4 |
| `visual-design` | developer.apple.com | 3 |
| `visual-design` | echarts.apache.org | 3 |
| `visual-design` | arxiv.org | 2 |
| `visual-design` | designsystem.digital.gov | 2 |
| `visual-design` | developer.gnome.org | 2 |
| `visual-design` | doc.qt.io | 2 |
| `visual-design` | gnome.pages.gitlab.gnome.org | 2 |
| `visual-design` | matplotlib.org | 2 |
| `visual-design` | openfontlicense.org | 2 |
| `visual-design` | vis.mit.edu | 2 |
| `visual-design` | www.datawrapper.de | 2 |
| `visual-design` | www.itl.nist.gov | 2 |
| `visual-design` | accessibilityinsights.io | 1 |
| `visual-design` | api.crossref.org | 1 |
| `visual-design` | bids.github.io | 1 |
| `visual-design` | develop.kde.org | 1 |
| `visual-design` | developer.chrome.com | 1 |
| `visual-design` | doi.org | 1 |
| `visual-design` | eur-lex.europa.eu | 1 |
| `visual-design` | faculty.washington.edu | 1 |
| `visual-design` | fluent2.microsoft.design | 1 |
| `visual-design` | graphics.cs.wisc.edu | 1 |
| `visual-design` | help.tableau.com | 1 |
| `visual-design` | idl.cs.washington.edu | 1 |
| `visual-design` | inria.hal.science | 1 |
| `visual-design` | journals.plos.org | 1 |
| `visual-design` | link.springer.com | 1 |
| `visual-design` | m2.material.io | 1 |
| `visual-design` | microsoft.design | 1 |
| `visual-design` | orca.gnome.org | 1 |
| `visual-design` | pdfa.org | 1 |
| `visual-design` | quarto.org | 1 |
| `visual-design` | recharts.github.io | 1 |
| `visual-design` | styledictionary.com | 1 |
| `visual-design` | support.apple.com | 1 |
| `visual-design` | support.microsoft.com | 1 |
| `visual-design` | vega.github.io | 1 |
| `visual-design` | w3c.github.io | 1 |
| `visual-design` | wave.webaim.org | 1 |
| `visual-design` | webaim.org | 1 |
| `visual-design` | www.ada.gov | 1 |
| `visual-design` | www.chartjs.org | 1 |
| `visual-design` | www.cs.au.dk | 1 |
| `visual-design` | www.etsi.org | 1 |
| `visual-design` | www.nature.com | 1 |
| `visual-design` | www.perceptualedge.com | 1 |
| `visual-design` | www.sciencedirect.com | 1 |
| `visual-design` | www.section508.gov | 1 |
| `visual-design` | www.washington.edu | 1 |
| `linux-gaming` | docs.bazzite.gg | 8 |
| `linux-gaming` | github.com | 5 |
| `linux-gaming` | raw.githubusercontent.com | 5 |
| `linux-gaming` | newreleases.io | 2 |
| `linux-gaming` | partner.steamgames.com | 2 |
| `linux-gaming` | docs.usebottles.com | 1 |
| `linux-gaming` | kernelnewbies.org | 1 |
| `linux-gaming` | lore.kernel.org | 1 |
| `optical-discs` | raw.githubusercontent.com | 38 |
| `optical-discs` | forum.makemkv.com | 7 |
| `optical-discs` | wiki.redump.info | 7 |
| `optical-discs` | cue.tools | 4 |
| `optical-discs` | forum.dbpoweramp.com | 4 |
| `optical-discs` | www.gnu.org | 4 |
| `optical-discs` | ffmpeg.org | 2 |
| `optical-discs` | manpages.debian.org | 2 |
| `optical-discs` | nvlpubs.nist.gov | 2 |
| `optical-discs` | resources.culturalheritage.org | 2 |
| `optical-discs` | www.copyright.gov | 2 |
| `optical-discs` | www.dbpoweramp.com | 2 |
| `optical-discs` | caselaw.nationalarchives.gov.uk | 1 |
| `optical-discs` | cdn.loc.gov | 1 |
| `optical-discs` | en.wikipedia.org | 1 |
| `optical-discs` | freemkv.org | 1 |
| `optical-discs` | github.com | 1 |
| `optical-discs` | handbrake.fr | 1 |
| `optical-discs` | hitachi-lg.com | 1 |
| `optical-discs` | jellyfin.org | 1 |
| `optical-discs` | learn.microsoft.com | 1 |
| `optical-discs` | musicbrainz.org | 1 |
| `optical-discs` | pioneer.jp | 1 |
| `optical-discs` | roozster.info | 1 |
| `optical-discs` | wiki.hydrogenaudio.org | 1 |
| `optical-discs` | www.13thmonkey.org | 1 |
| `optical-discs` | www.accuraterip.com | 1 |
| `optical-discs` | www.canada.ca | 1 |
| `optical-discs` | www.exactaudiocopy.de | 1 |
| `optical-discs` | www.law.cornell.edu | 1 |
| `optical-discs` | www.lne.fr | 1 |
| `optical-discs` | www.mail-archive.com | 1 |
| `optical-discs` | www.makemkv.com | 1 |
| `optical-discs` | www.stereonet.com | 1 |
| `optical-discs` | xiph.org | 1 |
