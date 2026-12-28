# A project's front page

Read this for a README that has to represent whoever publishes it: what a visitor sees first,
badges, pictures, claims a reader can check, tone, and how to look the page over before it ships.
The same bar holds for any page the public opens: a changelog, a security policy, a guide.

The sections every README has, and their order, are `markdown-format`'s; plain words and claims,
`writing-style`; the pages behind the README, `documentation`. Colors, contrast and charts are the
`visual-design` skill's.

Start from this skill's template, `assets/readme/README-template.md`. The skill's own repository is
the worked example: <https://github.com/Samscreen/claude-code-skills#readme>.

## Rules

1. **Answer three questions on the first screen:** what it does, for whom, and who stands behind it.
   A visitor often sees the README first (fact `pf-first`) and decides there.
2. **Show it once, with something true.** One picture of a real request and its result, a real
   screen or real output. A logo wall, a count of features or a chart of nothing much says you had
   no example.
3. **Give every claim somewhere to check it.** "Tested" links to the tests, "signed" to the release.
   A claim with nowhere to point comes out.
4. **State the limits on the same page,** in plain words: what hasn't been tried, and what it
   doesn't replace. It's the line that makes the rest believable.
5. **Installing takes one copy and paste,** and comes right after the first screen.
6. **Use a badge only for something live or legal:** checks, the release, a scheduled job, the
   license. Four is plenty, and each links to what it reports.
7. **Write a picture's words out again in its `alt` text,** and give it a light and a dark version.
   Look at it 360 pixels wide: where its smallest words are smaller than the page's own text, add
   a narrow version.
8. **Leave out numbers that drift,** such as how many modules or tests there are, unless a check
   fails when they're wrong.
9. **Sound like a capable colleague:** warm, direct and exact. No "blazing fast", no exclamation
   marks, no joke at a reader's expense, and no emoji standing in for words.
10. **Look at the page before it ships,** as in the list below. Correct Markdown can still look
    wrong.

### A picture for light, dark and phone

A `picture` element lists the versions, and GitHub shows the one that matches the reader's theme
(fact `pf-picture`). Use the project's own files, by relative path (fact `pf-relative`):

```html
<p>
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/images/example-narrow-dark.svg">
    <source media="(max-width: 600px)" srcset="docs/images/example-narrow-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/example-dark.svg">
    <img alt="Everything the picture says, in words." src="docs/images/example-light.svg">
  </picture>
</p>
```

Draw each on its own filled background, so it stays readable if the wrong one is served.

### Before it ships

- [ ] Read it on GitHub on your branch: light theme, dark theme, and a phone's width.
- [ ] A person who doesn't know the project says what it does after one screen. An AI session with
      nobody to ask gives a fresh session that screen alone, asks it, and says that's what it did.
- [ ] Every command was run as written, on each system named. The page says which weren't.
- [ ] Every link opens, section links included, signed out where the page is public.
- [ ] Every claim was followed to its proof.
- [ ] No private name, path, host or customer, in the words or the pictures.
- [ ] The repository's description and topics on GitHub say the same thing as the first line.

## Mistakes

- **A page written for its author:** the history, the architecture, then how to use it.
- **Claims with no proof:** "production-ready", "enterprise-grade", "trusted by teams". AI
  assistants write these unasked. Say what was run instead.
- **A row of badges for tools used:** they tell a visitor nothing they can act on.
- **"Works everywhere"** where one system was tried. Say "written for" and list what was tried.
- **A table with four columns of prose.** On a phone each word gets its own line. Two columns, one
  line each.
- **Polishing the README and leaving what it links to.** The next click undoes the impression.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| The first screen answers | What, for whom and by whom, before the first section | `GAP` | Rule 1 |
| Claims have proof | Each claim's link, followed | `GAP`; `BLOCKER` where a security claim is false | Link it, or take it out |
| Links and sections resolve | Relative links and `#` links against files and headings | `DRIFT` | Fix it, and add a test |
| Pictures have words and a dark version | `alt` text, and the page in both themes | `GAP` for no `alt`; `DRIFT` otherwise | Rule 7 |
| Private detail on a public page | Names, hosts, paths and customers | `BLOCKER` | Remove it, and check the history |

## Why

### Show, then prove, then admit

- **The advice:** one true example, claims with links, and the limits.
- **The reason:** a visitor can't judge the code in a minute, and can judge whether a page tells the
  truth. This is our judgment, from rewriting our own; we haven't measured it.
- **What others do, and why:** a tool sold on speed often opens with a benchmark chart, as uv's does
  (fact `pf-uv`). Do that where a measured number is your reason too.
- **What it costs:** a picture to keep true, so test it against what it shows.
- **When to choose differently:** an internal tool with five users needs a short page with the
  sections and no picture.

### Few badges

- **The advice:** only live or legal ones.
- **The reason:** a badge is a claim that updates itself. One that can't change is decoration, and a
  red one left red says nobody looks.
- **What it costs:** most come from a third-party service, which can be down.
- **When to choose differently:** a package on several registries may show each one's version.

## Facts

What GitHub does, each named elsewhere in this module by its ID. Checked 2026-12-28.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pf-first` | GitHub: visitors often see the README first | [About READMEs](https://raw.githubusercontent.com/github/docs/main/content/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes.md) | "A README is often the first item a visitor will see when visiting your repository." | 2026-12-28 | 2027-12-28 |
| `pf-relative` | GitHub: relative links for the repository's own images | [Basic formatting](https://raw.githubusercontent.com/github/docs/main/content/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax.md) | "When you want to display an image that is in your repository, use relative links instead of absolute links." | 2026-12-28 | 2027-12-28 |
| `pf-picture` | GitHub supports `picture` with `prefers-color-scheme` | [Basic formatting](https://raw.githubusercontent.com/github/docs/main/content/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax.md) | "HTML element is supported." | 2026-12-28 | 2027-12-28 |
| `pf-uv` | uv's README opens with a benchmark chart | [uv](https://raw.githubusercontent.com/astral-sh/uv/main/README.md) | "Shows a bar chart with benchmark results." | 2026-12-28 | 2027-12-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| [GitHub's documentation](https://github.com/github/docs) | READMEs and images | CC-BY-4.0: short quotes |
| This repository's README, rewritten 2026-12-28 | The example, and the order of the rules | Our own |
