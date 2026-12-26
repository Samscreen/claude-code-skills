# Progress and notifications

Read this for work that takes time: whether to show nothing, a spinner or a bar; percent, counts
and time left; Cancel, Stop and pause; work in the background or outliving its window; how a
window opens while its data loads; and notifications, sounds, badges and taskbar progress.

A dialog's own rules, and whether one may appear, are `windows-and-dialogs`'. Loading states in a
page's layout are `interface-patterns`'; an always-on display's, `wall-displays`'; a terminal's
progress, `command-line-interfaces`'. How a screen reader hears a status is the `accessibility`
module's, in the `visual-design` skill. Whether a verdict is true is `usability-review`'s.

## Rules

1. **Show nothing for work that ends at once, and wait before showing an indicator.** Start one
   timer; if the work beats it, no indicator ever flashes.
2. **Count when you can count.** A determinate bar needs a total: files, bytes, steps. All four
   platforms prefer one (facts `uxn-kde-progress`, `uxn-gnome-bar`, `uxn-ms-bars`,
   `uxn-apple-progress`).
3. **Never invent progress.** The bar moves when work is done, never backward, and never on a
   timer. Weigh the steps by the time they take, so the last tenth isn't half the wait.
4. **Say what's happening and how much:** "13 of 19 images", with "about" before an estimated
   time. Give no time until there's enough work done to measure.
5. **Offer a way out of anything longer than a few seconds.** Call it Cancel only if everything
   goes back as it was; otherwise it's Stop (fact `uxn-ms-bars`), and say what was kept.
6. **Put progress in the window, not in a dialog,** and keep the rest of the program usable.
7. **Open the window at once, and never show a value it doesn't have yet.**
8. **Announce only what the person is waiting for and can't see.** The window says it first and
   keeps saying it; a notification is the copy for someone who has looked away.
9. **Decide what closing the window does to the work, and say so before it happens.**

### Nothing, a spinner or a bar

The platforms disagree on the threshold, so follow the host's:

| Platform | Show progress from | Bar rather than spinner |
|---|---|---|
| KDE | 1 second (fact `uxn-kde-progress`) | Whenever the count or time is known |
| Windows, current guidance | 1 to 3 seconds, a spinner (fact `uxn-ms-responsive`) | An estimate of completion from about 10 seconds |
| Windows, the Win32 guide of the Windows 7 era | 2 seconds (fact `uxn-ms-bars`) | Busy pointer first, a bar after 5 seconds |
| GNOME | About 3 seconds (fact `uxn-gnome-spinner`) | Over 30 seconds |
| macOS | No figure found | When possible; a spinner for background work or tight space |

With no host to follow, ours is: nothing for the first second, then a spinner, or a bar if there's
a count, and a way out from five. The button that started the work reacts at once, whatever the
threshold: it's disabled, or its label changes.

One indicator per piece of work: several subtasks share one bar. A slow disk turns a short job
into a long one, so decide by the clock, not by what you expect.

### Percent, time left and the end

- **Prefer a count to a percent** where the unit means something to the person.
- **Time left:** only if it's accurate enough; update it at least every five seconds (fact
  `uxn-ms-bars`); round it, as in "about 4 minutes".
- **At 100%:** GNOME lets the bar pause there when the estimate ran short; Microsoft forbids
  reaching it before the work is done (facts `uxn-gnome-bar`, `uxn-ms-bars`). Off GNOME, count the
  last step, such as "Checking the copy", as part of the total.
- **No total yet?** Show activity while you count, then switch to a bar. Don't stay on activity
  because the estimate is rough (fact `uxn-ms-bars`).
- **At the end,** replace the bar with the result in the same place: "412 files copied, 3 skipped",
  with a way to see the three. An error stops the bar and says what to do.

### Opening while the data loads

Apple says to show something as soon as possible (fact `uxn-apple-loading`), and Microsoft wants
loading UI within about 200 ms (fact `uxn-ms-responsive`). `windows-and-dialogs` says to show no
value before it's true. Both hold: **the window appears at once; the value appears when it's
true.** Until then its place holds a spinner, a gray shape or the word "Measuring", which nobody
could take for data. Never a zero, a last run's figure with no date, or a sample row. Actions
that need the data stay disabled, with the reason.

### Work in the background, and work that outlives the window

- Keep a place in the window that lists running work, each with its progress and its Stop.
- On closing with work running, choose one and say it: finish in the background, stop, or ask.
  Ask only when stopping loses something.
- KDE says not to stay in the system tray after closing (fact `uxn-kde-progress`). Work that must
  survive the window belongs in a service or a scheduled task.
- Write the result to disk before announcing it. After a restart, say what finished and what
  didn't, and offer to go on.
- Hold off sleep only while the work runs, by the platform's call (fact `uxn-ms-sleep`), and
  release it on every way out. The person can still close the lid.

### Notifications

Send one only if all three are true: the person is waiting for it or must act on it, they aren't
looking at the program, and it will still matter in a minute. In front, use the window or a
toast: KDE says not to notify while the main window is in the foreground (fact `uxn-kde-notify`),
and Apple doesn't show them then (fact `uxn-apple-notify`).

- **Wording:** the title alone says what happened, to what (fact `uxn-gnome-notify`): "Backup of
  Photos finished", not "Task complete". No private detail, as others see the screen.
- **Clicking it** opens the result itself, not the start page. Buttons do something else, such as
  Retry; an "Open" button repeats the click.
- **Urgency:** normal for an end the person waited for. Critical stays up until dismissed on KDE
  (fact `uxn-kde-notify`), so keep it for harm that's happening now.
- **One per event.** Replace the old one with the new, and withdraw it when it's no longer true.
- **Off switch:** let people turn each kind off. Never advertise in one.
- **It may never be seen,** as focus modes hide them. The window and the log carry the news too.

**Sound:** only for the end of long, rare, important work: Microsoft's line is two minutes (fact
`uxn-ms-bars`). Never the only signal. **Taskbar or dock:** progress on the program's button for
long work the person started, cleared at the end; never for endless work. Flashing is for "you must
act or this stops", not for "it's done" (fact `uxn-ms-taskbar`).

### An example

PySide6: the bar waits a second, the window always says the result, and the notification goes
out only when no window of the program is active. The job is a `QThread` with two signals,
`progressed(int)` and `ended(str)`; between files it checks `isInterruptionRequested()`.

```python
from collections.abc import Callable

from PySide6.QtCore import QThread, QTimer
from PySide6.QtWidgets import QApplication, QLabel, QProgressBar, QPushButton, QVBoxLayout, QWidget


class JobPanel(QWidget):
    def __init__(self, job: QThread, total: int, notify: Callable[[str], None]) -> None:
        super().__init__()
        self.job, self.total, self.notify = job, total, notify
        self.text, self.bar, self.stop = QLabel(), QProgressBar(), QPushButton("Stop")
        layout = QVBoxLayout(self)
        for widget in (self.text, self.bar, self.stop):
            layout.addWidget(widget)
        self.bar.setRange(0, total)
        self.bar.hide()
        self.delay = QTimer(self, singleShot=True, interval=1000)
        self.delay.timeout.connect(self.bar.show)
        self.stop.clicked.connect(self.request_stop)
        job.progressed.connect(self.on_progress)
        job.ended.connect(self.on_ended)
        self.on_progress(0)
        self.delay.start()
        job.start()

    def on_progress(self, done: int) -> None:
        self.bar.setValue(done)
        if self.stop.isEnabled():  # don't overwrite "Stopping"
            self.text.setText(f"{done} of {self.total} files copied")

    def request_stop(self) -> None:
        self.stop.setEnabled(False)
        self.text.setText("Stopping after this file")
        self.job.requestInterruption()

    def on_ended(self, message: str) -> None:
        self.delay.stop()
        self.bar.hide()
        self.stop.hide()
        self.text.setText(message)
        if QApplication.activeWindow() is None:  # the person is in another program
            self.notify(message)
```

Tested offscreen and under a virtual X server. Destroying a running `QThread` crashes the
program, so the window's close handler asks it to stop and waits.

## Mistakes

- **A spinner that flashes** for work that took 200 ms. Start the timer first.
- **A bar driven by a timer,** or one that sits at 99% for minutes.
- **Doing the work on the interface's own thread,** so neither the bar nor Stop can respond.
- **Zeros while loading.** A person reads "0 errors" as good news.
- **A notification for every file.**

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Long work with no progress or way out | Seconds of work with neither | `GAP` | A delayed indicator, and Stop |
| Work on the interface's thread | File, network or process calls in a click handler | `BLOCKER` where the window freezes | A worker |
| Invented progress | A bar moved by a timer; 100% before the end | `DRIFT` | Count work done, or show activity |
| Cancel that doesn't undo | What's left after pressing it halfway | `GAP` | Undo it, or say Stop and what was kept |
| Placeholder data on opening | A zero or old figure drawn before loading ends | `BLOCKER` where people act on it; `DRIFT` otherwise | A loading state |
| Closing loses work silently | Close the window halfway | `GAP` | Finish or resume it |
| Notifying the person who's looking | No check that the window is inactive | `OVER` | The window or a toast |
| Work ends silently, or the news is only in a notification | Dismiss it, then look for the result | `GAP` | Say it in the window and the log |

## Why

**Delay, then show.** An indicator says "wait", so it must not appear when there's no wait. The
platforms' thresholds differ, so follow the host's. Cost: a second's doubt, which the button's
own reaction covers.

**True progress.** People plan by the bar. Apple warns that 90% in five seconds and the rest in
five minutes can feel deceptive (fact `uxn-apple-progress`). Cost: weighing steps, and a count
before starting. Choose activity alone where nothing can be counted.

**In the window.** GNOME doesn't recommend progress windows, as it's unclear what closing one does
(fact `uxn-gnome-bar`). Microsoft's current guidance still suggests a progress dialog for work
over ten seconds, or a notification at the end (fact `uxn-ms-responsive`). Choose a dialog for
work the program can't go on without, such as a migration at start-up.

**Few notifications.** Each one interrupts, and people turn off a program that sends many, losing
the one that mattered. Cost: someone may find out later. Where a delay does harm, choose more,
and don't rely on a desktop notification alone.

## Facts

Each named elsewhere by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `uxn-kde-progress` | KDE: progress past one second, determinate where countable; not kept in the tray | [KDE: Simple by default](https://develop.kde.org/hig/simple_by_default/) | "Display a progress indicator for tasks that take longer than a second." and "Don't keep running in the background as a System Tray icon when closed." | 2026-12-26 | 2027-06-26 |
| `uxn-kde-notify` | KDE: none in the foreground; critical ones stay | [KDE: Status changes](https://develop.kde.org/hig/status_changes/) | "Avoid sending system notifications while your app's main window is in the foreground" and "Critical notifications always remain visible until dismissed." | 2026-12-26 | 2027-06-26 |
| `uxn-gnome-spinner` | GNOME: progress past about 3 seconds, a bar past 30 | [GNOME: Spinners](https://developer.gnome.org/hig/patterns/feedback/spinners.html) | "whenever an operation takes more than around three seconds." | 2026-12-26 | 2027-06-26 |
| `uxn-gnome-bar` | GNOME: may pause at 100%; avoid activity mode; no progress windows | [GNOME: Progress bars](https://developer.gnome.org/hig/patterns/feedback/progress-bars.html) | "overestimation can be handled by having progress pause at 100%" and "progress windows are not recommended" | 2026-12-26 | 2027-06-26 |
| `uxn-gnome-notify` | GNOME: the title alone tells it | [GNOME: Notifications](https://developer.gnome.org/hig/patterns/feedback/notifications.html) | "The notification should be understandable from the title alone." | 2026-12-26 | 2027-06-26 |
| `uxn-ms-bars` | Win32 guide, written for Windows 7: 2 seconds, 100%, Cancel or Stop, time left, sound | [Microsoft: Progress bars](https://learn.microsoft.com/en-us/windows/win32/uxguide/progress-bars) | "operations that take two seconds or longer to complete to be lengthy" and "Don't let a progress bar go to 100 percent unless the operation has completed." and "only if it is very lengthy (longer than two minutes), infrequent, and important." | 2026-12-26 | 2027-06-26 |
| `uxn-ms-responsive` | Windows apps, current: loading UI within 100 to 200 ms; a dialog or a toast past 10 seconds | [Microsoft: Responsive apps](https://learn.microsoft.com/en-us/windows/apps/develop/performance/responsive) | "The loading UI should appear within the Fast interaction class." and "A progress dialog should be displayed including an estimate of completion" | 2026-12-26 | 2027-06-26 |
| `uxn-ms-taskbar` | Win32 guide, for Windows 7: taskbar progress for long tasks; flash only for needed action | [Microsoft: Taskbar](https://learn.microsoft.com/en-us/windows/win32/uxguide/winenv-taskbar) | "If the task never completes, there's no need to show its progress." | 2026-12-26 | 2027-06-26 |
| `uxn-ms-sleep` | Windows' call to hold off sleep; it can't stop a person | [SetThreadExecutionState](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-setthreadexecutionstate) | "cannot be used to prevent the user from putting the computer to sleep" | 2026-12-26 | 2027-06-26 |
| `uxn-apple-progress` | Apple: determinate when possible; an even pace | [Apple: Progress indicators](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/progress-indicators.json) | "When possible, use a determinate progress indicator." and "can even feel deceptive." | 2026-12-26 | 2027-06-26 |
| `uxn-apple-loading` | Apple: show something at once | [Apple: Loading](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/loading.json) | "Show something as soon as possible." | 2026-12-26 | 2027-06-26 |
| `uxn-apple-notify` | Apple: none while the app is in front | [Apple: Notifications](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/notifications.json) | "notifications don't appear when your app is in the front" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [GNOME HIG](https://developer.gnome.org/hig/) | Spinners, bars, notifications | None stated: our own words, short quotes |
| [KDE HIG](https://develop.kde.org/hig/) | Thresholds, notifications, the tray | CC BY-SA 4.0: brief quotes, attributed |
| [Microsoft Learn](https://learn.microsoft.com/en-us/windows/) | Both Windows guides, sleep | None stated: our own words, short quotes |
| [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) | Progress, loading, notifications | All rights reserved: our own words, short quotes |
