# Verification: R19b (2026-12-03)

Checked by the receiving session on 2026-12-03. R19b changes no shipped file: it is the
research for the planned `architecture-and-design`, whose facts are checked again when it's
built. Its primary claims were spot-checked now. Quotes it marks "(fetch)" came through a
summarizing tool and are checked character for character before a module uses them. The
archived states of Structurizr Lite and Service Weaver couldn't be checked from this session,
which can't read those GitHub repositories, so the module checks them while it's built.

| Claim | Status | Checked against |
|---|---|---|
| AWS reorganized the Well-Architected Framework into Cloud Foundations and Cloud Workloads on 2026-11-16, keeping six pillars | verified | [AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/announcing-updates-to-the-aws-well-architected-framework-3/) |
| The arc42 template is licensed CC BY-SA 4.0 | verified | [arc42 `LICENSE.txt`](https://raw.githubusercontent.com/arc42/arc42-template/master/LICENSE.txt) |
| Mermaid's newest release is 12.4.1, with 13.0 in alpha | verified | [npm registry](https://registry.npmjs.org/mermaid) |
| RFC 9413, "Maintaining Robust Protocols", was published in June 2023 | verified | [RFC 9413](https://www.rfc-editor.org/rfc/rfc9413.txt) |
| Structurizr Lite was archived on 2026-02-04; Service Weaver on 2026-03-04 | unverifiable here: this session can't read those repositories | GitHub |
| Everything else | not yet checked | checked when the module is built (`research/README.md`) |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R19b · FORM: research-result v1
Save as: R19b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

# R19b: architecture, planning and contracts (follow-up to R19)

Researched 2026-12-03 (UTC). Every source below was read on 2026-12-03 unless another date is
given; a source's own date is given where it has one. Items R19 settled (OpenAPI 3.2.1,
AsyncAPI 3.1.0, RFC 9700's PKCE and grant rules, RFC 10017, RFC 10008, the RateLimit and
Idempotency-Key drafts, MADR 4.0.0, Spec Kit 1.4.7) are not repeated. Quotes taken from a PDF or
HTML file with `pdftotext` or `curl` are exact; quotes marked "(fetch)" came through a
summarizing fetch tool and should be re-checked character for character before they're pasted
into a module.

## 1. Summary

- **Modular monolith first is the most-cited default, but the evidence is guidance and case
  studies, not controlled studies.** Fowler (2015): "you shouldn't start a new project with
  microservices"; the opposing view (Tilkov, 2015, on the same site) is still live, so record it
  as contested. DORA says the architecture *type* doesn't predict delivery performance; loose
  coupling and independent test and deploy do.
- **The best measured number is a prototype, not a production study:** Google's HotOS 2023 paper
  reports "up to 15×" lower latency and "up to 9×" lower cost for a logical monolith on one demo
  app (Online Boutique, 11 microservices). Its framework, Service Weaver, went into maintenance
  on 2024-12-05 and its repository was archived on 2026-03-04.
- **DDD for a small team is the strategic half:** bounded contexts, a ubiquitous language within
  each, and a small core domain. Evans' DDD Reference (CC BY 4.0) says "Make the core small" and
  tells you to factor out generic subdomains and give them lower priority.
- **C4 has four core diagrams plus three supporting ones** (system landscape, dynamic,
  deployment); c4model.com calls the code level "very much an optional level of detail" and
  doesn't recommend it for long-lived docs. Site and examples are CC BY 4.0.
- **arc42 has 12 sections, but its template is CC BY-SA 4.0, not "free to use" without
  conditions:** an adapted template published outside your organization must stay CC BY-SA 4.0.
  Templates are now date-versioned (latest 2026.11.28).
- **Structurizr Lite is retired:** archived 2026-02-04 with "please migrate to the new consolidated
  tooling"; the consolidated `structurizr/structurizr` is at application v2026.10.26 (library
  6.2.4), Apache-2.0, but its prebuilt server binaries need a paid licence.
- **Diagram-as-code versions:** Mermaid 12.4.1 (2026-12-01, MIT; 13.0.0 is in alpha), PlantUML
  v1.2026.10 (released 11 Nov 2026, shipped in GPL, LGPL, Apache, EPL, MIT and BSD builds).
- **Planning helps agents conditionally, with measured caveats (2026):** an ablation on four models
  found planning raised success by 11.6 percentage points for a weaker model but mainly cut cost
  (about 30%) at a small accuracy loss for stronger ones; a 21,120-trajectory SWE-agent study
  found "a subpar plan hurts performance even more than no plan at all".
- **Small verifiable steps have the strongest support:** DORA 2025 lists working in small batches as
  one of seven capabilities that amplify AI's benefit; Anthropic's long-running-agent harness
  needed "work on only one feature at a time"; Claude Code's docs say to give the agent a check
  that "comes back pass or fail".
- **Spec-driven tools besides Spec Kit:** Kiro (AWS, proprietary; IDE 1.6.32, 2026-12-02), OpenSpec
  (MIT, 2.3.0, 2026-12-02), BMAD Method (MIT, 7.1.0, 2026-11-30), Tessl CLI (0.127.0,
  2026-12-03, own licence). No controlled study of any of them was found; Thoughtworks put SDD in
  Assess (Nov 2025) and warned of "lengthy spec files that are hard to review".
- **Pact:** Pact JS 17.1.4, Pact JVM 4.7.7, pact-python 4.2.0, Pact Broker gem 2.125.0
  (2026-11-24); the specification's latest version is V4. Pact catches a breaking change before
  deployment only when pipelines run `can-i-deploy` and `record-deployment`; Pact's own docs say
  it isn't for public APIs whose consumers "cannot be individually identified".
- **Postel's law, the tolerant reader's root, is now qualified by RFC 9413 (June 2023):**
  liberal acceptance "can negatively affect interoperability over time" without active
  maintenance.
- **Expand and contract** (Parallel Change, Sato 2014; the database "transition phase", Sadalage
  and Fowler 2016) is the standard in-place change; Protobuf adds "Never re-use a tag number".
- **Differential property tests are the most common high-leverage PBT pattern in practice:**
  17 of 30 interviewed Jane Street PBT users wrote them (ICSE 2024).
- **Corrections that matter most:** Fowler's online refactoring catalogue holds only sketches;
  mechanics and examples need the paid book's web edition. Google AIP-160 filters give `OR`
  higher precedence than `AND`, the opposite of Microsoft's Azure guidelines. AWS restructured
  its Well-Architected Framework on 2026-11-16 (still six pillars).

## 2. Corrections

| # | What we believed | Status and right fact | Source |
|---|---|---|---|
| C1 | "A modular monolith is the better default than microservices for a small team, and services are split out only when a module needs to scale or deploy on its own." | **Mostly right, but contested and differently motivated.** The most-cited guidance agrees on the default (Fowler, "Monolith First", 2015-06-03), but its trigger is complexity and prerequisites, not just scaling: "don't even consider microservices unless you have a system that's too complex to manage as a monolith" (2015-05-13), and you need rapid provisioning, basic monitoring and rapid deployment first (2014-08-28). Tilkov (2015-06-09) argues the opposite. DORA says type matters less than coupling. | https://martinfowler.com/bliki/MonolithFirst.html; https://martinfowler.com/bliki/MicroservicePremium.html; https://martinfowler.com/bliki/MicroservicePrerequisites.html; https://martinfowler.com/articles/dont-start-monolith.html; https://dora.dev/capabilities/loosely-coupled-teams/ |
| C2 | "The C4 model has four levels … arc42 is a 12-section template; both are free to use." | **Levels and sections right; "free to use" needs qualifying.** C4: four levels plus "An additional set of supporting diagrams" (system landscape, dynamic, deployment), CC BY 4.0. arc42: "The template is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License" (fetch); an adapted template you publish must keep CC BY-SA, which an Apache-2.0 repository can't relicense. | https://c4model.com/; https://arc42.org/license |
| C3 | "Fitness functions … are automated checks that keep an architecture's chosen qualities from eroding." | **Narrower than the source.** The book's definition is "any mechanism that provides an objective integrity assessment of some architectural characteristic(s)" (quoted by InfoQ, secondary); the book's own site asks for "as much automation as possible" (fetch), which implies some aren't automated. Secondary write-ups report the book classifying them as automated or manual, atomic or holistic, triggered or continual; the primary chapter returned 403, so that classification is unverified here. | https://evolutionaryarchitecture.com/; https://www.infoq.com/articles/fitness-functions-architecture/ (secondary, 2025-04-14) |
| C4 | "AWS's Well-Architected Framework has six pillars, including sustainability; Azure's has five." | **Right, but out of date on AWS's shape.** AWS still has six pillars, and on 2026-11-16 reorganized the framework into "Well-Architected Cloud Foundations and Well-Architected Cloud Workloads", consolidated the six pillar whitepapers into one document, and retired best practices on "business strategy, people, and organizational processes". Azure: five pillars (page dated 2025-01-22). Google Cloud also has six pillars, including sustainability, plus AI and ML and financial-services perspectives. | https://aws.amazon.com/blogs/architecture/announcing-updates-to-the-aws-well-architected-framework-3/; https://docs.aws.amazon.com/wellarchitected/latest/framework/release-notes.html; https://learn.microsoft.com/en-us/azure/well-architected/pillars; https://docs.cloud.google.com/architecture/framework |
| C5 | "Consumer-driven contract testing with Pact catches breaking API changes before deployment." | **Right only with conditions.** It does so when each pipeline runs `can-i-deploy` against an environment and records deployments with `record-deployment`; Pact isn't for APIs whose consumers "cannot be individually identified (eg. public APIs)", pass-through APIs, or the provider's functional testing (fetch). | https://docs.pact.io/pact_broker/can_i_deploy; https://docs.pact.io/getting_started/what_is_pact_good_for |
| C6 | "Fowler's refactoring catalogue is free online, and a refactoring changes structure without changing behavior, under tests." | **First half wrong, second half right.** The free catalogue (about 66 entries) has the sketch, aliases and inverse for each; motivation, mechanics and examples are in the web edition, which needs the 2nd edition: "If you have a copy of the second edition of Refactoring, either physical or electronic, you can access the web edition" (fetch, 2018-11-21). The definition is right: "without changing its observable behavior" (2004-09-01). | https://refactoring.com/catalog/; https://refactoring.com/catalog/extractFunction.html; https://martinfowler.com/articles/access-refactoring-web-edition.html; https://martinfowler.com/bliki/DefinitionOfRefactoring.html |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Fowler: start with a monolith | Monolith first | https://martinfowler.com/bliki/MonolithFirst.html | "you shouldn't start a new project with microservices" (fetch) | 2015-06-03 |
| F2 | Fowler: microservice premium | Only when too complex for a monolith | https://martinfowler.com/bliki/MicroservicePremium.html | "don't even consider microservices unless you have a system that's too complex to manage as a monolith" (fetch) | 2015-05-13 |
| F3 | Counter-view on the same site | Don't start with a monolith | https://martinfowler.com/articles/dont-start-monolith.html | "I'm firmly convinced that starting with a monolith is usually exactly the wrong thing to do." (fetch) | 2015-06-09 |
| F4 | Google HotOS logical-monolith result | Up to 15× latency, 9× cost | https://pages.cs.wisc.edu/~rgrandl/papers/ms.pdf (doi 10.1145/3593856.3595909) | "Our prototype implementation reduces application latency by up to 15× and reduces cost by up to 9× compared to the status quo." | HotOS '23, 2023-06-22 |
| F5 | HotOS evaluation subject | Online Boutique, 11 microservices, ported to Go | same | "The application has eleven microservices and uses gRPC [18] and Kubernetes [25] to deploy on the cloud." | 2023-06 |
| F6 | Service Weaver status | Maintenance from 2024-12-05; archived 2026-03-04 | https://github.com/ServiceWeaver/weaver | "effective December 5, 2024, we will transition Service Weaver into maintenance mode." (fetch); banner "archived by the owner on Mar 4, 2026" | 2026-03-04 |
| F7 | Shopify modular monolith, 2020 review | Stands by it; 2.8 M lines of Ruby | https://shopify.engineering/shopify-monolith | "We generally stand by the original ideas as described in Deconstructing the Monolith" (fetch) | 2020-09-16 |
| F8 | DORA on architecture type | Technology isn't the predictor | https://dora.dev/capabilities/loosely-coupled-teams/ | "It's possible to achieve these outcomes with mainframe technologies. It's also possible to fail to achieve them even when using the latest, most trendy technologies." (fetch) | updated 2025-10-20 |
| F9 | Microsoft: microservice skill-set challenge | Evaluate team skills | https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices | "Microservices are highly distributed systems. Carefully evaluate whether the team has the skills and experience to be successful." | ms.date 2025-06-30 |
| F10 | Clean Architecture dependency rule | Dependencies point inward | https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html | "source code dependencies can only point inwards" (fetch) | 2012-08-13 |
| F11 | Clean Architecture's circles are not fixed | Four is not a rule | same | "There's no rule that says you must always have just these four." (fetch) | 2012-08-13 |
| F12 | Hexagonal architecture intent | Driven equally by users, programs, tests | https://alistair.cockburn.us/hexagonal-architecture/ | "Allow an application to equally be driven by users, programs, automated test or batch scripts" (fetch) | 2005-09-04 |
| F13 | DDD: ubiquitous language | One language per bounded context | https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf | "Use the model as the backbone of a language. Commit the team to exercising that language relentlessly in all communication within the team and in the code." | 2015-03 |
| F14 | DDD: core domain | Make the core small | same | "Boil the model down. Define a core domain and provide a means of easily distinguishing it from the mass of supporting model and code." | 2015-03 |
| F15 | DDD Reference licence | CC BY 4.0 | https://www.domainlanguage.com/ddd/reference/ | "licensed under a Creative Commons Attribution 4.0 International License" (fetch) | read 2026-12-03 |
| F16 | Bounded context | Central DDD pattern | https://martinfowler.com/bliki/BoundedContext.html | "Bounded Context is a central pattern in Domain-Driven Design." (fetch) | 2014-01-15 |
| F17 | C4 levels | Context, containers, components, code | https://c4model.com/ | "system context, containers, components, and code" (fetch) | read 2026-12-03 |
| F18 | C4 code level | Optional | https://c4model.com/diagrams/code | "This is very much an optional level of detail and is often available on-demand from tooling such as IDEs." (fetch) | read 2026-12-03 |
| F19 | C4 licence | CC BY 4.0 | https://c4model.com/ | "licensed under a Creative Commons Attribution 4.0 International License" (fetch) | read 2026-12-03 |
| F20 | arc42 sections | 12 | https://arc42.org/overview | Sections 1–12 from "Introduction & Goals" to "Glossary" (fetch, list) | read 2026-12-03 |
| F21 | arc42 licence | CC BY-SA 4.0 | https://arc42.org/license | "The template is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License." (fetch) | read 2026-12-03 |
| F22 | arc42 template latest release | 2026.11.28 | https://github.com/arc42/arc42-template/releases | release "2026.11.28" marked Latest (fetch) | 2026-11-28 |
| F23 | Nygard ADR: superseded decisions kept | Keep, mark superseded | https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions | "If a decision is reversed, we will keep the old one around, but mark it as superseded." (fetch) | 2011-11-15 |
| F24 | ADR definition (adr.github.io) | One decision per record | https://adr.github.io/ | "captures a single AD and its rationale" (fetch) | read 2026-12-03 |
| F25 | Structurizr Lite | Archived; migrate | https://github.com/structurizr/lite | "Structurizr Lite will not receive any further updates - please migrate to the new consolidated tooling." (fetch); archived "Feb 4, 2026" | 2026-02-04 |
| F26 | Structurizr current | App v2026.10.26, library v6.2.4 | https://github.com/structurizr/structurizr/releases | release list (fetch) | 2026-10-26 |
| F27 | Structurizr server licence | Prebuilt server needs licence | https://docs.structurizr.com/ | "requires a license when using it via our prebuilt binaries" (fetch) | read 2026-12-03 |
| F28 | Mermaid latest | 12.4.1, MIT | https://registry.npmjs.org/mermaid | `"latest": "12.4.1"`, published `2026-12-01T15:51:37Z`; `"v13-alpha": "13.0.0-alpha.4"` | 2026-12-01 |
| F29 | PlantUML latest | v1.2026.10 | https://github.com/plantuml/plantuml/releases | release "v1.2026.10" (fetch), 11 Nov; licence builds GPL, LGPL, ASL, EPL, MIT, BSD | 2026-11-11 |
| F30 | Planning ablation, weaker model | +11.6 pp SWE-Bench | https://arxiv.org/abs/2609.20804 | "For Nemotron-3 30B, planning increases success rate by 11.6 percentage points on SWE-Bench and 4.5 points on Terminal-Bench, at higher cost on both benchmarks." | 2026-09-17 |
| F31 | Planning ablation, stronger models | ~30% and 32% cheaper, −2.0 and −0.4 pp | same | "On SWE-Bench, their costs fall by approximately 30% and 32%, respectively, while success rates decrease by 2.0 and 0.4 percentage points" | 2026-09-17 |
| F32 | Plan following | Bad plan worse than none | https://arxiv.org/abs/2604.12147 | "A subpar plan hurts performance even more than no plan at all." | v1 2026-04-13, v3 2026-08-07 |
| F33 | Self-planning code generation | Up to 25.4% relative pass@1 | https://arxiv.org/abs/2303.06689 | "achieves a relative improvement of up to 25.4% in Pass@1 compared to direct code generation" (fetch) | TOSEM; v5 2025-10-20 |
| F34 | PlanSearch | pass@200 77.0% vs 60.6% | https://arxiv.org/abs/2409.03733 | "Using PlanSearch on top of Claude 3.5 Sonnet achieves a state-of-the-art pass@200 of 77.0% on LiveCodeBench" (fetch) | 2024-09-05 |
| F35 | Agentless | 32.00% SWE-bench Lite at $0.70 | https://arxiv.org/abs/2407.01489 | "both the highest performance (32.00%, 96 correct fixes) and low cost ($0.70)" (fetch) | 2024-07-01 |
| F36 | DORA 2025 small batches | Amplifies AI's effect | https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model | "This practice amplifies the positive influence of AI on product performance and reduces friction for development teams." (fetch) | 2025-09-23 |
| F37 | Anthropic harness: one feature at a time | Counter one-shotting | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | "work on only one feature at a time" (fetch) | 2025-11-26 |
| F38 | Claude Code: give a check | Pass or fail | https://code.claude.com/docs/en/best-practices | "Give Claude something it can run that comes back pass or fail." | read 2026-12-03 |
| F39 | Claude Code plan mode | No edits until approved | https://code.claude.com/docs/en/common-workflows.md | "Claude reads files and proposes a plan but makes no edits until you approve." | read 2026-12-03 |
| F40 | METR 2025 RCT | 19% slower | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | developers "take 19% longer" (fetch); page now says "These results are out of date." | 2025-07-10 |
| F41 | METR 2026 update | −4% (CI −15% to +9%), unreliable | https://metr.org/blog/2026-02-24-uplift-update/ | "Among newly-recruited developers the estimated speedup is -4%, with a confidence interval between -15% and +9%." (fetch) | 2026-02-24 |
| F42 | SDD on the Thoughtworks Radar | Assess | https://www.thoughtworks.com/radar/techniques/spec-driven-development | "some generate lengthy spec files that are hard to review" (fetch) | 2025-11-05 |
| F43 | Kiro spec files | requirements.md, design.md, tasks.md | https://kiro.dev/docs/specs/ | tasks.md "Provides a detailed implementation plan with discrete, trackable tasks." (fetch) | page updated 2026-11-15 |
| F44 | Kiro latest | IDE 1.6.32, CLI 3.8.1 | https://kiro.dev/changelog/ | changelog (fetch) | 2026-12-02 |
| F45 | OpenSpec latest | 2.3.0, MIT | https://registry.npmjs.org/@fission-ai/openspec | `"latest": "2.3.0"`, `2026-12-02T23:50:10Z` | 2026-12-02 |
| F46 | BMAD Method latest | 7.1.0, MIT | https://registry.npmjs.org/bmad-method | `"latest": "7.1.0"`, `2026-11-30T06:37:27Z` | 2026-11-30 |
| F47 | Tessl CLI latest | 0.127.0 | https://registry.npmjs.org/@tessl/cli | `"latest": "0.127.0"`, licence "SEE LICENSE.md" | 2026-12-03 |
| F48 | Pact JS | 17.1.4, MIT | https://registry.npmjs.org/@pact-foundation/pact | `"latest": "17.1.4"`, `2026-09-07T07:08:49Z` | 2026-09-07 |
| F49 | Pact JVM | 4.7.7 | https://repo1.maven.org/maven2/au/com/dius/pact/consumer/maven-metadata.xml | `<release>4.7.7</release>`, lastUpdated 20261103 | 2026-11-03 |
| F50 | pact-python | 4.2.0, MIT | https://pypi.org/pypi/pact-python/json | version 4.2.0 uploaded `2026-10-23T01:20:24` | 2026-10-23 |
| F51 | Pact Broker | gem 2.125.0, MIT; Docker image 3.2.0 with broker 2.124.0 | https://rubygems.org/api/v1/gems/pact_broker.json; https://hub.docker.com/r/pactfoundation/pact-broker | `"version":"2.125.0"`; tag `3.2.0-pactbroker2.124.0-debian` | 2026-11-24 / 2026-11-19 |
| F52 | Pact rust core (FFI) | 0.5.14 | https://crates.io/api/v1/crates/pact_ffi | max_stable_version 0.5.14 | 2026-12-02 |
| F53 | Pact specification versions | V1, V1.1, V2, V3, V4 | https://github.com/pact-foundation/pact-specification | V4: "Adds lots of new features, see RFC #71 for details." (fetch) | read 2026-12-03 |
| F54 | can-i-deploy syntax | `--to-environment` | https://docs.pact.io/pact_broker/can_i_deploy | `pact-broker can-i-deploy --pacticipant PACTICIPANT --version VERSION --to-environment ENVIRONMENT` (fetch) | read 2026-12-03 |
| F55 | Pact not for public APIs | Consumers must be identifiable | https://docs.pact.io/getting_started/what_is_pact_good_for | "Testing APIs where the consumers cannot be individually identified (eg. public APIs)." (fetch) | read 2026-12-03 |
| F56 | Pending pacts | New expectations don't break provider builds | https://docs.pact.io/pact_broker/advanced_topics/pending_pacts | build "only fails when a breaking change causes a previously supported pact to fail verification." (fetch) | read 2026-12-03 |
| F57 | Tolerant Reader | Read only what you need | https://martinfowler.com/bliki/TolerantReader.html | "be as tolerant as possible when reading data from a service" (fetch) | 2011-05-09 |
| F58 | RFC 9413 on the robustness principle | Liberal acceptance can harm interop | https://www.rfc-editor.org/rfc/rfc9413.html | "While some interpretations help ensure the health of the Internet, others can negatively affect interoperability over time." (fetch) | 2023-06 |
| F59 | Parallel Change | Expand, migrate, contract | https://martinfowler.com/bliki/ParallelChange.html | "a pattern to implement backward-incompatible changes to an interface in a safe manner" (fetch) | 2014-05-13 |
| F60 | Database transition phase | Old and new coexist | https://martinfowler.com/articles/evodb.html | "transition phase is a period of time when the database supports both the old access pattern and the new ones simultaneously." (fetch) | 2016-05 |
| F61 | Protobuf field numbers | Never reuse | https://protobuf.dev/best-practices/dos-donts/ | "Never re-use a tag number. It messes up deserialization." (fetch) | read 2026-12-03 |
| F62 | Differential properties in practice | 17 of 30 participants | https://cis.upenn.edu/~bcpierce/papers/icse24-pbt-in-practice.pdf | "Differential properties were by far the most widely implemented kind of property." | ICSE 2024 |
| F63 | Hypothesis on two implementations | Compare outputs | https://hypothesis.works/articles/testing-performance-optimizations/ | "if two functions are supposed to always return the same answer, you can test that" (fetch) | 2016-04-29 |
| F64 | Hypothesis latest | 6.170.27 | https://pypi.org/pypi/hypothesis/json | uploaded `2026-11-30T18:30:05` | 2026-11-30 |
| F65 | fast-check latest | 4.11.0 | https://registry.npmjs.org/fast-check | `"latest": "4.11.0"` `2026-11-21T22:44:30Z` | 2026-11-21 |
| F66 | Refactoring definition | Without changing observable behavior | https://martinfowler.com/bliki/DefinitionOfRefactoring.html | "to restructure software by applying a series of refactorings without changing its observable behavior" (fetch) | 2004-09-01 |
| F67 | Refactoring workflow | Small behavior-preserving steps | https://refactoring.com/ | "Its heart is a series of small behavior preserving transformations." (fetch) | read 2026-12-03 |
| F68 | LSP current version | 3.18.0 | https://microsoft.github.io/language-server-protocol/specifications/lsp/3.18/specification/ | change log heading "3.18.0 (06/04/2026)"; navigation "3.19 (Upcoming)" | 2026-06-04 |
| F69 | LSP refactor kinds | refactor.extract, .inline, .move (new), .rewrite | same | "export const RefactorMove: CodeActionKind = 'refactor.move';" with "@since 3.18.0" | 2026-06-04 |
| F70 | IntelliJ refactoring preview | Some refactorings | https://www.jetbrains.com/help/idea/refactoring-source-code.html | "For some refactorings, IntelliJ IDEA lets you preview the changes before applying them." (fetch) | 2026-08-17 (2026.3 help) |
| F71 | Fitness function definition | Any mechanism, objective assessment | https://www.infoq.com/articles/fitness-functions-architecture/ (secondary) | "An architectural fitness function is any mechanism that provides an objective integrity assessment" (fetch, quoting the book) | 2025-04-14 |
| F72 | AWS WAF pillars | Six | https://aws.amazon.com/blogs/architecture/announcing-updates-to-the-aws-well-architected-framework-3/ | "new and improved guidance across its six pillars, Operational Excellence , Security , Reliability , Performance Efficiency , Cost Optimization , and Sustainability" | 2026-11-16 |
| F73 | AWS WAF restructure | Foundations and Workloads | same | "this release organizes the Framework into two areas, Well-Architected Cloud Foundations and Well-Architected Cloud Workloads" | 2026-11-16 |
| F74 | Azure WAF pillars | Five | https://learn.microsoft.com/en-us/azure/well-architected/pillars | description: "Learn about the five pillars of the Azure Well-Architected Framework" | ms.date 2025-01-22 |
| F75 | Google Cloud WAF pillars | Six, plus perspectives | https://docs.cloud.google.com/architecture/framework | "security, reliability, performance, cost, operations, or sustainability" (fetch) | read 2026-12-03 |
| F76 | AIP-160 precedence | OR binds tighter than AND | https://google.aip.dev/160 | "the `OR` operator has higher precedence than `AND`" (fetch) | changelog 2025-10-03 |
| F77 | Azure filter precedence | not, relational, equality, and, or | https://raw.githubusercontent.com/microsoft/api-guidelines/vNext/azure/Guidelines.md | "**DO** use the following operator precedence for supported operators when evaluating filter expressions." | history 2026-10-22 |
| F78 | Zalando simple queries | Query parameters | https://opensource.zalando.com/restful-api-guidelines/ (rule 236) | "We prefer the use of query parameters to describe resource-specific query languages for the majority of APIs" | read 2026-12-03 |
| F79 | AIP-154 etag mismatch | ABORTED (409) | https://google.aip.dev/154 | "the service **must** send an `ABORTED` error response" (fetch) | changelog 2021-04-01 |
| F80 | Fetch Standard CORS | Headers say if a response can be shared | https://fetch.spec.whatwg.org/ | "The CORS protocol consists of a set of headers that indicates whether a response can be shared cross-origin." | Last Updated 2026-11-30 |
| F81 | CORS wildcard and credentials | `*` only without credentials | same | "the value `*` counts as a wildcard for requests without credentials." | 2026-11-30 |
| F82 | RFC 9700 client authentication | Asymmetric recommended | https://www.rfc-editor.org/rfc/rfc9700.txt | "It is RECOMMENDED to use asymmetric cryptography for client authentication, such as mutual TLS for OAuth 2.0 [RFC8705] or signed JWTs (\"Private Key JWT\")" | 2025-01 |
| F83 | Google API keys | Don't identify a principal | https://docs.cloud.google.com/docs/authentication/api-keys | "the API key doesn't identify a principal" (fetch) | read 2026-12-03 |
| F84 | GraphQL depth limiting | Limit depth before execution | https://graphql.org/learn/security/ | "it's a good idea to limit the maximum depth of fields that a single operation can have" (fetch) | read 2026-12-03 |
| F85 | GitHub GraphQL limits | 1–100 per connection; 500,000 nodes; 5,000 points/hour | https://docs.github.com/en/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api | "Individual calls cannot request more than 500,000 total nodes." (fetch) | read 2026-12-03 |

## 4. Findings

### 4.1 Architecture choices for a small team (Priority)

**Modular monolith against microservices.** The most-cited guidance, all from 2014–2015 and
still unrevised on martinfowler.com, says start with one deployable unit:

- Fowler, *Monolith First* (2015-06-03): "Almost all the successful microservice stories have
  started with a monolith that got too big and was broken up." (fetch)
- Fowler, *Microservice Premium* (2015-05-13): the style "adds a premium to a project's cost and
  risk" (fetch).
- Fowler, *Microservice Prerequisites* (2014-08-28): rapid provisioning, basic monitoring and
  rapid application deployment come first.
- **Contested:** Stefan Tilkov, *Don't start with a monolith* (2015-06-09, same site), argues "if
  you start with a monolith, the parts will become extremely tightly coupled to each other"
  (fetch), so boundaries are best drawn at the start, for a system big enough to need them.
- Microsoft's Azure Architecture Center (ms.date 2025-06-30) lists complexity, testing, data
  integrity, versioning and skill set as the costs, and says: "Carefully evaluate whether the
  team has the skills and experience to be successful."

**Measured outcomes (what exists):**

| Study | Design | Effect | Caveat |
|---|---|---|---|
| Ghemawat et al., Google, HotOS '23 | Prototype runtime; Online Boutique demo (11 microservices) ported to Go, then to logical-monolith components; Locust load, autoscaling on | Latency down "up to 15×", cost down "up to 9×" (cores) | One demo app; the framework (Service Weaver) was put into maintenance in December 2024 because it "required rewriting large parts" of apps (secondary mirror wording) and was archived on 2026-03-04 |
| Prime Video monitoring service (2023-03-22) | Production case study: Step Functions and Lambda pipeline merged into one process | Infrastructure cost cut "over 90%" (secondary: The New Stack, Analytics India Magazine) | **Secondary:** the original primevideotech.com URL now redirects to aboutamazon.com and the archive couldn't be fetched; one service, not an application |
| Shopify, *Under Deconstruction* (2020-09-16) | Experience report, 2.8 M-line Rails monolith | No performance metrics; "We generally stand by the original ideas"; "almost no component has a complete, strong boundary yet" (fetch) | Self-report |
| DORA capability page (updated 2025-10-20) | Survey-research summary | Architecture type isn't the predictor; teams that can test and deploy independently do better | Correlational |

No randomized or controlled study comparing modular monoliths with microservices for small teams
was found. Write the guidance as expert consensus plus case studies, not as measured fact.

**What a modular monolith needs to stay modular:** Shopify built Packwerk "to analyze static
constant references" (fetch) and used it on "about a third of the components". Enforced module
boundaries are the part that a small team can't skip; the Shopify report is the primary source
that it's hard: "almost no component has a complete, strong boundary yet".

**Hexagonal and clean architecture.** Cockburn's 2005 article states the intent: "Allow an
application to equally be driven by users, programs, automated test or batch scripts" (fetch;
the page is dated 2005-09-04, version 0.9). Cockburn and Juan Manuel Garrido de Paz published
*Hexagonal Architecture Explained* (paperback dated 8 May 2024, ISBN 9781737519782; an updated
1st edition is listed for 15 April 2025): **secondary** (booksellers), no publisher page read.
Clean Architecture (Martin, 2012-08-13): "source code dependencies can only point inwards", and
the four circles are "schematic". **No measured outcome** for either pattern was found. The
honest guidance: their benefit is testability and swapping adapters; the cost is indirection. For
a CRUD app with one database and one UI, the extra ports buy little; that is an inference, not
a sourced finding.

**DDD for a small team.** The strategic patterns carry the value:

- Bounded context: "Bounded Context is a central pattern in Domain-Driven Design" (Fowler,
  2014-01-15); "Explicitly set boundaries in terms of team organization, usage within specific
  parts of the application, and physical manifestations such as code bases and database schemas"
  (DDD Reference, 2015-03).
- Ubiquitous language, within a bounded context: "Within a bounded context, use the same language
  in diagrams, writing, and especially speech." (DDD Reference)
- Core domain and generic subdomains, which is Evans' own guidance on where *not* to spend
  modeling effort: "Make the core small. Apply top talent to the core domain", and for generic
  subdomains "give their continuing development lower priority than the core domain" (DDD
  Reference).
- Microsoft ties microservice boundaries to bounded contexts and names "Implementing
  microservices without a deep understanding of the business domain" as an antipattern.

**When each is overkill** (from the sources): microservices before the prerequisites and before
the system is "too complex to manage as a monolith" (Fowler); deep tactical modeling outside the
core domain (Evans); a code-level C4 diagram (c4model.com, 4.2). No source gave a team-size
number, so don't write one.

### 4.2 Describing an architecture (Priority)

**C4 model** (c4model.com, by Simon Brown). Four hierarchical diagrams: system context,
containers, components and code, plus supporting diagrams: system landscape, dynamic and
deployment. The code level: "No, particularly for long-lived documentation because most IDEs can
generate this level of detail on demand" (fetch, from the code-diagram FAQ). C4 has no version
number. Licence: site and example diagrams CC BY 4.0.

**arc42** (Starke and Hruschka). Twelve sections: 1 Introduction & Goals, 2 Constraints,
3 Context & Scope, 4 Solution Strategy, 5 Building Block View, 6 Runtime View, 7 Deployment View,
8 Crosscutting Concepts, 9 Architectural Decisions, 10 Quality Requirements, 11 Risks & Technical
Debt, 12 Glossary. Licence CC BY-SA 4.0; "Yes, you may use arc42 for private and commercial
work" (fetch); content you write into the template isn't covered. Template releases are
date-versioned on GitHub: 2026.11.28 is the latest (28 Nov 2026).

**ADRs beyond MADR.**

- Nygard (2011-11-15): Title, Context, Decision, Status, Consequences; one decision per file;
  sequential numbers never reused; superseded records kept and marked.
- adr.github.io: AD is "a justified design choice that addresses a functional or non-functional
  requirement"; ADR "captures a single AD and its rationale"; credits Y-statements to Zdun et
  al., *Sustainable Architectural Decisions*; a WICSA 2015 paper compares seven templates. The
  site's licence isn't named ("Some rights reserved").
- AWS's Well-Architected Framework (updated 2026-11-16) recommends recording decisions "using a
  lightweight, consistent format (such as architecture decision records)".
- Tools (adr-tools, Log4brains): not covered this run.

**Diagrams as code.**

| Tool | Current version | Released | Licence | Notes |
|---|---|---|---|---|
| Structurizr (consolidated) | application v2026.10.26; library v6.2.4 | 2026-10-26 | Apache-2.0 (GitHub listing); prebuilt server needs a paid licence | Lite archived 2026-02-04; CLI commands `local`, `export`, `push`, `pull`, `validate` per docs.structurizr.com |
| Mermaid | 12.4.1 | 2026-12-01 | MIT (npm) | 12.0.0 shipped 2026-09-10; 13.0.0-alpha.4 tagged |
| PlantUML | v1.2026.10 | 11 Nov 2026 (year from tag) | GPL-3.0 by default; separate GPLv2, LGPL, Apache, EPL, MIT, MIT Light and BSD jars | Native-image builds also published |

End-of-support dates: none published for any of the three (not found).

### 4.3 Planning work with AI coding agents (Priority)

**Studies, 2024 on, with design and effect size.**

| Study | Design | Effect |
|---|---|---|
| Fan et al., *An Empirical Study of Harness Design for Coding Agents*, arXiv 2609.20804 (2026-09-17) | Fixed execution loop; planning on vs off under one context setting (T4/128k); 4 models (Nemotron-3 30B, 120B, 550B; Mistral-Medium-3.5-128B); SWE-Bench Verified and Terminal-Bench 2.1; 176 matched settings overall | 30B: +11.6 pp SWE-Bench, +4.5 pp Terminal-Bench, higher cost. 120B: "no consistent success-rate gain". 550B and Mistral: cost −30% and −32% on SWE-Bench, success −2.0 and −0.4 pp. Authors: "Planning shifts from an accuracy scaffold for weaker models to a cost saver for stronger models" |
| Liu et al., *From Plan to Action: How Well Do Agents Follow the Plan?*, arXiv 2604.12147 (v1 2026-04-13, v3 2026-08-07) | 21,120 SWE-agent trajectories; 4 LLMs (incl. GPT-5 mini, DeepSeek-V3/R1, Devstral-small); SWE-bench Verified and Pro; 8 plan variants | Removing the standard plan lowers success "to different degrees across models"; "A subpar plan hurts performance even more than no plan at all"; periodic plan reminders reduce violations and raise success. Effect sizes appear only in figures; not extracted |
| Jiang et al., *Self-planning Code Generation*, TOSEM (arXiv 2303.06689, v5 2025-10-20) | Plan-then-implement prompting vs direct and chain-of-thought, function-level benchmarks | Up to 25.4% relative pass@1 over direct, up to 11.9% over CoT (fetch) |
| Wang et al., *PlanSearch*, arXiv 2409.03733 (2024-09-05) | Search over natural-language plans vs repeated sampling, LiveCodeBench | Claude 3.5 Sonnet pass@200 77.0% vs 60.6% (repeated sampling); best pass@1 without search 41.4% |
| Xia et al., *Agentless*, arXiv 2407.01489 (2024-07-01) | Fixed localize-repair-validate pipeline vs open agent loops, SWE-bench Lite | 32.00% (96 fixes) at $0.70 per issue, best among open-source at the time |
| Bairi et al., *CodePlan*, arXiv 2309.12499 (2023-09-21; pre-2024, included for repository-scale planning) | Planning over a dependency graph for multi-file edits; C# migration and Python temporal edits | "5/6 repositories to pass the validity checks", baselines none (fetch) |
| Ma et al., *Building to the Test*, arXiv 2606.28430 (2026-06-26) | Two production Copilot CLI agents; 18 runs; hidden 222-test Playwright oracle; 3 oracle-availability conditions | With the oracle visible, scores neared perfect but the requested library "was often dead or absent" (fetch summary); a check shapes what is built |

**Productivity context (not planning-specific):** METR's 2025 RCT (16 developers, 246 issues)
found AI use made them "take 19% longer"; the page now says "These results are out of date". The
2026-02-24 update (57 developers, 143 repositories, 800+ tasks) estimates −4% (CI −15% to +9%)
for new recruits and −18% (CI −38% to +9%) for returning ones, and calls its own data "an
unreliable signal" because developers now refuse to work without AI (fetch).

**Slicing into small verifiable steps.**

- DORA 2025 (2025-09-23): working in small batches is one of seven capabilities that amplify
  AI's benefit (clear AI stance, healthy data ecosystems, AI-accessible internal data, strong
  version control, small batches, user-centric focus, quality internal platforms).
- Anthropic, *Effective harnesses for long-running agents* (2025-11-26): a JSON feature list of
  200+ failing features; "work on only one feature at a time"; commit after each; agents
  otherwise one-shot the app or "declare the job done". No measured numbers.
- Anthropic, *Building effective agents* (2024-12-19): "finding the simplest solution possible,
  and only increasing complexity when needed"; prompt chaining with programmatic gates.
- Claude Code docs (read 2026-12-03): plan mode "proposes a plan but makes no edits until you
  approve"; "Give Claude something it can run that comes back pass or fail"; review a diff
  against a written spec with "skip style", because "A reviewer that's asked to find problems
  will always find *something*."

**Spec-driven tools besides Spec Kit.**

| Tool | What it writes | Version | Released | Licence |
|---|---|---|---|---|
| Kiro (AWS) | `requirements.md` (or `bugfix.md`), `design.md`, `tasks.md`; requirements in EARS form (WHEN … THE SYSTEM SHALL …, per kiro.dev search snippet) | IDE 1.6.32; CLI 3.8.1 | 2026-12-02; 2026-12-01 | Proprietary, "AWS Content under the AWS Customer Agreement" (fetch) |
| OpenSpec (Fission-AI) | Per-change folder: proposal, specs, design, tasks; apply; archive merges into specs | 2.3.0 | 2026-12-02 | MIT |
| BMAD Method | Agent-persona workflow (not read in detail this run) | 7.1.0 | 2026-11-30 | MIT |
| Tessl | Spec-as-source framework (not read in detail) | CLI 0.127.0 | 2026-12-03 | Own licence ("SEE LICENSE.md") |

**Assessments (secondary or analyst):** Böckeler (martinfowler.com, 2025-10-15) separates
spec-first, spec-anchored and spec-as-source, found Kiro on a small bug "like using a sledgehammer
to crack a nut", and "frequently saw the agent ultimately not follow all the instructions"
(fetch). Thoughtworks Radar (2025-11-05): Assess; "We may be relearning a bitter lesson — that
handcrafting detailed rules for AI ultimately doesn't scale" (fetch); the blip is no longer on the
current edition.

**Does a written plan improve results?** Conditionally. Plans help weaker models and long
multi-phase tasks; with strong models they mostly save cost; a bad or over-specified plan is worse
than none; and agents don't reliably follow plans without reminders. No controlled study of
spec-driven *tools* (Kiro, OpenSpec, BMAD, Tessl, Spec Kit) was found.

### 4.4 Contracts between programs (Priority)

**Consumer-driven contracts with Pact.**

- Versions (all 2026): Pact JS 17.1.4 (09-07), Pact JVM 4.7.7 (Maven metadata updated 11-03),
  pact-python 4.2.0 (10-23), pact_ffi 0.5.14 (12-02), Pact Broker gem 2.125.0 (11-24) and Docker
  image `pactfoundation/pact-broker:3.2.0-pactbroker2.124.0` (11-19). All MIT. Specification:
  V1, V1.1, V2, V3 (messages), V4 (the latest listed). No end-of-support dates are published
  (not found).
- How the broker works: it is "an application for sharing consumer driven contracts and
  verification results" (fetch), keeps a matrix of which consumer and provider versions have
  verified against each other, fires webhooks when a pact changes so the provider verifies it,
  and answers `can-i-deploy`. Pipelines run `record-deployment` after each deployment, because
  that "allows the Pact Broker to know which version of each application is in each environment"
  (fetch). Pending pacts keep a consumer's new expectation from failing the provider's build
  until the provider supports it; WIP pacts are always pending.
- Limits: "Testing APIs where the consumers cannot be individually identified (eg. public
  APIs)", "pass through" APIs, and the provider's functional testing are out of scope (fetch).
- Bi-directional contract testing (comparing a consumer contract with the provider's OpenAPI) is
  a SmartBear PactFlow feature, not the open-source broker; Pact's vendor says it is "not
  intended to replace Pact testing" (secondary, search snippet). Its licensing and hosting
  weren't confirmed this run.

**Tolerant reader.** Fowler (2011-05-09): "be as tolerant as possible when reading data from a
service", "only take the elements you need, ignore anything you don't" (fetch). RFC 9413 (IAB,
Informational, June 2023) qualifies the Postel principle behind it: tolerance without active
maintenance lets deviations become permanent. Practical reading: tolerate unknown *fields*; don't
tolerate malformed data.

**Expand and contract.** Parallel Change (Danilo Sato, 2014-05-13): expand to support old and
new, migrate clients, contract to remove the old. Evolutionary Database Design (Sadalage and
Fowler, rewritten 2016-05): a "transition phase", which "does add complexity, so it's important
that it gets removed once downsteam systems have had time to migrate" (fetch), and can last
"a couple of months" or "years". Wire-format corollaries (protobuf.dev): never reuse a field
number, reserve deleted numbers, "Almost never change the type of a field", "Never add a required
field" (fetch). Google AIP-185 keeps only a major version in the path and channels (`v1beta`).

**Property-based tests against two implementations.** Goldstein et al., *Property-Based Testing in
Practice* (ICSE 2024; 30 interviews at Jane Street): "Differential properties were by far the
most widely implemented kind of property" (17/30), described as a "natural place to use
property based testing"; the paper notes a cited study of Hypothesis users found "round-trip and
differential or model-based testing are overrepresented in real-world tests". Hypothesis
(MacIver, 2016-04-29): "if two functions are supposed to always return the same answer, you can
test that". Current tools: Hypothesis 6.170.27 (2026-11-30), fast-check 4.11.0 (2026-11-21).
Use it for a rewrite, a port, or a fast path against a slow reference; the reference must be
simpler than the code under test, or two copies of one bug agree.

### 4.5 Refactoring (Standard)

- Definition (Fowler, 2004-09-01): a change "to make it easier to understand and cheaper to
  modify without changing its observable behavior" (fetch). Workflow (refactoring.com): "a series
  of small behavior preserving transformations"; "The system is kept fully working after each
  refactoring"; without tools, "taking small steps, and using frequent testing to detect
  mistakes" (fetch).
- Catalogue: about 66 entries online, each with a sketch; the full text is the 2nd edition's web
  edition, for book owners only (C6).
- Tool support: LSP 3.18.0 (2026-06-04) defines `refactor`, `refactor.extract`,
  `refactor.inline`, `refactor.move` (new in 3.18) and `refactor.rewrite` code-action kinds plus
  `textDocument/rename`; 3.19 is listed as upcoming. VS Code exposes them as Code Actions and
  Rename Symbol (F2). gopls offers extract (function, method, variable, constant, to new file),
  inline (call, variable), rewrite (remove unused parameter, move parameters, fill struct and
  more) and rename. IntelliJ IDEA 2026.3 offers rename, extract method/constant/field/parameter,
  introduce variable, inline, change signature, move and safe delete, with preview "for some
  refactorings" and a conflicts dialog. Rust-analyzer, Pyright/Pylance, Roslyn and Eclipse JDT:
  not covered.

### 4.6 Quality attributes (Standard)

- Fitness functions: see C3. The AWS framework (2026-11-16) now names "architecture fitness
  functions" among the automated "Mechanisms" for distributed governance.
- AWS (updated 2026-11-16): six pillars; framework split into Cloud Foundations (45 best
  practices across seven capabilities, 33 moved from the pillars) and Cloud Workloads; pillar
  whitepapers consolidated into one document; non-technical best practices retired so reviews
  can be automated, including by agents. Previous versions are listed back to v9 (2022-03-31).
- Azure: Reliability, Security, Cost Optimization, Operational Excellence, Performance
  Efficiency (ms.date 2025-01-22).
- Google Cloud: Operational excellence; Security, privacy, and compliance; Reliability; Cost
  optimization; Performance optimization; Sustainability; perspectives for AI and ML and for
  financial services (fetch).

### 4.7 What R19 left open on APIs (Standard)

**Filtering.**

- Google AIP-160 (approved): one `string filter` field; `AND`, `OR`, `NOT`/`-`; comparison
  operators; the has operator `:` must be provided; unknown fields and invalid filters give
  `INVALID_ARGUMENT`; **`OR` binds tighter than `AND`**, so `a AND b OR c` is `a AND (b OR c)`.
- Microsoft Azure guidelines (history 2026-10-22): "YOU MAY support filtering … with the `filter`
  query parameter" (no `$` prefix); OData-style operators `eq ne gt ge lt le and or not`;
  precedence from highest: grouping, `not`, relational, equality, `and`, `or`; unsupported
  operators get an error. `orderby` is "unusual … because it is very expensive to implement"
  (fetch).
- Zalando (CC BY 4.0, rules 236 and 237): prefer simple name-value query parameters combined only
  with AND; use a JSON query body for search and catalog APIs with many or dynamic filters.

**API keys against OAuth for service-to-service calls.** Google Cloud: "the API key doesn't
identify a principal", and "For APIs that create or manage resources in Google Cloud, don't use
authorization keys in production" (fetch). RFC 6749 §4.4: the client credentials grant "MUST only
be used by confidential clients" (fetch). RFC 9700: "It is RECOMMENDED to use asymmetric
cryptography for client authentication, such as mutual TLS … or signed JWTs". Reading: keys
identify a project or caller for quota; OAuth client credentials with mTLS or private_key_jwt,
or the platform's workload identity, authenticate a service. No single primary source states
that comparison outright (not found).

**CORS.** Fetch Standard (Living Standard, last updated 2026-11-30, CC BY 4.0): CORS is "a set
of headers that indicates whether a response can be shared cross-origin"; `*` is a wildcard only
for requests without credentials; `Access-Control-Allow-Origin: *` is safe unless the resource is
protected by IP address or firewall, the case CORS was invented for; when the response varies by
origin, send `Vary: Origin`. MDN (2026-10-28): with credentials the server "must not" use `*` in
Allow-Origin, Allow-Headers, Allow-Methods or Expose-Headers. CORS is not an access control
for non-browser clients.

**GraphQL depth and complexity.** The GraphQL specification sets no limits; graphql.org's
security page recommends depth limits (a smaller one for nested lists), breadth, alias and batch
limits, query complexity analysis with per-field weights, trusted (persisted) documents for
first-party clients, and timeouts; it points to IBM's community draft cost specification. GitHub's
public API enforces `first`/`last` 1–100, 500,000 nodes per call, 5,000 points per hour, and a
10-second timeout.

**Google AIPs quoted directly.**

- AIP-122: "Resources **must** expose a `name` field that contains its resource name";
  collection segments "**must** be the plural form of the noun used for the resource", in
  camelCase; no leading slash.
- AIP-151: "The response type **must** be `google.longrunning.Operation`"; long methods
  "**should** return" one, rule of thumb 10 seconds; the `operation_info` annotation "must define
  both response and metadata types".
- AIP-154: "The etag field **must** be a string, and **must** be named `etag`"; a mismatch
  "**must** send an `ABORTED` error response" (409; changed from `FAILED_PRECONDITION`); no etag
  sent "**should** permit the request".
- AIP-185 (2024-10-22): "All Google API interfaces must provide a major version number"; "must
  not expose minor or patch version numbers"; alpha and beta channels append their stability
  level, stable doesn't.

All AIP quotes come through the fetch tool; the AIP pages' "Updated" metadata is older than their
changelogs (AIP-160 changelog 2025-10-03, AIP-122 2025-03-10, AIP-151 2025-02-04).

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| Structurizr | C4 models as code | app v2026.10.26; lib v6.2.4 | 2026-10-26 | not verified this run (see docs.structurizr.com/local) | `workspace.dsl` | https://github.com/structurizr/structurizr/releases |
| Mermaid | Diagrams as code | 12.4.1 | 2026-12-01 | `npm install mermaid` | none (inline) | https://registry.npmjs.org/mermaid |
| PlantUML | Diagrams as code | v1.2026.10 | 2026-11-11 | `java -jar plantuml.jar file.puml` | none | https://github.com/plantuml/plantuml/releases |
| arc42 template | Architecture documentation | 2026.11.28 | 2026-11-28 | download from GitHub releases | n/a | https://github.com/arc42/arc42-template/releases |
| Pact JS | Consumer contracts | 17.1.4 | 2026-09-07 | `npm install --save-dev @pact-foundation/pact` | n/a | https://registry.npmjs.org/@pact-foundation/pact |
| Pact JVM | Consumer contracts | 4.7.7 | 2026-11 | Maven `au.com.dius.pact:consumer` | n/a | https://repo1.maven.org/maven2/au/com/dius/pact/consumer/maven-metadata.xml |
| pact-python | Consumer contracts | 4.2.0 | 2026-10-23 | `pip install pact-python` | n/a | https://pypi.org/project/pact-python/ |
| Pact Broker | Share pacts, can-i-deploy | 2.125.0 (gem); image 3.2.0 | 2026-11-24 | `docker run pactfoundation/pact-broker` | env vars | https://hub.docker.com/r/pactfoundation/pact-broker |
| Hypothesis | Property-based tests (Python) | 6.170.27 | 2026-11-30 | `pip install hypothesis` | n/a | https://pypi.org/project/hypothesis/ |
| fast-check | Property-based tests (JS/TS) | 4.11.0 | 2026-11-21 | `npm install --save-dev fast-check` | n/a | https://registry.npmjs.org/fast-check |
| Kiro | Spec-driven agent IDE | IDE 1.6.32; CLI 3.8.1 | 2026-12-02 | installer from kiro.dev | `.kiro/specs/` (from docs, not verified) | https://kiro.dev/changelog/ |
| OpenSpec | Spec-driven workflow | 2.3.0 | 2026-12-02 | `npm install -g @fission-ai/openspec@latest` | `openspec/` folder | https://github.com/Fission-AI/OpenSpec |
| BMAD Method | Agent workflow framework | 7.1.0 | 2026-11-30 | `npx bmad-method install` (not verified) | not verified | https://registry.npmjs.org/bmad-method |
| Tessl CLI | Spec-as-source | 0.127.0 | 2026-12-03 | `npm install -g @tessl/cli` (not verified) | not verified | https://registry.npmjs.org/@tessl/cli |
| Packwerk | Module boundaries in a Rails monolith | not checked | not checked | `gem install packwerk` (not verified) | `packwerk.yml`, `package.yml` | https://shopify.engineering/shopify-monolith |

## 6. Changing in the next 12 months

- **Mermaid 13.0.0** is in alpha (`13.0.0-alpha.4`, npm tag `v13-alpha`); a major version may
  break diagram syntax or the API. No release date found.
- **LSP 3.19** is listed as "Upcoming"; no date found.
- **Structurizr Lite** is archived (2026-02-04); anything pinned to the `structurizr/lite` image
  gets no updates.
- **Service Weaver** is archived (2026-03-04); don't recommend it.
- **AWS Well-Architected** restructured on 2026-11-16; references to the six pillar whitepapers
  and to the retired people and process best practices are stale.
- **METR** says it is redesigning its productivity study; the 2025 "19% slower" figure is
  superseded by METR's own account.
- End-of-support dates for Pact libraries, the Pact Broker, Mermaid, PlantUML, Structurizr,
  Kiro, OpenSpec, BMAD and Tessl: none published (not found). Nothing found reaching end of
  support within 12 months.

## 7. Common mistakes

- **Reading AIP-160 filters as SQL.** `a AND b OR c` is `a AND (b OR c)` in AIP-160 but
  `(a AND b) OR c` under Microsoft's precedence (4.7). A generated parser that copies SQL
  precedence is wrong for Google-style APIs. Sources: https://google.aip.dev/160;
  Microsoft Azure guidelines.
- **`Access-Control-Allow-Origin: *` with credentials,** or reflecting any `Origin` to get around
  it, and omitting `Vary: Origin`. Sources: Fetch Standard; MDN.
- **Treating an API key as service authentication.** It identifies a project, not a principal.
  Source: Google Cloud API keys docs; RFC 9700.
- **Contract tests for a public API, or without `can-i-deploy`.** Pact can't name the consumers;
  without the deployment check, nothing stops the deploy. Source: docs.pact.io.
- **Reading "tolerant reader" as accepting malformed input.** RFC 9413.
- **A one-step breaking rename** of a column, field or endpoint instead of expand, migrate,
  contract; reusing a protobuf field number. Sources: ParallelChange; protobuf.dev.
- **Microservices by default for a small team,** before deployment automation and monitoring.
  Sources: Fowler; Microsoft.
- **Calling Fowler's whole catalogue free,** or a refactoring that changes behavior "a little".
  Sources: refactoring.com; martinfowler.com.
- **AI agents (sourced):**
  - Following a bad or over-detailed plan; a subpar plan is worse than none (arXiv 2604.12147).
  - Drifting from the plan without reminders (same).
  - Doing too much at once and declaring the job done early (Anthropic, 2025-11-26).
  - Building to the visible check instead of the requested deliverable (arXiv 2606.28430).
  - Not following all spec instructions despite templates (Böckeler, secondary, 2025-10-15).
  - A reviewer asked for problems "will always find *something*"; fixing everything adds
    abstraction and tests "for cases that can't happen" (Claude Code docs).

## 8. Sources and licences

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| martinfowler.com (bliki, articles, Tilkov, Sato, Sadalage) | © Martin Fowler; no open licence stated | Brief | Yes | No | Author, title, URL, date |
| refactoring.com | © Martin Fowler | Brief (names, one-line summaries) | Yes | No (sketches are his code) | Author, URL |
| c4model.com | CC BY 4.0 | Yes | Yes | Yes | "C4 model, Simon Brown, CC BY 4.0", link, changes noted |
| arc42.org template | CC BY-SA 4.0 | Yes | Yes | Only if the adapted part stays CC BY-SA 4.0; keep it out of Apache-licensed files, or link instead | Starke and Hruschka, licence link |
| DDD Reference (Evans) | CC BY 4.0 | Yes | Yes | n/a | Evans, Domain Language, CC BY 4.0, link |
| Google AIPs | CC BY 4.0 text; Apache-2.0 code | Yes | Yes | Yes | "Google AIP-N", link |
| Zalando RESTful API Guidelines | CC BY 4.0 | Yes | Yes | Yes | Zalando SE, link |
| Microsoft api-guidelines | CC BY 4.0 (README badge) | Yes | Yes | Yes | Microsoft, link |
| Microsoft Learn (Azure Architecture Center, WAF) | not verified this run | Brief | Yes | Code samples: check page | Microsoft, URL, date |
| WHATWG Fetch Standard | CC BY 4.0 | Yes | Yes | Yes | WHATWG, link |
| MDN | CC BY-SA 2.5+ prose; code CC0 since 2010-08-20 | Brief (SA applies to adapted prose) | Yes | Yes (CC0) | "MDN contributors", link |
| RFC 6749, 9413, 9700 | IETF Trust Legal Provisions (not re-read this run) | Yes, with citation | Yes | Code components BSD (per TLP) | RFC number, link |
| graphql.org | "All rights reserved" | Brief | Yes | No | GraphQL Foundation, URL |
| GitHub Docs | not verified this run | Brief | Yes | Not verified | GitHub, URL |
| protobuf.dev | not verified (Google developer sites are usually CC BY 4.0 text, Apache-2.0 code) | Brief | Yes | Not verified | Google, URL |
| docs.pact.io | © Pact Foundation; no docs licence stated | Brief | Yes | Pact code is MIT | Pact Foundation, URL |
| AWS docs and blog | © Amazon; not verified | Brief | Yes | No | AWS, URL, date |
| docs.cloud.google.com | not verified | Brief | Yes | Not verified | Google Cloud, URL |
| dora.dev, Google Cloud blog | not verified | Brief | Yes | n/a | DORA/Google, URL, date |
| Anthropic engineering blog, Claude Code docs | © Anthropic | Brief | Yes | No | Anthropic, URL, date |
| arXiv papers (2609.20804, 2604.12147, 2303.06689, 2409.03733, 2407.01489, 2309.12499, 2606.28430) | Per-paper licence, not checked | Brief | Yes | No | Authors, title, arXiv ID |
| HotOS '23 paper (ACM) | © owners; personal and classroom copying permitted | Brief | Yes | No | Authors, venue, DOI |
| ICSE 2024 PBT paper | not checked | Brief | Yes | No | Authors, venue |
| hypothesis.works | not stated | Brief | Yes | No | MacIver, URL |
| METR blog | not checked | Brief | Yes | n/a | METR, URL, date |
| Thoughtworks Radar | © Thoughtworks | Brief | Yes | n/a | Thoughtworks, URL, date |
| Kiro docs | AWS Content | Brief | Yes | No | AWS/Kiro, URL |
| OpenSpec, BMAD Method, Mermaid, Pact libraries | MIT | Yes | Yes | Yes, keep MIT notice | Project, licence |
| Structurizr | Apache-2.0 (source) | Yes | Yes | Yes, with NOTICE | Project |
| PlantUML | GPL-3.0 default, plus Apache/MIT/EPL/LGPL/BSD builds | Yes | Yes | Only from a permissive build's code | Project |
| Cognitect blog (Nygard) | © Cognitect | Brief | Yes | n/a | Nygard, URL, 2011-11-15 |
| adr.github.io | "Some rights reserved", licence unnamed | Brief | Yes | No | URL |
| shopify.engineering | © Shopify | Brief | Yes | No | Author, URL, date |
| JetBrains help, VS Code docs, go.dev | not verified | Brief | Yes | Not verified | Vendor, URL |
| Secondary: InfoQ, The New Stack, Analytics India Magazine, booksellers | © publishers | Brief | Yes | No | Mark "secondary" |

## 9. Not found, contested, not covered

**Not found**

- A controlled study comparing modular monoliths with microservices for small teams.
- Measured outcomes for hexagonal or clean architecture.
- A team-size threshold for microservices from any primary source.
- A controlled study of any spec-driven tool (Kiro, OpenSpec, BMAD, Tessl, Spec Kit).
- Numeric effect sizes for 2604.12147 (in figures only; not extracted).
- End-of-support dates for every product in the Tools table.
- The Prime Video post at a primary URL (it redirects; only secondary copies were read).
- The 2nd edition of *Building Evolutionary Architectures* text (O'Reilly returned 403), so the
  manual/automated classification of fitness functions is unverified at the primary source.
- One primary source stating API keys against OAuth for service-to-service calls side by side.
- The exact Structurizr install command and BMAD/Tessl config files.

**Contested**

- Monolith first: Fowler (2015-06-03) versus Tilkov (2015-06-09), both on martinfowler.com.
- Planning's value: an accuracy gain for weaker models versus a cost saving with small accuracy
  loss for stronger ones (2609.20804); and plans help (2604.12147) only when the plan is good.
- Spec-driven development: promoted by its tool vendors; Assess on the Thoughtworks Radar
  (2025-11-05) and criticized by Böckeler (2025-10-15).

**Not covered**

- ADR tools (adr-tools, Log4brains) and the WICSA 2015 template comparison.
- Rust-analyzer, Pyright/Pylance, Roslyn and Eclipse JDT refactoring support.
- Pact plugin framework, message pacts in depth, and PactFlow's bi-directional contract testing
  licensing and hosting.
- Schema-registry compatibility modes (Confluent, Buf breaking-change detection).
- Microsoft Graph's `$filter` (OData) as distinct from the Azure guidelines' `filter`.
- Hypothesis stateful testing against a model (`RuleBasedStateMachine`) in detail.
