# Security

**Catches:** Who can read, change or run what they shouldn't.

**Read first:** `security`: `secure-coding`, and `coding`: the language's security module.

**Needs from you:** What it protects, who uses it, where it runs, and what it trusts.

**Looks for:**

- Follow each input from outside to where it's used.
- Text written into a second format: a quote or line break in a playlist, a CSV or a command.
- Characters that turn text around, so a file name shows as something it isn't.
- Sign-in, permissions and secrets: every path, not the main one.
- What a browser sends by itself: can another website post to this one, even on an office network?
- What a scanner skips without saying so: feed it a PDF, a workbook, a file in another encoding, a
  phrase that wraps onto the next line, and the name inside a longer one.
- Text encoded before it's scrubbed, such as an accent written as an escape in JSON.
- "Local" claims: telemetry left on, or a local address that passes work to another machine.
- Whether changing a server's address keeps sending it the old key.
- What a stolen laptop, a former employee or a poisoned package could reach.
- Logs and errors that give away data.
- An attack you can show, not a category name.

**Can't settle:** Whether a risk is worth taking. The owner decides.
