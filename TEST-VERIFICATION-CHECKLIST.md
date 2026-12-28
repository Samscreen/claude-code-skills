# Test verification checklist

Run before claiming any task complete. Answer from output, not from memory.

## Did it run at all

- [ ] `uv run pytest` exited zero, and I read the exit code rather than the summary line.
- [ ] The collection count matches or exceeds the baseline in `.test-baseline`.
- [ ] No test was skipped that was not skipped before.
- [ ] `uv run skillcheck .` exited zero, and its summary names the number of skills I expected.
      So did `--project`, `--bom-check` and `--examples`, which needs `pwsh` and `clang`.
- [ ] After `npm ci`, `npx --no-install claude plugin validate --strict .` exited zero.

## Did it test the change

- [ ] A test exists that fails without this change. **I ran it against the old code and
      watched it fail**, rather than assuming it would.
- [ ] The assertion checks the value, not merely that something was returned.
- [ ] Where this fixes a mistake, I named it, searched for the same mistake elsewhere and proved the
      search finds the first one in the old version. The pull request says how many places it
      looked at and what it found.
- [ ] After a find-and-replace or a scripted edit, `git status` lists the files I meant and no
      others.
- [ ] Where a rule says a check enforces it, I planted the fault and saw the check fail.

## Did the gates run

- [ ] Format and lint ran and passed, and Vale on every Markdown file.
- [ ] Each commit subject reads "area: summary".
- [ ] CI is green **on the remote**, on the pushed commit, including the secret-scan canary.
      Local green is not remote green.

## What I did not check

- <Anything untested, named plainly. An empty section here is almost always false.>
