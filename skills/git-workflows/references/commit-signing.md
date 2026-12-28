# Commit signing

Read this for signing commits and tags: SSH, GPG or S/MIME, what GitHub's *Verified* badge does and
doesn't say, checking signatures on your own machine, commits made by bots and agents, and requiring
signatures on a branch.

`Signed-off-by` lines, and the address a commit carries, are `commits-and-pull-requests`'. Release
tags and provenance are `releases-and-versions`', and what rewriting history does to signatures is
`leaked-data`'s.

## Rules

1. **Decide what signing is for before turning it on.** Anyone can put any name and address on a
   commit. A signature shows that a key you know made it. It says nothing about whether the code is
   good.
2. **Sign with SSH unless you have a reason not to.** It needs a key you may already have, and Git
   2.34 or later (fact `sig-ssh-git`).
3. **Use a separate key for signing,** and add it on GitHub as a *signing* key. A key added only for
   signing in doesn't verify commits.
4. **Set the allowed-signers file too,** or your own machine calls every SSH signature missing.
5. **Require signatures only once everyone, bots included, can sign.** An unsigned push is refused.
6. **Protect the account first.** Signing doesn't help when the attacker has the laptop: branch
   rules, review and two-factor sign-in come before it.

### Setting up SSH signing

```bash
ssh-keygen -t rsa -b 3072 -f ~/.ssh/signing -C "dev@example.com"
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/signing.pub
git config --global commit.gpgsign true

# So git log and git verify-commit can check it here
echo "dev@example.com $(cut -d' ' -f1,2 ~/.ssh/signing.pub)" >> ~/.ssh/allowed_signers
git config --global gpg.ssh.allowedSignersFile ~/.ssh/allowed_signers
```

RSA-3072 is the security skill's stopgap until Git hosts take a post-quantum key; an Ed25519 key you
already sign with can stay, listed to be replaced. Give the key a passphrase, and let `ssh-agent`
hold it. Then add `signing.pub` on GitHub, under *SSH and GPG keys*, with the type *Signing key*.
The address on the commit must be one GitHub has verified for the account.

- **Check:** `git log --format='%h %G? %GS %s'`. `G` is good, `N` is none, `B` is bad.
- **Sign a tag:** `git tag -s v1.2.3 -m "v1.2.3"`, and check it with `git verify-tag v1.2.3`.
- **Leave `tag.gpgsign` alone** where scripts make lightweight tags. With it on, `git tag name`
  wants a message, and fails where there's no editor.

### What the badge says

| On GitHub | Means |
|---|---|
| **Verified** | A key on the committer's account made this commit |
| **Partially verified** | The committer signed, but an author who isn't the committer uses vigilant mode |
| **Unverified** | The signature failed, or someone in vigilant mode didn't sign |
| Nothing | It isn't signed, and nobody asked for more |

- **It stays,** even if the key is later revoked or expires (fact `sig-persistent`). So a stolen
  key's old commits keep their badge. Read the dates.
- **Vigilant mode** marks your own unsigned commits *Unverified*, which shows up somebody using your
  name. Turn it on once every machine you use signs (fact `sig-vigilant`).
- **GitHub signs what you do on its website,** merges included, with its own key.

### Bots and agents

- A GitHub App's commit is verified when it's made through the API and sets no author, committer or
  signature of its own (fact `sig-bots`). A bot that runs `git commit` and pushes gets no badge.
- Never copy a person's signing key into CI. Give the job its own identity.
- Gitsign, which signs with a short-lived identity and no key, isn't shown as *Verified* by GitHub
  (fact `sig-gitsign`). Use it only where you check it yourself.

### Requiring signatures

A ruleset's *Require signed commits* refuses any push with a commit that isn't signed and verified
(fact `sig-ruleset`). Before you turn it on:

1. Look back a month for unsigned commits, and at who made them.
2. Fix each source: people, bots, and cloud sessions that commit for them.
3. Turn it on for the default branch only.

A branch from before the rule may hold unsigned commits, and the person merging it is the one who
gets stopped.

## Mistakes

- **Reading *Verified* as "reviewed" or "safe".**
- **"`git log` says `N`, so signing is broken."** For SSH, it says that too when there's no
  allowed-signers file.
- **Requiring signatures while the release job still pushes unsigned.** The release stops.
- **A signing key with no passphrase on a shared machine.** It signs for anyone there.
- **Rewriting history and expecting the badges to survive.** Each new commit needs a new signature.
  A rebase on your own machine signs again; one that somebody else runs doesn't sign as you.
- **Deleting an old key from GitHub to tidy up.** Revoke a stolen one; keep one you've only
  replaced.

## Audit

Severity uses the standard's status words, defined in this skill's `SKILL.md`.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A person's signing key in CI | A secret named for a GPG or SSH signing key | `BLOCKER` | The job's own identity; replace the key |
| Signatures required, a bot can't sign | The ruleset against `%G?` on the bot's commits | `DRIFT` | Commit through the API |
| Signed releases claimed, not done | The README against `git verify-tag` on the last tag | `DRIFT` | Sign, or drop the claim |
| Signing required with no review | A ruleset with signatures and no pull request rule | `GAP` | Require pull requests first |
| Signing on a small private project | A rule nobody asked for that blocks work | `OVER` | Leave it optional |

## Why

### SSH over GPG

- **The reason:** most people already use SSH keys, so there's one tool to learn. GitHub calls it
  the simplest too.
- **What others do:** many open-source projects use GPG, older and known everywhere.
- **What it costs:** an SSH key has no expiry date, and can't be revoked for everyone at once.
- **When to choose differently:** GPG where keys must expire or be revoked, or where the project
  already keeps a list. S/MIME where the company issues certificates.

### Optional before required

- **The reason:** the rule stops work the day a bot or a new laptop doesn't sign. What it prevents,
  somebody pushing under another's name, already needs write access.
- **What it costs:** until it's required, a missing badge proves nothing.
- **When to choose differently:** software others install, or a contract that asks for it.

Run on 2026-12-26 with Git 2.43: signing, checking with and without the allowed-signers file, a
signed tag, a lightweight tag with `tag.gpgsign` on, and a rebase that signs again.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sig-ssh-git` | SSH signing needs Git 2.34 | [GitHub Docs](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification) | "SSH signature verification is available in Git 2.34 or later." and "SSH signatures are the simplest to generate." | 2026-12-26 | 2027-12-26 |
| `sig-persistent` | A verified commit stays verified after its key is revoked | [GitHub Docs](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification) | "if a signing key is later revoked, expired, or otherwise altered, previously verified commits retain their verified status" | 2026-12-26 | 2027-06-26 |
| `sig-vigilant` | Vigilant mode gives every commit of yours a status | [GitHub Docs](https://docs.github.com/en/authentication/managing-commit-signature-verification/displaying-verification-statuses-for-all-of-your-commits) | "mark all of your commits and tags with a signature verification status" | 2026-12-26 | 2027-06-26 |
| `sig-bots` | When a bot's commit is verified | [GitHub Docs](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification) | "contains no custom author information, custom committer information, and no custom signature information" | 2026-12-26 | 2027-06-26 |
| `sig-gitsign` | GitHub doesn't show Gitsign as verified | [Gitsign README](https://raw.githubusercontent.com/sigstore/gitsign/main/README.md) | "GitHub doesn't recognize Gitsign signatures as verified at the moment" | 2026-12-26 | 2027-06-26 |
| `sig-ruleset` | Rulesets can require signatures, and check only commits new to the repository | [Available rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) | "with rulesets, we check only the commits that aren't accessible from other branches" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [GitHub Docs](https://docs.github.com/) | Verification, vigilant mode, rulesets | CC BY 4.0: short quotes, attributed |
| [Gitsign](https://github.com/sigstore/gitsign) | Its own limit | Apache-2.0: a short quote |
