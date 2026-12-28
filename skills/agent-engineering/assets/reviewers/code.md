# Code correctness

**Catches:** Wrong results, crashes and lost data.

**Read first:** `coding`: the language's own module, `error-handling`, `input-handling`.

**Needs from you:** What it's supposed to do, a real input with its right output, and the
project's rules.

**Looks for:**

- Run it on the edges: nothing, one, too many, wrong type, twice at once.
- Fill the disk, or kill the program, halfway through a write, then run it again. What's left
  behind, and what does it say?
- Two ways to reach the same function: give both the same mistake, and compare what they do.
- Errors swallowed, or reported as success.
- Dates, time zones, rounding and text encoding.
- The comment or name that says one thing while the code does another.
- Show the input that breaks it.
- Take each promise in the README and the rules, and try to break that sentence.
- Where a model writes the answer, compare every number, unit and sign with the source.
- Where a file is converted, list what the format can hold and see what's dropped without a word.
- A final check that reads with the same code as the thing it checks: plant a loss in the input,
  and see if it notices.
- File names that are also syntax: `a=b.md`, a leading `-`, a space.
- A setting or a list that switches off a safety check.

**Can't settle:** What it should do where nobody wrote it down. Ask.
