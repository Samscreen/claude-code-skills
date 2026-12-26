# Forms

Read this for a form people fill in: one column or two, labels, marking required and optional
fields, when to check an answer and when to show the error, where errors go, keeping what was
typed, a value the program corrects, dates and numbers, and long forms.

Error wording and what a server answers are `coding`'s `error-responses`; field markup and bounds
its `html-coding`. Labels and capitals are `interface-text`'s; rows edited in a table
`tables-and-grids`'; forms kept alike across many screens `design-systems`'; choosing a component
`interface-patterns`'. Checking input for attacks is the `security` skill's.

## Rules

1. **Use one column.** Put two fields side by side only where they read as one answer, such as a
   city and its postal code. One column was 13% faster in the one test with numbers (fact
   `frm-speero`).
2. **Put the label above its field, always visible.** A placeholder isn't a label: it goes when
   someone types. Give a field the width of its answer (fact `frm-gov-width`).
3. **Mark required and optional both, in words or with a star explained at the top.** Never leave
   people to work it out from the optional ones (facts `frm-nng-required`, `frm-vispero`). Better
   still, drop the optional fields nobody uses.
4. **Don't show an error while someone is still typing an answer for the first time.** Then pick by
   form:
   - **Short, or filled in once:** check on submit.
   - **Long, or filled in all day:** check each field as it's left, too, and clear the message on
     the keystroke that fixes it (fact `frm-baymard`).
5. **Always check again on the server, on submit** (fact `web-owasp-validation`), and report every
   error in one pass: range checks run with parsing.
6. **Show each error in two places:** a summary at the top that takes the focus and links to each
   field, and a message beside the field that says how to fix it (facts `ip-govuk-errors`,
   `eh-govuk`).
7. **Keep everything they typed when a save is refused,** wrong values included. Never empty the
   form, and never make them go back.
8. **Never change a value unseen.** One the program corrects, such as 500 held to a limit of 100,
   goes back into the field with a message saying what changed.
9. **Leave the submit button on.** A disabled one can't be reached with Tab and doesn't say why
   (fact `frm-gov-disabled`). Switch it off only while a save is running.
10. **Don't ask twice for what they've already told you** in the same task: fill it in, or offer it
    (fact `frm-wcag-redundant`).

### Fields that go wrong

| Field | Do this | Why |
|---|---|---|
| A date they know, such as a birthday | Typed, with the format shown | No calendar needed (fact `frm-gov-date`) |
| A date near today, such as a due date | A picker that also takes typing | The weekday matters |
| A quantity | `inputmode="numeric"` with a pattern that holds its limits | The wheel changes `type="number"`: 5 became 4 in our test |
| A scanned code | Its own field, and Enter handled | A scanner that sends Enter submits the form |
| A choice of two to five | Radio buttons | Every choice shows |

### Timing without a script

CSS's `:user-invalid` matches only after someone has changed a field and left it, or tried to
submit. It stops matching on the keystroke that fixes the value. That's rule 4's second case, in
every current browser since 2023 (fact `frm-user-invalid`):

```html
<form method="post" novalidate>
  <label for="quantity">Quantity, 1 to 500 (required)</label>
  <input id="quantity" name="quantity" required inputmode="numeric"
         pattern="[1-9][0-9]?|[1-4][0-9][0-9]|500">
  <p class="hint">Enter a whole number from 1 to 500.</p>
  <button>Save line</button>
</form>
```

```css
.hint { visibility: hidden; }
input:user-invalid { border: 2px solid #b00020; }
input:user-invalid ~ .hint { visibility: visible; }
```

It shows a message and announces nothing. The server's answer still carries the summary, and
`aria-invalid` and `aria-describedby` on each wrong field.

## Mistakes

- **Turning the field red on the first keystroke,** before there's an answer to judge.
- **Leaving the message up after the fix.** People stare at it, wondering what else is wrong (fact
  `frm-baymard`).
- **Saving 100 when the field still shows 500,** or dropping a value that failed to parse.
- **One layer of errors per save,** the next shown only after the first is fixed.
- **Reading a number field that holds "12e".** The browser hands the script an empty string, so the
  message says "Enter a quantity" to someone looking at one.
- **Color alone for required or wrong.** It worked faster in a study of 24 people (fact
  `frm-required-color`), and some people can't see it. Add the word.
- **A form cleared by its own error page.** Baymard still finds these (fact `frm-baymard`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Typed text lost | Fill every field, make one wrong, save | `BLOCKER` | Send back what they typed |
| Client-only validation | A handler trusting the form's checks | `BLOCKER` | Check on the server |
| Input changed unseen | A handler that clamps, rounds or drops a value and doesn't show it | `GAP` | Write it back and say so |
| Errors in one place, or one layer | Submit with every field wrong; count the messages | `GAP` | A summary, and each by its field, together |
| Errors not tied to fields | No `aria-describedby` or `aria-invalid` on a wrong field | `GAP` | Add both |
| Error while typing | Type half an answer slowly | `GAP` | Wait until the field is left |
| Error that stays | Fix a wrong field, watch the message before leaving it | `GAP` | Clear it on input |
| Browser validation bubbles | A form with no `novalidate` | `GAP` | Turn them off; use your messages |
| Required unmarked | Only "(optional)" labels, or a star with no key | `GAP` | Mark both |
| Disabled submit | `disabled` on submit until the form is valid | `GAP` | Leave it on and answer with errors |
| Placeholder as label | An input with no `<label>` | `BLOCKER` | A visible label |
| How it's read aloud | Code can't show it | `UNVERIFIABLE-HERE` | Try a screen reader |

## Why

### When to check

The evidence disagrees, so rule 4 follows the form, not one study:

| Source | Found | Weight |
|---|---|---|
| Bargas-Avila and others, 2007 | Errors shown at once did worst; after the whole form, best | Two studies, 77 and 90 people (fact `frm-after-submit`) |
| Wroblewski, 2009 | Checks on leaving a field beat submit only; checks while typing hurt | 22 people (fact `ip-inline-2009`) |
| GOV.UK | Check on submit, not on leaving a field | Its own research (fact `ip-govuk-errors`) |
| Baymard, 2024 | Check on leaving; clear the message live | Watched shoppers, no numbers (fact `frm-baymard`) |

- **What they agree on:** an error in the middle of a first answer does harm.
- **What it costs:** checking on leaving is a second set of rules in the browser, to keep in step
  with the server's.
- **When to choose differently:** show a character count, a password's rules or a free user name
  live, because nobody can guess those limits.

### Where the error goes

- **The reason:** in a study of 303 people, errors near their field beat errors at the top or
  bottom, and the right side was liked most (fact `frm-error-place`). A later eye-tracking study of
  32 people saw the right side spotted first, with no real difference in time (fact
  `frm-error-eye`). So near matters, and which side doesn't much.
- **What others do:** GOV.UK puts the message above the field, where a phone's keyboard and a
  magnified screen don't hide it.
- **Why the summary too:** the wrong field may be off the screen. One layer of errors per save
  costs a round trip per layer (lesson L62).
- **Why `novalidate`:** the browser's own messages can't match yours (fact `ip-govuk-html5`).

### Required and optional

- **What others do:** GOV.UK marks only the optional fields and bans the star, on services where
  almost everything is required. Microsoft marks required ones with a star (fact `frm-ms-star`),
  and NN/g says to mark every required one.
- **The reason to mark both:** in Baymard's tests 32% of people hit an error where only optional
  fields were marked, as TPGi quotes it. TPGi also says that marking only the optional ones fails
  WCAG when every field is required (fact `frm-vispero`).
- **What it costs:** a word per label.
- **When to choose differently:** a form with only required fields can say so once at the top.

### One column

- **The evidence:** 702 people on desktops: 102.3 seconds against 117.8 (fact `frm-speero`). It
  measured time and nothing about mistakes or giving up, and it's a vendor's own test.
- **When to choose differently:** people who enter the same record all day, on a wide screen, may
  do better seeing it all at once. Microsoft allows columns there. Group them under headings, and
  keep Tab going down one group before the next.

### Long forms

- **What others do:** GOV.UK starts with one thing per page, and merges pages for staff who repeat a
  task quickly (fact `frm-gov-onething`).
- **Our choice:** split a form a stranger fills in once. For daily work keep one page with headings,
  save a draft as they go, and say when it was saved.
- **What it costs:** pages hide what's left, so show how far along people are.

### What we ran

Chromium 158, on 2026-12-26, against a local server that answers 422 with the same form filled in:
the wrong quantity and the note were still there, the focus was on the summary, its link moved to
the field, and the field's description was its error. `:user-invalid` was off while typing "4x", on
after Tab, and off again on the keystroke that removed the "x". **No screen reader was run.**

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ip-govuk-html5` | GOV.UK: HTML5 validation off, as its messages can't match; server checks always | [GOV.UK validation](https://design-system.service.gov.uk/patterns/validation/) | "Turn off HTML5 validation." and "cannot be made consistent with the GOV.UK Design System" and "You’ll always need to carry out server side validation" | 2026-11-16 | 2027-05-16 |
| `ip-govuk-errors` | GOV.UK: on submit, a focused summary at the top and a message by each field | [GOV.UK validation](https://design-system.service.gov.uk/patterns/validation/) | "Do not validate when the user moves away from a field." and "move keyboard focus to it" and "show Error message components next to fields with errors" | 2026-11-16 | 2027-05-16 |
| `ip-inline-2009` | Luke Wroblewski and Etre, 2009-09-01: 22 people, six versions of a form | [A List Apart](https://alistapart.com/article/inline-validation-in-web-forms/) | "a 22% increase in success rates" and "validating inputs prematurely can be harmful" | 2026-12-26 | 2027-12-26 |
| `frm-speero` | Speero (2016): one column faster, 702 people, p = 0.00412 | [Speero](https://speero.com/post/form-field-usability-should-you-use-single-or-multi-column-forms-original-research) | "102.3 seconds against 117.8 seconds" | 2026-12-26 | 2027-12-26 |
| `frm-gov-width` | Width hints at the answer | [Text input](https://design-system.service.gov.uk/components/text-input/) | "Use fixed width inputs for content that has a specific, known length." | 2026-12-26 | 2027-12-26 |
| `frm-nng-required` | NN/g: mark every required field | [Required fields](https://www.nngroup.com/articles/required-fields/) | "Only marking optional fields makes it difficult for people to fill out the form." | 2026-12-26 | 2027-12-26 |
| `frm-vispero` | TPGi: optional marks alone fail when all fields are required; quotes Baymard's 32% | [Mandatory fields](https://vispero.com/resources/doing-whats-required-indicating-mandatory-fields-in-an-accessible-way/) | "When only required fields are present, the approach of indicating only the optional fields does not meet WCAG." and "32% of users during testing had a validation error" | 2026-12-26 | 2027-12-26 |
| `frm-ms-star` | Microsoft: a star on required fields | [Forms](https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/forms) | "Mark required input with an asterisk" | 2026-12-26 | 2027-12-26 |
| `frm-baymard` | Baymard (2024-01-09): not too early, cleared live; forms that reset | [Inline validation](https://baymard.com/blog/inline-form-validation) | "overly aggressive premature validation negatively impacts the overall experience" and "participants often focused intensely at the error message" and "many forms reset upon submission" | 2026-12-26 | 2027-12-26 |
| `frm-gov-disabled` | GOV.UK: avoid disabled buttons | [Button](https://design-system.service.gov.uk/components/button/) | "Disabled buttons have poor contrast and can confuse some users, so avoid them if possible." | 2026-12-26 | 2027-12-26 |
| `frm-wcag-redundant` | WCAG 2.2, 3.3.7: fill in what they've entered, or offer it | [Redundant entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html) | "required to be entered again in the same process" | 2026-12-26 | 2027-12-26 |
| `frm-gov-date` | GOV.UK: typed dates for ones people know | [Date input](https://design-system.service.gov.uk/components/date-input/) | "a date they’ll already know, or can look up without using a calendar" | 2026-12-26 | 2027-12-26 |
| `frm-gov-onething` | GOV.UK: one thing per page first | [Form structure](https://www.gov.uk/service-manual/design/form-structure) | "Start with one thing per page" and "need to repeat and switch between tasks quickly" | 2026-12-26 | 2027-12-26 |
| `frm-user-invalid` | `:user-invalid`: in every engine since 2023-11-02 | [user-pseudos](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/user-pseudos.yml.dist) | "baseline_low_date: 2023-11-02" | 2026-12-26 | 2027-12-26 |
| `frm-after-submit` | Errors after the whole form did best | [Bargas-Avila 2007](https://doi.org/10.1016/j.intcom.2007.01.003) | Checked by hand, 2026-12-26: “the best way of presenting error messages is to provide the erroneous fields after users have completed the whole form” | 2026-12-26 | 2027-12-26 |
| `frm-error-place` | 303 people, six places: near the field beat top and bottom | [Seckler 2012](https://doi.org/10.1016/j.intcom.2012.03.002) | Checked by hand, 2026-12-26 | 2026-12-26 | 2027-12-26 |
| `frm-error-eye` | 32 people, four places: right seen first, times alike | [Inal 2016](https://doi.org/10.16910/jemr.9.5.1) | Checked by hand, 2026-12-26: “group mean dif-ferences were not statistically significant” | 2026-12-26 | 2027-12-26 |
| `frm-required-color` | 24 people: colored required fields faster, fewer errors than stars | [Pauwels 2009](https://doi.org/10.1016/j.intcom.2009.05.007) | Checked by hand, 2026-12-26 | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [GOV.UK Design System and Service Manual](https://design-system.service.gov.uk/patterns/validation/) | Validation, errors, dates, pages | OGL v3.0, © Crown copyright: quote with attribution |
| Speero; Baymard; NN/g; TPGi; A List Apart; Microsoft Learn | Columns, timing, required fields | Not stated: facts in our own words, short quotes |
| Four papers in journals, read as abstracts | Timing, place and color of errors | Abstracts: facts in our own words |
| W3C's WCAG 2.2; web-features | Repeated entry; browser support | W3C document license; Apache-2.0: short quotes |
