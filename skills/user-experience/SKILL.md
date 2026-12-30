---
name: user-experience
description: "How a desktop, web or command-line program behaves: layout, forms, tables, wording, shortcuts, dialogs, settings, help, release notes, crash reports, feedback. Read it before building or testing an interface, and before any question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# User experience

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How a program behaves for the person using it: what a current interface on its platform is
built from, whether its status is current, whether its windows and dialogs appear when they
should and nowhere else, whether its settings are easy to find and mean one thing each, how a
command-line program serves people and scripts, how people learn it and find help, how a screen
nobody touches stays readable and true, how to test all of that, and how to learn what's wrong
once people use it. It serves power-user programs as well
as simple ones: it never trades away a useful option to make a screen shorter. How the interface
looks (themes, palettes, charts) belongs to `visual-design`, accessibility to its `accessibility`
module, with the HTML basics in `coding`'s `html-coding`, and what people do
at work around a program to `human-factors`; the code itself to `coding`, and general test
design to `testing`.

## What applies to every module

These summarize the modules; each module holds the cases, the checks and the reasons, so read
the one that fits before answering.

1. **Follow the platform's guidelines,** GNOME's, KDE's, Apple's or Microsoft's, over a
   toolkit's defaults or a habit from another platform. The platforms set the rules; toolkits
   implement them.
2. **What the screen says is true now.** A status, a device list or a verdict that outlives the
   state it describes is a defect, not a cosmetic issue.
3. **Nothing appears that the person didn't ask for or can't see.** A window opens at once
   but shows no value before it's true; no dialog comes out of nowhere or hides behind another.
4. **Keep every useful option, and make the common path short:** good defaults, presets, and
   advanced options one step away.
5. **Prefer undo to a confirmation dialog** for anything that can be undone.
6. **Check behavior by running the program,** or with a test that drives it. Reading the code
   finds candidates; it can't show timing, stacking or focus.
7. **Easy to use comes first, with help where people need it.** How to build that help is
   `user-help`'s; read it for any question on labels, hints, tooltips, onboarding or help files.
8. **Try it on every system and kind of PC it's for:** Windows 11 and each Linux desktop it names,
   at 100% and 150% scaling, and as a user with no administrator rights, as many are at work.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`usability-review`](references/usability-review.md) | Reviewing a program for what would confuse or annoy its users, with severity ratings; status and feedback that stay current; counts that say what they count; error messages; preventing and undoing destructive actions; making frequent actions faster for experts without removing options |
| [`windows-and-dialogs`](references/windows-and-dialogs.md) | When a window or dialog should appear; modality, parents and focus; default buttons; one dialog at a time (Qt, GNOME, WinUI's ContentDialog, Apple); nothing hidden behind another, and no value shown before it's true; confirmation or undo; reviewing dialog code |
| [`progress-and-notifications`](references/progress-and-notifications.md) | Work that takes time: nothing, a spinner or a bar; percent and time left; Cancel or Stop; background work and closing the window; opening while data loads; notifications, sounds and taskbar progress |
| [`settings-and-options`](references/settings-and-options.md) | Defaults and presets, progressive disclosure, hiding or graying out an option that doesn't apply, each setting in one place with one meaning, where each platform puts its settings, confirming a save with wide effects, an inventory of every setting, how many choices is too many, and power users' options |
| [`gui-testing`](references/gui-testing.md) | Driving a GUI from tests per toolkit (Qt, GTK, web, Electron, Windows, macOS, Appium), catching windows that appear wrongly or status that goes stale, and running with no display or on a hosted Windows runner |
| [`testing-with-people`](references/testing-with-people.md) | Watching people use a program: writing tasks, think-aloud, how many people, SUS scores, cognitive walkthroughs, evaluators who disagree, consent and recordings; what an AI review can't replace |
| [`feedback-loop`](references/feedback-loop.md) | Learning what's wrong once people use a program, and fixing it safely: in-app reports, GitHub issue forms filled from the app, usage data only with consent, severity apart from priority, whether a fix helped and how many people that takes, views apart from state, and internal tools on a local network |
| [`crash-reporting`](references/crash-reporting.md) | Why a desktop program crashed on someone else's machine, in Python, PySide6 or .NET: faulthandler and exception hooks, Qt's message handler, minidumps and .NET dumps, symbols and PDBs, tracebacks from PyInstaller and Nuitka builds, what Sentry's SDK sends, hosting Sentry, GlitchTip or Bugsink, and the crash file a person sends |
| [`interface-patterns`](references/interface-patterns.md) | What a current interface is built from: each platform's design language and toolkit at a supported release, stock components first, layout by window width, dense power-user screens, and loading, empty, failed and offline states, with changes shown before the server confirms them |
| [`forms`](references/forms.md) | Forms: one column or two, labels, marking required and optional, when to check an answer and when to show its error, where errors go, keeping what was typed after a refused save, a value the program corrects, dates and scanned codes, disabled submit buttons, long forms |
| [`tables-and-grids`](references/tables-and-grids.md) | Tables people work in all day: columns, sorting, filters, a frozen header and first column that don't hide the focus, editing in place, what Tab and Enter do, table or grid to a screen reader, stripes, how many rows, and choosing a component on the web (AG Grid, TanStack Table, Tabulator), in Qt, WPF and WinUI |
| [`changing-a-layout`](references/changing-a-layout.md) | Moving, renaming or replacing something people already know: what a move costs them, with the measurements there are, in steps or all at once, keeping the old one for a while, telling people, and when to go back |
| [`interface-text`](references/interface-text.md) | The words on the screen: buttons, menus and labels, capitals per platform, OK and Yes, contractions, ellipses, and the text of an empty view |
| [`design-systems`](references/design-systems.md) | Keeping many screens consistent: shared components, an inventory, lint rules, Storybook, screens written by AI assistants, DESIGN.md, and design system MCP servers |
| [`keyboard-and-commands`](references/keyboard-and-commands.md) | Keyboard shortcuts and command palettes: standard keys per platform, keys a web page must not take, single-letter shortcuts, showing shortcuts, and `aria-keyshortcuts` |
| [`command-line-interfaces`](references/command-line-interfaces.md) | Command-line programs for people and scripts: POSIX and GNU option syntax, help and version, stdout against stderr, machine-readable output, color and NO_COLOR, prompts only on a terminal, dry runs and quiet mode, secrets kept off flags, and argument parsers per language |
| [`user-help`](references/user-help.md) | Help that makes a program easy to learn: labels and hint text first, placeholders, tooltips and info buttons and their accessibility limits, errors that link to the exact help topic, first-run tours against help in context, empty states that teach, task-based help topics, F1 and Help menus on Windows, macOS, GNOME and KDE, help versioned with the release, and measuring whether help works |
| [`release-notes`](references/release-notes.md) | Telling the people who use a program what changed: what's new messages and dialogs, notes for Flathub, app stores and AppStream, a wrong number that's now fixed, planned downtime, a removed feature, and telling the person who reported a fault |
| [`wall-displays`](references/wall-displays.md) | Screens read from across a room and never touched, such as a status board on a TV: text sized by viewing distance, fitting every likely resolution and scaling without scrolling, no hover-only meaning, a key for every color and mark, calm status and alarms, data age and what to show when the source is down, and kiosk mode that comes back after a reboot (Windows Assigned Access, ChromeOS, Raspberry Pi OS) |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
