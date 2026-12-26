# Changing a layout people know

Read this for moving, renaming or replacing something people already use without thinking: what a
move costs them, when it's worth it, whether to change it in steps or all at once, keeping the old
one for a while, telling people, and going back when it was a mistake.

Finding out what a habit is for comes first, and is the `human-factors` skill's. Which layout is
better is `usability-review`'s and `testing-with-people`'s; keys and menus
`keyboard-and-commands`'; settings that keep a preference `settings-and-options`'; collecting
complaints `feedback-loop`'s; moving many screens to one design `design-systems`'.

## Rules

1. **Leave a control where it is unless the move fixes something you can name.** A tidier screen
   isn't enough: people with practice pay for it, and new people gain little.
2. **Add without moving.** A new control goes at the end or in a free space, never in the middle of
   a row people know. Don't sort a menu by what's used most: it moves as they work.
3. **Expect everyone to be slower at first, and say so before the change.** Even a small change
   slowed the parts that hadn't moved (fact `chg-retro`).
4. **Measure the task before the change,** on the people who do it daily: how long, and how many
   mistakes. Without the first number nobody can tell a dip from a mistake.
5. **Change in one step where one thing moves.** Where a whole screen changes, go through a version
   between the two, if one makes sense by itself (fact `chg-steps`).
6. **Keep the old one behind a named switch for a stated time,** with an end date and the reason
   people went back. Remember the choice for each person. Don't flip people between the two:
   the first switches back and forth cost the most (fact `chg-retro`).
7. **Tell people before, in the program and in one place:** what moves, from where to where, why,
   and how to go back. A picture of both beats a paragraph.
8. **Leave a pointer at the old place** for as long as the switch lasts: "Export moved to File".
   Keep old shortcuts and old links working for good.
9. **Pick the day.** Not before a deadline, a month end or a holiday, and not with another change.
10. **Decide beforehand what would make you go back,** and go back if it happens. For example: the
    task is still slower after four weeks, or errors have risen.

### How to introduce it

| Size of the change | Do this |
|---|---|
| One control moves or is renamed | Change it, leave a pointer, say so in the release notes |
| A screen is rearranged | Try it with a few of its daily users, then the switch, off at first; on for new people; on for everyone; then the old one goes |
| The program is replaced | The same, by team, with the old program readable until the last record is checked |
| A safety control, or one used in a hurry | Don't move it. If it must move, train people first, and never run both layouts at once |

A message that does its job:

```text
On Monday, Jan 18, the Orders screen changes.

Moved:    Export, from the toolbar to the File menu. Ctrl+E still works.
New:      A Late filter, to the right of Search.
Same:     Everything else is where it was.
Why:      Export was next to Delete, and people hit the wrong one.
Go back:  View > Classic orders screen, until Mar 31. Please say what sent you back.
```

## Mistakes

- **Calling it resistance.** People who were fast are now slow, and they can tell.
- **Judging the change in its first week,** good or bad. The dip and the novelty are both at their
  largest.
- **Asking people which they prefer, and stopping there.** Prefer and perform differ, and people
  prefer the one they know until they've had practice (fact `chg-steps`).
- **Two layouts for good.** Each fix is made twice, help fits neither, and people who share a
  machine meet both.
- **A switch nobody can find, or one that forgets.**
- **A redesign and new features in one release,** so nobody can say which one hurt.
- **"Users adapt in a few weeks," with nothing measured.** The usual source is a vendor's survey
  (fact `chg-forrester`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A control moved with no reason written | The change log or pull request says "cleaner" or "modern" | `GAP` | Name the problem, or put it back |
| No way back | A changed screen with no switch and no old release to install | `GAP` | The switch, with an end date |
| No numbers from before | Nobody can say how long the task took | `GAP` | Time five people before the change |
| Dead shortcut or link | Try each old key and bookmark | `BLOCKER` | Make it work again |
| Safety control moved | Compare stop, cancel and delete with the last release | `BLOCKER` | Put it back |
| An order that changes by itself | Menus or lists sorted by recent use, with no fixed copy | `GAP` | A fixed order, recent ones listed apart |
| Two layouts past the end date | The switch is older than its date | `DRIFT` | Remove the old one, or keep it and say so |
| Whether people have caught up | Files can't show it | `UNVERIFIABLE-HERE` | Time the task again |

## Why

### Whether to move it

- **The reason:** practiced people don't read the screen, they reach. In one pair of studies,
  commands kept in fixed places beat both menus and Microsoft's Ribbon for people with experience,
  and made no difference to beginners (fact `chg-commandmaps`). A move spends exactly that.
- **What others do:** many programs move things in every release. Microsoft moved Windows 8's
  Start and brought back a visible Start button in 8.1 (fact `chg-win81`).
- **What it costs:** a screen that only ever gains controls gets crowded, so remove what nobody
  uses, and check first that nobody does.
- **When to choose differently:** the old place causes harm, such as Export beside Delete, or
  the program is so new that nobody has practice.

### How big the dip is

There's no single number, and none of these is your program:

| Study | People | Found |
|---|---|---|
| Office 2003 and 2007 compared, a 2010 master's thesis | 50, each with a year or more on both | Excel 2003 still came out ahead on time, tasks finished, errors and satisfaction; no overall winner in Word or PowerPoint (fact `chg-office`) |
| Two keyboard layouts, 2020 | A lab study with abstract layouts | Learning a slightly different one slowed the whole of the first; less with each switch (fact `chg-retro`) |
| A maze game with changed controls, 2014 | 8 for each comparison | A better set of controls was worse at first; one between the two made the change smoother (fact `chg-steps`) |
| Office 2007, paid for by Microsoft | A survey | Slower for a short time, then faster "within a few weeks" (fact `chg-forrester`) |

The first and last disagree about the same product. One timed people, the other asked them, and the
one that asked was paid for by the seller. So time your own.

### Steps or all at once

- **The reason for steps:** each is small enough to learn, and shows which part hurts.
- **The reason against:** every step is a change, and three changes in a year can cost more than
  one. The maze study tried a single step in between, and nothing tells us how many is too many.
- **When to choose differently:** two layouts that can't live side by side, such as a renumbered
  form that other people read, change on one day for everyone.

### Keeping the old one

- **What others do:** Google let people switch between old and new when Drive replaced its document
  list, one of ten steps, and reported a better reception than its other launches. It says itself
  that nobody has tested the steps one by one (fact `chg-drive`). JetBrains offered its new look as
  a choice, then made it the default for new users, then for all. It kept the old one as a plugin
  with a date (fact `chg-jetbrains`).
- **What it costs:** two of everything to test. JetBrains gives that as its reason for ending it.
- **When to choose differently:** the old one is unsafe, or it's one control, where a pointer will
  do.
- **Our addition, not measured:** the end date. Without one, the last people never move and the old
  one never goes.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `chg-retro` | Raissi and others, CHI 2020: a small change slows the whole learned layout, less with each alternation | [Retroactive transfer](https://bib.dbvis.de/uploadedFiles/RaissiRI_Chi20_submittedCR.pdf) | Checked by hand, 2026-12-26: “produced a significant performance drop for the entire previously learned interface” | 2026-12-26 | 2027-12-26 |
| `chg-steps` | Rosman and others, IUI 2014: 8 people a group; one interface in between eased the change; up to 40% kept the old one in the first eight mazes, about 20% after ten | [User learning and changing interfaces](https://www.raillab.org/publication/rosman-2014-user/rosman-2014-user.pdf) | Checked by hand, 2026-12-26: “intermediate interface can dramatically reduce the degradation” | 2026-12-26 | 2027-12-26 |
| `chg-commandmaps` | Scarr and others, CHI 2012: fixed places faster for experienced people, no difference for new ones | [CommandMaps](https://doi.org/10.1145/2207676.2207713) | Checked by hand, 2026-12-26: “for experienced users, CommandMaps are significantly faster than both menus and the Ribbon” | 2026-12-26 | 2027-12-26 |
| `chg-office` | A 2010 thesis, University of Puerto Rico at Mayagüez: Excel 2003 ahead of 2007 on every measure | [Thesis](https://scholar7-dev.uprm.edu/server/api/core/bitstreams/a03ca140-a7a4-4e5a-a37d-3089dd7ac9d8/content) | Checked by hand, 2026-12-26: “Excel 2003 is significantly superior to Excel 2007 in all the dependent variables” | 2026-12-26 | 2027-12-26 |
| `chg-forrester` | Forrester, commissioned by Microsoft, on Office 2007 | [Download page](https://www.microsoft.com/download/details.aspx?id=12263) | "The average user experiences a short-term reduction in productivity, but becomes more productive within a few weeks." | 2026-12-26 | 2027-12-26 |
| `chg-drive` | Google's own case study, 2013: ten steps, a better reception, no controlled test | [Change aversion](https://research.google.com/pubs/archive/41221.pdf) | Checked by hand, 2026-12-26: “Let users switch between new and old UI” | 2026-12-26 | 2027-12-26 |
| `chg-jetbrains` | JetBrains: preview 2022, default for new users in 2023.2, for all in 2024.2; the old one a plugin to at least July 2025 | [JetBrains, 2024](https://blog.jetbrains.com/idea/2024/10/bridging-the-gap-between-the-classic-and-new-uis/) | "we made the new UI the default for new users" and "We are committed to maintaining it until at least July 2025." and "Maintaining two different UIs places a significant load" | 2026-12-26 | 2027-12-26 |
| `chg-win81` | Windows 8.1 put the Windows logo back as the way to Start | [Windows blog, 2013-05-30](https://blogs.windows.com/windowsexperience/2013/05/30/continuing-the-windows-8-vision-with-windows-8-1/) | "to be the familiar Windows logo" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| CHI 2012, 2013 and 2020 papers; IUI 2014 paper | What a change costs, steps between, Google Drive's launch | Copyright of the authors or ACM: facts in our own words, short quotes |
| A University of Puerto Rico thesis, 2010 | Office 2003 and 2007 compared | Copyright of the author: facts in our own words, one short quote |
| Microsoft's download page and Windows blog; JetBrains' blog | The survey's claim; Start; a staged change | Not stated: facts in our own words, short quotes |
