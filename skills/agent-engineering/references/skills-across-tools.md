# Skills that work in any AI tool

For a skill, or a set of them, that has to work in Codex, GitHub Copilot, Cursor, Gemini CLI,
Antigravity or opencode as well as Claude, and with a model run on your own PC: where each tool
looks, what each shows its model, what to write so any of them can follow it, and how to test it.
Writing the skill itself is the `skill-builder` module's; instruction files such as AGENTS.md are
the `agent-context-files` module's.

## Rules

1. **Keep to the open format.** Agent Skills began at Anthropic and is now an open standard that
   other tools read (fact `sat-standard`). Use its fields and folders only: a field one vendor added
   is ignored elsewhere, or stops the skill loading.
2. **Install once, in `~/.agents/skills`.** Codex, Copilot, Cursor, Gemini CLI, Antigravity and
   opencode all read it (facts `sat-codex-folders`, `sat-copilot`, `sat-cursor`, `sat-gemini`,
   `sat-antigravity`, `sat-opencode`). In a repository the folder is `.agents/skills`. Claude Code
   reads `~/.claude/skills` and `.claude/skills`, so link or copy from the one you keep.
3. **Give the skill a name that says its job.** Codex's command line lists names and locations
   alone, with no descriptions, from 0.176.0 (fact `sat-codex-names`): there, the name is all the
   model has to choose by.
4. **Keep each file it points to within 16,000 characters, and `SKILL.md` under 24,000 bytes.**
   claude.ai drops a longer file's middle (this catalog's test, 2026-10-26). Antigravity cuts a
   body it loads itself, and stops a read at 46,080 bytes (facts `sat-antigravity-body`,
   `sat-antigravity-read`).
5. **Say what to do, not which button to press.** "Open the module file and read it" works in every
   tool; "use the Read tool" names Claude's. The same goes for asking the person, searching the
   web and starting a helper.
6. **Where one product's feature is the point, name the product in the same paragraph,** and say
   what the others have in its place, or that they have none.
7. **Give paths from the skill's own folder.** A variable or a mount that one product sets is empty
   in the next.
8. **Write steps for a reader with no shell.** A chat app may have none: "run this, or give the
   person the command to run".
9. **Finding the skill isn't following it.** Test both: that each tool lists it, and that a model
   from another maker opens the right file and does what it says.
10. **Expect less from a small local model.** Give it fewer skills, or name the skill yourself. Its
    choice from a long list is the first thing to fail (see *Tested here*).
11. **Pin what you didn't write, and read it first.** A skill is instructions and scripts an agent
    follows. The format has no signing, so an installer proves where a skill came from, never that
    it's safe (fact `sat-gh-skill`).

## Installing the same skills everywhere

| Tool | One person | One repository | Look at what loaded |
|---|---|---|---|
| Codex | `~/.agents/skills` | `.agents/skills` | `/skills` |
| GitHub Copilot | `~/.agents/skills` or `~/.copilot/skills` | `.agents/skills`, `.github/skills` or `.claude/skills` | `copilot skill list` |
| Cursor | `~/.agents/skills`, the one folder both its surfaces read | `.agents/skills` | ask it which it has |
| Gemini CLI | `~/.agents/skills` or `~/.gemini/skills` | `.agents/skills`, in a folder you've trusted | `/skills list` |
| Antigravity | `~/.agents/skills`; `~/.gemini/config/skills` wins where a name is in both (fact `sat-antigravity`) | `.agents/skills` | its Skills page, under Plugins |
| opencode | `~/.agents/skills` or `~/.claude/skills` | `.agents/skills` or `.claude/skills` | ask it which it has |
| Claude Code | `~/.claude/skills`, or a plugin | `.claude/skills` | `/skills` |
| A chat with no skills | Attach `SKILL.md` and the module that fits | none | none |

On Windows, `~` is `C:\Users\<you>`. Keep one copy and link the other folder to it: a symbolic link
on Linux, or a directory junction on Windows, which needs no administrator rights. Both commands
stop if the second folder exists, so move what's in it first. Cursor and opencode read both folders,
and may list a skill once for each. Cursor's documentation now calls the product Grok Build; the
folders are the same, and its cloud agents don't get `~/.agents/skills` (fact `sat-cursor-cloud`).

```sh
mkdir -p ~/.agents ~/.claude
ln -sT ~/.claude/skills ~/.agents/skills
```

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents" | Out-Null
New-Item -ItemType Junction -Path "$HOME\.agents\skills" -Target "$HOME\.claude\skills"
```

At work, check first which AI tools the company allows and what may be shown to each. A skill that
holds company detail goes only where those answers allow.

### With GitHub's command line

`gh skill`, a preview in GitHub CLI 2.90 and later on Windows and Linux, installs from a GitHub
repository, updates what it installed, and pins to a tag or commit with `--pin` (fact
`sat-gh-skill`):

```sh
gh skill install OWNER/REPOSITORY --all --agent universal --scope user
```

- **Name the agent `universal`.** That fills `~/.agents/skills`. `gemini-cli`, `cursor`,
  `antigravity`, `github-copilot` and `opencode` each fill that tool's own folder instead, one more
  copy to keep.
- **Give the scope.** The default is the project you're in.
- **It adds where the skill came from to each `SKILL.md`,** so a hash of that file changes.

### In a chat app

| App | Who can upload | Limits |
|---|---|---|
| Claude | Free and paid plans, with code execution on (fact `sat-claude-plans`) | One ZIP a skill |
| ChatGPT | Business, Enterprise, Healthcare and Edu, if the workspace allows it (fact `sat-chatgpt`). The desktop app also reads `~/.agents/skills` | It scans each upload |
| Gemini | Anyone over 18 who's signed in; its page names no plan | One skill at a time, 100 files, 100 MB, `SKILL.md` under 10 MB; some file types fail, `.ts`, `.cs` and `.sql` among them, and scripts get no internet (fact `sat-gemini-app`) |

## Checking a skill

- **The format:** the standard's own checker, `agentskills validate <folder>`, from the
  `skills-ref` package. It reads the frontmatter and the names, never the advice.
- **The wording:** search the text for one product's names, such as Claude's `AskUserQuestion`,
  `WebFetch`, "Read tool", `CLAUDE_` variables and `/mnt/skills`, and look at each: does the
  paragraph say whose it is? Make that search a check in CI.
- **The listing:** in each tool, with the folder installed, ask it to list its skills. An empty home
  folder shows what a new user gets.
- **The behavior:** give a model from another maker the list and ten real requests. Count how often
  it opens the right skill, then the right module. One run says little: telling a skill picked half
  the time from one picked 70% of the time takes about 90 requests in each tool (our sum, at 95%
  confidence and 80% power).

## Tested here

On Linux, 2026-12-27, with this repository's 20 skills:

- **Found:** Codex CLI 0.180.0, Gemini CLI 0.74.1, Copilot CLI 1.0.129 and opencode 1.19.6 each
  listed all 20, and all but Copilot were tried through a linked folder too.
- **Opening the right module,** once given the skill's page: an open 9-billion-parameter model run
  on an ordinary processor did in 8 of 9 requests. A 4-billion one named the right module in 5 of
  12, and opened a file in 3.
- **Choosing the right skill** from the list of 20: the smaller model did in 11 of 36, and often
  answered with the same skill whatever was asked. The larger one was too slow to test beyond 5
  requests, where it did in 1.
- **Neutral wording against a tool's name,** in Claude Code on the same 56 requests: 48 as expected
  with "use the Read tool", and 47 twice over with "open the module file ... and read it". Neutral
  words cost nothing that could be measured.

Not tried: Cursor and Antigravity, whose folders come from their documentation, a hosted model from
another maker, and anything on Windows. `gh skill` 2.108.0 was tried from a local folder, not from a
repository.

## Mistakes

- **"It's an open standard, so it works everywhere."** The format is shared. The folders, what's
  listed, how much is read and whether there's a shell are each tool's own.
- **A description that carries what the name leaves out.** `release` that writes release notes is
  invisible in Codex's command line until it's called `write-release-notes`.
- **A copy per tool.** Three copies drift within a month. Keep one and link to it.
- **Blaming the skill when a workspace isn't trusted.** Gemini CLI skipped a repository's skills in
  a folder that wasn't, and said so only in its log.
- **What AI assistants get wrong:** Claude Code's folders and fields given as every tool's, and a
  tool said not to support skills because it didn't a year ago. Also that Claude Code can't read
  `AGENTS.md`: it can (fact `acf-agents-native`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Frontmatter | `agentskills validate` fails, or a vendor's field is in a shared skill | `BLOCKER` | Spec fields only |
| Product names | A tool, variable or path of one product, with no product named in the paragraph | `GAP` | Neutral words, or name whose it is |
| Size | `SKILL.md` over 24,000 bytes, or a module over 16,000 characters | `GAP` | Split it |
| Name | A name that needs its description to be understood | `DRIFT` | Rename, as a breaking change |
| No shell | A step that only works with one, with no other way given | `GAP` | Say what to give the person |
| Tested | "Works in any tool", with no other tool tried | `GAP` | List it in one, and run ten requests |

## Why

### Whether skills help at all

- **The evidence:** on 87 tasks, skills written by people raised the pass rate from 33.9% to 50.5%,
  and in every one of 18 pairings of model and tool. Those with at most three modules did better
  than exhaustive ones, and small models gained enough to match larger ones without (fact
  `sat-skillsbench`). It's one team's preprint, and doesn't test choosing from a long list, which is
  what failed here.

### One folder and neutral words

- **The advice:** one shared folder, the open format, and steps that name no product's functions.
- **The reason:** people change tools, and a company may allow a different one from the one used at
  home. Guidance that lives in one vendor's words has to be written again each time.
- **What others do, and why:** vendors document their own folder first, and add the shared one as an
  alias. Following each guide alone leaves a copy in every folder.
- **What it costs:** a feature one tool does well, such as running a command as the skill loads, has
  to be left out or given a plain second way.
- **When to choose differently:** a skill for one product, such as its settings, should name that
  product's features and say in its description that it's only for that.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sat-standard` | Agent Skills came from Anthropic and is an open standard other products use | [Agent Skills](https://agentskills.io/home) | "was originally developed by Anthropic, released as an open standard, and has been adopted by a growing number of agent products" | 2026-12-27 | 2027-06-27 |
| `sat-codex-folders` | Codex reads `.agents/skills` from the folder it starts in up to the repository's root, and the user's own | [Codex: build skills](https://developers.openai.com/codex/skills) | "Codex scans .agents/skills in every directory from your current working directory up to the repository root" | 2026-12-27 | 2027-03-27 |
| `sat-codex-names` | Codex CLI lists no descriptions from 0.176.0 unless `omit_skill_descriptions = false` is set | [Codex: build skills](https://developers.openai.com/codex/skills) | "Starting in 0.176.0, the default list includes only names and locations." and "set omit_skill_descriptions = false under [features] in ~/.codex/config.toml" | 2026-12-27 | 2027-03-27 |
| `sat-copilot` | Copilot's project and personal folders | [GitHub: about agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | "stored in your repository (.github/skills, .claude/skills, or .agents/skills)" and "(~/.copilot/skills or ~/.agents/skills)" | 2026-12-27 | 2027-03-27 |
| `sat-cursor` | Cursor's two surfaces share one folder | [Cursor: skills](https://cursor.com/docs/skills) | "~/.agents/skills/ is the only directory both surfaces read" | 2026-12-27 | 2027-03-27 |
| `sat-gemini` | Gemini CLI reads the shared folders as aliases | [Gemini CLI: skills](https://geminicli.com/docs/cli/skills/) | "Located in ~/.gemini/skills/ or the ~/.agents/skills/ alias." | 2026-12-27 | 2027-03-27 |
| `sat-antigravity` | Antigravity reads the shared folder, after its own | [Antigravity: skills](https://antigravity.google/docs/skills) | "Takes precedence over ~/.agents/skills/ when names match." | 2026-12-27 | 2027-03-27 |
| `sat-antigravity-read` | One read returns at most 800 lines or 46,080 bytes | [Antigravity: skills](https://antigravity.google/docs/skills) | "each file read returns at most 800 lines or 46,080 bytes" | 2026-12-27 | 2027-03-27 |
| `sat-antigravity-body` | A body it loads itself is cut at 24,000 bytes, from the bottom | [Antigravity: skills](https://antigravity.google/docs/skills) | "at 24,000 bytes from the bottom, keeping the top of the file" | 2026-12-27 | 2027-03-27 |
| `sat-cursor-cloud` | Its cloud agents get only skills synced from `~/.cursor/skills` | [Cursor: skills](https://cursor.com/docs/skills) | "not copy ~/.agents/skills/ or unsynced local skills to Cloud Agents" | 2026-12-27 | 2027-03-27 |
| `sat-gh-skill` | `gh skill` needs GitHub CLI 2.90, pins, and vouches for nothing | [GitHub changelog](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/) | "Pinned skills are skipped during updates" and "They are not verified by GitHub and may contain prompt injections, hidden instructions, or malicious scripts." | 2026-12-27 | 2027-03-27 |
| `sat-claude-plans` | Claude: every plan | [Claude Help Center](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | "Skills are available for users on Free, Pro, Max, Ultra, Team, and Enterprise plans." | 2026-12-27 | 2027-03-27 |
| `sat-chatgpt` | ChatGPT: business and school plans; Codex and the desktop app apart | [OpenAI Help Center](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | "Skills are available to eligible ChatGPT Business, Enterprise, Healthcare, and Edu users" | 2026-12-27 | 2027-03-27 |
| `sat-gemini-app` | The Gemini app's limits | [Gemini Apps Help](https://support.google.com/gemini/answer/18977944?hl=en) | "Scripts that require internet access or external API calls are blocked when skills run." and "You can only upload one skill at a time to Gemini Apps." | 2026-12-27 | 2027-03-27 |
| `sat-skillsbench` | Skills people wrote raised the pass rate (SkillsBench, preprint, v4) | [arXiv](https://arxiv.org/abs/2602.12670) | "Curated Skills raise the average pass rate from 33.9% to 50.5%" and "Focused Skills with at most three modules outperform larger or exhaustive bundles" | 2026-12-27 | 2027-06-27 |
| `sat-opencode` | opencode reads Claude's folders and the shared ones | [opencode: skills](https://opencode.ai/docs/skills/) | "~/.claude/skills, ~/.agents/skills" | 2026-12-27 | 2027-03-27 |

## Sources

| Source | Used for | License and use |
|---|---|---|
| [Agent Skills](https://agentskills.io/) | The format, its checker | Apache-2.0 code, CC BY 4.0 docs; short quotes |
| Anthropic, OpenAI, GitHub, Cursor, Google and opencode documentation, linked above | Folders and limits | Short quotes, our own words, linked |
| SkillsBench, arXiv 2602.12670 | Whether skills help | CC BY 4.0; short quotes, attributed |
