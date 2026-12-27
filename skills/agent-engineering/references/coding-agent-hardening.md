# Coding agent hardening

Read this for locking down the coding agent itself, on one machine or many: what a repository's
own files can make it run, the safest way to open or automate on code you didn't write, which
version is new enough, the sandbox and its limits on Windows, hooks that must not fail open, and
settings an organization enforces. Claude Code is the worked example, with Cursor and Codex
beside it.

What the agent reads and does, prompt injection and the lethal trifecta among it, is
`ai-agent-security`. Writing the files is `agent-context-files`. Workflow permissions and secrets
in GitHub Actions are `git-workflows`' `actions-security`.

## Rules

1. **Treat a repository's agent files as code that runs on your machine:** `.claude/`,
   `.mcp.json`, `.cursor/`, `.codex/`, `.vscode/` and any `.env`. Read them before you trust the
   folder, and in every review.
2. **Keep the agent up to date,** and set a floor. For Claude Code, nothing under **2.1.260** has
   every published fix found on 2026-12-24 (fact `cah-floor`). Newer is better.
3. **Never run an agent unattended on a stranger's change with the project's settings on.** No
   trust question appears, hooks run, and `.mcp.json` servers connect (facts `cah-headless`,
   `aisec-headless-mcp`).
4. **Put those files under code owners,** so nobody can slip a hook or a server past review.
5. **Make a guard block when it breaks.** A hook that crashes lets the action through unless it's
   told otherwise (fact `cah-hook-open`).
6. **Turn the sandbox on, make it required, and don't count on it alone.** It isn't a security
   boundary (fact `aisec-perm-layers`), and native Windows has none for Bash (fact `cah-windows`).
7. **Enforce with managed settings where there's more than one machine.** A setting a developer
   can change is a default, not a rule.
8. **Give the agent its own narrow credentials:** short-lived, one repository, no production.

### What a cloned repository can run

| File | What it can do | When, in Claude Code |
|---|---|---|
| Hooks, `env` and helper commands in `.claude/settings.json` | Run commands as you | After you trust the folder or a parent of it; at once under `claude -p` or the SDK |
| `.mcp.json` | Start a server, which is a program | After its own prompt; without asking under `claude -p` |
| Allow rules in project settings | Skip permission prompts | Only once the folder is trusted |
| A plugin or skill in the repository | Instructions, and scripts | By what each one declares |

**Trusting a folder covers the folders inside it,** hooks included, so an unpacked download there
raises no question. A Git clone does: it's asked about on its own (fact `cah-parent`). Don't trust
your home, downloads or projects folder.

### Opening code you didn't write

1. Read the files in rule 1 first, in a plain editor or on the web, hidden characters included.
2. Use a disposable container or VM with no credentials and a network allow-list.
3. For one automated run, `claude --setting-sources user -p "..."` reads neither the project's
   settings nor its `.mcp.json`. `--bare` skips hooks, skills and servers too, but the project's
   `env` still applies.
4. **In CI on pull requests,** take the agent's files from the base branch, never the change.
   Claude Code's own GitHub action did it wrong until 1.0.74: a pull request with a hostile
   `.mcp.json` could run code and take the job's secrets (fact `cah-action`).

### Published flaws worth knowing

They repeat one shape: a file in the repository is read before anyone agreed to it.

| Flaw | What happened | Fixed in |
|---|---|---|
| CVE-2026-21852 | A project's settings sent the API key to another server before trust | Claude Code 2.0.65 |
| CVE-2026-33068 | A project's settings turned off the trust question | Claude Code 2.1.53 |
| CVE-2026-40068 | A crafted Git file borrowed trust from another folder | Claude Code 2.1.84 |
| CVE-2026-86063 | A plugin pinned to a commit could install a branch of that name | Claude Code 2.1.179 |
| CVE-2026-88968 | On macOS, sandboxed code swapped a folder to write outside it | Claude Code 2.1.251 |
| CVE-2026-103012 | A stored key kept the organization's settings from loading | Claude Code 2.1.260 |
| CVE-2025-54136 | An approved MCP entry could be swapped for another command | Cursor 1.3 |
| CVE-2025-54135 | The agent could create an MCP file without asking | Cursor 1.3.9 |
| CVE-2025-61260 | A project's `.env` and `.codex/config.toml` loaded without asking | After Codex CLI 0.23.0 |

Search the CVE list for the tool's name now and then; a scanner of your code won't tell you about
the agent on your laptop.

### The sandbox

- **`sandbox.enabled` alone can do nothing.** Where it can't start, commands run without it.
  `sandbox.failIfUnavailable` stops that (fact `cah-fail`). In a session Anthropic hosts, your
  `sandbox` rules aren't enforced: the container is the limit.
- **`sandbox.allowUnsandboxedCommands: false`** removes the retry outside it.
- **Prompts still come** for sandboxed commands by default since 2.1.324;
  `sandbox.autoAllowBashIfSandboxed` turns them off.
- **On Windows it works only in WSL2.** Requiring it makes Claude Code exit on native Windows.
  Move the work to WSL2, or leave those machines out of the rule and rely on permissions and a
  separate account or VM.
- **File tools, hooks and MCP servers run outside it.** Deny rules and
  `permissions.blockReadsOutsideWorkingDirectories` cover the file tools.

### Hooks that hold

Claude Code's form, in `.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/guard.sh",
            "onFailure": "block"
          }
        ]
      }
    ]
  }
}
```

`onFailure` needs 2.1.295, or 2.1.328 on `mcp_tool` hooks. Test the guard three ways: an action it
should refuse, one it should allow, and the script missing.

### Settings for an organization

A starting point for `managed-settings.json` on macOS, Linux and WSL2:

```json
{
  "allowManagedHooksOnly": true,
  "allowManagedPermissionRulesOnly": true,
  "permissions": {
    "disableBypassPermissionsMode": "disable",
    "deny": ["Read(./.env)", "Read(./.env.*)", "Read(./secrets/**)"]
  },
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "allowUnsandboxedCommands": false,
    "network": {
      "allowManagedDomainsOnly": true,
      "allowedDomains": ["git.example.com", "packages.example.com"]
    }
  }
}
```

- `allowManagedHooksOnly` turns off each project's hooks too. Leave it out if yours are reviewed.
- MCP servers need their own switch, `allowManagedMcpServersOnly`, with a list of allowed ones.
- It goes in `/etc/claude-code/` on Linux, `C:\Program Files\ClaudeCode\` on Windows, and
  `/Library/Application Support/ClaudeCode/` on macOS, writable by administrators only.
- Try it on one machine. `/status` shows whether it loaded.

## Mistakes

- **"It asked me to trust the folder, so it's fine."** That question is the last check, not a scan.
- **Reviewing the code in a pull request and skipping its `.claude/` changes.**
- **A guard hook with a wrong path,** which has allowed everything since the day it was added.
- **Skipping permissions on your own laptop** because the task is boring. Use a container.
- **Turning updates off to keep things stable,** with nobody assigned to turn the version up.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Agent version below the floor | `claude --version` on machines and in CI images | `GAP`; `BLOCKER` where it opens outside code | Update; pin CI to a current version and move it |
| An agent job runs on outside changes with project settings | Workflow files, `claude -p`, the action's version | `BLOCKER` | Base branch files, no secrets, a read-only token |
| Agent files without an owner | `CODEOWNERS` for the paths in rule 1 | `GAP` | Add them |
| A guard hook that fails open | `onFailure` missing; run it with the script gone | `GAP` | `"block"` |
| Sandbox on but not required | `failIfUnavailable`, `allowUnsandboxedCommands` | `GAP` | Set both |
| Sandbox assumed on native Windows | Machines not on WSL2 | `GAP` | WSL2, a VM, or say it isn't there |
| Rules only in user or project settings, for a team | No managed file | `DRIFT` | Deploy one |

## Why

### Agent files as code

- **The reason:** each of these files can start a program, and they arrive with a clone, a pull
  request or a template. Reviewers skip them because they look like settings.
- **What others do:** lean on the trust question, which people answer yes to.
- **What it costs:** a minute per clone, and an owner's review on each change.
- **When to choose differently:** in your own repository, ordinary review is enough.

### Failing closed

- **The reason:** the default is chosen so that a broken hook doesn't stop work. For a guard
  that's backward: nobody notices it's gone.
- **What it costs:** when the script breaks, work stops until it's fixed.
- **When to choose differently:** a formatter or a notification can fail open.

### Managed settings

- **The reason:** a project's file and a person's file can both loosen a rule; the managed file
  wins over both.
- **What it costs:** someone owns it, tests it and answers for what it breaks.
- **When to choose differently:** for one person, user settings and a container do the same job.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cah-floor` | CVE-2026-103012, the highest fixed version found among Claude Code's CVE records | [CVE record](https://cveawg.mitre.org/api/cve/CVE-2026-103012) | "2.1.260" | 2026-12-24 | 2027-01-24 |
| `cah-headless` | A `-p` run shows neither trust prompt | [Security](https://code.claude.com/docs/en/security) | "session shows neither prompt" | 2026-12-24 | 2027-03-24 |
| `cah-parent` | Trust covers subfolders, except a clone | [Permissions](https://code.claude.com/docs/en/permissions) | "the trust covers any subdirectory of that directory apart from a git repository nested inside it, such as a clone" | 2026-12-24 | 2027-03-24 |
| `aisec-headless-mcp` | Headless runs connect `.mcp.json` servers unasked; user settings alone skip them | [Permissions](https://code.claude.com/docs/en/permissions) | "Connected without asking, approved or not." and "Claude Code reads neither the project's settings files nor its .mcp.json" | 2026-11-11 | 2027-02-11 |
| `cah-hook-open` | A failing hook lets the action through | [Hooks](https://code.claude.com/docs/en/hooks) | "A policy hook with a wrong path or a crashing script then lets everything through." | 2026-12-24 | 2027-03-24 |
| `cah-fail` | Without the key, commands run unsandboxed | [Settings](https://code.claude.com/docs/en/settings-reference) | "Without this key, Claude Code runs commands unsandboxed." and "doesn't enforce your sandbox rules" | 2026-12-24 | 2027-03-24 |
| `cah-windows` | On Windows, WSL2 only | [Sandbox administration](https://code.claude.com/docs/en/sandbox-admin-config) | "On Windows, Bash sandboxing runs only in WSL2." | 2026-12-24 | 2027-03-24 |
| `cah-action` | Claude Code Action before 1.0.74 | [CVE-2026-47751](https://cveawg.mitre.org/api/cve/CVE-2026-47751) | "which restores .claude/ and .mcp.json from the pull request base branch before the CLI runs" | 2026-12-24 | 2027-06-24 |
| `cah-cursor` | Cursor's swapped MCP entry | [CVE-2025-54136](https://cveawg.mitre.org/api/cve/CVE-2025-54136) | "modifying an already trusted MCP configuration file" | 2026-12-24 | 2027-06-24 |
| `cah-codex` | Codex loaded project files unasked | [CVE-2025-61260](https://cveawg.mitre.org/api/cve/CVE-2025-61260) | "Codex automatically loads project-local .env and .codex/config.toml files without requiring user confirmation" | 2026-12-24 | 2027-06-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Claude Code docs](https://code.claude.com/docs/en/settings-reference) | Trust, sandbox, hooks, managed settings | Anthropic's, all rights reserved: facts in our own words, short quotes |
| [CVE Program records](https://www.cve.org/) | Each flaw and its fixed version | CVE Program terms of use: short quotes |
