# Software licenses

Read this for choosing a license for code, what MIT, Apache-2.0, MPL, LGPL, GPL, AGPL or a
source-available license asks of whoever uses or ships it, mixing licenses, third-party notices
and the NOTICE file, SPDX expressions and REUSE, contributor sign-off, and who owns code an AI
wrote.

Which license fits a repository's exposure, and the list allowed for its dependencies, are the
standard's dimension 8. SBOM formats are `supply-chain-security`. **This is engineering guidance,
not legal advice:** it finds the question; a lawyer answers it where money or a dispute is
involved.

## Rules

1. **No license means no permission** (fact `sl-none`). Give published code a license, and don't
   use code without one.
2. **The owner chooses the license.** It can't be taken back for a version that is already out. An
   employer often owns what its people write.
3. **Read the license in the package you ship,** not only the registry's field, which its
   publisher typed.
4. **Ship the texts and notices of everything inside the artifact,** generated from the artifact at
   each release (fact `sl-notice`).
5. **Check a dependency's license before adding it,** with its own dependencies, and again at each
   upgrade: projects change licenses.
6. **Write licenses as SPDX expressions,** such as `Apache-2.0 OR MIT` (fact `sl-spdx`).
7. **Code is one kind of thing with a license.** Fonts, icons, photos, data sets, models and copied
   snippets are others.

### What each family asks

| Family | Examples | When you ship it |
|---|---|---|
| Permissive | MIT, BSD, ISC | Include the copyright line and the text (fact `sl-mit`) |
| Permissive, with patents | Apache-2.0 | That, plus the `NOTICE` file's contents, and mark the files you changed (fact `sl-apache`) |
| Copyleft per file | MPL-2.0 | Publish your changes to its files; yours stay yours (fact `sl-mpl`) |
| Copyleft per library | LGPL | Let the user swap in another version of the library |
| Copyleft per program | GPL | The whole program goes under the GPL, source included (fact `sl-gpl`). Mark what you changed, with a date (facts `kfk-gpl2`, `kfk-gpl3`) |
| Copyleft over a network | AGPL | The same, and a modified version offers its source to people who use it remotely (fact `sl-agpl`) |
| Source-available | BUSL-1.1, SSPL, "non-commercial" | Not open source. BUSL bars production use until its change date, unless a grant allows it (fact `sl-busl`) |

- **Running and changing GPL code inside one organization triggers nothing;** conveying it does
  (fact `sl-gpl-private`). A copy sent to a customer, or a program inside a machine you sell, is
  conveyed.
- **Direction matters.** Apache-2.0 code can go into a GPLv3 program. It doesn't fit GPLv2, and
  neither GPL fits inside an Apache-2.0 project (fact `sl-apache-gpl`). A program released under the
  GPL needs every library in it to fit.
- **`OR` is your choice; `AND` means both** (fact `sl-spdx`).
- **Creative Commons licenses aren't for software,** by Creative Commons' own word (fact
  `sl-cc-software`). They suit documents and pictures.

### A GPL library in a program that stays closed

In order of cost:

1. **Read its exact license.** It may be LGPL, or GPL with a linking exception, written
   `GPL-2.0-only WITH Classpath-exception-2.0`, which lets your program keep its own terms (fact
   `sl-gpl-linking`). Exceptions differ, so read the words.
2. **Use a permissive library instead.**
3. **Ask its author for a commercial license.** Only whoever holds all the copyright can sell one.
4. **Ship a separate GPL program beside yours,** started as a command. The GPL doesn't reach the
   other works in such an aggregate (fact `sl-gpl-aggregate`), but that program still comes with its
   license and source. The license draws no exact line for "separate": two programs that share data
   structures or can't run apart are a lawyer's question.

**Dynamic linking isn't a way around it.** The GNU Classpath authors' own words count linking
"statically or dynamically" as a combined work (fact `sl-gpl-linking`).

**GPLv3 inside a consumer product** also asks for what a buyer needs to install a changed version
(fact `sl-gpl-userproduct`).

### Writing it down

- **One `LICENSE` file at the root,** and an SPDX expression in the manifest. npm says
  `"license": "UNLICENSED"` where nobody gets rights, with `"private": true` (fact `sl-npm`).
- **Mixed licenses in one repository:** a line in each file, by REUSE, with the texts in `LICENSES/`
  (fact `sl-reuse`). A repository with one license doesn't need it.

```python
# SPDX-FileCopyrightText: 2026 Example Project Authors
# SPDX-License-Identifier: Apache-2.0
"""A module's docstring, below its license lines."""
```

- **`NOTICE` holds what a license requires, and nothing else** (fact `sl-notice`): thanks and
  dependency lists go elsewhere. Third-party texts go in `THIRD-PARTY-NOTICES.md` or in `LICENSE`.
- **A copied snippet** gets a comment with its source, author and license beside it.

### Contributions

- **Sign-off:** `git commit -s` states the Developer Certificate of Origin, that the contributor has
  the right to submit the work (fact `sl-dco`). It's one line, and needs no lawyer.
- **A contributor agreement** can also let the project change its license later. It costs
  contributors, and tells them that change is possible.

### Code an AI wrote

- **Who owns it:** the US Copyright Office says that prompts alone don't make the user its author;
  what a person selects, arranges or changes may be protected, case by case (fact `sl-ai`). Other
  countries differ. Keep a record of what people wrote where ownership matters.
- **Whose it might be:** a long passage may match known code, whose license comes with it. Search
  for a distinctive line, and turn on the tool's filter for public code where it has one.
- **The license on a model** covers the model. The terms of the service cover its output.

## Mistakes

- **"It's on GitHub, so it's free to use."** It's free to read (fact `sl-none`).
- **"MIT has no conditions."** The notice must travel with each copy (fact `sl-mit`). A minified
  bundle or a single-file program often loses it.
- **"We only use it internally, so any license will do."** True of the GPL; not of the AGPL with
  outside users, or of BUSL in production.
- **"The GPL forbids selling."** It doesn't. It gives the buyer the source and the same rights.
- **Relicensing a project with outside contributors** without asking each one.
- **A license invented or edited,** such as "MIT, but not for my competitors". It isn't open source
  (fact `sl-osd`), and nobody can review it.
- **A license list written once by hand.** It's wrong after the next upgrade.
- **Trusting a scanner's "unknown" as "fine".** Open the file.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Published with no license | A public repository or package with none | `GAP` | The owner chooses (rule 2) |
| Code with no license inside | A vendored file or dependency with none | `BLOCKER` | Ask its author, or replace it |
| Licenses that conflict | GPL or AGPL in closed or permissive work that ships | `BLOCKER` | Replace it, or change the outbound license |
| Notices missing | An installer, image, bundle or binary without its dependencies' texts | `BLOCKER` at release | Generate them (rule 4) |
| Statements that disagree | Manifest, `LICENSE` and README name different ones | `DRIFT` | One answer, in all three |
| Not an SPDX expression | `Apache`, `BSD`, `see LICENSE` | `DRIFT` | An identifier from the list (fact `sl-spdx-list`) |
| Assets with no source | Fonts, icons, photos, data sets | `GAP` | Source and license beside them |
| Source-available in production | BUSL or SSPL among the dependencies | `UNVERIFIABLE-HERE` | A person reads its grant |
| Headers nobody needs | REUSE lines in a private repository with one license | `OVER` | The `LICENSE` file is enough |

## Why

### A license, chosen by the owner

- **The reason:** copyright applies by default, so silence forbids use (fact `sl-none`).
- **What others do:** libraries lean to MIT and Apache-2.0 for reach. Apache-2.0 adds a patent
  grant. Projects that want changes back choose copyleft.
- **What it costs:** a permissive license lets a rival use the work and give nothing back. A
  copyleft one keeps some companies away.
- **When to choose differently:** private code needs a statement of who owns it, not a grant.

### Notices from the artifact

- **The reason:** the duty starts when a copy leaves you, for what is in that copy. Apache's rule:
  `LICENSE` and `NOTICE` "must exactly represent the contents of the distribution" (fact
  `sl-notice`). A list made from the repository names test tools that don't ship and misses what
  a container image adds.
- **What it costs:** a build step, and a person for each odd case.
- **When to choose differently:** software that never leaves you owes little, network copyleft
  aside.

### A program behind it

- **The reason:** with many products, one person's memory fails. ISO/IEC 5230 describes what a
  license compliance program needs (fact `sl-openchain`).
- **What it costs:** a policy, training and records.
- **When to choose differently:** one repository needs rules 1 to 7 and a check in CI, no more.

## Facts

Each named elsewhere in this module by its ID. Checked 2026-12-24. License texts are read from
SPDX's published copies.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sl-none` | No license, no right to copy | [GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) | "without a license, the default copyright laws apply" and "no one may reproduce, distribute, or create derivative works from your work" | 2026-12-24 | 2027-12-24 |
| `sl-mit` | MIT's one condition | [MIT](https://raw.githubusercontent.com/spdx/license-list-data/main/text/MIT.txt) | "shall be included in all copies or substantial portions of the Software" | 2026-12-24 | 2027-12-24 |
| `sl-apache` | Apache-2.0 section 4 | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0.txt) | "You must cause any modified files to carry prominent notices stating that You changed the files" and "must include a readable copy of the attribution notices contained within such NOTICE file" | 2026-12-24 | 2027-12-24 |
| `sl-apache-gpl` | Apache-2.0 goes into GPLv3, not the reverse | [Apache](https://www.apache.org/licenses/GPL-compatibility.html) | "Apache 2 software can therefore be included in GPLv3 projects" | 2026-12-24 | 2027-12-24 |
| `sl-notice` | What `LICENSE` and `NOTICE` hold | [Apache](https://infra.apache.org/licensing-howto.html) | "must exactly represent the contents of the distribution they reside in" and "Do not add anything to NOTICE which is not legally required." | 2026-12-24 | 2027-12-24 |
| `sl-mpl` | MPL-2.0 works per file | [Mozilla](https://www.mozilla.org/en-US/MPL/2.0/FAQ/) | "\"file-level\" copyleft is designed to encourage contributors to share modifications they make to your code" | 2026-12-24 | 2027-12-24 |
| `sl-gpl` | GPLv3 section 5(c): the whole work | [GPL-3.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/GPL-3.0-only.txt) | "You must license the entire work, as a whole, under this License to anyone who comes into possession of a copy." | 2026-12-24 | 2027-12-24 |
| `sl-gpl-private` | GPLv3 section 2: no conveying, no conditions | [GPL-3.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/GPL-3.0-only.txt) | "You may make, run and propagate covered works that you do not convey, without conditions" | 2026-12-24 | 2027-12-24 |
| `sl-gpl-linking` | Linking combines works; an exception can allow it | [Classpath exception](https://raw.githubusercontent.com/spdx/license-list-data/main/text/Classpath-exception-2.0.txt) | "Linking this library statically or dynamically with other modules is making a combined work based on this library." and "regardless of the license terms of these independent modules" | 2026-12-24 | 2027-12-24 |
| `sl-gpl-aggregate` | GPLv3 section 5: works shipped side by side | [GPL-3.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/GPL-3.0-only.txt) | "Inclusion of a covered work in an aggregate does not cause this License to apply to the other parts of the aggregate." | 2026-12-24 | 2027-12-24 |
| `sl-gpl-userproduct` | GPLv3 section 6: consumer products | [GPL-3.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/GPL-3.0-only.txt) | "must be accompanied by the Installation Information" | 2026-12-24 | 2027-12-24 |
| `sl-agpl` | AGPLv3 section 13: remote users | [AGPL-3.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/AGPL-3.0-only.txt) | "must prominently offer all users interacting with it remotely through a computer network" | 2026-12-24 | 2027-12-24 |
| `sl-busl` | BUSL-1.1: non-production use, then a change date | [BUSL-1.1](https://raw.githubusercontent.com/spdx/license-list-data/main/text/BUSL-1.1.txt) | "make non-production use of the Licensed Work" and "the fourth anniversary of the first publicly available distribution" | 2026-12-24 | 2027-12-24 |
| `sl-osd` | Open source can't bar a field of use | [OSI](https://opensource.org/osd) | "must not restrict anyone from making use of the program in a specific field of endeavor" | 2026-12-24 | 2027-12-24 |
| `sl-cc-software` | Creative Commons, on software | [CC FAQ](https://creativecommons.org/faq/) | "We recommend against using Creative Commons licenses for software." | 2026-12-24 | 2027-12-24 |
| `sl-npm` | npm's word for no rights granted | [npm](https://docs.npmjs.com/cli/v11/configuring-npm/package-json) | "if you do not wish to grant others the right to use a private or unpublished package under any terms" | 2026-12-24 | 2027-06-24 |
| `sl-spdx` | SPDX expressions: `AND`, `OR`, `WITH` | [SPDX 3.0.1](https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/) | "If required to simultaneously comply with two or more licenses, use the conjunctive binary" | 2026-12-24 | 2027-06-24 |
| `sl-spdx-list` | License list 3.29.0 | [SPDX](https://spdx.org/licenses/) | "3.29.0 2026-09-16" | 2026-12-24 | 2027-04-24 |
| `sl-reuse` | REUSE 3.3's folder and lines; tool 6.3.0 | [Spec](https://reuse.software/spec-3.3/), [PyPI](https://pypi.org/pypi/reuse/json) | "Each License File MUST be placed in the LICENSES/ directory in the root" and "\"version\":\"6.3.0\"" | 2026-12-24 | 2027-06-24 |
| `sl-dco` | What sign-off states | [DCO 1.1](https://developercertificate.org/) | "have the right to submit it under the open source license" | 2026-12-24 | 2027-12-24 |
| `sl-ai` | US Copyright Office, Part 2, 2025-01-29 | [Report, PDF](https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf) | "prompts alone do not provide sufficient human control to make users of an AI system the authors of the output" | 2026-12-24 | 2027-06-24 |
| `sl-openchain` | ISO/IEC 5230 | [OpenChain](https://openchainproject.org/license-compliance) | "defines the key requirements of a quality open source license compliance program" | 2026-12-24 | 2027-12-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| License texts, from SPDX's copies and Apache | What each asks | Verbatim copies allowed by each: short quotes |
| Apache Software Foundation, Mozilla, OSI, Creative Commons | Compatibility, notices, definitions | Apache-2.0; CC BY-SA 3.0; CC BY 4.0; CC BY 4.0: short quotes |
| SPDX, REUSE, npm, GitHub, OpenChain | Expressions, headers, manifests | CC BY 3.0; CC BY-SA 4.0; site terms; CC BY 4.0; CC BY 4.0: short quotes |
| US Copyright Office | AI and authorship | US government work |
| This repository's practice | Rules 2, 3, 5 and 7; snippets | Our own words |
