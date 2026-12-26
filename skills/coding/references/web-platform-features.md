# Web platform features

Read this for a browser feature that replaces a library or script: popovers, `<dialog>`, invoker
commands, anchor positioning, view transitions, customizable selects, container queries, `:has()`,
`field-sizing`, scroll-driven animation, Temporal and `using` in browsers, import maps and `Intl`,
with each one's Baseline state and what to do where it's missing.

Semantic HTML, forms, focus and everyday CSS are the html-coding module's. Node.js, TypeScript and
modules on the server are the javascript-coding module's. Time zones and formats by language are
the internationalization module's, and how a component should look the visual-design skill's.

## Rules

1. **Look for a browser feature before adding a package** for a dialog, menu, tooltip, growing
   text box or date sum.
2. **Read its Baseline state today, not from memory.**
3. **Use what's widely available as it is.** For the newly available, decide what an older
   browser shows. For limited, only where its absence costs nothing.
4. **Write the plain version first, then add the feature behind a check.**
5. **Test the keyboard, a screen reader and reduced motion.** The browser does part of each.

### Checking a feature

Newly available means every core browser has it. Widely available means 30 months on (fact
`web-baseline`). The state is on each feature's MDN page, and in the `web-features` package,
which MDN and the table below draw on:

```sh
curl -s https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/popover.yml.dist
```

Baseline counts Chrome, Edge, Firefox and Safari. It says nothing of a phone nobody updates, a
wall display or an embedded view, so check your own visitors' versions too.

### What replaces what

States on 2026-12-26. "New" and "wide" are Baseline's newly and widely available.

| Instead of | Use | State | Where it's missing |
|---|---|---|---|
| A modal library, focus-trap script | `<dialog>` with `showModal()` | Wide (fact `wpf-dialog`) | Nothing to do |
| A dropdown or menu script | `popover` | New, 2025 (fact `wpf-popover`) | The content shows in place, so hide it until script opens it |
| `onclick` handlers that open things | `commandfor` and `command` | New, 2025 (fact `wpf-commands`) | The script below |
| Floating UI, Popper | Anchor positioning | New, December 2026 (fact `wpf-anchor`) | A fixed place, in `@supports` |
| A select library | `appearance: base-select` | Limited, no Firefox (fact `wpf-select`) | The ordinary select |
| `ResizeObserver` for layout | `@container` | Wide (fact `wpf-container`) | Nothing to do |
| A class added to a parent by script | `:has()` | Wide (fact `wpf-has`) | Nothing to do |
| An auto-growing text box script | `field-sizing: content` | New, June 2026 (fact `wpf-field`) | A fixed box that scrolls |
| A page transition library | View transitions | New: in a page 2025, between pages December 2026 (fact `wpf-view`) | The change happens at once |
| A scroll-effects library | `animation-timeline` | New, October 2026 (fact `wpf-scroll`) | No animation |
| An accordion script | `<details name="…">` | New, 2024 (fact `wpf-details`) | Several stay open |
| Moment, Luxon, date-fns | `Temporal` | New, December 2026 (fact `wpf-js`) | A polyfill |
| `try` and `finally` to clean up | `using` | New, December 2026 (fact `wpf-js`) | Compile it down |
| A bundler, for bare imports only | Import maps | Wide (fact `wpf-importmap`) | Nothing to do |
| Grapheme and duration packages | `Intl.Segmenter`, `Intl.DurationFormat` | Wide; new, 2025 (fact `wpf-intl`) | A plain format |

Not ready for anything a page depends on: `hidden="until-found"` and `interestfor` hover cards
(fact `wpf-limited`).

### Dialogs, popovers and commands

- **A dialog for what must be answered, a popover for what can be ignored.** `showModal()` makes
  the page behind inert, closes on Esc and returns focus to the button. A popover leaves the page
  in use, and closes on Esc or a click outside.
- **`popover` gives no role** (fact `wpf-popover-role`) and no arrow keys: use a `<dialog>`, a
  list or a role that fits, and name a dialog.
- **`commandfor` works on a `<button>` alone,** so keyboard use comes with it.
- **In your own script, listen for `click`, never for the Enter key.** Enter in NVDA reached one
  app's button as a click with no `keydown` (fact `wpf-click`).

```html
<button type="button" commandfor="confirm" command="show-modal">Delete order</button>
<dialog id="confirm" aria-labelledby="confirm-title">
  <h2 id="confirm-title">Delete this order?</h2>
  <button type="button" commandfor="confirm" command="close" autofocus>Keep it</button>
</dialog>

<button type="button" popovertarget="actions">Actions</button>
<div id="actions" class="menu" popover>
  <a href="/orders/export">Export</a>
</div>
```

For a browser with no commands:

```javascript
if (!("commandForElement" in HTMLButtonElement.prototype)) {
  document.addEventListener("click", (event) => {
    const button = event.target.closest("button[commandfor]");
    const method = { "show-modal": "showModal", close: "close" }[button?.getAttribute("command")];
    if (method) document.getElementById(button.getAttribute("commandfor"))[method]();
  });
}
```

### Styles that need no fallback script

A browser drops a declaration it doesn't know, so the check matters where rules depend on each
other:

```css
.menu { margin: 1rem; }

@supports (position-area: bottom) {
  .menu { margin: 0; position-area: bottom span-right; position-try-fallbacks: flip-block; }
}

@supports (appearance: base-select) {
  select, ::picker(select) { appearance: base-select; }
}

textarea { field-sizing: content; min-block-size: 4lh; max-block-size: 12lh; inline-size: 100%; }

.panel { container-type: inline-size; }
@container (width > 30rem) { .row { display: flex; gap: 1rem; } }

.field:has(:user-invalid) { border-inline-start: 4px solid; }

@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) {
    animation: none !important;
  }
}
```

A popover is anchored to its button without an `anchor-name`. Give a growing box a width and a
limit, or it shrinks to its text and then pushes the page down.

### Script features

- **A view transition wraps the change,** which must still happen without it. Between pages,
  `@view-transition { navigation: auto; }` on both is enough.

```javascript
function update(change) {
  if (document.startViewTransition) document.startViewTransition(change);
  else change();
}
```

- **Load Temporal's polyfill only where it's missing,** with
  `if (!("Temporal" in globalThis)) await import("temporal-polyfill/global");`.
- **`using` can't be checked for.** It's new syntax, so an older browser refuses the whole file.
  Compile it, with `"target": "es2022"`, and supply `Symbol.dispose` where that's missing.
- **An import map is inline** (fact `wpf-importmap-inline`), comes before the modules that need
  it, and needs the page's nonce under a strict policy. Its `integrity` entries hold each file to
  a hash.
- **Tailwind CSS 4** relies on newer CSS itself, and needs Safari 16.4, Chrome 111 and Firefox 128
  (fact `wpf-tailwind`).

## Mistakes

- **Trusting what a customized select says when closed.** Chromium gives the text shown, WebKit
  the option's whole text (fact `wpf-select`). Try it with a screen reader.
- **`display: grid` on `[popover]`,** which shows it while closed. Style `:popover-open`.
- **`<dialog open>` for a modal.** It isn't one (fact `wpf-dialog-open`): the page behind stays
  in use. Call `showModal()`, or use the command.
- **`body:has(…)` or `*:has(…)`,** which can slow every change to the page (fact
  `wpf-has-cost`). Anchor it to the smallest element.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Replaced packages | A modal, tooltip, autosize or date package used for what the table covers | `OVER` | The feature, when that code next changes |
| New features unguarded | A newly available or limited feature a task depends on, with no check | `GAP` | Rule 4 |
| Modals | `<dialog open>`, or a `<div>` with `role="dialog"` | `GAP` | `showModal()` |
| Motion | View or scroll animation outside a reduced-motion query | `GAP` | The query above |
| Import map | Third-party files with no `integrity` | `GAP` | Hashes, or self-host |
| Stale fallbacks | A polyfill for a widely available feature | `OVER` | Remove it |

## Why

- **The browser's feature first.** It handles focus, Esc and stacking the way people expect, and
  needs no updates. The cost is a second path to test for a year or two. Choose a library for a
  grid or combo box the browser lacks, or where old browsers are most of your visitors.
- **Baseline rather than memory.** Six rows of the table changed in the last three months of
  2026. The cost is a look-up. Choose differently for an app that ships its own browser.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wpf-popover` | Popovers newly available since 2025-01-27; `hint` since 2026-12-14 | [popover](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/popover.yml.dist), [popover-hint](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/popover-hint.yml.dist) | "baseline_low_date: 2025-01-27" and "baseline_low_date: 2026-12-14" | 2026-12-26 | 2027-06-26 |
| `wpf-popover-role` | `popover` gives no role | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover) | "does not give an element a specific widget role" | 2026-12-26 | 2027-12-26 |
| `wpf-dialog` | `<dialog>` widely available since 2024-09-14; `closedby` new on 2026-12-14 | [dialog](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/dialog.yml.dist), [dialog-closedby](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/dialog-closedby.yml.dist) | "baseline_high_date: 2024-09-14" and "baseline_low_date: 2026-12-14" | 2026-12-26 | 2027-06-26 |
| `wpf-dialog-open` | The `open` attribute isn't modal | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog) | "opened using the open attribute, it is non-modal" | 2026-12-26 | 2027-12-26 |
| `wpf-commands` | Newly available since 2025-12-12 | [invoker-commands](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/invoker-commands.yml.dist) | "baseline_low_date: 2025-12-12" | 2026-12-26 | 2027-06-26 |
| `wpf-anchor` | Whole feature since 2026-12-08 (Firefox 162) | [anchor-positioning](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/anchor-positioning.yml.dist) | "baseline_low_date: 2026-12-08" and "firefox: \"162\"" | 2026-12-26 | 2027-06-26 |
| `wpf-view` | Within a page since 2025-10-14; between pages since 2026-12-08 | [view-transitions](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/view-transitions.yml.dist), [cross-document-view-transitions](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/cross-document-view-transitions.yml.dist) | "baseline_low_date: 2025-10-14" and "baseline_low_date: 2026-12-08" | 2026-12-26 | 2027-06-26 |
| `wpf-click` | One bug report: NVDA 2026.3.3's Enter sends pointer and click events only | [t3code 64269](https://github.com/pingdotgg/t3code/pull/64269) | Checked by hand, 2026-12-26: “with no keydown” | 2026-12-26 | 2027-06-26 |
| `wpf-select` | Limited: not in Firefox; the closed value differs by browser | [customizable-select](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/customizable-select.yml.dist), [HTMHell](https://www.htmhell.dev/adventcalendar/2026/9/) | "baseline: false" and "browser vendors currently disagree on the closed select's value" | 2026-12-26 | 2027-03-26 |
| `wpf-container` | Size queries widely available since 2025-08-14; style queries new on 2026-05-19 | [container-queries](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/container-queries.yml.dist), [container-style-queries](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/container-style-queries.yml.dist) | "baseline_high_date: 2025-08-14" and "baseline_low_date: 2026-05-19" | 2026-12-26 | 2027-06-26 |
| `wpf-has` | `:has()` widely available since 2026-06-19, nesting since 2026-06-11 | [has](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/has.yml.dist), [nesting](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/nesting.yml.dist) | "baseline_high_date: 2026-06-19" and "baseline_high_date: 2026-06-11" | 2026-12-26 | 2027-12-26 |
| `wpf-has-cost` | A broad anchor for `:has()` is slow | [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:has) | "can significantly impact page performance" | 2026-12-26 | 2027-12-26 |
| `wpf-field` | Newly available since 2026-06-16 | [field-sizing](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/field-sizing.yml.dist) | "baseline_low_date: 2026-06-16" | 2026-12-26 | 2027-06-26 |
| `wpf-scroll` | Newly available since 2026-10-27 | [scroll-driven-animations](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/scroll-driven-animations.yml.dist) | "baseline_low_date: 2026-10-27" | 2026-12-26 | 2027-06-26 |
| `wpf-js` | Temporal and `using` since 2026-12-14 (Safari 27.3) | [temporal](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/temporal.yml.dist), [explicit-resource-management](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/explicit-resource-management.yml.dist) | "baseline_low_date: 2026-12-14" and "safari: \"27.3\"" | 2026-12-26 | 2027-06-26 |
| `wpf-importmap` | Widely available since 2025-09-27 | [import-maps](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/import-maps.yml.dist) | "baseline_high_date: 2025-09-27" | 2026-12-26 | 2027-12-26 |
| `wpf-importmap-inline` | No `src` on an import map | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type/importmap) | "attributes must not be specified" | 2026-12-26 | 2027-12-26 |
| `wpf-intl` | `Segmenter` widely available since 2026-10-16; `DurationFormat` new on 2025-03-04 | [intl-segmenter](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/intl-segmenter.yml.dist), [intl-duration-format](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/intl-duration-format.yml.dist) | "baseline_high_date: 2026-10-16" and "baseline_low_date: 2025-03-04" | 2026-12-26 | 2027-06-26 |
| `wpf-details` | Newly available since 2024-09-03 | [details-name](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/details-name.yml.dist) | "baseline_low_date: 2024-09-03" | 2026-12-26 | 2027-06-26 |
| `wpf-limited` | Limited: find-in-page hiding, hover invokers | [hidden-until-found](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/hidden-until-found.yml.dist), [interest-invokers](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/interest-invokers.yml.dist) | "baseline: false" | 2026-12-26 | 2027-06-26 |
| `wpf-tailwind` | Tailwind 4 needs these browsers; 3.4 for older | [Tailwind](https://tailwindcss.com/docs/upgrade-guide) | "Safari 16.4+, Chrome 111+, and Firefox 128+" and "stick with v3.4" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [web-features](https://github.com/web-platform-dx/web-features) | Baseline dates | Apache-2.0 |
| [MDN](https://developer.mozilla.org/) by Mozilla Contributors, and its compatibility data | Behavior | CC BY-SA 2.5+; data CC0 |
| Tailwind CSS docs; HTMHell; t3code | Support; selects; one bug report | Not checked: short quotes |
