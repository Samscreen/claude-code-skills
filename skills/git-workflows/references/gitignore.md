# The `.gitignore` file and large files

Read this for writing or debugging a `.gitignore`, finding which rule ignores a file, ignoring
secret files, deciding whether to commit a lockfile, untracking a file that's already committed,
or keeping large files out of Git: GitHub's limits, and Git LFS and what it costs.

It covers what Git tracks. A secret that was already committed is `leaked-data`.

## Rules

1. **Start from GitHub's template for your language,** and cut what doesn't apply.
2. **A comment goes on its own line,** and a file can't be re-included under an excluded
   directory.
3. **Commit the lockfile, never ignore it.**
4. **Ignore secret files,** and commit an example file without the values.
5. **Your own editor and OS files go in your global excludes file,** not the project's.
6. **Keep build output and big binaries out of Git.** Release files go on a release, data in storage
   made for it. Use Git LFS for a large file that changes with the code.

### Writing `.gitignore`

- **Start from GitHub's template** (github/gitignore, CC0; fact `gitignore-templates`).
- **A comment goes on its own line.** `#` starts a comment only at the start of a line (fact
  `gitignore-comment`). `*.frx  # binary form data` is one pattern, "`*.frx  # binary form
  data`", and it matches nothing.
- **A file can't be re-included under an excluded directory** (fact `gitignore-parent`).
  `.vscode/` followed by `!.vscode/extensions.json` keeps nothing. Write `.vscode/*`, then the
  `!` line.
- **Commit the lockfile.** For Rust, commit `Cargo.lock` for libraries too, as the starting
  point: the Cargo team dropped its old advice against it (fact `cargo-lock`).
- **Ignore secret files** such as `.env` and `.env.*`, and commit a `.env.example`. A secret that
  was already committed is rotated first: removing it from the tree doesn't take it back.
- **Your own editor and OS files** go in your global excludes file (`core.excludesFile`), not the
  project's `.gitignore`.

### Debugging and untracking

- **To find the rule that matched:** `git check-ignore -v <path>`. `git status --ignored` lists
  the ignored files.
- **To stop tracking a file,** `git rm --cached <path>`: it leaves your copy on disk (fact
  `rm-cached`), and the file stays in history. Everyone else who pulls that commit has the file
  deleted, because to their clone it's a tracked file being removed. Tell them to copy it
  first.

### Large files

- **The limits:** GitHub refuses a file over 100 MiB and warns above 50 MiB (fact `large-limits`). It
  asks that a repository stay under 1 GB.
- **Deleting it in a new commit doesn't help.** It stays in history, and the push is still refused.
  Find the largest files ever committed:

```bash
git rev-list --objects --all |
  git cat-file --batch-check='%(objecttype) %(objectsize) %(rest)' |
  sort -k2 -n -r | awk '$1 == "blob"' | head
```

- **Not pushed yet:** reset to before it, and commit again without it. **Already pushed:** taking it
  out rewrites history for everybody, which is `leaked-data`'s procedure.
- **Git LFS** keeps a small pointer in Git and the file elsewhere. Set it up before the first commit
  of that kind of file, since `git lfs track` changes nothing already in history:

```bash
git lfs install
git lfs track "*.psd"
git add .gitattributes
```

- **It has a quota,** 10 GiB of storage and 10 GiB of download a month on Free and Pro, and 250 GiB of
  each on Team (fact `lfs-quota`). Every clone and CI run that fetches the files counts. With the
  budget at $0, LFS stops for the rest of the month.
- **It isn't for** GitHub Pages or template repositories (fact `lfs-pages`). One file can be 2 GB on
  Free and Pro, and 4 GB on Team.

## Mistakes

- **Comments after a pattern in `.gitignore`,** which become part of the pattern (fact
  `gitignore-comment`).
- **`!` re-including a file under an ignored directory,** which keeps nothing (fact
  `gitignore-parent`).
- **Ignoring `Cargo.lock` in a library,** which was the old advice (fact `cargo-lock`).
- **`git rm --cached` on a file others have,** such as a shared config. Their next pull
  deletes it from their working tree. Warn them first.
- **Adding a file to `.gitignore` and expecting Git to stop tracking it.** Ignore rules apply
  only to untracked files. Untrack it with `git rm --cached`.
- **A clone full of three-line text files that start `version https://git-lfs`.** Those are pointers:
  LFS isn't installed there, or the quota ran out. Run `git lfs pull`.
- **CI that downloads every LFS file on every run.** `actions/checkout` leaves them out unless
  `lfs: true`. Keep it so where the job doesn't need them.

## Audit

Severity uses the standard's status words, defined in this skill's `SKILL.md`.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| `.gitignore` lines that do nothing | Inline `#` comments, or `!` under an ignored directory: test with `git check-ignore -v` | `DRIFT` | Facts `gitignore-comment`, `gitignore-parent` |
| The lockfile is ignored | `git check-ignore -v` on `uv.lock`, `package-lock.json`, `Cargo.lock` or the ecosystem's own | `GAP`: installs can't be reproduced | Remove the rule, and commit the lockfile (fact `cargo-lock`) |
| Big binaries in history | The command under *Large files*, over 50 MB | `GAP` | A release or LFS from now on; rewrite only if cloning hurts |
| LFS with no budget decision | The account's billing page | `GAP` | Choose $0, which stops, or an amount |

## Why

### Comments and re-includes

**The advice.** Put each comment on its own line, and re-include a file under an ignored
directory by ignoring the directory's contents, not the directory.

**Why.** Both mistakes fail silently. A trailing comment turns the pattern into one that matches
nothing (fact `gitignore-comment`), and a `!` under an excluded directory is never read, because
Git doesn't look inside a directory it excludes (fact `gitignore-parent`). Nothing warns, so the
file is tracked, or not, against the author's intent.

### Committing the lockfile

**The advice.** Commit the lockfile, libraries included.

**Why.** Without it, each install resolves versions afresh, so CI and every clone test code
nobody reviewed. The Cargo team dropped its advice against committing `Cargo.lock` for libraries
(fact `cargo-lock`).

**What each choice costs.** A committed lockfile needs updates, which a bot such as Dependabot
raises. An ignored one costs nothing until a new release of a dependency breaks the build.

**When to choose differently.** Where a library's own CI must also test against the newest
versions its ranges allow, add a job that resolves them fresh, and keep the lockfile.

### Large files

**The advice.** Keep them out, and use LFS only where a file must change with the code.

**Why.** Git keeps every version of every file in every clone, and a binary doesn't compress against
its last version. One 90 MB file saved ten times is close to a gigabyte for everyone, forever.

**What it costs.** LFS is another tool on every machine, a quota, and files that don't come with a
plain download of the source.

**When to choose differently.** A few small images or test files belong in Git as they are.

## Facts

Versions, dates and defaults, each named elsewhere by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `gitignore-comment` | In `.gitignore`, `#` starts a comment only at the start of a line, and trailing spaces are dropped | [gitignore](https://git-scm.com/docs/gitignore) | "A line starting with # serves as a comment." | 2026-09-30 | 2027-09-30 |
| `gitignore-parent` | A file can't be re-included once a parent directory is excluded | [gitignore](https://git-scm.com/docs/gitignore) | "It is not possible to re-include a file if a parent directory of that file is excluded." | 2026-09-30 | 2027-09-30 |
| `gitignore-templates` | GitHub's gitignore templates are CC0 1.0 | [github/gitignore LICENSE](https://raw.githubusercontent.com/github/gitignore/main/LICENSE) | "CC0 1.0 Universal" | 2026-09-30 | 2027-09-30 |
| `cargo-lock` | The Cargo team dropped its advice not to commit `Cargo.lock` for libraries, and now suggests committing it as the starting point | [Rust blog, 2023-08-29](https://blog.rust-lang.org/2023/08/29/committing-lockfiles/) | "We now recommend people do what is best for their project." | 2026-09-30 | 2027-09-30 |
| `rm-cached` | `git rm --cached` removes a path from the index and leaves the working tree's copy | [git-rm](https://git-scm.com/docs/git-rm) | "Use this option to unstage and remove paths only from the index. Working tree files, whether modified or not, will be left alone." | 2026-09-30 | 2027-09-30 |
| `large-limits` | GitHub blocks files over 100 MiB and warns over 50 MiB | [Large files](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) | "GitHub blocks files larger than 100 MiB." and "larger than 50 MiB, you will receive a warning from Git" and "ideally less than 1 GB" | 2026-12-26 | 2027-06-26 |
| `lfs-quota` | LFS includes 10 GiB each of bandwidth and storage on Free and Pro, 250 GiB on Team; a $0 budget stops it | [LFS billing](https://docs.github.com/en/billing/concepts/product-billing/git-lfs) | "GitHub Free 10 GiB 10 GiB" and "GitHub Team 250 GiB 250 GiB" and "Git LFS usage is blocked for the rest of the calendar month" | 2026-12-26 | 2027-06-26 |
| `lfs-pages` | LFS doesn't work with Pages or template repositories; file limits by plan | [About Git LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage) | "Git LFS cannot be used with GitHub Pages sites." and "GitHub Pro 2 GB GitHub Team 4 GB" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Git documentation](https://git-scm.com/docs) (gitignore, git-rm, git-check-ignore) | Ignore rules and untracking | GPL-2.0: facts in our own words, with short quotes |
| [GitHub Docs](https://docs.github.com/) | File limits, Git LFS | CC BY 4.0: short quotes, attributed |
| [github/gitignore](https://github.com/github/gitignore) | Starting templates | CC0 1.0: pointed to, not copied |
| [Rust blog, 2023-08-29](https://blog.rust-lang.org/2023/08/29/committing-lockfiles/) | Committing `Cargo.lock` | MIT or Apache-2.0: a fact with a short quote |
