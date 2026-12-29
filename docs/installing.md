# Installing the skills

Every way to install the skills, and how each copy is updated. The README has
[the short version](../README.md#install).

| Where you use them | What to do | How updates arrive |
|---|---|---|
| [Claude Code](#claude-code) on your computer | Add the marketplace, install the plugins | From `main`, when a release changes the version |
| [Claude Code cloud sessions](#claude-code-cloud-sessions) | Add the release's lines to the environment's setup script | Each session starts with the newest release |
| [claude.ai](#the-claude-app) | Add this repository as a plugin marketplace | At the next sync after a merge to `main` |
| [Codex, Copilot, Cursor, Gemini CLI, Antigravity, opencode](#other-ai-tools) | Unpack `skills.zip` in your home folder | By hand: unpack the newer one |
| [ChatGPT and Gemini](#chatgpt-and-gemini) | Upload one skill's ZIP file | By hand: upload the newer one |
| [Any other AI chat](#any-other-ai-chat) | Paste one message, or attach two files | Nothing to update: it reads the page |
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

The third plugin, `personal`, holds three skills for home use: `humanities`, `linux-gaming` and
`optical-discs`. Install it with `/plugin install personal@claude-code-skills` if you want them.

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

Plugins work on every plan, the free one included. On claude.ai or in the app
([Claude's help](https://support.claude.com/en/articles/13837440-use-plugins-in-claude), read
2026-12-28):

1. Open **Customize**, then the **Plugins** tab.
2. Click **Add**, then **Add marketplace**, then **Add from a repository**.
3. Enter `Samscreen/claude-code-skills`, and turn on **Sync automatically** if it's offered.
4. On the **Discover** tab, select `engineering`, then **Add**. Do the same for `standards`.

A company's administrator can limit which marketplaces members add. The sync reads this repository's
`main` branch, not its releases, so a change reaches the account at the next sync after it merges.
That was seen on 2026-10-26, when `coding` loaded on claude.ai before any release carried it.

## Other AI tools

Codex, GitHub Copilot, Cursor, Gemini CLI, Antigravity and opencode all read skills from
`.agents/skills` in your home folder (each one's documentation, read 2026-12-27). The README has
[the two commands](../README.md#other-ai-coding-tools) for Windows and for Linux. Two other ways do
the same in one command, on either system:

- **With Node.js,** Vercel's `skills` installer. It copied all 20 skills into `~/.agents/skills` on
  Linux on 2026-12-28. It's a third party's program and reports its use to them unless told not to,
  as here. `npx skills update -g` brings newer copies.

  ```bash
  npx skills add https://github.com/Samscreen/claude-code-skills/tree/main/skills -g -a codex -a gemini-cli -s '*' -y --no-telemetry
  ```

- **With GitHub CLI (`gh`) 2.90 or later,** from the latest release. `gh skill update --all` brings
  a newer one. GitHub calls it a preview, and it was tried here from a local copy only.

  ```bash
  gh skill install Samscreen/claude-code-skills --all --agent universal --scope user
  ```

Nothing updates the unpacked copy for you: for a newer release, download `skills.zip` and unpack it
again. A skill dropped from a
release stays until you delete its folder. Start the tool again and ask it to list its skills.

Codex shows its model each skill's name and no description, so it may not pick one by itself. Name
the skill, or add `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml`.

Codex, Gemini CLI, Copilot's command line and opencode each listed all 20 skills this way on
2026-12-27, on Linux. The commands for Windows haven't been run on Windows.

## ChatGPT and Gemini

Both take one skill at a time, as a ZIP file. Each release has one for every skill, such as
[`coding.zip`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/coding.zip):
change the name in the address for another.

- **ChatGPT:** in the sidebar, **Plugins**, then **Skills**, **Add** and **Upload from your
  computer**. It takes them on Business, Enterprise, Healthcare and Edu plans, if the workspace
  allows it ([OpenAI's help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), read 2026-12-27). On another plan, use the next section.
- **Gemini** takes them from anyone over 18 who's signed in. It refuses some kinds of file, and
  gives a skill's scripts no internet
  ([Google's help](https://support.google.com/gemini/answer/18977944?hl=en), read 2026-12-27).

Neither upload has been tried here. If one is refused, the next section works without it.

## Any other AI chat

Nothing to install, and it works with any model:

- **It can open web pages:** paste
  [the message in the README](../README.md#any-ai-chat-with-nothing-to-install) with your question
  at the end. The page tells the AI which files to read.
- **It can't:** open the skill that fits, read its table, and attach or paste two files: that
  `SKILL.md`, and the one module that fits the question. Each file is short enough to paste.
- **It runs on your own PC with no internet:** download
  [`skills.zip`](https://github.com/Samscreen/claude-code-skills/releases/latest/download/skills.zip)
  while you're online and unpack it anywhere. Each skill is a folder: give the model its `SKILL.md`
  and one file from its `references` folder. A small model does better with one module than with a
  long list of skills to choose from.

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
