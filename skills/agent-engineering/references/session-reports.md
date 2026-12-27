# Session reports

Read this when someone asks a session for a "session report", or asks it who it is, which session
or conversation it is, or which skills, plugins and versions it can use.

A session report is one copy-and-paste block that identifies an AI session and every skill set it
can use, in the same order and with the same labels whatever the surface: a chat on
claude.ai, ChatGPT or Gemini, a coding agent such as Claude Code, Codex, Copilot or Cursor in the
cloud or on a desktop, or an agent run by an SDK. People paste these
into issues, pull requests and other sessions, so two reports of the same setup must read the
same. Handoffs between sessions in a review loop are `review-loops`'; writing the skills
themselves is `skill-builder`'s.

## Rules

1. **Answer "session report" with the block below, and nothing else first.** No preamble. Any
   wording that asks who the session is, what it can use, or at what version gets the same
   block.
2. **Use the labels and order exactly as written.** One fenced `text` block, plain text, labels
   padded to one column, every line at most 100 characters. A field with nothing in it says
   `none`; one the session can't read says `unknown (` and the reason `)`. Never drop a line.
3. **Read every value; never infer one.** Run the command or read the file each line names in
   the Why section's table. A value two sources disagree on gives both, each with its source.
4. **Name each skill set by where it came from, exactly as found:** the marketplace or catalog
   name, or the manifest's path. Never relabel one "public", "private" or "the owner's": the
   session can't tell, and three reports of one setup once used three different labels.
5. **Give each set's version as the set declares it,** and say where it was read. A plugin with
   no `version` gets `none declared` and the identifier the platform uses in its place: Claude
   Code falls back to the source's commit, shortened (fact `report-plugin-version-computed`).
6. **List what loaded, then what shipped and didn't.** A skill on disk that the set's manifest
   doesn't list, or a skill the listing shows by name only, is a finding, not a footnote.
7. **Count the platform's own skills; don't list them.** The vendor's built-in or synced skills
   take one line: how many, the newest sync date, and where the list is.
8. **Leave out private identifiers.** No email address, organization or account ID, container
   ID, token, home-folder path or hostname. The session link and session ID identify the
   session. If a person asks for more, give it outside the block.
9. **Give times in UTC with the zone,** and the person's local time first where their
   instructions ask for it.
10. **Add the work section only where there's work.** A session with a repository or a task gives
    repository, branch, head commit, pull request, CI and what it waits on, in at most eight
    lines; others write `none`. A repository whose instructions require its own handoff block
    puts it after the end line.

### The block

```text
=== SESSION REPORT ===
Report time:   2026-12-09 03:00 UTC
Session:       <title>, <session link>
Session ID:    <ID>, started <UTC time>
Surface:       <product, and chat | cloud | desktop | editor | SDK agent>
Model:         <model ID> (configured); <model ID> (last served)
Harness:       <product and version, with the command it came from>
Repository:    <owner/name> @ <branch>, head <full SHA> | none
Conversation:  <one line: what this session is for>

--- SKILL SETS ---
<set name> (<marketplace, catalog or manifest path>)
  Version:     <declared version | none declared>, read from <file or command>
  Loaded:      <n>: <skill>, <skill>, ...
  Not loaded:  <skills shipped but not loaded, and why> | none
<next set, in this order: marketplace plugins, installed skill manifests, the repository's own
 skills, then one line for the platform's own>
Platform:      <n> <vendor> skills, newest synced <UTC date>, listed by <command>

--- FINDINGS ---
1. <what is wrong or odd, its evidence, and who can fix it> | none

--- WORK ---
<repository, branch, pull request, CI, waiting on> | none
=== END ===
```

## Mistakes

- **Answering each question in its own reply.** The person needed one block to paste; three
  replies make three formats.
- **Labeling skill sets by guess.** A session called the public skills "private (owner's
  bundle)", another called the vendor's skills "public": the reader can't tell which set is which.
- **Taking an environment variable for the version.** One session read a harness version from
  an environment variable that differed from what `claude --version` printed; give the command's
  answer, and both if they differ.
- **Reporting "all loaded" from what's on disk.** A plugin can ship a skill folder its manifest
  doesn't list, and the listing can drop a skill's description past its budget (fact
  `report-listing-budget`). Report what loaded.
- **Pasting identifiers that aren't the reader's business.** Organization and account IDs, an
  email address and a container ID ended up in blocks meant for any repository.
- **Listing every vendor skill with its date.** Twenty lines of the platform's own skills bury the
  two lines that differ between sessions.
- **Folding work into the identity lines.** Branches, pull requests and open items belong in the
  work section, so the top of every report stays comparable.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Format | Labels, order or the end line differ from the block | `DRIFT` | Rewrite to the block |
| Skill set names | "public", "private" or a guessed label instead of the source as found | `GAP` | Name the marketplace, catalog or path |
| Versions | A version with no source, or an inferred one | `GAP` | Read it and say from where |
| Loaded against shipped | Skills shipped but not loaded, unreported | `GAP` | List them under Not loaded, and in Findings |
| Private identifiers | Email, organization or account ID, container ID, token or path in the block | `BLOCKER` | Remove it before the block is pasted anywhere |
| Times | A time with no zone | `DRIFT` | Give UTC with its zone |

## Why

### One block, one format

- **The advice:** reply with the fixed block, labels and order unchanged.
- **The reason:** the reports exist to be compared. Six sessions asked the same questions on one
  evening returned six formats; differences between setups were lost among differences in
  layout, and one report pasted three times went unnoticed.
- **What others do, and why:** support tools print a fixed diagnostic block (`/doctor`,
  `--version` with build details) for the same reason: a fixed shape makes a difference stand
  out.
- **What it costs:** less room for a session to explain itself; prose goes after the block.
- **When to choose differently:** a repository's own handoff format stays, after the end line.

### Read, don't infer

- **The advice:** take each value from its command or file, and give both where two disagree.
- **The reason:** the same harness was reported as three different versions by three sessions,
  each from a different source, and none said which. A wrong value pasted into an issue sends
  the fix to the wrong place.
- **What others do, and why:** bug templates ask for the output of a version command, not the
  reporter's memory of it.
- **What it costs:** a few commands per report.
- **When to choose differently:** where a value can't be read, say `unknown` and why.

Where each value comes from:

| Line | Claude Code | claude.ai chat with a shell |
|---|---|---|
| Session, Session ID, Model | The session tool, where one exists, or the session link | The same |
| Harness | `claude --version` | `claude --version`, if present |
| Repository | `git rev-parse --abbrev-ref HEAD` and `git rev-parse HEAD` | none |
| Plugin sets | `/plugin`'s Installed tab or `claude plugin list`, and each plugin's `.claude-plugin/plugin.json` | The synced plugins' folders and their `plugin.json` |
| Installed skill manifests | The manifest file in the skills folder that installed them | The same |
| What loaded | `/skills`, which leaves out bundled skills (fact `report-skills-command`) | The skills offered in the session |
| Platform skills | The synced skills' manifest | The same |

In another tool, read the same lines from its own version command, model picker and list of skills,
and write `unknown (` and why `)` for a line it has no answer to. Never fill one in from this table.

### Sets named by source

- **The advice:** name a skill set by its marketplace, catalog or manifest path.
- **The reason:** whether a set is public or private is a property of the repository it came from,
  which the session often can't see; the source name is on disk and is the same in every
  report.
- **What others do, and why:** package managers report a package's registry, not a judgment of it.
- **What it costs:** names that mean little to a newcomer; the person's own notes can map them.
- **When to choose differently:** never guess; add a description after the name only if a file in
  the session says it.

### Loaded, not shipped

- **The advice:** report what loaded, and list what shipped but didn't.
- **The reason:** a marketplace entry that lists skills loads only those, whatever its source
  ships, and a plugin's own version, where set, wins over the entry's (fact
  `report-plugin-version-pins`). A skill shipped in every chat went unused for two days because
  an entry's list lagged its pin; three session reports found it.
- **What others do, and why:** dependency audits compare a lock file against what's installed.
- **What it costs:** one more line per set.
- **When to choose differently:** when nothing differs, write `none`.

### No private identifiers

- **The advice:** identify the session by its link and ID, nothing else.
- **The reason:** reports are pasted into issues, other sessions and public repositories. An
  account's email and IDs identify a person and an organization and help an attacker more than a
  reader.
- **What others do, and why:** crash reporters strip user paths and hostnames by default.
- **What it costs:** a support case that needs an account ID asks for it separately.
- **When to choose differently:** a private channel to the vendor's support, on request.

## Facts

Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `report-plugin-version-computed` | Claude Code gives every installed plugin a version, its own or one computed from the source, and detects updates by it | [Claude Code: plugin loading](https://code.claude.com/docs/en/plugins/loading) | "Claude Code computes a version for every plugin it installs, and that version is how it detects an update." | 2026-12-09 | 2027-06-09 |
| `report-plugin-version-pins` | A plugin's `version` pins it to that version until changed, except from a claude.ai marketplace, a `command` source or a local path | [Claude Code: plugins reference](https://code.claude.com/docs/en/plugins-reference) | "Setting it pins the plugin to that version until you change it" and "aren't pinned by this field" | 2026-12-24 | 2027-06-24 |
| `report-listing-budget` | A skill's description in the listing is cut at 1,536 characters, and the whole listing has a budget | [Claude Code: skills](https://code.claude.com/docs/en/skills) | "is truncated at 1,536 characters in the skill listing" | 2026-12-09 | 2027-06-09 |
| `report-skills-command` | `/skills` lists the skills loaded, without the bundled ones | [Claude Code: skills](https://code.claude.com/docs/en/skills) | "which omits bundled skills" | 2026-12-09 | 2027-06-09 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Claude Code documentation](https://code.claude.com/docs/en/plugins-reference) | Plugin versions, marketplace entries, the skill listing and its commands | Copyright Anthropic; stated in our own words with a link, short quotes only |
| Six session reports given on one evening in 2026-12, read by the owner's session | The differences the format removes | Our own observation |
