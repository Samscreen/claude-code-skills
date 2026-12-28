# Installing the skills

Every way to install the skills, and how each copy is updated. The README has
[the short version](../README.md#install).

| Where you use them | What to do | How updates arrive |
|---|---|---|
| [Claude Code](#claude-code) on your computer | Add the marketplace, install the plugins | From `main`, when a release changes the version |
| [Claude Code cloud sessions](#claude-code-cloud-sessions) | Add the release's lines to the environment's setup script | Each session starts with the newest release |
| [claude.ai](#the-claude-app) | Add this repository as a plugin marketplace | At the next sync after a merge to `main` |
| [Codex, Copilot, Cursor, Gemini CLI, Antigravity, opencode](#other-ai-tools) | Unpack `skills.zip` in your home folder | By hand: unpack the newer one |
| [An organization's Claude accounts](#an-organization) | An Owner syncs a private catalog that pins a release | When that catalog's pins move |

A change reaches each place by its own route:

```mermaid
flowchart TB
    main["A change merges to main"] --> chat["claude.ai, for an account that added this repository"]
    main -->|"once the version changes"| code["Claude Code plugins"]
    main --> release["A signed release"]
    release --> cloud["Cloud sessions, as each one starts"]
    release --> zip["skills.zip, when you unpack it"]
    release --> pin["An organization's catalog, when its pins move"]
    pin --> members["Every member's claude.ai and Claude Code"]
```

## Claude Code

```text
/plugin marketplace add Samscreen/claude-code-skills
/plugin install standards@claude-code-skills
/plugin install engineering@claude-code-skills
```

The third plugin, `personal`, holds two skills for home use, `linux-gaming` and `optical-discs`.
Install it with `/plugin install personal@claude-code-skills` if you want them.

Before 0.1.1 the marketplace was called `rmccann-skills`. If you added it under that name,
run `/plugin marketplace remove rmccann-skills`, then add it again as above.

## Claude Code cloud sessions

In Claude Code's cloud sessions, which don't install a repository's plugins, add the lines in
the latest release's
[`cloud-setup.sh`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/cloud-setup.sh)
to the end of the environment's setup script. They install a hook that copies the newest
release's skills into `~/.claude/skills` as each session starts, so no upload is needed. From
0.1.21, the hook installs a release only when its signed attestation names the archive and this
repository's release workflow; it checks the signature itself with `gh` where `gh` is installed,
and refuses a release older than the one it has. An environment set up before 0.1.21 keeps its
older hook until the lines are replaced. The lines also turn off the sync of claude.ai plugins in
those sessions, so an organization's own plugins don't load there. Delete any copy of these skills
uploaded to claude.ai first, or it loads beside them under a prefix.

## The Claude app

On claude.ai, or in the app, add this repository as a personal plugin marketplace, turn on Sync
automatically, and install the plugins. The sync reads this repository's `main` branch, not
its releases, so a change reaches the account at the next sync after it merges. That was seen
on 2026-10-26, when `coding` loaded on claude.ai before any release carried it.

## Other AI tools

Codex, GitHub Copilot, Cursor, Gemini CLI, Antigravity and opencode all read skills from
`.agents/skills` in your home folder (each one's documentation, read 2026-12-27). Download the
latest release's
[`skills.zip`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/skills.zip)
to `Downloads`, then unpack it there. On Linux:

```bash
mkdir -p ~/.agents/skills && unzip -o ~/Downloads/skills.zip -x release.json -d ~/.agents/skills
```

On Windows, in PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Expand-Archive -Force "$HOME\Downloads\skills.zip" "$HOME\.agents\skills"
```

Or, with GitHub CLI (`gh`) 2.90 or later, one command on either system does the same from the
latest release, and `gh skill update --all` brings a newer one. GitHub calls it a preview, and it
was tried here from a local copy only:

```bash
gh skill install Samscreen/claude-code-skills --all --agent universal --scope user
```

Nothing updates the unpacked copy for you: for a newer release, download `skills.zip` and unpack it
again. A skill dropped from a
release stays until you delete its folder. Start the tool again and ask it to list its skills. Two
tools need more:

- **Codex** shows its model each skill's name and no description, so it may not pick one by itself.
  Name the skill, or add `omit_skill_descriptions = false` under `[features]` in
  `~/.codex/config.toml`.
- **A chat app with no skills:** attach a skill's `SKILL.md` and the module that fits the question.

Codex, Gemini CLI, Copilot's command line and opencode each listed all 20 skills this way on
2026-12-27, on Linux. The commands for Windows haven't been run on Windows.

## An organization

The one route that reaches every surface is claude.ai's: an Owner adds the marketplace under
**Organization settings > Plugins & skills > Add > Sync from GitHub** and sets each plugin's
**Default access** to **Installed by default** or **Required**. Members then have the plugins
in the claude.ai app, in Cowork, in cloud sessions, and in Claude Code signed in to claude.ai,
where they load as `<name>@synced`. That sync takes only a private or internal repository
([hosting a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md), read
2026-11-18), so the organization syncs a private catalog of its own, whose entries pin these
plugins to one release by tag and commit. A pull request there moves the pins after each release,
and until it merges, members keep the release before.

For Claude Code alone, an Owner can instead set managed settings, in claude.ai's
**Organization settings > Claude Code > Managed settings** or a `managed-settings.json` that IT
deploys:

```json
{
  "extraKnownMarketplaces": {
    "claude-code-skills": {
      "source": { "source": "github", "repo": "Samscreen/claude-code-skills" },
      "autoUpdate": true
    }
  },
  "enabledPlugins": {
    "standards@claude-code-skills": true,
    "engineering@claude-code-skills": true
  }
}
```

`true` installs and turns a plugin on for every member, and `autoUpdate`, off by default for a
marketplace like this one, brings each release ([Claude Code's plugin
docs](https://code.claude.com/docs/en/plugins/org.md), read 2026-11-18). Each install copies
only `skills/`, about 6 MB per plugin. Choose one route: a plugin turned on for the account also
loads in Claude Code as `<name>@synced`, beside a copy from the marketplace.
