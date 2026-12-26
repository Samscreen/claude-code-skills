# Screenshot tests

Read this for tests that compare a picture of a screen with a saved one: what they catch and what
they can't, making a page draw the same way every run, setting the tolerance, reviewing changed
pictures, where to keep them, tools and paid services, and doing it for Qt and Windows programs.

Driving a program through its controls is `gui-testing` in `user-experience`, and fixing a layout
fault someone reported is `feedback-loop` there. A saved result that isn't a picture is
`test-oracles`; a test that comes and goes for another reason is `flaky-tests`. Contrast and other
accessibility checks are `visual-design`'s `accessibility`.

"Tested here" means run on Linux on 2026-12-26: Playwright 1.63.0 with its Chromium at 1280 by 720,
and PySide6 6.12.1. Nothing here was run on Windows or macOS.

## Rules

1. **Use one where looks are the thing at risk:** a layout, a chart, a label sheet, a shared
   component. Behavior and wording get ordinary assertions, which say what broke.
2. **Make and compare the pictures in one environment,** the same container or runner image with the
   same fonts. No tolerance makes up for two machines (the table below).
3. **Fix the cause of a moving picture before raising a tolerance:** the clock, the data, the
   animation, the font.
4. **Leave the pixel allowance at zero, and lower the color threshold to 0.1 or less.** Allow pixels
   on one test, for a reason written beside it, never for the suite.
5. **A changed picture is a changed test.** A person looks at the old, the new and the difference
   before it's saved. Never update the pictures to get a build green.
6. **Keep few, and small:** a component or a region, then one full page per layout. A picture of
   everything fails for everything, and people stop looking.
7. **See it fail once** on the fault it's there for, as `test-gates` says of any check.

### What they catch, and what they don't

- **They catch** overlap, clipped text, a lost style sheet, a missing icon, a wrong color, a chart
  that draws nothing: faults where every element is present and each assertion passes.
- **They can't tell right from wrong.** The first picture is whatever the program drew that day,
  faults included. Look at it before saving it.
- **They don't see** a control that does nothing, focus order, or what a screen reader says.

### What makes a picture move

Tested here, as pixels changed out of 921,600:

| Cause | Pixels | What fixed it |
|---|---|---|
| Nothing changed | 0, even at threshold 0 | |
| CSS animation | None by default | Playwright stops it (fact `shot-animations`) |
| Canvas or `requestAnimationFrame` animation | 760, and "two consecutive stable screenshots" never came | `clock.install()`, then `clock.pauseAt()` |
| A clock on the page | 151 | `clock.setFixedTime()` (fact `shot-clock`), or a mask |
| Text caret, with `caret: "initial"` | 10, in 1 run of 12 | The default, `"hide"` (fact `shot-caret`) |
| Another font | 9,948 | The same fonts installed, or shipped with the page |
| The same font with other smoothing settings | 18,301 | The same machine image |

The last row is what a second computer does. **Changing one word in a table moved 199 pixels,** so
an allowance wide enough for two machines hides almost any real change. Browsers and platforms
differ too (fact `shot-platforms`), so Playwright names each picture for its own.

Also fix the data, the locale, the time zone, the window size, and any random or generated value.
Wait for fonts and images; Playwright waits only until two pictures in a row match (fact
`shot-stable`).

### Tolerance

Playwright has two settings, and they fail differently:

- **`threshold`, 0.2 by default** (fact `shot-threshold`), is how far one pixel's color may move
  before it counts at all.
- **`maxDiffPixels` and `maxDiffPixelRatio`, unset by default,** are how many counted pixels pass.

Real changes, tested here:

| Change | Pixels | Defaults | `maxDiffPixels: 100` | Ratio 0.01 |
|---|---|---|---|---|
| "Shipped" became "Stopped" | 199 | Caught | Caught | **Missed** |
| 12 became 72 | 20 | Caught | **Missed** | **Missed** |
| 12 became -12 | 76 | Caught | **Missed** | **Missed** |
| A "Cancel" link gone | 158 | Caught | Caught | **Missed** |
| A table moved down one pixel | 2,075 | Caught | Caught | **Missed** |
| A button from `#0b5cad` to `#3d7fc4` | 4,312 at 0.1 | **Missed** | **Missed** | **Missed** |
| Gray text from `#6b6b6b` to `#949494` | 163 at 0.1 | **Missed** | **Missed** | **Missed** |

- **A ratio of 0.01 sounds strict and isn't:** on this page it allows 9,216 pixels.
- **The default threshold misses color changes a person sees.** The gray in the last row went from
  readable to too faint for WCAG. Both were caught at 0.1; a pale focus ring needed 0.
- **Numbers from another tool don't carry over.** Playwright uses pixelmatch (fact
  `shot-pixelmatch`), whose own current version measures color another way, with 0.1 as its default
  (fact `shot-pixelmatch-new`).

### Playwright

```typescript
// playwright.config.ts
import { defineConfig } from "@playwright/test";

export default defineConfig({
  expect: { toHaveScreenshot: { threshold: 0.1 } },
  use: { locale: "en-US", timezoneId: "America/New_York", viewport: { width: 1280, height: 720 } },
});
```

```typescript
// orders.spec.ts
import { expect, test } from "@playwright/test";

test("the order list keeps its layout", async ({ page }) => {
  await page.clock.setFixedTime(new Date("2027-01-15T14:00:00Z"));
  await page.goto("http://localhost:8000/orders?data=sample");
  await page.evaluate(() => document.fonts.ready);
  await expect(page.getByRole("table")).toHaveScreenshot("orders.png", {
    mask: [page.getByTestId("build-number")],
  });
});
```

- **The container is Playwright's own image,** at the version of your package:
  `mcr.microsoft.com/playwright:v1.66.0-noble` is current (fact `shot-docker`). Run it on your
  machine too when making a picture. The image wasn't run here.
- **Mask what must vary,** such as a map or an advertisement. A mask hides faults under it, so
  prefer a fixed value to a mask.
- **Update by name:** `npx playwright test orders.spec.ts --update-snapshots`. Bare, the option
  rewrites every changed picture in the suite.

### Reviewing changed pictures

- **Pictures go in the repository** beside their tests, changed in the pull request that changes the
  screen (fact `shot-commit`). GitHub shows old and new side by side.
- **On a failure, keep the three pictures** (expected, actual, difference) as an artifact of the CI
  run, or nobody can judge it without running it again.
- **One question per picture:** did this pull request mean to change this? A change nobody can
  explain is a finding, on a page the author never touched above all.
- **An agent may make the new pictures and say what changed.** It doesn't approve its own.
- **Many changed at once** usually means the environment moved: a browser, font or image update. Do
  that in its own pull request, with nothing else in it.

### Qt and Windows programs

**Qt:** `QWidget.grab()` draws a widget into a picture (fact `shot-qt-grab`), with no window or
screen needed under `QT_QPA_PLATFORM=offscreen`.

```python
"""Compare a widget with its saved picture, pixel by pixel."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtGui import QImage
from PySide6.QtWidgets import QWidget


def changed(old: QImage, new: QImage) -> int:
    """Count the pixels that differ at all. A different size counts as every pixel."""
    if old.size() != new.size():
        return new.width() * new.height()
    old, new = (i.convertToFormat(QImage.Format.Format_RGB32) for i in (old, new))
    return sum(
        old.pixel(x, y) != new.pixel(x, y) for y in range(new.height()) for x in range(new.width())
    )


def check_picture(widget: QWidget, saved: Path) -> None:
    """Fail when the widget no longer looks as it did. Never writes the saved picture."""
    new = widget.grab().toImage()
    old = QImage(str(saved))
    count = -1 if old.isNull() else changed(old, new)
    if count:
        actual = saved.with_suffix(".actual.png")
        new.save(str(actual))
        why = "no saved picture" if count < 0 else f"{count} pixels changed"
        raise AssertionError(f"{saved.name}: {why}; look at {actual}")
```

Tested here on a form of 400 by 200: the same form gave 0 between runs, one changed word 299, one
digit 98. What moved it: a window that lost the focus 1,435, another font 1,840, other smoothing
13,837, another style 11,864, a blinking caret 15, a display scale of 125% every pixel. So, before
each picture:

- `app.setStyle("Fusion")`, since the platform's own style changes with the platform;
- a font file you ship, loaded with `QFontDatabase.addApplicationFont`, and set on the application;
- `app.setCursorFlashTime(0)`, and `QT_SCALE_FACTOR=1`;
- a fixed size, then `show()` and `app.processEvents()`, with one window at a time.

**Other Windows programs:** a picture of the real screen carries the theme, the accent color, the
display scale and the font smoothing of that machine. Have the program draw its own window to a
file if its toolkit can, and compare only on one kept machine. Otherwise test through its controls,
as `gui-testing` says, and look at the pictures by hand at each release.

## Mistakes

- **Raising the tolerance until CI passes.** It passes real changes too. Find what moved.
- **Pictures made on a laptop, compared in CI.** They never match; make them where they're compared.
- **`--update-snapshots` in the CI job,** which turns every failure into a new right answer.
- **A picture as the only test of a number.** One digit was 20 pixels here. Assert the text.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| CI updates pictures by itself | `--update-snapshots` or `approve` in a workflow | `BLOCKER` | Remove it; a person updates |
| Pictures from more than one environment | Where they're made; CI's image | `DRIFT` | One pinned image (rule 2) |
| A wide allowance for the suite | `maxDiffPixelRatio`, or a large `maxDiffPixels`, in the configuration | `DRIFT` | Zero, and per test (rule 4) |
| The default color threshold | No `threshold` set | `GAP` | 0.1 or less |
| Pictures updated with no word why | The pull request's description | `GAP` | Say what changed and why |
| A page with a live clock or live data | A fixed clock, sample data | `GAP` | Rule 3 |
| No pictures kept from a failure | The CI job's artifacts | `GAP` | Upload the three |
| Hundreds of full pages for a small program | The number of pictures | `OVER` | Components, and one per layout |

## Why

### One environment, no allowance

- **The advice:** pin the image and accept no changed pixels.
- **The reason:** other smoothing alone moved 18,301 pixels, and a changed word 199. No number
  separates the first from the second.
- **What others do:** Playwright leaves the allowance unset (fact `shot-threshold`).
- **What it costs:** a container to run locally, and new pictures when it's updated.
- **When to choose differently:** a graphics card's output that varies by driver needs an allowance.
  Measure it over 20 runs, and set it a little above the worst.

### In the repository, not a service

- **The advice:** begin with files in the repository.
- **The reason:** a few dozen pictures need no account, and a pull request shows them.
- **What others do:** services add a review page, many browsers and history. Chromatic, Percy and
  Argos each have a free plan of 5,000 screenshots a month (facts `shot-chromatic`, `shot-percy`,
  `shot-argos`). Chromatic counts tests times builds times browsers times modes, and stops at the
  limit.
- **What it costs:** pictures grow the repository for good.
- **When to choose differently:** hundreds of components, designers who review, or several browsers.
  Check first that the tool has a future: Lost Pixel is closing (fact `shot-lostpixel`), and
  BackstopJS is looking for a maintainer (fact `shot-backstop`).

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `shot-platforms` | Pictures differ by browser and platform | [Playwright](https://playwright.dev/docs/test-snapshots) | "Screenshots differ between browsers and platforms due to different rendering, fonts and more" | 2026-12-26 | 2027-12-26 |
| `shot-commit` | Commit the pictures, and review changes | [Playwright](https://playwright.dev/docs/test-snapshots) | "and review any changes to it" | 2026-12-26 | 2027-12-26 |
| `shot-pixelmatch` | Playwright compares with pixelmatch | [Playwright](https://playwright.dev/docs/test-snapshots) | "Playwright Test uses the pixelmatch library." | 2026-12-26 | 2027-06-26 |
| `shot-threshold` | Color threshold 0.2; no pixel allowance | [Playwright](https://playwright.dev/docs/test-snapshots) | "between 0 (strict) and 1 (lax). Defaults to 0.2." and "Unset by default." | 2026-12-26 | 2027-06-26 |
| `shot-stable` | It waits for two matching pictures | [PageAssertions](https://playwright.dev/docs/api/class-pageassertions) | "will wait until two consecutive page screenshots yield the same result" | 2026-12-26 | 2027-12-26 |
| `shot-animations` | CSS animations are stopped by default | [PageAssertions](https://playwright.dev/docs/api/class-pageassertions) | "infinite animations are canceled to initial state" | 2026-12-26 | 2027-12-26 |
| `shot-caret` | The caret is hidden by default | [PageAssertions](https://playwright.dev/docs/api/class-pageassertions) | "When set to \"hide\", screenshot will hide text caret." | 2026-12-26 | 2027-12-26 |
| `shot-clock` | A fixed time for the page | [Clock](https://playwright.dev/docs/clock) | "Sets the fixed time for Date.now() and new Date()." | 2026-12-26 | 2027-12-26 |
| `shot-docker` | The image, at 1.66.0 on Ubuntu 24.04 | [Docker](https://playwright.dev/docs/docker) | "docker pull mcr.microsoft.com/playwright:v1.66.0-noble" | 2026-12-26 | 2027-03-26 |
| `shot-pixelmatch-new` | pixelmatch 8.0.0's own default is 0.1 | [README](https://raw.githubusercontent.com/mapbox/pixelmatch/main/README.md) | "OKLab color space" and "per-pixel perceptual color difference" | 2026-12-26 | 2027-06-26 |
| `shot-qt-grab` | A widget drawn into a picture | [QWidget](https://doc.qt.io/qt-6/qwidget.html) | "Renders the widget into a pixmap restricted by the given rectangle." | 2026-12-26 | 2027-12-26 |
| `shot-chromatic` | Free: 5,000 a month, then it stops | [Billing](https://www.chromatic.com/docs/billing/) | "Tests x Builds x Browsers x Modes" and "Review and testing will be paused once you use all 5,000 included billed snapshots per month." | 2026-12-26 | 2027-03-26 |
| `shot-percy` | Free: 5,000 a month | [Plans](https://www.browserstack.com/docs/percy/overview/plans-and-billing) | "The free plan includes 5,000 free monthly screenshots" | 2026-12-26 | 2027-03-26 |
| `shot-argos` | Free: 5,000, for one person | [Pricing](https://argos-ci.com/pricing) | "Up to 5,000 screenshots" | 2026-12-26 | 2027-03-26 |
| `shot-lostpixel` | Lost Pixel is closing | [README](https://raw.githubusercontent.com/lost-pixel/lost-pixel/main/README.md) | "We are sunsetting the product" | 2026-12-26 | 2027-12-26 |
| `shot-backstop` | BackstopJS wants a maintainer | [README](https://raw.githubusercontent.com/garris/BackstopJS/master/README.md) | "BackstopJS needs a new maintainer/owner." | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Playwright docs | Defaults, waiting, clock, image | Apache-2.0: quoted with attribution |
| Qt docs | `grab` | GFDL 1.3: a short quote |
| pixelmatch, Lost Pixel and BackstopJS READMEs | Thresholds; their status | ISC; MIT; MIT: short quotes |
| Chromatic, Percy and Argos pages | Free plans | Not stated: short quotes only |
| Tests run for this module | Every pixel count | Our own |
