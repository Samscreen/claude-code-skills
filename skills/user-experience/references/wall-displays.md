# Wall displays

Read this for a screen read from across a room and never touched: a dashboard or status board
on a TV in a shop, office or control room, its text size, fit, status, data age, and running it
as a kiosk that comes back by itself.

Contrast maths and palettes are the `visual-design` skill's; which chart, its
`choosing-charts`; charts its `data-visualization`;
status wording `usability-review`'s; loading and failed states `interface-patterns`'.

## Rules

1. **Size everything that changes a decision by the farthest viewer's distance,** labels, units
   and status words as well as the headline. Cap height at least distance ÷ 170 (20 minutes of
   arc), never under distance ÷ 215 (16 minutes) (fact `wall-faa-legibility`); a sign read in
   passing takes about distance ÷ 96 (fact `wall-ada-signs`). Size in `vh`, so the size on the
   wall holds at any resolution and scaling.
2. **Let the distance set the content budget.** At 6 m, distance ÷ 170 is a 35 mm cap height,
   5% of a 55-inch screen's 685 mm: about ten lines at a line height of 1.3, with a cap height
   near 0.7 of the font size (our arithmetic; measure your font). What doesn't fit goes to a
   second screen, never smaller.
3. **Fit without scrolling at 1280x720 (1080p at 150%), 1366x768, 1536x864 (4K at 250%),
   1920x1080 and 3840x2160** (fact `wall-win-scale`). Turn the TV's overscan off; check the edges.
4. **No meaning behind hover, a click or a tooltip.** Units, full names and thresholds go on the
   screen.
5. **Key every color, symbol and abbreviation on the same screen, and never let color carry
   meaning alone:** a word or a shape first, and four colors at most (facts `wall-faa-color-key`,
   `vt-wcag-color`).
6. **Hold all text to 4.5:1** (fact `web-wcag-contrast`): WCAG's 3:1 for large text measures
   size at a desk, not across a room. Aim at 7:1 (fact `wall-wcag-enhanced`), as room light eats
   contrast. A matte screen away from windows (fact `wall-ada-signs`), within 30 degrees of every
   viewer's line of sight (fact `wall-faa-legibility`).
7. **Keep it calm.** Nothing anyone must read blinks. Blinking is for an alarm someone must act
   on: a small area, 2 or 3 flashes a second, within the FAA's two to five (fact `wall-faa-blink`)
   and WCAG's three (fact `wall-wcag-flashes`), stopping when the condition clears, as nobody at
   the wall can stop it. No seconds, countdowns or values changing more than once a second, and
   no page rotation for a figure someone waits to read.
8. **Show how old the data is, and say plainly when it's stale.** Each block says
   `Orders as of 14:05`. Past a threshold set by the source's cadence, words beside the numbers
   say `Stale: no update since 14:05`; past a second, the numbers go:
   `No current data since 14:05`. Never a number that looks fresh. Take age from the server's
   timestamps, not the kiosk's clock.
9. **Show the time,** hours and minutes, with its zone where readers or data span zones. A
   stopped clock shows a stopped page; an age shown by the same frozen script can't.
10. **Refresh in place:** fetch and update the values, keep the last good ones, marked, when a
    fetch fails. Reload the page, once the server answers, on a schedule and whenever its version
    changes: new values alone leave old styles and scripts after an upgrade.
11. **Come back after a reboot or power cut with nobody there:** firmware set to power on after
    power loss, the TV to wake on its input, a kiosk account signed in by the OS, the browser in
    kiosk mode (below), and a scheduled restart (fact `wall-chromeos-kiosk`). The board reads with
    a credential that reads only it, never a person's account or a login that expires overnight.
12. **Screen off out of hours, blanking off in hours.** A static board burns into OLED (fact
    `wall-oled-burn-in`): use LCD for an all-day board, or keep pixel shift on.
13. **Test it where it hangs:** from the farthest and most oblique seat, on the real screen, for
    a full shift and a night, pulling the power and the network and stopping the source.

### Kiosk mode per platform

| Platform | How | Watch for | Facts |
|---|---|---|---|
| Windows Pro, Enterprise, Education, IoT Enterprise | Assigned Access with Edge as a digital sign (`--kiosk <url> --edge-kiosk-type=fullscreen`); signs in by itself off a domain | Not on Home; InPrivate, so browser storage doesn't survive; registry autologon keeps the password in plain text | `wall-assigned-access`, `wall-autologon-risk` |
| ChromeOS | A web app kiosk set to launch automatically | Permissions granted unasked; Chrome apps in kiosk ended on stable | `wall-chromeos-kiosk` |
| Raspberry Pi OS | Chromium `--kiosk` from labwc's autostart; the desktop signs in by itself | Screen blanking, in raspi-config | `wall-rpi-autologin`, `wall-rpi-kiosk` |

## Mistakes

- **The headline sized for the room, its label and unit at desk size.**
- **Five of ten rows showing at 1366x768, the unit only in a tooltip, and a password typed after
  every reboot,** all on one audited board (lesson L58).
- **A meta refresh each minute,** which in an outage shows the browser's error page.
- **Age worked out in the browser:** the kiosk's clock drifts, and a dead script freezes "1 min
  ago".
- **Warnings flashing all day,** until nobody sees the real alarm.
- **Tabs rotating every ten seconds,** as a kiosk tutorial shows (fact `wall-rpi-kiosk`): fine in
  a showroom, not where a person waits for a figure.
- **An OLED TV for a board that never changes,** or Windows Home, which has no Assigned Access.
- **Checking it on a desk monitor at arm's length.**

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Text too small | Labels, units, status words against distance ÷ 215, then ÷ 170 | `BLOCKER` under ÷ 215; `GAP` under ÷ 170 | Size in `vh` from the farthest seat |
| Hidden rows | Rows shown against rows held, at each size in rule 3 | `BLOCKER` | Less content, or a second screen |
| Meaning on hover | `title`, tooltips, hover styles | `GAP` | On the screen |
| Unkeyed marks, color alone | Colors, icons, abbreviations; status by color only | `GAP` | A key; a word or shape |
| Low contrast | Any text under 4.5:1 | `GAP` | 4.5:1, aiming at 7:1 |
| Blinking | Blinking text; over three flashes a second | `BLOCKER` over three; else `GAP` | Alarms only, 2 or 3 a second |
| Restless periphery | Seconds, countdowns, values changing faster than once a second | `GAP` | Minutes; slower updates |
| No data age | A number with no "as of" | `BLOCKER` | Age per block, from the server |
| Stale looks fresh | Stop the source and watch | `BLOCKER` | Mark stale, then hide |
| Full-page reloads | Meta refresh or `location.reload()` on a timer | `GAP` | Update in place |
| No recovery | Pull the plug: does the board return unattended? | `BLOCKER` | Rule 11 |
| A person's sign-in | The board's credential, and its expiry | `BLOCKER` | A read-only credential for the board |
| Burn-in, blanking | OLED with static content; blanking in hours | `GAP` | LCD or pixel shift; a schedule |
| Not tried on the wall | Distance, glare, a full shift | `UNVERIFIABLE-HERE` | Rule 13 |

## Why

### Size by visual angle

- **The reason:** legibility follows the angle a character makes at the eye, so the FAA gives
  character height in minutes of arc (fact `wall-faa-legibility`). A label too small to read
  leaves the big number beside it ambiguous (lesson L58).
- **What others do:** ADA signs add 1/8 inch per foot of distance (fact `wall-ada-signs`), about
  36 minutes, for reading on the move. Windows assumes a TV at 84 inches (fact `wall-win-scale`),
  so its scaling alone doesn't fit a far wall.
- **What it costs:** fewer items a screen. **Choose differently** for detail people walk up to.

### Fit, and nothing hidden

- **The reason:** Windows scales by density, capped at 150% for 1080p and 250% for 4K, and
  almost nobody changes it (fact `wall-win-scale`), so one board meets several sizes. No pointer
  or scroll reaches a wall, and an occasional reader needs the key (fact `wall-faa-color-key`).
- **What it costs:** designing for the smallest size.

### Calm status

- **The reason:** blinking text can be read only while it shows, and overused blinking
  distracts and tires (fact `wall-faa-blink`); over three flashes a second can cause seizures
  (fact `wall-wcag-flashes`), and blinking past five seconds needs a way to stop it, which a wall
  lacks. Text changing faster than once a second can't be read reliably (fact `wall-faa-blink`).
- **What it costs:** an alarm noticed a moment later.

### Data age and outages

- **The reason:** a wall is read in a glance, with no one to ask how current it is. A number
  shown after its source stopped is a confident wrong answer, against this skill's rule that
  the screen says what's true now. The clock shows the page itself is alive.
- **What it costs:** a blank board in an outage, which is the truth. **Choose differently** for
  daily figures: a longer threshold, never none.

### Coming back by itself

- **The reason:** nobody is there when updates restart it or the power returns. Assigned Access
  restarts a closed app and signs in by itself (fact `wall-assigned-access`); Google advises
  restarting kiosks regularly (fact `wall-chromeos-kiosk`).
- **What it costs:** an unattended signed-in device. Registry autologon stores the password in
  plain text (fact `wall-autologon-risk`), and a ChromeOS kiosk grants web permissions unasked
  (fact `wall-chromeos-kiosk`). So the kiosk account holds only the board, and the device sits
  out of reach.

### Burn-in and power

- **The reason:** static images, such as score boxes, burn into OLED (fact `wall-oled-burn-in`),
  and a status board is one. A board read around the clock stays on, on LCD.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wall-faa-legibility` | FAA HF-STD-001B (2016-12-30): 20 to 22 minutes of arc preferred, 16 minimum; viewers within 30 degrees | [HF-STD-001B](https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf) | "should be 20 to 22 minutes of arc" and "shall be 16 minutes of arc" and "no more than 30 degrees off the centerline" | 2026-12-05 | 2027-12-05 |
| `wall-faa-blink` | Read text never blinks; blinking for urgency at 2 to 5 Hz; text updates at most once a second | [HF-STD-001B](https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf) | "Data or text that the user must read should never blink or flash" and "in the range of two to five Hertz" and "shall not be updated more often than once a second" | 2026-12-05 | 2027-12-05 |
| `wall-faa-color-key` | A color key; color redundant; four colors a screen | [HF-STD-001B](https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf) | "a color key or legend that explains the color/shade meanings" and "should not exceed four for a single alphanumeric screen" | 2026-12-05 | 2027-12-05 |
| `wall-ada-signs` | ADA 703.5: 1/8 inch more per foot of distance; non-glare | [ADA Standards](https://www.access-board.gov/ada/) | "plus 1/8 inch (3.2 mm) per foot (305 mm) of viewing distance" and "shall have a non-glare finish" | 2026-12-05 | 2027-12-05 |
| `wall-wcag-flashes` | WCAG 2.3.1: three flashes a second; 2.2.2: blinking over five seconds can be stopped | [2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html), [2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) | "flashes more than three times in any one second period" and "lasts more than five seconds" | 2026-12-05 | 2027-12-05 |
| `wall-wcag-enhanced` | WCAG 1.4.6: 7:1 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | "a contrast ratio of at least 7:1" | 2026-12-05 | 2027-12-05 |
| `wall-win-scale` | Windows' default scale: density and distance (a TV 84 in), capped 150% from 1080 rows, 250% from 1800 | [Rounded bezels](https://learn.microsoft.com/en-us/windows-hardware/design/component-guidelines/guidance-for-rounded-display-bezels) | "almost all users do not change the default scale factor" and "TV 84" and ">= 1080 and < 1440 150%" and ">= 1800 250%" | 2026-12-05 | 2027-06-05 |
| `wall-assigned-access` | Assigned Access: Pro to IoT Enterprise; restarts a closed app; signs in by itself off a domain; Edge signage, InPrivate | [Overview](https://learn.microsoft.com/en-us/windows/configuration/assigned-access/), [Kiosk](https://learn.microsoft.com/en-us/windows/configuration/assigned-access/configure-single-app-kiosk), [Edge](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-configure-kiosk-mode), [Kiosks](https://learn.microsoft.com/en-us/windows/configuration/kiosk/) | "If the kiosk app is closed, it automatically restarts." and "automatic sign-in of the kiosk account is configured automatically" and "--edge-kiosk-type=fullscreen" and "InPrivate session" | 2026-12-05 | 2027-06-05 |
| `wall-autologon-risk` | Registry autologon stores the password in plain text | [Automatic logon](https://learn.microsoft.com/en-us/troubleshoot/windows-server/user-profiles-and-logon/turn-on-automatic-logon) | "the password is stored in the registry in plain text" | 2026-12-05 | 2027-06-05 |
| `wall-chromeos-kiosk` | ChromeOS: web kiosks grant permissions unasked; reboot by uptime; Chrome apps in kiosk ended after 150, LTS until 2027-04 | [Web kiosks](https://support.google.com/chrome/a/answer/9781496?hl=en), [Devices](https://support.google.com/chrome/a/answer/1375678?hl=en), [Chrome apps](https://support.google.com/chrome/a/answer/15950395?hl=en) | "all web permissions are granted without requesting a user's consent" and "configure kiosk apps to shut down at regular intervals" and "until April 2027" | 2026-12-05 | 2027-03-05 |
| `wall-rpi-autologin` | Raspberry Pi OS signs in to the desktop by itself until Auto Login is turned off | [Raspberry Pi documentation, users](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/configuration/users.adoc) ([raw](https://raw.githubusercontent.com/raspberrypi/documentation/master/documentation/asciidoc/computers/configuration/users.adoc)) | "by turning off *Auto Login*" | 2026-12-05 | 2027-06-05 |
| `wall-rpi-kiosk` | Raspberry Pi's kiosk tutorial starts Chromium with the kiosk, no-error-dialog and no-infobar flags, and rotates tabs | [Tutorial](https://www.raspberrypi.com/tutorials/how-to-use-a-raspberry-pi-in-kiosk-mode/) | Checked by hand: the site refuses scripts. The tutorial's command line carries the kiosk, noerrdialogs, disable-infobars and no-first-run flags | 2026-12-05 | 2027-06-05 |
| `wall-oled-burn-in` | Samsung: static images burn into OLED; pixel shift advised | [Monitors](https://www.samsung.com/us/support/troubleshoot/TSG10003240/), [TVs](https://www.samsung.com/hk_en/support/tv-audio-video/how-to-troubleshoot-burn-in-or-image-retention-on-your-samsung-oled-tv/) | "sports box scores" and "it is recommended to turn on Pixel Shift" | 2026-12-05 | 2027-06-05 |

## Sources

| Source | Used for | License |
|---|---|---|
| [FAA HF-STD-001B](https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf), [ADA Standards](https://www.access-board.gov/ada/) | Sizes, angles, blinking, updates, keys, glare | US government works, public domain |
| WCAG 2.2 and its Understanding pages | Flashing, blinking, contrast | W3C Document License: quoted with attribution |
| Microsoft Learn | Scaling, Assigned Access, Edge kiosk, autologon | CC BY 4.0: quoted with attribution |
| Google's Chrome Enterprise help | ChromeOS kiosks | Google's terms: our own words, short quotes |
| Raspberry Pi documentation and tutorials | Sign-in, kiosk | CC BY-SA 4.0: brief quotes, our own words |
| Samsung support | Burn-in | All rights reserved: short quotes |
| One audited wall display, unnamed | Mistakes, sizes | Observed, in our own words |
