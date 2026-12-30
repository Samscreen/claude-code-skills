---
name: architecture
description: "Layout, design and APIs: where files go, monorepos, tools sharing data, a spreadsheet made a tool, boundaries, decision records, C4, plans, refactoring, legacy systems; REST, gRPC, OAuth. Read before designing code or an API, or a question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Architecture

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How a codebase is arranged so the next person can find things and change them: its layout, where
each kind of file goes, when to split or merge repositories, the APIs its parts and other programs
call, its design (boundaries, decisions, diagrams, plans and refactoring), how several programs of
one organization fit together, and how a request becomes a tool people use. The standard rules on a
repository's root files and layouts by project shape (*Project shapes and layout*); this skill cites
it and covers the choices it leaves. What a legacy language does is `coding`'s `legacy-languages`.

## What applies to every module

1. **Follow the ecosystem's own layout first,** and the standard's for the project's shape;
   invent structure only where neither decides.
2. **Name things for what they are,** in the ecosystem's case convention, and keep names
   stable once others depend on them.
3. **Move files in a commit of their own,** with `git mv`, so history follows them.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`repo-structure`](references/repo-structure.md) | Layouts by project type and ecosystem, where tests and each kind of file go, feature or layer folders, naming files and folders, monorepo or several repositories, and moving files without losing history |
| [`api-patterns`](references/api-patterns.md) | Designing or reviewing an API: resource names, idempotency and QUERY, status codes, pagination, versioning, long-running operations, ETags, rate limits, webhooks, OpenAPI, AsyncAPI, GraphQL, gRPC, OAuth and JWTs, and changing a contract two programs share |
| [`architecture-and-design`](references/architecture-and-design.md) | Choosing an architecture, a modular monolith or services, module boundaries and checks that enforce them, decision records, C4, arc42 and diagrams as code, planning work for an AI agent, contract tests, expand and contract, and refactoring |
| [`legacy-modernization`](references/legacy-modernization.md) | Old code nobody understands: tests that pin what it does, retire, keep, wrap, upgrade or rewrite, the strangler fig, running old and new side by side, cutting over and rolling back, and judging a tool or model that translates code |
| [`tool-families`](references/tool-families.md) | Several programs of one organization: a map of who owns which data, one tool reading another's, the same list typed twice, one look and one date form across them, whether to make a shared repository, what to check before starting a new tool, and lining up the ones that exist |
| [`from-request-to-tool`](references/from-request-to-tool.md) | Turning a request or an old spreadsheet into a small tool: finding hidden rules in formulas, notes and colors, whether to build at all, estimating, a first version, proving old and new numbers match, running both, switching over, and a tool nobody uses |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
