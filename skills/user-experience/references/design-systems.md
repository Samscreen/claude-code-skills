# Design systems

Read this for keeping many screens consistent: shared components and patterns, a component
inventory, when to add a component, rules a linter enforces, a catalog such as Storybook, picture
tests, deprecating a component, and screens written by AI assistants, with MCP servers, DESIGN.md
and AGENTS.md. It ends with what a team of one to three should copy.

What one form, table or window does is `forms`', `tables-and-grids`' or `interface-patterns`'.
Color, spacing and type tokens are `visual-theme`'s, the words `interface-text`'s, and running
picture tests `testing`'s `screenshot-tests`. What goes in an agent's instructions is `agent-context-files`'.

## Rules

1. **List what you have before building anything.** Every button, table, dialog, form and message
   style in use, with a count: the US government's guide starts there too (fact `dsys-uswds-list`).
2. **One shared component per job, in one folder,** and screens built only from it. The second
   screen that needs a thing is when it moves there.
3. **Add a component only if it's useful and unique,** which is GOV.UK's test: evidence that several
   screens need it, and nothing there does the job (fact `dsys-govuk-criteria`). Otherwise add an
   option to the one you have, or say no.
4. **Write down four things for each:** when to use it and when not, its look, its code, and its
   keyboard and screen reader behavior. Carbon requires all four (fact `dsys-carbon-four`).
5. **Record patterns as well as parts:** how a form is laid out, what deleting looks like, how a
   list says it's empty. Two screens can use the same button and still not work alike.
6. **Make the linter say it,** not a document: no raw colors, no raw `<button>` outside the shared
   folder. It holds people and AI assistants alike.
7. **Give every component a page showing each state,** and use that page for the picture tests:
   empty, filled, wrong, loading, disabled, long text.
8. **Mark what's going away,** with what replaces it, and let the linter flag new uses. Count what's
   left, and delete at zero.
9. **Tell an AI assistant to look before it builds:** where the components are, that it must reuse
   them, and the lint command that checks. Three lines in the agent file beat a long guide.
10. **Take a published system before making your own,** and change its tokens, not its parts.

### What five public systems hold, and how they keep it

| System | Holds | How it stays consistent |
|---|---|---|
| GOV.UK | Styles, components, patterns | Published criteria, a trial status, picture tests in Percy (facts `dsys-govuk-criteria`, `dsys-govuk-trial`, `dsys-govuk-percy`) |
| USWDS (US government) | Principles, guidance, code, in levels | Anyone proposes; 45 days of comment (facts `dsys-uswds-list`, `dsys-uswds-comment`) |
| Carbon (IBM) | Components, patterns | A checklist, Storybook stories, Chromatic pictures, a token linter (facts `dsys-carbon-check`, `dsys-carbon-pictures`, `dsys-carbon-lint`) |
| Primer (GitHub) | Components, internal components, patterns | Playwright pictures and accessibility checks, ESLint rules; no outside contributions (facts `dsys-primer-tests`, `dsys-primer-staff`) |
| Atlassian | Components, tokens, guidance as typed data | Lint rules, and one source feeding site, server and skill (facts `dsys-atl-schema`, `dsys-atl-lint`) |

All five publish theirs, so read the page for the component you're building before you draw one.
Carbon says some of its own parts don't meet its checklist yet (fact `dsys-carbon-check`): a
checklist is where you're going, not a gate that shuts out everything today.

### For a team of one to three

Do these, in this order, and stop when screens stop drifting:

1. **The list,** in an afternoon: open each screen, note each kind of control. Expect several
   buttons that do one job.
2. **One folder of shared components,** the most repeated first. Move screens as you touch them.
3. **Two lint rules,** below, failing the build.
4. **One page with every component in every state.** In a small app that's a plain page behind a
   development flag. Storybook earns its upkeep at about 20 components (our estimate).
5. **Picture tests of that page,** not of every screen.
6. **Three lines for AI assistants** in the agent file.

Leave out a separate package, a version number, a contribution process, a design-tool copy of each
component and your own MCP server. Those serve many teams.

### Rules a linter can hold

No plugin is needed. Run with ESLint 10.17.0 and Stylelint 18.3.0 on 2026-12-26: each flagged a raw
`<button>`, an inline style, a hex, a named color and `rgb()`, and passed the shared component.

```javascript
// eslint.config.js
export default [
  {
    files: ["src/**/*.jsx"],
    ignores: ["src/ui/**"],
    languageOptions: { parserOptions: { ecmaFeatures: { jsx: true } } },
    rules: {
      "no-restricted-syntax": [
        "error",
        {
          selector: "JSXOpeningElement[name.name=/^(button|input|select|dialog)$/]",
          message: "Use the shared component in src/ui.",
        },
        { selector: "JSXAttribute[name.name='style']", message: "Use a class and a token." },
      ],
    },
  },
];
```

```json
{
  "rules": {
    "color-no-hex": true,
    "color-named": "never",
    "function-disallowed-list": ["rgb", "rgba", "hsl", "hsla"]
  },
  "overrides": [{ "files": ["src/ui/tokens.css"], "rules": { "color-no-hex": null } }]
}
```

TypeScript files need a TypeScript parser. On a large codebase, start with changed files.

### Screens written by AI assistants

Atlassian names the failure: agents copy outdated patterns, miss accessibility rules and invent
components that don't exist (fact `dsys-atl-fail`). Ways to give one the system, cheapest first:

| Way | Use it when | Cost |
|---|---|---|
| Lines in the agent file, and lint | Always | A few lines |
| A skill that says where to look | The rules outgrow the agent file | A file to keep true |
| Storybook's skills or MCP server | You have Storybook 11 | Storybook now recommends skills for most setups (fact `dsys-sb-skills`) |
| The system's own MCP server | You use that system | A program to trust and update |
| DESIGN.md | A prototype, or a tool that can't read your code | Rebuilds parts instead of reusing them |

| MCP server or tool | Version, 2026-12-26 | Notes |
|---|---|---|
| `@primer/mcp` | 1.1.4 | Runs locally; checks CSS for tokens (fact `dsys-primer-mcp`) |
| `@atlaskit/ads-mcp` | 3.0.8 | Runs locally (fact `dsys-ads-version`) |
| Carbon MCP | Hosted by IBM | Needs an IBMid sign-in (fact `dsys-carbon-mcp`) |
| `@storybook/addon-mcp` | 11.1.0 | In Storybook's own dev server (fact `dsys-sb-version`) |
| Figma Code Connect | 2.2.0 | Links Figma parts to code; template files are the kept way (facts `dsys-figma-version`, `dsys-figma-templates`) |

An MCP server runs with the agent's rights and feeds it text: treat it as `ai-agent-security` says.

**The numbers are Atlassian's own,** from its system and its prompts. Its MCP server, against none:
4.9% more accurate code, 34% faster (fact `dsys-atl-fail`). DESIGN.md alone, against its server
and skill, on one log-in screen: about 92% more tokens. It says not to take that as
conclusive (fact `dsys-atl-designmd`). By September it had its skill call a command-line tool first
and the server second: 8% faster, with 8% fewer tokens (fact `dsys-atl-cli`).

## Mistakes

- **A new button because the old one was nearly right.** Add the option.
- **A document nobody runs.** Rules in prose drift; Atlassian calls documentation that has drifted
  from the code worse than none (fact `dsys-atl-schema`).
- **Passing lint and calling it consistent.** Lint sees colors and tags, not two ways to delete.
- **Pasting a whole system into the agent's instructions.** It costs tokens on every task and goes
  stale. Point to it.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Two parts, one job | Count each kind of button, table, dialog and message | `DRIFT` | One shared component |
| Raw controls and colors in screens | Run the lint rules above | `DRIFT` | The component, the token |
| Two ways to do one task | Delete, save and search on three screens | `DRIFT` | One written pattern |
| No page of states | No catalog, or only the happy state | `GAP` | One page, every state |
| A deprecated part still added | Its uses over the last months | `GAP` | A lint rule naming the new one |
| Agent instructions silent on components | The agent file has no path and no lint command | `GAP` where agents write screens | Three lines |
| A system bigger than its product | A package, a process and a site for one app | `OVER` | The list for small teams |
| Parts copied from a public system | Forked code, no version | `MIRROR` | Depend on it, theme it |

## Why

- **The reason:** people learn a program once if every screen works alike. Each odd one is learned
  again, and fixed again: a flaw in five dialogs is five bugs.
- **What others do:** the five differ in size and agree on the core: shared parts, written use,
  accessibility in the definition, and machines checking it.
- **What it costs:** the first shared table takes longer than the third pasted one saves. After
  that, a change to a shared part reaches every screen, so its picture tests have to be good.
- **When to choose differently:** one screen, or a throwaway tool, needs a component library off the
  shelf and nothing here. A native desktop app has most of this from its platform: use the
  platform's controls and keep rules 1, 5 and 8.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `dsys-govuk-criteria` | GOV.UK: useful and unique, with evidence | [Contribution criteria](https://design-system.service.gov.uk/community/contribution-criteria/) | "would be useful and unique" and "It does not replicate something already in the Design System." | 2026-12-26 | 2027-12-26 |
| `dsys-govuk-trial` | GOV.UK: a trial status for parts not yet proven | [Component statuses](https://design-system.service.gov.uk/community/component-lifecycle-statuses/) | "will move to stable status if we do not receive any negative feedback" | 2026-12-26 | 2027-06-26 |
| `dsys-govuk-percy` | GOV.UK Frontend: pictures sent to Percy in CI | [Workflow](https://raw.githubusercontent.com/alphagov/govuk-frontend/main/.github/workflows/screenshots.yml) | "name: Percy screenshots" | 2026-12-26 | 2027-06-26 |
| `dsys-uswds-list` | USWDS: list the components in use; adopt in levels | [Maturity model](https://designsystem.digital.gov/maturity-model/) | "Make a list of the components your current site uses." and "You should follow the UX guidance even if you don’t use USWDS code." | 2026-12-26 | 2027-12-26 |
| `dsys-uswds-comment` | USWDS: 45 days of comment | [Contribute](https://designsystem.digital.gov/about/contribute/) | "45-day comment period" | 2026-12-26 | 2027-06-26 |
| `dsys-carbon-four` | Carbon: four kinds of guidance each | [Contributing](https://carbondesignsystem.com/contributing/overview/) | "All components and patterns require usage, style, code, and accessibility guidance" | 2026-12-26 | 2027-06-26 |
| `dsys-carbon-check` | Carbon's checklist, not yet met by all | [Checklist](https://carbondesignsystem.com/contributing/component-checklist/) | "Component styles do not contain magic numbers or colors that are not tokenized." and "not all published assets currently meet these requirements" | 2026-12-26 | 2027-06-26 |
| `dsys-carbon-pictures` | Carbon: Chromatic on its stories | [Testing](https://raw.githubusercontent.com/carbon-design-system/carbon/main/docs/testing.md) | "Chromatic is used for visual regression testing of Storybook stories." | 2026-12-26 | 2027-06-26 |
| `dsys-carbon-lint` | Carbon's token linter, 5.1.0 | [npm](https://registry.npmjs.org/stylelint-plugin-carbon-tokens) | "\"latest\":\"5.1.0\"" | 2026-12-26 | 2027-06-26 |
| `dsys-carbon-mcp` | Carbon MCP: hosted, signed in | [Setup](https://carbondesignsystem.com/getting-started/carbon-mcp/onboarding-and-setup) | "Carbon MCP uses IBMid (w3id for IBMers) for authentication." | 2026-12-26 | 2027-03-26 |
| `dsys-primer-tests` | Primer: pictures and accessibility by Playwright | [Testing](https://raw.githubusercontent.com/primer/react/main/contributor-docs/testing.md) | "to run visual regression tests against our components along with automated accessibility checks." | 2026-12-26 | 2027-06-26 |
| `dsys-primer-staff` | Primer: staff only | [Contribute](https://primer.style/product/contribute/) | "we are not looking for external contributions from non-GitHub staff" | 2026-12-26 | 2027-06-26 |
| `dsys-primer-mcp` | Primer's server checks CSS for tokens | [Primer MCP](https://primer.style/product/getting-started/foundations/mcp/) | "Checks CSS for Primer token usage." | 2026-12-26 | 2027-03-26 |
| `dsys-ads-version` | Atlassian's server | [npm](https://registry.npmjs.org/@atlaskit/ads-mcp) | "\"latest\":\"3.0.8\"" | 2026-12-26 | 2027-03-26 |
| `dsys-atl-fail` | Atlassian: how agents fail, and its own figures for its server | [2026-06-02](https://www.atlassian.com/blog/ai-at-work/teaching-ai-to-speak-our-design-language) | "Agents find outdated patterns, miss accessibility requirements, or invent components" and "4.9% more accurate code" and "34% faster" | 2026-12-26 | 2027-06-26 |
| `dsys-atl-schema` | Atlassian: guidance typed beside the code | [2026-06-02](https://www.atlassian.com/blog/ai-at-work/teaching-ai-to-speak-our-design-language) | "Schemas live in TypeScript files alongside the code." and "Documentation that drifts from the codebase is worse than no documentation at all" | 2026-12-26 | 2027-06-26 |
| `dsys-atl-designmd` | Atlassian's own test of DESIGN.md | [2026-06-15](https://www.atlassian.com/blog/how-we-build/atlassians-design-md-is-here-what-we-learned-testing-portable-design-context-in-practice) | "~92% more tokens" and "These results should not be seen as conclusive" and "more likely to re-create components rather than use the existing system" | 2026-12-26 | 2027-06-26 |
| `dsys-atl-lint` | Atlassian: lint for people and agents | [2026-06-15](https://www.atlassian.com/blog/how-we-build/atlassians-design-md-is-here-what-we-learned-testing-portable-design-context-in-practice) | "for humans and agents alike with no token spend at all" | 2026-12-26 | 2027-06-26 |
| `dsys-atl-cli` | Atlassian's own figures, command line against server | [2026-09-16](https://www.atlassian.com/blog/ai-at-work/giving-ai-agents-design-system-context-from-the-terminal-what-we-learned-building-a-cli) | Checked by hand, 2026-12-26: “Sessions completed 8% faster” and “surfaces the CLI command by default” | 2026-12-26 | 2027-06-26 |
| `dsys-sb-skills` | Storybook 11: skills over MCP for most | [Storybook MCP](https://storybook.js.org/docs/ai/mcp/overview) | "For most setups, we recommend skills." | 2026-12-26 | 2027-03-26 |
| `dsys-sb-version` | Storybook's MCP addon | [npm](https://registry.npmjs.org/@storybook/addon-mcp) | "\"latest\":\"11.1.0\"" | 2026-12-26 | 2027-03-26 |
| `dsys-figma-version` | Code Connect | [npm](https://registry.npmjs.org/@figma/code-connect) | "\"latest\":\"2.2.0\"" | 2026-12-26 | 2027-03-26 |
| `dsys-figma-templates` | Code Connect: template files only | [Figma](https://developers.figma.com/docs/code-connect/html/) | "Template files are now the only actively maintained way of using Code Connect." | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| GOV.UK Design System and Frontend | Criteria, trial status, pictures | OGL v3.0; MIT: short quotes |
| USWDS | Inventory, levels, comment | Mostly CC0: short quotes |
| Carbon; Primer | Checklists, tests, servers | Apache-2.0; MIT: short quotes |
| Atlassian blog; Storybook and Figma docs | Agents and design systems | All rights reserved; MIT; all rights reserved: short quotes |
| npm registry | Versions | Metadata: our words |
