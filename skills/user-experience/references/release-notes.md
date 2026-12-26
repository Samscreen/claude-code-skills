# Release notes people read

Read this for telling the people who use a program what changed: what to write and what to leave
out, a screen or message inside the program, notes for a store or a Linux software center, planned
downtime, a change people won't like, and telling the person who reported a fault that it's fixed.

Notes for someone upgrading a library or a server, support periods and security advisories are
`git-workflows`' `versioning-and-releases`; changelog entries and tags, its `releases-and-versions`;
giving the version to a few people first, its `careful-rollout`. Collecting reports is
`feedback-loop`; help topics are `user-help`; button and message wording, `interface-text`. Moving
something people know is `changing-a-layout`.

## Rules

1. **Write for the person doing the work, about their work.** What can they do now, what's in
   another place, and what must they do? A commit list answers none of these.
2. **What they must do comes first,** then what moved or went away, then what's new, then what's
   fixed.
3. **Never "bug fixes and improvements".** If nothing changed that a user can see, say that, or say
   nothing.
4. **Tell them where they already are:** in the program, once, and never in front of the work.
   Keep every past note one click away.
5. **Warn before a change that breaks a habit,** with the date, the reason and the new way. Not on
   the day.
6. **Tell the person who reported it, by name and by message,** which version has the fix. A line in
   the notes isn't telling them.
7. **Write it from the changes, and check it in the program.** Follow each instruction in the
   version that ships.

### One entry

Say what the reader sees, with the names on the screen, in one or two sentences:

| From the changelog | For the person using it |
|---|---|
| Refactor save pipeline to async writer | (Nothing, or "Saving a large order no longer freezes the window.") |
| Fix null due date in export | "Orders with no due date were left out of the Excel export. They're in it now. If you exported in December, export again." |
| Move settings to per-user store | "Your settings are now your own. Set your printer once more, in Settings > Printing." |
| Remove legacy report v1 | "The old Plates report is gone. Use Reports > Plates by day, which has the same columns." |

- **A wrong number that's fixed says which work it touched,** from when to when, and what to check.
  This is the entry people most need, and the one most often softened.
- **Three to seven entries.** Flathub asks for two or three sentences in a medium release (fact
  `rn-flathub-length`). The rest goes in the full list.
- **Date and version on every note,** so it can be matched with Help > About.
- **A picture for something that moved,** cut to that part of the screen, with alternative text.
- **No selling, and no jokes where something broke.**

### Where they see it

| Place | For | Watch for |
|---|---|---|
| A quiet line or badge in the program, opening the notes | Most releases | It shows once for each version, and goes when read |
| A line on the screen that changed | A thing that moved | Take it away after a few uses |
| A dialog that must be answered | Only what someone must do before going on | Used for news, it teaches people to close it unread |
| E-mail or chat | Warnings ahead, downtime, a wrong number | Send to those it touches |
| In person, or a printed sheet at the station | A shared shop-floor computer, where one person's "read" hides it from the next shift | Take the sheet down later |
| A page with every release | The record | Linked from Help |

- **Show it after the work, not at the start.** Someone opening a program came to do something. Wait
  for the first idle moment, or let them open it.
- **Remember "seen" by person, not by computer,** where people share one.
- **A new user sees no list of changes** to a program they've never used.
- **Must work offline** if the program does: ship the text with it.
- **Announced for screen readers** as a status message, without taking the focus.

A program can open its own notes from one file, kept with the code:

```python
"""Pick the notes a person hasn't seen yet."""

from __future__ import annotations


def parts(version: str) -> tuple[int, ...]:
    """Split "1.10.2" into numbers, so that 1.10 comes after 1.9. Raises on "1.10.0-rc1"."""
    return tuple(int(part) for part in version.split("."))


def unseen(notes: dict[str, str], seen: str | None, running: str) -> list[tuple[str, str]]:
    """Return the notes after `seen`, up to `running`, newest first. A new user gets none."""
    if seen is None:
        return []
    low, high = parts(seen), parts(running)
    return [
        (version, notes[version])
        for version in sorted(notes, key=parts, reverse=True)
        if low < parts(version) <= high
    ]
```

Someone who skipped three versions gets all three, with what they must do gathered at the top.

### Stores and software centers

| Where | The rule |
|---|---|
| Flathub and Linux software centers | Notes in the AppStream metadata, about what users can see (fact `rn-appstream`). Flathub needs a `releases` tag, and its quality rules refuse "bug fixes and performance improvements" (facts `rn-flathub-tag`, `rn-flathub-vague`) |
| Google Play | 500 characters a language, and no promotion or requests (facts `rn-play-limit`, `rn-play-promo`) |
| Apple's App Store | 4,000 characters, required after the first version (fact `rn-apple-limit`). New features must be described; small fixes may use a general line (fact `rn-apple-review`) |
| Microsoft Store | 1,500 characters; blank for a first release (fact `rn-ms-store`) |

- **GNOME keeps two texts:** short and general in the metadata, fuller in `NEWS`, for packagers
  (facts `rn-gnome-short`, `rn-gnome-news`). Do the same with `CHANGELOG.md` and your user notes.
- `appstreamcli news-to-metainfo` turns a `NEWS` file into the metadata, by guessing, and replaces
  entries already there (fact `rn-appstreamcli`). Read what it wrote. It wasn't run here.

### Downtime and unwelcome changes

- **Planned downtime:** when it starts and ends, with the time zone; what won't work; what still
  will; what to do meanwhile; who to call. GOV.UK asks teams to say when a service will be down and
  why (fact `rn-govuk-down`). Send it days ahead and again that morning, and say when it's over.
- **Unplanned:** say so within minutes, before the cause is known, and give the time of the next
  message. Keep that time even with nothing new to say.
- **A change they won't like:** say plainly what's lost, why, what replaces it, and until when the
  old way works. Give one person to talk to. "We're excited to announce" above a removed report
  costs trust.

### Telling the person who reported it

- **Write when it's in a version they can install,** not when the code merges: "You reported on
  January 5 that the export left out two orders. That's fixed in 1.8, which your computer gets
  tonight. Would you try it with that order?"
- **They decide whether it's fixed.** `feedback-loop` holds the check.
- **Say no as clearly as yes,** with the reason. Silence teaches people not to report.
- **Credit them in the notes only if they agree.** At work, a name beside a fault can read as blame.
- **Keep the reporter's name in the issue,** since a list of issue numbers can't thank anyone. A
  public tracker gets a private note instead.

## Mistakes

- **Pasting the commit list,** or an agent's summary of it. It tells what the code did.
- **"Various improvements" over a fixed wrong number.** Someone is still using the old export.
- **A "What's new" dialog at every start,** with a "Don't show again" box to find.
- **Notes for a feature that's still switched off** for the reader.
- **"Now you can" for something they always did another way,** with no word on the old way.
- **Announcing on the day.** The night shift finds out first.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A corrected number with no word to its users | Fixes to totals, exports or dates, against the notes | `BLOCKER` | Say which work, from when, and what to check |
| Users learn of a change by meeting it | Moved or removed controls with no note | `GAP` | A note and a line on the screen |
| Notes in the code's words | Class names, issue numbers, "refactor" | `DRIFT` | Rewrite from the user's side |
| Notes that say nothing | "Bug fixes and improvements" | `DRIFT` | Name them, or leave the note out |
| A dialog for news | A modal window at start | `DRIFT` | A badge or line |
| Reporters never told | Closed reports with no message to the person | `GAP` | Rule 6 |
| Notes unreachable later | Help menu | `GAP` | A page with every release |
| A marketing page for a tool of ten people | Time spent on it | `OVER` | Three lines in the program |

## Why

### In the user's words, where they work

- **The advice:** a short text of its own, apart from the changelog.
- **The reason:** its readers want to know what to do differently. The changelog's want to know what
  the code does.
- **What others do:** AppStream's authors say the description is for users, "who are typically not
  developers" (fact `rn-appstream`). GNOME writes both.
- **What the evidence says:** a study of 32,425 release notes from 1,000 GitHub projects, with a
  survey of 314 people, found that writers and readers disagree about them (fact `rn-study`). It
  covers developers' projects. No measurement of how many users of a desktop program read its notes
  was found, so plan on few, and don't rest anything important on them alone.
- **What it costs:** half an hour a release.
- **When to choose differently:** a tool whose users are its developers needs only the changelog.

### Telling the reporter

- **The reason:** a person who hears back reports again, and can say whether it's fixed. This is our
  own judgment; no study of it was opened.
- **What it costs:** a message for each fix.
- **When to choose differently:** hundreds of reports of one fault get one public answer.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rn-appstream` | Descriptions are for users, about what they see | [AppStream](https://www.freedesktop.org/software/appstream/docs/sect-Metadata-Releases.html) | "who are typically not developers" and "should mention only the user visible changes in the release" | 2026-12-26 | 2027-12-26 |
| `rn-appstreamcli` | Converts `NEWS`, by heuristics; replaces entries | [Releases quickstart](https://www.freedesktop.org/software/appstream/docs/sect-Quickstart-Releases.html) | "any release entries it already contains will be replaced" and "a lot of heuristics will be applied" | 2026-12-26 | 2027-12-26 |
| `rn-gnome-short` | Short, for a general user | [GNOME handbook](https://handbook.gnome.org/maintainers/making-a-release.html) | "short and snappy but also understandable for a general user" | 2026-12-26 | 2027-12-26 |
| `rn-gnome-news` | `NEWS` is fuller, for packagers | [GNOME handbook](https://handbook.gnome.org/maintainers/making-a-release.html) | "generally used by packagers and integrators" | 2026-12-26 | 2027-12-26 |
| `rn-flathub-tag` | A `releases` tag is required | [Flathub](https://docs.flathub.org/docs/for-app-authors/metainfo-guidelines) | "Applications must supply a releases tag" | 2026-12-26 | 2027-06-26 |
| `rn-flathub-length` | Two or three sentences | [Quality guidelines](https://docs.flathub.org/docs/for-app-authors/metainfo-guidelines/quality-guidelines) | "2-3 sentences for medium-sized releases is a good length" | 2026-12-26 | 2027-06-26 |
| `rn-flathub-vague` | Say what changed | [Quality guidelines](https://docs.flathub.org/docs/for-app-authors/metainfo-guidelines/quality-guidelines) | "Release notes should include some actual information about what changed" | 2026-12-26 | 2027-06-26 |
| `rn-play-limit` | Google Play's limit | [Play Console](https://support.google.com/googleplay/android-developer/answer/9859348?hl=en) | "up to 500 Unicode characters per language" | 2026-12-26 | 2027-06-26 |
| `rn-play-promo` | No promotion | [Play Console](https://support.google.com/googleplay/android-developer/answer/9859348?hl=en) | "Do not use release notes for promotional purposes or to solicit user actions." | 2026-12-26 | 2027-06-26 |
| `rn-apple-limit` | Apple's limit; required after the first | [App Store Connect](https://developer.apple.com/help/app-store-connect/reference/platform-version-information/) | "Limited to 4000 characters." and "required for all subsequent versions" | 2026-12-26 | 2027-06-26 |
| `rn-apple-review` | Guideline 2.3.12 | [App Review](https://developer.apple.com/app-store/review/guidelines/) | "Apps must clearly describe new features and product changes" and "may rely on a generic description" | 2026-12-26 | 2027-06-26 |
| `rn-ms-store` | Microsoft Store's limit | [Store listing](https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/msix/add-and-edit-store-listing-info) | "This field has a 1500 character limit." and "leave this field blank" | 2026-12-26 | 2027-06-26 |
| `rn-govuk-down` | Say when and why | [Service Manual](https://www.gov.uk/service-manual/technology/uptime-and-availability-keeping-your-service-online) | "be down and explain why" | 2026-12-26 | 2027-12-26 |
| `rn-study` | Writers and readers disagree (Bi et al., 2022) | [Abstract](https://doi.org/10.1109/TSE.2020.3038881) | Checked by hand, 2026-12-26: “significant discrepancies between release note producers and users” | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| AppStream; Flathub; GNOME handbook | Notes in metadata | Short quotes only; licenses not checked |
| Google Play, Apple and Microsoft store pages | Limits | Short quotes; Microsoft's CC BY 4.0 |
| GOV.UK Service Manual | Downtime | OGL v3.0: quoted with attribution |
| Bi et al., IEEE TSE, 2022 | The study | © IEEE: a short quote from its abstract |
