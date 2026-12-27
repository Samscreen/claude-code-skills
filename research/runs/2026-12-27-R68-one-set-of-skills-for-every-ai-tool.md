# Verification: R68 one set of skills for every AI tool (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the modules `skills-across-tools` and `agent-context-files`. Of 17 claims, 11 were
verified, 5 were contradicted in whole or part, and 1 couldn't be verified and isn't used. 3 more rows are gaps
the report left that a source or a run filled. GitHub's `gh skill` was run here on Linux from a local folder; its
install from a repository needs an interface these sessions may not use, so that wasn't tried. Nothing ran on Windows.

| Claim | Result | Source opened |
|---|---|---|
| Claude Code reads `AGENTS.md` itself from 2.1.277, unless a `CLAUDE.md` or `CLAUDE.local.md` is there or above | verified; "above" matters, and `~/.claude/CLAUDE.md` doesn't count. Some sessions still can't, so an import stays the safe form | Claude Code: memory |
| That this was news here | contradicted: the standard and `agent-context-files` already said so; the module now says it first | This repository |
| Codex's command line lists names and locations only from 0.176.0, within 2% of the context or 8,000 characters | verified | OpenAI: build skills |
| The Agent Skills format has six fields, no version field and no signing | verified | Agent Skills specification |
| Cursor's documentation now describes "Grok Build", with the same folders | verified; its cloud agents don't get `~/.agents/skills`. Who owns what isn't stated here | Cursor: skills |
| Gemini CLI was replaced by Antigravity CLI for unpaid users on 2026-06-18 | verified; already recorded | Gemini CLI docs |
| The Gemini app's limits: 100 files, 100 MB, `SKILL.md` under 10 MB, one at a time, no internet, some file types refused | verified | Gemini Apps Help |
| The Gemini app's skills need Google AI Pro or Ultra on a personal account | contradicted: the page lists only being 18 and signed in | Gemini Apps Help, computer page |
| Which ChatGPT plans can upload skills is contested | contradicted: OpenAI's page names Business, Enterprise, Healthcare and Edu, subject to workspace settings; Codex and the desktop app are separate | OpenAI Help Center |
| Claude's Free plan is contested | contradicted: the help page lists Free with the paid plans, with code execution on | Claude Help Center |
| Context files made by a model lowered success on average; cost rose by over 20% | verified; already recorded from the third version of the paper | arXiv 2602.11988 |
| SkillsBench: 33.9% to 50.5% with skills people wrote, best with at most three modules | verified | arXiv 2602.12670, abstract |
| Emphasis probably won't fix a line that's missed; a hook will | verified; already recorded | Claude Code: best practices |
| `gh skill` needs GitHub CLI 2.90 and pins to a tag or commit | verified | GitHub changelog; 2.108.0 run here |
| Its `--agent` values include `gemini` | contradicted: `gemini-cli`, and about 50 others | `gh skill install --help`, 2.108.0 |
| Where `gh skill` puts a skill, not covered | filled by a run: `universal` and `codex` fill `~/.agents/skills` at user scope; the other six we tried each fill their own tool's folder | Run here |
| What `gh skill` changes in a skill, not covered | filled by a run: it rewrites `SKILL.md`'s frontmatter and adds where the skill came from under `metadata`; the result still passes the format's checker | Run here |
| Whether Claude Code reads `.agents/skills`, not found | filled: its page names only `.claude/skills` and `~/.claude/skills` | Claude Code: skills |
| About 90 runs a tool to tell 50% from 70% | verified by working it out again: 91 at 95% confidence and 80% power | Worked here |
| The report's sync tools, wording study and headless flags | unverifiable: secondary sources or search extracts; not used | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R68 · FORM: research-result v1
Save as: R68-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R68: One set of skills and rules for every AI tool (state on 27 December 2026)

The single most important correction: Claude Code no longer needs an import line to read AGENTS.md. Since v2.1.277 it reads AGENTS.md by default whenever no CLAUDE.md or CLAUDE.local.md exists, and the moment either exists AGENTS.md stops loading.\[1\] So a repository that adds a CLAUDE.md must import AGENTS.md or change a setting. The second most important finding is that the ground has moved under two tools this year. Cursor's documentation now serves as "Grok Build" docs on a "SpaceXSI Docs" site.\[2\] For Gemini CLI, a banner says unpaid-tier and Google One users were moved to Antigravity CLI on 18 June 2026.\[3\] Re-check both before writing anything tool-specific about them.

Modules affected: `skills-across-tools`, `agent-context-files`.

Verification legend used throughout. **Opened** means the quote was copied from a page opened in this run. **Opened (sub-run)** means a page opened by this run's research sub-agent. **Snippet only** means the claim came from a search-result summary and the page was never opened; under rule 12 it does not count as a source, and it is repeated in section 9 for re-checking.

## 1. Summary

- **Claude Code reads AGENTS.md natively (v2.1.277+), but only when no CLAUDE.md, .claude/CLAUDE.md or CLAUDE.local.md exists in the working directory or above.** A personal CLAUDE.local.md silently switches AGENTS.md off.\[1\] Keep `@AGENTS.md` as the first line of any CLAUDE.md you add. The alternative is the `claude-md-and-agents-md` setting, which is per machine. (Opened.)
- **Codex CLI 0.176.0+ shows the model only skill names and locations, not descriptions, by default.** Implicit selection keys on the name. Name skills after the task they do (`write-release-notes`, not `release`). To bring descriptions back, set `omit_skill_descriptions = false`.\[4\]\[5\] (Opened.)\[5\]
- **Codex's skill-list budget is 2% of the context window, or 8,000 characters if the window is unknown.** You can raise it to at most 10,000 tokens with `skills.max_context_tokens`. When the list overflows, descriptions are shortened first and then skills are dropped with a warning.\[5\]\[6\] (Opened.)\[5\]
- **The Agent Skills specification is unchanged in shape.** It requires `name` (max 64 characters, lowercase, hyphens, matching the folder) and `description` (max 1,024 characters). The optional fields are `license`, `compatibility` (max 500), `metadata` (string-to-string map) and experimental `allowed-tools`. The body is recommended to stay under 500 lines and under 5,000 tokens. The spec defines no version field and no signing.\[7\] (Opened.)
- **Cursor's documentation now redirects to Grok Build / "SpaceXSI Docs".** The Agents Window reads `.agents/skills/` and `.cursor/skills/`, plus `.claude/skills/` and `.codex/skills/` for compatibility.\[8\]\[9\] The Terminal UI reads `.grok/skills/` and `~/.agents/skills/`. Only `~/.agents/skills/` is read by both. (Opened.)\[2\] The ownership and rebrand story is unverified (see section 9).
- **Gemini CLI: "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."** (Opened.)\[3\] If your company or home account is on those tiers, test in Antigravity, not Gemini CLI.
- **The Gemini app accepts uploaded skills, with hard limits:** at most 100 files and 100 MB per skill, SKILL.md under 10 MB, one skill per upload. Scripts that need internet access or external APIs are blocked. `.ts`, `.tsx`, `.jsx` and similar files are rejected. (Opened.)\[10\] Per a snippet, the feature needs a personal account with Google AI Pro or Ultra, and work and school accounts are excluded.\[11\]
- **ChatGPT: standalone skills work in the ChatGPT desktop app, Codex CLI and the IDE extension.** Skills bundled in plugins also reach ChatGPT on web, desktop and mobile. (Opened.)\[5\] Which plans can upload skills in ChatGPT itself is **contested** (section 9).
- **Context files are not free.** Gloaguen, Mündler, Müller, Raychev and Vechev (ETH Zurich and LogicStar.ai; arXiv 2602.11988, preprint dated 13 Feb 2026) tested 4 agents on 438 tasks. LLM-generated context files lowered success in 5 of 8 settings, by 3% on average. Developer-written ones raised it by 4% on average ("an increase of 4% on average"), but not for Claude Code. LLM-generated files raised cost by 20% and 23% on average (SWE-bench Lite and AGENTbench); developer-written files raised it by at most 19%. Write only minimal, non-discoverable requirements. (Opened.)
- **Curated skills help, and help small models most.** SkillsBench (Xiangyi Li et al., with Dawn Song; arXiv 2602.12670 v4, revised 14 Jun 2026, CC BY 4.0) ran 87 tasks across 18 model-harness configurations. The pass rate rose from 33.9% to 50.5% (+16.6 pp), with "configuration-level gains ranging from +4.1 to +25.7 pp". Focused skills with at most 3 modules beat exhaustive bundles. Smaller models with skills can match larger models without them. (Opened.)
- **Anthropic's own advice is to stop adding emphasis.** "If Claude keeps ignoring a line that *is* in `CLAUDE.md`, adding IMPORTANT probably won't fix it."\[12\] A rule that cannot have exceptions belongs in a hook.\[1\] (Opened.)\[12\] No cross-vendor study shows that capitals help small models; that is **not found**.
- **Prefer `.agents/skills/` as the shared project folder.** Codex reads it, as do Cursor/Grok Build, Gemini CLI (snippet), Copilot (snippet) and opencode (snippet).\[2\]\[5\]\[13\]\[14\]\[15\]\[16\]\[17\] Claude Code's documented skill folder is still `.claude/skills/`.\[12\] Whether Claude Code reads `.agents/skills/` is **not found**, so keep a copy or symlink in `.claude/skills/`, which Cursor/Grok Build, Copilot and opencode also read.
- **Installers now exist in every major ecosystem:** `gh skill` (GitHub CLI 2.90.0+, with pinning and `update --all`), `gemini skills install`, `npx skills add` and Codex's `$skill-installer`.\[5\]\[17\]\[18\]\[19\]\[20\] Codex's installer is opened. `gh skill` is now opened too, via the GitHub Changelog of 16 Apr 2026: "Update the GitHub CLI to version v2.90.0 or later", and "Pinned skills are skipped during updates". The others are snippet-level. None verifies a signature, because the spec has no signing. GitHub itself warns that installed skills "are not verified by GitHub and may contain prompt injections, hidden instructions, or malicious scripts".
- **MCP's current spec is 2026-07-28, a stateless rewrite.** The MCP Blog post of 28 Jul 2026, by lead maintainers David Soria Parra and Den Delimarsky, says "we've officially retired the initialize/initialized exchange along with the Mcp-Session-Id header". It also announces "A formal deprecation policy with a twelve-month minimum window". Expect clients and servers on the 2025-11-25 era to need dual support.
- **Hooks, permissions, sandboxes, subagents, commands and memory still have no shared format.** Claude Code's docs say outright that CLAUDE.md "aren't enforced configuration" and point to PreToolUse hooks for blocking.\[1\] (Opened.) The sync tools that fan one source out to each vendor (rulesync, Ruler) work for rules. They are uneven for hooks and permissions, and one secondary report shows `--delete` removing hand-written rule files.\[21\]\[22\]

## 2. Corrections

| # | What we believed | Verdict | The right fact | Source |
|---|---|---|---|---|
| C1 | "AGENTS.md is read by nearly every coding agent but Claude Code, which needs a line importing it." | **Wrong (out of date)** | Claude Code v2.1.277+ reads AGENTS.md by default when there is no CLAUDE.md or CLAUDE.local.md in the working directory or above. If one exists, it reads CLAUDE.md only. The import is still needed once you add a CLAUDE.md, and in some sessions where AGENTS.md support is unavailable.\[1\] | https://code.claude.com/docs/en/memory: "Claude Code can read `AGENTS.md` as your project instructions, so a repository already set up for other coding agents works without adding a `CLAUDE.md`, an import, or a setting." (read 2026-12-27) |
| C2 | "Codex lists skill names without descriptions, so a good name matters more there than a good description." | **Confirmed for Codex CLI ≥0.176.0, with conditions** | It is a default, not a fixed behaviour, and it can be switched back. The description still matters for the CLI picker, for explicit invocation, and in ChatGPT.\[4\]\[5\] | https://learn.chatgpt.com/docs/build-skills.md: "Starting in 0.176.0, the default list includes only names and locations." (read 2026-12-27)\[5\] |
| C3 | "The chat apps of ChatGPT, Gemini and Claude each accept uploaded skills on some paid plans, with different limits." | **Partly wrong** | Claude: the help centre lists Free as well as paid plans, with code execution required (snippet; contested by Anthropic's platform docs per a secondary source).\[23\]\[24\] Gemini app: Google AI Pro/Ultra on personal accounts only, with work and school accounts excluded (snippet).\[11\] Its opened limits are 100 files, 100 MB, SKILL.md under 10 MB.\[10\] ChatGPT: plan eligibility is contested; skills bundled in plugins reach ChatGPT web, desktop and mobile.\[5\] | Gemini limits: https://support.google.com/gemini/answer/18977944: "Also, skill uploads over 100 MB, a `SKILL.md` file over 10 MB, or a skill with over 100 files will fail." ChatGPT: https://learn.chatgpt.com/docs/build-skills.md: "Skills bundled in plugins are also available in ChatGPT on the web, desktop, and mobile." (both read 2026-12-27) |
| C4 | "No tool reads a skill's references without being told to, so the main file must say which to open." | **Direction right, absolute wrong** | The spec says references load "only when required". The agent decides, and may open them unprompted if the body points at them.\[7\] No opened source shows a tool auto-loading references at activation. Naming which file to open, and when, is still the reliable pattern. | https://agentskills.io/specification: "Files (e.g. those in `scripts/`, `references/`, or `assets/`) are loaded only when required" (read 2026-12-27)\[7\] |
| C5 | "Models from different makers follow the same instructions to different degrees…" | **Confirmed** | In Gloaguen et al., developer-written context files improved three of four agents but not Claude Code with Sonnet 4.5. Agents followed tool instructions strongly. For example, `uv` was used 1.6 times per task when mentioned, against under 0.01 when not.\[25\] | https://arxiv.org/pdf/2602.11988: "improve the performance compared to no context files for all agents but CLAUDE CODE" (preprint dated 13 Feb 2026) |
| C6 | "Shouted rules help older and smaller models and make newer ones overreact." | **Half confirmed, half not found** | Anthropic says emphasis does not fix a missed line in current Claude models.\[12\] A snippet of the same page says emphasis makes Claude "over-apply the rule".\[12\] No study found shows that capitals help small or older models of any maker. | https://code.claude.com/docs/en/best-practices: "If Claude keeps ignoring a line that *is* in `CLAUDE.md`, adding IMPORTANT probably won't fix it." (read 2026-12-27) |
| C7 | "Long context files lower success on coding tasks as often as they raise it." | **Imprecise** | The measured driver is unnecessary requirements, not length. LLM-generated files: −0.5 pp (SWE-bench Lite) and −2 pp (AGENTbench) on average, worse in 5 of 8 settings. Developer-written files: +4% on average ("an increase of 4% on average"). Cost rose 20% and 23% on average with LLM-generated files, and by at most 19% with developer-written files (arXiv 2602.11988, §4.2). | https://arxiv.org/pdf/2602.11988: "LLM-generated context files cause performance drops in 5 out of 8 settings across SWE-BENCH LITE and AGENTBENCH" |
| C8 | "A model of 4 to 9 billion parameters on an ordinary PC can't reliably choose well among 20 skills." | **Not found** | No study tests exactly 4–9B models choosing among about 20 skills. Related evidence: SkillsBench finds smaller models with curated skills can match larger ones without.\[26\] One preprint (snippet only) finds Claude Haiku 4.5 loads a relevant skill less often as more skills are installed.\[27\] Treat the belief as plausible but unmeasured. | https://arxiv.org/abs/2602.12670: "smaller models with Skills can match larger models without them" |
| C9 | "Security differs most: some tools ask before running a skill's script and some don't." | **Confirmed, but the split is wider** | The differences sit at install (Gemini CLI consent prompt, snippet; ChatGPT scans uploads, snippet), at activation (opencode `permission.skill` allow/ask/deny, snippet; Codex `allow_implicit_invocation`, opened), and at execution (Gemini app blocks scripts that need internet, opened; Claude Code starts new sessions in auto mode, opened).\[5\]\[10\]\[12\]\[28\]\[29\]\[30\] | https://code.claude.com/docs/en/best-practices: "To let commands run without you approving each one, new terminal and VS Code sessions start in auto mode" |
| C10 | "Agent Skills, AGENTS.md and MCP are the three open formats the main tools share. Hooks, permissions, subagents and slash commands are each vendor's own." | **Confirmed, with one caveat** | Shared folders are not shared: Claude Code documents `.claude/skills/` and never reads anything under `.agents/` for instructions.\[1\] The format is shared, but the location is not. Slash-invocation of skills (`/name`) now works in Claude Code and Cursor/Grok Build, while Codex uses `$name` and ChatGPT uses `@name`.\[2\]\[5\]\[9\]\[18\]\[31\] | https://code.claude.com/docs/en/memory: "**Not read**: `AGENTS.local.md`, `AGENTS.override.md`, or anything under a `.agents/` directory"\[1\] |

## 3. Facts table

All rows are **Opened** unless marked otherwise.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Claude Code version needed for native AGENTS.md | v2.1.277 | https://code.claude.com/docs/en/memory | "Reading `AGENTS.md` directly requires Claude Code v2.1.277 or later."\[1\] | read 2026-12-27 |
| F2 | What disables AGENTS.md in Claude Code | CLAUDE.md, .claude/CLAUDE.md or CLAUDE.local.md in cwd or above | same | "Because `CLAUDE.local.md` counts, adding one to keep your own uncommitted instructions in a project that relies on `AGENTS.md` stops Claude from reading `AGENTS.md` for you."\[1\] | read 2026-12-27 |
| F3 | Claude Code "Project instructions" values | claude-md-or-agents-md (default), claude-md-and-agents-md, claude-md, managed-only | same | "This is the default" (row for `claude-md-or-agents-md`)\[1\] | read 2026-12-27 |
| F4 | Where that setting is honoured | ~/.claude/settings.json, --settings file, managed settings; not project or local settings | same | "Claude Code reads the entry from `~/.claude/settings.json`, a `--settings` file, or managed settings, and ignores it in project and local settings files."\[1\] | read 2026-12-27 |
| F5 | CLAUDE.md size target | under 200 lines per file | same | "target under 200 lines per CLAUDE.md file."\[1\] | read 2026-12-27 |
| F6 | Windows import paths | forward slashes only | same | "On Windows, write import paths with forward slashes"\[1\] | read 2026-12-27 |
| F7 | Managed CLAUDE.md paths | Linux/WSL /etc/claude-code/CLAUDE.md; Windows C:\Program Files\ClaudeCode\CLAUDE.md | same | "Linux and WSL: `/etc/claude-code/CLAUDE.md`"\[1\] | read 2026-12-27 |
| F8 | Context files are not enforcement (Claude) | use PreToolUse hook to block | same | "To block an action regardless of what Claude decides, use a PreToolUse hook instead."\[1\] | read 2026-12-27 |
| F9 | Emphasis guidance (Claude) | don't add IMPORTANT; move to hook | https://code.claude.com/docs/en/best-practices | "If you keep adding emphasis to a `CLAUDE.md` line and Claude still misses it, that's a sign the line belongs in a hook."\[12\] | read 2026-12-27 |
| F10 | Claude Code default permission mode | auto mode for new terminal and VS Code sessions | same | "new terminal and VS Code sessions start in auto mode"\[12\] | read 2026-12-27 |
| F11 | Claude Code headless flags | `-p` with `--max-turns`, `--max-budget-usd` | same | "`--max-turns` or `--max-budget-usd` with `-p`"\[12\] | read 2026-12-27 |
| F12 | Claude Code skill path | .claude/skills/<name>/SKILL.md | same | "saved at `.claude/skills/<name>/SKILL.md`"\[12\] | read 2026-12-27 |
| F13 | Agent Skills required fields | name ≤64, description ≤1024 | https://agentskills.io/specification | "Max 1024 characters. Non-empty. Describes what the skill does and when to use it."\[7\] | read 2026-12-27 |
| F14 | Name must match folder | yes | same | "Must match the parent directory name"\[7\] | read 2026-12-27 |
| F15 | allowed-tools status | experimental, varies by agent | same | "Experimental. Support for this field may vary between agent implementations"\[7\] | read 2026-12-27 |
| F16 | Codex description default | omitted from 0.176.0 | https://learn.chatgpt.com/docs/build-skills.md | "Starting in version 0.176.0, Codex CLI omits skill descriptions from the model's initial skill list by default."\[5\] | read 2026-12-27 |
| F17 | Codex re-enable descriptions | omit_skill_descriptions = false under [features] | same | "set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml` and restart Codex."\[4\]\[5\] | read 2026-12-27 |
| F18 | Codex list budget | 2% of context / 8,000 chars / max 10,000 tokens custom | same | "By default, Codex uses up to 2% of the model's context window for all skill names and locations combined."\[5\] | read 2026-12-27 |
| F19 | Codex overflow behaviour | shorten descriptions, then omit with warning | same | "If the list still doesn't fit, Codex omits some skills and shows a warning."\[5\] | read 2026-12-27 |
| F20 | Codex skill locations | $CWD/.agents/skills up to repo root; $HOME/.agents/skills; /etc/codex/skills; bundled | same | "Codex scans `.agents/skills` in every directory from your current working directory up to the repository root."\[5\]\[13\] | read 2026-12-27 |
| F21 | Codex implicit invocation key | name | same | "By default, the model can select a skill when its `name` matches your task."\[5\] | read 2026-12-27 |
| F22 | Codex block implicit use | agents/openai.yaml policy.allow_implicit_invocation: false | same | "When `false`, Codex won't implicitly invoke the skill based on user prompt; explicit `$skill` invocation still works."\[5\] | read 2026-12-27 |
| F23 | ChatGPT/Codex skill surfaces | standalone: ChatGPT desktop, Codex CLI, IDE; plugin-bundled: ChatGPT web/desktop/mobile | same | "Standalone skills are available in the ChatGPT desktop app, Codex CLI, and IDE extension."\[5\] | read 2026-12-27 |
| F24 | Cursor docs now Grok Build | canonical docs.grok.com | https://cursor.com/docs/skills | "When Grok Build starts, it automatically discovers skills from skill directories and makes them available to Agent."\[2\] | read 2026-12-27 |
| F25 | Cursor/Grok Build skill dirs | .agents/skills, .cursor/skills (+ .claude, .codex compat); TUI .grok/skills | same | "`~/.agents/skills/` is the only directory both surfaces read, so put a skill there when you want it in both."\[2\] | read 2026-12-27 |
| F26 | Cursor/Grok Build cloud sync | only synced ~/.cursor/skills | same | "Grok Build does not copy `~/.agents/skills/` or unsynced local skills to Cloud Agents or Agents Window remote SSH sessions."\[2\]\[14\] | read 2026-12-27 |
| F27 | Gemini CLI replaced for some users | Antigravity CLI, 18 June 2026 | https://geminicli.com/docs/cli/skills/ | "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."\[3\] | read 2026-12-27 |
| F28 | Gemini app skill limits | 100 MB, 100 files, SKILL.md 10 MB | https://support.google.com/gemini/answer/18977944 | "Scripts that require internet access or external API calls are blocked when skills run."\[10\] | read 2026-12-27 |
| F29 | Context files study result | LLM files: worse in 5/8; cost +20% | https://arxiv.org/pdf/2602.11988 | "context files tend to *reduce* task success rates compared to providing no repository context, while also *increasing inference cost* by over 20%."\[25\] | 13 Feb 2026 |
| F30 | Context files study, human files | +4% average | same | "developer-provided files only marginally improve performance compared to omitting them entirely (an increase of 4% on average)"\[25\] | 13 Feb 2026 |
| F31 | SkillsBench result | 33.9%→50.5% | https://arxiv.org/abs/2602.12670 | "Curated Skills raise the average pass rate from 33.9% to 50.5% (+16.6 percentage points; 25.5% normalized gain)"\[26\] | v4, 14 Jun 2026 |
| F32 | Claude Code latest release | v2.1.358 (date not found) | https://github.com/anthropics/claude-code/releases (Opened, sub-run) | "v2.1.358 … Latest"\[32\] | read 2026-12-27 |

## 4. Findings

### Q1. The matrix today

**What holds for all tools.** Every agent below reads SKILL.md folders in the open format, and loads only name (and usually description) up front. AGENTS.md is read natively by Codex, Cursor/Grok Build, Copilot (snippet), Gemini CLI (snippet, configurable), opencode (snippet) and, conditionally, Claude Code.\[33\] Each tool also keeps its own rule file. No tool documents a hard size cap on AGENTS.md that we could open. Claude advises under 200 lines.\[1\] Codex's 32 KiB `project_doc_max_bytes` was not verified this run and is **not found**.

**Coding agents (desktop, command line, editor).**

| Tool | Skill folders (project / user) | AGENTS.md | Own rule file | Load order and limits | MCP |
|---|---|---|---|---|---|
| Claude Code | `.claude/skills/` / `~/.claude/skills/` (opened); `.agents/skills/` not found | Yes, if no CLAUDE.md/CLAUDE.local.md (v2.1.277+) | CLAUDE.md, CLAUDE.local.md, `.claude/rules/*.md` (`paths:`) | Managed → user → project → local; higher directories first, closer last; subdirectory files on demand; imports 4 hops\[1\] | Yes (MCP tool names load at start, per context-window page; snippet)\[34\] |
| Codex CLI / IDE / ChatGPT desktop | `.agents/skills/` cwd→repo root / `$HOME/.agents/skills`; admin `/etc/codex/skills`\[5\] | Yes | AGENTS.md (global `~/.codex/AGENTS.md`, snippet)\[35\] | Skill list ≤2% of context or 8,000 chars; names and locations only by default\[5\]\[6\] | Yes; skills can declare MCP dependencies in `agents/openai.yaml`\[5\]\[35\] |
| Cursor / Grok Build (Agents Window) | `.agents/skills/`, `.cursor/skills/` (+`.claude/`, `.codex/`) / `~/.agents/skills/`, `~/.cursor/skills/`\[2\] | Yes (secondary) | `.cursor/rules/*.mdc` (secondary)\[36\] | Nested skill folders scoped to their subtree; cloud gets only synced `~/.cursor/skills`\[2\]\[14\] | Yes (docs nav lists MCP) |
| Grok Build Terminal UI (successor of cursor-agent CLI; unverified) | `./.grok/skills/` / `~/.grok/skills/`, `~/.agents/skills/`\[2\] | not found | not found | not found | not found |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` / `~/.gemini/skills/` or `~/.agents/skills/` (snippet)\[15\] | Configurable (not verified) | GEMINI.md | Precedence built-in < extension < user < workspace; `.agents` alias beats `.gemini` in same tier (snippet)\[15\] | Yes |
| Antigravity CLI / app | `.agents/skills/` project; `~/.gemini/config/skills/` personal (secondary snippet)\[37\] | not found | not found | not found | not found |
| GitHub Copilot (VS Code, Visual Studio, JetBrains, CLI, cloud agent) | `.github/skills/`, `.claude/skills/`, `.agents/skills/` / `~/.copilot/skills/`, `~/.agents/skills/` (snippet of docs.github.com)\[17\] | Yes (snippet) | `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md`\[38\] | Code review reads only `.github/skills` (snippet)\[17\] | Yes |
| opencode (incl. local models) | `.opencode/skills/` (+`.claude/`, `.agents/`) / `~/.config/opencode/skills/` (+`~/.claude/`, `~/.agents/`) (snippet of opencode.ai)\[16\] | Yes (snippet) | AGENTS.md | Searches cwd up to project root; later source wins on duplicate ID (snippet)\[16\]\[39\] | Yes; MCP servers can serve skills, gated by version hash (snippet)\[40\] |

**Chat apps.**

| App | Skills? | Plans | Limits | Phone |
|---|---|---|---|---|
| Claude (claude.ai, desktop) | Yes, ZIP upload; needs code execution\[23\] | Help centre lists Free, Pro, Max, Ultra, Team, Enterprise (snippet). Platform docs reportedly exclude Free (secondary) — contested\[23\]\[24\] | not found | not found |
| ChatGPT | Standalone skills in desktop app; plugin-bundled skills on web, desktop, mobile (opened)\[5\] | Help article: Business, Enterprise, Healthcare, Edu (snippet); pricing page reportedly includes Free–Pro (secondary) — contested\[28\]\[41\] | not found | Plugin-bundled only (opened) |
| Gemini app | Yes, upload SKILL.md, folder or ZIP\[10\] | Google AI Pro/Ultra, personal accounts; not work or school (snippet)\[11\] | 100 MB, 100 files, SKILL.md ≤10 MB, no internet in scripts (opened)\[10\] | Full management web only; mobile allows conversational edits (snippet)\[11\] |

**Recommendation.** Put shared skills in `.agents/skills/`. Mirror them into `.claude/skills/` (symlink on Linux, copy or a `gh skill install --agent claude-code` step on Windows) until Claude Code documents `.agents/skills/`. Keep AGENTS.md as the single source, and give CLAUDE.md, if present, `@AGENTS.md` as its first line.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| `@AGENTS.md` import in CLAUDE.md | Works; use forward slashes in paths | Works | Same on both | Same; managed `managed-only` mode excludes AGENTS.md |
| Symlink CLAUDE.md→AGENTS.md | Needs symlink rights (secondary: import is "the only option that works on Windows without extra privileges")\[42\] | Works | Admin can enable symlinks | IT policy may block; use the import |
| Managed instructions | `C:\Program Files\ClaudeCode\CLAUDE.md` | `/etc/claude-code/CLAUDE.md` | You are admin | IT deploys (MDM, Group Policy, Ansible per docs)\[1\] |
| Codex admin skills | not found | `/etc/codex/skills`\[5\] | Optional | IT can pre-install |
| Gemini app skills | Browser, same on both | Browser, same on both | AI Pro/Ultra personal | Not on work accounts (snippet) |
| Cursor/Grok Build cloud skills | Same on both | Same on both | Sync toggle yours | Team publishing; check data rules |

### Q2. The formats

**Agent Skills specification.** The opened page has the six fields above and no `version`, `signature` or `dependencies` field. Version lives in `metadata` by convention: the spec's example shows `version: "1.0"` under metadata. What changed in 2026 at spec level: `metadata` is now stated as a string-to-string map, and the `compatibility` example mentions Python 3.14.\[7\] A dated changelog of spec revisions in 2026 is **not found**.

**Optional fields and who honours them.**
- `allowed-tools`: experimental per the spec.\[7\] Claude Code historically honours it; that is not re-verified this run, so **not found** for 2026.
- `license`, `compatibility`: informational. No opened source shows a tool acting on them.
- Vendor extensions living outside the spec:
  - Codex keeps them out of SKILL.md, in `agents/openai.yaml` (`display_name`, `short_description`, `policy.allow_implicit_invocation`, MCP `dependencies`).\[5\]\[13\]\[35\] This is the cleanest pattern for portability.
  - Cursor/Grok Build adds `paths` and custom-mode use; it is documented that the skill only surfaces for matching files.\[2\]
  - Claude Code adds fields such as `context: fork`, `model`, `hooks` and `disable-model-invocation`, per a secondary count.\[43\] Not opened.
- Codex's own guidance is to "preserve supported optional fields" (snippet of openai/codex skill-creator).\[44\]

**Rule for this repository.** Keep SKILL.md frontmatter to the six spec fields. Put vendor behaviour in sidecar files (`agents/openai.yaml`) or in vendor-only copies. The Gemini app rejects invalid frontmatter,\[10\] and a secondary validator reports "Unexpected fields in frontmatter" for anything beyond the six.\[45\]

**Versioning and signing.** There is no signing in the spec. `gh skill` pins by tag or commit SHA (`--pin v1.2.0` or `@abc123def`), and pinned skills are skipped by `gh skill update --all` (snippet).\[46\] opencode pins MCP-served skills by `sha256` and re-asks when they change (snippet).\[40\] That is the only content-hash gate found.

**Registries and installers.**

| Installer | What it does | Update path | Status |
|---|---|---|---|
| `gh skill` (GitHub CLI ≥2.90.0) | search, preview, install, update, publish; `--agent` values per the GitHub Changelog include claude-code, cursor, codex, `gemini` and `antigravity`; `--scope project/user` | `gh skill update --all` (pinned skipped) | Opened: GitHub Changelog, 16 Apr 2026 ("Update the GitHub CLI to version v2.90.0 or later"; "Pinned skills are skipped during updates") |
| `gemini skills install <git-url or path>` | user scope default, `--scope workspace`, `--path`, `--consent`; also `link`, `enable`, `disable`, `uninstall`\[3\]\[47\]\[48\] | Reinstall (secondary); `/skills reload` in session\[3\]\[29\] | Snippet of geminicli.com |
| `npx skills add owner/repo --skill name` (Vercel skills.sh) | cross-agent; documented by Google for Gemini skills\[20\] | `npx skills` update (not verified) | Snippet of ai.google.dev |
| `$skill-installer` (Codex) | installs curated skills from openai/skills or other repos\[5\]\[6\] | Auto-detects changes\[5\] | Opened |
| Claude Code plugins / claude.ai sync | Skills enabled on claude.ai sync into Claude Code from v2.1.273 (secondary)\[49\] | not found | Secondary |
| Codex/ChatGPT plugins | Distribute skills plus MCP connectors\[5\] | Plugin directory | Opened (mention) |

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| `skills-ref validate` | not found (install method not opened) | not found | Free | Check tool approval |
| `gh skill` | Same on both (Go binary) | Same on both | Free | gh may need IT approval; GitHub Enterprise auth |
| `gemini skills` / `npx skills` | Needs Node.js | Needs Node.js; on immutable distros install Node in a toolbox or container (general practice, not vendor-sourced) | Free | npm registry access may be proxied |
| Pinning | Same on both | Same on both | Optional | Pin to SHA as policy |

### Q3. How each tool chooses and loads a skill

**What holds for all.** The model sees a catalogue of skill name plus description, or name only in Codex CLI, and decides by itself. The full SKILL.md enters context only on activation, and references only when the agent opens them.\[7\] The client-implementation guide recommends that a catalogue include name, description and the absolute location. (Snippet of agentskills.io client guide.)\[50\]

**Differences.**
- **Codex CLI.** Names and locations only by default, capped at 2% of context. Descriptions are cut first and then whole skills, with a warning.\[5\] Explicit `$name` or `/skills` always works.\[51\] Visible in the `/skills` picker.\[5\]
- **ChatGPT.** `@` selects a skill.\[31\] Implicit selection by name match (opened).\[5\] How much of each description ChatGPT sees is **not found**.
- **Claude Code.** Name and description for each model-invocable skill load at start. The full body loads when the task calls for it, per an opened best-practices statement. Check what loaded with `/context all`.\[12\] The per-skill description cap in 2026 is **not found**.
- **Cursor/Grok Build.** The agent is "presented with available skills and decides when they are relevant". Invoke manually with `/`. Nested skills only surface for files under their folder (opened).\[2\]\[9\]
- **Gemini CLI.** Names and descriptions are injected into the system prompt; the model calls `activate_skill`. See them with `/skills list`, and `/skills list nodesc` hides descriptions. (Snippet.)\[15\]\[19\]\[52\]
- **opencode.** At each step it lists permitted skills that have a description and do not set `opencode/autoinvoke: false`. The model calls the `skill` tool by ID, and the permission check runs before loading. Mention `@skill-id` to force a skill. (Snippet.)\[16\]
- **Copilot.** Loaded when relevant or via slash command (snippet).\[53\]

**Measured results.**
- SkillsBench (2026; 87 tasks; 18 configurations): curated skills +16.6 pp on average, ranging from +4.1 to +25.7 pp by configuration.\[26\] Partial replication: S1Skills (Dec 2026, snippet) re-uses SkillsBench in a 10,000-skill library and reports 74.7% top-1 selection.\[54\]
- A gravitational-wave skills preprint (snippet only) reports Haiku 4.5 loading relevant skills less often as more are installed. A one-question-per-skill router restored loading.\[27\]

**How to make the right one fire everywhere.**
1. The name states the task (Codex reads only that).
2. The first sentence of the description names the trigger words (Codex truncates descriptions first; Gemini and Claude read the description).\[51\]\[55\]
3. Include a "when not to use" clause, as OpenAI's template does.\[4\]
4. Give no two skills overlapping trigger words.
5. Test prompts that should and should not trigger each skill (OpenAI best practice, opened).\[5\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| See loaded skills | Same commands on both (`/context all`, `/skills`, `/skills list`) | Same | Same | Managed settings may disable bundled skills (Claude `disableBundledSkills`)\[1\] |
| Cursor/Grok cloud | Same | Same | Sync opt-in | Team-published skills |

### Q4. Writing for any model

**What the vendors agree on (opened sources).**
- Be concrete and verifiable. Claude: "Use 2-space indentation" instead of "Format code properly".\[1\] OpenAI: "Write imperative steps with explicit inputs and outputs."\[5\]
- Keep always-loaded files short and push procedures into skills (Claude memory page; the Agent Skills spec under 500 lines).\[1\]\[7\]
- Say when not to use something (OpenAI's description template).\[4\]
- Remove contradictions. Claude: "if two instructions contradict each other, Claude may pick one arbitrarily."\[1\]

**Where they differ.**
- Anthropic now says current Claude models don't need emphasis or "think step by step". Effort is a setting, not a phrase.\[12\]
- OpenAI's Codex guide moved toward names over descriptions.\[5\]
- Google's Gemini app forces kebab-case names and limits files.\[10\]
- A cross-vendor prompting comparison from Google's and Mistral's guides was **not reached** (section 9).

**Studies.**

| Study | Measured | Sample | Effect | Year | Replicated? |
|---|---|---|---|---|---|
| Gloaguen et al., "Evaluating AGENTS.md" (arXiv 2602.11988; code released per paper) | Task success, steps, cost with no, LLM-made or human context file | 4 agent+model pairs (Claude Code/Sonnet 4.5, Codex/GPT-5.2, Codex/GPT-5.1 mini, Qwen Code/Qwen3-30B-Coder local via vLLM); 300 SWE-bench Lite + 138 AGENTbench tasks; one sample each\[25\] | LLM files −0.5 to −2 pp on average, cost +20–23%; human files +4% on average (not Claude Code); with docs removed, LLM files +2.7%\[25\] | 2026 (ICLR 2026 workshop per citing paper)\[56\] | No independent replication found |
| SkillsBench (arXiv 2602.12670) | Pass rate with or without curated skills | 87 tasks, 8 domains, 18 configurations\[26\] | +16.6 pp; ≤3 modules best\[26\] | 2026 (v4 Jun) | Re-used by S1Skills (snippet)\[57\] |
| Instruction-phrasing study (War-Can/phrasing-study, GitHub; **secondary**, not peer-reviewed) | Compliance by wording | 19,200 Claude API calls\[58\] | "must" vs "should" no difference; "try to" −11 pts under pressure\[58\] | Dec 2026 | Single vendor; no |
| Prospective-memory failures (arXiv 2603.23530, snippet) | Formatting compliance under load | 3 models, >8,000 prompts\[59\] | Compliance −2 to −21%; salience reminder recovers 90–100%\[59\] | 2026 | not found |

**What this means for one guidance set read by many models.** The evidence does not support emphasis as a portable fix, and it does support minimal, specific, testable lines. Down to a 30B local model (Qwen3-30B-Coder in Gloaguen et al.), agents followed concrete tool instructions.\[25\] Models that fit in 16 GB at usable speed (roughly 7–14B quantised) were not in any study we opened. That is **not found**, so the 16 GB case is unmeasured.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Writing rules | Same on both | Same on both | Same | Same |
| Local model for testing (opencode + Ollama/LM Studio) | Supported (versions not verified) | Supported | Free for personal use | LM Studio work-use licence: not found this run; check |
| `/doctor prompt-audit` | Same on both | Same | Yes | May be off if bundled skills disabled\[1\] |

### Q5. What has no shared form

| Mechanism | Claude Code | Codex | Cursor/Grok Build | Gemini CLI | Copilot | opencode | Where none exists |
|---|---|---|---|---|---|---|---|
| Hooks | Yes; PreToolUse, Stop (opened)\[1\]\[12\] | not found | Yes, `hooks.json` (opened mention)\[2\] | Yes (docs nav "Hooks"; release notes) | Yes; preToolUse exit 2 denies (sub-run snippet)\[60\] | Plugin hooks (sub-run snippet) | Put the check in CI or a git pre-commit hook; the AGENTS.md line stays advisory |
| Permission rules | `permissions.deny`, managed settings (opened)\[1\] | not found this run | not found | Policy engine (nav) | not found | `permission` with allow/ask/deny (snippet)\[30\] | OS user rights, read-only mounts |
| Sandbox | `sandbox.enabled` managed (opened)\[1\] | Sandbox permissions (sub-run snippet)\[61\] | not found | Sandboxing (nav) | Cloud sandbox | not found | Container or VM (toolbox on Fedora Atomic; WSL2 or Windows Sandbox on Pro/Enterprise — not vendor-sourced) |
| Subagents | `.claude/agents/*.md` (opened)\[62\] | Multi-agent (nav) | Subagents (nav) | Subagents (nav) | `.github/agents/*.agent.md` (snippet)\[63\] | Agents in opencode.json (snippet) | Write the role as a skill |
| Commands | Skills as `/name` | `$name`, `/skills`\[5\] | `/` | Custom commands (nav) | Slash commands | Commands folder (snippet) | A skill is the portable form |
| Scheduled runs | not found this run | Scheduled automations (API nav) | `/automate`, `/loop` (opened)\[2\] | not found | Cloud agent | not found | OS scheduler (Task Scheduler / systemd timer or cron) running headless mode |
| Memory | Auto memory, MEMORY.md 200 lines/25KB (opened)\[1\] | not found | not found | Auto Memory (nav) | not found | not found | A checked-in notes file referenced from AGENTS.md |

**Sync tools.**
- **rulesync** (dyoshikawa, Node): claims to generate rules, ignore, MCP, commands, subagents, skills, hooks and permissions for 20–40+ tools. The support matrix shows hooks and permissions full only for Claude Code (secondary listing).\[22\]\[64\]
- **Ruler**: per a secondary guide, writes AGENTS.md and CLAUDE.md, but for Cursor writes only AGENTS.md, not `.mdc`.\[21\]
- The same guide reports a failure: `generate --delete` "deleted a hand-written .claude/rules/billing.md and .cursor/rules/legacy.mdc that rulesync had not imported."\[21\]
- Smaller tools named `rulesync` (PyPI) and several `agentsync` forks exist.\[65\]\[66\] Note the name collision: two different projects called rulesync.

Recommendation: use AGENTS.md plus the `@AGENTS.md` import for rules, `gh skill` for skills, and hand-written per-vendor hooks. Add a CI drift check (`git diff --exit-code`) if you adopt a generator.\[21\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Hooks scripts | PowerShell or cross-platform script; shell scripts need Git Bash/WSL | Bash | Yours | Managed hooks may override; script execution policy may block |
| OS scheduler fallback | Task Scheduler | systemd timer or cron | Yours | Often blocked or needs approval |
| Sandbox fallback | WSL2 / Windows Sandbox (Sandbox needs Pro/Enterprise; not vendor-sourced) | Podman/toolbox | Yours | IT-controlled |

### Q6. Testing the same guidance in several tools

**Headless entry points.** `claude -p` (opened; with `--max-turns`, `--max-budget-usd`).\[12\] `codex exec` (release notes, sub-run snippet).\[61\] `copilot -p` (release notes, sub-run snippet).\[67\] `gemini` headless mode (docs nav lists "Headless mode"; flag not opened). Cursor/Grok `-p` (sub-run snippet).\[68\]\[69\] `opencode run` not verified. For a common harness, promptfoo has an OpenAI-documented "Promptfoo" guide in the API docs navigation (opened nav); its providers per agent were **not reached**.

**Measuring "the right skill loaded and was followed".**
1. Have each skill write a unique marker file or token (e.g. the skill's step 1 writes `.skill-hit/<name>`). This is deterministic and works in every tool.
2. Parse transcripts: Claude `/context`, Codex JSON events, Gemini telemetry.
3. Score adherence by code, not by an LLM judge, as the phrasing study and SkillsBench (deterministic verifiers) do.\[26\]\[58\]

**How many runs.** No vendor or study gives a number for skill-selection comparisons; Gloaguen et al. sampled each agent once.\[25\] Our calculation (not sourced): to detect a 50%→70% difference in trigger rate at 95% confidence and 80% power you need about 90 runs per tool per condition. For 70%→90%, about 60. Ten runs per tool can show only gross failures. Use paired prompts (same prompt, every tool), as SkillsBench recommends paired evaluation.\[26\]

**Terms and data.** Each vendor's terms on automated or headless use were **not reached**. On company PCs:
- Claude managed settings can force `managed-only` instructions and `permissions.deny` (opened).\[1\]
- The Gemini app's skills are unavailable on work accounts (snippet).\[11\]
- ChatGPT business plans do not train on skill data by default (snippet).\[28\]
- Run tests only on a synthetic fixture repository with no secrets, and use a local model through opencode for anything containing company code until the tool is approved.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Headless runs | Same CLIs on both | Same | Your API/subscription quota | Must use company-approved account |
| Local model runs | Ollama/LM Studio (versions not verified) | Same | Free | Licence and approval needed |
| Fixture repo | Same | Same | Fine | No company code or secrets |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Claude Code | Coding agent | v2.1.358 (Latest)\[32\] | not found | not found (not opened) | not found (not opened) | Proprietary; needs paid plan or API (terms not opened) | github.com/anthropics/claude-code/releases (sub-run) |
| Codex CLI | Coding agent | 0.179.0 likely latest stable (cached page); 0.180.0 unconfirmed\[70\] | not found | not found | not found | CLI Apache-2.0 (Wikipedia snippet, secondary)\[71\] | github.com/openai/codex/releases (sub-run) |
| Gemini CLI | Coding agent | v0.74.1 (snippet)\[72\] | ~mid-Dec 2026 (inferred) | `npm install -g @google/gemini-cli` (secondary)\[29\] | same | Apache-2.0 (not verified); unpaid tier moved to Antigravity\[3\] | geminicli.com banner (opened) |
| Antigravity CLI | Google's successor for unpaid tier | not found | not found | not found | not found | not found | geminicli.com banner |
| GitHub Copilot CLI | Coding agent | v1.0.114 verified (18 Nov); v1.0.129 (18 Dec) third-party\[73\]\[74\] | 18 Nov 2026 | not found | not found | Needs Copilot licence | github/copilot-cli releases (sub-run snippet) |
| GitHub CLI `gh skill` | Skill installer | ≥2.90.0 required; current not found\[17\] | gh skill launched 16 Apr 2026 (snippet)\[75\] | `gh skill install OWNER/REPO SKILL` | same | MIT (not verified); free | docs.github.com (snippet) |
| Cursor → Grok Build | Editor agent | Grok Build 2.0.13 (5 Dec, sub-run)\[76\] | 5 Dec 2026 | not found | not found | Proprietary; plans not found | cursor.com/docs/skills (opened) |
| opencode | Agent, any model | ~2.6.7 (unconfirmed)\[77\] | ~22 Dec 2026 | not found | not found | MIT (not verified) | anomalyco/opencode releases (sub-run snippet) |
| Ollama | Local models | not found (release 24 Dec)\[78\] | 24 Dec 2026 | not found | not found | MIT (not verified)\[79\] | ollama releases (sub-run snippet) |
| LM Studio | Local models | not found | not found | not found | not found | Work-use terms not found | — |
| skills-ref | Spec validator | not found | not found | `skills-ref validate ./my-skill`\[7\] | same | Apache-2.0 (secondary)\[80\] | agentskills.io (opened) |
| rulesync (dyoshikawa) | Multi-tool config generator | not found | not found | `npx rulesync` (not verified) | same | not found | secondary listing |

## 6. Changing in the next 12 months

- **Gemini CLI:** already replaced by Antigravity CLI for unpaid-tier and Google One users (18 June 2026, opened). The page also says Gemini CLI "has not been optimized for Gemini 4 Neon".\[3\]\[81\] **Flag:** a further end of support for paid tiers is likely but **not found**.
- **Cursor → Grok Build:** the docs have already moved. Expect path and command renames (`cursor-agent` kept only "when that name is free", per a sub-run snippet).\[82\] **Flag.**
- **MCP:** 2026-07-28 is current. The MCP Blog of 28 Jul 2026 (now opened) announces "A formal deprecation policy with a twelve-month minimum window". A next release targeted for 2027-03-30 is still secondary. Re-check legacy-era servers by mid-2027.
- **Claude Code:** plugin ID changed at v2.1.285, so settings must use `cc-plugin-agents-md@builtin`. The old `agents-md@builtin` is still read; no removal date was found.\[1\]
- **Codex:** descriptions were omitted from 0.176.0.\[4\]\[5\] Further default changes are not announced (not found).
- **Gemini Gems → Skills migration:** personal accounts from 17 Nov 2026, Workspace business March 2027, education June 2027 (secondary).\[83\] **Flag** for company accounts.
- End-of-support dates for every product: **not found**.

## 7. Common mistakes

1. **"Claude Code ignores AGENTS.md."** Out of date since v2.1.277. The real trap is the reverse: a CLAUDE.md or CLAUDE.local.md switches AGENTS.md off (opened).\[1\]
2. **"Writing 'see AGENTS.md' in CLAUDE.md is enough."** The docs say to replace that sentence with an `@AGENTS.md` import (snippet of memory page; the opened portion recommends the import).\[1\]
3. **Backslash import paths on Windows.** Imports with `\` don't load (opened).\[1\]
4. **Putting shared skills only in `.agents/skills/` and expecting Claude Code to see them.** Not documented.\[1\] Claude Code's documented folder is `.claude/skills/`.\[12\]
5. **Expecting Codex CLI to read your description.** Off by default since 0.176.0 (opened).\[4\]\[5\]
6. **Putting vendor fields in SKILL.md frontmatter.** The Gemini app and strict validators reject unknown or invalid frontmatter.\[10\] Codex keeps its extras in `agents/openai.yaml` (opened).\[5\]\[35\]\[45\]
7. **Assuming `allowed-tools` is enforced everywhere.** It is experimental per the spec (opened).\[7\]
8. **Assuming `.claude/rules` frontmatter supports more than `paths`.** Other fields are silently ignored (opened).\[1\]
9. **Uploading many skills in one Gemini ZIP, or a `.skill` file.** Both fail (opened).\[10\]
10. **Scripts that call the network in Gemini app skills.** Blocked (opened).\[10\]
11. **Assuming `~/.agents/skills` reaches Cursor/Grok Cloud Agents.** It doesn't; only synced `~/.cursor/skills` does (opened).\[2\]\[14\]
12. **Adding IMPORTANT/MUST to a missed rule.** Anthropic says it probably won't fix it; use a hook (opened).\[12\]
13. **Letting `/init` write the context file and stopping there.** LLM-generated files lowered success in 5 of 8 settings (opened study).\[25\]
14. **Assuming every tool has hooks or permissions in the same place.** They don't (section 4, Q5).
15. **Treating sync tools as lossless.** Cursor globs and Claude `@` imports don't translate (secondary),\[84\] and `--delete` can remove hand-written files (secondary).\[21\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| agentskills.io specification | Apache-2.0 (code/spec), CC BY 4.0 (docs) per secondary; LICENSE not opened\[80\] | Yes, brief | Yes | Yes, if Apache-2.0 confirmed | "Agent Skills specification, agentskills.io" + licence notice |
| code.claude.com docs (memory, best-practices) | Proprietary (Anthropic) | Brief quotes with link | Yes | No | "Anthropic, Claude Code Docs" + URL + date |
| learn.chatgpt.com build-skills | Proprietary (OpenAI) | Brief | Yes | Config snippets: short factual only | "OpenAI, ChatGPT Learn" + URL |
| cursor.com / docs.grok.com | Proprietary | Brief | Yes | No | Vendor name + URL |
| geminicli.com docs | Site licence not found (repo Apache-2.0 not verified) | Brief | Yes | Only if repo licence confirmed | "Google, Gemini CLI docs" |
| support.google.com Gemini Help | Proprietary (Google) | Brief | Yes | No | "Gemini Apps Help" + URL |
| arXiv 2602.11988 (Gloaguen et al.) | arXiv licence not checked | Brief | Yes | Code licence not checked | Authors, title, arXiv ID |
| arXiv 2602.12670 (SkillsBench) | CC BY 4.0, per the arXiv abstract page | Yes | Yes | not found | Authors, title, arXiv ID, licence (CC BY 4.0) |

## 9. Not found, contested, not covered

**Contested**
- **ChatGPT skill plans.** OpenAI's help article (snippet; the page blocked fetch) lists "eligible ChatGPT Business, Enterprise, Healthcare, and Edu users".\[28\] A secondary blog dated Dec 2026 says chatgpt.com/pricing "now shows Skills as included on Free, Go, Plus and Pro".\[41\] OpenAI's opened Codex page says plugin-bundled skills reach ChatGPT web and mobile without naming plans.\[5\]
- **Claude.ai Free.** The help-centre snippet says "Skills are available for users on Free, Pro, Max, Ultra, Team, and Enterprise plans".\[23\] A secondary source says Anthropic's platform docs list custom skills on "Pro, Max, Team, and Enterprise" only.\[24\]

**Unverified leads (snippet only; re-open before use)**
- MCP: 2026-07-28 current, the stateless core and the twelve-month deprecation window are now confirmed from the opened MCP Blog of 28 Jul 2026. The RC date of 21 May 2026 and the next release of 2027-03-30 remain unverified.
- gh skill: CLI ≥2.90.0, pinned-skip behaviour and the launch of 16 Apr 2026 are now confirmed from the opened GitHub Changelog, which gives the flag values `--agent gemini` and `--agent antigravity`. Other flags remain snippet-only.
- Gemini CLI folders and precedence; `gemini skills install` flags.
- Copilot skill folders; code review reads `.github/skills`.
- opencode folders, `permission.skill`, `opencode/autoinvoke`, MCP-skill hash pinning.
- Gemini app plan and account requirements.
- Cursor acquisition by SpaceX (NYT via Wikipedia snippet).\[85\]
- Codex 0.180.0 stable.
- Copilot CLI v1.0.129.\[74\]
- Claude.ai to Claude Code skill sync from v2.1.273.\[49\]

**Not found**
- Release dates for Claude Code v2.1.358 and Gemini CLI v0.74.1.
- Versions for gh, LM Studio and Ollama.
- All end-of-support dates.
- Whether Claude Code reads `.agents/skills/`.
- Codex hooks.
- Claude per-skill description cap.
- Any study on 4–9B models choosing among about 20 skills.
- Any study showing capitals help small models.
- Vendor terms on automated or headless testing.
- LM Studio work-use licence.
- Install commands for Claude Code, Codex, Copilot CLI and opencode on Windows and Linux.
- Behaviour on immutable Linux (Bazzite/Fedora Atomic) in any vendor doc.
- Windows Home versus Pro differences in any vendor doc.

**Not covered**
- Mistral (Vibe/Le Chat), JetBrains (Junie/AI Assistant), Zed: skills and AGENTS.md support.
- Google's and Mistral's prompting guides compared with Anthropic's and OpenAI's.
- Phone apps of Claude and ChatGPT for skills.
- promptfoo provider configuration per agent.
- Per-tool AGENTS.md size limits (Codex `project_doc_max_bytes` and others).

## Sources

1. <https://code.claude.com/docs/en/memory>
2. [Agent skills | SpaceXSI Docs](https://cursor.com/docs/skills)
3. [Agent Skills](https://geminicli.com/docs/cli/skills/)
4. [Build skills](https://learn.chatgpt.com/docs/build-skills)
5. [Build skills](https://learn.chatgpt.com/docs/build-skills.md)
6. [Build skills](https://learn.chatgpt.com/docs/build-skills?translationFallback=zh-Hans)
7. <https://agentskills.io/specification>
8. [Cursor Skills: How to Create and Use Agent Skills - Ajit Singh](https://singhajit.com/how-to-create-and-use-skills-in-cursor/)
9. [Cursor skills: install and use agent skills in Cursor · Illos.dev](https://illos.dev/guides/cursor-skills)
10. [Transfer skills from other platforms to Gemini Apps - Gemini Apps Help](https://support.google.com/gemini/answer/18977944?hl=en)
11. [Create and manage skills for Gemini Apps - iPhone and iPad - Gemini Apps Help](https://support.google.com/gemini/answer/17094296?hl=en-MQ&co=GENIE.Platform%3DiOS)
12. [Best practices for Claude Code - Claude Code Docs](https://code.claude.com/docs/en/best-practices)
13. [Codex skills: install, use and write a SKILL.md · Illos.dev](https://illos.dev/guides/codex-skills)
14. [Cursor skills: how Agent Skills work in Cursor](https://www.cubic.dev/blog/cursor-skills)
15. [gemini-cli/docs/cli/skills.md at main · google-gemini/gemini-cli · GitHub](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md)
16. [Skills](https://opencode.ai/docs/skills/)
17. [Adding agent skills for GitHub Copilot - GitHub Docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
18. [ChatGPT & Codex changelog](https://learn.chatgpt.com/docs/changelog?date=2026-07-09)
19. [gemini-cli/docs/cli/using-agent-skills.md at main · google-gemini/gemini-cli · GitHub](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/using-agent-skills.md)
20. [Coding agent setup & developer resources - Gemini API](https://ai.google.dev/gemini-api/docs/coding-agents)
21. [One Rules Source for Every Agent: AGENTS.md, Ruler and rulesync](https://developertoolkit.ai/en/ecosystem/frameworks/rules-sync/)
22. [dyoshikawa/rulesync — Template — RepoDepot](https://repodepot.quetzals.ai/repo/dyoshikawa/rulesync)
23. [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
24. [Claude Skills Explained: Setup, Plans, and Best Skills](https://gemini-notebook-hub.online/guides/claude-skills)
25. [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/pdf/2602.11988)
26. [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670)
27. [gwskills: Curated skills and low-cost Jev routing close the weak-to-frontier agent gap in gravitational-wave research](https://arxiv.org/pdf/2612.10543)
28. [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
29. [Agent Skills Directory for Claude Code, Gemini CLI, Cursor & Kiro](https://geminiskill.org/blog/install-skills-gemini-cli)
30. [OpenCode Skills: How to Create, Load, and Share SKILL.md Files](https://agent.space/blog/opencode-skills)
31. [Skills & Plugins](https://learn.chatgpt.com/docs/skills-and-plugins)
32. [Releases · anthropics/claude-code](https://github.com/anthropics/claude-code/releases)
33. [AGENTS.md guide: format, example, and which tools read it](https://continuumcode.ai/guides/agents-md/)
34. [Explore the context window - Claude Code Docs](https://code.claude.com/docs/en/context-window)
35. [Customization](https://learn.chatgpt.com/docs/customization/overview)
36. [How to Add Skills to Cursor: Install and Use Agent Skills](https://skillry.dev/learn/agents/cursor)
37. [Gemini Skills: 60 vetted skills to upload](https://collectivebrain.de/en/gemini-skills/)
38. [GitHub Copilot Custom Instructions, Skills, Agents & Dotfiles Sync (2026) - DEV Community](https://dev.to/techpulsedaily92/github-copilot-custom-instructions-skills-agents-dotfiles-sync-2026-5gpg)
39. [OpenCode Skills - Reusable AI Agent Instructions - OpenCode Docs](https://open-code.ai/en/docs/skills)
40. [opencode/services/site/src/docs/content/skills.mdx at dev · anomalyco/opencode · GitHub](https://github.com/anomalyco/opencode/blob/dev/services/site/src/docs/content/skills.mdx)
41. [ChatGPT Skills: What They Are and How to Turn Them On (Dec 2026)](https://theaicareerlab.com/blog/chatgpt-skills-what-they-are-how-to-enable-2026)
42. [Does Claude Code read AGENTS.md? No — it reads CLAUDE.md. The official @AGENTS.md import and symlink methods that actually work (the 'reads it as a fallback' claim is wrong), plus five operator-side patterns for keeping the two files in sync. For the #6235 cluster (5,200+ reactions). · GitHub](https://gist.github.com/yurukusa/d36197848911f025add142abefcde685)
43. [SKILL.md Format: Fields, Example and Template](https://agent-skills.md/guides/skill-md-format)
44. [codex/codex-rs/skills/src/assets/samples/skill-creator/SKILL.md at main · openai/codex · GitHub](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/skill-creator/SKILL.md)
45. [Agent Skills Cheat Sheet (2026) - SKILL.md Format Reference](https://www.webfuse.com/agent-skills-cheat-sheet)
46. [\`gh skill\`: GitHub's New CLI Command Turns Agent Skills Into Installable Packages - DEV Community](https://dev.to/om_shree_0709/gh-skill-githubs-new-cli-command-turns-agent-skills-into-installable-packages-2p82)
47. [Managing Agent Skills](https://geminicli.com/docs/cli/using-agent-skills/)
48. [Agent Skills - Gemini CLI](https://mintlify.wiki/google-gemini/gemini-cli/advanced/skills)
49. [How to install Claude skills: Code, GitHub, Claude.ai](https://seoskills.click/guides/install-claude-skills)
50. [How to add skills support to your agent - Agent Skills](https://agentskills.io/client-implementation/adding-skills-support)
51. [Codex skills: how to write your own SKILL.md · Zukko](https://zukko.pro/en/blog/codex-skills-svoi-scenarii)
52. [Get started with Agent Skills](https://geminicli.com/docs/cli/tutorials/skills-getting-started/)
53. [GitHub Copilot Skills: What Copilot Supports and How to Use Them](https://www.skillsboard.sh/copilot-skills)
54. [S1Skills: Selecting Agent Skills with LLM-Judge Accuracy at Retrieval Speed](https://arxiv.org/pdf/2612.33864)
55. [Agent Skills](https://doc.jarvisuni.com/openai/codex/skills)
56. [Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix](https://arxiv.org/pdf/2610.30571)
57. [S1Skills: Selecting Agent Skills with LLM-Judge Accuracy at Retrieval Speed](https://bytez.com/docs/arxiv/2612.33864/paper)
58. [GitHub - War-Can/phrasing-study: Controlled experiment: how instruction wording affects LLM compliance. 19,200 Claude API calls, scored by code, with results and limits in the README. · GitHub](https://github.com/War-Can/phrasing-study)
59. [Did You Forget What I Asked? Prospective Memory Failures in Large Language Models](https://arxiv.org/pdf/2603.23530)
60. [Release 1.0.70 · github/copilot-cli · GitHub](https://github.com/github/copilot-cli/releases/tag/v1.0.70)
61. [Release 0.172.0 · openai/codex · GitHub](https://github.com/openai/codex/releases/tag/rust-v0.172.0)
62. [Explore the .claude directory - Claude Code Docs](https://code.claude.com/docs/en/claude-directory)
63. [GitHub Copilot CLI Custom Agents and Skills](https://www.devleader.ca/2026/07/23/github-copilot-cli-custom-agents-and-skills)
64. [Vibe Coding Discover — Discover AI Open Source for Vibe Coding](https://vibecodingdiscover.com/projects/dyoshikawa-rulesync)
65. [rulesync · PyPI](https://pypi.org/project/rulesync/)
66. [GitHub - bh-official/agentsync: One source of truth for all your AI coding agent rule files. Sync AGENTS.md, CLAUDE.md, .cursorrules, copilot-instructions.md, GEMINI.md from one canonical file. · GitHub](https://github.com/bh-official/agentsync)
67. [Release 1.0.71 · github/copilot-cli · GitHub](https://github.com/github/copilot-cli/releases/tag/v1.0.71)
68. [CLI Changelog](https://prod.cursor.com/docs/cli/changelog)
69. [Cursor CLI: Headless, Terminal-Native Coding (2026) · Learn Cursor](https://www.learncursor.dev/guides/cursor-cli)
70. [Releases · openai/codex](https://github.com/openai/codex/releases)
71. [OpenAI Codex](https://en.wikipedia.org/wiki/OpenAI_Codex)
72. [Releases · google-gemini/gemini-cli · GitHub](https://github.com/google-gemini/gemini-cli/releases)
73. [Release 1.0.114 · github/copilot-cli · GitHub](https://github.com/github/copilot-cli/releases/tag/v1.0.114)
74. [GitHub Copilot CLI changelog: latest releases and new features — The AI Toolchain](https://aitoolchain.io/tools/github-copilot-cli/)
75. [Managing Agent Skills from the GitHub CLI with gh skill — AgentPatterns.ai](https://www.agentpatterns.ai/tools/copilot/gh-skill-cli-management/)
76. [Grok Build changelog | Grok](https://cursor.com/docs/cli/changelog.md)
77. [Releases · anomalyco/opencode · GitHub](https://github.com/anomalyco/opencode/releases)
78. [Releases · ollama/ollama · GitHub](https://github.com/ollama/ollama/releases)
79. [Local LLM Updates 2026](https://arkbrain.io/guides/local-llm-updates-and-news-monthly)
80. [Agent Skills and the SKILL.md Standard Explained (2026)](https://agentpedia.codes/blog/agent-skills-open-standard-skill-md-explained)
81. [Release Release v0.66.0 · google-gemini/gemini-cli · GitHub](https://github.com/google-gemini/gemini-cli/releases/tag/v0.66.0)
82. [Cursor Release Notes - December 2026 Latest Updates - Releasebot](https://releasebot.io/updates/cursor)
83. [Gemini Gems to Skills: Rebuild Yours Before 17 November](https://www.ud.hk/en-US/resources/ai/gemini-gems-to-skills-2026-10-16)
84. [GitHub - PanisHandsome/ai-rules-sync: Keep one source of truth for your AI coding-agent rules. Convert and sync between AGENTS.md, CLAUDE.md, .cursorrules, Copilot, Windsurf, Cline, Aider & Gemini — or scaffold a fresh AGENTS.md. Zero dependencies. · GitHub](https://github.com/PanisHandsome/ai-rules-sync)
85. [Cursor (code editor)](<https://en.wikipedia.org/wiki/Cursor_(code_editor)>)
