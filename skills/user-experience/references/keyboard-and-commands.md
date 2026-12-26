# Keyboard shortcuts and commands

Read this for keyboard shortcuts and command palettes: the standard keys on Windows, macOS, GNOME
and KDE, picking keys for your own actions, what a web page must leave to the browser and to
screen readers, single-letter shortcuts, letting people change keys, showing shortcuts in menus
and tooltips, and `aria-keyshortcuts`.

Reaching every control by keyboard, and visible focus, is `accessibility`'s. Default buttons and Esc
in dialogs are `windows-and-dialogs`', a grid's keys `tables-and-grids`', F1 and Help `user-help`'s,
and terminal programs `command-line-interfaces`'.

## Rules

1. **A shortcut is a second way, never the only way.** Every action is also in a menu or on a
   button (facts `kbd-kde-rules`, `kbd-apg-rules`).
2. **Use the platform's key for a standard action,** by the table below, and never give that key
   another job (fact `kbd-apple-repurpose`). Take it from the toolkit, such as KDE's
   `KStandardShortcut`, instead of typing it in (fact `kbd-kde-rules`).
3. **Give a key only to what people do often.** GNOME says not to cover everything; KDE says to,
   or let people assign their own (facts `kbd-gnome-rules`, `kbd-kde-rules`). Extra keys are more
   to remember and more to clash.
4. **For your own actions, take Ctrl and a letter** (Command on a Mac), with Shift to reverse or
   extend one. Leave Alt to menus, and the Windows, Super or Meta key to the system (facts
   `kbd-gnome-rules`, `kbd-kde-rules`). Ctrl+Alt is AltGr on many European keyboards, where it
   types characters.
5. **On the web, keep off the keys below** that belong to the browser or a screen reader.
6. **A shortcut that's one character, such as `?` or `J`, needs an off switch, a way to change it,
   or to work only while its part of the page has focus.** That's WCAG 2.1.4, Level A (fact
   `kbd-wcag-character`). "G then I" counts too.
7. **Show each shortcut where the action is:** in the menu item and the tooltip, written for the
   person's platform, and in one list that F1 or Help reaches (fact `kbd-ms-interactions`).
8. **Keep the commands in one table in code** that feeds the handler, the menus, the palette and
   the list. Four copies drift.
9. **Let people change shortcuts in a program they use all day,** and refuse a clash by naming
   the action that has the key.

### Standard keys

| Action | Windows | macOS | GNOME | KDE |
|---|---|---|---|---|
| New, save, print | Ctrl+N, S, P | Command-N, S, P | Ctrl+N, S, P | Ctrl+N, S, P |
| Close the window or tab | Ctrl+W | Command-W | Ctrl+W | Ctrl+W |
| Quit | None listed | Command-Q | Ctrl+Q | Ctrl+Q |
| Undo; redo | Ctrl+Z; Ctrl+Y | Command-Z; Shift-Command-Z | Ctrl+Z; Shift+Ctrl+Z | Ctrl+Z; Shift+Ctrl+Z |
| Find; next match | Ctrl+F; F3 | Command-F; Command-G | Ctrl+F; Ctrl+G | Ctrl+F; F3 |
| Replace | Ctrl+H | None listed | Ctrl+H | Ctrl+R |
| Refresh | F5 or Ctrl+R | None listed | Ctrl+R | F5 |
| Settings | None listed | Command-comma | Ctrl+comma | Ctrl+Shift+comma |
| Help | F1 | Command-? | F1 | F1 |
| Rename | F2 | None listed | None listed | F2 |
| List of shortcuts | None listed | None listed | Ctrl+? | Ctrl+Alt+comma |
| Facts | `kbd-ms-table`, `uh-win7-help` | `kbd-apple-table` | `kbd-gnome-table` | `kbd-kde-table`, `kbd-kde-source` |

"None listed" means that platform's table doesn't have one, not that none exists. **The traps:**
Ctrl+H replaces on Windows, and Command-H hides the app on a Mac; Ctrl+R refreshes on Windows and
replaces on KDE; redo differs, so accept both Ctrl+Y and Ctrl+Shift+Z on Windows. Microsoft's own
two pages disagree on Ctrl+E: edit on one, search on the other (facts `kbd-ms-table`,
`kbd-ms-interactions`). Letters move with the language: Spanish Windows uses Ctrl+N for bold.

### Keys a web page leaves alone

- **Never reach the page in a normal tab:** Ctrl+N, Ctrl+T, Ctrl+W, Ctrl+Shift+N and Ctrl+Tab.
  Tried on 2026-12-26 in Chrome 158 on Linux. In an installed web app's own window, Chromium keeps
  none back (fact `kbd-chromium-app`), so "it works in my installed copy" proves nothing.
- **Reach the page, but people rely on them:** the address bar, refresh, find, bookmarks and
  history (fact `kbd-apg-avoid`). Take one only when yours does the same job for the page, such
  as save in an editor, and the browser's own is rarely wanted there and still in its menu.
- **Screen readers' own:** anything with Insert, Caps Lock or Scroll Lock, and Control-Option on a
  Mac (facts `kbd-apg-avoid`, `kbd-nvda`, `kbd-voiceover`).
- **Single letters:** in browse mode, a Windows screen reader takes them to jump around the page,
  such as H for the next heading in JAWS (facts `kbd-nvda`, `kbd-jaws`). Yours never
  arrives.

### Command palettes

A search box that lists the program's actions and runs the one chosen. It earns its place when
the menus are long and people work in the program daily.

- **The key isn't settled.** VS Code and Windows Terminal use Ctrl+Shift+P, and KDE's own bar uses
  Ctrl+Alt+I (facts `kbd-vscode`, `kbd-terminal`, `kbd-kde-bar`). No platform guide read names
  Ctrl+K, which many web apps use.
- **On the web, Ctrl+K takes the browser's search key** in Chrome and Edge, and Edge prints with
  Ctrl+Shift+P (facts `kbd-chrome-k`, `kbd-edge-keys`). Ctrl+K is the better of the two, because
  Ctrl+L still reaches the address bar. Show a button too.
- **List every action the person can use,** by its menu name, with its shortcut beside it, so the
  palette teaches the keys. Leave out what they aren't allowed to do.
- **It never replaces the menu:** people can't search for what they don't know exists.

### A handler that behaves

Tested in Chrome 158 on 2026-12-26: Ctrl+K ran the command and the next letter went to the page.
Without the handler, both went to the address bar.

```javascript
const isMac = /Mac|iPhone|iPad/.test(navigator.platform);

/** Runs the matching command. Each is { key: "k", shift: false, run: openPalette }. */
export function listenForShortcuts(commands, target = document) {
  target.addEventListener("keydown", (event) => {
    if (event.defaultPrevented || event.isComposing || event.repeat || event.altKey) return;
    const held = isMac ? event.metaKey && !event.ctrlKey : event.ctrlKey && !event.metaKey;
    if (!held) return;
    const pressed = event.key.toLowerCase();
    const command = commands.find((c) => c.key === pressed && Boolean(c.shift) === event.shiftKey);
    if (!command) return;
    event.preventDefault();
    command.run();
  });
}
```

Put `aria-keyshortcuts="Control+K"` on the button that does the same thing: modifiers first, a
space between alternatives. It only tells a screen reader; it runs nothing, and sighted people
need the tooltip as well (fact `kbd-aria`).

## Mistakes

- **Shortcuts on `?`, `/` or `J` with no off switch.** Someone dictating by voice sets off a string
  of commands.
- **`if (e.key === "s") save()`** with no check for a modifier or for typing in a field.
- **Showing "Ctrl+S" to a Mac user,** or "⌘K" to everyone.
- **Alt+letter in a web page.** It's the browser's menus, and the character key on a Mac.
- **Trusting `accesskey`.** Its keys differ by browser and nobody is told them.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| An action only a key can reach | Each shortcut against the menus and buttons | `GAP`; `BLOCKER` for a needed one | Add the visible way |
| Character keys with no way out | `keydown` handlers with no modifier test | `GAP` (WCAG 2.1.4, Level A) | Rule 6 |
| A standard key doing another job | The code's keys against the table | `GAP` | The platform's meaning |
| A screen reader's or the system's key | Insert, Caps Lock, Control-Option, the Windows key | `GAP` | Ctrl and a letter |
| Shortcuts nobody can find | Keys in code missing from menus, tooltips and the list | `GAP` | Rule 7 |
| The list and the code disagree | Try each listed key | `DRIFT` | One table feeds both |
| Untested with a screen reader | No record of a pass | `UNVERIFIABLE-HERE` from code | Try it in NVDA |

## Why

- **The reason:** people bring their keys with them. Apple warns that a familiar key with a new
  meaning confuses (fact `kbd-apple-repurpose`), and the W3C that a clash can cut someone off from
  a function they depend on (fact `kbd-apg-rules`).
- **What others do:** the platforms agree on the common keys and split on the rest. For web apps
  there is the W3C's advice, whose section on taking a browser's key is unfinished.
- **What it costs:** a table to keep, a list to show, and a try in each browser and one screen
  reader. Letting people change keys adds a settings page.
- **When to choose differently:** a full-screen tool for trained staff, on machines you control,
  may use function keys and single letters, with the off switch still there. A small internal form
  needs only Tab, Enter and Esc to work.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `kbd-ms-table` | Windows: the common keys; some move with the language | [Keyboard accelerators](https://learn.microsoft.com/en-us/windows/apps/develop/input/keyboard-accelerators) | "make keyboard accelerators consistent across Windows applications" and "Ctrl+N is used for bold instead of Ctrl+B" and "Begin editing" | 2026-12-26 | 2027-06-26 |
| `kbd-ms-interactions` | Windows: shortcuts are shown in menus, tooltips and Help; Ctrl+E searches in many apps | [Keyboard interactions](https://learn.microsoft.com/en-us/windows/apps/develop/input/keyboard-interactions) | "documented only in menus, tooltips, and Help." and "(and many Microsoft Store applications) launches search" | 2026-12-26 | 2027-06-26 |
| `kbd-apple-table` | macOS: the standard keys | [Keyboards](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/keyboards.json) | "Apple defines standard keyboard shortcuts to work consistently" | 2026-12-26 | 2027-06-26 |
| `kbd-apple-repurpose` | Apple: standard keys keep their meaning | [Keyboards](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/keyboards.json) | "don’t repurpose standard keyboard shortcuts for custom actions" | 2026-12-26 | 2027-12-26 |
| `kbd-gnome-table` | GNOME: the standard keys | [Keyboard reference](https://developer.gnome.org/hig/reference/keyboard.html) | "Opens the keyboard shortcuts dialog." | 2026-12-26 | 2027-06-26 |
| `kbd-gnome-rules` | GNOME: not a key for everything; Shift+Ctrl reverses or extends; no Alt, no Super | [Keyboard](https://developer.gnome.org/hig/guidelines/keyboard.html) | "assign shortcuts for everything" and "shortcuts that reverse or extend another function" and "Do not use Alt for shortcut keys, as this may conflict with access keys." and "GNOME reserves the use of the Super key" | 2026-12-26 | 2027-12-26 |
| `kbd-kde-table` | KDE: the standard keys | [KStandardShortcut](https://api.kde.org/kstandardshortcut.html) | "Find and replace matches. Default: Ctrl-r" and "Reload. Default: F5" and "Default: Shift-Ctrl-z" | 2026-12-26 | 2027-06-26 |
| `kbd-kde-source` | KDE: settings and the shortcut list | [KConfig source](https://raw.githubusercontent.com/KDE/kconfig/master/src/gui/kstandardshortcut.cpp) | "CTRLALT(Comma)" and "CTRLSHIFT(Comma)" | 2026-12-26 | 2027-06-26 |
| `kbd-kde-rules` | KDE: never only by key; a key for every action, or let people set one; standard keys from the toolkit; no Meta | [Powerful when needed](https://develop.kde.org/hig/powerful_when_needed/) | "never rely exclusively on keyboard shortcuts or context menus to access functionality" and "at least make shortcuts assignable by the user" and "use the shortcuts provided by" and "Don't use the Meta key for app-specific shortcuts" | 2026-12-26 | 2027-12-26 |
| `kbd-kde-bar` | KDE's command bar | [Kdenlive: Shortcuts](https://docs.kdenlive.org/en/user_interface/shortcuts.html) | "The shortcut is defined by KDE-Framework, so do not change it." | 2026-12-26 | 2027-06-26 |
| `kbd-vscode` | VS Code's palette key | [Keybindings](https://code.visualstudio.com/docs/getstarted/keybindings) | "Ctrl+Shift+P is bound to" | 2026-12-26 | 2027-06-26 |
| `kbd-terminal` | Windows Terminal's palette key | [Command palette](https://learn.microsoft.com/en-us/windows/terminal/command-palette) | "Type Ctrl+Shift+P to open the command palette." | 2026-12-26 | 2027-06-26 |
| `kbd-chrome-k` | Chrome: Ctrl+K or Ctrl+E searches | [Chrome shortcuts](https://support.google.com/chrome/answer/157179?hl=en) | "Search from anywhere on the page" | 2026-12-26 | 2027-06-26 |
| `kbd-edge-keys` | Edge: Ctrl+K searches; Ctrl+Shift+P prints | [Edge shortcuts](https://support.microsoft.com/en-us/microsoft-edge/keyboard-shortcuts-in-microsoft-edge-50d3edab-30d9-c7e4-21ce-37fe2713cfad) | "Open a search query in the address bar" and "Print using the system dialog" | 2026-12-26 | 2027-06-26 |
| `kbd-chromium-app` | Chromium reserves no keys in an app window | [Chromium source](https://raw.githubusercontent.com/chromium/chromium/main/chrome/browser/ui/browser_command_controller.cc) | "In Apps mode, no keys are reserved." | 2026-12-26 | 2027-06-26 |
| `kbd-apg-rules` | W3C: shortcuts don't replace navigation, and a clash can cut someone off | [APG: Keyboard](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) | "Do not use keyboard shortcuts as a substitute for access via navigation." and "Conflicts can block efficient access to functions that are essential to the user" | 2026-12-26 | 2027-12-26 |
| `kbd-apg-avoid` | W3C: browser and screen reader keys to avoid, and when to take one | [APG: Keyboard](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) | "Address or location bar" and "There is an efficient, alternative path to the browser function." and "Insert + any combination of other keys" and "Scroll Lock + any combination of other keys" | 2026-12-26 | 2027-12-26 |
| `kbd-wcag-character` | WCAG 2.1.4: off, changeable, or only on focus | [Understanding 2.1.4](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html) | "Active only on focus" and "Character-key shortcuts are easy to accidentally trigger" | 2026-12-26 | 2027-12-26 |
| `kbd-aria` | `aria-keyshortcuts` describes and runs nothing; a tooltip tells everyone else | [WAI-ARIA 1.2](https://www.w3.org/TR/wai-aria-1.2/) | "Authors MUST handle scripted keyboard events to process aria-keyshortcuts" and "such as through the use of a tooltip" | 2026-12-26 | 2027-12-26 |
| `kbd-nvda` | NVDA's own key, and the single letters it takes in browse mode | [NVDA user guide](https://download.nvaccess.org/documentation/userGuide.html) | "can be used as the NVDA modifier key" and "single character keys to jump to certain fields in the document" | 2026-12-26 | 2027-06-26 |
| `kbd-voiceover` | VoiceOver: Control and Option, or Caps Lock | [VoiceOver guide](https://support.apple.com/guide/voiceover/use-voiceover-keys-cpvokys06/mac) | "By default, you can press Control and Option together or just press Caps Lock." | 2026-12-26 | 2027-06-26 |
| `kbd-jaws` | JAWS: H is the next heading | [JAWS hotkeys](https://www.freedomscientific.com/training/jaws/hotkeys/) | Checked by hand, 2026-12-26: “Next Heading” | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Learn; Edge support | Windows' keys, Terminal, Edge | Mostly CC BY 4.0; all rights reserved: short quotes |
| Apple HIG and VoiceOver guide; Chrome help; JAWS hotkeys; VS Code docs | Keys | All rights reserved: short quotes |
| GNOME HIG; KDE HIG and API docs; Kdenlive manual | Keys and rules | Not stated on the page; CC BY-SA 4.0: short quotes |
| KConfig; Chromium | Defaults, reserved keys | LGPL-2.0-or-later; BSD-3-Clause: short quotes |
| W3C: APG, WCAG 2.2, WAI-ARIA 1.2 | Clashes, single keys, `aria-keyshortcuts` | W3C licenses: short quotes |
| NVDA user guide | Browse mode, its key | GPL-2.0-or-later: short quotes |
