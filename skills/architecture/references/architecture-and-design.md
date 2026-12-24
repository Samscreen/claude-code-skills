# Architecture and design

Read this for choosing an architecture, a modular monolith or services, module boundaries,
decision records, C4, arc42 and diagrams as code, fitness functions, planning work for an AI
agent, contract tests, tolerant readers, expand and contract, and refactoring.

Where files go is `repo-structure`; an API's shape and versioning are `api-patterns`; Pact in a
test suite is `testing`'s testing-patterns; the agent loop is `agent-engineering`'s
agent-harness; old code is the planned `legacy-modernization`. The standard rules on one
deployable unit and the logic and I/O boundary (*The decisions inside the shape*), C4 views
(*Project shapes and layout*) and MADR (dimension 10); this module covers what it leaves.

## Rules

1. **Start as one deployable unit with enforced module boundaries;** split out a service only
   when something forces it, and record what did.
2. **Draw boundaries around the business's language, not technical layers,** and translate at
   each edge.
3. **Enforce a boundary with a check that fails the build,** not a diagram or a convention.
4. **Record each decision that's costly to reverse,** one per record; supersede, never edit.
5. **Describe the system in an existing notation,** generated where you can, at the levels a
   reader needs.
6. **Give an agent a short plan, a check that passes or fails, and one small step at a time;**
   a wrong plan is worse than none.
7. **Change a shared contract in steps both sides survive:** expand, migrate, contract.
8. **Refactor in small steps that keep behavior,** tests green after each, never in the commit
   that changes behavior.

### One unit or several

- **The default:** start with a monolith, and consider services only for a system too complex to
  manage as one, since they need automated deployment and monitoring (fact `ad-monolith`) and a
  team with the skills (fact `ad-ms-skills`). Tilkov argues the opposite: a monolith's parts
  couple tightly from the start (fact `ad-monolith`).
- **DORA measured coupling, not style:** teams that test and deploy independently do better,
  even on a mainframe (fact `ad-dora-coupling`).
- **The evidence is thin.** No controlled study comparing the two was found. The best number
  is a Google prototype on one 11-service demo app, up to 15 times lower latency (fact
  `ad-hotos`); Shopify's modular monolith is a report, and its boundaries are still incomplete
  (fact `ad-shopify`). Give the advice as judgment, never as a measured result.
- **What forces a split:** a part that must deploy, scale or fail alone, a separate team, or
  another owner of the data. Name it in the decision record.

### Boundaries and coupling

- **A bounded context** is one model with one language, its limits set explicitly in code,
  schemas and teams (fact `ad-ddd`). A word that means two things marks a boundary.
- **Keep the core small:** model in depth what sets the business apart; buy or simplify the
  rest. **Translate at the edge:** an isolating layer turns another system's model into yours.
- **A module exposes one interface;** nothing reaches into its internals or its tables.
- **Check it in CI:** Packwerk for Rails, import-linter for Python, ArchUnit for Java (fact
  `ad-boundary-tools`). This import-linter contract fails the build if either of two modules
  imports the other:

```toml
[tool.importlinter]
root_package = "shop"

[[tool.importlinter.contracts]]
name = "Orders and billing don't import each other"
type = "independence"
modules = ["shop.orders", "shop.billing"]
```

That's a fitness function: an objective check of an architectural quality, automated as far as
possible (fact `ad-fitness`). Others hold a latency budget or forbid import cycles.

### Decision records

- **One decision per record,** numbered, never renumbered, kept when reversed and marked
  superseded (fact `ad-nygard`).
- **MADR 4.0.0** adds considered options, consequences and *Confirmation*, how you'll check the
  decision holds (fact `ad-madr`): often a fitness function.
- **Write it when the choice is made,** with the options rejected and why.

### Describing an architecture

- **C4:** system context, containers, components and code, plus landscape, dynamic and
  deployment diagrams (fact `ad-c4`). Context and containers serve most readers; don't keep a
  code-level diagram, which an IDE generates.
- **arc42:** 12 sections, *Introduction and Goals* to *Glossary* (fact `ad-arc42`). Link to it
  and use its section names. Its template is CC BY-SA 4.0, and an adapted copy published outside
  your organization keeps that license: don't paste it into a repository under another.
- **Diagrams as code:** Structurizr's DSL draws every C4 view from one model; Structurizr Lite
  gets no more updates (fact `ad-structurizr`). GitHub renders Mermaid (fact
  `docs-github-diagrams`); PlantUML needs a renderer. Change the source with the code.

### Planning work for an agent

- **A plan helps weaker models most;** for stronger ones it mainly saves cost (fact
  `ad-plan-harness`).
- **A bad plan is worse than none,** and agents drift without reminders (fact `ad-plan-follow`).
  Keep it short, check it against the code, and restate it when work resumes.
- **Small batches amplify AI's benefit** (fact `ad-small-batches`); Anthropic's long-running
  agents worked one feature at a time.
- **A pass-or-fail check** lets an agent close its own loop; plan mode usually blocks edits
  until you approve, though a shell command can still change files (fact `ad-cc-plan`).
- **Spec-driven tools,** such as Spec Kit, Kiro and OpenSpec, write a spec, a plan and tasks
  (fact `ad-sdd-tools`). No controlled study of any was found, and Thoughtworks warns of specs
  that are hard to review. Try one on a real task before adopting it.

### Contracts between programs

- **Consumer-driven contracts:** each consumer records what it needs, and the provider verifies
  each. Pact stops a deploy only when the pipeline runs `can-i-deploy` and records deployments
  (fact `tp-pact`). It doesn't suit a public API, whose consumers can't be named; pending pacts
  keep a consumer's new need from failing the provider's build (fact `ad-pact-scope`).
- **Tolerant reader:** read the fields you use and ignore the rest; RFC 9413 warns that
  tolerating flaws harms interoperability over time (fact `ad-tolerant`). Ignore unknown fields;
  reject malformed data.
- **Expand and contract:** add the new form beside the old, move every reader and writer, then
  remove the old (fact `cicd-parallel-change`). In Protobuf, never reuse a field number (fact
  `api-protobuf`).

### Refactoring

- **A change to structure that keeps observable behavior,** in small steps (fact
  `ad-refactoring`). An IDE's rename, extract and move beat edits by hand.
- **Fowler's online catalog has each refactoring's name and sketch;** the mechanics and examples
  need the book.

## Mistakes

- **Microservices by default,** before deployment and monitoring are automated.
- **A modular monolith with no boundary check,** eroding one import at a time.
- **Layer folders as the only boundaries:** every change then touches every layer.
- **The whole feature in one prompt,** or a long plan an agent follows unchecked.
- **Pact for a public API,** whose consumers can't be named.
- **A refactor and a behavior change in one commit.**

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Several deployable units | A recorded reason for each | `GAP` | Record what forced each, or merge (rule 1) |
| Module boundaries unchecked | A boundary checker in CI | `GAP` | Add a contract that fails the build (rule 3) |
| Decisions edited in place | The decision record's history | `DRIFT` | Supersede instead (rule 4) |
| Diagram out of date | Its names against the code | `DRIFT` | Generate it, or delete it (rule 5) |
| Contract tests can't stop a deploy | `can-i-deploy` and `record-deployment` | `GAP` | Add both (rule 7) |
| A breaking change in one step | Renamed or removed fields, columns, endpoints | `BLOCKER` | Expand, migrate, contract (rule 7) |

## Why

### One unit first, with checked boundaries

- **The reason:** a split is hard to undo once deployment, monitoring and habits grow around it,
  and a boundary only a diagram holds erodes. **Cost:** a checker to keep, and translation at
  each edge. **Choose differently:** when a separate team, data owner or scaling need exists now.

### Records, notation and generated diagrams

- **The reason:** the next maintainer needs why, and a generated diagram can't drift.
  **Cost:** a record per decision, a model to keep.

### Short plans and small checks

- **The reason:** plans help weaker models, hurt when wrong, and drift without reminders.
  **Cost:** more turns. **Choose differently:** a strong model on a small task may need none.

### Expand and contract, and small refactoring steps

- **The reason:** two programs never deploy at the same instant, and a step that keeps the tests
  green can't hide a behavior change. **Cost:** a transition period to clean up, more commits.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-03.
Quotes from a PDF were checked by hand.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ad-monolith` | Fowler: monolith first; Tilkov: not | [Fowler](https://martinfowler.com/bliki/MonolithFirst.html), [Fowler](https://martinfowler.com/bliki/MicroservicePremium.html), [Tilkov](https://martinfowler.com/articles/dont-start-monolith.html) | "shouldn't start a new project with microservices" and "too complex to manage as a monolith" and "automated deployment, monitoring" and "exactly the wrong thing to do" | 2026-12-03 | 2027-12-03 |
| `ad-ms-skills` | Microsoft: check the team's skills | [Azure](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices) | "has the skills and experience to be successful" | 2026-12-03 | 2027-06-03 |
| `ad-dora-coupling` | DORA: independence, not technology | [DORA](https://dora.dev/capabilities/loosely-coupled-teams/) | "possible to achieve these outcomes with mainframe technologies" | 2026-12-03 | 2027-06-03 |
| `ad-hotos` | A prototype, one demo app (PDF) | [HotOS '23](https://pages.cs.wisc.edu/~rgrandl/papers/ms.pdf) | "reduces application latency by up to 15×" and "The application has eleven microservices" | 2026-12-03 | 2027-12-03 |
| `ad-shopify` | Shopify's boundaries are incomplete | [Shopify](https://shopify.engineering/shopify-monolith) | "almost no component has a complete, strong boundary yet" | 2026-12-03 | 2027-12-03 |
| `ad-boundary-tools` | Boundary checkers | [Packwerk](https://raw.githubusercontent.com/Shopify/packwerk/main/README.md), [import-linter](https://pypi.org/pypi/import-linter/json), [ArchUnit](https://www.archunit.org/) | "enforce boundaries" and "Lint your Python architecture" and "check dependencies between packages" | 2026-12-03 | 2027-06-03 |
| `ad-ddd` | Evans: contexts, a small core, translation (PDF) | [DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) | "Explicitly define the context within which a model applies." and "Make the core small." and "create an isolating layer" | 2026-12-03 | 2027-12-03 |
| `ad-fitness` | Fitness functions, automated where possible | [Ford et al.](https://evolutionaryarchitecture.com/) | "with as much automation as possible" | 2026-12-03 | 2027-12-03 |
| `ad-nygard` | Numbers kept; reversals superseded | [Nygard](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | "Numbers will not be reused." and "mark it as superseded" | 2026-12-03 | 2027-12-03 |
| `ad-madr` | MADR 4.0.0; Confirmation | [MADR](https://adr.github.io/madr/) | "2024-09-17: Release of MADR 4.0.0." and "can/will be confirmed" | 2026-12-03 | 2027-06-03 |
| `ad-c4` | C4's diagrams; no lasting code level | [C4](https://c4model.com/), [C4](https://c4model.com/diagrams/code) | "containers, components, and code" and "system landscape, dynamic, and deployment" and "No, particularly for long-lived documentation" | 2026-12-03 | 2027-06-03 |
| `ad-arc42` | 12 sections; CC BY-SA | [arc42](https://arc42.org/overview), [arc42](https://arc42.org/license) | "Twelve sections" and "Attribution-ShareAlike 4.0 International License" and "available outside your organization" | 2026-12-03 | 2027-06-03 |
| `ad-structurizr` | Lite retired | [Lite](https://raw.githubusercontent.com/structurizr/lite/main/README.md) | "Structurizr Lite will not receive any further updates" | 2026-12-03 | 2027-03-03 |
| `ad-plan-harness` | Planning helps weak models | [arXiv:2609.20804](https://arxiv.org/abs/2609.20804) | "an accuracy scaffold for weaker models to a cost saver for stronger models" | 2026-12-03 | 2027-06-03 |
| `ad-plan-follow` | A bad plan hurts | [arXiv:2604.12147](https://arxiv.org/abs/2604.12147) | "A subpar plan hurts performance even more than no plan at all." and "periodic plan reminders" | 2026-12-03 | 2027-06-03 |
| `ad-small-batches` | Small batches; one feature | [DORA](https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model), [Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | "especially powerful in an AI-assisted environment" and "work on only one feature at a time" | 2026-12-03 | 2027-06-03 |
| `ad-cc-plan` | A check; plan mode | [Claude Code](https://code.claude.com/docs/en/best-practices), [Claude Code](https://code.claude.com/docs/en/permission-modes) | "comes back pass or fail" and "usually blocked until you approve" and "runs during planning can change your files" | 2026-12-24 | 2027-03-24 |
| `ad-sdd-tools` | Spec-driven tools; Thoughtworks' caution | [Spec Kit](https://raw.githubusercontent.com/github/spec-kit/main/README.md), [Kiro](https://kiro.dev/docs/specs/), [OpenSpec](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/README.md), [Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development) | "a plan, tasks, and working code" and "trackable tasks" and "specs, design, and tasks" and "hard to review" | 2026-12-03 | 2027-03-03 |
| `ad-pact-scope` | Not for public APIs; pending pacts | [Pact](https://docs.pact.io/getting_started/what_is_pact_good_for), [Pact](https://docs.pact.io/pact_broker/advanced_topics/pending_pacts) | "cannot be individually identified" and "previously supported pact" | 2026-12-03 | 2027-06-03 |
| `ad-tolerant` | Tolerant reader; RFC 9413 | [Fowler](https://martinfowler.com/bliki/TolerantReader.html), [RFC 9413](https://www.rfc-editor.org/rfc/rfc9413.html) | "ignore anything you don't" and "can negatively affect interoperability over time" | 2026-12-03 | 2027-12-03 |
| `ad-refactoring` | Definition; the full catalog needs the book | [Fowler](https://martinfowler.com/bliki/DefinitionOfRefactoring.html), [Fowler](https://martinfowler.com/articles/access-refactoring-web-edition.html) | "without changing its observable behavior" and "If you have a copy of the second edition" | 2026-12-03 | 2027-12-03 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [C4 model](https://c4model.com/), Simon Brown; [DDD Reference](https://www.domainlanguage.com/ddd/reference/), Eric Evans | Diagrams; bounded contexts | CC BY 4.0: our own words, short quotes |
| [arc42](https://arc42.org/license) | Section names | CC BY-SA 4.0: names and a link, nothing adapted |
| martinfowler.com | Monolith first, Tilkov, tolerant reader, refactoring | © Martin Fowler: brief quotes only |
| Tools' docs, DORA, Microsoft, Shopify, Anthropic, RFC 9413, papers | Tools, evidence | Short quotes |
| Research R19 and R19b | Leads, each checked again at its source | Our own |
